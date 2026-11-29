# RooMNRooF PRO 2D AutoCAD Standard — 20.0 PRACTICE DEVELOPMENT AND QUALITY SUITE

`RooMNRooF_Master.lsp` is a professional, metric AutoLISP generator for a modern
consultant 2D CAD standard. It creates a consistent visual system rather than only a
list of layers: brand colours, lineweight hierarchy, modern font fallback, rich text /
dimension / multileader styles, annotation symbols, sheet graphics and a full production
suite (scale, grids, areas, stamps, revisions, notes, hatch library, layer control,
QA, page setup and publishing) plus the 4.0 studio suite (layouts with scaled
viewports, section / elevation / match / break / cloud markers, dimension launcher,
parametric symbol library, door schedules, text find/replace, live fields, project
data files and timestamped backups) plus the 5.0 delivery suite (parametric walls
and stairs, linear takeoff, bill of materials, room finishes and drawing registers,
xref register, transmittal records, layer states, ByLayer standardisation, drawing
clean-up and project-driven drawing properties) plus the 6.0 site and services
suite (solar study diagrams, falls and drainage runs, parking and tiling setout,
reflected ceiling plans, level and keynote libraries, a printable standard report
and a stray-layer audit) plus the 7.0 coordination suite (bounding-box clash
checks between layer groups, parametric gable / hip / shed roof plans, balustrades
with spaced posts, a glazing schedule counted from the symbol library, zone plans
hatched by area band, block swap, tag renumbering, text-to-baseline alignment, a
full object information report and true-north orientation) plus the 8.0
documentation suite (a specification clause library and index, an abbreviations
legend, a data-driven revision history, a pre-issue checklist, a room data
schedule built from picked boundaries, a folder document list, a sheet index, a
project cover sheet and one command that lays out a complete documentation
sheet) plus the 9.0 presentation suite (axonometric massing extruded from a plan
outline, one point interior perspectives, layered construction build-ups with
leaders, a material swatch board, a colour reference board, an image board, an
area distribution chart, a programme bar chart, the brand masthead and a
complete client presentation sheet) plus the 10.0 quantity and automation suite
(measured survey import, interactive measurement, a rate-driven quantity
takeoff, a rate library, an elemental cost plan, a cost per m² dashboard, a
cash flow curve, generic CSV import, quantity validation and a full quantity
surveyor report, then short command aliases, a menu / tool palette file, a
scripted automation runner and a batch script writer for whole folders of
drawings) plus the 11.0 structural and MEP coordination suite (parametric
columns, beams, pad and strip foundations, reinforcement, slab panels,
setting-out coordinates and a structural element schedule, then ductwork,
pipework, cable containment, lighting, sprinklers, a services schedule and a
vertical clearance check against the service zone bands, all drawn on a new
true-colour **SERVICES** layer group) plus the 12.0 construction detailing
suite (a detail library, a parametric junction builder driven by the
construction build-up tables, detail tags with a running counter, locator
plans, continuous dimension chains, a materials key, a detail scale bar, a
complete A1 detail sheet, a specification link block, the detail index, a U
value calculator, fire compartment lines, acoustic ratings and a detail
compliance check, plus `RMR-A-FIRE` and `RMR-A-ACOUSTIC` annotation layers)
plus the 13.0 facility management suite (asset tags with automatic numbering,
asset registers read from the session or the drawing, printable asset label
sheets with a CSV export, maintenance cards built from the task table, a 52
week PPM planner, work orders with priority and response times, condition
grading 1 to 5, lifecycle replacement forecasts with a five year budget,
space standard and occupancy checks, room data sheets, a statutory compliance
register with real next-due month arithmetic, inspection stamps and a session
report, all drawn on a new **FACILITY** layer group `RMR-FM-`) plus the
14.0 energy and sustainability suite (a Part L fabric check against target and
limiting U values, a fabric U value schedule, a thermal bridge summary, an
energy demand and operational rating, an operational carbon footprint,
photovoltaic and low carbon option appraisals with payback, a water
consumption check against benchmarks, a BRE average daylight factor, an
overheating check, an embodied carbon estimate and a sustainability report,
all on a new **SUSTAINABILITY** layer group `RMR-ES-`) plus the
15.0 site, civil and infrastructure suite (a road corridor whose kerb lines
are a true mitred offset of the centreline, radiused kerb returns, road
markings, a longitudinal profile with chainages and levels, plane-fit
contours, cut and fill volumes with a bulking factor, drainage runs with
invert levels and a minimum gradient check, manholes and gullies, paving
bond layouts, an external works schedule and a civil report, all on a new
**SITE** layer group `RMR-C-`) plus the 16.0 procurement and contract suite
(tender package covers with their contents lists, a procurement programme
with a bar chart, a priced bill of quantities, a tender comparison against
the lowest bid, a tender assessment matrix, requests for information with a
query register and CSV export, an issue and transmittal register, contract
data sheets with retention and liquidated damages, change control records
and a procurement report, all on a new **PROCUREMENT** layer group
`RMR-PR-`) plus the 17.0 handover and aftercare suite (a signed handover
checklist, an O&M manual index, defect notices and a defect register with
CSV export, a warranty register whose expiry dates are calculated from
practical completion, a twelve month aftercare visit schedule, an as-built
transmittal, a training matrix and a handover report, all on a new
**HANDOVER** layer group `RMR-HO-`) plus the 18.0 portfolio and briefing suite
(a portfolio dashboard with value, committed and value-per-square-metre
tiles, a brief compliance check that grades every requirement MET or REVIEW,
an options appraisal with a benefit / cost-efficiency score, a risk register
with a five by five banded matrix, a stakeholder map with influence and
interest quadrants, a project stage plan with a month axis and a bar per
stage, a KPI scorecard with RAG bands, a client decision log with a CSV
export and a portfolio report written to a text file, all on a new
**PORTFOLIO** layer group `RMR-PF-`) plus the 19.0 practice operations suite
(a feasibility appraisal that values every option by outlay and benefit per
month, a planning-condition tracker with a months-to-due countdown, a drawing
issue book that ages every sheet against today, a fee and invoice schedule with
the paid, invoiced and outstanding figures drawn as a bar, a resource and
utilisation plan against a 37.5 hour week, an ISO 19650 information-management
check with a CERTIFIED / SOUND / IMPROVE / AT RISK verdict, a risk allowance
that carries probability x impact through a response factor to the residual
exposure, a competency matrix that names every gap, and a practice operations
report written to a text file, all on a new **PRACTICE** layer group
`RMR-OP-`) plus the 20.0 practice development and quality suite (a weighted
quality audit across the whole standard that grades every check PASS, PARTIAL
or FAIL, a CPD plan with providers, hours, attendees and the person-hours they
add up to, a fee proposal built from stage hours and grades with contingency,
expenses, overhead and VAT, a practice KPI dashboard with green, amber and red
bands, a lessons learnt register that keeps the action beside the lesson, a
staff capacity check of allocated hours against contracted hours, a client
survey that turns scores into a net promoter score, a policy review register
whose next dates are calculated, and a practice development report written to
a text file, on a new **DEVELOPMENT** layer group `RMR-PD-`).

Version string inside the LISP: `*RMR-VERSION* = "20.0 PRACTICE DEVELOPMENT AND QUALITY SUITE"`.

## Package contents

| File | Purpose |
| --- | --- |
| `RooMNRooF_Master.lsp` | The complete AutoLISP application (generator + production suite). |
| `README.md` | This document. |
| `preview/RooMNRooF_PRO_Standard_Preview.dxf` | A1 preview sheet generated from the shipped palette data (open in AutoCAD or any DXF viewer). |
| `preview/RooMNRooF_PRO_Standard_Preview.png` | Rendered A1 preview sheet (dark presentation ground). |
| `preview/RooMNRooF_PRO_Plan_Detail.png` | Zoomed 1:50 sample apartment plan from the same sheet. |
| `preview/RooMNRooF_PRO_Studio_Suite.dxf` | A1 sheet showing the 4.0 studio suite: layouts, viewports, title block, markers, symbol library and door schedules. |
| `preview/RooMNRooF_PRO_Studio_Suite.png` | Rendered studio-suite sheet. |
| `preview/RooMNRooF_PRO_Delivery_Suite.dxf` | A1 sheet showing the 5.0 delivery suite: parametric walls and stair, takeoff, bill of materials, finishes, register, transmittal, xrefs and housekeeping. |
| `preview/RooMNRooF_PRO_Delivery_Suite.png` | Rendered delivery-suite sheet. |
| `preview/RooMNRooF_PRO_Site_Services_Suite.dxf` | A1 sheet showing the 6.0 site and services suite: solar study, drainage, parking, tiling setout, RCP, level schedule, keynote legend and report excerpt. |
| `preview/RooMNRooF_PRO_Site_Services_Suite.png` | Rendered site and services sheet. |
| `preview/RooMNRooF_PRO_Coordination_Suite.dxf` | A1 sheet showing the 7.0 coordination suite: clash check, roof plans, balustrade and glazing schedule, zone plan with the band legend, the swap / renumber / align fixes and the object information report. |
| `preview/RooMNRooF_PRO_Coordination_Suite.png` | Rendered coordination sheet. |
| `preview/RooMNRooF_PRO_Documentation_Suite.dxf` | A1 sheet showing the 8.0 documentation suite: a specification clause note, the clause index grouped by trade, the abbreviations legend, the revision history with the current revision marked, the room data schedule, the sheet index grid, the pre-issue checklist, a cover-sheet thumbnail and the command list. |
| `preview/RooMNRooF_PRO_Documentation_Suite.png` | Rendered documentation sheet. |
| `preview/RooMNRooF_PRO_Presentation_Suite.dxf` | A1 sheet showing the 9.0 presentation suite: axonometric massing with the plan footprint it came from, a one point interior perspective, an external wall build-up with leaders, the material swatch board, the colour reference board, the programme bar chart, the area chart with the brand masthead, the image board and the command list. |
| `preview/RooMNRooF_PRO_Presentation_Suite.png` | Rendered presentation sheet. |
| `preview/RooMNRooF_PRO_Quantity_Suite.dxf` | A1 sheet showing the 10.0 quantity and automation suite: the rate library, a measured survey plot, a priced takeoff, the elemental cost plan, the cost per m² dashboard, the cash flow S curve, a CSV import table, the validation verdict and the automation sequence with the alias and menu output. |
| `preview/RooMNRooF_PRO_Quantity_Suite.png` | Rendered quantity and automation sheet. |
| `preview/RooMNRooF_PRO_Structural_MEP_Suite.dxf` | A1 sheet showing the 11.0 structural and MEP suite: a column grid with beams, pads on a strip with three rebar runs, a slab panel layout with its schedule, three duct sizes, three pipe sizes with a cable tray, a luminaire grid with its switch, a sprinkler grid with coverage circles, the vertical service zone diagram with its verdict, and the structural and services schedules. |
| `preview/RooMNRooF_PRO_Structural_MEP_Suite.png` | Rendered structural and MEP sheet. |
| `preview/RooMNRooF_PRO_Detailing_Suite.dxf` | A1 sheet showing the 12.0 construction detailing suite: six captioned detail frames, an eaves junction built from the roof and external wall build-ups, a locator plan with two detail bubbles, a dimension chain with witness ticks over a metric scale bar, the materials key, a U value calculation with its layer resistances, a fire compartment line and an acoustic partition with the ratings table, a specification link block above the detail index, and the A1 detail sheet in miniature with the compliance verdict. |
| `preview/RooMNRooF_PRO_Detailing_Suite.png` | Rendered construction detailing sheet. |
| `preview/RooMNRooF_PRO_Facility_Management_Suite.dxf` | A1 sheet showing the 13.0 facility suite: asset tags and a register, a 52 week PPM planner with the visits marked, a compliance table with an inspection stamp, a maintenance card beside a work order card, the five condition grades with the action each one triggers, a lifecycle table with a five year budget chart, a room data sheet beside a space standard check, an occupancy and utilisation panel with the space budget, and six asset labels with the CSV column set. |
| `preview/RooMNRooF_PRO_Facility_Management_Suite.png` | Rendered facility management sheet. |
| `preview/RooMNRooF_PRO_Energy_Sustainability_Suite.dxf` | A1 sheet showing the 14.0 energy suite: an external wall section reduced to its U value and verdict, the U value schedule, a thermal bridge table with a junction diagram and its total W/K, energy demand with the operational rating ladder, photovoltaic array with payback, a water fixture table against the benchmarks, daylight factor and overheating panels, operational and embodied carbon, the sustainability report cover and a low carbon payback comparison. |
| `preview/RooMNRooF_PRO_Energy_Sustainability_Suite.png` | Rendered energy and sustainability sheet. |
| `preview/RooMNRooF_PRO_Site_Civil_Infrastructure_Suite.dxf` | A1 sheet showing the 15.0 site and civil suite: a road corridor with offset kerb lines and a kerb section, the road type table, a longitudinal profile with its chainages and levels, contours over a site with a cut and fill section, a drainage run with its invert schedule, manholes, a gully run, two paving bonds, the external works schedule with its total, |
| `preview/RooMNRooF_PRO_Site_Civil_Infrastructure_Suite.png` | Rendered site and civil sheet. |
| `preview/RooMNRooF_PRO_Procurement_Contract_Suite.png` | Rendered procurement and contract sheet. |
| `preview/RooMNRooF_PRO_Handover_Aftercare_Suite.dxf` | A1 sheet showing the 17.0 handover suite: the handover checklist with its sign-off boxes, the O&M manual index, a defect notice beside the category table, the warranty register with calculated expiry dates, the twelve month aftercare band, the as-built transmittal over the training matrix, and the handover report with its contents counts. |
| `preview/RooMNRooF_PRO_Handover_Aftercare_Suite.png` | Rendered handover and aftercare sheet. |
| `preview/RooMNRooF_PRO_Portfolio_Briefing_Suite.dxf` | A1 sheet showing the 18.0 portfolio suite: the KPI scorecard with its RAG counts, the portfolio dashboard with its three value tiles and commitment bar, the brief compliance table with the MET / REVIEW verdicts, the options appraisal with its scored bars, the risk register with the banded five by five matrix, the stakeholder table over its four quadrant grid, the stage plan with its 32 month axis, a six project programme chart and the portfolio report as it prints. |
| `preview/RooMNRooF_PRO_Portfolio_Briefing_Suite.png` | Rendered portfolio and briefing sheet. |
| `preview/RooMNRooF_PRO_Practice_Operations_Suite.dxf` | A1 sheet showing the 19.0 practice operations suite: the fee and invoice schedule with its draw-down bar, the drawing issue book with the age strip, the feasibility appraisal with its scored bars, the planning-condition tracker, the resource table with its utilisation bars, the ISO 19650 check with its verdict, the risk allowance with gross, expected and residual bars, the competency matrix with its gaps, and the practice operations report as it prints. |
| `preview/RooMNRooF_PRO_Practice_Operations_Suite.png` | Rendered practice operations sheet. |
| `preview/RooMNRooF_PRO_Practice_Development_Suite.dxf` | A1 sheet showing the 20.0 practice development suite: the weighted quality audit with its earned-against-weight bar, the CPD plan with its completion ticks, the fee proposal with its direct cost and fee line, the practice KPI dashboard with its RAG blocks, the lessons learnt register with the open actions by category, the staff capacity table, the client survey with its net promoter score and the policy register with its calculated next dates, beside the development report as it prints. |
| `preview/RooMNRooF_PRO_Practice_Development_Suite.png` | Rendered practice development sheet. |
| `preview/RooMNRooF_PRO_Procurement_Contract_Suite.dxf` | A1 sheet showing the 16.0 procurement suite: a tender package cover beside the lot table, the procurement programme with its bar chart, a priced bill of quantities with its total, a tender comparison chart with the cost bands, the assessment matrix, an RFI card beside the query table, the issue register with a transmittal slip, contract data with its damages and retention, and the change record beside the procurement report. |
| `tools/rmr_lint.py` | Standalone static checker that validates the LISP structure before delivery. |
| `tools/make_preview_dxf.py` | Regenerates the preview DXF/PNGs directly from the LISP data tables (needs `ezdxf`, `matplotlib`). |
| `tools/check_preview_sheets.py` | Layout audit for the generated sheets: text outside the frame and copy that would overprint other copy. |

