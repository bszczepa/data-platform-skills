#!/usr/bin/env python3
"""Combine folders of a git repo into one .txt file, rebuilt whenever files change.

Usage:
    python combine_context.py REPO OUTPUT.txt FOLDER [FOLDER ...] [--once] [--interval 2]

FOLDER is relative to REPO; use "." for the whole repo. Files ignored by git
(.gitignore and git's other exclude files) are left out. Needs Python 3.8+ and git.
"""
import argparse
import fnmatch
import os
import subprocess
import sys
import time
from pathlib import Path

# Left out even if git doesn't ignore them.
SECRET_PATTERNS = (".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx",
                   "profiles.yml", "*keyfile*.json", "*credentials*.json")


def list_files(repo, folders, output):
    """Tracked and untracked files under the folders, minus ignored ones."""
    result = subprocess.run(
        ["git", "-C", str(repo), "ls-files", "-z", "--cached", "--others",
         "--exclude-standard", "--", *(f":(literal){folder}" for folder in folders)],
        capture_output=True, check=True,
    )
    names = sorted(set(result.stdout.decode("utf-8", "surrogateescape").split("\0")) - {""})
    files = []
    for name in names:
        path = repo / name
        if path == output or not path.is_file():  # no resolve(): slow on Windows
            continue  # deleted but still tracked, a submodule, or our own output
        if any(fnmatch.fnmatch(path.name.lower(), p) for p in SECRET_PATTERNS):
            continue
        files.append((name, path))
    return files


def read_text(path):
    """Return the file's text, or None if it looks binary or isn't UTF-8."""
    data = path.read_bytes()
    if b"\0" in data:
        return None
    try:
        return data.decode("utf-8-sig").replace("\r\n", "\n")
    except UnicodeDecodeError:
        return None


def combine(files):
    sections, included, skipped = [], [], []
    for name, path in files:
        text = read_text(path)
        if text is None:
            skipped.append(name)
            continue
        included.append(name)
        sections.append(f"===== FILE: {name} =====\n{text.rstrip()}\n===== END: {name} =====\n")
    header = [f"Combined context: {len(included)} files", "", "Files:", *included]
    if skipped:
        header += ["", "Skipped (binary or not UTF-8):", *skipped]
    return "\n".join(header) + "\n\n" + "\n".join(sections)


def write_if_changed(output, content):
    if output.is_file() and output.read_text(encoding="utf-8", errors="replace") == content:
        return False
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = output.with_name(output.name + ".tmp")
    temp.write_text(content, encoding="utf-8")
    try:
        os.replace(temp, output)  # readers never see a half-written file
    finally:
        if temp.exists():
            temp.unlink()
    return True


def signature(files):
    return tuple((name, s.st_mtime_ns, s.st_size) for name, s in
                 ((name, path.stat()) for name, path in files))


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo", type=Path, help="root of the git repo")
    parser.add_argument("output", type=Path, help="combined .txt file to write")
    parser.add_argument("folders", nargs="+", help="folders inside the repo")
    parser.add_argument("--interval", type=float, default=2.0, help="seconds between checks")
    parser.add_argument("--once", action="store_true", help="build once and exit")
    args = parser.parse_args()

    repo, output = args.repo.resolve(), args.output.resolve()
    if not (repo / ".git").exists():
        parser.error(f"{repo} is not the root of a git repo")
    for folder in args.folders:
        target = (repo / folder).resolve()
        if not target.is_dir() or (target != repo and repo not in target.parents):
            parser.error(f"{folder} is not a folder inside {repo}")
    folders = [(repo / f).resolve().relative_to(repo).as_posix() for f in args.folders]

    if not args.once:
        print(f"Watching {', '.join(folders)} in {repo}. Press Ctrl+C to stop.")
    previous = None
    while True:
        try:
            files = list_files(repo, folders, output)
            current = signature(files)
            if current != previous:
                if write_if_changed(output, combine(files)):
                    print(f"{time.strftime('%H:%M:%S')} wrote {output} "
                          f"({len(files)} files, {output.stat().st_size / 1024:.0f} KB)")
                previous = current
        except (OSError, subprocess.CalledProcessError) as error:
            # A file can vanish or be locked mid-save; try again on the next check.
            if args.once:
                sys.exit(f"Failed: {error}")
            print(f"Retrying after error: {error}", file=sys.stderr)
        if args.once:
            return
        time.sleep(args.interval)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Stopped.")
