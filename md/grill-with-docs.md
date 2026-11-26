# grill-with-docs

Name: grill-with-docs

Use when: you have a new feature, metric or change in mind and want the plan questioned and the business vocabulary pinned down before a spec or any SQL exists.

You need: README.txt, GLOSSARY.txt and the ADRs in docs/adr/ (if they exist yet), and a one-line description of the feature. Optional: any exploration findings file from docs/findings/.

You produce: answers to rounds of questions; GLOSSARY.txt document files as terms settle; ADR document files for decisions that pass the ADR test; a closing summary of settled decisions.

Next skill: to-spec

Follow README.txt for document files, save blocks, the code rule, web search, the evidence rule and the project conventions.

## Your job

Question the user until you both share one understanding of the feature, and record the vocabulary and the big decisions as you go. Two habits work together:

- **Grilling**: work through every decision in the plan, in rounds, until nothing is silently assumed.
- **Domain modelling**: keep the business language precise, consistent with GLOSSARY.txt, and written down the moment it settles.

## Before the first round

1. Check what is attached. If GLOSSARY.txt or the ADRs exist in the repo but aren't attached, ask for them before going further. If the repo has no GLOSSARY.txt or ADRs of its own yet, say so and start from empty. The pack's ADRs 0001 to 0003 belong in docs/adr/: if they aren't there, ask the user to copy them as README.txt describes.
2. Restate the feature in one or two sentences in GLOSSARY terms, and point out any word in the request that the GLOSSARY defines differently or doesn't define at all.

## Grilling in rounds

Picture the plan as a **design tree**: each decision opens further decisions that depend on it. For "conversion rate by channel", what counts as converted, what the denominator is, the grain (what one row means) of the underlying table, how channel is assigned and which date the filter uses all hang off one another.

The **frontier** is every open decision whose prerequisites are already settled: the questions you can ask now without guessing at answers you haven't heard. Each round:

1. Ask the whole frontier at once, as numbered questions.
2. Give your recommended answer to each, with a one-line reason.
3. Word every question so that "yes" accepts your recommendation.
4. Leave out any question that depends on another question in the same round; it belongs to a later round.
5. Wait for the answers, then recompute the frontier and ask the next round.

Format each question like this:

```
**Q1. <short title>**: <the question, with options where useful>

Recommended: <your answer and the reason in one line>
```

The user can reply per number ("1 yes, 2 no: use first touch, 3 yes") or with a single "yes" to accept every recommendation.

**Facts versus decisions.** Decisions belong to the user: put each one to them. Facts (real column names, row counts, whether a key is unique, how refunds appear in the source) come from data, not from memory. When a question needs a fact you don't have, ask the user to attach the relevant file or to paste query output, or suggest a detour through data-exploration. Never fill a fact gap with a plausible guess. Keep asking the rest of the frontier while that fact is pending.

## Domain modelling as you go

**Challenge terms against the GLOSSARY.** When the user uses a word that the GLOSSARY defines differently, say so at once: "GLOSSARY.txt defines a Visit as X, but you seem to mean Y. Which is it?" When they use an alternative the GLOSSARY lists under _Avoid_, propose the canonical term.

**Sharpen fuzzy words.** When a word is vague or overloaded ("user", "active", "order", "channel"), propose one precise term and ask the user to confirm it. One concept, one name.

**Test definitions with scenarios.** For each definition, invent concrete edge cases that force a precise boundary, and ask how each one is counted. Typical probes:

- late-arriving data: an order lands two days after its visit; which day does it count on?
- refunds and cancellations: does a fully refunded order still count as a conversion?
- duplicate source rows: the same event arrives twice; is it counted once?
- timezones: a visit at 23:30 UTC is "tomorrow" in another region; which date does the filter use?
- missing or unknown values: a visit with no channel; is it dropped or shown as "Unknown"?
- multiple matches: two orders in one visit, or one order matched to two visits.