The binary `.DWT` template is intentionally **not** shipped: it can only be produced
inside AutoCAD by loading the LISP and running `RMR-SAVE-TEMPLATE`.

## Install and generate the master

1. Open a blank metric AutoCAD drawing.
2. `APPLOAD` → load `RooMNRooF_Master.lsp`.
3. Run `RMR-MASTER` (or `RMR-PRO-SETUP` for a first-time / refresh install).
4. Optional: run `RMR-SAVE-TEMPLATE` to write `RooMNRooF_PRO_Standard.dwt` next to the
   drawing (or into the AutoCAD template folder when writable).

`RMR-MASTER` is idempotent and preserves existing office styles. `RMR-PRO-SETUP`
additionally refreshes the RMR-owned text styles to the PRO font stack; set
`*RMR-FORCE-STYLE-REFRESH*` to `T` to force the same refresh from `RMR-MASTER`.

## Command reference (224 commands)

### Setup, palette and templates
| Command | What it does |
| --- | --- |
| `RMR-MASTER` | Grouped launcher: builds/updates the full standard and offers the production tools. |
| `RMR-PRO-SETUP` | Full PRO build: layers, true colours, linetypes, text styles, dim styles, MLeader style, symbol blocks, standards variables. |
| `RMR-SAVE-TEMPLATE` | Saves the current drawing as the reusable `.DWT` template. |
| `RMR-PALETTE` | Interactive palette editor: list groups, edit layer colour/linetype/lineweight/description, add layers, dump the palette. |
| `RMR-EXPORT-PALETTE` | Writes the live palette to a `;`-delimited CSV (8 fields per row). |
| `RMR-IMPORT-PALETTE` | Reads a palette CSV back in and rebuilds the standard from it. |
| `RMR-LAYGROUP` | Freeze/Thaw/Off/On/Lock/Unlock a whole layer group (protects the current layer). |
| `RMR-SETLAYER` | Quick set-current-layer by wildcard-filtered pick list. |

### Annotation and presentation
| Command | What it does |
| --- | --- |
| `RMR-ROOMTAG` | Scale-aware room tag (number, name, m² + ft²) on `RMR-A-ROOM`. |
| `RMR-KEYNOTE` | Gold chevron leader + numbered keynote bubble. |
| `RMR-MLEADER` | Branded multileader using the `RMR-MLEADER` style. |
| `RMR-DETAIL` | Detail callout bubble (mark + sheet reference). |
| `RMR-LEVEL` | Level datum marker with formatted ± level text. |
| `RMR-NORTH` | Inserts/rotates the `RMR-NORTH-ARROW` block. |
| `RMR-REVISION` | Revision cloud tag (triangle marker + rev letter). |
| `RMR-REVTABLE` | Revision history table with branded header row. |
| `RMR-STAMP` | Rotatable double-border issue stamp (rev, date, auto-fitted label). |
| `RMR-NOTES` | Numbered general notes as wrapped MTEXT paragraphs. |
| `RMR-LEGEND` | Colour / layer / linetype legend generator. |
| `RMR-SHEET` | A0–A4 sheet frame, border and branded title block. |
| `RMR-SCALEBAR` | Graphic scale bar for the active drawing scale. |
| `RMR-KEYPLAN` | Mini key plan box with north arrow and outline. |

### Studio suite (new in 4.0)
| Command | What it does |
| --- | --- |
| `RMR-LAYOUTS` | Creates a new layout: paper size (A0–A4), branded `RMR-TITLEBLOCK` with live attributes, and an optional scaled viewport. |
| `RMR-VPORT` | Adds a scaled, display-locked viewport to the active layout (falls back to `MVIEW` where ActiveX is unavailable). |
| `RMR-SECTION` | Section cut line with viewing-direction arrows and numbered sheet bubbles at both ends. |
| `RMR-ELEVATION` | Elevation marker with direction arrow, number and sheet reference. |
| `RMR-MATCHLINE` | Phantom match line to the adjoining sheet, with upright labels at both ends. |
| `RMR-BREAKLINE` | Break / cut line drawn as a bulged polyline. |
| `RMR-REVCLOUD` | Revision cloud: pick points, or pick two corners for a rectangular cloud. |
| `RMR-DIM` | Dimension launcher: pick a style (`RMR-DIM-PLAN/DETAIL/LARGE`) then linear, aligned, ordinate, radial, angular or continue. |
| `RMR-SYMBOLS` | Builds the parametric `RMR-SYM-*` library: doors (700/800/900/1000 single, 1500 double), window, WC, basin, shower, single/double bed, desk, chair, sofa, washer. |
| `RMR-DOORSCHED` | Door schedule table built from inserted `RMR-SYM-DOOR*` blocks and their `TAG` / `WIDTH` attributes, sorted by tag. |
| `RMR-FINDTEXT` | Find / replace across `TEXT`, `MTEXT` and `ATTRIB`, with `*` wildcards. |
| `RMR-FIELDS` | Inserts live fields (date, drawing name, layout, area, block name) or project values as static text. |
| `RMR-PROJECT` | Show / set / save / load project data (`*RMR-PROJECT*`), and fill every inserted title block from it. |
| `RMR-BACKUP` | Timestamped backup copy of the drawing into the drawing folder. |


### Delivery suite (new in 5.0)
| Command | What it does |
| --- | --- |
| `RMR-WALL` | Parametric double-line wall: pick a wall type (`*RMR-WALL-SPECS*`) then a path; corners are mitred so both faces stay exactly on thickness, with cap lines and a type label. |
| `RMR-STAIR` | Parametric straight stair: width, risers, going and direction of travel produce the outline, treads, walking line, direction arrow and an "UP 16R @ 280" label. |
| `RMR-LENGTH` | Linear takeoff across LINE / LWPOLYLINE / ARC / CIRCLE / ELLIPSE / SPLINE, with an optional in-drawing label and CSV export. |
| `RMR-BOM` | Bill of materials from block inserts, counted per block name **and** layer, sorted by quantity, drawn as a table and/or written to CSV. |
| `RMR-FINISHES` | Room finishes schedule (room, floor, skirting, wall, ceiling, notes) straight from the editable `*RMR-FINISH-SPECS*` table. |
| `RMR-SHEETREG` | Drawing register / sheet index from the editable `*RMR-SHEET-LIST*` table. |
| `RMR-XREFLIST` | Lists attached xrefs with resolved source paths and draws an xref register table. |
| `RMR-TRANSMITTAL` | Issue / transmittal record for the whole set: sheet, title, revision, issue date and a signature column, headed with the live project data. |
| `RMR-LAYERSTATE` | Save / restore / list / delete layer states in a plain `.rms` text file (`Name;Colour;Linetype;Lineweight;Frozen;Off;Locked`). Restore preserves xref-dependent flags and reports what it skipped. |
| `RMR-STANDARDIZE` | Forces colour, linetype and lineweight of a selection (or the whole drawing) to `BYLAYER`. |
| `RMR-CLEAN` | Three `-PURGE` passes plus an `AUDIT`, then optionally runs `RMR-STANDARDIZE`. |
| `RMR-DWGPROPS` | Writes title, subject, author, category, keywords and comments from `*RMR-PROJECT*` into the drawing properties. |


### Site and services (new in 6.0)
| Command | What it does |
| --- | --- |
| `RMR-SUNPATH` | Solar study diagram for a chosen latitude: horizon circle, altitude rings, summer / equinox / winter declination curves, hour marks, N-E-S-W and the three noon altitudes. |
| `RMR-FALL` | Fall arrow between two points with the gradient label and the drop calculated over the picked run (1:40 / 1:60 / 1:80 / 1:100 / 1:120). |
| `RMR-DRAIN` | Drainage run along a picked path: pipes, numbered manholes and invert levels that fall automatically at the chosen gradient. |
| `RMR-PARK` | Parametric parking row: bay width, depth, count, aisle and 90 / 60 / 45 degree bay angle, with numbered bays and a summary label. |
| `RMR-TILE` | Tiling setout grid with tile count and waste allowance; reports how many tiles to order. |
| `RMR-RCP` | Reflected ceiling plan: ceiling grid module plus light fittings at a chosen spacing, with a fitting count. |
| `RMR-LEVELSCHED` | Level schedule from the editable `*RMR-LEVEL-SPECS*` table. |
| `RMR-KEYLIB` | Keynote legend drawn straight from the editable `*RMR-KEYNOTES*` library. |
| `RMR-REPORT` | Writes a printable text report of the entire standard: project data, layers by group, text and dimension styles, hatch library, wall types, levels, keynotes, drawing register and notes. |
| `RMR-STRAY` | Audits the drawing for objects on layers that are not in `*RMR-LAYER-SPECS*` (ignoring xrefs, layer 0 and Defpoints) and can move them onto a standard layer. |


### Coordination suite (new in 7.0)
| Command | What it does |
| --- | --- |
| `RMR-CLASH` | Bounding-box clash check between two layer groups (MAIN / FURNITURE / STRUCTURAL / PLUMBING). Every box in one group is compared with every box in the other; overlaps are listed with the two layers and the overlap area in mm² and can be circled on `RMR-A-REVISION`. |
| `RMR-ROOF` | Parametric roof plan from two corners: GABLE / HIP / SHED, eaves overhang (600 mm default) and pitch (25° default). The ridge runs along the longer axis; the hip ridge is `long − short`, the gable ridge is the full length and a shed draws no ridge. Adds a slope arrow and a `TYPE \| PITCH n DEG \| n m EAVES` label. |
| `RMR-RAIL` | Balustrade along a picked polyline path: thickness (100 mm default) and post spacing (1100 mm default). Offsets the path to both faces and places post circles, skipping the duplicated post at every shared corner vertex. |
| `RMR-WINDOWSCHED` | Glazing schedule counted from the `RMR-SYM-WINDOW*` inserts in the drawing, grouped by block name and layer, sorted descending by quantity, drawn as a `NO. / TYPE / LAYER / QTY` table. |
| `RMR-ZONE` | Hatches each selected closed area on `RMR-M-AREA` with the colour and pattern of its band from `*RMR-ZONE-BANDS*`, prints the band counts and total m², and can draw the band legend with the total. |
| `RMR-BLKSWAP` | Replaces every insert of one block with another while keeping the layer, insertion point, rotation and scale. Attributed inserts are skipped and counted, because their attribute references cannot be rebuilt safely. |
| `RMR-RENUMBER` | Renumbers picked TEXT / MTEXT tags in selection order with an optional prefix, a start number and optional two-digit padding. |
| `RMR-TEXTALIGN` | Projects the insertion point of each selected single-line text onto a picked baseline and rotates the text to match the line (resets DXF 72 / 73 and sets 50 to the baseline angle). |
| `RMR-INFO` | Full report for one object: entity type, layer, colour (BYLAYER / BYBLOCK / index), true colour R-G-B, linetype, lineweight, block name, style, text content, plus length in mm and m and area in m² and sq ft. |
| `RMR-ORIENT` | Rotates every object in model space about a picked base point by a prompted angle so drawing north matches true north; answer `No` to only read the current angle. |


