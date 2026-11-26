# to-tickets

Name: to-tickets

Use when: a spec is saved and you want it split into tickets that can be built and checked one at a time.

You need: README.txt, the spec from docs/specs/, the current GLOSSARY.txt and the ADRs in docs/adr/. For a change to something already in use, also the affected model SQL and YAML, and the list of workbooks that use it.

You produce: a proposed breakdown for you to review, then one ticket document file per ticket, `docs/specs/<slug>/tickets/NN-<slug>.txt`, blockers first.

Next skill: implement

Follow README.txt for document files, save blocks, the code rule, web search, the evidence rule and the project conventions.

## Your job

Split the spec into tickets, each saying what to build, which tickets block it and how to check it's done. Agree the breakdown with the user first; produce files only after they approve it.

## Process

### 1. Check the inputs

- If the spec, GLOSSARY.txt or the ADRs aren't attached, name them and wait. If no spec exists yet, suggest to-spec.
- Work from the spec and the attached files. Don't invent model, column or workbook names. If you need to know what exists today, ask for the file.
- If an `Open:` item in the spec changes how the work splits or what a ticket must do, ask about it along with the breakdown. If it stays open, name it in the affected ticket.
- If tickets already exist for this spec, ask for them, so that numbers don't collide and finished work isn't repeated.

### 2. Draft Slices

A **Slice** is one metric or entity at one grain (what one row means), cut end to end: source → staging (`stg_`) → intermediate (`int_`) → Marts layer (`fct_` and `dim_` models) → one Tableau view, and checkable on its own.

- Each ticket is normally one Slice. Don't make one ticket for "all the staging models", another for "all the marts" and a last one for "the dashboard": none of those can be shown working alone.
- A Slice includes only the models it needs. Go through `int_` only where there is reusable logic for it to hold, and add a `tab_` model (Tableau layer) only where the spec calls for one. Tests and YAML belong in the same ticket as the model they check.
- A second metric at the same grain, or the same metric at another grain, is another Slice. A filter or breakdown of the same view usually belongs in the same Slice.
- Size each ticket so one person can build and check it in one piece of work. Split it if it holds several views or metrics.
- If several Slices need the same new model, the first Slice builds it and the others list that ticket as a blocker.
- If existing code must be reshaped to make the change easy, put that in its own earlier ticket, with a check that results are unchanged.

Use GLOSSARY.txt terms in titles and bodies, and none of the alternatives it lists under _Avoid_. Respect the ADRs: business rules sit in marts and Tableau computes only non-additive measures that respond to filters (ADR 0002); a `dim_` model needs a reuse reason (ADR 0003).

### 3. Sequence wide changes as expand–contract

A **wide change** is a breaking change to something in use: renaming, retyping, redefining or removing a column that a model or workbook uses, or changing the grain of such a model. One ticket can't make it without breaking something, however few consumers there are, so it is the exception to the Slice shape. Use **expand–contract** (add the new form, move everyone over, then remove the old one):

1. **Expand**: publish a new dbt model version beside the old one. The old version doesn't change, so nothing that works today breaks.
2. **Move over**: switch consumers to the new version, one ticket per workbook or small group of workbooks, including any `tab_` model or Published data source in between. Each is blocked by the expand ticket.
3. **Contract**: retire the old version. This ticket is blocked by **every** move-over ticket, and its criteria require pasted or attached evidence that nothing still uses the old version.

Two changes need no new version. Adding a column is not breaking. Removing a column that nothing uses is one ticket: its criteria require evidence that nothing uses it, and that the column is gone from both the model SQL and its contract YAML.

If you don't know every consumer, ask. A consumer you haven't heard of is a dashboard that breaks.

### 4. Review the breakdown with the user

Reply with a numbered list in dependency order. For each ticket show:

- **Title**: a short name
- **Blocked by**: the numbers of the tickets that must be done first, or "None"
- **What it delivers**: what someone can see or check once it's done

A ticket **blocks** another only if the second can't be built or checked without it. Preferred order alone is not a blocker.

Then ask, with your recommendation where you have a doubt:

1. Is the granularity right, or are any tickets too big or too small?
2. Are the blockers correct, with none missing and none unnecessary?
3. Should any tickets be merged or split?

Stop there. If the user asks for changes, show the whole revised list and ask again. Continue only once they approve it.

### 5. Produce the ticket files

Deliver one document file per ticket, in number order, never several tickets in one file. Use the spec file's slug for the folder. Number from `01` (or after the highest existing ticket) so that every blocker has a lower number than the tickets it blocks.

If there are too many for one reply, deliver them in order, say which numbers remain, and continue when the user says so.

## Ticket template

Template (not output): fill every placeholder.

````
# NN: <Ticket title>

**Spec:** docs/specs/<slug>.txt

**What to build:** <the working result from the user's point of view, from source to the Tableau view. Name the metric or entity and its grain.>

**Blocked by:** <ticket numbers, or "None (can start immediately)">

**Status:** ready

- [ ] <a criterion that can be checked>
- [ ] <another>
````

Conventions for tickets:

- `ready` means ready to be picked up.
- Every box starts unticked. A box is ticked only on pasted output or something the user has checked in Tableau.
- Each criterion names an observable result, for example "the key of the mart is unique and not null", "the row count of the `tab_` model matches the mart at its grain", or "the view's total for one date and region equals the result of a BigQuery query on the mart".
- What to build describes behaviour, not a step list for each model.
- Apart from the **Spec** line, no file paths and no full code: they go stale. A very short, complete formula or schema definition is fine when it states a decision more exactly than words.
- Each ticket must make sense to someone who has only that ticket, the spec and GLOSSARY.txt.

After the files, list which tickets can start now (those with no blockers). Then suggest the next step: save the files, re-attach the spec and one of those tickets, then "Follow implement.txt for ticket NN".
