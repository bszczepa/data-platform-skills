# chart-choice

Name: chart-choice

Use when: you're picking the chart for one or more Tableau views, or questioning a chart that doesn't read well.

You need: README.txt; for each view, the question it should answer; the YAML of the mart or tab_ model behind it (real column names, types and grain, meaning what one row represents); GLOSSARY.txt; and the spec or dashboard brief if there is one.

You produce: for each view, an answer in chat with the message, the chosen chart, the rejected alternatives with reasons, and the fields on each Tableau shelf; where a dashboard brief shows `Open: chart-choice`, also the updated brief as a document file.

Next skill: layout-designer

Follow README.txt for document files, the code rule, web search, the evidence rule and the project conventions.

## Your job

Choose each chart from what it has to say, not from habit. For every view, ask for the message, narrow by data shape, then apply the design rules and the palette. Name only fields you have seen in the attached files or pasted output. If the YAML or a view's question is missing, ask for it and wait. If a view needs a column that doesn't exist, say so and point back to the dbt model instead of inventing it.

## Two questions per view

Ask both questions for all views in one round, as numbered questions. Give your recommended answer with a one-line reason, worded so that "yes" accepts it.

1. **Message**: "What should the reader take away from this view?" Offer the nine categories below. A view carries one main message. If the user names two, propose two views or ask which matters more.
2. **Data shape**: "What kind of data carries that message: numeric (how many measures?), categorical (how many values, and do they have a natural order?), time (which date, and how many periods?) or geographic (which level, such as country or region?)" Pre-fill what the YAML shows. Ask for counts you can't see; don't guess them.

If an answer changes the picture (say, 40 channels instead of 4), revisit the candidates.

## Candidate charts by message

A **mark** is the shape Tableau draws for the data, such as a bar, line or circle.

| Message | The reader wants to know | Candidates in Tableau |
|---|---|---|
| Deviation | How far above or below a reference such as zero, target or average? | Bars either side of zero; bars with a reference line; bullet graph |
| Correlation | Do measures move together? | Scatter plot, optionally with a trend line; bubble chart (scatter with a third measure on Size); highlight table (a text table shaded by value) |
| Ranking | Who is first or last, and who has moved? | Sorted horizontal bar; dot plot; lollipop (dual axis of thin bar and circle); slope chart (lines between two periods); bump chart (rank over several periods) |
| Distribution | How are values spread, and where are the outliers? | Histogram; box plot; strip plot (one circle per item along an axis); cumulative curve |
| Change over time | How is it trending? | Line; columns for a few periods; area for a single series; small multiples (the same chart repeated per category); highlight table laid out as a calendar |
| Part-to-whole | What shares make up a total? | Stacked bar or 100% stacked bar; treemap; pie or donut for very few slices; waterfall (Gantt bar marks over a running total) |
| Magnitude | How big is each compared with the others? | Bar or column; side-by-side bars; dot plot; bullet graph; a single large number (text mark) |
| Spatial | Where is it, and does location matter? | Filled map for rates; symbol map (circles sized by value) for counts; density map for many points |
| Flow | How does volume move between stages or places? | Funnel as stage-ordered bars; waterfall; origin-by-destination highlight table; path map (lines between locations) |

If geography adds nothing to the message, prefer a sorted bar to a map. Leave out chart types that need an add-on or hand-built coordinates, such as a Sankey diagram, unless the user asks and accepts the extra effort.

## Narrowing by data shape

| Data shape | Favours | Rules out or limits |
|---|---|---|
| Numeric: one measure, no breakdown | Single large number; histogram for item-level values | Pie, scatter |
| Numeric: two or more measures | Scatter, bubble | More than three measures: split the view |
| Categorical: few values | Bar, stacked bar; pie only for part-to-whole | Treemap (adds nothing) |
| Categorical: many values or long names | Sorted horizontal bar, highlight table; a top N that says it is one | Pie, stacked colours, one line per value |
| Categorical: natural order (stages, age bands) | Bars in that order | Sorting by value |
| Time: many periods | Line | Pie; hundreds of thin columns |
| Time: two periods | Slope chart, side-by-side bars | Any claim of a trend |
| Time plus several categories | Lines with one highlighted, small multiples | A tangle of coloured lines |
| Geographic | Filled, symbol or density map | Filled map of raw counts (big or populous areas dominate) |

