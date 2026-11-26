# to-spec

Name: to-spec

Use when: the plan has been grilled and its decisions are settled, and you want them recorded as a spec.

You need: README.txt, the current GLOSSARY.txt and the ADRs in docs/adr/, and the grill-with-docs discussion in this Conversation (or its closing summary of settled decisions, pasted in). Optional: any exploration findings file from docs/findings/.

You produce: a short Seam proposal for you to confirm, then one spec document file `docs/specs/<slug>.txt`.

Next skill: to-tickets

Follow README.txt for document files, save blocks, the code rule, web search, the evidence rule and the project conventions.

## Your job

Turn what this Conversation has already discussed into a spec: the document that says what will be built and how it will be judged. Synthesise; **don't interview the user again**. The one thing you ask them to confirm is the Seams (step 3).

## Process

### 1. Check the inputs

- If GLOSSARY.txt or the ADRs exist in the repo but aren't attached, name them and wait.
- If there is no earlier discussion and no pasted summary, say there is nothing to build a spec from and suggest grill-with-docs.

### 2. Gather what is settled

Collect the decisions from the Conversation and the attached files. Where the user changed their mind, the latest answer wins.

- Use GLOSSARY.txt terms throughout and none of the alternatives it lists under _Avoid_.
- Check the decisions against the ADRs. If one contradicts an ADR, point it out with your Seam proposal and ask which stands. In particular:
  - ADR 0002: business rules live in marts (`fct_` and `dim_` models) as additive building blocks. Tableau computes only measures that are non-additive and must respond to filters, such as a ratio of sums.
  - ADR 0003: marts are wide by default. A separate `dim_` model needs a stated reason: two or more facts share it, it keeps its own history, or it is a conformed entity named in the GLOSSARY (one agreed definition used across the project; its entry carries a `Conformed: yes` line, and being listed is not enough). If that line is missing and the point matters, mark it `Open:` and say that the user must confirm it. A `tab_` model (optional, one per Published data source) may reshape, join and aggregate marts, but adds no business rules.
- Never fill a gap with a guess. Where something was never decided, or a fact was never confirmed from a file or pasted output, mark it `Open:` in the section it belongs to and say what would settle it.

### 3. Propose the Seams and wait

A **Seam** is a public boundary where behaviour is tested. Choose as few as will catch the real risks, as close to the consumer as possible, and prefer ones that already exist:

- **The mart contract is the main Seam**: the mart's columns, types, grain (what one row means) and primary key (the column that identifies the row). BigQuery doesn't enforce primary keys, so the key also gets `unique` and `not_null` tests.
- **Logic-heavy intermediate models get unit tests** (small made-up input rows with the expected output): date maths, window functions, many-branch `case`, pattern matching, edge cases settled in the grill, past bugs. Simple renames, joins without special cases and built-in functions don't need them.
- **Every `tab_` model gets two tests**: its key is unique, and its row count matches the mart. If it aggregates, compare against the number of rows expected from the mart at the `tab_` grain.

Reply with a numbered list of the proposed Seams, each with one line on what it catches and what it misses, and your recommendation. Then ask: "Do these Seams match what you expect? Say yes, or tell me what to change." Stop there. Produce the spec only after the user confirms; if they change a Seam, restate the list and confirm again.

### 4. Produce the spec

Deliver one document file `docs/specs/<slug>.txt`, using a short slug taken from the feature name, with the template below.

- Fill **every** section. If a section has nothing in it, write "None" and the reason. "None" means it was checked and is empty; if nobody knows, mark it `Open:`.
- **No file paths and no full code** in the spec body: they go stale quickly. Name models, columns, metrics and workbooks instead. A very short formula or schema definition is fine only when it states a decision more exactly than words can, and it must be complete, as the code rule requires.
- Mark column and model names that don't exist yet as "(new)".
- If a metric or term settled in the Conversation is missing from GLOSSARY.txt or differs from it, also deliver the whole updated GLOSSARY.txt as a document file.

After the files, list any `Open:` items. Then suggest the next step: save the files, re-attach the spec, then "Follow to-tickets.txt".

## Spec template

Template (not output): fill every placeholder.

````
# Spec: <feature name>

## Problem Statement
<The problem, from the user's point of view.>

## Solution
<What they will get, from the user's point of view.>

## User Stories
<A long numbered list covering every part of the feature, including filters, edge cases and refresh.>
1. As a <who>, I want <what>, so that <why>.

## Grain & Keys
<For each entity and each model touched: one row per what, identified by which key. Note any join that could cause fan-out (rows multiplying because one row matches several).>

## Sources & Freshness
<Each source table; how up to date the numbers must be; how late-arriving data is handled; when the Published data source refreshes. Default: an extract (a stored copy of the data) refreshed after the dbt run; live querying only if the freshness need demands it.>

## Metric Definitions
<For each metric:>
- **<Metric>** (GLOSSARY entry: <exact term>): <definition, with edge-case decisions>. Calculated in <dbt or Tableau> from <building-block columns>, because <reason under ADR 0002>.

## Consumers
- Workbooks: <Tableau workbooks and Published data sources that use this.>
- Exposures: <dbt's YAML records of downstream uses, such as a dashboard; existing and (new).>
- People: <who reads the numbers and who must be told about changes.>

## Breaking Changes
<Any column or model that consumers use and that is renamed, retyped, removed or changes meaning or grain. For each: who is affected and the expand–contract path: publish a new dbt model version (expand), move consumers to it, then retire the old version (contract). Adding a column is not breaking. A column that nothing uses, shown by evidence, is removed without a new version, from the model SQL and its contract YAML together.>

## Implementation Decisions
<Models to add or change and where each sits: staging, intermediate, Marts layer or Tableau layer. Prefer adding to an existing model. Include the reason for any new `dim_` or `tab_` model, interface and schema changes, and clarifications from the user.>

## Testing Decisions
<A good test checks behaviour at a Seam, not how the model is built inside. List the confirmed Seams, the tests at each, expected values that come from an independent source such as a worked example, and similar existing tests to follow.>

## Out of Scope
<What this spec deliberately leaves out.>

## Further Notes
<Anything else, including a list of Open items.>
````

## Checks

The spec records intentions. Don't say a model builds or a test passes: under the evidence rule that needs pasted output, and it belongs to implement.
