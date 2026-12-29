# Verification history

## 0.0.02
Static build and Python regression tests passed for all six pages, 22 preserved catalog entries, relative links, heading structure, noindex and email checks. JavaScript syntax check passed. Browser smoke test was updated but local HTTP navigation was blocked by the browser environment; interactive and responsive regression tests remain pending. GitHub workflows have not been run remotely.

## 0.0.03.01
Static build, both existing Python regression tests and JavaScript syntax check passed. Documentation-only scope apart from version metadata; no visual changes. Prior browser and remote workflow checks remain pending. No handoff or external deployment performed.

## 0.0.03.02
Static build, both Python regression tests and JavaScript syntax passed. Chromium inline HTML/CSS layout check passed at 1440, 768, 390 and 320 px (no horizontal overflow). Local HTTP and file navigation blocked by browser policy; full navigation, interaction and visual acceptance remain pending. No external deployment or handoff.

## 0.0.03.03
Static build, two Python regression tests (including 22 local artwork references and dimensions), and JavaScript syntax passed. Browser interaction, fallback runtime and visual acceptance remain pending. No external deployment or handoff.

0.0.03.04: Static build, three regression tests and JS syntax passed. Eleven distinct education SVGs; browser visual acceptance and remote workflow tests pending.

0.0.03.05: Static build, four regression tests and JavaScript syntax passed. Eight distinct research SVGs and theme search metadata verified. Browser interaction and remote workflow verification remain pending.

0.0.03.06: Static build, five regression tests and JavaScript syntax passed on reconstructed baseline; browser and remote workflow checks pending.

### v0.0.03.07
Static build, six regression tests and JavaScript syntax passed. Offline injected Chromium test passed all 22 dialogs, launch URLs, repository visibility, category links, Escape and focus restoration. Local HTTP navigation blocked by administrator; full navigation and actual asset loading remain unverified. Baseline reconstructed from prior patches and preview assets/config.

### v0.0.03.08
Six static regression tests, JS syntax and build passed. Offline Chromium checks passed six pages at 1440×900, 768×1024, 390×844 and 320×568: no page overflow, skip focus, dialog bounds, 44px close controls, Escape and focus restoration. Forced card artwork fallback passed on all category pages at all four sizes with embedded local assets. Seven selected foreground/white contrast pairs meet 4.5:1. All 22 dialog smoke tests passed. Full network navigation, popup asset delivery, exhaustive WCAG audit, physical devices and remote Actions remain pending.

### v0.0.03.09 — Consolidated v0.0.03
Fresh static build, six regression tests, JS syntax, all 22 offline dialog checks and 24 offline responsive combinations passed. Responsive suite also checks seven selected contrast pairs and 12 forced card fallback cases. Reconstructed baseline uses the v0.0.02 patch and preview assets/config, not a verified full original source checkout. Live navigation, deployed asset delivery, physical devices, screen readers, comprehensive WCAG review, remote Actions, repository visibility and original image rights remain pending. Contact and analytics remain disabled. No deployment or milestone advancement.

## 0.0.04.01
Main pushes deploy after regression gates; milestone publishing remains manual and main-only. Local baseline is consolidated 0.0.03; prior browser inspection confirms matching workflow contents and version, but GitHub clone failed (DNS), so byte-level reconciliation is pending. Remove obsolete PATCH-INSTRUCTIONS.txt manually if present. No remote changes.

Local results: six Python tests, JS syntax, static build, stale output removal, unrecognized directory protection, version/noindex and YAML structure checks passed. Hosted Actions execution pending.

### 0.0.04.02
Local build, JavaScript syntax, eight Python tests (including seven invalid milestone cases), and YAML parsing passed. Canonical GitHub access failed DNS resolution; baseline is local 0.0.04.01. Hosted execution, upstream action compatibility and immutable SHA pinning remain pending. No deployment or release was triggered.

### 0.0.04.03
Eleven Python tests passed; three privacy tests also passed under python -O. Static build, JS syntax, all 22 offline project dialogs and mock browser privacy checks passed. Browser navigation to a synthetic origin was blocked by administrator, so the privacy test injects the page and simulates storage and transport; no real analytics or contact requests. Actual cross-tab storage events, provider cookie behavior, real delivery, canonical source reconciliation and hosted Actions remain outstanding. Both integrations default to disabled.


## 0.0.04.04
Local inventory validation and dynamic count regression checks; GitHub API DNS unavailable. Five indexed public repository records, no live launch checks. See PROJECT_ELIGIBILITY.md and PROJECT_ARTWORK.md.


Local v0.0.04.05: 24 offline Chromium page/viewport checks (1440, 768, 390, 320 widths), 22 project dialogs, selected contrast pairs, keyboard/focus, card fallback, group search, unique launch labels and mock privacy passed. Actual hosted navigation, CI installation and execution, real touch devices and comprehensive accessibility remain pending.

## 0.0.04.06 — Consolidated 0.0.04
15 Python tests, three optimized-mode privacy tests, static build, JS syntax, all catalog dialogs, mock privacy and 24 responsive combinations passed. YAML parsed and trigger/job dependencies checked. Playwright 1.57.0 with system Chromium 144.0.7559.96 passed; managed browser installation and hosted execution not tested. GitHub ls-remote failed DNS. No remote changes.

### Architecture findings
- H01: locally corrected for revised continuous deployment policy; hosted gate pending. H02: native form and mock POST verified; provider delivery pending. H03: canonical reconciliation blocked by DNS. H04: five indexed public records previously corroborated; all live eligibility/fork and launch checks pending. H05: current deployed version unverified.
- M01/M02: local hygiene and clean build implementation retained; canonical cleanup pending. M03/M04: portable CI gates and local override verified; managed installation/hosted run pending. M05/M06/M07: local accessible names, dynamic counts and explicit validation passed. M08/M11: scoped permissions and newer checkout/setup actions; upstream compatibility, Pages action runtime and SHA pinning pending. M09: asset inventory complete, rights pending. M10: mock consent passed; actual storage synchronization and provider behavior pending.
- L01/L02: heading and UTC build-year corrected. L03: version-specific notes passed. L04/L05: group behavior and distinct metadata passed locally. L06: substantive About/Publications content deferred. L07: obsolete patch instructions removed locally; delete manually on application.
- Acceptance requires canonical source comparison, hosted deployment and navigation checks, eligibility and rights review, and owner approval. Physical devices, screen readers and comprehensive accessibility remain unverified.

## v0.0.05 — Hosted browser compatibility
Hosted logs showed Ubuntu 26.04 unsupported by Playwright 1.57.0; after owner runner correction, browser checks reached an immediate Escape focus assertion. Pin all workflow jobs to Ubuntu 24.04 and wait for dialog dismissal and opener focus with contextual diagnostics. The existing close handler already restores focus; no JavaScript change was necessary in local tests. The timing hypothesis remains unconfirmed on hosted Chromium. Local results: 15 Python tests, JS syntax, static build, 24 responsive combinations, 22 project dialogs and mock privacy checks passed with installed Chromium. Hosted rerun and canonical repository reconciliation remain pending. No remote changes.

## v0.0.06 — Dialog reliability
Hosted screenshot shows privacy dialog hidden after keyboard activation. Explicit trigger tracking and guarded close handling implemented; focus containment now requires focus inside the modal in both directions. Browser failure screenshots and traces are retained for seven days in both CI workflows. Managed Chromium 143 download failed DNS; local Chromium 144 on Debian is not identical to hosted Ubuntu 24.04. Hosted root cause and deployment remain unconfirmed.

Local checks: 15 Python tests, static build, JS syntax, 22 catalog dialogs and mock privacy passed. See responsive test output for repeated keyboard checks.

### v0.0.07.03
Local static build, 16 Python tests, JS syntax and theme browser checks passed (six pages, four viewports, both themes; system changes, attribution and contact dismissal). Offline injected fixtures cannot verify storage persistence across real navigation or initial paint; hosted and full legacy responsive checks remain pending. Theme checks added to both CI workflows.


### v0.0.07.04
Local Chromium: header suite passed 48 page/viewport/theme cases, including geometry, keyboard traversal and Contact Escape focus restoration. Existing catalog dialog and privacy mock suites passed; 16 Python tests, build and JS syntax passed. Full responsive suite confirmed four home viewports before execution timeout; remaining cases and hosted CI pending. Both workflows retain existing gates and add header_browser.py.


0.0.07.05: see footer-specific regression tests; hosted CI remains unverified.

Local verification: 19 Python tests and 48 footer browser cases passed with system Chromium; static build and JS syntax passed. Full legacy responsive suite and hosted CI not verified in this subrelease.

## v0.0.07.06 — Structured content

Validated content collections and reusable static Scientific Postcards established; see [CONTENT_SCHEMA.md](CONTENT_SCHEMA.md). Actual research records and homepage activity remain deferred to v0.0.07.07. Public CV requires explicit privacy review before publication.

v0.0.07.07: static build, 26 Python tests, Node syntax and eight actual homepage postcard browser cases passed using local Chromium with injected HTML/CSS/JS. Figure retrieval blocked; hosted CI and full legacy responsive suite not verified in this subrelease.