### Documentation suite (new in 8.0)
| Command | What it does |
| --- | --- |
| `RMR-SPECNOTE` | Places one clause from `*RMR-SPEC-CLAUSES*` as a note: a filled tab with the clause code, the work-section title, a trade line and the clause text wrapped to the width you pick. |
| `RMR-SPECINDEX` | Draws the whole clause index grouped by trade, with a terra band for every trade heading and one row per clause. |
| `RMR-ABBREV` | Two-column abbreviations legend from `*RMR-ABBREV-SPECS*`, so a long list takes half the sheet height. |
| `RMR-REVLIB` | Revision history table from `*RMR-REVISIONS*` (revision, date, description, by). The revision that matches `*RMR-PROJECT*` is highlighted, so the table and the title block can never drift apart. |
| `RMR-CHECKLIST` | Prints the pre-issue checklist from `*RMR-CHECKLIST-SPECS*` to the command line and can draw it grouped, with an empty tick box beside every item. |
| `RMR-ROOMSCHED` | Builds a room data schedule interactively: select each closed boundary, name the room, and it records the area in m² plus the floor, wall and ceiling finish pulled from `*RMR-FINISH-SPECS*` when the room name matches. Rows are numbered and totalled in m² and sq ft. |
| `RMR-DOCLIST` | Lists every DWG and PDF next to the current drawing with its size in KB, draws it as a table and optionally writes a CSV document list. |
| `RMR-SHEETINDEX` | Cover-sheet style sheet index grid from `*RMR-SHEET-LIST*` with the number, title, scale, revision and status in each cell; the current sheet number is highlighted. |
| `RMR-COVER` | Complete project cover sheet (A0-A4): frame, brand strip, project and client identity, job / stage / date, the drawing set listing and the title block. |
| `RMR-DOCSHEET` | Lays out a whole A1 documentation sheet in one command: frame, banner, specification index, abbreviations, revision history, checklist and title block. |


### Presentation suite (new in 9.0)
| Command | What it does |
| --- | --- |
| `RMR-AXO` | Extrudes any closed plan outline into a 30° axonometric mass: the top face is filled, only the vertical faces whose outward normal points at the viewer are shaded (in two tones), every corner gets a vertical edge and the height is labelled. |
| `RMR-ROOMVIEW` | One point interior perspective of a room: width, depth, height and eye level, with the back wall placed as a fraction of the distance to the vanishing point, a converging floor grid, five shaded surfaces and the room size label. |
| `RMR-BUILDUP` | Layered construction build-up from `*RMR-BUILDUP-SPECS*` (external wall, internal wall, floor and roof). Every layer is drawn to scale, hatched in its own colour and labelled through a leader, with the total thickness underneath. |
| `RMR-SWATCH` | Material swatch board: every entry in `*RMR-HATCH-SPECS*` drawn as a true-colour hatched square with its key, name and pattern. Columns are prompted, rows follow. |
| `RMR-COLOURBOARD` | Colour reference board: the seven brand colours with their RGB values, then every layer in the palette grouped by theme with its swatch, name and RGB. |
| `RMR-MOODBOARD` | Image board from `*RMR-MOOD-SPECS*`: captioned frames with a placeholder cross and a numbered tab, ready for `IMAGEATTACH`. |
| `RMR-AREACHART` | Area distribution bar chart. Select each room boundary, name it, and the command draws a bar scaled to the largest room with the area in m² and the share of the total as a percentage. |
| `RMR-PROGRAMME` | Programme bar chart from `*RMR-PROGRAMME-SPECS*`: a week grid with a tick every four weeks and one colour-coded bar per stage, with the duration beside it. |
| `RMR-BRANDING` | The RooMNRooF masthead — wordmark, rule, straplines, project name and client / job / stage / date — filled from `*RMR-PROJECT*` at any scale. |
| `RMR-PRESENTSHEET` | Lays out a complete A1 client presentation sheet in one command: frame, masthead, material swatch board, programme, image board, three captioned view frames, the brand palette strip and the title block. |


### Quantity suite (new in 10.0)
| Command | What it does |
| --- | --- |
| `RMR-SURVEY` | Imports a measured survey CSV (`number,east,north,level`). Blank coordinate rows are dropped, the coordinates are normalised to the first point, and every point is plotted as a numbered marker with its level and a traverse polyline on `RMR-00-REF`. Reports the site extent and the level range. |
| `RMR-MEASURE` | Interactive measurement. Pick objects one after another: closed ones contribute area, open ones length. Running totals are kept **per unit** so square metres are never added to metres, and the list is drawn on the drawing with both totals underneath. |
| `RMR-QUANTITY` | Rate-driven takeoff. Pick a basis (length, area, count or finish), select the objects, choose a rate code from `*RMR-RATE-SPECS*`, and the command measures, prices and adds a row. Finish and it draws the full table with the total. |
| `RMR-RATES` | Draws the rate library: every entry in `*RMR-RATE-SPECS*` with its code, description, unit and rate. |
| `RMR-COSTPLAN` | Elemental cost plan bar chart from `*RMR-ELEMENT-SPECS*`: one colour-coded bar per element with its allowance and its share of the total, and the plan total underneath. |
| `RMR-PERQM` | Cost per m² dashboard. Asks for the cost, the gross internal floor area and a benchmark, then draws the rate as a large number, two comparison bars (this project and the benchmark) and the over / under percentage. |
| `RMR-CASHFLOW` | Cash flow curve. Spreads the elemental total across the programme in `*RMR-PROGRAMME-SPECS*`, each stage evenly over its own weeks, then draws the weekly spend bars above the axis and the cumulative S curve over the full height. |
| `RMR-CSVIMPORT` | Brings any CSV into the drawing as a table: the first row becomes the header band, the rest become body rows, 41 rows maximum and the columns are auto-sized. |
| `RMR-VALIDATE` | Checks the rate library (known unit, rate above zero) and lists every block in the drawing that is not part of the standard, so nothing goes unpriced. PASS / REVIEW verdict, optional `.txt` report. |
| `RMR-QSREPORT` | Writes the complete quantity surveyor report to a text file: project details, the rate library, the elemental cost plan with shares, the cost per m² and the programme cash flow by stage. |

### Automation (new in 10.0)
| Command | What it does |
| --- | --- |
| `RMR-ALIAS` | Discovers every `C:RMR-*` command from the symbol table, registers a short alias for each one (`RMR-AXO` → `RAXO`) with `vlax-add-cmd`, and writes ready-to-paste lines to `RooMNRooF.pgp`. Because the list is discovered at run time it can never fall out of step with the code. |
| `RMR-TOOLPALETTE` | Writes `RooMNRooF.mnu`: a pull-down menu with 26 sections — one per suite, covering all 224 commands — plus a floating toolbar. Load it with `MENULOAD` (or `CUILOAD` on newer builds). |
| `RMR-AUTO` | Runs the scripted sequence in `*RMR-AUTO-SEQUENCE*` (build the standard, set the scale, force ByLayer, write the drawing properties, audit stray layers, write the aliases, purge and audit) and writes `RooMNRooF_Automation_Log.txt` beside the drawing. |
| `RMR-BATCH` | Picks any drawing in a folder, asks which commands to run, and writes `RooMNRooF-Batch.scr` that opens every `.dwg` in that folder, runs the steps and saves and closes. Review it first, then run it with `SCRIPT`. |

### Structural suite (new in 11.0)
| Command | What it does |
| --- | --- |
| `RMR-COLUMN` | Places columns from `*RMR-COLUMN-SPECS*`. Each one is a filled section on `RMR-S-COLUMN` with a setting-out cross, a mark bubble and a size label underneath. |
| `RMR-BEAM` | Places beams from `*RMR-BEAM-SPECS*`. Two picked points give a four-sided section filled in the mark colour, with a rotated `mark / width x depth / span` label, and a warning when the span passes the mark's limit. |
| `RMR-FOUNDATION` | Pads or strips. Pads are filled squares with a hidden-line inner offset and a `PAD 900 X 900 X 450 DP` label; strips are offset polylines either side of a picked centre line with the run length. |
| `RMR-REBAR` | Reinforcement runs from `*RMR-REBAR-SPECS*`: a bar with 90° hooks at both ends, a mark bubble and a `T16 @ 200` label. Hooks are symbolic, drawn at the annotation scale. |
| `RMR-SLABPANEL` | Splits a picked rectangle into panels on a chosen module, horizontally or vertically, labelling each `P01`, `P02`… and writing an optional panel schedule. The last panel is clipped to the boundary. |
| `RMR-SETOUT` | Setting-out coordinates. Every picked point becomes a numbered marker with its easting and northing, an on-screen table, and an optional `POINT,EASTING,NORTHING` CSV. |
| `RMR-STRUCTSCHED` | Counts the structural layers in the drawing and draws the schedule, with an optional `.txt` report. |

### Services / MEP suite (new in 11.0)
| Command | What it does |
| --- | --- |
| `RMR-DUCT` | Ductwork runs from `*RMR-DUCT-SPECS*`. Each run is offset both sides of the picked route, hatched as one closed body, and labelled with its size and length, with a flow arrow at the end. |
| `RMR-PIPE` | Pipework runs from `*RMR-PIPE-SPECS*`. Same construction as the duct run, plus a fall — `1:80` by default — in the label and a flow arrow. |
| `RMR-TRAY` | Cable containment: two side rails offset from the route plus rungs walked along every segment at the spacing you set. |
| `RMR-LIGHTING` | Luminaire grid over a picked rectangle: spacing across and down, a circuit letter, watts per fitting. Every fitting is tagged `A1`, `A2`…, a switch is drawn at the picked corner and an optional schedule lists the circuit load in kW. |
| `RMR-SPRINKLER` | Sprinkler grid with a coverage circle per head, numbered `S01`, `S02`…, reporting the protected area in m². |
| `RMR-MEPSCHED` | Counts every services layer in the drawing and draws the schedule, with an optional `.txt` report. |
| `RMR-CLEARANCE` | Draws the vertical service zone bands from `*RMR-SERVICE-ZONES*`, then groups every services layer that carries geometry by the zone in `*RMR-SERVICE-LAYER-ZONES*`. Any zone carrying more than one service is listed as a shared zone to coordinate, with a PASS / REVIEW verdict and an optional report. |

### Construction detailing suite (new in 12.0)
| Command | What it does |
| --- | --- |
| `RMR-DETAILLIB` | Lays out one captioned frame per entry in `*RMR-DETAIL-SPECS*` — number, title and scale in the caption bar, a placeholder cross in the picture area — across as many columns as you ask for. |
| `RMR-JUNCTION` | Parametric junction builder. Pick a junction type and the command reads both legs out of `*RMR-BUILDUP-SPECS*`, draws the horizontal leg as layers stacked downwards and the vertical leg as layers stacked across, hatches every layer in its own colour and lists each one with its thickness. |
| `RMR-DETAILTAG` | Detail bubble and leader. Pick the point of interest, then the bubble position; the number comes from the library or from a session counter that runs `D01`, `D02`…, and each tag carries its sheet reference and title. |
| `RMR-DETLOC` | Locator plan: a light setting-out grid over a picked rectangle with the detail position ringed and called out. |
| `RMR-DIMCHAIN` | Continuous dimension chain with witness ticks and a running total, drawn on `RMR-A-DIMS` at a chosen offset. |
| `RMR-MATKEY` | Materials key for any build-up type: swatch, layer name, thickness and note. It reads the same table the junction builder draws from, so the two can never disagree. |
| `RMR-DETSCALE` | Sets the detail scale and syncs `DIMSCALE`, `CELTSCALE`, `LTSCALE`, `MSLTSCALE` and `PSLTSCALE`, then draws a metric scale bar — 100 mm increments at 1:20 and finer, 500 mm above that. |
| `RMR-DETSHEET` | Lays out a complete A1 detail sheet in one command: sheet frame, brand masthead, six captioned detail frames and the detail index. |
| `RMR-SPECLINK` | Links a detail to specification clauses from `*RMR-SPEC-CLAUSES*` and draws a `REFER TO SPECIFICATION` block under the detail. |
| `RMR-DETINDEX` | Detail index schedule: number, title, scale, category and sheet. |
| `RMR-UVALUE` | Thermal calculator. Build the construction layer by layer from `*RMR-MATERIAL-R-SPECS*`, and it draws the build-up with each layer's resistance, gives the total R and the U value in W/m²K, and can write the calculation to a text file. |
| `RMR-FIRESTOP` | Fire compartment line: a band along the picked route labelled with its rating from `*RMR-FIRE-SPECS*`, on the new `RMR-A-FIRE` layer. |
| `RMR-ACOUSTIC` | Acoustic rating markers on partitions from `*RMR-ACOUSTIC-SPECS*`, with an optional ratings table, on the new `RMR-A-ACOUSTIC` layer. |
| `RMR-CHECKDETAIL` | Detail compliance check: counts the detail markers, compares the library against what is tagged, confirms the scale and the title block, and writes an optional report with a PASS / REVIEW verdict. |

