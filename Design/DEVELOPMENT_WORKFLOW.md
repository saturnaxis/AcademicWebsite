# Instant-first development workflow

## Scope and approval
- Default to Instant. Divide each release into at least four small, independently verifiable subreleases; subdivide further when needed.
- Implement only the requested subrelease. If additional capabilities are needed, ask for explicit permission before initiating any agentic handoff. Do not interpret approval of a release as approval of a handoff.
- Preserve prior changes and verify the baseline before editing. Record blockers and unverified checks; never report them as passed.

## Versioning and delivery
- Use X.Y.ZZ for consolidated releases and X.Y.ZZ.NN for in-progress subreleases. VERSION records the actual current source state, including the subrelease suffix until consolidation.
- Keep CHANGELOG.md concise: reverse chronological parent releases with descriptive titles and three to six short bullets when complete. The newest heading must match VERSION exactly, including the subrelease suffix. Update that same cumulative heading on each subrelease and mark it as in development; at consolidation remove the suffix and development marker. Record detailed subrelease history in the development narrative and tests in verification. Use the completed changelog entry for release notes. Keep README user-facing.
- Deliver changed-files ZIPs for incremental work, with paths relative to the repository root and explicit baseline/overlay instructions. Do not package generated build output, caches or secrets.
- At consolidation, verify the complete release, remove the subrelease suffix, and provide the cumulative changed-files ZIP relative to the preceding consolidated release.
- At accepted X.Y.00 milestones, audit the repository, obtain owner acceptance, and provide full source and changed-files ZIPs. The release workflow must reject subrelease versions and only publish the accepted matching milestone.
- Every successful main-branch push deploys the development preview; official tags and releases require explicit milestone approval. Never change production DNS without approval.

## Verification gates
Run the static build, Python regression tests and JavaScript syntax check for each subrelease. Add focused checks for the changed scope. Visual or interaction changes require browser checks on desktop, tablet and mobile before acceptance. Record unavailable checks as pending. Review privacy, asset rights, public repository status and legacy routes at milestones.

A successful push to main automatically publishes a completed X.Y.00 milestone after deployment; owner approval to advance VERSION is the release approval. Minor releases and subreleases deploy only. Manual recovery accepts the exact historical commit SHA and matching milestone VERSION. Verification uses read-only permissions; publication alone receives contents write. The exact verified commit is archived, existing tags are rejected, and only the matching completed changelog section is published. Main-branch deployment is independent of release publication.


Browser gates run before Pages upload and milestone publication. Install with `python -m pip install -r requirements-browser.txt` and `python -m playwright install chromium` (Linux CI uses `--with-deps`). Optional CHROMIUM_PATH selects an installed browser. Run responsive_injected.py, dialog_injected.py and privacy_browser.py from tests/ after building.

CI browser jobs use Ubuntu 24.04 with Playwright 1.57.0. Review runner and browser compatibility together before changing either pin. Dialog checks wait for dismissal and restored focus; do not bypass failures.

### Recover a missed milestone
On main, locate the exact accepted commit using `git log --all -- VERSION` and confirm `git show SHA:VERSION` and its completed CHANGELOG entry. In Actions, run Publish accepted milestone with version `0.1.00` and the full 40-character commit SHA. The workflow checks ancestry, version, notes and all eight browser gates on that historical source, then archives and tags that SHA, not current main. Existing matching releases are skipped; conflicting or orphan tags require manual investigation. Recovery does not deploy Pages.


Before beginning the next milestone, confirm the accepted milestone commit on main has successfully deployed and its official GitHub release, matching tag and source archive exist. Do not advance to the next milestone subrelease until confirmed.

## v0.2.00.08 — Persistent media
Manually managed media under assets/media/ is deployed but excluded from custom source and patch archives. See Design/MEDIA.md for installation, checksums and privacy review. Hosted milestone confirmation remains mandatory.


