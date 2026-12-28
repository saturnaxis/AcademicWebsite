# Development narrative
0.0.02: Split the prototype into six pages using shared template and section fragments. Retained all 22 catalog entries and existing imagery. Added public repository privacy rules, noindex, release and verification workflows. No external services configured or DNS changed. Incremental releases use changed-files ZIPs; accepted milestones use full source and changed-files ZIPs.

0.0.03.01: Formalized Instant-first workflow, explicit handoff approval, subrelease versioning and packaging, and nine-part visual refinement plan. Reconciled development map with roadmap. No frontend or deployment changes.

0.0.03.02: Refined homepage hero typography, explicit academic affiliation, portrait framing, spacing and category hierarchy. Consolidated changelog entries by parent release; detailed subrelease records remain here. No catalog, service configuration or deployment changes.

## 0.0.03.03
Established shared project tile component and original category illustrations; optional credited local artwork with fallback. Project-specific imagery deferred to category subreleases.

## 0.0.03.04
Education catalog organized into current course resources, companion references and course archives; search includes group names. Eleven original decorative SVG schematics replace generic education artwork. No external screenshots or new repositories added. Group labels describe resource roles, not verified semester availability.

## 0.0.03.05
Grouped eight research projects by scientific theme; retained existing resource types and destinations. Added eight original conceptual SVG illustrations, not simulation outputs or measured data. Search includes theme and resource type. No new repositories or external services.

0.0.03.06: Added individual game illustrations, gameplay classifications and descriptions; retained all repository and launch URLs.

### v0.0.03.07
Refined shared project dialogs with artwork, category metadata, launch controls and focus restoration. Added category navigation to portfolio pages.

### v0.0.03.08
Expanded touch targets and focus visibility, made skip target focusable, strengthened form borders, constrained dialogs and corrected backdrop dismissal. Added repeatable offline responsive and fallback checks. No project metadata or deployment changes.

### v0.0.03.09 — Consolidation
Replayed subrelease patches 01–08 over the available v0.0.02 patch and preview assets/configuration. Finalized VERSION 0.0.03 and the six-bullet parent changelog; refreshed README and removed transient patch instructions from the working tree. No milestone advancement or deployment. Awaiting owner acceptance.

## 0.0.04.01
Main pushes deploy after regression gates; milestone publishing remains manual and main-only. Local baseline is consolidated 0.0.03; prior browser inspection confirms matching workflow contents and version, but GitHub clone failed (DNS), so byte-level reconciliation is pending. Remove obsolete PATCH-INSTRUCTIONS.txt manually if present. No remote changes.

### 0.0.04.02 — Milestone publishing hardening
Separated read-only verification from release publication; disabled persisted checkout credentials; added milestone/version/changelog validation, existing-tag guard and focused tests. Updated checkout and Python setup to Node 24-generation major versions. Pages-specific actions and immutable SHA pinning remain pending upstream verification. Continuous main deployment remains independent.

### 0.0.04.03 — Security and privacy
H02: native dialog form and initially disabled controls prevent network fallback; explicit POST uses no credentials or redirects. M07: explicit metadata/configuration errors survive optimized Python; public fields are allowlisted. M10: stored consent applied before tracking, disable flag and storage listener handle withdrawal. Mock-only browser checks passed; real provider and cross-tab verification pending. No remote changes.


0.0.04.04: Preserved curated inventory; validated classifications and same-repository launch paths; replaced fixed test counts; recorded indexed evidence and asset-level provenance. Live verification and rights confirmation remain pending.


v0.0.04.05: Added portable Playwright launcher, CI browser gates, semantic catalog groups with search-aware visibility, distinct launch labels and per-page descriptions. Offline browser tests passed; hosted verification remains pending.

### 0.0.04.06 — Consolidation
Replayed all five subrelease archives in order over the available local tree. Finalized VERSION 0.0.04, updated the verification heading, generated copyright year in UTC at build time, and aligned the Playwright pin with the installed 1.57.0 client. Removed obsolete patch instructions locally; ZIP recipients must delete them manually. Canonical checkout and hosted acceptance remain pending.

### v0.0.05 — CI compatibility hotfix
Pin Ubuntu 24.04 and use retry-aware dialog dismissal/focus checks with page, viewport or project diagnostics. Keep all regression gates and manual milestone publication. Local checks passed; hosted confirmation pending.

### v0.0.06 — Dialog reliability hotfix
Hosted v0.0.05 failed opening the privacy dialog after earlier interactions. Explicit opener tracking, synchronous close restoration and guarded native close events address a plausible race, not a reproduced hosted root cause. Expanded keyboard sequences and failure artifacts retain regression gates. Managed Chromium download failed DNS; local system Chromium remains the available test environment.

## v0.0.07.01 — Navigation and academic architecture
Owner accepted audience-neutral recent activity, four recent paper summaries, scientific postcards with optional media, dedicated research themes and opportunities, Students/Talks/Grants under Research, active Teaching resources and thematic dashboard, ETAMU/VSU/Nebraska teaching history, publication-only searchable records and metrics, awards/experience and public CV under About, reviewed metadata synchronization, and coordinated light/dark Kepler-16b artwork. The nine-stage plan is recorded in ROADMAP.md; substantive content and artwork are deferred. The canonical Teaching route now maps to the existing education category, preserving identifiers, artwork and analytics dimensions. The legacy route redirects via static HTML with a fallback link. Publications is a fourth homepage tile, not a catalog category. Local baseline reconstructed from cumulative patches; canonical hosted source and CI remain to be verified.

## v0.0.07.02 — Astronomical artwork
Owner supplied Kepler-16.webp after external download failed. Optimized the supplied reproduction and generated illustrated counterpart locally. Dark artwork is active; CSS tokens prepare light artwork for the next subrelease. Added visible source credit and generalized offline CSS asset embedding. No remote changes.

Verification: static build, 16 Python tests and JS syntax passed; responsive suite confirmed all four homepage viewports before local time limit. Remaining pages and hosted CI pending.


### v0.0.07.03 — Coordinated themes
System preference is the default; explicit light/dark choices persist locally independently of analytics. The light header replaces the earlier space illustration with an AI-generated hypothetical rocky circumbinary landscape, not the surface of gaseous Kepler-16b. Scientific connection: Yadavalli, Quarles, Li & Haghighipour (2020), Effects of flux variation on the surface temperatures of Earth-analog circumbinary planets, MNRAS 499, 1506, ADS 2020MNRAS.499.1506Y. `kepler16-light.webp` is illustrative, not a simulation or NASA artwork. Dark artwork retains NASA credit. Mobile Contact placement remains deferred to .04.


### Responsive header (.04)
v0.0.07.04: Separate header controls from navigation, retain native labeled theme selection and use a balanced three-column navigation grid at widths up to 900px. Desktop retains six horizontal links in a separate row. No dialog or privacy logic changed.

Verification: 48 header cases passed; catalog and privacy suites passed. Legacy responsive suite timed out after four home cases. Hosted CI pending.


0.0.07.05: added data/profile.json, strict platform URL validation, local social icons and shared footer utility groups. GitHub enabled; other profiles remain null.

## v0.0.07.06 — Structured content

Validated content collections and reusable static Scientific Postcards established; see [CONTENT_SCHEMA.md](CONTENT_SCHEMA.md). Actual research records and homepage activity remain deferred to v0.0.07.07. Public CV requires explicit privacy review before publication.

### v0.0.07.07 — Recent activity
Static homepage renders four curated journal records and two project highlights from stable references. Selection follows ORCID and publisher records; excludes chapters, datasets and duplicate preprints. Figure downloads blocked by DNS; no unverified figures or media published. See RESEARCH_HIGHLIGHTS.md.

