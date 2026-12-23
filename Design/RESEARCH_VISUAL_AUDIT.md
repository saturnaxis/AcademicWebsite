# Research visual architecture audit — v0.3.03.10.01

Baseline: reconstructed .09.06 plus author acceptance, Wagner Figure 1 replacement and final acceptance overlays. Read-only frontend inspection; no executable changes. All four active figures author-approved; Beichman JPEG warning accepted visually, retained in provenance; reuse authorization remains pending for all four. No public assets promoted.

## Observed baseline

Generated HTML, CSS and JS inspected; local Chromium with generated HTML and injected local CSS/JS/D3, external requests blocked. File navigation was blocked by administrator; these measurements are not hosted screenshots or full HTTP acceptance. Image dimensions are layout reservations, not a fresh image-loading check. At 900 px viewport height, initial light-mode measurements (CSS px):

| Width | Intro height | Portrait height | Theme grid top | Grid height | Horizontal overflow |
|---:|---:|---:|---:|---:|---|
|1440|360|330|1765|404|None|
|768|360|330|1862|503|None|
|390|585|270|2381|1000|None|
|320|641|270|2618|1150|None|

Both themes at all four widths: two visible Regulus labels on initial selection; five network edges, 1 CSS px, opacity .85; six timeline lanes and twelve year headings. Local D3 loaded in measurement harness. Network stroke light rgb(75,93,108), dark rgb(189,205,221); faintness is a prior visual observation, not a measured contrast failure. Fixed six-row network grid reserves unused slots. Timeline repeats all recorded years even for filtered or empty lanes. Theme grid nested after visualization; generic article surface. Intro portrait uses 220 px column desktop, 180 px mobile, 2:3 aspect. Static Regulus label plus dynamic contextual label causes duplication. Contextual previews use canonical templates; no redundant standalone highlights.

| Theme route | Full postcards | Empty sections |
|---|---:|---|
|circumstellar-planets|2|None|
|circumbinary-planets|0|Selected papers|
|exomoons|3|Guides|
|habitability-climate|0|Guides, selected papers|
|multiplanet-dynamics|0|Selected papers|
|solar-system-dynamics|0|Projects, guides, selected papers|

Five theme appearances represent four unique publications; cross-theme associations intentional. Home Research link -> Research direct theme anchor -> leaf page is two activations, no visualization required; actual navigation not exercised due environment restriction. Theme projects currently lists, not tiles. Empty paper states must not imply no research exists.

## .10.02 acceptance — layout

- Move six unique direct theme links into a named section immediately after introduction and before constellation in DOM and visual order. Preserve theme IDs, hrefs, descriptions and JS lookup contract. All routes reachable in two link activations from Home without JS; return link one activation.
- Scope compact portrait styling to landing page, preserve circumbinary portrait and credits. At 1440/768 intro height <= 270 px, portrait <= 240 px; at 390/320 reduce intro height by >= 100 px versus baseline at same width, portrait <= 150 px high; preserve aspect ratio and readable caption, no clipping. These are proposed targets, not author-approved pixel specifications.
- Reuse Teaching-inspired tinted surface, border and subtle depth, visible focus, text contrast >=4.5:1, interactive boundaries/focus >=3:1 where required, targets >=44 CSS px. No horizontal page overflow at 320/390/768/1440. Preserve software catalog and optional visualization.

## .10.03 acceptance — visualizations and leaf pages

- Exactly one visible Regulus label at rest, selection, hover and focus; preserve accessible star name, right-facing Leo, fixed anchors, selected indicators and all seven selectors. Verify native fallback and local D3.
- Network edges >=2 CSS px unselected and >=3 selected; effective composited edge contrast >=3:1 against actual adjacent surface in both themes. Distinguish selected edges by width/pattern as well as color; endpoints aligned within 4 CSS px of corresponding button centers after resize/filter. No phantom edges or hidden paper controls in tab order.
- Timeline shows only relevant year columns for selected filter, compact empty lanes or explicit summary, no fabricated records. Counts match canonical associated records; preserve cross-theme appearances and all six theme access paths. Empty filtered results explicitly distinguish current selection from full scholarly record.
- Hide empty project/guide headings on leaf and contextual panels; omit empty publication heading or use one concise scoped message. Render related projects as consistent accessible tiles, retain destinations, no inferred associations. Full postcards on leaf pages retain counts 2/0/3/0/0/0; contextual previews and expanded dialogs unchanged in function. No standalone landing highlights.

