# Instant-first development workflow

## Scope and approval
- Default to Instant. Deliver each planned roadmap version as one complete, verified release (owner decision, December 23, 2026). Do not divide it into nested subreleases unless the owner asks.
- Implement only the requested release. If additional capabilities are needed, ask for explicit permission before initiating any agentic handoff. Do not interpret approval of a release as approval of a handoff.
- Preserve prior changes and verify the baseline before editing. Record blockers and unverified checks; never report them as passed.

## Versioning and delivery
- Use X.Y.ZZ for consolidated releases and X.Y.ZZ.NN for in-progress subreleases. VERSION records the actual current source state, including the subrelease suffix until consolidation.
- Keep CHANGELOG.md concise: reverse chronological parent releases with descriptive titles and three to six short bullets when complete. The newest heading must match VERSION exactly, including the subrelease suffix. Update that same cumulative heading on each subrelease and mark it as in development; at consolidation remove the suffix and development marker. Record detailed subrelease history in the development narrative and tests in verification. Use the completed changelog entry for release notes. Keep README user-facing.
- Deliver changed-files ZIPs for incremental work, with paths relative to the repository root and explicit baseline/overlay instructions. Do not package generated build output, caches or secrets.
- Keep CHANGELOG.md impersonal, because GitHub publishes it as release notes (owner decision, December 26, 2026). Leave out the owner's name, employers, places, biography, contact details, private sources and the names of students and coauthors. Describe what changed on the site. `tests/test_release_notes.py` checks names, employers and addresses.
- At consolidation, verify the complete release, remove the subrelease suffix, and provide the cumulative changed-files ZIP relative to the preceding consolidated release.
- At accepted X.Y.00 milestones, audit the repository, obtain owner acceptance, and provide full source and changed-files ZIPs. The release workflow must reject subrelease versions and only publish the accepted matching milestone.
- Every successful main-branch push deploys the development preview; official tags and releases require explicit milestone approval. Never change production DNS without approval.

## Verification gates
Run the static build, Python regression tests and JavaScript syntax check for each release. Add focused checks for the changed scope. Visual or interaction changes require browser checks on desktop, tablet and mobile before acceptance. Record unavailable checks as pending. Review privacy, asset rights, public repository status and legacy routes at milestones.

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


### v0.3.03.13.01 — Preflight candidate

Reconstructed .12.05 from archived incremental updates; hosted baseline run 138423470651 accepted. Run `python scripts/preflight.py` for static build, required media integrity, JS syntax and unit tests without installing browser dependencies. Add `--page research/` for real HTTP checks of the landing and all six theme routes at 320, 390, 768 and 1440 pixels in both themes. Add `--full` for the existing nine-suite two-worker gate. Focused checks are not comprehensive acceptance. No production workflow or site appearance changes. Chromium executable unavailable locally; hosted browser acceptance pending. .13.02 will introduce isolated branch/PR validation; .13.03 requires hosted evidence before .14 UI redesign. Portraits will occupy a stable right rail, duplicate theme navigation will be removed while retaining accessible alternatives, and contextual overlays must preserve focus and scroll.

### v0.3.03.13.02 — Candidate validation (implemented; hosted acceptance pending)

Install this workflow on the development branch first. In GitHub, create `development` from the accepted main commit, switch to it before uploading the cumulative patch, and open a PR targeting main. The `Candidate validation` workflow runs on development pushes and PRs targeting main, with no path filters. PR checkout verifies the synthetic merge SHA; push checkout verifies the pushed SHA. It cannot deploy Pages, publish releases or access live synchronization secrets. Full runs use the shared static preflight and all nine suites with two workers. Manual scope selection supports focused checks; the browser validation job may pass but the separate full verification job deliberately fails for focused runs, preventing a focused run from satisfying the required promotion check. Manual dispatch becomes available when the workflow exists on the default branch; before then use automatic development pushes/PRs. Superseded candidate runs cancel independently of Pages.

After a successful PR run, configure Settings > Rules > Rulesets (or Settings > Branches > Add branch protection rule), target `main`, require a pull request and required status checks, select the observed `Candidate full verification` check from GitHub Actions, and require branches to be up to date before merging. Do not require the focused browser job alone. Disable bypass where supported and appropriate; retain owner review and applicable visual acceptance. If the check is not yet listed, run the PR workflow first. If protection is unavailable, manually verify the latest PR merge SHA, all nine suite exit codes, and full gate success before merging; do not use stale push results. The existing main Pages gate still runs independently after merge; existing release and sync workflows remain unchanged. No settings were changed by this patch. Do not enable a merge queue without adding and verifying merge_group support.

For .13.03, collect successful full development and PR logs, verify a deliberately failing disposable candidate cannot satisfy the promotion check or deploy, verify focused dispatch cannot satisfy the full gate, and compare timings with hosted run 138423470651. Do not merge a deliberately failing candidate. Verify branch protection and owner acceptance before beginning .14 UI changes. The initial PR is the bootstrap verification; do not assume branch protection is active until configured by the owner.

## v0.3.03.13.03 — conditional hosted acceptance
Owner approved conditional acceptance. Runs 138423470651 and 138761136655: nine suites each, two workers; browser gate 274.90 vs 280.28 s (+1.96%), cumulative 548.05 vs 559.47 s. Candidate exact-source and comprehensive promotion passed; no candidate deployment. Actual focused rejection, intentional failure isolation, PR validation and branch protection evidence remain mandatory before main promotion. No workflow changes authorized.