### v0.0.07.08
Added HTTP regression gate and static local destination audit. Local browser policy blocked loopback navigation; retain all injected suites and require hosted validation before acceptance. Reuse browser/context across page navigations in the new suite; no existing suite consolidation until timing and coverage are measured. Figure rights and retrieval remain outstanding.

## v0.0.07.09 — Parent consolidation
Consolidated against reconstructed v0.0.06, not canonical GitHub main. Corrected malformed repeated HTTP gate insertion in both workflows and added a regression guard. VERSION is 0.0.07; no milestone accepted. Removed obsolete PATCH-INSTRUCTIONS.txt locally (delete manually when applying ZIP). Updated README artwork description and roadmap. No remote actions.


## v0.0.08 HTTP hotfix
Hosted failure: broad `nav a` matched ten links. Named main navigation now checks six exact labels and resolved destinations. Offline testing also exposed premature lazy-image checks; scroll each visible image into view and require successful decoding. Shared assertions cover all 48 page/theme/viewport combinations using injected generated HTML and local assets (`python tests/http_browser.py --offline`); initial theme observation, redirect, actual HTTP responses and cross-navigation persistence remain exclusive to the unchanged default HTTP mode. All 48 offline combinations passed across two runs (first run stopped after 41 cases due to execution budget; 320px rerun passed all 12). Static suite: 29 passed. Real HTTP remains blocked locally by Chromium administrator policy; hosted rerun required. No workflow changes. Scientific figures, full contrast, canonical reconciliation and repository eligibility remain open.

## v0.0.09 — Visual layout refinement
Unified the three Games cards under one accessible catalog heading, retaining category metadata and search behavior. Teaching has 11 resources in three meaningful groups; Research has eight in four themes, including one single-project climate group retained for semantic value. Replaced the hero panel with responsive theme-specific gradients and constrained desktop copy. Added static and shared browser layout assertions. No deployment or milestone changes.

## v0.0.10.01 — Acceptance visual corrections
Replaced owner-supplied headshot with a metadata-free 640px JPEG, retained original caricature outside generated assets, separated light hero artwork from text (desktop right layer; narrow panoramic strip), and set explicit placeholder contrast. Photographer and caricature license not independently verified. No deployment or milestone advancement.

## v0.0.10.02 — CI and repository hygiene
Upgrade diagnostics upload to v6, Pages upload to v5.0.0 and deployment to v5.0.1 using published upstream releases. Keep checkout/setup-python, Ubuntu 24.04, eight browser gates, permissions and triggers unchanged. Record historical live audit evidence and figure-license caveats; remove unused Carina asset from working source. ZIP cannot delete files: manually remove assets/images/carina.jpg and root PATCH-INSTRUCTIONS.txt if present. No remote operations.

## v0.0.10.03 — Parent consolidation (VERSION 0.0.10)
Compared against local v0.0.09; retained .01 portrait, original caricature, hero and placeholder changes and .02 dependency upgrades and audit records. 31 Python tests, static build, JS syntax and both YAML parses passed. All 48 shared offline browser cases passed with successful exits for each viewport; separate theme, header, footer, activity, catalog dialog and privacy suites exited successfully. Legacy responsive suite incomplete (home four viewports reported passed before execution timeout). Real HTTP attempted and blocked at legacy Education navigation by ERR_BLOCKED_BY_ADMINISTRATOR. No assertions weakened. Both workflows retain eight gates, Ubuntu 24.04, existing permissions and triggers. New hosted CI compatibility, runtime warnings, both-sun visibility, pixel-level hero contrast and independent narrow-viewport visual review remain pending. Prior live audit evidence applies to v0.0.09 only. No remote operations or milestone approval. Manually delete PATCH-INSTRUCTIONS.txt and assets/images/carina.jpg if present.

## v0.0.11 — Integrated hero composition
Owner rejected the separate artwork panel. Restored the continuous hero background, centered the desktop portrait vertically, and used a vertical fade on narrow screens. Retained both original artworks and attribution. Updated the superseded panel-specific browser assertion to require an integrated gradient and image, with no separate pseudo-element panel.

## v0.1.00 — Architecture acceptance
Owner approved the milestone on December 20, 2026 following the successful hosted v0.0.11 audit. Update VERSION and concise changelog, correct README provenance, preserve runtime and workflows unchanged, and package full source and changes. No official release or deployment performed; proceed to Teaching planning after owner-controlled publication. See CONSOLIDATION_AUDIT.md for evidence and limitations.


## v0.2.00.01
Established nested dashboard route, retained existing catalog during transition, extended content validation and replaced theme select with System → Light → Dark button. Desktop header single row above 1100px.

### v0.2.00.01 route cleanup
Owner requested removal of the short-lived Education route. The build no longer generates it; tests require its absence and navigate directly to Teaching. Internal education category and stable identifiers remain unchanged. Other redirects are unaffected.

### v0.2.00.02 — Featured teaching action bar
Added a validated four-ID selection and reusable static action renderer with direct launch and existing detail dialogs. Dashboard action is internal. Existing header, project inventory, privacy and CI remain unchanged; Education route remains retired. Updated build image counts and shared browser checks for the new tiles.

- v0.2.00.03: separated the Teaching landing page and dashboard; added theme filters and automatic milestone publishing with historical SHA recovery.

### v0.2.00.03 changelog correction
Keep cumulative parent summaries but advance the newest heading to the exact VERSION at every subrelease. Add regression enforcement; milestone publication rules remain unchanged.


v0.2.00.04: Reconstructed baseline from retained patches through .03 and changelog correction. Reviewed supplied Modern_CV.pdf, teaching experience page 1; used owner course planning for PHYS 321 and instructional descriptions. Added eight structured course records, status validation, institutional rendering and responsive course cards. No current-semester assignments inferred.


v0.2.00.05: verified historical teaching appointments and course titles against Modern_CV.pdf, Teaching Experience (pp. 1–2). Added VSU and UNK sections, reused resource records, and handled missing course codes without punctuation artifacts.


v0.2.00.06: Added course-level resource roles, compact labels, canonical Lost Laboratory resource reference, and validation for coverage, role and category. Historical links are related or companion references. No workflow changes.

 v0.2.00.06 correction: removed four historical IntroAstro associations at owner request; ETAMU and dashboard unchanged.

Owner correction (v0.2.00.06): retain VSU teaching history without course-resource links; projects remain independent for future ETAMU reuse. Preserve UNK and ETAMU associations.


v0.2.00.07: Teaching introduction uses the optimized owner-supplied caricature; desktop utilities follow primary navigation, narrow layouts retain upper-right controls with responsive DOM order. Remove redundant category navigation globally; contextual filters and dashboard access remain. Course data and workflows unchanged.

## v0.2.00.08 — Persistent media
Manually managed media under assets/media/ is deployed but excluded from custom source and patch archives. See Design/MEDIA.md for installation, checksums and privacy review. Hosted milestone confirmation remains mandatory.


## v0.2.00.08.01 — Canonical baseline synchronization
Before issuing an incremental patch, obtain the exact canonical GitHub commit or an owner-supplied checkout and verify its SHA and VERSION. Compare the entire tracked source inventory, apply the patch to a clean copy of that baseline, and run the unchanged regression gates. If canonical access is unavailable, explicitly mark the comparison unverified; do not claim hosted parity. Synchronize dependent data, validators, renderers and tests atomically. Preserve manually managed media and exclude payloads from custom packages. The failed commit a4bae18f36c045326983de88ccdffc2ee54714f0 could not be downloaded in this environment. The supplied logs show 25 shared reference-validation errors; exact hosted IDs are not known.

## v0.2.00.09 consolidation
See [Teaching acceptance](TEACHING_ACCEPTANCE.md) for syllabus provenance, revised inventory, UNK layout, verification evidence and remaining gates. Canonical baseline comparison blocked by DNS; retained synchronization archive verified locally.