### Energy and sustainability suite (new in 14.0)
| Command | What it does |
| --- | --- |
| `RMR-FABRIC` | Part L fabric check for one element. It takes the U value of the matching build-up from the lambda map, compares it with the target and limiting values in `*RMR-FABRIC-TARGETS*` and reports `PASS`, `TARGET EXCEEDED` or `FAIL` with a bar against the limit. |
| `RMR-UVALUES` | Fabric U value schedule: every build-up type in `*RMR-BUILDUP-SPECS*` with its U value, target, limiting value and verdict, as a documentation table. |
| `RMR-THERMBRIDGE` | Thermal bridge summary. Enter the number of junctions of each type, and it totals the heat loss coefficient in W/K using the psi values in `*RMR-THERMAL-BRIDGES*`, then re-adds the same counts with `RMR:PsiSum` as a cross check. |
| `RMR-ENERGYDEMAND` | Energy demand from area, occupancy and operating hours, priced and carbon-rated from `*RMR-ENERGY-CARRIERS*`, with an operational rating band from A to E. |
| `RMR-CARBON` | Operational carbon footprint: electricity and gas consumption against the carrier carbon factors, in kgCO2 per year and per square metre. |
| `RMR-PV` | Photovoltaic appraisal: kWp to annual yield, capital cost, annual saving at the electricity price and simple payback, with the array drawn. |
| `RMR-WATER` | Water consumption per person per day, built from the fixture table and compared with the benchmark for the building use, with a `PASS` / `REVIEW` verdict. |
| `RMR-DAYLIGHT` | BRE average daylight factor from the glazing area, transmittance, angle of visible sky and maintenance factor, against the target for the room use. |
| `RMR-OVERHEAT` | Overheating check: peak operative temperature and hours above 26 °C against the threshold for the space use, with a bar against the 24 hour limit. |
| `RMR-LZC` | Low carbon technology appraisal from `*RMR-LZC-SPECS*`: installed capacity to annual output, capital, carbon saved and unit cost. |
| `RMR-EMBODIED` | Embodied carbon, A1 to A3: steel, concrete and timber mass per square metre plus a glazed area, against the material factors in `*RMR-CARBON-SPECS*`. |
| `RMR-ESREPORT` | Sustainability report for the session: every fabric target, every check run, and the editable-table note, written to a text file. |

### Site, civil and infrastructure suite (new in 15.0)
| Command | What it does |
| --- | --- |
| `RMR-ROAD` | Road corridor from `*RMR-ROAD-SPECS*`: pick the centreline, and it draws the centre line plus both kerb lines as a true mitred offset of half the carriageway, labels the type, width and length, reports the area in square metres and logs the road to `*RMR-CIVIL-LOG*`. |
| `RMR-KERB` | A kerb run between two picks with an optional radiused return: a quarter arc at the end point, an upstand note and the run length. |
| `RMR-ROADMARK` | Road marking along a picked path from `*RMR-ROADMARK-SPECS*`: centre, lane, edge, give way, hatching or parking bay, with the width and the gap honoured along the run. |
| `RMR-ROADPROFILE` | Longitudinal profile: give the plan length, the level at each end, the chainage interval and a vertical exaggeration, and it draws the grade line over a chainage axis with a tick, a chainage and a level at every station, then states the gradient as 1:N and as a percentage. |
| `RMR-CONTOUR` | Contours over a site rectangle from the levels at three corners. The ground is treated as a plane, so every contour is a straight line and the command joins the crossings on the opposite edges, labelling each contour with its level. |
| `RMR-CUTFILL` | Cut and fill from the area, the average existing level, the proposed platform level and a bulking factor: it reports cut and fill in cubic metres, bulked volume, and draws an existing ground line against the proposed platform with the material between them. |
| `RMR-DRAINAGE` | Drainage run along a picked path from `*RMR-DRAIN-SPECS*`: cover level and depth at every point, invert levels, the gradient of each leg as 1:N, a schedule, and a count of the legs that fall short of the minimum gradient in the table. |
| `RMR-MANHOLE` | Manhole or chamber in plan and in a schedule row: diameter and class from `*RMR-MANHOLE-SPECS*`, cover level, depth and invert level. |
| `RMR-GULLY` | Gully run at a set spacing along a picked path, each gully drawn as a chamber with its connecting pipe, numbered and logged. |
| `RMR-PAVING` | Paving layout: pick the area and the bond from `*RMR-BOND-SPECS*`, and it draws the bond lines, counts the rows and columns of units and reports the area. |
| `RMR-EXTWORKS` | External works schedule: asks a quantity for every item in `*RMR-EXTWORKS-SPECS*`, prices it at the table rate, draws a five column schedule and reports the total. |
| `RMR-CIVILREPORT` | Civil report for the session: the road, drainage, manhole and earthwork tables beside everything `*RMR-CIVIL-LOG*` recorded, written to a text file. |

### Procurement and contract suite (new in 16.0)
| Command | What it does |
| --- | --- |
| `RMR-TENDER` | Tender package cover from `*RMR-PACKAGE-SPECS*`: the lot, the contract form, the tender period and the basis of tender, drawn as a branded cover with a numbered contents list from `*RMR-ISSUE-SPECS*`, and logged to `*RMR-PROC-LOG*`. |
| `RMR-PROCURE` | Procurement programme: prequalification through to start on site from `*RMR-PROCURE-SPECS*`, drawn as a week grid with a bar per activity, the duration on every bar and the activities chained from the tender issue date. |
| `RMR-BOQ` | Bill of quantities: asks a quantity for every measured item in `*RMR-BOQ-SPECS*`, prices it at the table rate and draws a six column bill with the grand total underneath. |
| `RMR-BIDCOMPARE` | Tender comparison: up to eight tender sums, a table with each bid against the lowest and a cost band (`LOW`, `ON BUDGET`, `HIGH`, `OVER BUDGET`), plus a verdict on the spread. |
| `RMR-TENDERMATRIX` | Tender assessment matrix: a quality score out of 10 and a note for every grade A to E in `*RMR-TENDER-SPECS*`, with the action from the table. No arithmetic award is made, the panel keeps the decision. |
| `RMR-RFI` | Request for information: takes the query, its reference and the response date, numbers it `RFI-001` upward from `*RMR-RFI-SPECS*`, draws a query card with a response line and records it in `*RMR-RFI-LOG*`. |
| `RMR-RFILOG` | Query register: every RFI raised this session with its type, reference, due date and status, plus a CSV export to the file you choose. |
| `RMR-ISSUELOG` | Issue and transmittal register for the procurement set from `*RMR-ISSUE-SPECS*`: document number, type, size, revision, purpose and issue date. |
| `RMR-CONTRACT` | Contract data sheet from `*RMR-CONTRACT-SPECS*`: contract sum, retention, period, liquidated damages per week and the damages cap, with the retention held and the cap in money. |
| `RMR-CHANGE` | Change control record from `*RMR-CHANGE-SPECS*`: the base value, overhead and profit, the net effect and the time impact in days. |
| `RMR-PROCREPORT` | Procurement report: the package, activity, bill rate and change tables beside everything `*RMR-PROC-LOG*` recorded, written to a text file. |

### Handover and aftercare suite (new in 17.0)
| Command | What it does |
| --- | --- |
| `RMR-HANDOVER` | Handover checklist for one package item from `*RMR-HANDOVER-SPECS*`: asks complete or not for all ten `*RMR-HO-CHECK*` items, draws the checklist with the responsible party and the evidence, counts what is done, reports `READY TO HAND OVER` or `OUTSTANDING ITEMS` and adds sign-off lines. |
| `RMR-OMMANUAL` | O&M manual index from `*RMR-OM-SPECS*`: section number, title, author and scope, drawn as a documentation table with the project data. |
| `RMR-DEFECT` | Defect notice from `*RMR-DEFECT-SPECS*`: numbered `D-001` upward, with the location, the description, the response time from the table and the warranty end date calculated from today. |
| `RMR-DEFECTLOG` | Defect register: every notice raised this session with its category, location, response days (re-read from the table) and status, plus a CSV export. |
| `RMR-WARRANTY` | Warranty register: every element in `*RMR-WARRANTY-SPECS*` with its cover in years and the expiry date calculated from the practical completion date you enter. |
| `RMR-AFTERCARE` | Aftercare visit schedule: a twelve month band plus the six visits in `*RMR-CARE-SPECS*`, each dated by real month arithmetic from the handover date, ending with the retention release. |
| `RMR-ASBUILT` | As-built transmittal from `*RMR-ASBUILT-SPECS*`: discipline, suite and sheet count, totalled and dated, for the record set. |
| `RMR-TRAINING` | Training matrix from `*RMR-TRAINING-SPECS*`: session, audience, hours and attendance, with the operator hours totalled. |
| `RMR-HANDOVERREPORT` | Handover and aftercare report: the package, O&M, warranty and aftercare tables beside everything `*RMR-HANDOVER-LOG*` recorded, the defects raised and the month the period ends, written to a text file. |

### Practice development and quality suite (new in 20.0)
| Command | What it does |
| --- | --- |
| `RMR-QAUDIT` | Quality audit across the standard: every check in `*RMR-QA-SPECS*` with the suite it belongs to, its points and weight, the points earned (`PASS` full, `PARTIAL` half, `FAIL` nothing), the weighted percentage and a `CERTIFIED`, `SOUND`, `IMPROVE` or `AT RISK` verdict. |
| `RMR-CPDPLAN` | CPD plan: topic, provider, hours, attendees and due month for `*RMR-CPD-SPECS*`, turned into person-hours and hours per person against a 35 hour benchmark, with the sessions that are complete and the ones overdue. |
| `RMR-BIDBUILD` | Fee proposal: hours and rate for every stage and grade in `*RMR-BID-SPECS*`, then contingency, expenses, profit and central overhead and VAT, with the effective day rate the client is really paying. |
| `RMR-PRACTICEKPI` | Practice KPI dashboard: target, actual, unit and direction for `*RMR-PRACTICE-KPI-SPECS*`, banded `GREEN`, `AMBER` or `RED` — a lower-is-better indicator is banded the right way round. |
| `RMR-LESSONS` | Lessons learnt register: the project, category, lesson and the action it produced, `OPEN` or `CLOSED`, with the open actions counted by category. |
| `RMR-CAPACITY` | Staff capacity: allocated hours against contracted hours per person, including part time contracts, the weekly hours and cost, and everyone who is over-allocated. |
| `RMR-CLIENTSURVEY` | Client survey: the score out of ten per client, each row banded `PROMOTER`, `PASSIVE` or `DETRACTOR`, the average and the net promoter score. |
| `RMR-POLICY` | Policy review register: the review month and interval in `*RMR-POLICY-SPECS*` give the next review date, compared with today as `OK`, `DUE` or `OVERDUE`. |
| `RMR-PDREPORT` | Practice development report: the audit, CPD, fee proposal, KPIs, lessons, capacity, survey and policy register beside everything the session recorded, written to `RooMNRooF_Practice_Development.txt`. |

### Practice operations suite (new in 19.0)
| Command | What it does |
| --- | --- |
| `RMR-FEASIBILITY` | Feasibility options appraisal: land, build and fee outlay per scheme in `*RMR-FEASIBILITY-SPECS*`, the combined outlay, the benefit per month and a 50 / 50 score (benefit per month against the best, outlay against the cheapest), banded `PROTECT` at 95, `MAINTAIN` at 85, `REVIEW` at 75, otherwise `REDESIGN`. |
| `RMR-CONDITIONS` | Planning-condition tracker from `*RMR-CONDITION-SPECS*`: every condition with its due month, the months remaining from today, and a `DUE`, `AHEAD`, `OVERDUE` or `CLOSED` status against the register. |
| `RMR-ISSUEBOOK` | Drawing issue book: revision, purpose, title and issue date for the drawings in `*RMR-ISSUE-BOOK-SPECS*`, each aged against today into `0-30`, `31-60`, `61-90` or `OVER 90`, with the period and revision spelled out and the count still not revised for 90 days. |
| `RMR-FEESCHEDULE` | Fee and invoice schedule: every stage in `*RMR-FEE-SPECS*` priced against the agreed fee as a percentage, with the invoice month and a `PAID`, `DUE` or `PENDING` status, then the invoiced, paid and outstanding totals on a draw-down bar. |
| `RMR-RESOURCE` | Resource and utilisation plan: people, hours a week, rate and weeks per role in `*RMR-RESOURCE-SPECS*`, utilisation against a 37.5 hour week, the charged hours, the cost and a bar for every role, with the roles over 90 per cent called out. |
| `RMR-INFOMGMT` | ISO 19650 information-management check: each requirement in `*RMR-ISO-SPECS*` with its standard clause and a `DONE`, `PARTIAL` or `OPEN` status, scored with a partial counting one half, and a `CERTIFIED` / `SOUND` / `IMPROVE` / `AT RISK` verdict. |
| `RMR-RISKCOST` | Risk allowance: probability and impact for `*RMR-RISK-COST-SPECS*`, the expected exposure, the response (`AVOID` 0.10, `MITIGATE` 0.55, `TRANSFER` 0.70, `ACCEPT` 1.00) applied to give the residual exposure, and both bars against the gross. |
| `RMR-COMPETENCY` | Competency matrix: person, discipline, competency, level held and level required from `*RMR-COMPETENCY-SPECS*`, with every gap named and the number of people and gaps totalled. |
| `RMR-OPSREPORT` | Practice operations report: the feasibility options, conditions, issue book, fees, resources, ISO 19650 status and risk allowance beside everything `*RMR-OPS-LOG*` recorded this session, written to `RooMNRooF_Practice_Operations.txt`. |

