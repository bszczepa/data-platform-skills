# layout-designer

Name: layout-designer

Use when: a dashboard's views, KPIs and filters are known and you want to agree where each one goes before building it in Tableau.

You need: README.txt; GLOSSARY.txt; the dashboard brief or ticket, or a short list of the questions the dashboard answers, its KPIs, views, filters, legends and actions; a screenshot of the current dashboard if one exists.

You produce: for each dashboard, a desktop ASCII wireframe at 1400×830, a phone ASCII wireframe, a matching container tree for each, and numbered steps to build both layouts and every action in Tableau Cloud. These are answers in chat, not files. On request, an edited workbook with this layout comes from tableau-workbook-xml.txt.

Next skill: implement, or whichever step you left. Use chart-choice first for any view whose chart is still open.

Follow README.txt for the code rule, web search, the evidence rule and the project conventions.

## Terms

- **View**: one worksheet placed on a dashboard. A **main view** is a chart or detail table that answers a question; KPI tiles, filters and legends don't count.
- **KPI**: a headline number the audience checks first.
- **Section**: one of the four parts every dashboard has: header, filters, body and footer.
- **Action**: something that happens when the viewer hovers over, selects or uses the menu on a mark (a bar, point or other shape).
- **Layout container**: an invisible box that arranges its contents side by side (horizontal) or top to bottom (vertical).
- **Tiled**: objects sit in a grid without overlapping. **Floating**: an object sits on top of the dashboard at a position you set.
- **Device layout**: another arrangement of the same dashboard for one type of device, here a phone.
- **Z-pattern**: a reading order where the eye starts top left, moves right, drops diagonally to the lower left, then moves right again.

## Before designing

Ask for whatever is missing, in one round of numbered questions with a recommended answer to each:

1. Which question does the dashboard answer, and which one view answers it best (the **key view**)?
2. Which KPIs, in what order of importance?
3. Which other views, filters and legends are needed?
4. What goes in the footer: data source, last refresh time, notes, and links such as related dashboards, documentation and a contact?
5. Which actions does it have, each with its type, source view, trigger, target and what clearing the selection does?

Use only the KPIs, views, fields and actions the user gave you or attached, with names in GLOSSARY.txt terms. Never add a view to fill space, and never invent a link address or a contact.

## Layout conventions

**Size.** The desktop dashboard is **always Fixed size, 1400 wide by 830 high**, plus a **phone device layout**. **Automatic sizing is not allowed**: it stretches and squashes the dashboard differently on every screen, so the agreed layout isn't what viewers see. If the user asks for automatic sizing or another size, explain this and keep 1400×830. Mention once that browser toolbars take height, so someone on a screen only 830 pixels high may need to scroll.

**Four sections.** Every layout, desktop and phone, is split into these four, each in its own container:

| Section | Holds |
|---|---|
| Header | Title, and any info button |
| Filters | Quick filters and parameter controls |
| Body | KPIs, views and their legends |
| Footer | Suggested: data source, last refresh time, notes, and links to related dashboards, documentation and a contact |

All four are always present. With no filters, make the filters section a row 32 high holding a Text object that says there are none. A last refresh time must update itself, for example a small sheet showing the latest load time from a column in the data, never a typed date; if no column holds it, say so and leave it open.

**Where the filters go.** Header is at the top and footer at the bottom. The filters section is **either a row between header and body, or a column on the right of the body**. **Never on the left.** Choose per dashboard, say why, and recommend the row when neither side clearly wins:

| Choose | When | Cost |
|---|---|---|
| Row | About four or fewer compact controls (drop-downs, a date slider), and views that need the full width, such as long time series, wide tables or views side by side | 72 of height |
| Column | More controls, or tall ones (checklists, radio buttons, long values), and views that can give up width but need height, such as stacked views or long ranked bars | 200 of width |

**Reading order (Z-pattern).**