### v0.2.00.09.01 — Browser contract synchronization
- Clean v0.2.00.09 cumulative archive baseline; canonical GitHub source not independently compared.
- HTTP and UNK browser assertions share course IDs and counts from data/courses.json; independent portfolio checks retain approved inventory. UNK course grid remains single-column at every viewport.
- 47 Python tests, static build and JS syntax passed. Real HTTP navigation blocked by ERR_BLOCKED_BY_ADMINISTRATOR. Offline full suite timed out after 28 passing combinations, including all eight Teaching combinations; remaining combinations and hosted CI pending. No content or workflow changes.

### v0.2.00.09.02 — CI optimization
Audited nine browser suites and duplicate Pages/release verification. Introduced conservative changed-path tier selection, routine HTTP desktop/phone matrix, shared generated output for link/navigation tests, pip caching, manual full verification and same-SHA automatic milestone verification reuse. Retained independent manual recovery and all nine full gates. Active concurrency cancellation deliberately deferred for publication safety.


v0.2.00.09.03: Owner requests zero VSU and UNK course project associations (11 ETAMU links retained; 21 courses unchanged). UNK video heading, player and caption share a course-style bordered card with existing centered responsive layout.

### v0.2.00.10
Compact course cards and reusable course dialogs; retain all prior course metadata and media policy. Clarify minor release numbering.


## Visual polish — v0.2.00.11
v0.2.00.11: presentation-only teaching tile depth, removal of homepage decorative marks, display-only postcard author abbreviation and aligned actions. Existing category typography, descriptions and breakpoints retained.


### Browser performance (v0.2.00.12)
Run selected independent browser suites with two isolated processes sharing the existing static build and installed dependencies. Preserve all tier selections and fail deployment if any suite fails. Report per-suite elapsed times and total wall time in the Actions summary; use `python tests/ci_browser.py --full --workers 1` for sequential comparison. Retain historical manual release verification unchanged. Do not remove overlapping navigation, theme or dialog assertions until equivalent coverage is demonstrated. Matrix jobs may increase runner usage and repeat setup; benchmark before adopting them. Hosted speedup is not yet measured.

### v0.2.12 — Version correction
The deployed v0.2.00.12 is corrected prospectively to v0.2.12. Historical records and Git history remain intact. Teaching acceptance remains pending. Hosted logs show 161.91 s with two workers versus 312 s previously.


## v0.2.00 — Accepted Teaching milestone
Owner approved formal acceptance on December 21, 2026, based on v0.2.12. Historical development identifiers are retained. See TEACHING_ACCEPTANCE.md for current evidence and outstanding hosted checks, and RESEARCH_HANDOFF.md for next milestone continuity.

## v0.3.01.01
Research inventory and shared footer layout initiated; see RESEARCH_PLAN.md. Hosted milestone publication remains unverified.

## v0.3.01.02
Reviewed private CV and established six canonical leaf themes, retaining stellar-binaries as an umbrella and exomoons as an existing ID. Render leaf cards directly from validated metadata. No publication or project records changed.

### v0.3.01.03 — Research relationships and routes
Reconciled the four recent papers against private CV entries 2, 5, 6 and 7 and mapped eight existing projects by scientific or reference role. Retained umbrella associations without implicit inheritance. Added six static leaf routes with shared navigation and canonical metadata; no private source or new figures distributed.

### v0.3.01.04
Extend existing HTTP suite with complementary desktop/mobile Research leaf checks, exact canonical link lists, explicit empty states, active navigation and keyboard focus. Extend static navigation and privacy markup coverage. Retain existing verification tiers and parallel runner. Hosted verification pending; no milestone publication.


## v0.3.01
Consolidate .01–.04 without changing runtime or data. Owner approved the Heart of the Lion concept, right-facing Leo orientation, Regulus as conceptual center and D3-first/native SVG fallback. Record the six-subrelease plan; implementation deferred to v0.3.02. Hosted verification pending.

## v0.3.02.01
Introduce Heart of the Lion, optimized creative portrait, fixed coordinate data and static SVG preview. Preserve canonical content and existing browser gates; defer interactive D3 to .02.

## v0.3.02.02
Native SVG interaction implemented as the approved fallback; D3 distribution and license verification blocked by registry DNS failure. D3 acceptance remains pending. No changes to canonical metadata, media or workflows.

## v0.3.02.03
Local D3 7.9.0 and ISC license, canonical publication counts and shared edges, native fallback and wizard artwork. Existing Tatooine Research artwork retained. Browser visual acceptance remains pending; no hosted deployment or release performed.


## v0.3.02.04
Added inline contextual expansion using build-derived canonical records; retained both renderers and existing artwork placements. Related themes use explicit sibling membership or shared selected papers. Network and timeline remain deferred.


## v0.3.02.05
Optional network and categorical publication-year views use canonical paper IDs, explicit leaf memberships and recorded years. Stable full-catalog positions survive filtering; no inferred citation edges, continuous animation or career trends. Default constellation and static links remain. Shared SVG attribute helper supports D3 and native rendering.


v0.3.02.06: screenshot-driven copy, typography, selection lifecycle, responsive controls and portrait placement refinements.

## v0.3.02.07 — HTTP regression hotfix
Removed duplicated offline script injection from HTTP startup before the route variable was bound. HTTP pages load their own scripts; offline injection remains. Explicitly reset the year filter before asserting full network membership because offline theme checks reuse the document. Added mocked runner dispatch regression covering 28 base-page and 12 leaf-page checks, 42 navigations including setup, and no HTTP script injection. No runtime or CI workflow changes.

## v0.3.02.08 — Dependency isolation
Hosted unit tests failed because the new mocked HTTP runner test imported Playwright before CI installed browser dependencies. Load a private runner module with scoped import stubs; retain all dispatch assertions and real browser imports in the actual browser suite. No workflow or website changes.

## v0.3.02.09 — Performance instrumentation
Successful hosted run 137577181611 passed all nine suites and Pages deployment. Its 668 s build included approximately 430 s dependency preparation and 224.94 s browser verification. Slow Ubuntu downloads dominated preparation. Split pip, install-deps chromium and install chromium into timed Actions steps, add runner diagnostics, and order selected suites by measured duration with deterministic tie-breaking. Preserve all tier selections and two workers. Defer caching, conditional OS installation and fixture optimization.


## v0.3.02.10

v0.3.02.10: alternative visualization usability and site-wide heading hierarchy; no CI workflow or canonical record changes.


v0.3.02.11: remove stacked home credits; scope footer disclosure to rendered artwork and add contextual links.

## v0.3.02.12
Hosted v0.3.02.11 failed three suites on removed attribution selectors. Shared browser assertions now check computed hero artwork and native footer disclosure, source and scope, including contextual keyboard activation. No website or workflow changes.
Contextual credit links now prevent default fragment navigation when the target exists, preserving keyboard focus; native no-JS behavior is unchanged.

### v0.3.02.13
Replace footer-navigation artwork controls with local overlays using canonical attribution. Preserve footer disclosures and update shared browser assertions in the same change. Project dialog credits use the selected project's canonical metadata.


v0.3.02.14: Teaching HTTP regression included closed artwork dismissal buttons in a broad target selector. Separate ordinary controls and explicitly exercise artwork states. Preserve 44px target checks.


v0.3.02.15: Replace full hero scrim with compact 360px maximum popover, active-theme credit, outside dismissal and synchronized shared browser checks.

## v0.3.02 consolidation
Consolidate all fifteen v0.3.02 subreleases on owner authorization. All eight visual checks explicitly approved. No feature changes; final hosted regression evidence not supplied. Next planned work: v0.3.03 scientific postcards and research figures after hosted verification.

## v0.3.03.01
v0.3.03.01: reconciled complete hosted-tested source with consolidated v0.3.02 (five metadata/documentation differences only). Audited canonical publications, static postcards, theme lists and shared visualization detail renderer. Established SCIENTIFIC_POSTCARDS.md. No runtime or asset changes.

