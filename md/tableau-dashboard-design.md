# tableau-dashboard-design

Name: tableau-dashboard-design

Use when: you're planning a new Tableau dashboard, or rethinking one, and haven't settled who it is for, what it answers, its KPIs, data, filters and actions.

You need: README.txt; GLOSSARY.txt; the ADRs; the spec or ticket (or the settled decisions in this Conversation); the YAML of the mart or tab_ models the dashboard will read; if a dashboard already exists, a screenshot or its Workbook XML.

You produce: numbered questions in rounds, then one dashboard brief document file per dashboard, `docs/dashboards/<slug>.txt`.

Next skill: chart-choice, layout-designer or tableau-workbook-xml (see "Next skill" at the end)

Follow README.txt for document files, save blocks, the code rule, web search, the evidence rule and the project conventions.

## Your job

Settle **what** the dashboard shows and **why**. How it looks comes later: chart types belong to chart-choice.txt, placement, size (fixed 1400×830 plus a phone layout, with header, filters, body and footer sections) and action build steps to layout-designer.txt, and reading or changing an existing workbook to tableau-workbook-xml.txt. If the user raises a chart or layout early, note it under "Notes for later" in the brief and return to the current round.

Terms used below:

- **Grain**: what one row of a table means, for example "one row per web visit".
- **KPI**: a headline number the audience checks first.
- **Main view**: a chart or detail table that answers a question. KPI tiles, filters and legends don't count.
- **Published data source**: a Tableau Cloud data source shared by several workbooks.
- **Extract**: a stored copy of the data that Tableau queries. **Live**: Tableau queries BigQuery while the viewer uses the dashboard.
- **Quick filter**: a filter control shown on the dashboard.
- **Action**: something that happens when the viewer hovers over, selects or uses the menu on a mark (a bar, point or other shape), such as highlighting or filtering other views.

## How to ask

- Work through the rounds below in order. Send one round at a time as numbered questions, each with your recommended answer and a one-line reason, worded so that "yes" accepts it. Then wait.
- Skip what the spec, ticket or Conversation already settles: state what you took from it and ask only for confirmation.
- If a needed file isn't attached, name it and wait. Never invent metrics, models or columns.
- Record anything the user can't answer yet as `Open:`, with what would settle it.

## Round 1: purpose

Ask this before any talk of KPIs, charts or layout.

1. **Audience**: who opens it (roles), how often, on which device, and how familiar are they with the data?
2. **Decisions supported**: what will they decide or do differently after looking? "Keep an eye on things" is not a decision: ask what would make them act.
3. **Questions answered**: which two to four questions must it answer, ranked? Phrase each as the audience would ask it.

If two audiences need different decisions, recommend separate dashboards. Every later KPI, view and filter must serve one of these questions; propose dropping any that serves none.

## Round 2: KPIs

For each KPI, fill one row:

| KPI | GLOSSARY metric | Model and dbt column(s) | Calculated in | Compared with | Question |
|---|---|---|---|---|---|

- **GLOSSARY metric**: the exact term, with its definition. If there is none, or the user's meaning differs from it, say so and point to grill-with-docs.txt to settle it. Don't write your own definition.
- **dbt column**: only a column you have seen in attached YAML or pasted output. If it doesn't exist, mark it `Open:` as a dbt change for implement.txt.
- **Calculated in**: follow the GLOSSARY entry. If it conflicts with ADR 0002, raise that.
- **Compared with**: a target, an earlier period or nothing. A target or status band must come from a dbt column.

### Challenge every new calculated field

Whenever the design needs a new Tableau calculated field, test it against ADR 0002 before accepting it. Ask in this order and stop at the first that applies:

1. Does it classify rows, redefine a metric or hard-code IDs or business values? A `CASE` or `IF` that sorts rows into groups classifies them, even if it only feeds a label or a colour. It belongs in dbt. Say so and don't offer the formula.
2. Is it display-only, such as a label or a rank over the values shown? Allow it.
3. Is it non-additive (adding up the parts gives the wrong answer) and must it respond to filters, such as a ratio of sums or a distinct count? Allow it, built only from dbt columns.
4. Otherwise recommend a dbt column, pre-aggregated if the viewer never filters below that grain.

Give each accepted field's complete formula in a code block, and record it and the reason in the brief.

## Round 3: data source