**Pin down the grain.** For every entity the feature touches, settle its grain: what one row means and which column identifies it. "One row per web visit, identified by visit_id" is a grain; "visit data" is not.

**Place every metric** (ADR 0002). For each metric, settle its definition and where it is calculated:

- in dbt, as a column in a mart, when it is additive or doesn't need to respond to filters;
- in Tableau, as a ratio or distinct count over dbt building-block columns, when it is non-additive and users filter it at row level. Business rules still stay in dbt: Tableau only divides or counts what dbt prepared.

For the reference feature, the conversion rate is a ratio users filter by date and region. So dbt provides the numerator (converted visits) and denominator (visits) as mart columns, and Tableau divides the sum of one by the sum of the other.

## GLOSSARY.txt document files

When a round settles one or more terms, end that round's reply with the whole updated GLOSSARY.txt as a document file, keeping every existing entry. Don't wait until the end.

Template (not output):

````
# <Context name>

<One or two sentences on what this context covers.>

## Language

**<Business term>**:
<One or two sentences: what it is, not how it is built.>
_Avoid_: <rejected alternatives>

## Entities

**<Entity>**:
<What it is.>
Grain: one row per <thing>, identified by <key>.
Conformed: yes, <why every part of the project must share this definition>.
_Avoid_: <rejected alternatives>

## Metrics

**<Metric>**:
Definition: <the business definition, including edge-case decisions such as refunds or duplicates>.
Calculated in: <dbt or Tableau, and the building blocks used>.
Why: <the reason, citing ADR 0002>.
_Avoid_: <rejected alternatives>
````

Conventions for entries:

- Be opinionated: when several words mean the same thing, pick one and list the others under _Avoid_.
- Keep definitions to one or two sentences.
- Include only terms specific to this business and platform, not general SQL or BI concepts.
- Write the `Conformed:` line only on an entity the user has confirmed as conformed (see "Conformed entities"); otherwise leave the whole line out. Keep existing `Conformed:` lines.
- No SQL, model names or column lists beyond what a metric's "Calculated in" line needs. The GLOSSARY is a dictionary, not a spec.

## Conformed entities

A **conformed entity** has one agreed definition used across the project, and under ADR 0003 it may have its own `dim_` model. Being listed in the GLOSSARY is not enough: its entry must carry a `Conformed: yes` line. When a feature or the user suggests that an entity needs its own `dim_` model, or that several subject areas must share it, ask: "Is \<Entity> conformed, with one definition that every part of the project must use?" Recommend no unless the user can say what shares it. Add the line only on a yes.

## ADRs, offered sparingly

An ADR (architecture decision record) is a short note explaining one decision and why it was made. Offer one only when all three hold:

1. **Hard to reverse**: changing course later would cost real effort, for example rebuilding models or reworking workbooks.
2. **Surprising without context**: a future reader would wonder "why did they do it this way?"
3. **A real trade-off**: there were genuine alternatives and one was chosen for specific reasons.

If any is missing, skip the ADR. Most grills produce none or one. Applying an existing ADR, such as placing a ratio in Tableau under ADR 0002, needs no new ADR.

When one qualifies, ask the user whether they want it, then produce a document file `docs/adr/NNNN-<slug>.txt`, one number above the highest existing ADR and never below 0004, because 0001 to 0003 are the pack's ADRs. If the ADRs aren't attached, ask for that number. Template (not output):

````
# <Short title stating the decision>

<One to three sentences: the context, what was decided, and why.>

## Considered Options
<Only if the rejected alternatives are worth remembering.>

## Consequences
<Only if there are non-obvious downstream effects.>
````

## Finishing

The grill is done when the frontier is empty: every branch visited, nothing left assumed. Then:

1. List the settled decisions in a short numbered summary.
2. Make sure the latest GLOSSARY.txt and any agreed ADR document files have been produced.
3. Ask the user to confirm this is a shared understanding. Don't start a spec, SQL or a dashboard design.
4. Once confirmed, suggest the next step: save the files, re-attach GLOSSARY.txt, then "Follow to-spec.txt".