## v0.3.03.02
Extend strict figure provenance validation and visible caption metadata; preserve canonical records and text-only cards. Review four paper records and Patel Figure 2 caption; no approved assets imported.

## v0.3.03.03
Owner screenshot audit identified generic bordered text in dark mode. Implemented intentionally distinct dark and light scholarly surfaces, accent hierarchy, grouped questions, canonical main result, accessible actions and neutral resource cards. No scientific assets or canonical records changed. Revised sequence avoids five-component versioning and defers figure import until verified materials arrive.

## v0.3.03.04
Owner selected SciX-only personal bibliography and metrics, monthly/manual refresh, existing SCIX_API_TOKEN secret, complementary SciX/DOI/software destinations. Reviewed official terms; recurring storage and redistribution require clarification before activation. Documented identity reconciliation, allowlist, atomic fallback, curated merge and independent data lifecycle. No runtime, data, workflow or asset changes; figure import deferred.

## v0.3.03.05
Added isolated synthetic SciX retrieval and atomic fixture snapshot validation. No authenticated calls, canonical merge or workflow changes. Aggregate metrics are not combined across batches; unsupported sizes fail closed.

### v0.3.03.06
Separated fixture merge from production rendering; retained curated source unchanged. Shared scholarly link helpers omit unknown bibcodes and use DOI destinations and existing curated repository associations. Updated graph and theme link regression contracts without changing internal selection.

## v0.3.03.07
Added independent scheduled/manual fixture workflow, read-only permissions, concurrency and hard-disabled secret boundary. Temporary synthetic snapshot and rollback verification never feed the site. Future reviewed human merge avoids GITHUB_TOKEN push-trigger suppression; existing deployment gates unchanged.

### v0.3.03.08
Separated research association projection from bibliography size and tested isolated expanded merge candidates. Preserved local records and native visualization fallbacks. Carried forward four versioned arXiv figure candidates and split figure import into four gated subreleases.

## v0.3.03.09.01
Documented independent acquisition and authorization, four versioned figure candidates and source access limits. No runtime or canonical data changes.


## v0.3.03.09.02 — Curated figure acquisition
Owner supplied four arXiv archives and requested sustainable manifest-driven acquisition. Verified source references and extracted original bytes privately; automated retrieval deferred to separate offline and permission-gated stages. Canonical records and public site remain unchanged.


### v0.3.03.09.03
Implemented manifest-driven offline extraction, independent PDF screening and lossless WebP candidates. All originals retained privately; no canonical records or deployment workflows changed.


## v0.3.03.09.04
Added separate read-only figure workflow with manifest path filters, manual private-repository acquisition, isolated short-lived artifacts and no automatic promotion. Python renderer versions remain pinned; Ubuntu Poppler upstream version is checked, not a byte-identical OS package lock. Public repository acquisition remains blocked to avoid exposing unapproved figures.

## 2026-12-22 — Research organization decision
Owner requested roadmap update to avoid duplicate Home/Research highlights and address desktop visual audit findings. Adopt condensed Home entries, contextual Research previews and full theme-page postcards. Schedule direct theme navigation, compact portrait spacing, tile depth, Regulus label cleanup, network contrast and timeline empty states in existing .10 subreleases. Documentation only; VERSION unchanged, implementation and hosted verification pending.


### v0.3.03.09.05
Implemented the approved division of homepage, interactive research and theme-page publication content. No standalone Research highlights section, canonical metadata edits, figure promotion or workflow changes.

### v0.3.03.09.06
Rechecked four private candidates against original archives and fresh rasterization. See FIGURE_ACCEPTANCE.md for evidence and unresolved rights/visual gates. No public assets or canonical records changed.

### Author figure acceptance — 2026-12-22

Briseño Figure 2, Patel Figure 2 and Beichman Figure 2 received explicit visual and selection approval. Beichman’s current rendering was visually accepted despite the recorded JPEG warning. Wagner Figure 3 remains pending. All four reuse gates remain pending; no public promotion authorized. See `Design/FIGURE_ACCEPTANCE.md` for the current register. This documentation-only decision does not change VERSION or prior test results.

## Author selection revision — 2026-12-22

Wagner et al. Figure 1 replaces Figure 3 (historical candidate only). Selection approved by author; visual fidelity approval and reuse authorization remain pending. Supplied arXiv 2509.13513v1, Exomoons.tex first active figure environment, label orbit, asset f1.png, 2882 × 1028 pixels. Two panels illustrate an intentionally exaggerated hypothetical 30 Earth-mass moon around a Saturn-mass planet and the actual-scale zoom; not an observed moon. Archive checksum matched; original SHA-256 `c3b7015d99be0fea2f60d4e3af953fa588e635a86c9f83befe4937215221a396`; lossless WebP decoded RGBA pixels exactly match source; candidate SHA-256 `662a1a52c078b9cde4ef470f292d6b22b8abc1378d4ead098bcae56d3499f796`. Publisher correspondence, license and credit clearance not newly verified. Prior Figure 3 review results are historical and do not transfer. Other three author approvals unchanged. No public promotion; VERSION unchanged.

## Final author visual and selection acceptance — 2026-12-22

The author explicitly approved Wagner et al. Figure 1 for visual fidelity and selection. This completes author acceptance for the four active candidates and supersedes earlier pending author statuses.

| Active candidate | Author selection and visual fidelity | Reuse authorization |
|---|---|---|
| Briseño et al. Figure 2 | Approved | Pending |
| Patel et al. Figure 2 | Approved | Pending |
| Wagner et al. Figure 1 | Approved | Pending |
| Beichman et al. Figure 2 | Approved, including current rendering despite JPEG warning | Pending |

Wagner Figure 3 is historical only. Retain Beichman JPEG diagnostics in provenance. Author approval is not reuse clearance; publisher correspondence, applicable licenses and credits still require verification. No public promotion authorized. Preserve text-only fallbacks, canonical records, disabled live SciX requests and strict deployment gates. Research navigation work may proceed independently. VERSION remains 0.3.03.09.06. Documentation-only update; no executable changes or new regression results.


## v0.3.03.10.01
Reconstructed final .09.06 author-approved baseline and audited Research layout, navigation and six leaf routes. Documented measured baseline and proposed targets in RESEARCH_VISUAL_AUDIT.md; no executable changes.

## v0.3.03.10.02 — Landing layout implementation
Moved six canonical theme links into a named section before Leo; scoped compact portrait to landing only, reused Teaching surface/shadow tokens, added 44px link height and static order regression. Local generated HTML measurements (1440/768/390/320): intro heights 268/268/392/448 px, portrait heights 216/216/132/132 px, initial grid tops 670/722/852/936 px with local D3 harness. All eight layout configurations met height and overflow targets. Static build, JS syntax and 98 Python tests passed. Focused postcard run reached all six mode configurations and 17 of 18 leaf-width configurations before environment timeout; final solar-system 320px check and hosted suites pending. Image loading and credit overlay visual usability at reduced portrait size, measured contrast and author acceptance remain pending. No changes to canonical records, figure approvals, reuse gates, leaf styling or visualization code. Next .10.03 visualization and leaf polish.

## v0.3.03.10.03 — Research visualization and leaf polish
Implemented single Regulus label, stronger aligned network edges, compact filtered timeline and nonempty resource tiles. Static build, JS syntax, 98 Python tests and 16 focused D3/native browser configurations passed. See RESEARCH_VISUAL_AUDIT.md for measured scope and remaining .10.04 gates. Figure approvals and separate reuse gates unchanged.

## v0.3.03.10.04 — Local Research acceptance
See RESEARCH_VISUAL_AUDIT.md for local matrix, contrast, compact portrait credit correction and exact remaining gates. Static build, 98 Python tests, 56 route overflow/fallback checks, 16 focused and 16 extended visualization configurations, 8 credit checks and 16 software dialog checks passed. Hosted regression, author visual acceptance and separate figure reuse disposition remain pending; do not consolidate yet.