## .10.04 acceptance — verification

- Matrix: 7 Research routes × 2 themes × 4 widths (56 route configurations); 3 modes × 2 themes × 4 widths (24 mode configurations), local D3 and native fallback. Verify no overflow, contrast, keyboard order, 44 px targets, Escape/focus restoration, year filters, deep links, no-JS direct links, back navigation and all eight software projects. Record screenshots and measured layout/contrast; author visual acceptance required.
- Run static build, Python and JS checks, focused browser checks and all nine existing hosted browser suites without weakening gates. Verify actual hosted routes and asset loads. Test approved figure layouts only after separate reuse clearance; otherwise retain text-only fallbacks and document explicit deferral before consolidation. No live SciX or public figure promotion.

## Verification for this release

Static build and 97 Python tests passed. Existing focused postcard browser script passed using /usr/bin/chromium (three widths, two themes, all six leaf routes and three modes; native fallback). Additional injected D3 measurement harness completed eight landing configurations. Browser-managed Chromium missing; file navigation blocked; no hosted run or fresh visual screenshot acceptance. No executable files changed.

## v0.3.03.10.02 — Landing layout implementation
Moved six canonical theme links into a named section before Leo; scoped compact portrait to landing only, reused Teaching surface/shadow tokens, added 44px link height and static order regression. Local generated HTML measurements (1440/768/390/320): intro heights 268/268/392/448 px, portrait heights 216/216/132/132 px, initial grid tops 670/722/852/936 px with local D3 harness. All eight layout configurations met height and overflow targets. Static build, JS syntax and 98 Python tests passed. Focused postcard run reached all six mode configurations and 17 of 18 leaf-width configurations before environment timeout; final solar-system 320px check and hosted suites pending. Image loading and credit overlay visual usability at reduced portrait size, measured contrast and author acceptance remain pending. No changes to canonical records, figure approvals, reuse gates, leaf styling or visualization code. Next .10.03 visualization and leaf polish.

## v0.3.03.10.03 — Visualization and leaf polish
Removed dynamic central label; network strokes 2px opaque, selected 3px solid; endpoints use actual button centers and ResizeObserver watches columns/buttons. Filtered network omits hidden paper slots; timeline shows only associated years with compact scoped empty lanes. Leaf resources use Teaching-inspired tiles, empty headings suppressed; contextual empty sections omitted. Updated HTTP leaf assertions for new markup, preserving link and postcard checks. Static build, JS syntax and 98 Python tests passed. Focused Chromium checks (four widths, both themes, D3 and native) passed 16 configurations: one Regulus at rest, five edges, center error below 0.01px, 2px base stroke, filtered year headings and timeline overflow. Hover/focus, selected stroke measurement, filtered/resize endpoint measurements, composited contrast, full HTTP and author visual acceptance remain for .10.04. All four author approvals, Wagner Fig 1 and Beichman warning acceptance retained; no reuse clearance or public promotion.

## v0.3.03.10.04 — Local acceptance verification
Reconstructed .10.03 with all author acceptance overlays. Corrected compact wizard attribution only: landing-scoped 280px popover, no portrait enlargement or circumbinary styling change. Eight width/theme credit checks passed (containment, no internal scroll, Enter/Escape and focus restoration); at 320px the page may need vertical scrolling to see the entire popover. Local 320px screenshots captured in both themes; light screenshot inspected. No hosted screenshots or physical-device acceptance.

Local Chromium generated HTML with injected CSS/JS and optional local D3, external requests blocked; local image bytes embedded for image checks. 56/56 route width/theme configurations passed horizontal overflow and text-only postcard checks. Existing focused visualization checks 16/16 passed. Extended acceptance script: 16/16 renderer/width/theme configurations passed central label after selector focus/hover/click, network and timeline paper dialogs with keyboard Escape/focus restoration, selected 3px stroke, resize/filter endpoint error <=4px, filtered timeline headings and no horizontal overflow. Computed opaque network stroke contrast against nearest nontransparent ancestor background: light base 6.81:1, selected 5.61:1; dark base 9.21:1, selected 9.18:1. These are CSS color ratios, not pixel-sampled antialiasing or full-page WCAG certification. All eight software project dialogs tested at 390px in both themes (16/16), plus constellation exomoon contextual postcard and expanded dialog in both themes. Static Home Research link and six canonical direct theme hrefs inspected; actual HTTP/no-JS navigation and deep links not exercised. No scientific figure assets published; four author approvals, Wagner Fig 1 and Beichman warning acceptance remain intact, separate reuse authorization pending.