### Portfolio and briefing suite (new in 18.0)
| Command | What it does |
| --- | --- | --- |
| `RMR-PORTFOLIO` | Portfolio dashboard: every project in `*RMR-PORTFOLIO-SPECS*` with its stage, value, committed spend and percentage, then three headline tiles (total value, committed, value per square metre) and a commitment bar. |
| `RMR-BRIEFCHECK` | Brief compliance check: asks the achieved value for each requirement in `*RMR-BRIEF-SPECS*` (the brief value is the default) and grades each one `MET` or `REVIEW`, then reports how many of the brief requirements are satisfied. |
| `RMR-OPTIONS` | Options appraisal: capital cost, benefit out of 10 and programme months per option in `*RMR-OPTION-SPECS*`, scored 60 per cent benefit and 40 per cent cost efficiency against the cheapest option, with the best score called out. |
| `RMR-RISKREG` | Risk register: likelihood, impact, score and band for every risk in `*RMR-RISK-SPECS*`, beside a five by five matrix coloured by band and the count of critical risks. |
| `RMR-STAKE` | Stakeholder map: influence and interest per stakeholder in `*RMR-STAKE-SPECS*`, each assigned to manage closely, keep satisfied, keep informed or monitor, beside the four quadrant grid. |
| `RMR-STAGEPLAN` | Stage plan: every stage in `*RMR-STAGE-SPECS*` with its start, end and week count, a month axis from November 2025 and one bar per stage on the same scale. |
| `RMR-KPISCORECARD` | KPI scorecard: target, actual, unit and RAG band for every indicator in `*RMR-KPI-SPECS*`, with the green, amber and red counts. |
| `RMR-DECISIONLOG` | Client decision log: asks up to twelve decisions, draws `DR-001` upward with the decision, who made it and the date, and exports `REF,DECISION,BY,DATE,STATUS` as a CSV. |
| `RMR-PORTREPORT` | Portfolio report: the portfolio with its total, the brief requirements, the options, the risks with their bands, the KPI targets and everything `*RMR-PORT-LOG*` recorded, written to a text file. |

### Facility management suite (new in 13.0)
| Command | What it does |
| --- | --- |
| `RMR-ASSET` | Asset tag. Pick the type from `*RMR-ASSET-TYPES*`, then the position: a square tag with a tick cross, the category above, the type below and an automatic `A-001` number. Each tag is kept in the session asset log. |
| `RMR-ASSETREG` | Asset register. Draws a schedule of the session log, or — in a fresh drawing — reads the `A-###` tags already drawn on `RMR-FM-ASSET`, so a register can be rebuilt from the drawing itself. |
| `RMR-ASSETLABEL` | Printable asset label sheet: three column blocks of numbered labels with location, life and a CAFM note, plus an optional CSV (`ID,TYPE,CATEGORY,LOCATION,LIFE_YEARS,COST`). |
| `RMR-MAINT` | Maintenance card for one asset: every task in `*RMR-MAINT-TASKS*` whose category is `ALL` or matches the asset category, with its frequency and priority. |
| `RMR-PPM` | 52 week planned maintenance planner: one row per task and one column per month, with a cell marked every time the task falls due. |
| `RMR-WORKORDER` | Work order card: `WO-###` number, asset, priority, description and the response time that priority carries — `P1` 4 hours, `P2` 24, `P3` 120, `P4` 480. |
| `RMR-CONDITION` | Condition grade 1–5 marker. Each grade in `*RMR-CONDITION-GRADES*` carries a label, the action it triggers and a brand colour, so the marker reads on a plot. |
| `RMR-LIFECYCLE` | Lifecycle forecast: installation year plus each asset's life gives a replacement year, with the replacement cost and a five year budget total. |
| `RMR-SPACESTD` | Space standard check: pick the use from `*RMR-SPACE-STANDARDS*`, enter the area and the occupants, and it draws the achieved density against the minimum and target with a `PASS` / `REVIEW` verdict. |
| `RMR-ROOMDATA` | Room data sheet card: number, name, area, occupancy, density, finishes and services, with the density worked out for you. |
| `RMR-OCCUPANCY` | Occupancy and utilisation for a whole building: density and the percentage of the 12 m² benchmark, with a bar and an over-benchmark warning. |
| `RMR-COMPLIANCE` | Statutory compliance register. Enter the last inspection month per item and it computes the next due month from the interval in `*RMR-COMPLIANCE-ITEMS*`, grading each item `OK`, `DUE` or `OVERDUE` against today. |
| `RMR-INSPECT` | Inspection stamp: area, inspector, date, result and the next inspection month, coloured by the result. |
| `RMR-FMREPORT` | Facility management report for the session: asset register, work orders, condition records, compliance status and the totals, written to a text file. |

### Production suite
| Command | What it does |
| --- | --- |
| `RMR-SCALE` | Sets the drawing scale by keyword (1:20 … 1:200), model or layout annotation space; syncs `DIMSCALE`, `CELTSCALE`, `LTSCALE`, `MSLTSCALE`, `PSLTSCALE` and the scale label. |
| `RMR-GRID` | Structural grid lines with lettered/numbered bubbles (skips I and O, then AA, AB…). |
| `RMR-AREA` | Computes room areas (closed boundary pick) and builds the m²/ft² area schedule table. |
| `RMR-HATCHLIB` / `RMR-HATCH` | 12-material hatch library; hatch a closed area by material keyword. |
| `RMR-COUNT` | Block takeoff by name and layer, optional CSV export, console report. |
| `RMR-CHECK` | Drawing QA pass (`ssget "X"` audit of layers/linetypes/styles/text) with PASS/REVIEW verdict, optional `.txt` report. |
| `RMR-PAGESETUP` | Named page setup with brand plot device, plot style and paper size. |
| `RMR-PUBLISH` | Writes a `.dsd` sheet set for one-click PDF publish of the drawing. |

All annotation commands ask for the symbol scale once per session and honour
`*RMR-ANNO-SCALE*` / `*RMR-ANNO-SPACE*` (model vs layout annotation).

## Editing the palette (group-wise, future-proof)

All visual data lives in plain editable tables near the top of the LISP:

- `*RMR-LAYER-SPECS*` — `("LayerName" "Group" (R G B) "Linetype" Lineweight "Description")`
- `*RMR-TEXT-STYLES*` — `(name font width oblique description)`
- `*RMR-DIMSTYLE-SPECS*` — `(name textheight arrowsize description)`
- `*RMR-MLEADER-SPECS*` — multileader style definitions
- `*RMR-BRAND-*` — INK / TERRACOTTA / TEAL / GOLD / SAND / BLUE / SLATE RGB triples
- `*RMR-HATCH-SPECS*`, `*RMR-STAMP-SPECS*`, `*RMR-NOTES*`, `*RMR-PAPER-SPECS*`,
  `*RMR-SCALE-SPECS*`, `*RMR-GRID-LETTERS*`, plot/publish defaults
- `*RMR-PROJECT*` — dotted-pair project data (CLIENT, PROJECT, JOB, STAGE, TITLE,
  DWGNO, REV, DATE, DRAWN, CHECKED, SCALE, SIZE) used by the title block,
  fields and schedules; save/load it with `RMR-PROJECT`.
- `*RMR-CLOUD-ARC*` — revision cloud bulge factor (default `0.65`)
- `*RMR-WALL-SPECS*` — wall types: `(Key Thickness Layer Description)`
- `*RMR-FINISH-SPECS*` — room finishes: `(Room Floor Skirting Wall Ceiling Notes)`
- `*RMR-SHEET-LIST*` — drawing register / transmittal rows:
  `(SheetNumber Title Scale Revision Status)`
- `*RMR-LEVEL-SPECS*` — level schedule rows: `(Level Height_mm Description)`
- `*RMR-KEYNOTES*` — keynote library: `(Number Text)`
- `*RMR-SUN-CITIES*` — reference latitudes for `RMR-SUNPATH`: `(City Latitude)`
- `*RMR-ZONE-BANDS*` — zone bands for `RMR-ZONE`: `(Label MaxArea_m2 (R G B) Pattern)`,
  a teal ramp `UNDER 5 → 5 TO 15 → 15 TO 30 → 30 TO 60 → OVER 60` m², all `ANSI31`
- `*RMR-SPEC-CLAUSES*` — specification clauses: `(Code Trade WorkSection ClauseText)`,
  12 clauses across 6 trades
- `*RMR-ABBREV-SPECS*` — abbreviation legend: `(Abbreviation Meaning)`
- `*RMR-REVISIONS*` — revision log: `(Revision Date Description By)`
- `*RMR-CHECKLIST-SPECS*` — pre-issue checklist: `(Group Item)`
- `*RMR-BUILDUP-SPECS*` — construction layers:
  `(Type Order LayerName Thickness_mm (R G B) Pattern Note)`, 17 layers across
  `EXTWALL / INTWALL / FLOOR / ROOF`
- `*RMR-PROGRAMME-SPECS*` — programme bars: `(Stage StartWeek Weeks ColourKey)`
- `*RMR-MOOD-SPECS*` — image board slots: `(Slot Caption)`
- `*RMR-RATE-SPECS*` — rate library: `(Code Description Unit Rate)`, 12 rates
  across `m`, `m²`, `m³` and `nr`. Units are drawn as `m`, `m2`, `m3`, `nr`
  so they fit a narrow table cell
- `*RMR-ELEMENT-SPECS*` — elemental cost plan: `(Element Allowance ColourKey)`,
  8 elements totalling **339,000.00** with the colour keys
  `SLATE / TERRA / GOLD / TEAL / BLUE / SAND`. `RMR-COSTPLAN`, `RMR-PERQM`,
  `RMR-CASHFLOW` and `RMR-QSREPORT` all read the same numbers
- `*RMR-AUTO-SEQUENCE*` — the automation runner steps:
  `(Label Action Argument)`, 8 steps from `STANDARD` through to `LOG`
- `*RMR-COLUMN-SPECS*` — column sizes: `(Mark Width_mm Depth_mm ColourKey)`,
  6 marks from `C1 230 x 230` to `C6 450 x 600`
- `*RMR-BEAM-SPECS*` — beam sizes:
  `(Mark Width_mm Depth_mm MaxSpan_mm ColourKey)`, 5 marks from
  `B1 230 x 400` to `B5 400 x 850`
- `*RMR-REBAR-SPECS*` — reinforcement: `(BarMark Diameter_mm Spacing_mm)`,
  `T12` to `T40`, spacing tightening as the bar grows
- `*RMR-DUCT-SPECS*` — duct sizes: `(Size Width_mm Height_mm ColourKey)`,
  6 sizes from `100 X 100` to `800 X 400`
- `*RMR-PIPE-SPECS*` — pipe sizes: `(Size Bore_mm ColourKey)`,
  6 bores from 15 mm to 76 mm
- `*RMR-SERVICE-ZONES*` — vertical bands:
  `(Zone Bottom_mm Top_mm ColourKey Description)`, 5 contiguous bands from
  `0` to `1250` mm
- `*RMR-SERVICE-LAYER-ZONES*` — which vertical zone each services layer
  occupies: `(Layer Zone)`, 13 rows. `RMR-CLEARANCE` reads both tables, so
  retargeting a service is a one-row edit
- `*RMR-DETAIL-SPECS*` — the detail library:
  `(Number Title Scale Category)`, 12 details across
  `ROOF / FLOOR / WALL / OPENING`
- `*RMR-JUNCTION-SPECS*` — junctions: `(Type Category LegA LegB Description)`,
  6 junctions. `LegA` and `LegB` name a type in `*RMR-BUILDUP-SPECS*`, so
  adding a junction is a one-row edit and changing a build-up updates every
  junction that uses it
- `*RMR-MATERIAL-R-SPECS*` — thermal properties:
  `(Material Lambda_WmK Thickness_mm Note)`, 8 materials from
  `PIR INSULATION` at 0.022 to `CONCRETE` at 1.130 W/mK
- `*RMR-FIRE-SPECS*` — fire ratings: `(Rating Minutes ColourKey Note)`,
  `NFR` through to `FD120`
- `*RMR-ACOUSTIC-SPECS*` — acoustic ratings: `(Rating Rw_dB Note)`,
  5 ratings from `Rw 38` to `Rw 58`
- `*RMR-ASSET-TYPES*` — asset types:
  `(Code Category LifeYears Cost MaintMonths Note)`, 12 types across mechanical,
  vertical transport, electrical, fire and fabric. `RMR-ASSET`,
  `RMR-ASSETLABEL` and `RMR-LIFECYCLE` all read it
- `*RMR-MAINT-TASKS*` — maintenance tasks:
  `(Code Task Category FreqMonths Priority Note)`, 12 tasks. Category `ALL`
  applies to every asset; any other value must match an asset category
- `*RMR-CONDITION-GRADES*` — `(Grade Label Action ColourKey)`, grades 1 to 5
- `*RMR-COMPLIANCE-ITEMS*` — `(Item Regulation IntervalMonths Owner)`, 8 items
- `*RMR-SPACE-STANDARDS*` — `(Key Use Min_m2 Target_m2 Note)`, 7 uses
- `*RMR-FABRIC-TARGETS*` — `(Element Target_U Max_U Note)`, 6 elements. The
  target is the notional building value and `Max_U` the Part L limiting value
- `*RMR-THERMAL-BRIDGES*` — `(Type Psi_WmK Note)`, 6 junction types
- `*RMR-ENERGY-CARRIERS*` — `(Key Fuel Unit PricePerKWh kgCO2PerKWh Note)`,
  6 fuels with the current price and carbon factor
- `*RMR-LZC-SPECS*` — `(Key Name UnitCost kWhPerM2PerYear CO2Saved Note)`,
  6 low carbon technologies
- `*RMR-WATER-FIXTURES*` — `(Key Name LitresPerUse FlowRate Note)`, 6 fixtures
- `*RMR-WATER-BENCHMARKS*` — `(Key Use LitresPerPersonPerDay Note)`, 6 uses
- `*RMR-DAYLIGHT-TARGETS*` — `(Key Use MinFactor TargetFactor Note)`, 6 uses
- `*RMR-OVERHEAT-LIMITS*` — `(Key Threshold_C Note)`, 4 uses
- `*RMR-CARBON-SPECS*` — `(Material kgCO2PerKg Density_kgm3 Note)`,
  10 materials
