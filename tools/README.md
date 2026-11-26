# Combined context for Copilot

`combine_context.py` joins the files of one or more folders in a git project into a single `.txt` file that you can reference in Copilot. With the **Run on Save** extension, VS Code rebuilds it each time you save.

## Requirements

- Python 3.8 or later and git, both available as `python` and `git` in the VS Code terminal.
- VS Code with the **Run on Save** extension by emeraldwalk (`emeraldwalk.RunOnSave`).

## Setup

1. Install the extension from the Extensions panel.
2. Open your project folder in VS Code.
3. Create `.vscode/settings.json` in that folder, or open it if it exists.
4. Paste **one** of the configurations below. If the file already has settings, add only the `"emeraldwalk.runonsave"` entry inside the existing braces.
5. Replace the two paths:
   - `c:\\code\\skills\\tools\\combine_context.py`: where the script is on your machine.
   - `C:\\Users\\<you>\\OneDrive\\context\\...`: where the combined file should go. Keep it outside the project.
6. Save a file in the watched folder, then check that the output file appeared.

In JSON, every backslash in a Windows path is written twice.

## Which configuration

All of them assume this layout, with the project root open in VS Code:

```
project-root/            <- opened in VS Code, contains .git
├── finance_dbt/
│   ├── models/
│   ├── macros/
│   └── dbt_project.yml
└── ...
```

| Configuration | Includes | Rebuilds when you save |
|---|---|---|
| 1. Whole folder | everything in the project root | any file |
| 2. finance_dbt | everything in `finance_dbt` | a file in `finance_dbt` |
| 3. finance_dbt/models | only `finance_dbt/models` | a file in `finance_dbt/models` |
| 4. All three | three separate output files | each one for its own scope |
| 5. finance_dbt is its own git project | `models` inside it | a file in `models` |

Pick the narrowest one that answers your questions. A smaller file is easier for Copilot to read in full.

### 1. Whole folder

```json
{
  "emeraldwalk.runonsave": {
    "commands": [
      {
        "match": ".*",
        "cmd": "python \"c:\\code\\skills\\tools\\combine_context.py\" \"${workspaceFolder}\" \"C:\\Users\\<you>\\OneDrive\\context\\project-context.txt\" . --once",
        "isAsync": true
      }
    ]
  }
}
```

### 2. Only finance_dbt

```json
{
  "emeraldwalk.runonsave": {
    "commands": [
      {
        "match": "[\\\\/]finance_dbt[\\\\/]",
        "cmd": "python \"c:\\code\\skills\\tools\\combine_context.py\" \"${workspaceFolder}\" \"C:\\Users\\<you>\\OneDrive\\context\\finance-dbt-context.txt\" finance_dbt --once",
        "isAsync": true
      }
    ]
  }
}
```

### 3. Only finance_dbt/models

```json
{
  "emeraldwalk.runonsave": {
    "commands": [
      {
        "match": "[\\\\/]finance_dbt[\\\\/]models[\\\\/]",
        "cmd": "python \"c:\\code\\skills\\tools\\combine_context.py\" \"${workspaceFolder}\" \"C:\\Users\\<you>\\OneDrive\\context\\finance-models-context.txt\" finance_dbt/models --once",
        "isAsync": true
      }
    ]
  }
}
```

### 4. All three, as separate files

Saving a model rebuilds all three files. Saving a file elsewhere in `finance_dbt` rebuilds the first two.

```json
{
  "emeraldwalk.runonsave": {
    "commands": [
      {
        "match": ".*",
        "cmd": "python \"c:\\code\\skills\\tools\\combine_context.py\" \"${workspaceFolder}\" \"C:\\Users\\<you>\\OneDrive\\context\\project-context.txt\" . --once",
        "isAsync": true
      },
      {
        "match": "[\\\\/]finance_dbt[\\\\/]",
        "cmd": "python \"c:\\code\\skills\\tools\\combine_context.py\" \"${workspaceFolder}\" \"C:\\Users\\<you>\\OneDrive\\context\\finance-dbt-context.txt\" finance_dbt --once",
        "isAsync": true
      },
      {
        "match": "[\\\\/]finance_dbt[\\\\/]models[\\\\/]",
        "cmd": "python \"c:\\code\\skills\\tools\\combine_context.py\" \"${workspaceFolder}\" \"C:\\Users\\<you>\\OneDrive\\context\\finance-models-context.txt\" finance_dbt/models --once",
        "isAsync": true
      }
    ]
  }
}
```

### 5. finance_dbt is its own git project

Use this if `.git` is inside `finance_dbt` and not in a folder above it. Open `finance_dbt` in VS Code. The script's first argument must always be the folder that contains `.git`.

```json
{
  "emeraldwalk.runonsave": {
    "commands": [
      {
        "match": "[\\\\/]models[\\\\/]",
        "cmd": "python \"c:\\code\\skills\\tools\\combine_context.py\" \"${workspaceFolder}\" \"C:\\Users\\<you>\\OneDrive\\context\\finance-models-context.txt\" models --once",
        "isAsync": true
      }
    ]
  }
}
```

To include more folders, list them before `--once` (for example `models macros`) and widen `match` to `[\\\\/](models|macros)[\\\\/]`.

## What goes into the file

- Tracked files and new files that git doesn't ignore. `.gitignore` rules apply, including nested ones.
- Left out: binary and non-UTF-8 files (listed at the top of the output), the output file itself, and files whose names suggest secrets (`.env`, `*.key`, `*.pem`, `*.p12`, `*.pfx`, `profiles.yml`, `*keyfile*.json`, `*credentials*.json`).
- The name check does not find passwords or keys written inside other files. Review the output once before sharing it, especially with the whole-folder configuration.

## What does not trigger a rebuild

Run on Save reacts only to saves in VS Code. Deleting or renaming files, `git pull`, switching branches and edits made in other programs change nothing until your next save. After those, save a file in the watched folder, or run the command yourself from the project root:

```powershell
python c:\code\skills\tools\combine_context.py . "C:\Users\<you>\OneDrive\context\finance-models-context.txt" finance_dbt/models --once
```

Without `--once` the script keeps running and checks for changes every 2 seconds, or every N seconds with `--interval N`.

## Troubleshooting

| Problem | Check |
|---|---|
| No output file | Open the **Output** panel and choose **Run On Save** to read the error |
| `python` is not recognised | Use the full path to `python.exe` in `cmd` |
| "is not the root of a git repo" | Open the folder that contains `.git`, or use configuration 5 |
| "is not a folder inside" | The folder names in `cmd` must match your project |
| Nothing happens on save | The folder names in `match` must match your project |
| File unchanged | It is rewritten only when its content changes |

`.vscode/settings.json` now contains paths from your machine. Don't commit it if others share the project.
