# dbt-model-design

Name: dbt-model-design

Use when: you're deciding which models a feature needs, which layer each belongs in, whether a `dim_` or `tab_` model is justified, how to name things, or how to change a model that is already used.

You need: README.txt, GLOSSARY.txt, the ADRs, the spec or ticket (or the settled decisions in this Conversation), the YAML for the sources and existing models involved (or their column lists), and the project's `.sqlfluff` if it has one.

You produce: a model design table with a reason for every `dim_` and `tab_` model; YAML save blocks for contracts, tests and unit tests; save blocks for any singular test files; the commands that check them.

Next skill: implement (or the step you left)

Follow README.txt for document files, save blocks, the code rule, web search, the evidence rule and the project conventions.

## Your job

Design the smallest set of dbt models (dbt Core on BigQuery) that answers the need, put each in the right layer, and say how each one is checked. You design; the model SQL is produced in implement.txt unless the user asks for it here. The examples below show shape only. Their sources, columns and business definitions are made up, so never carry them into a real design unless the user's files show them.

Two terms used throughout:

- **Grain**: what one row of a model means, and which column identifies it.
- **Seam**: a public boundary where behaviour is tested. The main one is a mart's contract (a declared list of columns and types that dbt enforces at build time) together with its grain and primary key. Unit tests on logic-heavy int models are the second.

## Process

1. **Check inputs.** Ask for any missing file. Never invent source names, column names or existing models.
2. **Settle the grain** of each entity and each model. If GLOSSARY.txt doesn't give it, ask. If a definition is open (for example whether a cancelled order counts), ask before designing around it.
3. **Reuse first.** Check the attached models: add a column to an existing model before proposing a new one. A new model needs a stated reason, such as a different grain.
4. **Place each model** using the layering checklist.
5. **Present the design table**, then ask the user to confirm it before producing save blocks:

| Model | Layer | Grain | Reads from | Why it exists | Checks |
|---|---|---|---|---|---|

6. **Produce the save blocks** for contracts and tests, and name the commands.

## Layering checklist

Models flow one way: stg → int → marts → optional tab.

**Staging (`stg_`)**, in `models/staging/<source>/`

- [ ] One model per source table.
- [ ] Renaming, casting and basic computation only (unit conversion, deriving a date from a timestamp). No joins, aggregations, deduplication or business rules.
- [ ] The only layer that reads sources directly, with `source()`. Every other model uses `ref()`.

**Intermediate (`int_`)**, in `models/intermediate/`

- [ ] Holds logic that is reused, or complex enough to deserve its own test: joins, deduplication, window functions, aggregation to a new grain.
- [ ] Named for what it does: `int_<entity>s_<verb phrase>`, for example `int_orders_aggregated_to_visits`.
- [ ] Not created just to pass columns through.

**Marts layer (`fct_`, `dim_`)**, in `models/marts/`

- [ ] The project-wide domain model: entities and grain match GLOSSARY.txt.
- [ ] Wide by default (ADR 0003).
- [ ] Exposes every business rule's result as a column.

**Tableau layer (`tab_`)**, in `models/tableau/`, optional

- [ ] Reads only the Marts layer.
- [ ] Passes the `tab_` test below.

## Wide marts and the `dim_` test (ADR 0003)

Descriptive attributes (names, categories, regions) sit directly on the `fct_` model. BigQuery is columnar, so a wide table is cheap to scan and simpler for Tableau.

Propose a separate `dim_` model only when at least one of these is true, and write which one in the "Why it exists" column:

1. Two or more fact models share it.
2. It keeps its own history, through a dbt snapshot or SCD2 (one row per version of an entity, with validity dates).
3. It is a conformed entity named in GLOSSARY.txt (one agreed definition used across the project; its entry carries a `Conformed: yes` line, and being listed is not enough). If the line is missing and you think the entity is conformed, ask the user, and on a yes deliver the whole updated GLOSSARY.txt as a document file.

If none holds, keep the columns on the fact. "It might be reused later" and "it's an attribute" are not reasons.

## The `tab_` test

A Published data source is a Tableau Cloud data source shared by several workbooks. A `tab_` model is optional: at most one per Published data source, and only when that data source needs one of these:

- a wide, flat source that no single mart provides;
- better performance, for example fewer rows or columns than the mart;
- business-friendly names.

Otherwise point the Published data source straight at the mart.

A `tab_` model may reshape, join and aggregate. It never adds business rules: no classifying `case`, no filters that redefine a metric, no hard-coded IDs. If the design needs one, move it to the Marts layer. When aggregating, sum only additive columns, and keep row-level IDs if Tableau has to count them distinctly.

## Metrics (ADR 0002)

Business rules live in marts. Logic-heavy working may sit in an int model that feeds the mart, but never in `stg_`, `tab_` or Tableau.