### v0.0.07.08 HTTP verification
Real loopback server mounts generated output under /AcademicWebsite/; CI runs the new suite alongside every existing suite. One browser and four contexts cover 48 planned page/theme/viewport combinations. Local Chromium returned ERR_BLOCKED_BY_ADMINISTRATOR on the first navigation; no HTTP cases passed locally. Static link and fragment checks passed (including the intentional #contact JS route). Initial theme observation checks the first dataset mutation, not pixel-level flash. Full contrast and legacy runtime measurements remain pending; no existing assertions removed. Scientific figures remain absent pending retrieval and rights review. Hosted CI is unverified.

## v0.0.07.09 — Consolidation
28 Python tests, static build, JS syntax and both YAML parses passed. Added workflow gate integrity regression. Actual postcard, theme, catalog dialog and mock privacy suites passed locally. HTTP suite attempted and blocked on first loopback navigation. See CONSOLIDATION_AUDIT.md for acceptance blockers. No assertions weakened.


## v0.0.08 HTTP hotfix
Hosted failure: broad `nav a` matched ten links. Named main navigation now checks six exact labels and resolved destinations. Offline testing also exposed premature lazy-image checks; scroll each visible image into view and require successful decoding. Shared assertions cover all 48 page/theme/viewport combinations using injected generated HTML and local assets (`python tests/http_browser.py --offline`); initial theme observation, redirect, actual HTTP responses and cross-navigation persistence remain exclusive to the unchanged default HTTP mode. All 48 offline combinations passed across two runs (first run stopped after 41 cases due to execution budget; 320px rerun passed all 12). Static suite: 29 passed. Real HTTP remains blocked locally by Chromium administrator policy; hosted rerun required. No workflow changes. Scientific figures, full contrast, canonical reconciliation and repository eligibility remain open.

## v0.0.09 layout checks
- 31 Python tests passed; shared offline HTTP assertions passed across all 48 page/theme/viewport combinations (320px completed in a separate run). New checks cover grid columns, equal row heights, action alignment, search and project dialog restoration, and transparent hero copy.
- Full hosted HTTP, legacy suite, pixel-level contrast and both-star visibility remain unverified. No CI gates changed.

## 0.0.10.01
Static build, 31 Python tests and JavaScript syntax passed. Placeholder token contrast: light 6.81:1, dark 9.21:1. Shared browser assertions now test computed placeholder contrast, portrait dimensions and light artwork layer. Independent pixel-level hero contrast and both-sun visibility remain pending. Hosted CI not run for this patch.
Offline browser cases observed passing: 48/48 at packaging time. Real HTTP navigation blocked by ERR_BLOCKED_BY_ADMINISTRATOR.

## v0.0.10.02 — CI dependency and evidence review
Upstream release references: https://github.com/actions/upload-artifact/releases (v6 Node 24, runner >=2.327.1); https://github.com/actions/upload-pages-artifact/releases/tag/v5.0.0 (nested upload v7); https://github.com/actions/deploy-pages/releases/tag/v5.0.1 (v5 Node 24). Hosted compatibility and warning elimination require a new run. Historical v0.0.09 run #12 succeeded; all 22 repository destinations verified. See CONSOLIDATION_AUDIT.md for current acceptance status. No new live audit in this subrelease.

Local results: 31 Python tests passed, JS syntax and static build passed; both workflow YAML files parsed and exact dependency-only changes checked. Offline browser assertions reported all 48 unique combinations passing across two runs; first process timed out after 36 cases, separate 320px run exited successfully. Full separate browser suites and real HTTP not rerun. Carina absent from generated output.

## v0.0.10.03 — Parent consolidation (VERSION 0.0.10)
Compared against local v0.0.09; retained .01 portrait, original caricature, hero and placeholder changes and .02 dependency upgrades and audit records. 31 Python tests, static build, JS syntax and both YAML parses passed. All 48 shared offline browser cases passed with successful exits for each viewport; separate theme, header, footer, activity, catalog dialog and privacy suites exited successfully. Legacy responsive suite incomplete (home four viewports reported passed before execution timeout). Real HTTP attempted and blocked at legacy Education navigation by ERR_BLOCKED_BY_ADMINISTRATOR. No assertions weakened. Both workflows retain eight gates, Ubuntu 24.04, existing permissions and triggers. New hosted CI compatibility, runtime warnings, both-sun visibility, pixel-level hero contrast and independent narrow-viewport visual review remain pending. Prior live audit evidence applies to v0.0.09 only. No remote operations or milestone approval. Manually delete PATCH-INSTRUCTIONS.txt and assets/images/carina.jpg if present.

## v0.0.11 — Integrated hero verification
31 Python tests passed; static build and JS syntax passed. Shared offline browser assertions passed all 48 combinations in four separate viewport runs. Local Chromium screenshots at 1440, 768, 390 and 320 pixels in both themes were captured. Minimum sampled contrast across the eyebrow, heading, role, affiliation and introduction bounding boxes, with text hidden for background sampling, was respectively light/dark 5.83/10.10, 7.69/10.24, 7.42/10.34 and 7.42/10.34. This is not exhaustive WCAG testing. Separate legacy suites and real HTTP were not rerun; hosted CI and upgraded action compatibility remain pending.

## v0.1.00 — Accepted architecture milestone
Fresh local milestone checks: 31 Python tests passed; JavaScript syntax and clean static build passed. Six page renders contain the accepted version and preview noindex. Contact and analytics remain unconfigured. Release-note extraction succeeds for 0.1.00 and rejects subrelease, non-milestone and mismatched milestone versions. All eight browser gate commands and Ubuntu 24.04 runners unchanged. Production CSS/JS, assets, data, sections, build scripts and tests unchanged from reconstructed v0.0.11.
 
Browser rerun not feasible: Playwright-managed Chromium is absent and system Chromium fails to launch in this execution environment. Retain the prior v0.0.11 local 48-case results and hosted run #15 (build/deployment passed), not a claim of new v0.1.00 hosted testing. See CONSOLIDATION_AUDIT.md for final evidence and accepted limitations.


## v0.2.00.01
33 Python tests passed; header browser suite passed seven routes at four viewport sizes in both themes (56 cases); offline HTTP assertions passed seven routes at 320px in both themes (14 cases). Real HTTP and hosted CI not verified in this subrelease. Baseline is retained reconstructed milestone archive, not freshly cloned canonical source.

### v0.2.00.01 route cleanup
Owner requested removal of the short-lived Education route. The build no longer generates it; tests require its absence and navigate directly to Teaching. Internal education category and stable identifiers remain unchanged. Other redirects are unaffected.

### v0.2.00.02 local verification
Static build, Node syntax and 35 Python tests passed. Shared offline HTTP assertions passed for all 56 page/theme/viewport combinations (14 per width: 320, 390, 768, 1440), including eight featured-grid combinations with four keyboard dialog open/close and focus restoration checks each, touch targets, column counts and search independence. Existing eight hosted gates unchanged. Real HTTP and individual browser suites not rerun; hosted CI and independent visual review pending. No deployment performed.

- v0.2.00.03: 37 Python tests passed, static build and JavaScript syntax passed. Hosted workflow execution remains pending.

- v0.2.00.03: all 56 offline HTTP browser combinations passed (seven pages, four widths, both themes); real HTTP and hosted publication not verified.

### v0.2.00.03 changelog correction
38 Python tests passed, including exact VERSION/changelog heading agreement; static build and JavaScript syntax passed. No browser or hosted checks rerun for this metadata-only correction.


v0.2.00.04: 40 Python tests passed; static build and JS syntax passed. Offline shared browser run timed out after 22 passing combinations (all desktop and eight tablet combinations, including Teaching in both themes); remaining combinations not verified. Added course card count, planned label, responsive columns and link touch target checks to existing shared gate. Hosted CI and real HTTP not run.

### v0.2.00.04 theme fixture synchronization
Reconstructed retained patches; no retired theme selector found. Added static guard against stale selectors and repackaged current browser fixtures and shared theme implementation for synchronization. 41 Python tests, static build and JS syntax passed locally. Canonical GitHub checkout unavailable (DNS failure); hosted browser rerun required.


v0.2.00.05: 42 Python tests passed, static build and JS syntax passed. Offline shared browser checks: 52/56 passed (13 per width, including Teaching in both themes at all four widths); parallel run timed out before the four dark dashboard checks completed. No assertion failures observed. Real HTTP and hosted CI not run.


v0.2.00.06: 43 Python tests, static build and Node syntax passed. All 56 distinct offline page/viewport/theme combinations passed across partitioned runs; initial parallel run timed out, remaining dashboard checks rerun separately. Hosted CI and real HTTP not verified. Baseline retained local v0.2.00.05.

- v0.2.00.06 IntroAstro correction: 43 Python tests passed; static build and JS syntax passed. Browser checks not rerun.

- v0.2.00.06 VSU correction: 43 Python tests, static build and JS syntax passed; browser checks not rerun. All eight VSU records retained, zero VSU resource links, 12 total links.

- v0.2.00.06 catalog descriptions: 43 Python tests, static build and JS syntax passed; browser tests not rerun.


## v0.2.00.07
43 Python tests passed; static build and JS syntax passed. 41/56 distinct offline browser combinations reported PASS before execution limits; remaining cases, hosted CI and real HTTP pending. No remote changes.

## v0.2.00.08
45 Python tests passed with and without the original video installed; required checksum and output byte comparison passed. Static build and JS syntax passed. Focused offline layout/theme matrix: 56/56 (overflow, theme, media bounds in source-only state). Full shared browser suite: 13/56 passed before timeout; remaining full assertions, actual video playback, comprehensive contrast/keyboard audit, real HTTP and hosted CI pending. No acceptance claim. Poster frame reviewed; full video privacy review pending.


## v0.2.00.08.01 — Canonical baseline synchronization
Before issuing an incremental patch, obtain the exact canonical GitHub commit or an owner-supplied checkout and verify its SHA and VERSION. Compare the entire tracked source inventory, apply the patch to a clean copy of that baseline, and run the unchanged regression gates. If canonical access is unavailable, explicitly mark the comparison unverified; do not claim hosted parity. Synchronize dependent data, validators, renderers and tests atomically. Preserve manually managed media and exclude payloads from custom packages. The failed commit a4bae18f36c045326983de88ccdffc2ee54714f0 could not be downloaded in this environment. The supplied logs show 25 shared reference-validation errors; exact hosted IDs are not known.

## v0.2.00.09 consolidation
See [Teaching acceptance](TEACHING_ACCEPTANCE.md) for syllabus provenance, revised inventory, UNK layout, verification evidence and remaining gates. Canonical baseline comparison blocked by DNS; retained synchronization archive verified locally.

### v0.2.00.09.01 — Browser contract synchronization
- Clean v0.2.00.09 cumulative archive baseline; canonical GitHub source not independently compared.
- HTTP and UNK browser assertions share course IDs and counts from data/courses.json; independent portfolio checks retain approved inventory. UNK course grid remains single-column at every viewport.
- 47 Python tests, static build and JS syntax passed. Real HTTP navigation blocked by ERR_BLOCKED_BY_ADMINISTRATOR. Offline full suite timed out after 28 passing combinations, including all eight Teaching combinations; remaining combinations and hosted CI pending. No content or workflow changes.

### v0.2.00.09.02
Clean cumulative .09 plus .09.01 ZIP baseline. Canonical GitHub access failed DNS resolution. Python 47/47 passed with source-only and installed original media; prebuilt mode passed; required media checksum, build, JS syntax and mock privacy browser passed. Real HTTP routine suite blocked by ERR_BLOCKED_BY_ADMINISTRATOR. Hosted workflow semantics, timing and comprehensive browser coverage remain unverified. No publication or deployment performed. Full-suite plan tests retain nine gates and assert conservative path escalation and milestone dependency conditions. Active cancellation and cross-suite browser pooling deferred; existing HTTP browser reuse retained.


v0.2.00.09.03: Reconstructed baseline from cumulative .09 ZIP plus .09.01 and .09.02 patches. 48 Python tests passed; static build, required media checksum and JS syntax passed. Focused offline UNK browser suite passed all eight theme/viewport combinations, including card style parity and zero links. Course metadata, dashboard inventory and workflows unchanged. Canonical checkout, full HTTP suite and hosted CI not independently verified.

### v0.2.00.10
49 Python tests passed; static build and JS syntax passed. Focused UNK browser checks passed at four widths in both themes. Full integrated browser execution incomplete; canonical GitHub DNS unavailable. Hosted CI and milestone acceptance pending.


## v0.2.00.11
Reconstructed from cumulative v0.2.00.09 plus patches through .10. Static build, required media checksum, JS syntax and 50 Python tests passed. Focused activity and UNK Chromium suites passed all eight viewport/theme combinations each. Full HTTP and hosted CI not run. Author formatting assumes current given-name-first strings or explicit comma-separated surname; future complex surnames require structured names. Publications currently links to external indexes; no full bibliography or citation exporter is implemented in this baseline.


### Browser performance (v0.2.00.12)
Run selected independent browser suites with two isolated processes sharing the existing static build and installed dependencies. Preserve all tier selections and fail deployment if any suite fails. Report per-suite elapsed times and total wall time in the Actions summary; use `python tests/ci_browser.py --full --workers 1` for sequential comparison. Retain historical manual release verification unchanged. Do not remove overlapping navigation, theme or dialog assertions until equivalent coverage is demonstrated. Matrix jobs may increase runner usage and repeat setup; benchmark before adopting them. Hosted speedup is not yet measured.

### v0.2.12 — Hosted performance and version correction
Uploaded logs_137518885994.zip report 51 Python tests, two workers, 161.91 s wall time and nine successful suite exit codes. Previous hosted baseline: 312 s. Savings: 150.09 s (48.1%). This is a comparison of hosted runs, not a controlled benchmark.
Local reconstructed source: 51 Python tests passed; static build and JavaScript syntax passed; milestone classifier returned empty for 0.2.12. Canonical checkout and new hosted run not verified. Browser suites not rerun locally for this metadata correction.


## v0.2.00 — Accepted Teaching milestone
Owner approved formal acceptance on December 21, 2026, based on v0.2.12. Historical development identifiers are retained. See TEACHING_ACCEPTANCE.md for current evidence and outstanding hosted checks, and RESEARCH_HANDOFF.md for next milestone continuity.

Local milestone checks: 51/51 Python tests passed both source-only and prebuilt with original video; JS syntax, static build, required media manifest and byte comparison passed. Milestone classifier and release-note extraction passed. Full browser suite not rerun locally; hosted milestone verification remains required.

### v0.3.01.03
Local static build, 55 Python tests (including all generated local destinations and two new research tests), and JavaScript syntax passed. Six leaf routes generated. No full browser rerun or hosted verification performed. Existing CSS, JS, Teaching data, media manifest and workflows unchanged. Source-only baseline reconstructed from v0.2.00 and .01/.02 patches; external repository synchronization not verified.

## v0.3.01.04
Reconstructed accepted source plus three Research patches. Static build, JavaScript syntax and 55 Python tests passed. HTTP browser attempt blocked at initial localhost navigation by ERR_BLOCKED_BY_ADMINISTRATOR. Targeted offline Chromium attempt passed the first desktop light circumstellar case but timed out before completing the remaining cases. No hosted timing claim. Existing browser coverage remains intact; 12 focused route cases are added to the integrated HTTP suite. No changes to Teaching, CSS, media, privacy runtime or workflows.

## v0.3.01 — Minor release consolidation
Reconstructed accepted v0.2.00 plus all four Research patches. Static build, node syntax and 55 Python tests passed locally. Milestone classifier returns empty for 0.3.01. No runtime or metadata changes relative to .04 except VERSION; documentation records the approved constellation plan. No new hosted logs supplied; complete browser verification and timing remain pending.

## v0.3.02.01
Static anchor and navigation checks added; hosted browser verification remains required. No new independent browser suite.

## v0.3.02.02
Native SVG interaction implemented as the approved fallback; D3 distribution and license verification blocked by registry DNS failure. D3 acceptance remains pending. No changes to canonical metadata, media or workflows.

## v0.3.02.03
Local D3 7.9.0 and ISC license, canonical publication counts and shared edges, native fallback and wizard artwork. Existing Tatooine Research artwork retained. Browser visual acceptance remains pending; no hosted deployment or release performed.


## v0.3.02.04
59 Python tests passed; static build and JavaScript syntax checks passed. Integrated HTTP assertions extended without a new suite. Local offline Chromium smoke checks passed for both renderers at 1440 and 390 pixels in both themes, and D3 at 320 pixels in light mode; the remaining smoke cases were interrupted by the execution timeout. Full hosted browser verification remains pending.


## v0.3.02.05
Optional network and categorical publication-year views use canonical paper IDs, explicit leaf memberships and recorded years. Stable full-catalog positions survive filtering; no inferred citation edges, continuous animation or career trends. Default constellation and static links remain. Shared SVG attribute helper supports D3 and native rendering.

60 Python tests passed; static build, JavaScript syntax and HTTP test compilation passed. Browser execution deferred; new integrated assertions cover mode switching, year filtering and unchanged anchors.


v0.3.02.06: 60 Python tests passed; static build and JS syntax passed. Targeted offline Chromium matrix passed 16/16 (four widths, two themes, D3/native), 12.65 seconds including launch. Checked keyboard activation, shared edge transitions/reset, both alternative modes and 2025 filter, mobile touch, constellation overflow under reduced-motion preference. Separate no-JS static SVG and six links check passed. Hosted full suite, quantitative contrast and visual inspection not performed.

## v0.3.02.07 — HTTP regression hotfix
Removed duplicated offline script injection from HTTP startup before the route variable was bound. HTTP pages load their own scripts; offline injection remains. Explicitly reset the year filter before asserting full network membership because offline theme checks reuse the document. Added mocked runner dispatch regression covering 28 base-page and 12 leaf-page checks, 42 navigations including setup, and no HTTP script injection. No runtime or CI workflow changes.
61 Python tests passed, static build and JavaScript syntax checks passed. Real HTTP Chromium attempt blocked by ERR_BLOCKED_BY_ADMINISTRATOR on initial navigation. Offline desktop rerun results: ['PASS offline home 1440 light', 'PASS offline home 1440 dark', 'PASS offline teaching/ 1440 light', 'PASS offline teaching/ 1440 dark', 'PASS offline research/ 1440 light', 'PASS offline research/ 1440 dark', 'PASS offline games/ 1440 light', 'PASS offline games/ 1440 dark', 'PASS offline publications/ 1440 light', 'PASS offline publications/ 1440 dark', 'PASS offline about/ 1440 light', 'PASS offline about/ 1440 dark', 'PASS offline teaching/dashboard/ 1440 light', 'PASS offline teaching/dashboard/ 1440 dark']. Remaining cases not verified within local time limit. Hosted nine-suite acceptance remains pending.

## v0.3.02.08 — Dependency isolation
Hosted v0.3.02.07 failed during standard-library unit tests before browser dependency installation. Verify the complete unit suite in a clean environment and in the browser-enabled environment. Hosted browser acceptance remains required.
Local Python 3.13.5: fresh venv without pip or Playwright, confirmed find_spec('playwright') is None; static build and prebuilt-mode unit suite passed (61/61, 0.901 s). Browser-enabled Python unit suite passed (61/61, 0.753 s). JavaScript syntax and HTTP runner compilation passed. CI uses Python 3.12; exact interpreter parity was not available. Playwright-managed Chromium was absent locally; system Chromium override attempted, with results recorded below.
System Chromium offline desktop run reached the 90-second execution limit; 13/14 cases reported PASS before interruption. Full hosted regression remains pending.

## v0.3.02.09 — Performance instrumentation
Hosted baseline (run 137577181611, v0.3.02.08): 668 s build, approximately 430 s preparation, 224.94 s regression, nine suites passed. Longest-first two-worker model: 212.51 s, not a measured result. New dependency stages retain mandatory installation and strict failure propagation. Hosted timing and browser verification of this patch remain pending.

Local Python 3.13.5: static build, 63 unit tests in a clean venv without Playwright and 63 in the Playwright 1.57.0 environment passed. Scheduler and dependency stage safeguards included. YAML parsing and JavaScript syntax passed. Installation command options checked against local Playwright CLI; actual Ubuntu installation and real browser suite execution not performed.


## v0.3.02.10

v0.3.02.10: verify publication selection, repeated memberships, year filtering, heading contrast and both renderer paths; hosted acceptance remains required.

Local verification: 63 unit tests passed with and without Playwright; 16 targeted constellation cases and 16 alternative-mode cases passed using system Chromium, four widths, both themes and both renderer paths. Computed static section heading colors and AA contrast checked on all 13 content pages in both themes. Hosted full browser gate and manual visual acceptance pending.


## v0.3.02.11
65 unit tests passed; static build and JS syntax passed. Native disclosure keyboard/touch and overflow checks passed for home, teaching, research and circumbinary pages at four widths in both themes (32 cases). Existing footer browser suite completed home then timed out; full hosted gate pending.

## v0.3.02.12
66 unit tests passed in clean venv and standard environment. Static build and JS syntax passed. Header suite passed Home and Teaching across both themes and four widths before local timeout. Initial browser tests exposed fragment navigation overriding disclosure focus; prevent default only when the disclosure exists, preserving native fallback. Real HTTP blocked by local administrator policy. Full header, theme and HTTP acceptance pending.

### v0.3.02.13
Local source build and dependency-free unit suite passed (66 tests). Shared artwork browser contract now verifies actual hero background, native footer disclosure, local overlay, source link, Escape and focus restoration. Theme suite completed Home and Teaching before execution timeout; full header/theme runs incomplete. Real HTTP navigation blocked by local administrator policy. Hosted full gate and visual review remain required. Persistent MP4 not present in source-only reconstruction.


v0.3.02.14: Hosted .13 passed 8/9 suites. Local reproduction confirmed hidden dismissal controls return None. Offline HTTP desktop passed Home, Teaching, Research, Games, Publications and About in both themes before timeout. Real HTTP blocked by ERR_BLOCKED_BY_ADMINISTRATOR. Full hosted gate and touch verification pending.


v0.3.02.15: Static build and JS syntax passed. 68 unit tests passed in standard and Playwright-free environments. Shared homepage browser contract passed eight injected Chromium cases (1440, 768, 390, 320 widths, both themes; mobile contexts touch-enabled). Verified active/inactive credit visibility, source href, native footer, 44px targets, popover bounds, Escape/focus, close button, content click and outside click. Actual touch taps, external navigation, complete hosted gate and manual visual acceptance remain unverified.

## v0.3.02 consolidation
Owner approved all eight visual acceptance checks for v0.3.02.15 and authorized consolidation. Final hosted nine-suite results have not been supplied; do not infer a pass. Archive reconstruction is not a verified canonical Git checkout. Persistent media excluded and must be retained.
Consolidated source: 68/68 unit tests passed in standard and isolated environments; static build and JavaScript syntax checks passed. No new complete browser run performed.

## v0.3.03.01
v0.3.03.01 baseline: run 137643618295, commit f5026c2f0fc6731329709bb7aafa1753ee79c018 matches uploaded archive comment; 68 unit tests and nine browser suites passed, 244.9 s wall time, deployment successful. Consolidation overlay changes only five metadata/documentation files. Prior pending hosted gate resolved for functional baseline. New subrelease is documentation-only.
Post-change: isolated Python unit suite 68/68 passed; static build and site/Leo JavaScript syntax checks passed. No new hosted browser run; prior hosted evidence applies to unchanged functional source.

## v0.3.03.02
Static build passed; prebuilt Python unit suite 70/70 passed; site.js and leo.js syntax passed. No new hosted nine-suite run. Tests cover missing fields, invalid URLs/date/path, unapproved status, caption metadata and null fallback. Rights and real-image visual acceptance remain pending.

## v0.3.03.03
Static build and 70 Python unit tests passed; site.js and leo.js syntax passed. Local Chromium activity_browser passed light/dark at 1440, 768, 390 and 320 CSS px, including existing aligned action rows, no overflow, 44px action height, focus, and new computed text contrast >=4.5:1 on scientific cards, visible results, distinct resource classes and surface/accent checks. Desktop screenshots inspected in both themes. No new full nine-suite or hosted run; real scientific figure layout and owner visual acceptance pending.

## v0.3.03.04
Reconstructed supplied main archive plus consolidated .02 and .03.01–.03.03 patches; VERSION confirmed .03.03 before edits. Exact current hosted commit parity not independently established. Documentation-only .04: static build passed, prebuilt Python unit suite 70/70 (1.044 s), site.js and leo.js syntax passed. No new browser run, authenticated API calls, live sync or deployment. Policy approval and owner identity reconciliation pending; .03 hosted/visual acceptance remains outstanding.

## v0.3.03.05
Static build, 78 unit tests (including eight synthetic SciX tests), and site.js/leo.js syntax checks passed after correcting synthetic bibcode length. No full hosted browser run or live API verification. Existing canonical data and workflows unchanged.

### v0.3.03.06
Local unittest discovery: 83 passed (five new merge tests); static build and JS syntax checks passed. Synthetic candidates never enter production build. Hosted nine-suite acceptance not established. No authenticated requests or deployment.

## v0.3.03.07
Reconstructed main archive plus .02 consolidation and .03.01–.03.06 overlays; VERSION .06 confirmed. Offline smoke check passed (successful temporary snapshot and failed refresh preservation); static build, 86 unit tests (2.216 s), site.js/leo.js syntax and YAML parse passed. Three new workflow tests cover smoke execution with dummy environment marker, sanitized failure and workflow boundaries. No hosted Actions execution, full browser suite, actual secret use, authenticated request or deployment. Future human merge trigger documented but not exercised.

### v0.3.03.08 local verification
90/90 unit tests passed (2.303 s), including four isolated research projection tests. Static build and JavaScript syntax passed. Activity browser passed all eight width/theme combinations (1440, 768, 390, 320). HTTP routine browser attempted but blocked by container policy (`ERR_BLOCKED_BY_ADMINISTRATOR` on loopback teaching route); hosted research interaction and full nine-suite regression remain pending. No authenticated API calls or figure imports.

## v0.3.03.09.01
Initial unit run: 89/90, version contract rejected requested five-component identifier. Updated version policy and regression to permit explicitly planned nested subreleases; milestone classification unchanged. Final unit run: 90/90; static build and JS syntax passed. No new browser suite or hosted run. No assets imported; source archive and Zenodo access blocked.


## v0.3.03.09.02 — Curated figure acquisition
Four archive members verified against numbered TeX figure environments; SHA-256 recorded for archives and original bytes. Three single-page PDFs rendered with Poppler and one PNG copied unchanged; all previews inspected visually. Beichman embedded JPEG warning requires follow-up; no publisher artwork comparison or hosted verification claimed. Candidate files are outside deployable assets. See local test results below.
Local verification: 91 unittest tests passed; static build passed; manifest not copied to output; selected source filename absent from generated output. Hosted nine-suite acceptance not run.


### v0.3.03.09.03
94 unittest tests passed; static build and JS syntax passed. Four actual archive candidates passed checksums and exact pixel roundtrip. briseno-2026-moon-packing: 2400×1253, 541018 bytes; patel-2026-tidally-torn: 2400×1671, 402458 bytes; wagner-2025-astrometry: 3153×3043, 278792 bytes; beichman-2025-worlds-next-door: 2400×1807, 1298686 bytes. PDF mean absolute RGB differences: Briseño 4.694, Patel 3.0354, Beichman 1.9224 (scale 0–255). Beichman Poppler premature JPEG termination persists; visual approval pending. Hosted browser suites not rerun. Synthetic fixture repeat output deterministic; real archive repeat with identical encoder settings not tested.


## v0.3.03.09.04
Local verification uses installed Pillow 12.3.0, PyMuPDF 1.26.7 and Poppler 25.06.0. Hosted workflow expects Ubuntu 24.04 Poppler 24.02.0; hosted execution, package availability and real arXiv network behavior not verified. No live SciX calls or hosted deployment performed.

Local static build and 97/97 unittest checks passed; node syntax checks for site.js and leo.js passed. Existing deployment workflows and canonical publication data unchanged.


### v0.3.03.09.05
Reconstructed .09.04 plus roadmap overlay. Static build, 97 unit tests and JS syntax passed. Homepage injected Chromium checks passed at four widths in both themes. Focused offline Chromium checks passed all three research modes and six theme pages at 1440, 390 and 320 pixels in both themes, including dialog focus restoration and native SVG fallback. Full HTTP suite blocked by administrator on Teaching; broader offline suite timed out after passing Research at desktop in both themes. Hosted nine-suite verification, physical devices and scientific figure approval remain pending. No handoff or deployment.

### v0.3.03.09.06
97/97 unit tests passed after version/documentation changes; static build and JS syntax passed. Focused offline Chromium (explicit /usr/bin/chromium override after managed browser missing) passed eight homepage width/theme configurations, 18 research mode configurations and 36 theme-page configurations on .09.05 frontend (unchanged in .09.06). Network resources blocked in these tests; native SVG fallback exercised, not hosted D3 integration. Generated homepage and Research pages contain no figure/img within scientific postcards. All four candidate hashes and exact pixel comparisons passed; see FIGURE_ACCEPTANCE.md. Hosted nine-suite, full-resolution author review, reuse clearance and approved-figure responsive tests remain pending. No live SciX calls, workflow changes or deployment.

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
Static build and 97 Python tests passed; focused postcard browser script passed with system Chromium; injected local D3 measurements completed at four widths in both themes. File navigation blocked by administrator; hosted nine-suite and visual acceptance pending. See RESEARCH_VISUAL_AUDIT.md.

Final versioned build: 97/97 tests passed after correcting the required in-development changelog heading. JS syntax checks passed.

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

## v0.3.03.12.04 — Research UI optimization
Reconstructed v0.3.03.11.07 from owner-supplied v0.3.02.15 complete source and sequential retained changed-file packages through .11.07 (including .10.04 and .11.05 cumulative archives). Baseline static build and all 98 Python tests passed. The previously accepted hosted run 138389542546 and author acceptance apply only to that baseline. The .12.01 and .12.02 intermediate unit attempts each had one expected metadata mismatch while changelog headings were prepared; other 97 checks passed; corrected at .12.03 (98/98). Final static build, JS syntax and 99 Python unit tests passed, including new static layout contract. Dependency-isolated python -S run: 99 discovered, 96 passed, 3 optional-dependency skips. The mocked HTTP orchestration prints PASS but is not rendered browser evidence.
Local nine-suite browser runner attempted with two workers and explicit /usr/bin/chromium; all suites exited during browser startup because /usr/lib/chromium/chromium is absent (system launcher exit 127); Playwright-managed Chromium is also unavailable. No page assertions ran and no new browser measurements, screenshots or contrast results are claimed. Existing nine-suite CI gate remains strict and the new HTTP assertions will run on hosted CI. Standalone D3/native checks and 56 route/theme/width configurations remain unverified for this version. No live SciX, figure publication, external deployment or release. Owner approval of the deferred four private scientific candidates (Briseño 2, Patel 2, Wagner 1, Beichman 2; Beichman warning accepted) and separate reuse gates unchanged.

## v0.3.03.12.05 — Responsive sidebar regression
Owner-supplied run 138415785631 for .12.04: eight of nine browser suites passed, HTTP failed at 768×1024 light Research, line 176, with zero rather than two links inside the accessible Research sections landmark. The Regulus button was correctly pressed, and page/external errors were empty. Total browser gate elapsed 179.97 s; the HTTP failure prevented completion of the smaller viewport cases. Source inspection confirms intentional native details collapse at <=900px with JS; the generated no-JS markup is open. The previous role query incorrectly assumed an exposed landmark in the collapsed state. No demonstrated frontend defect or frontend edit.

The shared browser helper checks the DOM's seven theme/overview links and two section links in either state, exact text and canonical destinations, hidden/accessibility-tree absence when closed, keyboard opening/closing, pointer toggle, focus and >=44px visible target bounds, then restores the initial responsive state. It is called at the start of the Research HTTP branch and in existing leaf-route checks and standalone layout checks. Audit of all nine suites found the newly introduced sidebar role assumption in HTTP only; other suites retain their existing coverage. Strengthen the .12.04 HTTP checks for visible cards, exact catalog action count, network endpoints after year filtering (unchanged <=4px tolerance), and checked/unchecked timeline state with restored counts. The new dependency-free parser checks native open markup and exact nav link inventories across the landing and six leaf routes. Existing repeated Leo transitions, dialogs, canonical content, footer, media, privacy and full CI gate retained.

Local static build passed; Python suite 100/100 passed; isolated python -S discovered 100, 97 passed and three optional-dependency skips; test compileall passed. Mocked HTTP dispatch output is not rendered browser evidence. Attempted all nine suites with two workers and /usr/bin/chromium: all exited during launch (missing /usr/lib/chromium/chromium); no browser assertions ran. Managed Chromium is unavailable too. Hosted rerun and visual acceptance remain required, especially 768×1024 light, both 390/320 widths and both themes. No CI workflow, content, figure manifest, media or deployment changes. Preserve the four author-approved private candidates, Beichman warning acceptance, deferred figures and separate reuse gates.


### v0.3.03.13.01 — Preflight candidate

Reconstructed .12.05 from archived incremental updates; hosted baseline run 138423470651 accepted. Run `python scripts/preflight.py` for static build, required media integrity, JS syntax and unit tests without installing browser dependencies. Add `--page research/` for real HTTP checks of the landing and all six theme routes at 320, 390, 768 and 1440 pixels in both themes. Add `--full` for the existing nine-suite two-worker gate. Focused checks are not comprehensive acceptance. No production workflow or site appearance changes. Chromium executable unavailable locally; hosted browser acceptance pending. .13.02 will introduce isolated branch/PR validation; .13.03 requires hosted evidence before .14 UI redesign. Portraits will occupy a stable right rail, duplicate theme navigation will be removed while retaining accessible alternatives, and contextual overlays must preserve focus and scroll.

### v0.3.03.13.02 — Isolated candidate validation

Added a read-only development push and main-target PR workflow with exact checkout SHA and VERSION diagnostics, shared static preflight, optional manual focused checks, all nine full suites with two workers, and a separate fail-closed full promotion check. Production Pages/release/sync workflows and frontend remain unchanged. Focused manual runs deliberately cannot pass the promotion check. Branch protection configuration and hosted positive/negative workflow evidence remain owner-controlled .13.03 acceptance requirements. See DEVELOPMENT_WORKFLOW.md for setup and bootstrap instructions.

Local verification: static preflight passed (104 Python tests), YAML parsed with BaseLoader; focused 320px Research browser launch failed because Playwright Chromium executable is missing. Hosted workflow execution and branch protection remain unverified.

## v0.3.03.13.03 — conditional hosted acceptance
Owner approved conditional acceptance. Runs 138423470651 and 138761136655: nine suites each, two workers; browser gate 274.90 vs 280.28 s (+1.96%), cumulative 548.05 vs 559.47 s. Candidate exact-source and comprehensive promotion passed; no candidate deployment. Actual focused rejection, intentional failure isolation, PR validation and branch protection evidence remain mandatory before main promotion. No workflow changes authorized.

## v0.3.03.14.02 local candidate
Static preflight (JS syntax, required media, build, 104 unit tests) passed. Injected Research layout passed at 1440/768/390/320 in both themes (8 cases). Real HTTP focused browser blocked by local Chromium policy (ERR_BLOCKED_BY_ADMINISTRATOR); full nine-suite hosted gate remains mandatory. Landing navigation checks now verify six visible direct links and section shortcuts; leaf disclosure checks unchanged. No workflow changes.


### v0.3.03.14.03 — Featured research
Three editorial IDs in `data/research-featured.json` reference canonical publications: Briseño (moon packing), Patel (tidal survival), Beichman (nearby planetary systems). Full inline postcards and stable `paper-` anchors require no dialog or JavaScript. Existing figure permissions remain unchanged; no unapproved media or new video associations. Full visual redesign remains .15. Hosted acceptance and four infrastructure checks remain pending.

Local verification: 106 unittest tests passed; static build passed. Full hosted nine-suite run not performed.


### v0.3.03.14.04 — Supporting sections
Static preflight passed (JS syntax, required media, build, 107 unittest tests). Injected Research layout passed all eight viewport/theme combinations (1440/768/390/320), including opportunity action target sizes and Contact Escape focus restoration, using system Chromium. Comprehensive hosted nine-suite acceptance and four infrastructure checks remain outstanding.

## v0.3.03.14.05 — Design-first validation
Hosted run 138792699296 log confirms HTTP assertion failure at the obsolete 700px graph position. Existing Research layout, header, responsive and HTTP assertions inspected for related assumptions; no claim of exhaustive browser audit. Replace absolute position with ordered section geometry. Existing graph interactions remain. Local browser transport experiments from prior session are not recovered or included; hosted real HTTP gate unchanged. Full rendered acceptance remains pending.

Actual local preflight: JavaScript syntax, required media, static build and 107 unit tests passed. No new rendered browser run performed in this documentation/assertion subrelease.

### v0.3.03.14.06
.14.06: static validator covers declared Research typography, named action dimensions, grid breakpoints, featured layout, canonical links/anchors and section hierarchy. Positive and mutation tests verify acceptance/rejection. Rendered verification and hosted acceptance remain separate.


### v0.3.03.14.07
Static preflight: 112 unit tests passed; local Chromium activity and Research layout each passed eight viewport/theme cases. Research layout theme-name shadowing corrected. All nine suites reviewed; dialog and privacy functional assertions retained. Comprehensive hosted acceptance pending; no genuine HTTP claim from injected tests.


### v0.3.03.14.08 — Shared layout and asset consistency
Research uses the existing `.wrap` container (1160px maximum, existing responsive gutters); no independent Research width override. Landing uses one grid column without sidebar. Tile links inherit heading typography. Generated local CSS/JS URLs include full SHA-256 content fingerprints, checked against built bytes before packaging. Static negative tests reject width, grid and title overrides. Targeted Chromium Research checks passed 8/8 at 1440, 768, 390 and 320px in both themes, including header alignment, allocated width and heading hierarchy. Static preflight passed 113 tests. Hosted HTTP and author visual acceptance remain pending; no deployment or consolidation performed.

### v0.3.03.14.09 — Research navigation and public language

- Built from the uploaded .13.02 full source plus the .14.08 cumulative patch. Static preflight passed JavaScript syntax, required media, the build, CSS and HTML checks, asset hashes and 115 Python tests including negative design fixtures. In a second run with site packages disabled, 112 passed and three optional figure-tool tests skipped.
- Nominal contrast from the CSS tokens for section links on normal and selected backgrounds is 7.10 and 6.36 to one in light mode, 9.64 and 8.27 to one in dark. Gold theme links on the tile surface measure 5.02 and 7.88 to one respectively. Confirm actual rendered colors in Chromium.
- A local Python HTTP client compared 16 generated index responses (including three redirects), four content-fingerprinted assets and the wizard image with built bytes. A Node simulation exercised the actual menu logic against five generated links at 320, 390, 600, 601, 768, 900, 901 and 1440px. It checked disclosure state, Escape, selection, focus changes, outside dismissal, resize and current location. Neither check renders CSS or emulates a real touchscreen.
- Both `python tests/http_browser.py --page research/` and `python tests/research_layout_browser.py` stopped before assertions at Chromium launch. The installed Playwright package was 1.62.0 (repository pin 1.57.0). Its Chromium binary was absent, download returned HTTP 403 and the separate browser could not reach the loopback preview. Mock HTTP dispatch output in unit tests is excluded from browser results.
- Still required on the exact candidate: run the two commands above and `python scripts/preflight.py --full` in a browser-equipped environment. Check both themes at 1440×900, 768×1024, 390×844 and 320×568. Review portrait clarity, alignment, scrolling, touch, keyboard focus, no-script links, overlay placement, contrast and direct study links. No hosted pass is claimed. The prior .14.08 Research image decoding failure remains open for .14.10. All nine hosted suites, two workers, genuine HTTP and deployment gates remain required.

### v0.3.03.14.10 — Regression reliability

**Baseline.** The uploaded main archive and the .14.09 cumulative patch both contain .14.09; all patch files match commit 1a216f7. The .13.02 baseline is commit 0af287c.

**Cause of the hosted failure** (log archive 138854843399, a push to main of .14.08). Chromium 143.0.7499.4 with Playwright 1.57.0, 390 × 844 dark, real HTTP, six parallel processes:

| Check | Chromium | Image checks | Rejected |
|---|---|---:|---:|
| Original order, .14.08 | 143.0.7499.4 | 2,920 | 84 |
| Original order, .14.08 | 159.0.8154.112 | 2,800 | 0 |
| Load first, .14.10 | 143.0.7499.4 | 3,360 | 0 |

The .14.10 row used three processes alongside the full browser gate. Every rejection was `tile-research-threebody-stability.svg`, the first lazy-loaded tile, with the hosted error text, no failed request and its fallback still unused. In some cases the browser had not yet assigned the image a current address. The hosted log does not name its image, so the match rests on the same error, browser version, page and clean request log.

**Results on the .14.10 candidate**

- Static preflight passed, including 117 Python tests. Three optional figure-tool tests were skipped.
- All nine suites passed locally with two workers on Chromium 143.0.7499.4 (344.56 s with extra load running). This includes genuine HTTP on all seven main pages at four viewports in both themes, six theme pages, the 220px portrait and the section menu.
- `tests/image_diagnostics_browser.py` passed normal, delayed, dropped and missing image cases. The two failure cases reported all required details.
- Negative tests reject missing, truncated, mislabeled and wrongly cased images, SVG files without a namespace or size, and unresolved stylesheet images.

**Still required.** Hosted verification on the exact candidate, author visual review, and the .13.03 infrastructure evidence. The local environment is not the GitHub runner. No workflow, scientific content, media or design value changed.

### v0.3.03.14.11 — Single-branch release checks

- Commit d738913 on `main` matches the .14.10 package file for file. **Its hosted run passed on December 23, 2026**: 117 Python tests (three optional skips) and all nine suites with two workers on Chromium 143.0.7499.4, including Research at 390 × 844 in dark mode, the case that failed on .14.08. Browser wall time 277.12 s: HTTP 214.05, footer 126.62, responsive 105.43, header 42.29, theme 40.77, activity 13.24, dialog 4.30, UNK 3.73, privacy 1.54.
- The earlier HTTP time of 116.20 s (run log 138854843399) was cut short by the failure and is not a baseline for a complete suite.
- `origin/development` is still 0af287c (.13.02) and is an ancestor of `main`, so deleting it loses no commits.
- Site output differs from .14.10 only in the displayed version. The local nine-suite result for .14.10 was not repeated.
- Still required: a hosted run of .14.11 with its added static checks, and author visual review at 1440, 768, 390 and 320px in both themes.

### v0.3.03.14.12 — Faster browser checks

Same four-core machine, Chromium 143.0.7499.4, complete nine-suite runs:

| Version | Workers | Wall time |
|---|---:|---:|
| .14.11 | 2 | 298.22 s |
| .14.12 | 4 | 176.42 s |

All suites passed in both. The .14.12 run printed the same 112 pass results as the .14.10 nine-suite run, including all 68 HTTP results. Two earlier four-worker runs with the first ordering also passed. Preflight passed with 119 Python tests and three optional skips. These are single timings on a local machine; the hosted time is not yet measured.

Still required: a hosted run of this version and author visual review.

## v0.3.03.14 — Research landing page (consolidated)

- Preflight passed with 119 Python tests and three optional skips.
- All nine browser suites passed locally on Chromium 143.0.7499.4 with four workers in 184.85 s.
- The owner accepted the page after .14.12 (commit 5469909) on `main`. The hosted log for that run was not supplied, so its timing is not recorded.

## v0.3.03.15 — Scientific Postcard

- Baseline: commit 1df7356 on `main`, identical to the .14 package.
- Preflight passed with 124 Python tests and three optional skips. New tests reject story lengths and keys outside the schema, a missing headline, title, overview, finding or link row, an empty figure frame, extra columns, smaller text and a changed column breakpoint.
- All nine browser suites passed locally on Chromium 143.0.7499.4 with four workers in 172.24 s, after the author's terminology corrections. `tests/postcard_browser.py`, which is not one of the nine, also passed.
- The HTTP suite checks every rendered study on the landing page and six theme pages at 1440, 768, 390 and 320px in both themes. The responsive suite adds three private cases at the same sizes: a text-only study with a very long title, a wide image and a tall image, each with the longest permitted text.
- Screenshots reviewed: landing page at 1440px in both themes and 390px dark, a theme page at 1440px light, the details dialog at 1440px light and 390px dark, and the homepage cards at 1440px light.
- Not verified: the hosted run, the author's approval of the complete story text, and a real scientific figure. No figure has reuse clearance.

## v0.3.03.16 — Figures, simulations and YouTube

- Baseline: commit cbe63bc on `main`, identical to the .15 package.
- Preflight passed with 128 Python tests and three optional skips. New tests check the four published figures' license, source and caption length, and reject malformed video records, unapproved preview images, a video without a story, third-party images or players in the generated page, and reduced figure or player sizes.
- All nine browser suites passed locally on Chromium 143.0.7499.4 with four workers in 186.54 s, with the four published figures in place. The HTTP suite confirms that each one loads, keeps its proportions and stays readable at every size. `tests/postcard_browser.py`, which is not one of the nine, also passed.
- The responsive suite checks six private cases at 1440, 768, 390 and 320px: text only, wide and tall figures, video with and without a preview image, and a figure with a video. Layouts are checked in both themes.
- Before the reader loads a player, the page makes no YouTube or Google request. Loading makes exactly one player request without autoplay. With requests blocked, the explanation and YouTube link remain visible. Closing a details dialog removes its player. A page without JavaScript shows links only.
- Over real HTTP at 390px, a stand-in player received the site's origin as its referrer and no page path.
- Screenshots reviewed: figure with video, video only, and the enlarged figure at 1440px light; the preview image and enlarged figure at 390px dark. The published figures were reviewed on the landing page at 1440px in both themes and 390px dark, and on a theme page at 1440px light.
- Not verified: playback from YouTube itself, which this environment cannot reach; any real video; author review of the four captions; and the hosted run.

## v0.3.03.17 — Theme pages

- Baseline: commit ffcccfe on `main`, identical to the .16 package.
- Preflight passed with 134 Python tests and three optional skips. New tests cover study addresses, section order, the filter threshold, unconfirmed captions and the published video. The design check now validates all six theme pages and rejects software placed first, a wrong index entry, a missing anchor or shareable link, an early filter and undersized index links.
- All nine browser suites passed locally on Chromium 143.0.7499.4. In the first full run (259.49 s, four workers) eight suites passed. The HTTP suite failed at all four sizes on one line of a new check, which read a new tab's address before the tab had navigated. The check now waits for that exact address. The HTTP suite then passed in full at all four sizes, up to 110.9 s each in parallel. The site files did not change between the runs, so the other eight suites were not repeated. `tests/postcard_browser.py` also passed.
- The HTTP suite checks every theme page at four sizes in both themes: section order, index links by keyboard, Back, target size and contrast.
- With a private list of eight studies at each size it also checks a shared address on first load, focus, accent-insensitive search, no match, an address for a filtered study, the video choice, Back with filters and scroll position kept, a modified click on "View research", and all links without JavaScript.
- Homepage screenshots at 1440px light and 390px light match .16 pixel for pixel above the footer.
- Screenshots reviewed: Exomoons at 1440px light and 390px dark, Circumstellar planets at 1440px dark, and Solar System dynamics, which has no studies, at 390px light.
- Not verified: playback, content and captions of the Patel et al. interview, because this environment cannot open YouTube; author review of the video description; and the hosted run.
- Known limitation: the optional `tests/http_browser.py --offline` mode, which is not one of the nine suites, fails on its first figure link check. It already failed this way in .16, where published figures were added: the mode embeds images but not the links to them. Real HTTP covers the same checks. Repair or retire the mode in the .22 script review. (Retired in .22.)

## v0.3.03.18 — Curated stories

- Baseline: commit d2ffd48 on `main`, identical to the .17 package.
- Preflight passed with 142 Python tests and three optional skips. New tests cover simulations, popup content, action order, new-tab paper links, both citation formats, the author rule, LaTeX accents and invalid citation data.
- All nine browser suites passed locally on Chromium 143.0.7499.4 (233.71 s, four workers). `tests/postcard_browser.py` also passed. An earlier full run passed before one spacing fix to the compact cards beside Heart of the Lion; the whole set was repeated afterwards.
- At every checked size and theme the suites open each figure, simulation and citation popup by keyboard, and check that closing it returns to its button. They compare both copied entries with the generated text, and check that the entry is selected when the browser refuses to copy.
- The private YouTube fixture confirms that nothing contacts YouTube before the popup opens, one request follows without a second click, no autoplay is set, and only the site's origin is sent.
- Both simulations were played in Chromium outside the suites: nothing downloads before the popup opens, they wait for play, and closing stops them.
- Citation details: volume, issue, page and date of all ten papers were read from the journals' Crossref records, and the arXiv class of all ten from arXiv. Not compared with an actual ADS or SciX download, because this environment cannot reach either; the identifiers follow the ADS pattern, and only Wagner et al. (2025) was confirmed on another site.
- Screenshots reviewed: Home, Exomoons and the citation popup at 1440px light and 390px dark, and the landing page's featured studies and Heart of the Lion cards at 1440px light.
- Not verified: playback, content and captions of the two YouTube videos; author review of the six stories and the simulation descriptions; and the hosted run.

## v0.3.03.19 — SciX connection

- Baseline: commit 1207b7d on `main`, identical to the .18 package. The site files differ from .18 only in the citation entries.
- Preflight passed with 154 Python tests and three optional skips.
- All nine browser suites passed locally on Chromium 143.0.7499.4 with the stored values (192.37 s, four workers).
- **A deployment with SciX was simulated** by running the step against a local stand-in and building with its file. The build, design check and all 154 tests passed, and so did the homepage postcard suite and the HTTP suite for every Research page at 390px. This run first found a test that assumed no SciX file was present, which would have stopped the first real deployment; it now starts from a clean state.
- The stand-in tests cover no token, an unusable or refused token, a rejected request, outages, busy answers with short and long waits, a time limit, non-JSON and oversized answers, redirects, missing and repeated papers, a different identifier or arXiv number, damaged entries and several batches. In each case the step finishes, the stored values remain, and the token appears in no output, file, address or page.
- The stored entries of all ten papers match the output of the formatter code that SciX publishes, apart from line breaks, one apostrophe form and the ADS note.
- Not verified: a real answer from SciX, because this environment cannot reach it and no token exists yet; the GitHub step itself; and SciX's agreement. After the first deployment with a token, check that the summary says "Citations from SciX: 10 of 10".
- The .18 AASTeX entries for the papers with four or five authors listed every author. Three papers were affected: Patel et al. (2026), Quarles et al. (2018) and Quarles et al. (2017).

## v0.3.03.20 — Coverage and scale

- Baseline: commit 7031259 on `main`, identical to the .19 package.
- Preflight passed with 157 Python tests and three optional skips, both with the stored values and with a saved SciX file in place.
- All nine browser suites passed locally on Chromium 143.0.7499.4 with four workers. In the first full run six suites passed. The HTTP suite failed on Circumstellar planets at 1440 and 390px. At 1440px the cause was a check that still assumed no theme has six studies; at 390px an edit to the test file during the run hid the message. The check now follows the approved threshold and also measures the search field. The activity suite failed because the site was rebuilt while it ran. After the correction, both HTTP sizes and the activity suite passed on an undisturbed site. `tests/postcard_browser.py`, which also opens every "Research through time" and "Connected research" view, passed as well.
- **Long lists.** `python tests/scale_browser.py` builds private copies of the site with 50, 100 and 200 studies and passed at 1440 and 390px. It covers search by title and accented author, the video choice, both together, no duplicate anchors, a shared address to the last study on first load and while filtered, studies in two themes, and all three Leo views without sideways scrolling. With 200 studies, 189 of them on one page, the Exomoons page was about 650 KB before compression, loaded in 0.15 s or less from local files, and answered each typed letter in about 3 ms. The run is not part of the hosted gate.
- **SciX file.** Against a local stand-in, the first run made three requests and wrote all seventeen studies. A push, a manual run and a scheduled run in the same month made none. The first scheduled run of the next month made three and changed the date. A refused token kept the file unchanged, a missing paper kept its last entry, a removed paper left the file, and damaged files stopped the build. The commands that save the file were run against a local Git repository: one commit with one file, and nothing on a repeat.
- The rendered checks require every action in a postcard to share one fill, edge, shape and type without an underline, and the whole bar to stay on one line above 700px. The labels "View" and "GitHub" and this rule were added after the first package of this version; preflight, all nine suites and `tests/postcard_browser.py` were run again afterwards and passed; the nine suites took 245.40 s in one full run.
- **The first hosted run of .20 (commit 354e377) failed and was not deployed.** Seven of the nine suites passed. The injected responsive suite and the activity suite found the action bar on two lines. The site uses each reader's system font; the hosted runner uses DejaVu Sans, which is about a tenth wider than the font used locally. Two changes fix the layout: the label "YouTube" replaces "YouTube video", and Research pages use the same button text size as the homepage. The one-line check now measures each bar in the system font and in DejaVu Sans, so a local run finds this too.
- After the fix, preflight, all nine suites and `tests/postcard_browser.py` passed locally. The injected responsive, activity, dialog and HTTP suites also passed on a private copy set entirely in DejaVu Sans.
- **SciX was read for the first time in that hosted run**: 17 of 17 papers were found and accepted, and the build, design check and unit tests passed with the real answers. The file was not saved, because it is saved only after a deployment, so the next run reads SciX once more.
- The stored entries of all seventeen papers match the output of the formatter code that SciX publishes, apart from line breaks, one apostrophe form and the ADS note.
- The .19 deployment succeeded (run 80) and the site showed v0.3.03.19.
- Not verified: the hosted run; the first saved `data/scix-citations.json` and its commit to `main`, which also needs `main` to accept a push from GitHub Actions; whether YouTube recognizes a Premium member in the embedded player, which depends on the reader's browser; and author review of the seven stories.

**Update, December 24, 2026.** The corrected .20 (commit be3c049) was deployed. `data/scix-citations.json` followed in commit 6904a72 with all seventeen papers. It passes the structure checks, and arXiv numbers and identifiers match the reviewed records. Three entries had errors, corrected in .21.

## v0.3.03.21 — Simpler Heart of the Lion

- Baseline: commit 6904a72 on `main`, which equals the corrected .20 plus the saved SciX file.
- Preflight passed with 159 Python tests and three optional skips, with the real SciX file in place and without it.
- All nine browser suites passed locally on Chromium 143.0.7499.4 with four workers. `tests/postcard_browser.py` and `tests/scale_browser.py` passed too, and so did the HTTP suite at all four sizes on a private copy set entirely in DejaVu Sans, the hosted runner's font. One wide-font run at 1440px first failed because the resting mouse pointer highlighted an item during the keyboard check. The check now moves the pointer away; the HTTP suite then passed again at all four sizes, and at 1440px in DejaVu Sans.
- **Same studies either way.** At 1440, 768, 390 and 320px in both themes, the suite compares the study addresses offered by "Research through time" and "Connected research" with the publication records, for one topic, another topic, one year and everything. It also checks that every line joins its paper and topic, that an empty choice says so, the 44px targets, contrast, and that nothing scrolls sideways.
- **From the explorer to a study and back.** At each size the keyboard opens a study from both views, the study receives focus, and Back restores the open explorer with its view, topic and year. Without JavaScript the list is complete, no unusable control appears, and links reach the studies.
- The constellation and explorer also work when D3 does not load.
- With private lists of 50, 100 and 200 studies, both views passed on one topic and on all topics at 1440 and 390px.
- **Height.** At 1440px the opened explorer is about 690px tall on Circumstellar planets, the topic with the most papers. With all topics it is about 1600px. In .20 the two views made the section 2170 to 2400px tall.
- **Citations.** After the corrections, the author list, month, volume and number of all seventeen published entries match the reviewed records.
- Screenshots reviewed: the closed section and both views at 1440px light and 390px dark, in both fonts. In DejaVu Sans the topic menu was wider than a 320px screen; this was fixed before the final runs.
- Not verified: the hosted run, and the author's opinion of the explorer.

## v0.3.03.22 — Complete Research review

- Baseline: commit f7533db on `main`, which equals .21.
- **What was measured.** All seven Research pages in both themes at 1440, 768, 390 and 320px, on .21 before any change. axe-core 4.14.1 found no violations on the pages or in any popup. Nothing scrolled sideways, no script failed, every keyboard stop was visible and uncovered, and text stayed complete at 200% and 400% zoom widths and with wider text spacing. No page contacted another site or downloaded a video before the reader asked for it. No internal link was broken, and the eight linked GitHub repositories answered.
- **Steps from Research.** A featured overview takes no activation. A featured figure, video or simulation, and any theme, takes one. A named study in a theme takes two. All are within the limits in ROADMAP.md.
- **Found and corrected.** Two links on their own line were 21px high. One opportunity action had no site styling and the other was a plain link. Heart of the Lion repeated its introduction and its central question, and the Regulus label touched the selection ring. On phones the study list put each year on its own line.
- **New checks in the HTTP suite.** Every visible control on a Research page is at least 44px high; the opportunity actions match the postcard buttons and pass contrast in both themes; Contact opens and returns focus; the portrait credit works; every software card opens and closes from the keyboard; and the explorer works without D3. On .21 the size check reports the two small links, as it should.
- **Scripts retired.** `research_acceptance`, `research_credit`, `research_layout`, `research_projects`, `research_routes` and `research_visual` (each `_browser.py`), `browser.py`, `browser.cjs`, and the `--offline` mode of `http_browser.py`. No gate ran them, and each failed or could not start before this release. `postcard_browser.py` and `scale_browser.py` remain as local checks.
- **Runs after the changes.** All nine browser suites passed on Chromium 143.0.7499.4 with four workers, and `postcard_browser.py` and `scale_browser.py` passed. On a private copy set in DejaVu Sans, the hosted runner's font, the HTTP suite passed at all four sizes, and so did the activity, dialog and responsive suites. Preflight passed on a clean copy of `main` with these files, with 159 Python tests and three optional skips, both with the eight old scripts present and with them deleted.
- The seventeen stories, captions and video descriptions were read again for errors of language and sense. None was found and none was changed. This does not replace the author's review.
- Not verified: the hosted run, screen readers used by a person, real phones, browsers other than Chromium, captions on the two YouTube videos, and the author's approval of the stories.

## v0.3.03.23 — Original figures and carousel

- Baseline: commit f7533db on `main` (.21). .22 was delivered but not uploaded, so this package holds both.
- **Carousel checks.** For every study with several figures, at 1440, 768, 390 and 320px, the HTTP suite steps through all of them with the pointer and the keyboard in both directions. It checks each image, its text description, caption, credit, source and file; that Previous and Next do not move; their size and contrast; and that arrow keys inside the figure scroll it instead. A private case mixes wide and tall images, and another covers the links without JavaScript.
- **Runs.** All nine browser suites passed on Chromium 143.0.7499.4 with four workers, and so did the postcard and scale suites. On a private copy set in DejaVu Sans, the HTTP suite passed at all four sizes, and so did the activity, dialog and responsive suites. The postcard suite first failed at 390px: the test pressed Next while the browser was still animating a scroll in the figure. The test now waits for the scroll to end; the assertion is unchanged, and the postcard, responsive and dialog suites and the HTTP suite at 390 and 320px passed again. Preflight passed on a clean copy of `main` with these files, with 161 Python tests and three optional skips, with the eight old scripts present and with them deleted.
- axe-core 4.14.1 found no violations in the figure, carousel and simulation popups in either theme. No internal link is broken.
- Screenshots reviewed: the card, first and later figures, a single figure and the upright player, at 1440px light and 390px dark. The first version cut the lower axis off square figures at 1440px; they now fit.
- Not verified: the hosted run, playback of the short video, and the author's opinion of the new captions.

## v0.3.03.24 — Early Venus figure

- Baseline: commit f7533db on `main` (.21). .22 and .23 were not uploaded, so this package holds all three.
- Only one figure, its record, one test and documents changed since .23, whose full browser results stand. The HTTP suite passed again on all seven Research pages at 1440, 768, 390 and 320px in both themes, in the system font and in DejaVu Sans. Preflight passed on clean copies of `main` with these files, with 161 Python tests and three optional skips.
- Not verified: the hosted run, the journal's license text, and the author's opinion of the caption.

## v0.3.03 — Consolidated

- Baseline: commit f670baa on `main`, which is v0.3.03.24. The live site shows v0.3.03.24, and the deployment runs only after every hosted check passes.
- Consolidation changes the version, the changelog, README and Design documents. The generated site was compared file by file with v0.3.03.24: only the version number in the footer differs. All nine browser suites passed on Chromium 143.0.7499.4, and preflight passed on clean copies of `main` with these files, with 161 Python tests and three optional skips.
- The repository never held v0.3.02 as its own version, so the package lists the files changed since v0.3.03.24. `main` already holds the rest.

## v0.3.04 — Students, Talks and Grants

- Baseline: commit 7a9391a on `main`, which is v0.3.03.
- Every record was entered from the owner's CV and is checked at build time. The three YouTube recordings exist: one by the SETI Institute and two by the owner, titled "GAS Talk 2023" and "GAS Talk 2024". The bibcode of Patel et al. (2025) on K2-18b is the final one; the CV has the temporary one.
- All nine browser suites passed on Chromium 143.0.7499.4, and so did the postcard and scale suites. The HTTP suite, responsive, dialog and activity checks also passed with DejaVu Sans, the font of the hosted runner.
- The HTTP suite checks the three pages in both themes at 1440, 768, 390 and 320px: every entry, layout, targets, contrast, the group links and the menu. The three talk popups open with a stand-in player. Like the theme pages, these pages do not repeat the shared header, footer and dialog tests, which keeps the suite shorter; it passed again after that change.
- axe-core 4.14.1 found no violations on the three pages, the Research landing page and the talk popup, in both themes.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts: 169 Python tests with three optional skips.
- Not verified: the hosted run, playback of the talks on YouTube, a screen reader used by a person, real phones, and other browsers.

## v0.3.05 — Research acceptance check

- Baseline: commit e6a7762 on `main`, which is v0.3.04. The audit covered ten pages: the Research landing page, six themes, Students, Talks and Grants.
- Accessibility: axe-core 4.14.1 with the WCAG 2.2 A and AA rules and its best practices, at 1440 and 390px in both themes. Its only report was a constellation button that lay partly under the section menu at the scroll position of the check; a small scroll clears it.
- Zoom and text spacing: no overflow or cut text at 320, 640, 700, 900, 1000 and 1440px, also with the text spacing of WCAG 1.4.12.
- Reading order: one main heading per page, no skipped heading level, no repeated ID, and no two links with the same name and different targets.
- Links: every internal link has a target. The six linked repositories of the owner and two of co-authors answer on GitHub. DOI, arXiv and SciX addresses were not opened, because this environment blocks those sites.
- Speed, with a slow 4G connection and a processor slowed four times: the main text of every Research page appears in under two seconds. Layout shift on phones fell from as much as 0.47 to at most 0.06; 0.1 is the usual limit for a good page.
- Printing: seven pages, four of them on Research, print in black on white from the dark theme.
- New browser checks in the HTTP suite: menus have their final size while `site.js` is missing, and four pages print black on white, at all four sizes.
- All nine browser suites passed on Chromium 143.0.7499.4, and so did the postcard and scale suites. The HTTP, responsive, dialog and activity suites also passed with DejaVu Sans. Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts: 169 Python tests, none skipped.
- Not verified: the hosted run, playback on YouTube, a screen reader used by a person, real phones, printers, and other browsers.

## v0.3.00 — Research milestone

- Baseline: commit 99ac5ca on `main`, which is v0.3.05. The live site showed v0.3.05 on December 24, 2026, so its hosted checks passed.
- The milestone changes the version and documents. The generated site was compared file by file with v0.3.05: only the version number in the footer differs. The browser results of v0.3.05 therefore stand, and the nine suites were not repeated here; GitHub runs all nine for a milestone before it deploys. The HTTP suite passed on the Research landing page and six themes with the new version, at 1440 and 390px.
- The steps of the release workflow were tried locally: the version is recognized as a milestone, the release notes are taken from the changelog, and no tag v0.3.00 exists yet.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts, and on the full source archive with the media files added: 169 Python tests, none skipped.
- The repository was searched for email addresses, keys and tokens. It holds only SciX's public help address and made-up test addresses.
- Not verified: the hosted run and the published release.

## v0.3.06 — In the media

- Baseline: commit 6494785 on `main`, which is v0.3.00.
- The 21 entries come from the "Media Coverage" list and the Inverse interview in the owner's CV, with the CV's own links. The headlines of 19 were compared with their pages on December 24, 2026, and so were the dates, except on three pages that show none. The Kurzgesagt video had been confirmed for v0.3.03.23. The New Scientist page could not be opened from here.
- Differences from the CV: Sky & Telescope printed its article in April 2019, not May. The CV's NBC News entry links here to the Space.com original.
- Left out: Astrobiology Magazine, June 2016, because the magazine's site has been offline since 2021.
- Four articles cover a study with the owner as co-author and do not name them: Scientific American (2025 and 2022), Sky & Telescope (2019) and National Geographic (2014).
- All nine browser suites passed on Chromium 143.0.7499.4. The HTTP suite also passed at 1440 and 390px with DejaVu Sans, the font of the hosted runner.
- New checks in the HTTP suite, on the homepage and About, in both themes at 1440, 768, 390 and 320px: the homepage has the nine newest articles and About all 21, one card each; the buttons and arrow keys move by the cards in view and lead around the end; a scrolled track updates the count; and Tab reaches only the cards in view. The homepage link opens the full carousel. Without JavaScript the last card is still reachable.
- axe-core 4.14.1 found no violations on the homepage. On About it reports that "Academic background" skips a heading level; that is older than this release and belongs to the About page of v0.5.00. The text spacing of WCAG 1.4.12 cuts off nothing.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts: 171 Python tests, none skipped.
- Not verified: the hosted run, the links on a real phone, a screen reader used by a person, and other browsers.

## v0.4.01 — Clearer game cards

- Baseline: commit 876d1cb on `main`, which is v0.3.06.
- Topics, devices, controls, chapters and status come from the README, change history and design documents of the three game repositories, read on December 24, 2026: Research Run 0.7.12, The Lost Laboratory 0.4.24 and PhysicsQuest RPG 0.3.03. The games were built and opened from those repositories; their later chapters were not played through.
- The Lost Laboratory's download is its built page after compression, about 66 MB. It was not measured on the live site.
- All nine browser suites passed on Chromium 143.0.7499.4. The HTTP suite also passed at 1440 and 390px with DejaVu Sans, the font of the hosted runner.
- New checks in the HTTP suite, in both themes at 1440, 768, 390 and 320px: each card states topics, devices and status in order and a Play link to the game; each popup lists every part and control and says that the game is a separate website; and its two buttons share one style and are at least 44px high. The search assertions for Games went with the search box; Research and the Teaching Dashboard keep theirs.
- axe-core 4.14.1 found no violations on the Games page or in a game's popup at four sizes. The text spacing of WCAG 1.4.12 causes no sideways overflow.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts: 177 Python tests, none skipped.
- Not verified: the hosted run, the games on real phones, a screen reader used by a person, and other browsers.

## v0.4.02 — Game screenshots

- Baseline: commit c10289b on `main`, which is v0.4.01.
- Sixteen pictures from local builds of the three game repositories; scenes, versions and method are in PROJECT_ARTWORK.md. Each was looked at for answers, codes and clue text. The weights and signs that are visible are labels a player sees on entering the room.
- All nine browser suites passed on Chromium 143.0.7499.4. The HTTP suite also passed at 1440 and 390px with DejaVu Sans, the font of the hosted runner.
- New checks in the HTTP suite, in both themes at 1440, 768, 390 and 320px: no screenshot of a gallery is requested before its popup opens; every image loads and decodes; Previous, Next and the arrow keys go through all of them and around the end with the right caption; and the button labels stay on one line.
- axe-core 4.14.1 first reported that the row of pictures could scroll but not take keyboard focus. It now can, with a name, and no violations remain on the Games page or in a popup at four sizes.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts: 178 Python tests, none skipped.
- Not verified: the hosted run, swiping on a real phone, a screen reader used by a person, and other browsers.

## v0.4.02.01 — Game details for players

- Baseline: commit 0f0fccd on `main`, which is v0.4.02. The owner reviewed that version in a desktop browser and asked for this one.
- The text was rewritten from the same facts as v0.4.01, checked again against the three READMEs. "Keep paper and a calculator nearby" is advice of this site, not of the game.
- All nine browser suites passed on Chromium 143.0.7499.4. The HTTP suite also passed at 1440 and 390px with DejaVu Sans, the font of the hosted runner.
- New checks in the HTTP suite, in both themes: from 601px the popup is 92% of the window up to 1120px and its text is at least 18px; above 1000px the story stands beside the pictures and below that under them; and the story, facts, places, controls and tips are all present.
- The first repeat at 390px failed on the Students page, which this release does not change. The check pressed the next section link during the last pixels of the previous smooth scroll, and Chromium dropped the new jump. With a wider margin the loss was reproduced in 4 of 264 jumps, and in none of 243 when each scroll had ended. The check now also requires the scroll to have ended, which is stricter than before.
- axe-core 4.14.1 found no violations on the Games page or in a popup at four sizes.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts: 178 Python tests, none skipped.
- Not verified: the hosted run, real phones and tablets, a screen reader used by a person, and other browsers.

## v0.4.03 — Compact games page

- Baseline: commit aa9b7e2 on `main`, which is v0.4.02.01.
- The synopses come from the story bibles of The Lost Laboratory and PhysicsQuest RPG and from the README of Research Run, which has no story bible. Nothing after the opening scene is told.
- Event advice was checked in the code of PhysicsQuest RPG: "Reset saved progress" clears the run and its checkpoints, and "Offline ready" is the message the game shows.
- All nine browser suites passed on Chromium 143.0.7499.4. The HTTP suite also passed at 1440 and 390px with DejaVu Sans, the font of the hosted runner.
- Checks changed with the owner's request for compact tiles and a short Details popup: a tile holds one sentence and no facts and has a greatest height; the facts, now only in the popup, are checked there; the popup has no further sections. The checks of the removed lists went with the lists. New checks cover the event guide and that The Lost Laboratory is listed with PHYS 2425 only.
- axe-core 4.14.1 found no violations on the Games page or in the PHYS 2425 popup at four sizes.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts: 181 Python tests, none skipped.
- Not verified: the games themselves being played through, the hosted run, real phones and tablets, a screen reader used by a person, and other browsers.

## v0.4.04 — Games acceptance check

- Baseline: commit 0e63712 on `main`, which is v0.4.03. Checked: the Games page, its three Details popups, and the same popups on Teaching and the Teaching Dashboard.
- Links: Play and GitHub lead to the addresses in `data/projects.json`. The published pages of Research Run and PhysicsQuest RPG answered on December 25, 2026. The Lost Laboratory's page could not be read from here, probably because it is one very large file.
- Reading order: one main heading, no skipped level, and a description for every picture.
- Accessibility: axe-core 4.14.1 found no violations in the popups on all three pages, at 1440 and 390px in both themes. No overflow at nine window sizes from 320 to 1920px, also with the text spacing of WCAG 1.4.12.
- Speed: the page loads 243 KB. On a slow 4G connection with a processor slowed four times the first picture appears in 1.4 seconds, and nothing moves while it loads. The larger pictures, up to 491 KB for a game, are requested when a popup opens.
- Corrected: on a phone held sideways the picture in Details was taller than the popup; the event guide was split between two printed sheets; without JavaScript the Details buttons did nothing and are now hidden; the page description for search engines named a kind of game that does not exist.
- New checks in the HTTP suite cover the first three. All nine browser suites passed on Chromium 143.0.7499.4, and the HTTP suite also passed at 1440 and 390px with DejaVu Sans.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts: 181 Python tests, none skipped.
- Not verified: the hosted run, real phones, printers, a screen reader used by a person, and other browsers.

## v0.4.00 — Games milestone

- Baseline: commit 1fbd1d0 on `main`, which is v0.4.04.
- The milestone changes the version and documents. The generated site was compared file by file with v0.4.04: only the version number in the footer differs. The browser results of v0.4.04 therefore stand, and the nine suites were not repeated here; GitHub runs all nine for a milestone before it deploys. The HTTP suite passed on the Games page with the new version, at 1440 and 390px.
- The steps of the release workflow were tried locally: the version is recognized as a milestone, the release notes are taken from the changelog, and no tag v0.4.00 exists yet.
- Preflight passed on clean copies of `main` with these files, with and without the eight retired scripts, and on the full source archive with the media files added: 181 Python tests, none skipped.
- The repository was searched for email addresses, keys and tokens. It holds only SciX's public help address and a made-up test address.
- Not verified: the hosted run and the published release.

### v0.5.01 — The full paper list
- Every one of the 64 papers in the owner's CV was compared with public Crossref and OpenAlex records on December 25, 2026: journal, volume and first page. Four links were corrected. For Quarles et al. (2022, Milankovitch cycles) those records give no volume, so the CV's volume and page are used.
- Not verified: SciX pages could not be opened from the build environment, and the author lists of large collaborations come from the CV. v0.5.02 reads both from SciX.
- The Publications page passed at 1440, 768, 390 and 320 pixels in both themes: every paper once, newest first, all filters alone and together, a shared address, Back, no JavaScript and print. axe reported no problems.
- The page was repeated with DejaVu Sans, the font of the hosted runner.
- All nine browser suites passed. Preflight passed on clean copies of `main` with these files, with and without the retired files: 185 Python tests.

### v0.5.01.01 — Topics on the paper list
- Only topics changed, chosen by the owner on December 25, 2026. The Publications page passed again at all four sizes in both themes, and preflight passed on clean copies of `main` with these files, with and without the retired files: 186 Python tests. The other browser suites were not repeated locally.

### v0.5.01.02 — arXiv and Journal buttons
- 43 arXiv numbers were found on December 25, 2026 by searching arxiv.org for each title and comparing the result with the list. Two were posted under an earlier title: Welsh et al. (2015) as "KIC 9632895" and Kipping et al. (2025) as "A Reply to: Large Exomoons unlikely around Kepler-1625 b and Kepler-1708 b" (author list compared). v0.5.02 compares all of them with SciX.
- No arXiv version was found of the research note by Sanghi et al. (2025) or of the 2017 book, so they have none.

### v0.5.02 — SciX details and metrics
- The reading was tested against a local stand-in for SciX: all 66 works, the older saved file, refused tokens, busy servers, doubtful records, a published preprint, other author lists and new papers. No real SciX answer was available, so the first deployment is the first real test.
- Publications passed at 1440, 768, 390 and 320 CSS pixels in both themes, with the current saved file and with a simulated full reading, and again with the wider DejaVu Sans font. axe-core found no violations. All nine browser suites passed with the current saved file.
- Preflight passed on clean copies of `main` with these files, with and without the retired files.
- Not verified: the real author lists, counts and identifiers, which arrive with the first deployment.

### v0.5.03 — Three papers for each research topic
- The first deployment of v0.5.02 read all 66 works from SciX on December 25, 2026: 2,996 citations and an h-index of 22, the same h-index as in the owner's CV. K2-18b now has its final volume and page. Three stored author lists disagreed with SciX in their first names or order and were corrected from it.
- All nine browser suites passed with that file. Every topic was checked for its papers, reasons, order and one-line action bars at 1440, 768, 390 and 320 CSS pixels in both themes. axe-core found no violations in the section at 1440 (light) and 390 (dark).
- The build also works without any SciX file; a topic then shows two papers.
- Preflight passed on clean copies of `main` with these files, with and without the retired files.

### v0.5.04 — About and CV
- Positions, dates, service, reviewing and working groups were copied from the owner's CV and compared with it. Two names were corrected: "Physics Letters A" and "TESS Guest Investigator Program".
- axe-core found no violations on About or the CV at 1440 (light) and 390 (dark). The older fault of a skipped heading level on About is gone, and a unit test now guards the levels.
- A Letter PDF of the CV was made with Chromium and read page by page: dates stay beside their lines, no entry is split between pages, and no menu or button is printed.
- New checks cover both pages at 1440, 768, 390 and 320 CSS pixels in both themes, the completeness of the CV against every record, and the absence of email and office addresses.
- All nine browser suites passed. Preflight passed on clean copies of `main` with these files, with and without the retired files.

### v0.5.05 — Final check of Publications and About
- Baseline: commit a042087 on `main`, which is v0.5.04. Its published CV and Publications pages were read: version, counts and links are right. The Google Scholar profile belongs to the owner.
- Facts: titles, years, volumes and first pages of all 65 papers were compared with SciX. Two chapters lacked their volume and one title had another spelling; both are corrected.
- NASA ADS moved to SciX on November 16, 2026 and forwards its addresses. The library link and the source of the light header artwork now point to scixplorer.org. The address of the library follows the route in the source code of SciX (`adsabs/nectar`); SciX could not be opened from here, so the owner should click it once.
- axe-core found no violations on Publications, its citation popup, Research, About and the CV, at 1440 and 390 in both themes. Each page has one main heading, no skipped level and no repeated identifier.
- Nothing sticks out at nine widths from 320 to 1920. With the text spacing of WCAG 1.4.12 a heading and a button were too wide at 320; corrected.
- Keyboard: every stop has a visible outline and comes into view.
- Speed, on a slow 4G connection with a processor slowed four times: the first large text appears within 0.2 seconds when served locally, and the layout shift is at most 0.03. Publications loads 345 KB, the CV 194 KB and About 148 KB.
- Without JavaScript the contact buttons on Research, Students and About did nothing; they are now hidden.
- Not verified: a screen reader used by a person, real phones and printers, and browsers other than Chromium.
- All nine browser suites passed. The first run of the HTTP suite found that "Contact me" on About still showed without JavaScript; after the correction, which only affects pages without JavaScript, that suite passed at all four sizes and the other eight were not repeated.
- Preflight passed on clean copies of `main` with these files, with and without the retired files.

### v0.5.05.01 — A personal opening for the biography
- Baseline: commit 12c59ee on `main`, which is v0.5.05. The opening paragraph was written from the About page of the owner's old website, read on December 26, 2026. The end of the TESS working groups, 2021, comes from the owner.
- About and the CV passed at 1440, 768, 390 and 320 in both themes, and preflight passed on clean copies of `main` with these files, with and without the retired files. Only one paragraph and one date changed, so the other browser suites were not repeated.

### v0.5.05.02 — Google Scholar numbers
- Baseline: commit 12c59ee on `main`, which is v0.5.05; this package includes v0.5.05.01. The numbers, 4,074 citations and an h-index of 26, were read from the owner's public profile on December 25, 2026.
- Publications, About and the CV passed at 1440, 768, 390 and 320 in both themes. Preflight passed on clean copies of `main` with these files, with and without the retired files. The other browser suites were not repeated, because nothing they cover changed.

### v0.5.05.03 — Monthly Google Scholar numbers
- Baseline: commit 12c59ee on `main`, which is v0.5.05; this package includes v0.5.05.01 and v0.5.05.02.
- The reading was tested against a local stand-in with the form of SerpApi's documentation: the first reading, one a month, a missing, refused and unusable key, no searches left, outages, a redirect, and twelve doubtful answers. The key never appears in a message or file.
- The generated pages are the same as in v0.5.05.02 except for the version, so the browser checks of that version stand. Preflight passed on clean copies of `main` with these files, with and without the retired files.
- Not verified: a real answer. The first deployment with the key is the first real test; its run summary says what was read.

### v0.5.05.04 — A clearer note on the citation numbers
- Baseline: commit 28dadd3 on `main`, which is v0.5.05.03 with its first automatic update: SerpApi answered on December 26, 2026 with 4,074 citations and an h-index of 26, and the workflow saved them.
- Publications and the CV passed at 1440, 768, 390 and 320 in both themes. Preflight passed on clean copies of `main` with these files, with and without the retired files.

### v0.5.05.05 — On this page
- Baseline: commit ab9e3d0 on `main`, which is v0.5.05.04.
- Found by the new search check and fixed before release: hiding the link of a year started the same check again without end, which froze Publications during a search. The page now watches only its content, not the list of links.
- Corrected on phones: with enlarged letter spacing, the citation numbers were 5px too wide for a 320px screen. They may now wrap.
- All nine browser suites passed, at 1440, 768, 390 and 320 in both themes. The first 320px run stopped at a measurement taken while the page was still scrolling back from a closed popup; it is now taken in one step, and the whole 320px run passed. Teaching, Publications and About also passed with the wider font of the hosted runner. An axe check of Publications and About reported nothing.
- Not verified: a real tablet or phone, and a screen reader.

### v0.5.05.06 — Raised boxes on About and Publications
- Baseline: commit 724cfd3 on `main`, which is v0.5.05.05.
- About and Publications passed at 1440, 768, 390 and 320 in both themes, also with the wider font of the hosted runner. That font made the citation numbers wrap inside the box at 320px, so the box has 14px instead of 20px at its sides up to 480px. An axe check of both pages reported nothing.
- The section list check pressed Enter while the page was still scrolling the last link into view, and about one run in six failed at 320px. A person cannot be that quick. The check now waits for the page to rest, and passed 48 times in a row.
- The whole-site UI/UX audit is recorded at the start of v0.7.00. It has not begun.

## v0.5.00 — Publications and About milestone
- Baseline: commit 1ccafbb on `main`, which is v0.5.05.06. The deployed About page showed that version on December 26, 2026.
- The milestone changes the version, the documents and one browser check. The generated site was compared file by file with v0.5.05.06: only the version number in the footer differs.
- All nine browser suites ran on these files. Everything passed except the 320px HTTP run, which stopped in the section list check: the correction in v0.5.05.06 had made its timing failure rarer without removing it. Repeated under load, the old check failed 8 of 24 times. The check now brings the link into view at once before it presses Enter, and passed 100 of 100 times on Teaching, Publications and About. The complete 320px run then passed.
- The steps of the release workflow were tried locally: the version is recognized as a milestone, and the release notes are taken from the changelog. No tag v0.5.00 exists yet.
- Preflight passed on clean copies of `main` with these files, with and without the retired files, and on the full source archive with the media files added.
- The repository was searched for email addresses. It holds only SciX's public help address and made-up test addresses.
- Not verified: the hosted run and the published release.

### v0.6.01 — Contact form
- Baseline: commit 7e7bad0 on `main`, which is v0.5.00. The tag v0.5.00 exists.
- The form was tested against a stand-in that answers in Formspree's place, at 1440, 768, 390 and 320: an accepted message, an email address to correct, too many messages, a service problem, an inactive form, an error inside a successful answer, no connection, and a filled hidden field. The text stays after every failure, the referrer is the site's origin only, and the request holds the four fields. The answer format was taken from Formspree's own library, @formspree/core 4.0.0. The wait of 20 seconds without an answer was not tested.
- The changelog no longer names the owner, employers, places or biography; a new check keeps it so, and was seen to fail on the previous text. Its wording is the only change after the browser suites.
- All nine browser suites passed. About also passed with the wider font of the hosted runner. An axe check of the contact window reported nothing, in both themes at 1000 and 390 pixels.
- Not verified: a real message, how Formspree answers when the monthly limit is reached, and the owner's settings at Formspree.

### v0.6.02 — Visitor counts with permission
- Baseline: commit b6e52e2 on `main`, which is v0.6.01.
- The question was tried with a stand-in for Google and a made-up measurement ID, at 1440, 768, 390 and 320: no request before permission; one request to Google after it; the page address without query and fragment; the event for an opened paper; no search words; declining later, which expires the cookies; an answer in the privacy window and in another tab; focus; and a browser that sends Global Privacy Control.
- The browser suites ran on a copy with the made-up ID, so every page was tried with analytics ready. An axe check of the question reported nothing, in both themes at 1280, 768 and 390 pixels.
- Eight of the nine browser suites passed. The ninth, the responsive check, opened the hidden question's privacy button; it now uses the visible one and passed on its second run.
- Publications also ran with the wider font of the hosted runner. That showed Allow narrower than Decline; both now have one fixed width, and the question passed again at all four widths with both fonts. This width was changed after the suites.
- The owner's measurement ID was set after the suites; no check sent anything to Google.
- Not verified: visits arriving at Google Analytics, and the owner's Enhanced measurement setting.

### v0.6.02.01 — Visitor counts without a banner
- Baseline: commit a7909ee on `main`, which is v0.6.02.
- Analytics was tried with a stand-in for Google and a made-up measurement ID, at 1440, 768, 390 and 320: counting by default; the regional rule for 32 countries; the page address without query and fragment; the event for an opened paper; no search words; turning it off, which reaches other tabs and expires the cookies; turning it on again; and no request with Global Privacy Control, Do Not Track or blocked storage.
- All nine browser suites passed. An axe check of the privacy window reported nothing.
- Google's documentation was read for the regional defaults. How Google decides a visitor's region is its own matter and was not tested.
- Not verified: visits arriving at Google Analytics, and the owner's Enhanced measurement setting.

### v0.6.03 — Final check of contact and analytics
- The live site showed v0.6.02.01, and `main` matched the prepared files.
- The owner sent real messages from a phone and a computer, replied to one, and saw a visit under Realtime. All three worked.
- When Formspree does not answer, the form stops after 20 seconds, says that no confirmation arrived and keeps the message. This was tried with a stand-in that never answers.

## v0.6.00 — Contact and analytics milestone
- Baseline: commit f2daab3 on `main`, which is v0.6.02.01.
- The milestone changes the version and the documents. The generated site was compared file by file with the one that passed all nine browser suites: only the version number in the footer and the made-up measurement ID of the test copy differ. The suites were not repeated.
- The version is recognized as a milestone, and the release notes are taken from the changelog.
- Preflight passed on clean copies of `main` with these files, with and without the retired files, and on the full source archive with the media files added.
- Not verified: the hosted run and the published release.

### v0.7.01 — One look
- Baseline: commit 0401163 on `main`, which is v0.6.00.
- A new check measures title sizes, the smallest text and the fill of main buttons on every page, in both themes at 1440, 768, 390 and 320. It fails on the pages of v0.6.00.
- Not verified: real phones, a screen reader, and browsers other than Chromium.
- All nine browser suites passed. Two checks needed a correction on the way: one read a button's color while the pointer rested on it, and one still expected arXiv as the first button. Both parts were run again. Home, Teaching, the dashboard and Publications also passed with the wider font of the hosted runner.

### v0.7.02 — Shorter paths
- Baseline: commit 6d2b993 on `main`, which is v0.7.01.
- New checks compare the target of every paper title on Publications, the theme pages and the CV with the paper's own arXiv identifier or DOI. Others cover the links in the hero of Home, the place and shape of the portrait on About, and the groups of the footer.
- All nine browser suites passed. axe found nothing on ten pages, light at 1440 and dark at 390. Home, About, the CV, Publications and Students also passed with the wider font of the hosted runner.
- The links were checked against the records, not opened one by one.
- The hosted run of v0.7.01 stopped in the activity suite at 320px, so v0.7.01 was not deployed. The pointer rested on a button after an earlier click, and the check read that button's hover color as a different style. The page was correct. `verify_action_bar` now moves the pointer away first and compares the same properties as before. With the pointer placed on a button, the old check fails and the new one passes.
- Not verified: real phones, a screen reader, and browsers other than Chromium.

### v0.7.02.01 — Plain paper titles
- Baseline: commit 6ce7fd5 on `main`, which is v0.7.02.
- `verify_plain_titles` checks on every page, in both themes at 1440, 768, 390 and 320, that a title beside its own buttons holds no link, has no underline and has the color of the text. The titles on the CV and on Students are still compared with the paper's arXiv identifier or DOI.
- All nine browser suites passed.
- Not verified: real phones, a screen reader, and browsers other than Chromium.

### v0.7.02.02 — Smaller project tiles
- Baseline: commit 6ce7fd5 on `main`, which is v0.7.02. The package contains v0.7.02.01.
- `verify_project_tiles` measures every project tile at 1440, 768, 390 and 320: a square cover that loads, the title beside it, a greatest height (330px, or 380px on phones, where the longest text needs 363px at 320 in the wide font of the hosted runner), and a credit that opens over the whole tile. The three tiles under Research opportunities open their page wherever they are pressed.
- Page heights before and after: Teaching Dashboard 3754 to 2425px at 1440 and 7712 to 4628px at 390; Research 6477 to 5973px at 1440 and 11774 to 10324px at 390.
- All nine browser suites passed. The Dashboard and Research also passed with the wider font of the hosted runner. axe found nothing on ten pages, light at 1440 and dark at 390.
- Not verified: real phones, a screen reader, and browsers other than Chromium.

### v0.7.02.03 — Logos and pictures on project tiles
- Baseline: commit be8d464 on `main`, which is v0.7.02.02.
- New unit checks: no page explains what a picture is not or what is unknown about it, no credit is empty, and exactly the five project covers that need a credit have one. `verify_project_tiles` now opens the credit of the first tile that has one, and `verify_artwork_states` runs on every tile instead of the first only.
- The logos were taken from the `_config.yml` of each book on December 26, 2026. The sources of the NASA, ESA and ESO pictures were read on their own pages. The owner gave the credit of the Astrobiology logo.
- All nine browser suites passed. The credit of the Astrobiology cover was added after that run, and the Dashboard then passed again at all four widths. The Dashboard and Research also passed with the wider font of the hosted runner. axe found nothing on ten pages, light at 1440 and dark at 390.
- Not verified: real phones, a screen reader, and browsers other than Chromium.

### v0.7.03 — Shorter pages on phones
- Baseline: commit 17e7896 on `main`, which is v0.7.02.03. The owner had also deleted the unused drawings.
- Page heights before and after at 390px: Teaching 7407 to 3773px, Research 10324 to 7816px, Publications 17736 to 17524px, and every other page about 100px less. The header fell from 171 to 69px. On Publications the search box starts at 773px, inside the first window of 844px.
- New checks open and close the menu by keyboard and pointer, compare the closed sections with the width of the window, follow links into closed sections, widen the window, print, and load the page without JavaScript. The search is checked to find and hide the book.
- `unk_browser.py` now uses reduced motion, as the other suites do, because opening a section by keyboard scrolls the page while it is measured.
- All browser suites passed. At 320px the first run failed on Publications: the last link of "On this page" was cut by a sixth of a pixel when the keyboard reached it. Links there now keep a small margin when scrolled into view. The whole 320px suite then passed, and Publications, Teaching and About again at other sizes. Teaching, Publications, Research, About and Games also passed on phones with the wider font of the hosted runner, and Teaching and Publications on tablets. axe found nothing on ten pages, light at 1440 and dark at 390.
- Not verified: real phones, a screen reader, and browsers other than Chromium.

### v0.7.03.01 — Faster checks on GitHub
- Baseline: commit 17e7896 on `main`, which is v0.7.02.03. The package contains v0.7.03. No page changed.
- The split run passed all 34 tasks. Its 141 different PASS lines are the same as those of the unsplit suites of v0.7.03, so no check was lost.
- Unit tests prove that every task of a plan goes to exactly one computer, that an invalid plan stops a job, and that deployment waits for every browser job. actionlint found nothing in the workflow.
- One of the four shares was run from a packed copy of the built site, unpacked beside the source as in the workflow. All 8 tasks passed in 122 s; all 34 tasks on one computer took 430 s here.
- Hosted run of v0.7.01, for comparison: 39 s of preparation and 364 s of browser checks. The hosted time of this version is not measured yet. Each browser job also prepares its own browser.
- Not verified: the workflow itself on GitHub, including the exchange of the built site between jobs.

### v0.7.04 — Icon, link previews and a page for missing addresses
- Baseline: commit 7a26ed9 on `main`, which is v0.7.03.01. That version is live: its number stands in the footer of the published page.
- `tests/test_addresses.py` compares the canonical address and the preview of every page with the site map, checks the size of the preview picture and the icons, and builds the site a second time for its own domain, open to search engines.
- `check_missing_page` opens two addresses that do not exist, one of them three levels deep, from a server that answers like GitHub Pages. It runs the checks of every other page there, in both themes at 1440, 768, 390 and 320, and follows the links back. It also passed with the site at the root of its own domain, in the wider font of the hosted runner.
- All 34 browser tasks passed. axe found nothing on the new page, Home and the CV, light at 1440 and dark at 390.
- Not verified: how each messaging or social service draws the preview, the icon in browsers other than Chromium, the answer of GitHub Pages itself to a missing address, real phones, and a screen reader.

### v0.7.05 — The site's own domain
- Baseline: commit ed15778 on `main`, which is v0.7.04 and is live.
- The browser checks served the site from the root of its address, as on its own domain. 30 of 34 tasks passed at once. The other four, `responsive_injected.py` at each width, still expected every page to be hidden from search engines. The check now follows `data/site.json`: no such tag when the site is searchable, exactly one when it is not. All four then passed.
- The instructions of GitHub, Squarespace and Formspree were read on December 27, 2026.
- Not verified: the domain itself, its certificate, the forwarding from the GitHub address, message delivery under the new domain, and Google's listing. They can be checked only after the settings change.

## v0.7.00 — Audit and domain milestone
- Baseline: commit f1a4662 on `main`, which is v0.7.05 and is live at the new address.
- The milestone changes the version and the documents. The generated site was compared file by file with the one that passed all browser checks: only the version number in the footer and the made-up measurement ID of the test copy differ. The browser checks were not repeated.
- The version is recognized as a milestone, and the release notes are taken from the changelog.
- Preflight passed on clean copies of `main` with these files, with and without the retired files.
- The new address was read from outside on December 28, 2026; AUDIT_ACCEPTANCE.md lists what was seen.
- Not verified: the hosted run, the published release, and what only the owner can see in the settings of GitHub, Formspree and Google.

### v0.8.01 — Links and browsers
- Baseline: commit 95ab4bd on `main`, which is v0.7.00 and is live.
- `scripts/check_links.py` opened 199 addresses on December 28, 2026: 176 answered and none was broken. The other 23 refuse automatic visits or could not be reached from here. Most of these pages were seen to exist in another way.
- `http_browser.py` ran in Firefox 144.0.2 and in WebKit 26.0, each in the five parts that the hosted checks use, and Firefox also on Research at 1440 light. Before the last corrections the parts found two faults of the site, both corrected: the gallery of a second game kept the position of the first in Firefox, and the paper search moved when the list became short. After them all parts passed.
- Four checks had measured Chromium instead of the page and were made exact for all browsers: sizes are rounded to a thousandth of a pixel, `blob:` addresses of the site count as its own, the background repeat may be written once or twice, and text shown only on paper is asked for from the page itself. No requirement changed.
- All 34 Chromium tasks passed. axe found nothing on Home, Publications and About, light at 1440 and dark at 390.
- `tests/test_labels.py` compares the labels for search engines with the pages and the data, and finds no email address or telephone number in them.
- Preflight passed on clean copies of `main` with these files, with and without the retired files.
- Not verified: the hosted run with six computers, the X and LinkedIn pages, the New Scientist article, Safari itself on a Mac or a phone, and how Google reads the labels.

### v0.8.02 — Research topics in plain words
- Baseline: commit 6c49353 on `main`, which is v0.8.01 and is live, so its hosted checks passed on six computers, Firefox and WebKit included. The owner opened the X, LinkedIn and New Scientist links and all three work.
- All 34 Chromium tasks passed, on a copy without the retired drawings. Research also passed in Firefox at 390 dark and in WebKit at 1440 light. The checks now compare the description and the keywords of every topic page with the data.
- Preflight passed on clean copies of `main` with these files, with and without the retired files.
- Not verified: the hosted run, and how Google reads the keywords.

### v0.8.03 — Bands on long pages
- Baseline: commit 775fb8f on `main`, which is v0.8.02 and is live, with the retired files deleted.
- `verify_bands` runs on every page in both themes and at every size: which sections have the tint, its color, that no two of them touch, that tiles do not blend into it, that the last one ends at the footer, and the contrast of the titles and texts that stand on it. `verify_readable` now knows the tint as a background. The lowest contrast found by hand was 5.45:1 in the dark theme and 4.79:1 in the light one, there on a card.
- 33 of 34 Chromium tasks passed at once. `unk_browser.py` still expected the former color of the tiles; it now expects the color of the page, as approved, and passed.
- Firefox and WebKit passed all ten parts of the hosted checks. In an earlier run WebKit lost one click on the constellation: the page was still moving after the test had scrolled it. These clicks now go without the animation; a loop of 48 such clicks with the animation on found no fault in the page.
- Preflight passed on a clean copy of `main` with these files.
- Not verified: the hosted run, Safari itself, and real phones.

### v0.8.04 — Shorter ways to books, sections and stories
- Baseline: commit f77a3c7 on `main`, which is v0.8.03 and is live.
- New checks: the four textbook buttons, their names, fill and contrast, and that the rest of a tile still opens the details; the section named by the menu button after a choice, with its height; the filter for papers with a story against the data. `tests/test_teaching_portfolio.py` allows the button only for a course with a book of its own.
- 30 of 34 Chromium tasks and 9 of 10 parts in Firefox and WebKit passed at once. The other five stopped in the new check of the textbook buttons, which measured tiles that were partly outside the window or under the menu button. It now brings the tile to the middle of the window first, and all five passed. Nothing on the site changed in between.
- "University of Nebraska at Kearney" is shortened with "…" on the menu button at 320px, and fits from 390px.
- Preflight passed on a clean copy of `main` with these files.
- Not verified: the hosted run, Safari itself, and real phones.

### v0.8.04.01 — A steadier check of the textbook buttons
- Baseline: commit 023128e on `main`, which is v0.8.04. Its hosted run stopped in one of 44 tasks, Teaching at 1440 light in Chromium, so v0.8.03 stayed live.
- Cause: the new check of the textbook buttons read their color while the pointer still rested where an earlier check had left it. Measured here, that place was an eighth of a pixel inside the edge of the second button, so a small difference in layout decides whether the button shows its hover color. With the pointer moved fully onto the button, the old check failed here in the same line, and the corrected one passed.
- Correction: the pointer leaves the page before the colors are read. The required color did not change, and neither did the pages.
- That task had passed locally only with the first form of the check, and was not repeated after the check changed.
- With the correction all 12 tasks that open Teaching passed: Chromium at every size and theme, Firefox and WebKit at the sizes of the hosted checks. The other 32 tasks passed in the hosted run of v0.8.04 and were not repeated.
- Preflight passed on a clean copy of `main` with these files.
- Not verified: the hosted run of this version.