- `*RMR-ROAD-SPECS*` — `(Type Width_m KerbRise_m Note)`, 6 roads
  (ESTATE, ACCESS, FOOTWAY, CYCLEWAY, YARD, DRIVE)
- `*RMR-DRAIN-SPECS*` — `(Type Diameter_mm MinRise MinRun Note)`, 6 pipe
  types with the minimum gradient written as 1 in *MinRun*
- `*RMR-MANHOLE-SPECS*` — `(Type Diameter_mm Class Depth_m Note)`, 6
  chambers with their cover class (A15 to D400)
- `*RMR-SURFACE-SPECS*` — `(Type CostPerSqm LifeYears Permeable Note)`,
  6 surfacing types
- `*RMR-EXTWORKS-SPECS*` — `(Item Unit Rate Note)`, 10 external works
  items priced at a unit rate
- `*RMR-ROADMARK-SPECS*` — `(Mark Width_mm Gap_mm Note)`, 6 markings
- `*RMR-CONTOUR-SPECS*` — `(Interval_m Note)`, 5 contour intervals
- `*RMR-BOND-SPECS*` — `(Pattern OffsetRatio Note)`, 4 paving bonds
- `*RMR-PACKAGE-SPECS*` — `(Lot Title ContractForm Weeks Note)`, 8 tender
  packages from main works to specialist installation
- `*RMR-PROCURE-SPECS*` — `(Activity Title Days Note)`, 7 procurement
  activities, 40 days in total
- `*RMR-BOQ-SPECS*` — `(Item Description Unit Rate Note)`, 10 bill items,
  eight measured and two provisional sums
- `*RMR-TENDER-SPECS*` — `(Grade Description Action)`, 5 tender grades A to E
- `*RMR-RFI-SPECS*` — `(Type Priority ResponseDays Note)`, 6 query types
- `*RMR-CONTRACT-SPECS*` — `(Form Title DefectsMonths Note)`, 6 contract
  forms including JCT, NEC4 and DOM/2
- `*RMR-CHANGE-SPECS*` — `(Ref Title LeadDays Note)`, 6 change types
- `*RMR-ISSUE-SPECS*` — `(Type Title Size Purpose)`, 6 document types
- `*RMR-HANDOVER-SPECS*` — `(Ref Item Responsible Format Note)`, 8 handover
  package items
- `*RMR-OM-SPECS*` — `(No Section Author Scope)`, 6 O&M manual sections
- `*RMR-DEFECT-SPECS*` — `(Code Category Description ResponseDays Action)`,
  7 defect categories
- `*RMR-WARRANTY-SPECS*` — `(Element Cover Years Basis)`, 7 warranties from
  2 to 60 years
- `*RMR-CARE-SPECS*` — `(Month Visit Who Purpose)`, 6 aftercare visits
- `*RMR-ASBUILT-SPECS*` — `(Discipline Suite Sheets Note)`, 5 record suites,
  67 sheets
- `*RMR-TRAINING-SPECS*` — `(Ref Session Audience Hours Note)`, 6 sessions,
  14 hours
- `*RMR-HO-CHECK*` — `(No Item Stage Evidence)`, 10 checklist items
- `*RMR-PORTFOLIO-SPECS*` — `(Code Project Stage Value Committed Area)`,
  6 live projects, 17,460,000 in value and 7,150,000 committed
- `*RMR-BRIEF-SPECS*` — `(Ref Requirement Target Unit Priority Note)`,
  8 brief requirements
- `*RMR-OPTION-SPECS*` — `(Code Scheme Capital Months Benefit Note)`, 4
  options from a refurbishment to a rebuild
- `*RMR-RISK-SPECS*` — `(Ref Risk Likelihood Impact Owner)`, 8 risks
  scored 6 to 15
- `*RMR-STAKE-SPECS*` — `(Stakeholder Role Influence Interest Strategy)`,
  8 stakeholders
- `*RMR-STAGE-SPECS*` — `(Stage Title From To Weeks)`, 8 stages over
  32 months
- `*RMR-KPI-SPECS*` — `(KPI Target Actual Unit Direction Note)`, 8
  indicators, each banded green, amber or red
- `*RMR-FEASIBILITY-SPECS*` — `(Code Scheme Land Build Fees Months Benefit)`,
  4 options from a refurbishment to a rebuild
- `*RMR-CONDITION-SPECS*` — `(Ref Condition Due Applied Status)`, 8
  planning conditions with their months and status
- `*RMR-ISSUE-BOOK-SPECS*` — `(Sheet Title Rev Issued Purpose Note)`, 10
  drawings with their revision, issue date and recipient
- `*RMR-FEE-SPECS*` — `(Code Stage Pct InvoiceMonth Value Status Note)`, 8
  fee stages totalling 100 per cent of the agreed fee
- `*RMR-RESOURCE-SPECS*` — `(Role No WeekHours Rate Weeks Note)`, 8 roles
  at a 37.5 hour week
- `*RMR-ISO-SPECS*` — `(Ref Requirement Standard Status Note)`, 8 ISO 19650
  requirements
- `*RMR-RISK-COST-SPECS*` — `(Ref Risk Probability Impact Response Note)`,
  8 costed risks with their response
- `*RMR-COMPETENCY-SPECS*` — `(Person Discipline Competency Level Required)`,
  10 competency rows across 5 people
- `*RMR-QA-SPECS*` — `(Ref Check Suite Points Weight Status)`, 12 audit
  checks weighted so the score is not just a count
- `*RMR-CPD-SPECS*` — `(Ref Topic Provider Hours Due Done Attendees)`,
  9 sessions with their attendees
- `*RMR-BID-SPECS*` — `(Stage Title Role Hours Rate)`, 8 fee stages with a
  grade and a rate
- `*RMR-PRACTICE-KPI-SPECS*` — `(Ref KPI Target Actual Unit Direction)`,
  8 indicators, each banded green, amber or red
- `*RMR-LESSON-SPECS*` — `(Ref Project Category Lesson Action Status)`,
  8 lessons with the action each one produced
- `*RMR-CAPACITY-SPECS*` — `(Person Role Contracted Allocated Rate)`, 8
  people including part time contracts
- `*RMR-SURVEY-SPECS*` — `(Ref Client Stage Score Comment)`, 8 responses
  scored 0 to 10
- `*RMR-POLICY-SPECS*` — `(Ref Policy Owner Reviewed Interval)`, 8 policies
  with their review intervals in months

Groups currently shipped (117 layers in fifteen groups): **Control, Main Theme,
Furniture, Structural, Plumbing, Services, Facility, Sustainability, Site,
Procurement, Handover, Portfolio, Practice, Development, Annotation,
Presentation**. Version 4.0 adds `RMR-A-MATCH` (match / break / cut
lines, phantom) and `RMR-PRES-VPORT` (viewport frames and labels) to those groups.
Version 11.0 adds the whole **Services** group — `RMR-E-DUCT`, `RMR-E-GRILLE`,
`RMR-E-PIPE`, `RMR-E-EQUIP`, `RMR-E-POWER`, `RMR-E-LIGHT`, `RMR-E-TRAY`,
`RMR-E-DATA` and `RMR-E-SPRINK` — so every MEP discipline has its own
true-colour layer. Version 12.0 adds `RMR-A-FIRE` and `RMR-A-ACOUSTIC` to the
annotation group, and version 13.0 adds the whole **Facility** group —
`RMR-FM-ASSET`, `RMR-FM-MAINT`, `RMR-FM-ROOM` and `RMR-FM-ROUTE`, and
version 14.0 adds the **Sustainability** group — `RMR-ES-FABRIC`,
`RMR-ES-ENERGY`, `RMR-ES-CARBON`, `RMR-ES-WATER` and `RMR-ES-DAYLIGHT` — and
version 15.0 adds the **Site** group — `RMR-C-ROAD`, `RMR-C-KERB`,
`RMR-C-MARK`, `RMR-C-PROFILE`, `RMR-C-CONTOUR`, `RMR-C-DRAIN`,
`RMR-C-MANHOLE`, `RMR-C-PAVING`, `RMR-C-EARTH` and `RMR-C-SITE`, so the
civil work has its own true-colour layers as well, and version 16.0 adds the
**Procurement** group — `RMR-PR-PACK`, `RMR-PR-DOC`, `RMR-PR-PROG`,
`RMR-PR-BOQ`, `RMR-PR-BID`, `RMR-PR-RFI`, `RMR-PR-ISSUE`,
`RMR-PR-CONTRACT` and `RMR-PR-CHANGE`, and version 17.0 adds the
**Handover** group — `RMR-HO-CERT`, `RMR-HO-MANUAL`, `RMR-HO-DEFECT`,
`RMR-HO-WARRANTY`, `RMR-HO-CARE`, `RMR-HO-ASBUILT` and `RMR-HO-TRAIN`, and
version 18.0 adds the **Portfolio** group — `RMR-PF-BOARD`, `RMR-PF-BRIEF`,
`RMR-PF-OPTION`, `RMR-PF-RISK`, `RMR-PF-STAKE`, `RMR-PF-STAGE`,
`RMR-PF-KPI` and `RMR-PF-DECIDE`, and version 19.0 adds the **Practice**
group — `RMR-OP-FEAS`, `RMR-OP-COND`, `RMR-OP-ISSUE`, `RMR-OP-FEE`,
`RMR-OP-RES`, `RMR-OP-ISO`, `RMR-OP-RISK` and `RMR-OP-COMP`, and version 20.0
adds the **Development** group — `RMR-PD-QA`, `RMR-PD-CPD`, `RMR-PD-BID`,
`RMR-PD-KPI`, `RMR-PD-LESSON`, `RMR-PD-CAP`, `RMR-PD-SURV` and `RMR-PD-POL`.
Add a
row (or a whole new group) and every generator,
legend, layer-group command and the preview tool pick it up automatically. For
non-LISP workflows use `RMR-EXPORT-PALETTE` / `RMR-IMPORT-PALETTE` (CSV round-trip).

Layer descriptions are stored the AutoCAD-native way: XDATA under
`AcAecLayerStandard` plus the COM `Description` property where ActiveX exists, so they
show up in the Layer Properties Manager.

## Production workflow cheat-sheet