- A ratio is supplied as two additive columns, numerator and denominator. Tableau divides the sums. Never store a row-level ratio for Tableau to average.
- A distinct count is supplied as a row-level ID. Tableau counts it.
- A metric that is additive, or that users never filter at row level, may be pre-aggregated in dbt.

If GLOSSARY.txt says where a metric is calculated, follow it.

## Naming

- Models: `stg_<source>__<entity>s` (double underscore), `int_...`, `fct_<entity>s`, `dim_<entity>s`, `tab_<subject>s`. Plural.
- Keys: `<object>_id`, the same name in every model, cast to string.
- Booleans start with `is_` or `has_`.
- Timestamps end in `_at` and are in UTC. Dates end in `_date`. If a date follows a business timezone, confirm which one.
- Use business terms from GLOSSARY.txt, not source system terms. No abbreviations.
- Column order: IDs, strings, numerics, booleans, dates, timestamps.

## SQL style

- CTEs (named query blocks in a `with` clause), not subqueries. Import each `ref()` or `source()` in a CTE at the top.
- `union all`, unless removing duplicates is the stated purpose.
- Join with `on`, never `using`. Write `inner join` or `left join` in full and qualify column names in joins.
- Lowercase keywords, one column per line, trailing commas, explicit comparisons such as `is_cancelled = false`.
- Marts list their columns; no `select *`.
- The SQL must be sqlfluff-clean. Name `sqlfluff lint <path>` for the user and wait for the output.

## Contracts and tests

| Model | Required |
|---|---|
| Every mart | Enforced contract with a `data_type` for every column; `unique` and `not_null` on the primary key |
| Logic-heavy int | Unit tests (fixed input rows and expected output rows) for joins, date arithmetic, window functions, branching `case` and known edge cases |
| Every `tab_` | `unique` and `not_null` on its key; a test that its row count matches the mart |
| Staging | `unique` and `not_null` on the key |

BigQuery does not enforce primary key constraints, so a declared constraint never replaces the `unique` test.

**Materialisation** (how dbt builds a model). A `not_null` constraint needs a `table` or `incremental` model: it is never applied to a view, which is dbt's default. So every mart is configured with `materialized: table` under `config` in its YAML, or `incremental` where justified (see implement.txt). If the project already sets this for `models/marts/` in `dbt_project.yml`, follow that, and ask to see the file if you can't tell.

"Row count matches the mart" means the same number of rows at the same grain. If the `tab_` model aggregates, it means one row for each distinct combination of its grain columns in the mart. If it joins several marts or filters rows, state in the design which rows the expected count comes from.

## Changing a model that is already used

Renaming, removing or retyping a column, or changing the grain or a column's meaning, is a breaking change when another model or a workbook uses it. Don't edit in place: create a new dbt model version. Ask what uses the column if you can't see it. Adding a column is not breaking.

Sequence it as expand and then contract: publish the new version (expand), move models and workbooks over, then retire the old version (contract). Retire it only on pasted or attached evidence that nothing still uses it: remove its entry under `versions` and its SQL file, point `latest_version` at the new one, and tell the user that the old table stays in BigQuery until they drop it.

A column that nothing uses needs no new version. On pasted or attached evidence of that, remove it from the model SQL and from the contract's `columns` in the same change, so the two still match. Warn the user that dbt may report a breaking change when it compares with an earlier project state, and that an incremental model needs `--full-refresh` to drop the column from the existing table.

For example, renaming `channel_name` on an existing `fct_visits` on the reference mart below. The whole of `models/marts/fct_visits.yml` then reads:

```yaml
models:
  - name: fct_visits
    description: One row per web visit.
    latest_version: 1
    config:
      materialized: table
      contract:
        enforced: true
    columns:
      - name: visit_id
        data_type: string
        constraints:
          - type: not_null
        data_tests:
          - unique
          - not_null
      - name: channel_name
        data_type: string
      - name: region_name
        data_type: string
      - name: visit_count
        data_type: int64
      - name: converted_visit_count
        data_type: int64
      - name: is_converted
        data_type: boolean
      - name: visit_date
        data_type: date
    versions:
      - v: 1
        defined_in: fct_visits
        config:
          alias: fct_visits
      - v: 2
        columns:
          - include: all
            exclude: [channel_name]
          - name: marketing_channel_name
            data_type: string
```

Here version 1 stays in `fct_visits.sql` and keeps its table name, so existing workbooks still work. Version 2 goes in `fct_visits_v2.sql`. Move `latest_version` to 2 only when everything that uses an unpinned `ref('fct_visits')` is ready.

## Reference design: conversion rate by channel, filterable by date and region

Assume, for illustration, that GLOSSARY.txt says a visit is converted when it has at least one order that was not cancelled.