Final static build, 98 Python tests and JS syntax passed. New standalone local acceptance scripts under tests/ supplement, not replace, existing hosted suites. Run with CHROMIUM_PATH=/usr/bin/chromium or managed Chromium after building _site. Hosted nine-suite regression, full visual author acceptance, comprehensive text/focus contrast and keyboard order, actual hosted asset loading and explicit figure reuse disposition remain gates before consolidation. No live SciX requests or deployment changes.
Extended leaf checks completed 48/48 width/theme configurations using existing check_research assertions (canonical resource links, full postcard counts, headings, return links and focus).

## v0.3.03.11.01–.05 — Research desktop redesign
Author screenshots supersede earlier layout acceptance assumptions. Serial implementation: .01 wide Research shell and sticky canonical theme navigation; .02 18px body at default root size, 22px publication titles, 5px result gap and responsive grids; .03 contextual right rail inside selected-topic details at main width >=950px; .04 shared leaf navigation; .05 local acceptance and cumulative packaging. Mobile navigation is collapsible, initially closed with JS at <=900px, open without JS. No duplicate theme tile grid. Desktop shell uses at least 89% viewport width at tested sizes; main >900px at 1440; two contextual cards share a row at 1440; navigation targets >=44px. Existing main-navigation current-page assertion is scoped to its landmark, with separate sidebar current-page assertion; canonical tile assertion replaced by canonical navigation assertion. No workflow gate changes. Author explicitly approved deferral of public scientific figure integration beyond v0.3.03 consolidation; preserve four figure approvals, Beichman warning acceptance, private candidates and text-only fallbacks. Reuse authorization remains mandatory before public promotion. Hosted and author acceptance pending.

### v0.3.03.11.06 — Hosted selector correction
- Hosted .11.05 failed because positional section lookup selected publication actions. Contextual project and guide sections now use exact semantic headings; counts, names, destinations, external-link attributes and accessible names are asserted, including absence of empty sections. Existing related-theme focus and publication checks retained. Reviewed nine-suite selector usage; no workflow changes.
- Local build and 98 Python tests passed. Offline shared HTTP assertions passed Research at 1440 px in both themes, including all six topic selections. Full offline run timed out after home, teaching, research and games passed in both themes. Real HTTP navigation blocked by local administrator policy. Full hosted nine-suite run and author visual acceptance remain pending. Scientific figure deferral and reuse gates unchanged.

### v0.3.03.11.07 — Mobile selector stability
Hosted run 138362174618 passed eight of nine suites; HTTP failed at 320×568 light after Regulus click (pressed=false, contextual content visible). Local actual HTTP navigation was blocked by administrator policy. The same shared check_page sequence in an injected Chromium document passed before the fix, so the exact hosted failure is not reproduced and causality remains unconfirmed. Measured baseline hint wrapping moved the selector grid by 27.89 CSS px on focus of Multiplanet and co-orbital dynamics; selected font/border changes altered grid height by 21.59 px. Reserve the tallest hint using hidden aria-hidden sizing samples and keep button font weight and border width constant. Selected underline/color and focus outline remain. Add exclusive pressed state, title, shared-line and content visibility checks plus forward/reverse seven-selector pointer transitions and geometry checks to existing HTTP suite. No forced clicks or sleeps. Full shared Research check_page passed in injected Chromium at 320×568 and 390×844 in both themes; focused transition checks passed at 768×1024 and 1440×900 in both themes. Larger full-page matrix did not finish within execution limit. Hosted nine-suite rerun and author visual acceptance remain pending. Scientific figure deferral, four author approvals, private candidates, Beichman warning and reuse gates unchanged. No workflow changes or consolidation.