```text
RMR-PRO-SETUP        ; once per office / template
RMR-LAYOUTS  A1      ; layout: paper + title block + scaled viewport
RMR-SHEET  A1        ; frame + title block (model-space sheet)
RMR-SCALE  1:50 LAYOUT
RMR-GRID             ; structural bubbles
RMR-HATCH            ; materials
RMR-ROOMTAG          ; room tags with areas
RMR-AREA             ; area schedule
RMR-WALL  RMR-STAIR        ; parametric walls and stairs
RMR-SECTION RMR-ELEVATION RMR-MATCHLINE RMR-BREAKLINE RMR-REVCLOUD
RMR-DIM                ; dimensions on the right style and layer
RMR-SYMBOLS RMR-DOORSCHED
RMR-KEYNOTE RMR-LEVEL RMR-DETAIL RMR-NORTH
RMR-NOTES  RMR-REVTABLE  RMR-STAMP
RMR-FINISHES  RMR-SHEETREG   ; finishes and drawing register
RMR-BOM  RMR-LENGTH          ; quantities
RMR-XREFLIST                 ; check attached references
RMR-FINDTEXT         ; global wording fixes
RMR-PROJECT FILLTITLE ; push project data into every title block
RMR-LAYERSTATE SAVE / RMR-STANDARDIZE  ; freeze a state, force BYLAYER
RMR-CLEAN  RMR-DWGPROPS      ; clean up and stamp the properties
RMR-STRAY  RMR-REPORT        ; audit layers, print the standard
RMR-CHECK            ; QA before issue
RMR-PAGESETUP  RMR-PUBLISH
RMR-SUNPATH  RMR-FALL  RMR-DRAIN   ; site studies
RMR-PARK  RMR-TILE  RMR-RCP        ; setout and services
RMR-LEVELSCHED  RMR-KEYLIB         ; schedules and legends
RMR-CLASH  RMR-ZONE                ; coordinate before issue
RMR-ROOF  RMR-RAIL                 ; roof plan and balustrade
RMR-WINDOWSCHED                    ; glazing quantities
RMR-BLKSWAP  RMR-RENUMBER  RMR-TEXTALIGN
RMR-INFO  RMR-ORIENT               ; interrogate and orientate
RMR-SPECNOTE  RMR-SPECINDEX         ; specification clauses
RMR-ABBREV  RMR-REVLIB              ; legend and revision history
RMR-ROOMSCHED  RMR-DOCLIST          ; room data and folder contents
RMR-SHEETINDEX  RMR-COVER           ; index and cover sheet
RMR-CHECKLIST  RMR-DOCSHEET         ; check, then lay out the doc sheet
RMR-AXO  RMR-ROOMVIEW               ; massing and interior perspective
RMR-BUILDUP  RMR-SWATCH             ; build-up and material board
RMR-COLOURBOARD  RMR-MOODBOARD      ; colour and image boards
RMR-AREACHART  RMR-PROGRAMME        ; area and programme charts
RMR-BRANDING  RMR-PRESENTSHEET      ; masthead and presentation sheet
RMR-SURVEY  RMR-MEASURE             ; survey in, quantities out
RMR-QUANTITY  RMR-RATES             ; priced takeoff
RMR-COSTPLAN  RMR-PERQM             ; elemental plan and cost per m2
RMR-CASHFLOW  RMR-CSVIMPORT         ; spend curve and any table
RMR-VALIDATE  RMR-QSREPORT          ; check, then write the report
RMR-ALIAS                           ; short aliases + RooMNRooF.pgp
RMR-TOOLPALETTE                     ; RooMNRooF.mnu menu and toolbar
RMR-AUTO                            ; run the standard end to end
RMR-BATCH                           ; script a whole folder of drawings
RMR-COLUMN  RMR-BEAM                 ; columns and beams from the size tables
RMR-FOUNDATION  RMR-REBAR            ; pads, strips and reinforcement
RMR-SLABPANEL  RMR-SETOUT            ; panels and setting-out coordinates
RMR-STRUCTSCHED                      ; structural element schedule
RMR-DUCT  RMR-PIPE  RMR-TRAY         ; ductwork, pipework, containment
RMR-LIGHTING  RMR-SPRINKLER          ; lighting and sprinkler grids
RMR-MEPSCHED  RMR-CLEARANCE          ; services schedule and zone check
RMR-DETAILLIB  RMR-JUNCTION          ; library and parametric junctions
RMR-DETAILTAG  RMR-DETLOC            ; tag the detail, locate the detail
RMR-DIMCHAIN  RMR-DETSCALE           ; dimension chain and detail scale
RMR-MATKEY  RMR-UVALUE               ; materials key and thermal check
RMR-FIRESTOP  RMR-ACOUSTIC           ; fire and acoustic ratings
RMR-SPECLINK  RMR-DETINDEX           ; link to spec, index the details
RMR-DETSHEET  RMR-CHECKDETAIL        ; lay out the sheet, then check it
RMR-ASSET  RMR-ASSETREG              ; tag the kit, list the kit
RMR-ASSETLABEL  RMR-MAINT            ; print the labels, plan the upkeep
RMR-PPM  RMR-WORKORDER               ; the year ahead, then today's job
RMR-CONDITION  RMR-LIFECYCLE         ; how it is now, when it needs replacing
RMR-SPACESTD  RMR-ROOMDATA           ; is the space right, what is in the room
RMR-OCCUPANCY  RMR-COMPLIANCE        ; utilisation, then the statutory register
RMR-INSPECT  RMR-FMREPORT            ; stamp the visit, report the month
RMR-FABRIC  RMR-UVALUES              ; is the fabric good enough
RMR-THERMBRIDGE  RMR-ENERGYDEMAND    ; where the heat leaks, what it costs
RMR-CARBON  RMR-EMBODIED             ; running carbon, then built-in carbon
RMR-PV  RMR-LZC                      ; what a renewable would give back
RMR-WATER  RMR-DAYLIGHT              ; litres and daylight
RMR-OVERHEAT  RMR-ESREPORT           ; comfort check, then the report
RMR-ROAD  RMR-KERB                    ; carriageway, then the kerbs
RMR-ROADMARK  RMR-ROADPROFILE         ; markings and the long section
RMR-CONTOUR  RMR-CUTFILL              ; levels, then the earthworks
RMR-DRAINAGE  RMR-MANHOLE  RMR-GULLY  ; the run, the chambers, the gullies
RMR-PAVING  RMR-EXTWORKS              ; bonds off the kerb, then the rates
RMR-CIVILREPORT                       ; the civil record for the session
RMR-TENDER  RMR-PROCURE               ; the package, then the route to site
RMR-BOQ  RMR-BIDCOMPARE               ; price it, then compare the bids
RMR-TENDERMATRIX                      ; mark the tenders
RMR-RFI  RMR-RFILOG                   ; ask, then keep the register
RMR-ISSUELOG  RMR-CONTRACT            ; what went out, on what terms
RMR-CHANGE  RMR-PROCREPORT            ; the change, then the report
RMR-HANDOVER  RMR-OMMANUAL            ; sign it off, then hand it over
RMR-DEFECT  RMR-DEFECTLOG             ; log the fault, keep the register
RMR-WARRANTY  RMR-AFTERCARE           ; how long it lasts, then the visits
RMR-ASBUILT  RMR-TRAINING             ; the record set, then the operators
RMR-HANDOVERREPORT                    ; the aftercare record for the client
RMR-TRANSMITTAL      ; issue record for the set
RMR-BACKUP           ; timestamped safety copy
RMR-SAVE-TEMPLATE    ; freeze as .DWT
```

## Preview sheet and QA tooling

`tools/make_preview_dxf.py` parses the LISP data tables (it never hard-codes palette
values) and rebuilds eighteen A1 sheets: the standard sheet (below) and
`RooMNRooF_PRO_Studio_Suite.dxf`, which previews the 4.0 studio suite — layout and
viewport setup, the branded `RMR-TITLEBLOCK`, section / elevation / match / break /
cloud markers, the `RMR-SYM-*` symbol gallery, a door schedule and the project-data
panel — and `RooMNRooF_PRO_Delivery_Suite.dxf`, which previews the 5.0 delivery
suite: a mitred parametric wall plan, a 16-riser stair, the takeoff readout and
bill of materials, the finishes schedule, drawing register, transmittal record,
xref register and the housekeeping panel — and
`RooMNRooF_PRO_Site_Services_Suite.dxf`, which previews the 6.0 site and services
suite: the solar study diagram, a drainage run with invert levels, parking bays,
a tiling setout, a reflected ceiling plan, the level schedule, the keynote legend
and a report excerpt, and `RooMNRooF_PRO_Coordination_Suite.dxf`, which previews the
7.0 coordination suite: a clash check on two overlapping service runs, hip and gable
roof plans with the ridge lengths, a balustrade with spaced posts and the glazing
schedule, the zone plan with its band legend, the block swap / renumber / text-align
fixes and the object information report with the true-north rotation, and
`RooMNRooF_PRO_Documentation_Suite.dxf`, which previews the 8.0 documentation
suite: a specification clause note, the clause index grouped by trade, the
abbreviations legend, the revision history with the current revision marked, the
room data schedule, the sheet index grid, the pre-issue checklist and a cover-sheet
thumbnail, and `RooMNRooF_PRO_Presentation_Suite.dxf`, which previews the 9.0
presentation suite: an axonometric mass beside the plan footprint it came from, a
one point interior perspective with its floor grid, an external wall build-up with
leaders, the material swatch board, the colour reference board, the programme bar
chart, the area chart with the brand masthead and the image board, and
`RooMNRooF_PRO_Quantity_Suite.dxf`, which previews the 10.0 quantity and
automation suite: the 12-rate library, a 12-point measured survey with its
traverse, an 8-line priced takeoff with its total, the elemental cost plan
bars, the cost per m² dashboard against a benchmark, the weekly spend bars with
the cumulative S curve, a CSV import table, the validation verdict and the
eight automation steps with the alias and menu output, and
`RooMNRooF_PRO_Structural_MEP_Suite.dxf`, which previews the 11.0 structural and
MEP suite: a 3 x 2 column grid with two beams, three pads on a strip with three
rebar runs, a six-panel slab with its schedule, three duct sizes, three pipe
sizes above a cable tray, a luminaire grid with its switch, a sprinkler grid with
coverage circles, the vertical service zone diagram with its verdict, and the
structural and services schedules, and `RooMNRooF_PRO_Detailing_Suite.dxf`,
which previews the 12.0 construction detailing suite: six captioned detail
frames, an eaves junction built from the roof and external wall build-ups, a
locator plan with two detail bubbles, a dimension chain with witness ticks
over a metric scale bar, the materials key for an external wall, a U value
calculation with its layer resistances, a fire compartment line and an
acoustic partition with the ratings table, a specification link block above
the detail index, and the A1 detail sheet in miniature with the compliance
verdict, and `RooMNRooF_PRO_Facility_Management_Suite.dxf`, which previews the
13.0 facility suite: asset tags and a register, a PPM planner, a compliance
table with an inspection stamp, a maintenance card beside a work order card,
the condition grades, a lifecycle table with a five year budget chart, a room
data sheet beside a space standard check, an occupancy panel with the space
budget and six asset labels, and
`RooMNRooF_PRO_Energy_Sustainability_Suite.dxf`, which previews the 14.0
energy suite: an external wall section with its U value and verdict, the U
value schedule, a thermal bridge table with a junction diagram, energy demand
and the rating ladder, a photovoltaic array with payback, water use against
the benchmarks, daylight and overheating panels, operational and embodied
carbon, the sustainability report cover and a low carbon payback comparison,
and `RooMNRooF_PRO_Site_Civil_Infrastructure_Suite.dxf`, which previews the
15.0 site and civil suite: the road corridor with its offset kerb lines and
kerb section beside the road type table, the longitudinal profile with its
chainage axis and levels, the contour plan and the cut and fill section, the
drainage run with its invert schedule, the gully run and a manhole callout,
the running bond and herringbone paving panels, the external works schedule
with its total, the marking standards panel and the civil report cover, and
`RooMNRooF_PRO_Procurement_Contract_Suite.dxf`, which previews the 16.0
procurement suite: the tender package cover with its contents list beside
the lot table, the procurement programme with its week grid and bars, the
priced bill with its total, the tender comparison chart with the four cost
bands, the assessment matrix, the RFI card beside the query table, the issue
register over a transmittal slip, the contract data sheet with its four
headline figures and the defects table, and the change record beside the
procurement report block, and `RooMNRooF_PRO_Handover_Aftercare_Suite.dxf`,
which previews the 17.0 handover suite: the handover checklist with its
sign-off boxes and completion count, the O&M manual index, a defect notice
beside the response time table, the warranty register with calculated expiry
dates, the twelve month aftercare band with its visits, the as-built
transmittal above the training matrix, and the handover report with its
contents counts, and `RooMNRooF_PRO_Portfolio_Briefing_Suite.dxf`, which
previews the 18.0 portfolio suite: the KPI scorecard with its RAG counts, the
portfolio dashboard with its three value tiles and commitment bar, the brief
compliance table with its MET and REVIEW verdicts, the options appraisal with
its scored bars, the risk register beside the banded five by five matrix, the
stakeholder table over its four quadrant grid, the stage plan with its month
axis and eight bars, a six project programme chart on the same axis, and the
portfolio report as it prints, and `RooMNRooF_PRO_Practice_Operations_Suite.dxf`,
which previews the 19.0 practice operations suite: the fee and invoice schedule
with its draw-down bar, the issue book with its age strip, the feasibility
appraisal with its scored bars, the planning-condition tracker, the resource
table with its utilisation bars, the ISO 19650 check with its verdict, the risk
allowance with its gross, expected and residual bars, the competency matrix with
its gaps, and the practice operations report as it prints, and
`RooMNRooF_PRO_Practice_Development_Suite.dxf`, which previews the 20.0
practice development suite: the weighted quality audit with its earned bar, the
CPD plan with its completion ticks, the fee proposal, the practice KPI
dashboard with its RAG blocks, the lessons learnt register, the staff capacity
table, the client survey and the policy register, beside the development report
as it prints.
The standard sheet contains: sample 1:50 apartment plan with walls,
doors, glass, columns, furniture, plumbing, grid bubbles, room tags, dimensions,
keynotes, level datum, section marker, north arrow, scale bar, area schedule,
revision table, layer palette legend, text-style samples, symbol gallery, the
12-material hatch strip, general notes and the command panel. Regenerate with:

```bash
python -m venv .venv-rmr && .venv-rmr/bin/pip install ezdxf matplotlib
./.venv-rmr/bin/python autocad/tools/make_preview_dxf.py
./.venv-rmr/bin/python autocad/tools/check_preview_sheets.py   # layout audit
```

`tools/check_preview_sheets.py` reads the generated DXFs back and reports copy that
runs outside the sheet frame and text boxes that would print on top of each other.
Current state across the eighteen sheets: **0 problems** (5,576 text entities
and 4,975 geometry entities checked).

`tools/rmr_lint.py` statically checks the LISP before every delivery (string
termination, parenthesis balance, defun argument/local hygiene, duplicate defuns,
undeclared `setq`, unknown function calls, quoted-symbol references and unset global
variables). Current state: **PASS**, 0 findings (802,712 bytes / 18,591 lines, 495 defuns,
224 commands).

```bash
python3 autocad/tools/rmr_lint.py autocad/RooMNRooF_Master.lsp
```

## Notes and limitations

- `RMR-AXO` fills only the vertical faces whose outward normal points at the
  viewer. Footprints are reversed to counter-clockwise first, so the test works
  whichever way the polyline was drawn; it is exact for convex footprints and a
  good approximation for concave ones.
- `RMR-ROOMVIEW` places the back wall as a fraction of the distance from each
  front corner to the vanishing point, which is a drawing convention rather than
  a true perspective divide. Depths between about 0.3 and 0.85 read well.
- `RMR-BUILDUP`, `RMR-SWATCH` and `RMR-ZONE` all hatch through the `-HATCH`
  command line, so the patterns must exist in the drawing. `SOLID` is handled
  separately because it has no scale or angle prompt.
- `RMR-ROOMSCHED` reads the area of whatever object you pick, so any closed
  polyline, circle or hatch works; objects with no `Area` property are skipped
  and the finish columns fall back to `-` when the room name is not in
  `*RMR-FINISH-SPECS*`.
- `RMR-DOCLIST` uses `vl-directory-files` on `DWGPREFIX`, so it lists the folder
  of the saved drawing, not the folder you last browsed to.
- `RMR-COVER` and `RMR-DOCSHEET` draw at paper size in model space (the same
  convention as `RMR-SHEET`), so their text is sized by the sheet scale factor
  rather than the annotation scale. Give them a scale of `1.0` for a true A1.