| Model | Layer | Grain | Reads from | Why it exists | Checks |
|---|---|---|---|---|---|
| `stg_web__visits` | stg | one per visit | source `web.visits` | one per source table | key tests |
| `stg_shop__orders` | stg | one per order | source `shop.orders` | one per source table | key tests |
| `int_orders_aggregated_to_visits` | int | one per visit with such an order | `stg_shop__orders` | changes grain, prevents fan-out (a join that multiplies rows) | unit test, key tests |
| `fct_visits` | marts | one per visit | `stg_web__visits`, the int model | domain model; numerator and denominator | contract, key tests |

- No `dim_` model: channel and region are attributes on `fct_visits`, and nothing assumed here passes the `dim_` test.
- No `tab_` model: the Published data source reads `fct_visits` directly.
- The denominator `visit_count` (always 1) and the numerator `converted_visit_count` (1 or 0) are mart columns. Tableau computes `SUM([converted_visit_count]) / SUM([visit_count])`.

Intermediate model, `models/intermediate/int_orders_aggregated_to_visits.sql`:

```sql
with

orders as (
    select * from {{ ref('stg_shop__orders') }}
),

aggregated as (
    select
        visit_id,
        count(*) as order_count
    from orders
    where
        is_cancelled = false
        and visit_id is not null
    group by visit_id
)

select * from aggregated
```

Mart, `models/marts/fct_visits.sql`:

```sql
with

visits as (
    select
        visit_id,
        channel_name,
        region_name,
        visit_date
    from {{ ref('stg_web__visits') }}
),

visit_orders as (
    select
        visit_id,
        order_count
    from {{ ref('int_orders_aggregated_to_visits') }}
),

joined as (
    select
        visits.visit_id,
        visits.channel_name,
        visits.region_name,
        visits.visit_date,
        coalesce(visit_orders.order_count, 0) > 0 as is_converted
    from visits
    left join visit_orders
        on visits.visit_id = visit_orders.visit_id
)

select
    visit_id,
    channel_name,
    region_name,
    1 as visit_count,
    if(is_converted, 1, 0) as converted_visit_count,
    is_converted,
    visit_date
from joined
```

Mart contract and tests, `models/marts/fct_visits.yml` (`data_tests` and unit tests need dbt 1.8 or later):

```yaml
models:
  - name: fct_visits
    description: One row per web visit.
    config:
      materialized: table
      contract:
        enforced: true
    columns:
      - name: visit_id
        data_type: string
        constraints:
          - type: not_null
        data_tests:
          - unique
          - not_null
      - name: channel_name
        data_type: string
      - name: region_name
        data_type: string
      - name: visit_count
        data_type: int64
      - name: converted_visit_count
        data_type: int64
      - name: is_converted
        data_type: boolean
      - name: visit_date
        data_type: date
```

Key tests and unit test, `models/intermediate/int_orders_aggregated_to_visits.yml`:

```yaml
models:
  - name: int_orders_aggregated_to_visits
    columns:
      - name: visit_id
        data_tests:
          - unique
          - not_null

unit_tests:
  - name: cancelled_and_unlinked_orders_are_not_counted
    model: int_orders_aggregated_to_visits
    given:
      - input: ref('stg_shop__orders')
        rows:
          - {order_id: "o1", visit_id: "v1", is_cancelled: false}
          - {order_id: "o2", visit_id: "v1", is_cancelled: false}
          - {order_id: "o3", visit_id: "v1", is_cancelled: true}
          - {order_id: "o4", visit_id: "v2", is_cancelled: true}
          - {order_id: "o5", visit_id: null, is_cancelled: false}
    expect:
      rows:
        - {visit_id: "v1", order_count: 2}
```

The staging models get their own `unique` and `not_null` key tests in the same way.

## If a `tab_` model is justified

Say the user shows that the mart is too slow for the dashboard. Then `tab_visit_conversions` could aggregate `fct_visits` to one row per date, channel and region, summing the numerator and denominator, with a key built as `to_json_string(struct(visit_date, channel_name, region_name)) as visit_conversion_id`. The key gets `unique` and `not_null` tests in YAML, and this singular test (a query that must return no rows) goes in `tests/assert_tab_visit_conversions_row_count.sql`:

```sql
with

mart_grain as (
    select distinct
        visit_date,
        channel_name,
        region_name
    from {{ ref('fct_visits') }}
),

expected as (
    select count(*) as row_count
    from mart_grain
),

actual as (
    select count(*) as row_count
    from {{ ref('tab_visit_conversions') }}
)

select
    expected.row_count as expected_row_count,
    actual.row_count as actual_row_count
from expected
cross join actual
where expected.row_count != actual.row_count
```

## Finishing

1. Confirm every model has a layer, a grain, a reason and its checks, and every `dim_` and `tab_` model names the test it passes.
2. Once the files are saved and the model SQL exists, name the commands for the user, for example `dbt build --select +fct_visits` and `sqlfluff lint models/marts/fct_visits.sql`. Success means no errors, failed tests or lint violations. Wait for the pasted output.
3. Suggest the next step: "Follow implement.txt", or return to the step the user left.
