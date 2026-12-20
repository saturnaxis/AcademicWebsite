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