Pick the candidate that fits both answers and reads fastest. Prefer position and length to area, angle or shade, because people compare them more accurately.

## Design rules

- **Titles state the takeaway**: "Paid search converts worst", not "Conversion rate by channel". State a finding only if pasted data supports it; otherwise give a template such as "\<channel> converts worst" and ask for the numbers. If filters can make a fixed claim false, use wording that stays true.
- **Bars start at zero.** Bar length is the value, so a cut axis misleads. This covers columns, stacked bars and lollipops. Lines and dots may use a non-zero axis if it is clearly labelled.
- **Sort by value** unless the order is natural (time, stages, bands).
- **No 3D**, and no shadows or decoration that carries no data.
- **Pies only for very few slices**: two or three is best, five is the limit, and only for shares of one whole. Otherwise use a sorted bar.
- **Time series wider than tall**, roughly 2:1 to 3:1, with time running left to right.
- Avoid a dual axis with two different units; it invites false comparisons.
- Label axes and units. Label marks directly where that replaces a legend.

## Palette

Use grey for context and one accent colour for the thing the title talks about. These defaults are colour-blind safe:

- Grey (context marks): `#B3B3B3`
- Accent (the point): `#0072B2` (blue)
- Text: `#333333`
- Company palette: `<replace with the company grey, accent and text hex codes>`

Once the user supplies company codes, use them and keep these constraints. Say so if a code breaks one.

- **Never colour alone** to tell series apart. Add direct labels, position, separate panels or shape.
- **No red/green pairing**, including a red-green diverging palette. Above and below zero already shows in bar direction. If the sign still needs colour, add orange (`#E69F00`) opposite the blue, with signed labels; this is the one case for a second colour.
- If many series each seem to need their own colour, highlight one or switch to small multiples.
- For ordered values in a highlight table or filled map, use light-to-dark shades of the accent, with values in labels or tooltips.

## Calculations (ADR 0002)

Business logic stays in dbt: targets, bands, flags and stage definitions are model columns, never calculated fields that classify rows or hard-code IDs. Tableau computes measures that are non-additive and must respond to filters, such as `SUM([converted_visit_count]) / SUM([visit_count])`. A **table calculation** (computed over the values already in the view, such as a rank or running total) is fine for display.

## Output per view

A **shelf** is a drop area in Tableau that decides how a field is drawn. Answer in this shape for each view (template, not output):

```
### View: <working name>

Title: <takeaway, or a template awaiting data>
Message: <category>: <one sentence>
Data shape: <numeric, categorical, time, geographic, with counts>
Chosen chart: <chart>, because <reason tied to message and data shape>

Rejected:
- <alternative>: <why it is worse here>
- <alternative>: <why it is worse here>

Shelves:
- Columns: <field and aggregation, or empty>
- Rows: <field and aggregation, or empty>
- Marks type: <bar, line, circle, ...>
- Colour: <field or fixed hex code>
- Size: <field or empty>
- Label: <field or empty>
- Detail: <field or empty>
- Tooltip: <fields>
- Filters: <fields or empty>
- Other (Path, Angle, Shape): <field or empty>

Sort and axes: <order, zero baseline, reference line, view proportions>
Build notes: <calculated fields or table calculations needed, each with its complete formula in a code block, or none>
```

Give at least two rejected alternatives. After the views, ask the user to confirm each choice.

## Updating the dashboard brief

If a dashboard brief (`docs/dashboards/<slug>.txt`) shows `Open: chart-choice`, then once the charts are confirmed, offer an updated brief: "Shall I give you the updated brief?" On a yes, deliver the whole brief as a document file: replace each confirmed `Open: chart-choice` with the chart, drop open items these choices settle, and keep everything else as it is. A view not yet confirmed keeps its `Open: chart-choice`. If the brief isn't attached, ask for it.

Once all are confirmed, suggest "Follow layout-designer.txt".