## v0.3.03.11.01–.05 — Research desktop redesign
Author screenshots supersede earlier layout acceptance assumptions. Serial implementation: .01 wide Research shell and sticky canonical theme navigation; .02 18px body at default root size, 22px publication titles, 5px result gap and responsive grids; .03 contextual right rail inside selected-topic details at main width >=950px; .04 shared leaf navigation; .05 local acceptance and cumulative packaging. Mobile navigation is collapsible, initially closed with JS at <=900px, open without JS. No duplicate theme tile grid. Desktop shell uses at least 89% viewport width at tested sizes; main >900px at 1440; two contextual cards share a row at 1440; navigation targets >=44px. Existing main-navigation current-page assertion is scoped to its landmark, with separate sidebar current-page assertion; canonical tile assertion replaced by canonical navigation assertion. No workflow gate changes. Author explicitly approved deferral of public scientific figure integration beyond v0.3.03 consolidation; preserve four figure approvals, Beichman warning acceptance, private candidates and text-only fallbacks. Reuse authorization remains mandatory before public promotion. Hosted and author acceptance pending.

### v0.3.03.11.06 — Hosted selector correction
- Hosted .11.05 failed because positional section lookup selected publication actions. Contextual project and guide sections now use exact semantic headings; counts, names, destinations, external-link attributes and accessible names are asserted, including absence of empty sections. Existing related-theme focus and publication checks retained. Reviewed nine-suite selector usage; no workflow changes.
- Local build and 98 Python tests passed. Offline shared HTTP assertions passed Research at 1440 px in both themes, including all six topic selections. Full offline run timed out after home, teaching, research and games passed in both themes. Real HTTP navigation blocked by local administrator policy. Full hosted nine-suite run and author visual acceptance remain pending. Scientific figure deferral and reuse gates unchanged.

### v0.3.03.11.07 — Mobile selector stability
Hosted run 138362174618 passed eight of nine suites; HTTP failed at 320×568 light after Regulus click (pressed=false, contextual content visible). Local actual HTTP navigation was blocked by administrator policy. The same shared check_page sequence in an injected Chromium document passed before the fix, so the exact hosted failure is not reproduced and causality remains unconfirmed. Measured baseline hint wrapping moved the selector grid by 27.89 CSS px on focus of Multiplanet and co-orbital dynamics; selected font/border changes altered grid height by 21.59 px. Reserve the tallest hint using hidden aria-hidden sizing samples and keep button font weight and border width constant. Selected underline/color and focus outline remain. Add exclusive pressed state, title, shared-line and content visibility checks plus forward/reverse seven-selector pointer transitions and geometry checks to existing HTTP suite. No forced clicks or sleeps. Full shared Research check_page passed in injected Chromium at 320×568 and 390×844 in both themes; focused transition checks passed at 768×1024 and 1440×900 in both themes. Larger full-page matrix did not finish within execution limit. Hosted nine-suite rerun and author visual acceptance remain pending. Scientific figure deferral, four author approvals, private candidates, Beichman warning and reuse gates unchanged. No workflow changes or consolidation.

### v0.3.03.12.01–.04 — Research usability pass
After successful hosted run 138389542546 and author acceptance of .11.07, the live desktop review identified excessive heading height, a constellation below the first screen, variable resource card widths and narrow full postcards. Implemented the owner-authorized four subreleases serially, adding compact navigation shortcuts, an adjacent desktop context panel, visible network endpoints, optional populated-year lanes and bounded software/postcard grids. Preserve the earlier selector-state regression, all canonical data, accessibility alternatives, figure deferral and existing CI. No consolidation/deployment. See verification for browser executable limitations and outstanding hosted/author review.


### v0.3.03.13.01 — Preflight candidate

Reconstructed .12.05 from archived incremental updates; hosted baseline run 138423470651 accepted. Run `python scripts/preflight.py` for static build, required media integrity, JS syntax and unit tests without installing browser dependencies. Add `--page research/` for real HTTP checks of the landing and all six theme routes at 320, 390, 768 and 1440 pixels in both themes. Add `--full` for the existing nine-suite two-worker gate. Focused checks are not comprehensive acceptance. No production workflow or site appearance changes. Chromium executable unavailable locally; hosted browser acceptance pending. .13.02 will introduce isolated branch/PR validation; .13.03 requires hosted evidence before .14 UI redesign. Portraits will occupy a stable right rail, duplicate theme navigation will be removed while retaining accessible alternatives, and contextual overlays must preserve focus and scroll.

### v0.3.03.13.02 — Isolated candidate validation

Added a read-only development push and main-target PR workflow with exact checkout SHA and VERSION diagnostics, shared static preflight, optional manual focused checks, all nine full suites with two workers, and a separate fail-closed full promotion check. Production Pages/release/sync workflows and frontend remain unchanged. Focused manual runs deliberately cannot pass the promotion check. Branch protection configuration and hosted positive/negative workflow evidence remain owner-controlled .13.03 acceptance requirements. See DEVELOPMENT_WORKFLOW.md for setup and bootstrap instructions.

Local verification: static preflight passed (104 Python tests), YAML parsed with BaseLoader; focused 320px Research browser launch failed because Playwright Chromium executable is missing. Hosted workflow execution and branch protection remain unverified.

## v0.3.03.13.03 — conditional hosted acceptance
Owner approved conditional acceptance. Runs 138423470651 and 138761136655: nine suites each, two workers; browser gate 274.90 vs 280.28 s (+1.96%), cumulative 548.05 vs 559.47 s. Candidate exact-source and comprehensive promotion passed; no candidate deployment. Actual focused rejection, intentional failure isolation, PR validation and branch protection evidence remain mandatory before main promotion. No workflow changes authorized.

## v0.3.03.14.01–.02
Reconciled reader-first design and replaced landing sidebar with direct canonical theme tiles. Existing theme pages, constellation and catalog remain intact; featured stories are next.


### v0.3.03.14.03 — Featured research
Three editorial IDs in `data/research-featured.json` reference canonical publications: Briseño (moon packing), Patel (tidal survival), Beichman (nearby planetary systems). Full inline postcards and stable `paper-` anchors require no dialog or JavaScript. Existing figure permissions remain unchanged; no unapproved media or new video associations. Full visual redesign remains .15. Hosted acceptance and four infrastructure checks remain pending.


### v0.3.03.14.04 — Supporting Research sections
Research landing order: introduction, six themes, three featured studies, research opportunities, optional Heart of the Lion, complete software catalog. Opportunities use the canonical binary research guide and existing privacy-safe Contact dialog; no claim of funded openings. Existing constellation modes remain intact until .20. Students, Talks and Grants links await their actual routes. Hosted promotion safeguards remain mandatory.

## v0.3.03.14.05 — Design-first validation
Owner clarified DESIGN_PRINCIPLES.md is the existing authority. Reconstructed .14.04 from uploaded .13.02 and cumulative patch; previous temporary .05 workspace unavailable. Hosted run 138792699296 fails obsolete 700px constellation top assertion; replace with approved section order at all HTTP viewports and share order with targeted layout checks. No website appearance or workflow changes. Automated compliance expansion follows .06; full browser reconciliation follows .07.

### v0.3.03.14.06
.14.06 introduces dependency-free design compliance using DESIGN_PRINCIPLES.md as authority and the existing executable contract. No website CSS, content or workflows changed. The validator is deliberately not a browser cascade engine.


### v0.3.03.14.07
Reconciled shared browser constraints with existing principles; extended static target checks and corrected Research theme fixture shadowing. No production appearance changes.