## v0.2.00.08.01 — Canonical baseline synchronization
Before issuing an incremental patch, obtain the exact canonical GitHub commit or an owner-supplied checkout and verify its SHA and VERSION. Compare the entire tracked source inventory, apply the patch to a clean copy of that baseline, and run the unchanged regression gates. If canonical access is unavailable, explicitly mark the comparison unverified; do not claim hosted parity. Synchronize dependent data, validators, renderers and tests atomically. Preserve manually managed media and exclude payloads from custom packages. The failed commit a4bae18f36c045326983de88ccdffc2ee54714f0 could not be downloaded in this environment. The supplied logs show 25 shared reference-validation errors; exact hosted IDs are not known.

### CI tiers (v0.2.00.09.02)
Pages builds once for the deployment and generated-site assertions. Isolated build tests still generate their own fixtures. `tests/ci_browser.py` selects routine, content-targeted or comprehensive coverage from the complete push diff; missing history selects comprehensive. Run the Pages workflow manually with `full` enabled (default) for all nine suites. Accepted X.Y.00 versions always run all nine and validate release notes before deployment. The automatic release call reuses that successful verification for the same SHA; standalone manual release runs retain independent full verification. Pip cache is enabled; Chromium binary caching is deferred pending hosted measurements because OS dependencies still need installation. Active deployment/release cancellation remains disabled to avoid interrupting publication. No timing savings are asserted until hosted measurements exist.

Completed minor releases (X.Y.ZZ, ZZ=01–99) may occur before or after acceptance of the X.Y.00 milestone. Four-component X.Y.ZZ.SS versions are reserved for in-progress development subreleases; five-component X.Y.ZZ.SS.NN versions are permitted only for explicitly planned nested development subreleases. Historical identifiers remain unchanged. Only explicitly accepted X.Y.00 versions publish official releases. VERSION, newest CHANGELOG heading and package version must agree. After owner acceptance of Teaching on December 21, 2026, begin Research planning only after hosted milestone publication is confirmed.


### Browser performance (v0.2.00.12)
Run selected independent browser suites with two isolated processes sharing the existing static build and installed dependencies. Preserve all tier selections and fail deployment if any suite fails. Report per-suite elapsed times and total wall time in the Actions summary; use `python tests/ci_browser.py --full --workers 1` for sequential comparison. Retain historical manual release verification unchanged. Do not remove overlapping navigation, theme or dialog assertions until equivalent coverage is demonstrated. Matrix jobs may increase runner usage and repeat setup; benchmark before adopting them. Hosted verification measured 312 s sequential versus 161.91 s with two workers (48.1% reduction).

### Proposed pre-deployment validation architecture (v0.3.03.13; not implemented)
Maintain one canonical source baseline. Upload cumulative or incremental changes to a development branch (e.g. development/research), not main. Use a non-deploying PR/branch workflow with contents:read, no Pages write, release permissions, live sync secrets or credentials. Reuse the Ubuntu 24.04, Python, pinned browser dependencies and exact static build/test commands from Pages; share verification implementation, not a divergent subset. Test the smallest viewport and changed feature first, then the affected suites; make failures stop promotion. Run dependency-free units before installing Playwright. For unknown/shared changes use all nine browser suites. Retain two-worker scheduling, strict gates and bounded diagnostic artifacts with viewport, theme, state, actual DOM and screenshots/traces. Cancel superseded branch validation safely; do not cancel active production deployment or release. Test the exact candidate commit/merge result, record SHA, VERSION, coverage and results, and prevent stale checks from authorizing promotion. PR branch protection/required checks should be enabled if the repository supports them; manual promotion otherwise requires the same evidence. Before merging, require all nine suites to pass, preserve required media and privacy checks, and complete applicable visual review. On main, retain current fail-closed Pages verification, automatic deployment only after success and milestone-only official release plus owner confirmation; do not bypass the main gate based on stale branch artifacts. Manual full verification remains available. No SciX or figure promotion changes.

Implementation sequence: .13.01 shared preflight/test contracts and smallest-first focused execution; .13.02 isolated validation branch/PR job and exact-SHA promotion safeguards; .13.03 demonstrate failure isolation, successful comprehensive run, and owner acceptance of workflow before recommending minor consolidation. Benchmark actual runner time before considering caching or changing suite coverage. Owner approval needed for workflow/branch-protection configuration and any production promotion. This .12.05 records the proposal only.