- `RMR-SPECINDEX` groups *contiguous* trades only: sort `*RMR-SPEC-CLAUSES*` by
  trade if you reorder it, or the same trade will head two bands.
- `RMR-CLASH` compares bounding boxes, not solids: two objects whose boxes overlap
  but whose geometry does not will still be listed. Treat the output as a review
  list to walk through, not as a clash engine result.
- `RMR-ROOF` takes the longer picked edge as the ridge direction, so the same two
  corners give a hip ridge of `long − short` and a gable ridge of the full length.
- `RMR-RAIL` walks each polyline segment separately and skips the first post of every
  segment after the first, so a shared corner vertex gets one post, not two.
- `RMR-BLKSWAP` rebuilds inserts with `entmake`; attributed inserts (DXF 66 = 1) are
  skipped and reported, so check the skip count before trusting a furniture swap.
- `RMR-ALIAS` registers aliases for the current session only. Merge the lines it
  writes into `acad.pgp` and run `REINIT` to make them permanent, and remember
  an alias is refused if AutoCAD already uses that name for something else —
  the command reports how many were skipped.
- `RMR-AUTO` runs against the current drawing and writes its log to `DWGPREFIX`.
  It sets `EXPERT` and `CMDECHO` around the purge passes and restores both
  afterwards, but it cannot undo the standard it builds, so work on a copy the
  first time.
- `RMR-BATCH` writes a plain `.scr` and opens each drawing in turn. It sets
  `FILEDIA 0` while the script runs and back to `1` at the end; check the
  `(load "RooMNRooF_Master.lsp")` line resolves on the machines that will run it.
- `RMR-CASHFLOW` spreads each stage evenly across its own weeks, so a stage
  with no duration contributes nothing and overlapping stages simply add
  together in the weeks they share.
- `RMR-SURVEY` expects the last three fields of every row to be the easting,
  northing and level, so a header row is skipped automatically, and rows where
  all three are zero are treated as blanks.
- `RMR-BEAM`, `RMR-DUCT`, `RMR-PIPE` and `RMR-TRAY` all offset a picked
  centre-line path, so a route that turns back on itself inside its own width
  will self-intersect at the corner. Keep the turn radius wider than the
  section.
- `RMR-REBAR` draws hooks at a fixed annotation-scale length, not at the real
  bend radius. Use it as a callout on a plan, not as a bending schedule.
- `RMR-SLABPANEL` and the two grid commands (`RMR-LIGHTING`, `RMR-SPRINKLER`)
  round the count with `fix`, so the last cell is clipped to the boundary and
  may be narrower than the module.
- `RMR-CLEARANCE` assigns a service to a zone from
  `*RMR-SERVICE-LAYER-ZONES*`, one zone per layer. A service that genuinely
  occupies two bands has to be modelled on two layers or checked by hand.
- `RMR-DUCT` and `RMR-PIPE` hatch through the `HATCH` command line, so the
  pattern must exist in the drawing; `ANSI31` ships with the standard.
- `RMR-SETOUT` divides the picked coordinates by the units-per-metre factor,
  so it reports metres in a metric drawing and the same numbers scaled in a
  millimetre drawing. Give it `0.001` for a millimetre drawing.
- `RMR-ENERGYDEMAND` is a benchmark model, not a building simulation:
  45 kWh/m² plus 0.55 kWh per weekly operating hour, multiplied by the floor
  area. Use it to compare options, not to demonstrate compliance — a Part L
  submission needs the notional building model from an approved tool.
- `RMR-DAYLIGHT` is the BRE *average* daylight factor for a simple rectangular
  room with a vertical window. It does not model obstructions, splayed
  reveals, rooflights or the no-sky line, so treat it as a first check.
- `RMR-OVERHEAT` compares an entered peak temperature and an entered hour
  count against the threshold. It does not run a summer simulation, so both
  figures have to come from a dynamic model or from monitoring.
- `RMR-THERMBRIDGE` applies the psi values in the table to the counts you
  enter. A certified detail with a published psi value should always be
  preferred to the generic value, and the table is there to be edited.
- `RMR-FABRIC` and `RMR-UVALUES` read the lambda map in `RMR:BuildupLambda`,
  because build-up layer names are drawing descriptions rather than material
  names. If you add a new layer name to `*RMR-BUILDUP-SPECS*`, add it to the
  map as well or it will fall back to a lambda of 0.500.
- `RMR-PORTFOLIO` reads the values in `*RMR-PORTFOLIO-SPECS*`; it does not
  total a cost plan. The committed figure is entered spend, so a project with
  a live valuation wants that number updated before the dashboard is issued.
- `RMR-BRIEFCHECK` compares the achieved value with the brief value at two
  decimal places and nothing else: a requirement that is met on one home and
  missed on another still reads `MET` if the average matches. Enter the
  governing figure, not a mean, when the brief is about a minimum.
- `RMR-OPTIONS` scores benefit out of 10 and cost efficiency out of 10; it
  does not price the programme. A scheme that is cheaper and faster can lose
  to one with a higher entered benefit, so the weighting is only as good as
  the benefit score behind it.
- `RMR-RISKREG` multiplies likelihood by impact and nothing else. It carries
  no mitigation factor and no residual score, so re-score a risk by editing
  the two numbers in the table once a mitigation is in place.
- `RMR-STAKE` places a stakeholder on the grid from the two scores only; the
  strategy text is the one in the table and is not rewritten by the command.
- `RMR-STAGEPLAN` draws the dates in the table, not a linked programme: it
  has no logic links and no float, and the week count is months times 4.345
  rounded, so it will differ by a week or two from a proper schedule.
- `RMR-KPISCORECARD` reads a zero target as a difference in the actual units
  rather than a percentage, because a percentage of zero has no meaning. Every
  other KPI is banded on the percentage variance.
- `RMR-DECISIONLOG` records what you type in the session. It does not read a
  previous log back, so the register grows from the drawing and the attachment,
  not from the LISP file.
- `RMR-HANDOVER` counts what you tick; it does not check that the evidence
  actually exists or that the document has been signed. Treat `READY TO HAND
  OVER` as the checklist verdict, not as a certificate.
- `RMR-WARRANTY` adds whole years to the practical completion date, so a
  20 year cover from 2026-09-30 ends on 2046-09-30 whatever the month length.
  A warranty that runs from a maker's own delivery date needs that date
  entered instead, and the 29 February edge case is not adjusted.
- `RMR-AFTERCARE` uses the shared month arithmetic, so a visit scheduled for
  the 31st falls back to the month band rather than to a day. Give the client
  the month and confirm the day in the invitation.
- `RMR-DEFECTLOG` exports only what this session raised, and the overdue count
  compares against the current month, so a defect logged on the last day of a
  month reads the same as one logged on the first.
- `RMR-DEFECT` reads the response time from the category table, not from the
  contract: if a warranty or the contract specifies a different period, edit
  `*RMR-DEFECT-SPECS*` before you issue the notice.
- `RMR-ASBUILT` records the sheet counts you maintain in the table; it does
  not count the drawings in the drawing set. Reconcile it with the sheet
  register before the transmittal goes out.
- `RMR-TRAINING` multiplies the number of operators by the session hours for
  the operator hour total, so a session that only some staff attend needs its
  own attendance figure.
- `RMR-BOQ` prices only the eight measured items; the two provisional sums
  are listed on the bill but are not asked for, so the total excludes them.
  Add the provisional sums by hand, or convert them to measured items in
  `*RMR-BOQ-SPECS*` before issuing the bill.
- `RMR-BIDCOMPARE` compares the tenders against the lowest sum only. It does
  not normalise for qualifications, programme, exclusions or arithmetic
  errors, so a `LOW` band still has to be checked against the bills before
  award.
- `RMR-TENDERMATRIX` records grades, quality marks and notes, and leaves the
  award with the panel: the action column is the table's advice, not a
  computed score.
- `RMR-PROCURE` chains the activities end to end from the issue date. It does
  not model overlapping activities, float or working days, so a standstill
  period that runs in parallel with mobilisation has to be edited in
  `*RMR-PROCURE-SPECS*`.
- The query register exports only what this session raised. `*RMR-RFI-LOG*`
  lives in memory, so reopen the CSV or the drawing for an earlier run.
- `RMR-CONTRACT` computes retention and the damages cap from the entered
  percentages; it does not apply the contract's payment terms, the retention
  release at practical completion or half at the end of the defects period.
- `RMR-CHANGE` applies a single overhead and profit percentage to the base
  value. It is a record of an agreed figure, not a valuation: daywork,
  measured rates and loss and expense still need their own build-up.
- `RMR-ROAD` offsets the centreline with the shared mitred offsetter, so a
  centreline that turns back inside half the carriageway will still fold the
  kerb line through itself. Keep the radius wider than the road.
- `RMR-ROADPROFILE` draws a straight grade between the two entered levels: it
  is a two-point long section, not a fitted vertical curve, so a crest or a sag
  still needs the K value checked in a road design package.
- `RMR-CONTOUR` fits a plane through three corner levels, which is exact for a
  constant fall and only an indication for a real survey. Contours are clamped
  to the site rectangle, and a level outside the three corner levels is not
  drawn.
- `RMR-CUTFILL` multiplies one entered area by one entered depth, so it is a
  platform calculation, not a volume from two surfaces. Split a site into
  platforms and add the results for a closer figure, and check the bulking
  factor against the actual material.
- `RMR-DRAINAGE` reports each leg's gradient from the cover levels and depths
  you enter. It flags a leg below the minimum in `*RMR-DRAIN-SPECS*` but it
  does not design the run; the pipe sizes come from the table, not from a
  hydraulic calculation.
- `RMR-PAVING` steps the bond across the picked rectangle and counts the units
  it draws. It does not cut edge courses or deal with a curved boundary.
- The civil log (`*RMR-CIVIL-LOG*`) lives in memory for the session, so
  `RMR-CIVILREPORT` reports what this session drew — the tables it prints
  come from the palette and are always complete.
- The facility registers (`*RMR-ASSET-LOG*, `*RMR-WO-LOG*`,
  `*RMR-CONDITION-LOG*`, `*RMR-COMPLIANCE-LOG*`) live in memory for the
  session. They are not saved to the drawing, so `RMR-FMREPORT` only reports
  what this session recorded; `RMR-ASSETREG` can rebuild the asset list from
  the tags in the drawing, but nothing rebuilds the work orders or the
  compliance dates.
- `RMR-COMPLIANCE` works in whole months. It compares the computed next-due
  month with the current month, so an item inspected on the 30th reports the
  same status as one inspected on the 1st.
- `RMR-LIFECYCLE` is straight-line: installation year plus life, at today's
  replacement cost. It does not model inflation, condition-adjusted remaining
  life or a phased programme — treat the five year figure as a budget
  indicator, not a cost plan.
- `RMR-SPACESTD` and `RMR-OCCUPANCY` compare net internal area with a density
  benchmark. They do not measure the room from the drawing, so the area has
  to be entered; use `RMR-AREA` or `RMR-MEASURE` first if you need it
  measured.
- `RMR-JUNCTION` reads both legs out of `*RMR-BUILDUP-SPECS*`, so a junction
  is only as good as the build-up rows behind it. A leg with no rows is
  reported and nothing is drawn.
- `RMR-UVALUE` gives a steady-state U value only: it adds `Rsi 0.13` and
  `Rse 0.04`, ignores repeating thermal bridges, air gaps are treated as a
  material with a lambda, and it does not check condensation risk.
- `RMR-DETAILLIB` and `RMR-DETSHEET` draw empty frames with a placeholder
  cross. They lay out the sheet; the geometry inside each frame is still
  yours, or comes from `RMR-JUNCTION`.
- `RMR-CHECKDETAIL` counts `CIRCLE` entities on `RMR-A-DETAIL` as detail
  markers and looks for the detail number as `TEXT` on the same layer. Tags
  drawn any other way will not be counted.
- `RMR-DETAILTAG` keeps its counter in memory for the session. Start a new
  drawing and the counter restarts at `D01`, so check the sheet before you
  trust the numbering on an old drawing.
- `RMR-SUNPATH` uses the standard solar position formulae (declination,
  hour angle, altitude and azimuth); noon altitude equals `90 - |latitude -
  declination|`, and southern latitudes put the noon sun in the north.
- `RMR-TILE` and `RMR-RCP` cap setout lines at 80 per direction so very large
  rooms cannot flood the drawing with geometry.
- `RMR-WALL` mitres corners by bisecting the offset; extremely sharp corners are
  clamped to four times the offset so geometry can never run away.
- `RMR-LAYERSTATE` uses its own `.rms` text format instead of the `-LAYERSTATE`
  command line, so it behaves identically on every AutoCAD build.
- `RMR-LAYOUTS` / `RMR-VPORT` create viewports through ActiveX and fall back to the
  `MVIEW` command where `vla-addpviewport` is unavailable (some 64-bit builds).
- `RMR-BACKUP` leaves you in the newly saved backup drawing, matching AutoCAD's
  `SAVEAS` behaviour.
- Requires full AutoCAD 2018+ (ActiveX paths degrade gracefully on AutoCAD LT /
  restricted environments; hatch, COM styling and plotting are wrapped in
  `vl-catch-all-apply` and report failures instead of crashing).
- Plot device / plot style names (`*RMR-PLOT-DEVICE*`, `*RMR-PLOT-STYLE*`) must exist on
  the machine that plots; defaults fall back to `DWG To PDF.pc3` and `monochrome.ctb`.
- The `.DWT` is produced in AutoCAD via `RMR-SAVE-TEMPLATE`; this package ships the
  generator, documentation and previews only.