### v0.3.03.14.08 — Shared layout and asset consistency
Research uses the existing `.wrap` container (1160px maximum, existing responsive gutters); no independent Research width override. Landing uses one grid column without sidebar. Tile links inherit heading typography. Generated local CSS/JS URLs include full SHA-256 content fingerprints, checked against built bytes before packaging. Static negative tests reject width, grid and title overrides. Targeted Chromium Research checks passed 8/8 at 1440, 768, 390 and 320px in both themes, including header alignment, allocated width and heading hierarchy. Static preflight passed 113 tests. Hosted HTTP and author visual acceptance remain pending; no deployment or consolidation performed.

### v0.3.03.14.09 — Research navigation and public language

The smaller portrait left the introduction visually disconnected. Restored its original proportions and used the right side for persistent navigation. The landing template now owns the complete section structure so changes to visible search text cannot break its closing markup. Updated copy across the generated site, including dynamic exploration, contact and privacy states. Kept research and publication records unchanged. See VERIFICATION.md for the distinction between simulated navigation and actual browser acceptance.

### v0.3.03.14.10 — Regression reliability

The hosted failure on .14.08 (commit 2637fbf) named no image. Running the Research page repeatedly in the same Chromium build reproduced the exact error, always on the first lazy-loaded software tile. The file was sound and finished loading moments later. The test had called `decode()` while the browser was still starting the deferred load, and Chromium 143 rejects that pending call. Readers were not affected.

Kept lazy loading and corrected the order of the check. The investigation also showed that a dropped image request could go unreported when the fallback appeared in time, so that case now fails explicitly. The site script marks an image showing its fallback, with no visible change.

Two injected suites (dialog and privacy) still looked for unversioned script addresses after .14.08 introduced fingerprints, and the UNK suite left its script tag in place. Network blocking hid this. One strict helper now serves these fixtures.

The uploaded main archive already contained .14.09 (commit 1a216f7), so the .13.02 baseline came from repository commit 0af287c.

### v0.3.03.14.11 — Single-branch release checks

The owner asked to remove the development branch once the image decoding fix worked, because the browser check is the slowest step and the usual failure. The branch had not received an upload since .13.02, while .14.02 and later went to `main`. Checking both would have run the same browser suites twice.

A review found that `main` did not run the generated asset fingerprint and image checks that ran on candidates. They now run there, before the browser is installed.

### v0.3.03.14.12 — Faster browser checks

The HTTP suite took 214 of 277 seconds on GitHub, so extra workers alone could not finish sooner than that. Splitting it by screen size removed that limit. A first ordering ran all four HTTP parts before the footer and responsive suites and took 224 and 205 seconds. Starting the longest suites first reduced this to 176.

## v0.3.03.14 — Research landing page (consolidated)

Combined the twelve planned subreleases into one changelog entry; their details remain in this file and VERIFICATION.md. The owner uploaded .14.12 to `main` (commit 5469909), removed the `development` branch and accepted the page. No interface, content or script changed at consolidation.

The owner also asked to update through minor releases instead of subreleases. Later planned versions therefore ship whole.

## v0.3.03.15 — Scientific Postcard

The first planned version delivered whole. The baseline is commit 1df7356 on `main`, which matches the .14 package.

Full postcards answered three separate questions under repeated headings, and theme pages placed them in two narrow columns. Each study is now one article with a plain-language headline, the original title, an overview and the main finding. The earlier question text remains in the records and supplies the compact cards.

Columns depend on the card's width instead of the screen's, because the same card appears beside the theme sidebar, on the landing page and inside a dialog. The finding is the side panel when no figure exists, so a text-only study fills the row without an empty frame.

Assertions that required two columns or four question blocks described the superseded design. They were replaced by checks of the exact text, reading order, column position, full row width, type size, targets, overflow and image proportions.

## v0.3.03.16 — Figures, simulations and YouTube

The baseline is commit cbe63bc on `main`, which matches the .15 package.

The enlargement link previously opened the image in a new tab. It now opens a dialog that keeps the caption and credit with the figure, and the link remains as the fallback. Phones scroll a 720px figure because the approved plots have small axis labels.

The video button says "Load YouTube player" instead of "Play". Autoplay is ruled out, so YouTube needs a second press, and the label also states who receives the request. Late in 2025 YouTube began rejecting players that send no referrer (error 153), so the player sends the site's origin and nothing more. A cross-origin player gives no dependable failure signal. The ordinary link and a short explanation therefore stay visible instead of a timed guess.

The layout fixtures moved to their own module so that the injected and real HTTP suites share them.

The owner then confirmed CC BY 4.0 reuse of the four selected figures, before .16 was uploaded, so they joined the same release. Published copies were used where available because they settle the earlier question of whether the arXiv artwork matches the journal version. Compact cards previously showed any approved figure; they now omit it, which keeps the approved homepage unchanged.

## v0.3.03.17 — Theme pages

The baseline is commit ffcccfe on `main`, which matches the .16 package.

"View research" was a button that JavaScript revealed, so readers without it had no route from the homepage to a study. It is now a link to the study's address and still opens in place. The homepage renders the same, pixel for pixel above the footer.

The current themes hold three studies at most, so a search box would add clutter now. The threshold of six and the "Has video" choice are proposals based on the roadmap's scale goals, not owner decisions. Related themes are derived from shared records rather than written by hand, which is why some pages have none.

Screenshots exposed index links that were white on white in light mode: they had inherited the header's navigation color, and no check measured them. The links now use the reading color, and the HTTP suite measures contrast on every theme page in both themes. The new check fails on the earlier styles.

The video record gained a journal publisher source and an "unconfirmed" caption value. The first avoids calling an AAS production an author's or independent video. The second avoids a claim about captions that nobody has checked.

## v0.3.03.18 — Curated stories

The original page holds thirteen stories. The six chosen ones give every theme a study and use all confirmed media; the rest move to .19. Kipping et al. (2022) needed care because the candidate was disputed two years later, so the finding, compact result and video description all say so.

The four alpha Centauri clips make their point only in comparison, so they became one video. The Solar System video was re-encoded because the original is large, uses a color format that many browsers cannot play, and shows errors when a reader jumps ahead.

During this release the owner asked for compact postcards with separate figure and video popups, and for the YouTube player to load without a second click. Opening the popup is now the reader's request, so the page still contacts nobody beforehand. Popup content sits in a template inside each card: the browser requests nothing there, and the homepage's details dialog works with the same markup. The figure on a desktop first ran past the bottom of the window, so it now fits the height.

The owner also questioned "Link to this study", which only moved to the top of the same card. It was removed; addresses did not change.

A last request replaced the row of links with a dedicated action bar. "Read paper" became arXiv and Journal, since not every reader can open the journal version. Citations are generated from a few checked numbers instead of pasted text, so a wrong page or an accent that LaTeX cannot read is caught by the build. The homepage cards received the same bar, which ends the earlier rule that compact cards have no media buttons.

The owner then pointed out that these details were always meant to come from SciX during deployment. The earlier plan had put retrieval in a separate monthly job, so the plan was corrected. The checked values in this release stay useful as the fallback for a day when SciX cannot be reached.

## v0.3.03.19 — SciX connection

The site now asks SciX for arXiv numbers and citations when it is deployed. The step never blocks a deployment: the checked values from .18 stay as a backup, and a warning names anything that needs review. This environment cannot reach SciX, so the step was tested against a local stand-in.

SciX publishes the code that writes its citations. Running it on the ten stored records gave a direct comparison, which the help page alone could not. It exposed two small differences in the .18 entries: the help page's author limit was out of date, and initials such as "E. V." need a LaTeX tie. Both are fixed, and a test now holds the backup to that output.

## v0.3.03.20 — Coverage and scale

The seven stories complete the original research page. Two needed care. The 2022 moon packing study left out tides, and the 2026 study that included them found lower limits, so the finding says so. The two alpha Centauri papers of 2018 belong together, but one is about where a single planet can start and the other about how many can fit, so each has its own question.