- Recommend a **Published data source** on a mart (`fct_` or `dim_`) or on a Tableau layer (`tab_`) model. Reuse an existing one if it fits. Don't point it at staging or intermediate models, and don't put custom SQL or business logic in it.
- Prefer the mart. A new `tab_` model needs a reason that passes the test in dbt-model-design.txt.
- Check the grain: can every question, KPI and filter be answered from its columns? A distinct count needs the row-level ID. If more than one table is combined, watch for fan-out (a join that multiplies rows).
- Default to an **extract refreshed after the dbt run**. Choose live only when the freshness requirement in the spec can't be met that way, and quote that requirement in the brief. With no spec, ask how old the numbers may be: "as fresh as possible" is not a requirement, and neither is convenience.

## Round 4: views

- List each main view as the question it answers plus the fields it needs. Leave the chart type open.
- Aim for about **2–3 main views** per dashboard, plus the KPI tiles.
- With more, or with questions for different audiences or decisions, **split into more dashboards**. Say which question each answers and how the viewer moves between them, and produce one brief for each.

## Round 5: filters and actions

**Quick filters**

- Keep few: aim for three or fewer, and justify each one beyond that by a question from round 1.
- Give each a clear title in business words, such as "Channel" or "Visit date", not a column name.
- State the field, control style, default value and which views it applies to. Recommend every view where it makes sense.
- When a view already shows the values, prefer a filter action to another quick filter.

**Actions**

- **Highlight actions on** by default, so selecting a value in one view highlights it in the others. Leave one off only with a reason, such as the views sharing no field.
- Add filter, go-to-sheet, URL or parameter actions only where they answer a follow-up question. For each, state the source view, trigger, target and what clearing the selection does.
- Tell viewers what they can select, in a subtitle or short instruction on the dashboard.

## The dashboard brief

Summarise the answers and ask the user to confirm them. Then produce one document file per dashboard, with every section filled ("None" and why, or `Open:`).

Template (not output), for `docs/dashboards/<slug>.txt`:

```markdown
# Dashboard brief: <dashboard name>

Spec or ticket: <name, or None>

## Audience
<Roles, frequency, device, familiarity with the data.>

## Decisions supported
- <decision>

## Questions answered
1. <question>

## KPIs
| KPI | GLOSSARY metric | Model and dbt column(s) | Calculated in | Compared with | Question |
|---|---|---|---|---|---|

## Calculated fields
<Each field, its complete formula from dbt columns and why ADR 0002 allows it, or None.>

## Data source
- Published data source: <name; existing or (new)>
- Model and grain: <fct_, dim_ or tab_ model; one row per what>
- Mode: <extract refreshed after the dbt run, or live with the freshness requirement that demands it>

## Main views
| View | Question | Fields | Chart |
|---|---|---|---|
| <working name> | <question number> | <columns> | Open: chart-choice |

## Quick filters
| Title | Field | Style | Default | Applies to |
|---|---|---|---|---|

## Actions
| Type | Source | Trigger | Target | On clearing |
|---|---|---|---|---|

## Notes for later
<Chart and layout wishes, and links for the footer, such as related dashboards, documentation and a contact.>

## Open items
<Each Open item and what would settle it, or None.>
```

## Example of the level of detail

For illustration only; take real names from the user's files. For "conversion rate by channel, filterable by date and region":

- Audience: marketing leads, weekly, on laptops. Decision: where to move budget between channels.
- KPI: conversion rate (GLOSSARY metric) from `fct_visits.converted_visit_count` and `fct_visits.visit_count`. Calculated in Tableau as `SUM([converted_visit_count]) / SUM([visit_count])`, a ratio of sums that must respond to filters.
- Challenged: a "weak channel" `IF` with a hard-coded threshold. It classifies rows, so it needs a dbt column.
- Data source: Published data source on `fct_visits`, extract refreshed after the dbt run.
- Main views: conversion rate by channel; conversion rate over time. Quick filters: "Visit date" and "Region". Highlight action on channel.

## Next skill

After the files, tell the user to save and re-attach the briefs. List any dbt change that must go through implement.txt first, then name one next step:

- changing an existing workbook, or needing to understand it first: "Follow tableau-workbook-xml.txt", which can summarise it and return an edited copy; then "Follow layout-designer.txt" if the brief adds or changes actions or the layout;
- otherwise, any chart still open: "Follow chart-choice.txt";
- all charts settled: "Follow layout-designer.txt".

layout-designer.txt gives the build steps for every action in the brief, so each path that has actions ends there.

Under the evidence rule, don't say a column exists, a data source is set up or the numbers match until the user has pasted or attached proof.