## Design-first pre-packaging gate (.14.05)
Supersedes any requirement to run every local browser suite for every small patch. Consult DESIGN_PRINCIPLES.md and relevant component standards before editing; reconcile approved changes with dependent assertions. Run static build, unit tests, JS syntax and applicable design checks before packaging; .14.06 integrates the automated design gate. Run targeted browser checks for rendered or interaction changes where supported; comprehensive local runs when warranted. Report unavailable checks and withhold packages for known unresolved failures. Hosted nine-suite real HTTP verification, exact SHA and promotion gates remain unchanged.

### v0.3.03.14.06
Run `python scripts/preflight.py` before packaging: the build is followed by `tests/check_design.py` against generated HTML and source CSS, then unit tests. A nonzero design result blocks preflight. No browser dependency is needed. Targeted browser checks remain necessary for affected rendered behavior; all nine hosted suites remain mandatory.


### v0.3.03.14.07
Preflight design compliance mandatory; targeted browser checks when affected. Retain genuine HTTP and all nine hosted suites with two workers.


### v0.3.03.14.08 — Shared layout and asset consistency
Research uses the existing `.wrap` container (1160px maximum, existing responsive gutters); no independent Research width override. Landing uses one grid column without sidebar. Tile links inherit heading typography. Generated local CSS/JS URLs include full SHA-256 content fingerprints, checked against built bytes before packaging. Static negative tests reject width, grid and title overrides. Targeted Chromium Research checks passed 8/8 at 1440, 768, 390 and 320px in both themes, including header alignment, allocated width and heading hierarchy. Static preflight passed 113 tests. Hosted HTTP and author visual acceptance remain pending; no deployment or consolidation performed.

### v0.3.03.14.10 — Regression reliability

To match the hosted browser when Playwright's download is blocked, use the same Chromium version from Google's Chrome for Testing archive and set `CHROMIUM_PATH`. Playwright 1.57.0 uses 143.0.7499.4:

`https://storage.googleapis.com/chrome-for-testing-public/143.0.7499.4/linux64/chrome-headless-shell-linux64.zip`

The HTTP suite prints the Chromium version. A pass on a different version is weaker evidence: the .14.08 failure did not appear in Chromium 159. After changing image checks, also run `python tests/image_diagnostics_browser.py`. It is a focused check, not a tenth hosted suite. Failed HTTP checks now add an `-images.json` file beside the screenshot and trace.

### v0.3.03.14.11 — Single-branch release checks

The owner retired the `development` branch on December 23, 2026. This section supersedes every earlier instruction to upload there first.

1. Run `python scripts/preflight.py` and applicable browser checks before packaging.
2. Upload the changed files to `main` in one commit.
3. `Verify and deploy website` runs syntax, media, build, design, asset and Python checks, then the browser suites. Deployment needs that job to succeed, so a failed run leaves the last published site in place. The failed commit does remain on `main`; correct it with the next upload.

Changes to shared code, tests or workflows still run all nine suites with two workers. `Candidate validation` remains for pull requests to `main` and for manual runs, including a single-page check. Neither is required for an ordinary upload. The .13.03 evidence for pull requests and branch protection applies only if that route is used again.

After installing this version, delete the branch on GitHub under Branches. All its commits are already in `main`. First remove any branch rule that names it.

### v0.3.03.14.12 — Faster browser checks

The owner approved four workers in place of two on December 23, 2026. This supersedes earlier two-worker instructions, including the one in .14.11. `ci_browser.py` runs the HTTP suite as four processes, one per screen size, and starts the longest suites first. The nine suites and their assertions are unchanged. Any failed process still fails the gate.

Use `python tests/ci_browser.py --full --workers 1` when checking whether a failure depends on machine load. Manual historical release verification in `release.yml` remains sequential.

### v0.7.03.01 — Checks on several computers

The owner approved this on December 26, 2026. It supersedes the single runner of .14.12.

- The `build` job runs the static checks, builds the site once, stores it as the Pages artifact, and plans the browser checks: `ci_browser.py --computers 4` selects the suites, splits the long ones and gives each task to exactly one computer.
- Up to four `browser` jobs unpack that artifact, so they check the very files that deploy, and run their share with four workers each. All of them finish even when one fails, so one run shows every problem.
- `deploy` needs the build and every browser job. A failure anywhere stops it.
- A screen size is one process for the responsive and footer suites. The HTTP suite has five per screen size: Research and the other pages in each theme, and the journeys.
- `SECONDS` in `ci_browser.py` orders and distributes the work. After a large change, take new values from the job summaries. A wrong value costs time, never coverage; `test_workflow_integrity.py` proves that no task is lost or doubled.
- `python tests/ci_browser.py --full --workers 4` still runs everything on one computer, and `release.yml` and `validate.yml` still do.

### v0.8.01 — Firefox and WebKit

- `ci_browser.py --computers 4` adds one computer for Firefox and one for WebKit to the plan, unless the change only needs the routine checks. Each installs only its own browser.
- They run `http_browser.py --engine firefox|webkit`: the other pages at 1440 light and 390 dark, Research at 390 dark, and the journeys at both widths. The injected suites and the remaining sizes stay with Chromium.
- Here, `python tests/ci_browser.py --engine firefox` runs the same share. `--full` without `--engine` is Chromium only.
- `links.yml` is separate from `pages.yml`: it runs on the first of each month or by hand, reads only, and fails when a link is broken.

## Release cadence (from v0.3.03.15)

Supersedes earlier nested-subrelease instructions. Each planned version, such as v0.3.03.15, is built, checked, documented and packaged once. Its ZIP contains the files changed since the previous planned version. If hosted checks or owner review find a problem, correct it under a five-component version such as v0.3.03.15.01, so two different uploads never share a version. Planned versions keep the development marker until v0.3.03 consolidates. Milestone rules are unchanged.