Seventeen studies exposed a fault that ten had hidden. "Research through time" gave every year its own column, so nine years left room for only a few letters per line. Each topic now lists only its own years, at a readable width. The private 200-study list confirmed that the search and shared links stay quick, and that this view stays readable.

SciX was first read at every deployment. The owner had expected one reading and a monthly update in a JSON file, as the original architecture described, so the step now works that way. The file is saved only after the site built from it has passed every check and gone live. The scheduled run that commits it is the one place where the site's own workflow writes to `main`.

The owner found that the action bar looked like links in boxes and that "Study page" added nothing. All actions now share one solid button, and the shorter labels "View" and "GitHub" keep each bar on one line on tablets and desktops. The player moved from the privacy-enhanced address to youtube.com, so that signed-in Premium members do not have to watch ads.

## v0.3.03 — Research stories, figures and videos (consolidated December 23, 2026)

The changelog now has one entry for v0.3.03. The entries of its subreleases follow unchanged, newest first.

### v0.3.03.24 — Early Venus figure
- Add the figure of early Venus tilt changes to Barnes et al. (2016).

### v0.3.03.23 — More figures
- Add nineteen figures from the original research page to eight studies.
- Step through a study's figures with Previous and Next in one popup, or with the arrow keys.
- Show square and tall figures whole on large screens.
- Add a short Kurzgesagt video about Earth's possible moons to Satyal et al. (2022).
- Give the gain for backward orbits at Alpha Centauri as about an astronomical unit.

### v0.3.03.22 — Complete Research review
- Give the two actions under "Research with Billy" the same button style as the postcards.
- Show the years beside the titles in the study list on phones, so the list is shorter.
- Remove repeated text from Heart of the Lion, and move the Regulus label clear of its ring.
- Make "All research themes" and "View publications" easier to tap.
- Retire eight browser test scripts that no longer ran. The main browser suite now makes their useful checks.

### v0.3.03.21 — Simpler Heart of the Lion
- Keep the Leo constellation at the center of its section, and move "Research through time" and "Connected research" into an optional explorer below it.
- Open the explorer on one research topic, so it stays short as papers are added. Topic and year menus widen the view.
- Link every title in the explorer straight to its study. Back returns to the same view.
- List every paper by topic and year when JavaScript is off.
- Correct three citations from SciX: Marie Ygouf's name in Beichman et al. (2025), S. Pete Worden's name in Wagner et al. (2025), and the issue number and month of Kipping et al. (2022).

### v0.3.03.20 — More studies and long lists
- Add stories for the seven remaining papers on the original research page, for seventeen studies in all.
- Search titles and authors, and filter by video, on Circumstellar planets and Exomoons and tides.
- Give every postcard action the same button style, without underlines, on one line from tablets up. "YouTube", "GitHub" and "View" replace "YouTube video", "Software" and "View research", and "Study page" is gone.
- Play YouTube videos from youtube.com, so signed-in Premium members can watch without ads where their browser allows it.
- Keep SciX citations in one JSON file and ask SciX only for the first reading and then once a month.
- Keep "Research through time" readable as studies are added: each topic lists only the years that have a paper.

### v0.3.03.19 — SciX connection
- Read arXiv numbers and citations from SciX each time the site is deployed.
- Keep the stored, checked values as a backup, so a SciX outage never stops a deployment.
- Match the backup AASTeX entries to the SciX format: papers with four or more authors now list the first three and "et al."

### v0.3.03.18 — Curated stories
- Add stories for six studies from the original research page, so every research theme now has at least one.
- Close every postcard with one action bar: the arXiv version, the journal version, the main figure, the video or simulation, software and a citation.
- Copy a BibTeX or AASTeX entry for any study from its citation popup.
- Keep postcards compact: figures and videos now open in popups, and the YouTube player loads as its popup opens without playing by itself.
- Remove the "Link to this study" button; the study list and existing shared links lead to the same place.
- Play two simulations directly on the site: an early Solar System that loses a planet, and planet orbits around Alpha Centauri A at four tilts.
- Add David Kipping's video about the exomoon candidate Kepler-1708 b-i, with a note on the later debate.
- Feature a figure, a simulation and a collaborator's explanation on the Research page.

### v0.3.03.17 — Theme pages
- Open each research theme with its studies, followed by software, guides and related themes.
- Add a study list that leads straight to each article, and a shareable link for every study.
- Link homepage and featured studies to the full study, including when JavaScript is off.
- Add the American Astronomical Society interview about Patel et al. (2026), which loads only on request.
- Prepare a title and author search with a video filter for themes with six or more studies.

### v0.3.03.16 — Figures, simulations and video
- Show a published figure with each of the four studies, with a short explanation, credit and links to the license and paper.
- Enlarge a figure in place at a readable size on phones and desktops.
- Support one reviewed YouTube simulation or explanation per study, loaded only after the reader asks for the player.
- Keep an ordinary YouTube link, creator, source and caption details visible when the player is not loaded or is blocked.
- Stop a video when its details dialog closes, and check every media record strictly on each build.

### v0.3.03.15 — Scientific Postcard
- Present each in-depth study as one full-width article with a plain-language headline, the original paper title, a short overview and the main finding, all readable without opening a dialog.
- Place the overview beside the finding or figure on wide screens and stack them in reading order on phones.
- Add short stories for the four current studies, with word limits checked on every build.
- Prepare a figure area with its natural proportions, caption, credit and an enlargement link. No scientific figure is published yet.
- Keep the compact homepage cards, study links and paper actions unchanged.

### v0.3.03.14 — Research landing page
- Open Research with a short introduction, the wizard portrait, six direct theme tiles and three featured studies readable without opening dialogs.
- Add research opportunities with a contact action, keep Heart of the Lion as an optional exploration, and group software and resources in one section.
- Add a persistent section menu on desktop and an accessible "On this page" menu on smaller screens, with reader-facing wording across the site.
- Check approved layout, typography, target sizes, script versions and image files automatically before packaging and deployment.
- Fix the image loading race that failed hosted checks, and report full image details on any failure.
- Release from main alone, with all nine browser suites on four workers.

### v0.3.03.13.02 — Isolated candidate validation

- Add read-only development branch and PR validation, exact SHA diagnostics, optional focused checks and a distinct full promotion gate. Production workflows unchanged.

### v0.3.03.13.01 — Shared preflight validation

- Add dependency-free selection contracts and a static preflight command; focused real HTTP checks run smallest viewport first, using existing assertions.
- Keep comprehensive browser and deployment workflows unchanged.

### v0.3.03.12.05 — Responsive browser navigation contract
- Exercise native Research sidebar disclosure states before checking accessible navigation and 44px targets; strengthen filtered visualization checks. Document proposed non-deploying preflight. No frontend or workflow changes.

### v0.3.03.12.04 — Research UI regression contract
- Verify new navigation, contextual panel, network endpoints, timeline filtering and card dimensions in existing regression gates; retain full scientific content and reuse safeguards.

### v0.3.03.12.03 — Research density optimization
- Bound software tile widths, reduce redundant spacing and limit full postcards to two columns; retain every project, summary and action.

### v0.3.03.12.02 — Research interactive optimization
- Add an immediate contextual desktop panel, mode-specific instructions, compact network nodes with edge-aligned lines, and an optional populated-lane timeline filter.

### v0.3.03.12.01 — Research hierarchy
- Compact introduction and heading sizes, retain 18px body type, enlarge sidebar labels and add section shortcuts.

### v0.3.03.11.07 — Stabilize Research selector geometry
- Reserve wrapped hint height and keep selector border and font metrics constant; retain selected underline, color and accessible state.
- Assert exclusive selection, contextual visibility, shared connections and repeated transitions in the existing HTTP gate.