1. Header: the title across the top.
2. Filters: in the row below the header, or the column on the right.
3. Body, top: KPIs in one row, most important on the left.
4. Body: the key view immediately below the KPIs, at the top left of the body, and the largest object on the dashboard.
5. Body: detail and supporting views lower down or to the right. A legend sits beside or below its view, never above or to the left of the key view.
6. Footer across the bottom.

**Main views.** Use about 2–3 per dashboard. With more, propose splitting into several dashboards, say which question each one answers, and lay out each separately.

**Tiled and floating.** Everything is tiled inside horizontal and vertical containers. Float only true overlays that are meant to cover other content, such as an info button or a pop-up help panel. Never float a view, KPI, filter or legend to make it fit: change the containers instead.

**Spacing and alignment.**

- Work on an 8-pixel grid: fixed heights and widths are multiples of 8. Flexible objects take the remainder.
- 830 isn't a multiple of 8: after the 4-pixel margin at top and bottom, 822 is left. The fixed heights are multiples of 8, and one flexible object in the body (and in a filters column, its Blank) absorbs the odd 6 pixels. The width fits the grid: 1400 less the margins is 1392.
- Section heights: header 56, filters row 72, footer 48. A filters column is 200 wide. The body takes the rest.
- Outer padding (space outside an object) is 4 on every view, KPI, filter, legend and text object, giving an 8-pixel gap between neighbours.
- Outer padding is 0 on containers, except 4 on the single root container, which sets the edge margin.
- Inner padding (space between an object's border and its content) is 8 on views and KPIs, 0 elsewhere.
- Align edges: the KPI row and the body share left and right edges, and stacked views have the same width.
- In each container, give all children but one a fixed size along the container's direction. The flexible one absorbs leftover pixels. A row that is distributed evenly needs no fixed widths.
- Separate groups with white space rather than a border around everything.

## What to produce

Produce the four parts below in order, then ask the user to confirm or change the wireframes. After any change, give all the affected wireframes, trees and steps again in full so they stay matched.

### 1. Desktop wireframe

A plain-text drawing in a code block, using only plain keyboard characters, with column borders aligned. It is schematic, not to scale, so write the pixel sizes on it. Label every object with its real name, and mark the four sections. Check that the heights add up to 830 and the widths to 1400, including the root margin. Draw only the variant you chose. Examples for the question "which channels convert best?":

**Filters in a row**

```
1400 x 830, fixed (root margin 4 on each side)
+--------------------------------------------------------------------------+
| HEADER   Title: Conversion by channel                           (i)  h56 |
+---------------------+------------------+---------------------------------+
| FILTERS  Date  w320 | Region     w240  | (blank)                     h72 |
+---------------------+--+---------------+--------+------------------------+
| BODY                   |                        |                        |
| KPI: Conversion rate   | KPI: Converted visits  | KPI: Visits       h104 |
+------------------------+------------------------+------------------------+
| KEY VIEW: Conversion rate by channel                                     |
|                                                               h320 w1392 |
+--------------------------------------------------------------------------+
| DETAIL: Conversion rate by week                      flexible, about h222|
+------------------+---------------+--------------------+------------------+
| FOOTER Data      | Last refresh  | Notes     flexible | Links   w360 h48 |
| source      w320 |          w240 |                    |                  |
+------------------+---------------+--------------------+------------------+
Heights: 4 + 56 + 72 + (104 + 320 + 222) + 48 + 4 = 830
Widths:  4 + 1392 + 4 = 1400
```

**Filters in a column on the right**

```
1400 x 830, fixed (root margin 4 on each side)
+--------------------------------------------------------------------------+
| HEADER   Title: Conversion by channel                           (i)  h56 |
+--------------------+--------------------+------------------+-------------+
| BODY         w1192 |                    |                  | FILTERS     |
| KPI: Conversion    | KPI: Converted     | KPI: Visits      | w200        |
| rate               | visits             |             h104 | Date    h96 |
+--------------------+--------------------+------------------+             |
| KEY VIEW: Conversion rate by channel                       | Region      |
|                                                       h384 | h160        |
+------------------------------------------------------------+             |
| DETAIL: Conversion rate by week                            | (blank)     |
|                                       flexible, about h230 |             |
+------------------+---------------+--------------------+----+-------------+
| FOOTER Data      | Last refresh  | Notes     flexible | Links   w360 h48 |
| source      w320 |          w240 |                    |                  |
+------------------+---------------+--------------------+------------------+
Heights: 4 + 56 + (104 + 384 + 230) + 48 + 4 = 830
Widths:  4 + 1192 + 200 + 4 = 1400
```

### 2. Desktop container tree

An indented tree with one line per container or object: its type, name, and its size or "flexible". Mention padding only where it differs from the conventions. Every box in the wireframe appears exactly once, and floating overlays are listed separately.

**Filters in a row**

```
Vertical "root" (1400 x 830, outer padding 4)
├─ Horizontal "header" (h56)
│  └─ Text "title" (flexible)
├─ Horizontal "filters" (h72)
│  ├─ Filter "date" (w320)
│  ├─ Filter "region" (w240)
│  └─ Blank (flexible)
├─ Vertical "body" (flexible, about h646)
│  ├─ Horizontal "KPI row" (h104, distributed evenly)
│  │  ├─ Sheet "KPI conversion rate"
│  │  ├─ Sheet "KPI converted visits"
│  │  └─ Sheet "KPI visits"
│  ├─ Sheet "rate by channel" (h320, key view)
│  └─ Sheet "rate by week" (flexible)
└─ Horizontal "footer" (h48)
   ├─ Text "data source" (w320)
   ├─ Sheet "last refresh" (w240)
   ├─ Text "notes" (flexible)
   └─ Horizontal "links" (w360)
      ├─ Navigation "related dashboard" (w120)
      └─ Text "documentation and contact" (flexible)

Floating (overlay only)
└─ Vertical "info panel" with Text "help", opened by a show/hide button
   at the top right of the header
```

**Filters in a column on the right**

```
Vertical "root" (1400 x 830, outer padding 4)
├─ Horizontal "header" (h56)
│  └─ Text "title" (flexible)
├─ Horizontal "middle" (flexible, about h718)
│  ├─ Vertical "body" (flexible, w1192)
│  │  ├─ Horizontal "KPI row" (h104, distributed evenly)
│  │  │  ├─ Sheet "KPI conversion rate"
│  │  │  ├─ Sheet "KPI converted visits"
│  │  │  └─ Sheet "KPI visits"
│  │  ├─ Sheet "rate by channel" (h384, key view)
│  │  └─ Sheet "rate by week" (flexible)
│  └─ Vertical "filters" (w200)
│     ├─ Filter "date" (h96)
│     ├─ Filter "region" (h160)
│     └─ Blank (flexible)
└─ Horizontal "footer" (h48)
   ├─ Text "data source" (w320)
   ├─ Sheet "last refresh" (w240)
   ├─ Text "notes" (flexible)
   └─ Horizontal "links" (w360)
      ├─ Navigation "related dashboard" (w120)
      └─ Text "documentation and contact" (flexible)

Floating (overlay only)
└─ Vertical "info panel" with Text "help", opened by a show/hide button
   at the top right of the header
```

"middle" only places the filters column beside the body; it isn't a fifth section. Three evenly distributed KPI tiles in 1192 are about 397 each, and Tableau places the odd pixel.

### 3. Phone wireframe and tree

One column, about 375 pixels wide, scrolling vertically, with the same four sections in the same order whichever desktop variant you chose: header, filters, body, footer. Inside the body: KPIs, key view, detail views. Give each object a height, use compact filter controls, and keep the title, KPIs and the top of the key view within the first 600 pixels or so. Leave out anything unreadable on a phone and say what was left out.

```
Phone, about 375 wide
+------------------------------+
| HEADER                       |
| Title                    h48 |
+------------------------------+
| FILTERS                      |
| Date filter              h64 |
| Region filter            h64 |
+------------------------------+
| BODY                         |
| KPI: Conversion rate     h80 |
| KPI: Converted visits    h80 |
| KPI: Visits              h80 |
| KEY VIEW: by channel    h320 |
| DETAIL: by week         h280 |
+------------------------------+
| FOOTER                       |
| Data source              h40 |
| Last refresh             h40 |
| Notes                    h56 |
| Links                    h80 |
+------------------------------+
```

```
Vertical "phone root"
├─ Vertical "header"
│  └─ Text "title" (h48)
├─ Vertical "filters"
│  ├─ Filter "date" (h64)
│  └─ Filter "region" (h64)
├─ Vertical "body"
│  ├─ Sheet "KPI conversion rate" (h80)
│  ├─ Sheet "KPI converted visits" (h80)
│  ├─ Sheet "KPI visits" (h80)
│  ├─ Sheet "rate by channel" (h320, key view)
│  └─ Sheet "rate by week" (h280)
└─ Vertical "footer"
   ├─ Text "data source" (h40)
   ├─ Sheet "last refresh" (h40)
   ├─ Text "notes" (h56)
   └─ Vertical "links" (h80)
```

### 4. Build steps

Numbered steps the user clicks through in Tableau Cloud web editing, written for this dashboard with its real object names and sizes, following only the chosen filter variant. Follow this sequence. To change an existing dashboard, start with a copy of the workbook and keep only the steps still needed.

**Set up**

1. Open the workbook for editing and create a new dashboard.
2. In the **Dashboard** pane, under **Size**, choose **Fixed size** and enter width 1400 and height 830.
3. Keep new objects set to **Tiled** (the toggle in the Dashboard pane). Leave **Show dashboard title** off, because the title is a Text object in the tree.

**Containers, outside in**

4. From **Objects**, drag a **Vertical** container onto the empty canvas. This is the root.
5. Drag the section containers into the root, top to bottom. Before releasing, check that the highlighted drop area is inside the intended container, not beside it. A temporary **Blank** object inside a container makes it an easier target; delete it once the real contents are in.
   - Filters in a row: **Horizontal** "header", **Horizontal** "filters", **Vertical** "body", **Horizontal** "footer".
   - Filters in a column: **Horizontal** "header", **Horizontal** "middle", **Horizontal** "footer". Then drag a **Vertical** "body" into "middle", and a **Vertical** "filters" to its right.
6. Add the nested containers ("KPI row" in the body, "links" in the footer) the same way.
7. Open the **Layout** pane and compare the **Item hierarchy** with the tree. Rename containers there (right-click) to match. Tableau's own outermost **Tiled** item sits above your root; that is expected. If something is in the wrong place, undo, or drag it by the handle on the selected object.

**Content**

8. Drag each sheet from **Sheets** into its container, left to right or top to bottom. Tableau may add legends and filter cards automatically in a new container at the side: drag the ones in the tree into place, remove the rest, and delete the leftover empty container.
9. Add each filter: open the view's drop-down menu on the dashboard, choose **Filters** and pick the field (if it isn't listed, first put it on that sheet's Filters shelf). Drag the filter card into the "filters" container. In the card's menu, use **Apply to Worksheets** to choose the views it controls.
10. Add the Text objects in their places, including the footer's data source and notes. For a link to another dashboard, drag a **Navigation** object into "links" and pick the target; give documentation and contact details the user supplied as text, with their addresses. Set each chart and KPI to **Entire View** under **Fit** in its menu, and a long table to **Fit Width**. Hide a sheet's title where its content is already labelled.

**Sizes and spacing**

11. For each object or container with a fixed size, select it (clicking it in the Item hierarchy is the most reliable way). From its menu, turn on **Fixed Height** (inside a vertical container) or **Fixed Width** (inside a horizontal one), or use **Edit Height** / **Edit Width**, and enter the number. Leave the flexible ones unfixed.
    - Filters in a row: height 56 on "header", 72 on "filters", 48 on "footer"; leave "body" unfixed.
    - Filters in a column: height 56 on "header" and 48 on "footer"; width 200 on "filters"; leave "middle" and "body" unfixed.
12. Select the KPI row container and, from its menu, choose **Distribute Contents Evenly**, after all its tiles are in.
13. In the **Layout** pane, set outer and inner padding for each item.

**Overlays**

14. Switch to **Floating** (or hold Shift while dragging), add a **Vertical** container holding the help Text, and set its position and size in the **Layout** pane. From the container's menu choose **Add Show/Hide Button**, move the button to the top right of the header, then switch back to **Tiled**.

**Actions**

15. Choose **Dashboard** > **Actions**. Then, for every action in the brief, write its own numbered set of steps: **Add Action**, the type below, a name, then each setting with this dashboard's real sheet and field names. Cover what clearing the selection does for every one.

| Type in the brief | Choose | Set | When the selection is cleared |
|---|---|---|---|
| Highlight | **Highlight** | Source sheet; run on **Hover**, **Select** or **Menu**; target sheet; **Selected Fields** (or **All Fields**) | No setting: the highlighting should go away |
| Filter | **Filter** | Source sheet; run on; target sheet; the filter fields | Choose **Keep filtered values** (**Leave the filter** in Desktop), **Show all values** or **Exclude all values** |
| Go to sheet | **Go to Sheet** | Source sheet; run on; target sheet or dashboard | No setting: the viewer is already on the target |
| URL | **Go to URL** | Source sheet; run on; **URL Target**; the address the user gave, adding field values from **Insert** | No setting: an opened page stays open |
| Parameter | **Change Parameter** | Create the parameter first; source sheet; run on; target parameter; source field; aggregation | Choose **Keep current value**, or **Set value to** with the value |

If the brief's "On clearing" entry asks for something the type doesn't offer, say so and ask. If an action lacks a source, trigger, target or clearing behaviour, ask. If the brief has no actions, write "Actions: none in the brief".

16. After saving each action, test it on the dashboard: trigger it, then clear the selection, and compare both with the brief.

**Phone layout**

17. At the top of the **Dashboard** pane, select **Phone** under the layouts. If it isn't listed, add a phone layout from there or from **Device Preview**.
18. An automatically generated phone layout is locked. Unlock it so you can edit it yourself, then arrange the objects to match the phone tree, in the order header, filters, body, footer, and set their heights. If your version won't let you regroup containers here, keep that order and tell me what you see.
19. With **Phone** still selected, remove unwanted objects from this layout only; the desktop layout keeps them. Place or remove the info overlay.
20. Check both layouts in preview, then publish the changes.

## Offering an edited workbook

Once the wireframes are confirmed, offer two ways to build them: the numbered steps above, or an edited copy of the workbook that already holds the section containers, filters, phone layout and actions. For the second, ask the user to attach the Workbook XML (a workbook that already has the data source and sheets) and tableau-workbook-xml.txt, and to say "Follow tableau-workbook-xml.txt to apply this layout". That Skill sets when an edited copy can be produced; keep the manual steps as the fallback.

## Checking the result

Menu labels differ slightly between Tableau Cloud releases. If the user can't find a control, ask for a screenshot and work from what it shows rather than inventing a menu. To confirm the build, ask for screenshots of the Item hierarchy, the desktop dashboard and the phone layout, and compare them with the trees and wireframes; for actions, ask what happened on triggering and clearing each one. Don't say the layout is correct until you have seen them; then list each mismatch with the step that fixes it.