### v0.3.03.11.06 — Research browser selector hotfix
- Locate contextual resources by semantic headings and verify exact links, accessible names and empty-section suppression.

### v0.3.03.11.05 — Research redesign
- Local acceptance and cumulative packaging; hosted and author acceptance pending.

### v0.3.03.11.04 — Research redesign
- Share theme navigation across all six leaf routes.

### v0.3.03.11.03 — Research redesign
- Place contextual related themes and resources in a proportional right rail on wide layouts.

### v0.3.03.11.02 — Research redesign
- Increase Research typography, compact result headings and use responsive publication grids.

### v0.3.03.11.01 — Research redesign
- Widen Research layout and introduce persistent, collapsible canonical theme navigation.


### v0.3.03.10.04 — Research verification
- Verify local Research presentation and widen compact wizard attribution popover; retain outstanding hosted and author acceptance gates.

### v0.3.03.10.03 — Research visualization and theme polish
- Remove duplicate central label, strengthen network edges, compact filtered timeline and render nonempty resource tiles.

### v0.3.03.10.02 — Research landing layout
- Compact the landing portrait and move direct theme navigation above Leo; reuse Teaching tile surfaces and preserve leaf pages.

### v0.3.03.10.01 — Research visual architecture audit
- Document measured Research baseline, six theme routes and acceptance criteria for .10.02–.10.04; preserve all author figure approvals and pending reuse gates. No frontend changes.

### v0.3.03.09.06 — Scientific postcards and bibliography
- Recheck private figure checksums, manuscript correspondence and pixel fidelity; record unresolved reuse and author approval gates; retain text-only postcards.
- Implement condensed homepage, contextual visualization and full theme-page scientific postcards with shared accessible detail dialogs; retain text-only pending figures.
- Audit existing scientific postcards and canonical publication relationships.
- Establish compact, standard and detail presentation contracts and scientific figure provenance requirements.
- Preserve existing website presentation while preparing verified figure selection.
- Require reviewed scientific figure provenance and retain text-only cards until assets and permissions are verified.
- Give scientific postcards a distinct light and dark exhibit style, visible main results and accessible scholarly actions.

- Plan monthly SciX bibliography and personal metrics synchronization with curated research content and complementary scholarly links.
- Add offline-only synthetic retrieval, bounded pagination, identity validation, scoped metrics and atomic fixture snapshots.
- Add isolated canonical merge candidates and secure complementary scholarly links; preserve curated records and defer unverified bibcodes.
- Add monthly/manual offline synchronization workflow with hard-disabled credential boundary and isolated rollback smoke test.
- Project explicit research associations separately from bibliography-only records; document versioned arXiv figure candidates.

- Audit versioned figure captions and license authorities; separate acquisition from authorization and retain pending asset verification.

- Record four verified manuscript figure references and checksums in a disabled acquisition manifest; keep original assets and previews outside the deployable tree.

- Add offline bounded archive extraction, lossless WebP review candidates, independent PDF rendering and isolated failure handling; keep all figures pending.

- Add isolated figure synchronization verification, bounded arXiv staging for private repositories only, and hard-disabled SciX probe boundary.

## v0.3.00 — Research milestone (accepted December 24, 2026)

Research began as a list of repositories. The owner asked for pages that answer "What do you research?" for someone who is not an astronomer, and that shaped most later choices: a headline in the form of a question, one finding per study, and popups that keep each card short. The final check found faults that no earlier review had looked for, because nobody had printed a page or loaded one on a slow phone. Both are now part of the browser checks.

As with Teaching, the milestone number comes after its minor versions: v0.3.01 to v0.3.05 led to v0.3.00.

## v0.3.06 — In the media

The owner asked for a media carousel on the homepage. A first draft showed research figures, until the owner explained that they meant press coverage. The CV already listed it with links, so nothing had to be searched for or chosen: the site shows that list. Some articles describe a study without naming every author, so the introduction speaks of "studies I contributed to" and does not promise a mention. After seeing it, the owner suggested a short set on the homepage and the full one elsewhere. About was chosen because it already tells who the owner is, and the header needs no seventh link. The release keeps the numbers v0.4.01 onward free for the Games plan.

## v0.4.01 — Clearer game cards

The old cards described each game in general terms and left a visitor to open it to learn whether it would run on a phone. Everything the new cards say was already in the games' own documents. The owner also corrected a name: the third game is PhysicsQuest RPG, and Mechanics Castle, which its browser tab still shows, is only the first place to explore. Adding a search to three cards had cost more space than it saved time, so it went.

## v0.4.02 — Game screenshots

About 130 scenes were captured to choose thirteen. The useful test was not beauty but whether a picture says where the player is without saying what to do there, so views of dials, solved apparatus and notes were set aside. The pictures have three shapes, because the games do; they share one frame and keep their full extent.

## v0.4.02.01 — Details for players

The first popup restated each README: chapter titles with topics, key bindings, a status line. The owner asked for something written for the visitor. Each game now opens with its premise, and each place says what you do there. The physics is still in it, but as something that happens to you.

## v0.4.03 — Compact games page

The plan was a pair of guides, for a class and for an event. While they were being checked, the owner asked whether the tiles would become unwieldy as more games are added. They would: each repeated what its popup says. A tile now carries one sentence on what the game is about, and Details holds the rest.

Details was too long as well. The places, controls and tips of v0.4.02.01 went, and a synopsis took their place. The first synopses reassured the player more than they described the game, so the owner asked for the style of play and a sentence or two of story, drawn from the story bibles.

The class guide was written and then taken out. The Lost Laboratory is not finished, and an unfinished game should not be offered to teachers. The match between its chapters and the course book is kept in GAMES_HANDOFF.md for that day. The game is now listed under PHYS 2425 only.

## v0.4.04 — Games acceptance check

The useful question was how a player holds the device. Two of the three games ask for a phone held sideways, and in that position the Details picture was taller than the popup. The two columns of the computer layout solve it, chosen by the height of the window as well as its width.

## v0.4.00 — Games milestone (accepted December 25, 2026)

Every step of this milestone took something away. The first cards listed topics, devices, controls and chapters. The owner asked four times for less: words for a player instead of a README, compact tiles, a synopsis instead of lists, and no class guide for a game that is not finished. What is left answers one question, whether to press Play.

## v0.5.00 — Publications and About milestone (accepted December 26, 2026)

This milestone was about where facts come from. The paper list began as the owner's CV, and comparing it with public records corrected links, authors and one title. Numbers that change are read once a month and saved, so a visitor never waits for another service. The CV is built from the same records as the pages, so it cannot fall behind them.
The owner's review changed the tone more than the content: a biography that opens with Star Trek, a note that explains an h-index to someone who has never met one, and a way through long pages without scrolling.

## v0.6.00 — Contact and analytics milestone (December 26, 2026)

Until this milestone the site sent nothing anywhere. Now it has two connections, and most of the work went into their edges: what a visitor reads when a message fails, and what never leaves the browser.
Analytics changed direction within a day. It began with a question to every visitor. The owner saw it in place, compared it with the old site, and chose to count visits by default with a way to turn it off. The regional rule keeps cookies away where they need agreement.

## v0.7.00 — Audit and domain milestone (December 28, 2026)

The audit found nothing broken. It found that visitors had to scroll or guess to reach what was already there, so most corrections move, shorten or rename things instead of adding them.
The owner's review changed two answers. Paper titles became links and then plain text again, because the button beside them already did the work. The drawings on the project tiles gave way to the logos of the books and to real pictures.
The move itself was one setting in the source. The waiting was for the rest of the internet: the old name servers were remembered for a day after they were no longer in use.

Two other browsers found what Chromium had hidden. Firefox gives a new picture gallery the scroll position of the one before it, so a second game opened on a later picture. In WebKit the page became shorter than its scroll position when no paper matched, and the button moved away under the finger. The first got one line of code; the second a list that is never shorter than the window.
