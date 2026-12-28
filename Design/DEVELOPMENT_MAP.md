# Development map

## v0.0.01 — initial prototype
Baseline first release: data-driven dashboard, profile, research summary, publication links, contact preview, deployment workflow.

## v0.0.02 — multipage architecture (implemented)
Six pages, shared navigation and dialogs, original verification-only pushes and milestone release workflow (superseded by v0.0.04).

## v0.0.03 — visual identity and project presentation
- Review homepage hierarchy with owner; improve project tile visual treatments using project-specific approved covers/screenshots.
- Confirm each project's public title, intended audience, release/development status and featured ordering.

## v0.0.04 — architecture corrections
Continuous deployment on successful main builds, automatic accepted milestone publishing, privacy safeguards, curated inventory validation and CI browser gates. External acceptance pending.

## v0.1.00 — architecture accepted
Owner accepted the architecture after the v0.0.11 hosted audit. Packaging local; official release and deployment remain pending owner action.

## v0.2.00–v0.5.00 — content milestones
- Integrate current teaching and prior teaching archive, service and mentorship where appropriate.
- Confirm image credits and review public CV for email exposure.
- Add current publication catalog from approved BibTeX/ADS source, searchable by year/topic and optionally student coauthorship.

## v0.6.00–v0.7.00 — functional services and optimization
- v0.6.01 connects the contact form to Formspree. After it is deployed, the owner sends the first real message.
- v0.6.02 adds Google Analytics, at first with a banner. v0.6.02.01 counts visits by default, without a banner.
- Begin v0.7.00 with a UI/UX audit of the whole site (approved by the owner on December 26, 2026). It covers navigation, visual consistency, readability and how easily visitors find things, on every page. It follows v0.6.00, so that the contact form and analytics are included, and leaves time for fixes before the May 15, 2027 launch target.
- The audit was done on December 26, 2026, and the owner approved its plan the same day:
    1. v0.7.01, one look: sizes, buttons, labels and names.
    2. v0.7.02, shorter paths: paper titles as links, research opportunities and the CV on the home page, the portrait on About, and the footer.
    3. v0.7.03, phones: shorter pages, an earlier paper search and a shorter menu.
    4. v0.7.04, ready for the domain: icon, link previews, page addresses, site map and a "page not found" page.
    5. v0.7.05, the move to www.billyquarles.com, then the milestone v0.7.00.
- Settled in the plan: a paper title leads to arXiv, or to the journal without an arXiv version; About uses the portrait of the home page; the posts of the old blog are not moved; link previews show the landscape of the home page.
- Expand existing CI browser tests and verify hosted navigation and accessibility.
- Move the site to its own domain, www.billyquarles.com, once the UI/UX audit and its corrections are done (decided by the owner on December 26, 2026). Until then it stays at its current address. MIGRATION_CHECKLIST.md has the steps.

## v0.8.00–v1.0.00 — pre-launch and transition

The owner approved the plan for v0.8.00 on December 28, 2026: v0.8.01, links and browsers; v0.8.02, plainer descriptions of the research topics and a tidier repository; then the milestone, once the first monthly update has worked and the owner's checks are done. v1.0.00 follows when the old site ends.

The owner added v0.8.03 on December 28, 2026: a tint behind every other section of Research and Teaching.

The owner approved v0.8.04 on December 28, 2026, from a review of an outside refinement plan against the live site: textbook links on the course tiles, the section in view on the phone menu button, and a filter for papers with a research story. Not taken from that plan: a list of the current semester's courses, a longer label for "View", another order of the home page, and a rewrite of the style sheet, which visitors would not see.

The owner deleted these files from `main` with v0.8.02. No page, check or workflow used them:

- `assets/images/`: `tile-edu-calculusguide.svg`, `tile-edu-modernphysics.svg`, `tile-game-lab.svg`, `tile-game-rpg.svg`, `tile-game-run.svg`, `tile-record-grants.svg`, `tile-record-students.svg`, `tile-record-talks.svg`
- `tests/`: `browser.cjs`, `browser.py`, `research_acceptance_browser.py`, `research_credit_browser.py`, `research_layout_browser.py`, `research_projects_browser.py`, `research_routes_browser.py`, `research_visual_browser.py`, `test_scix_sync.py`, `test_sync_workflow.py`
- `scripts/`: `scix_sync.py`, `sync_workflow.py`
- `sections/publications.html`
- `.github/workflows/sync-publications.yml`

Target May 15, 2027; Wix Light plan expires June 20, 2027.
- Existing domain registered via Squarespace, DNS currently served by Wix (owner reported).
- Keep Wix and Squarespace live during test. Review existing DNS and export/record all records, including verification, email and DNSSEC.
- Restore Squarespace DNS only with approved migration plan; preserve current Wix pointing during DNS transition if practical.
- Verify custom domain in GitHub first, configure custom domain on dedicated project, then change only required DNS records per current GitHub/Squarespace documentation.
- Validate www and apex, HTTPS, legacy paths, analytics, contact, accessibility and rollback.
- Keep domain renewal active. No site or DNS changes in v0.0.01.


## v0.2.00.01
Teaching milestone plan: see TEACHING_PLAN.md. v0.2.00.01 implemented locally; featured action bar next.


v0.2.00.04: ETAMU institutional portfolio rendered from data/courses.json and data/resources.json by scripts/content.py; next .05 VSU and UNK history.


v0.2.00.05: institutional teaching history complete locally; next .06 course resource relationships.


v0.2.00.07: Teaching introduction uses the optimized owner-supplied caricature; desktop utilities follow primary navigation, narrow layouts retain upper-right controls with responsive DOM order. Remove redundant category navigation globally; contextual filters and dashboard access remain. Course data and workflows unchanged.


## v0.2.00 — Accepted Teaching milestone
Owner approved formal acceptance on December 21, 2026, based on v0.2.12. Historical development identifiers are retained. See TEACHING_ACCEPTANCE.md for current evidence and outstanding hosted checks, and RESEARCH_HANDOFF.md for next milestone continuity.


## v0.3.01
Four architecture subreleases consolidated. Next v0.3.02.01: introduction and Leo identity, following RESEARCH_CONSTELLATION.md. Hosted verification pending.

## Reader-first Research contract (v0.3.03.14.01–.02)
This supersedes earlier landing-sidebar, no-featured-studies, two-column full-postcard and dialog-first requirements. See ROADMAP.md. Retain compact portrait, six direct theme links (three columns desktop, two tablet, one narrow phone), leaf sidebars, and 18px reading text. Future three curated inline postcards expose overview, main finding and approved primary figure interpretation without dialogs. Stable publication anchors and at most two activations from Research, excluding scrolling. Canonical records; directly associated video uses explicit click-to-load, no autoplay or unsolicited third-party requests, captions and ordinary links. Missing or unapproved media have text fallbacks. Preserve 44px controls, both themes, no-JS navigation and figure reuse approval. Leo remains available; explorer separation is later work.


### v0.3.03.14.03 — Featured research
Three editorial IDs in `data/research-featured.json` reference canonical publications: Briseño (moon packing), Patel (tidal survival), Beichman (nearby planetary systems). Full inline postcards and stable `paper-` anchors require no dialog or JavaScript. Existing figure permissions remain unchanged; no unapproved media or new video associations. Full visual redesign remains .15. Hosted acceptance and four infrastructure checks remain pending.


### v0.3.03.14.04 — Supporting Research sections
Research landing order: introduction, six themes, three featured studies, research opportunities, optional Heart of the Lion, complete software catalog. Opportunities use the canonical binary research guide and existing privacy-safe Contact dialog; no claim of funded openings. Existing constellation modes remain intact until .20. Students, Talks and Grants links await their actual routes. Hosted promotion safeguards remain mandatory.

## v0.3.03.14.05–.07 — Design-first validation
.05 inventory and authoritative principles, initial executable Research constraints, correct obsolete 700px assertion; .06 automated source/generated HTML compliance and preflight integration; .07 reconcile remaining browser assertions and complete Research acceptance. Preserve existing hosted gates.

### v0.3.03.14.06
.14.06 implements bounded static design compliance and negative fixtures; .14.07 remains browser assertion reconciliation and Research acceptance.


### v0.3.03.14.07
Browser assertion reconciliation implemented; hosted Research acceptance remains pending.


### v0.3.03.14.08 — Shared layout and asset consistency
Research uses the existing `.wrap` container (1160px maximum, existing responsive gutters); no independent Research width override. Landing uses one grid column without sidebar. Tile links inherit heading typography. Generated local CSS/JS URLs include full SHA-256 content fingerprints, checked against built bytes before packaging. Static negative tests reject width, grid and title overrides. Targeted Chromium Research checks passed 8/8 at 1440, 768, 390 and 320px in both themes, including header alignment, allocated width and heading hierarchy. Static preflight passed 113 tests. Hosted HTTP and author visual acceptance remain pending; no deployment or consolidation performed.

### v0.3.03.14.09 — Research navigation and public language

The landing page now pairs the introduction with the restored portrait. One set of section links serves the desktop sidebar and mobile menu. The order is research themes, featured research, opportunities, Heart of the Lion, and software and resources. The six topic routes and direct study anchors remain available.

**Planned for v0.3.03.14.10** (implemented, see below): investigate the earlier HTTP image decoding failure using the exact failed asset and browser state, audit fingerprinted script handling in injected tests, and strengthen diagnostics and reproducibility. Require the existing nine suites on two workers, including genuine HTTP, before promotion. Confirm both themes at 1440, 768, 390 and 320px and request owner visual review. Keep the outstanding infrastructure checks in ROADMAP.md.

The in-depth postcard work remains scheduled for .15, followed by figures and video in .16, theme pages in .17, curated stories in .18, scale testing in .19 and Explorer redesign in .20.

### v0.3.03.14.10 — Regression reliability

The hosted Research failure was a race in the test, not a damaged image. Image checks now wait for the load to finish, then decode once and report full state on failure. Preflight validates every local image reference and file. Injected fixtures remove fingerprinted scripts through one strict helper. All nine suites passed locally on the hosted Chromium build.

**Next, v0.3.03.14.11** is hosted and author visual acceptance: a successful run of all nine suites on `main`, then author review of both themes at 1440, 768, 390 and 320px. Consolidate .14 only after both. The development branch is retired in this subrelease; see DEVELOPMENT_WORKFLOW.md.

### v0.3.03.14.12 — Faster browser checks

Implemented with full coverage retained. **Next:** after a successful hosted run and author visual acceptance, consolidate v0.3.03.14, then begin the Scientific Postcard in .15.

## v0.3.03.14 — Research landing page (consolidated)

The owner accepted the Research landing page on December 23, 2026. Subreleases .14.01 to .14.12 are combined under this version. It remains part of v0.3.03, which consolidates after the .21 review, so the changelog heading keeps its development marker.

From .15 on, each planned version is one complete release without nested subreleases; see DEVELOPMENT_WORKFLOW.md.

**Next: v0.3.03.15, the Scientific Postcard.** One full-width article per study, with the overview, main finding and representative figure visible without a dialog. Verify a long title, a text-only study and approved test media, and keep the compact homepage variant. Public figures still need reuse clearance; see FIGURE_ACCEPTANCE.md.

## v0.3.03.15 — Scientific Postcard

Implemented on the landing page, all six theme pages and the details dialog through one shared component. Homepage cards are unchanged. Uploaded to `main` in commit cbe63bc.

**Next: v0.3.03.16, figures, simulations and YouTube.** Verify media associations, enlargement, click-to-load video, captions, source links and unavailable media. Use private fixtures where rights are pending. Theme page structure, including the study index, remains .17.

## v0.3.03.16 — Figures, simulations and YouTube

The four approved figures are public with CC BY 4.0 credits and enlarge in place. Click-to-load video is tested with private fixtures and waits for a confirmed video; see SCIENTIFIC_POSTCARDS.md.

**Next: v0.3.03.17, theme pages.** Add a study index and shareable anchors, move related software below the studies, and verify keyboard navigation, Back and direct URLs on all six pages.

## v0.3.03.17 — Theme pages

All six theme pages lead with their studies. Each study has one shareable address, used by the index, featured studies and homepage cards. Search and the video choice are ready for themes with six or more studies; no theme has that many yet, so private fixtures cover them. The Patel et al. (2026) study has the first public video.

**Next: v0.3.03.18, curated stories and the landing page.** Migrate selected stories from the original research page, choose three complementary studies, and add local simulations and the Kipping et al. (2022) video. SCIENTIFIC_POSTCARDS.md lists the available files and their rights.

## v0.3.03.18 — Curated stories

Six studies from the original research page joined the public records: Kipping et al. (2022), Quarles & Kaib (2019), Quarles, Li & Lissauer (2019), Quarles et al. (2018), Quarles et al. (2017) and Quarles & Lissauer (2016). Two have local simulations and one has a YouTube explanation. The landing page features Beichman et al. (2025), Quarles & Kaib (2019) and Kipping et al. (2022). Every postcard ends with one action bar, including a citation popup.

**Then: coverage and scale, now v0.3.03.20.** Add more reviewed studies and test search, filters, deep links and speed with private 50-, 100- and 200-record sets. Remaining stories on the original page: moon packing (2022MNRAS.516...39S), exomoons in alpha Centauri AB (2021AJ....162...58Q), circumstellar stability (2020AJ....159...80Q), alpha Centauri Part II and planet packing (2018), Kepler-1647 (2019AJ....158....8H) and early Venus (2016AsBio..16..487B).

## v0.3.03.19 — SciX connection

The owner confirmed on December 23, 2026 that arXiv numbers and citation details are read from the SciX API during deployment, and chose to add this before wider coverage. New studies then need only a DOI. PUBLICATION_SYNC.md describes the step, its checks and the backup. Two things remain with the owner: SciX's agreement and the `SCIX_API_TOKEN` repository secret.

**Next: v0.3.03.20, coverage and scale**, as listed above. The full list on the Publications page (v0.5.00) will use the same connection. It needs an owner-confirmed list of papers, such as a public SciX library, because a search by name can match other people.

## v0.3.03.20 — Coverage and scale

The seven remaining papers from the original research page are public: Satyal et al. (2022), Quarles et al. (2021), Quarles et al. (2020), Hong et al. (2019), Quarles & Lissauer (2018), Quarles, Lissauer & Kaib (2018) and Barnes et al. (2016). Circumstellar planets and Exomoons and tides now offer search and the video choice. Private lists of 50, 100 and 200 studies cover search, filters, deep links, themes and speed; see `tests/scale_browser.py`.

During this release the owner limited SciX to paper lists, metadata and citation information; asked for one reading and then monthly updates in a JSON file; moved YouTube videos to youtube.com; and asked for uniform buttons without "Study page".

**Next: v0.3.03.21, Simplify Heart of the Lion.** Keep Leo on Research. Move Connected research and Research through time to an optional explorer with direct links back to studies, and verify the same navigation without the graph. Long lists make the two views tall, so the explorer needs a compact default.

.20 was deployed on December 23, 2026 (commit be3c049), and SciX's answers for all seventeen papers were saved to `main` in commit 6904a72.

## v0.3.03.21 — Simpler Heart of the Lion

The constellation is the only view in its section. "Research through time" and "Connected research" moved to an optional explorer that opens on one topic and links straight to each study. The same list works without the drawing and without JavaScript. Three citation errors in SciX are corrected on the site; see PUBLICATION_SYNC.md.

**Next: v0.3.03.22, review the complete reader experience.** Meet the acceptance checks in ROADMAP.md, collect the author's review of the stories, and propose consolidation of v0.3.03. Include a script review: `tests/http_browser.py --offline` and six older focused scripts (`research_acceptance`, `research_credit`, `research_layout`, `research_projects`, `research_routes` and `research_visual`, each `_browser.py`) are in no gate, and the scripts already failed or could not start before .21. Repair or retire them.

## v0.3.03.22 — Complete Research review

All seven Research pages were measured against the acceptance checks in ROADMAP.md; VERIFICATION.md has the results. The review changed the opportunity buttons, the study list on phones, the text beside the constellation and two small links. Eight browser scripts that no gate ran, and the `--offline` mode of `tests/http_browser.py`, are retired.

The author reviewed all seventeen stories on December 23, 2026: sixteen were approved as written, and the author supplied a new last sentence for Quarles, Lissauer & Kaib (2018). The author also closed the question of YouTube captions, because YouTube creates them automatically.

## v0.3.03.23 — Original figures and carousel

The owner asked for the figures of the original research page and for an image carousel like the one there. Postcards stay compact, as the owner asked in .18, so the carousel is inside the figure popup. Four studies have no figure in the archive: Kipping et al. (2022), Satyal et al. (2022), Quarles et al. (2021) and Quarles & Kaib (2019). The figure for Barnes et al. (2016) followed in .24, after the owner confirmed its reuse.

## v0.3.03 — Research stories, figures and videos (consolidated)

The owner approved consolidation on December 23, 2026, on the condition that v0.3.03.24 deploys. Commit f670baa was deployed the same day and the live site shows that version. Steps .01 to .24 are now one release.

**Open, and carried forward:**
- SciX's agreement to the monthly reading.
- The author's review of the caption for the early Venus figure. The author approved the seventeen stories, the nineteen captions of .23 and the text of the short video.
- Four studies have no figure in the original archive.
- Checks with a screen reader used by a person, on real phones and in browsers other than Chromium.

**Next: v0.3.04, Students, Talks and Grants.** See below.

## v0.3.04 — Students, Talks and Grants

Three pages, `/research/students/`, `/research/talks/` and `/research/grants/`, come from the owner's CV. On December 23, 2026 the owner chose the option that shows student names, which states that the students agree to be named.

**Choices made while preparing the records, for the owner to confirm:**
- The CV's heading counts 19 invited talks, but its list has 20. All 20 are shown.
- The CV does not mark Alan Briseño's work as published. The paper of 2026 is linked, because Alan Briseño is its first author.
- Papers by other students are the ones the CV marks as mentored work. Matt Clement's papers are not marked there, so none are linked.
- The CV calls the TESS award of 2022 to 2024 "GO Cycle 4". The owner corrected this to GI on December 24, 2026, so the page says "NASA TESS Guest Investigator Program, Cycle 4".
- Names of organizations follow their official form: Georgia Academy of Science, AAS Division on Dynamical Astronomy and AAS Division for Planetary Sciences. Repeated meeting names are removed.
- Award amounts are shown where the CV gives them.

**Open:** the owner's review of the three pages. The meaning of "TEXAS Symposium" (April 2025) is not stated in the CV, so the name is shown as printed.

## v0.3.05 — Research acceptance check

The audit covered the Research landing page, six themes, Students, Talks and Grants. It found and fixed four things:
- On phones, several pages jumped while loading, because the menu closed only after `site.js` arrived. The menu now closes while the page is read.
- Printed pages lost their button labels, and printed pages in the dark theme were almost unreadable. All pages now print black on white.
- The constellation had a label that screen readers may ignore. It now has the role that carries the label.
- README said that scientific figures were not included yet.

**Kept as they are:**
- D3 is the largest file on the landing page (92 KB compressed). It loads after the text, and the constellation works without it.
- Without JavaScript, the contact form and the project details do not open. Links, studies, talks, students and grants all work.

**Open at the time of this check:** the caption for Barnes et al. (2016), SciX's agreement to the monthly reading, the owner's review of Students, Talks and Grants, and checks by a person with a screen reader, real phones and other browsers.

## v0.3.00 — Accepted Research milestone

The owner accepted the milestone on December 24, 2026, based on v0.3.05. RESEARCH_ACCEPTANCE.md lists what was accepted and what is still open. Eight browser scripts in `tests/` are no longer run by any check. The full source archive leaves them out, and the owner can delete them from `main`.

## v0.4.00 — Accepted Games milestone

The owner accepted the milestone on December 25, 2026, based on v0.4.04. GAMES_ACCEPTANCE.md lists what was accepted, what is postponed and what is still open.

## v0.5.01 — The full paper list

`scripts/papers.py` builds the Publications page from `data/papers.json` (48 papers and one book) and the seventeen studies of `data/publications.json`. It replaces `sections/publications.html`. The filters are the last block of `js/site.js`. The owner reviewed the topics of the 48 papers; v0.5.01.01 holds the changes.

## v0.5.02 — SciX details and metrics

`scripts/scix_citations.py` reads every listed paper, `scripts/citation.py` holds the saved values and the metrics, and `scripts/papers.py` adds them to the list. Removed: `scripts/scix_sync.py`, `scripts/sync_workflow.py`, `tests/test_scix_sync.py`, `tests/test_sync_workflow.py` and `.github/workflows/sync-publications.yml`.

## v0.5.03 — The constellation

`constellation` and `paper_card` in `scripts/papers.py` choose and draw the papers, and `leo_graph` in `scripts/build.py` passes them to `js/leo.js`. About and the CV (v0.5.04) come from `scripts/career.py` and `data/career.json`. The final check (v0.5.05) is done.

## v0.5.00 — Accepted Publications and About milestone

The owner accepted the milestone on December 26, 2026, based on v0.5.05.06. PUBLICATIONS_ACCEPTANCE.md lists what was accepted and what is still open. Next: v0.6.00, contact and analytics. v0.6.01 is the contact form, v0.6.02 Google Analytics with permission and v0.6.03 the final check.

## v0.6.00 — Contact and analytics milestone

Built on December 26, 2026, from v0.6.02.01, after the owner tried the form and the analytics on the live site. CONTACT_ACCEPTANCE.md lists what was accepted and what is still open. Next: v0.7.00, which opens with the UI/UX audit of the whole site.

## v0.7.00 — Audit and domain milestone

Built on December 28, 2026, from v0.7.05, after the owner moved the site to its own domain. AUDIT_ACCEPTANCE.md lists what was accepted and what is still open. The move was planned for v0.8.00–v1.0.00 and is done; what remains there is the end of the Wix plan and the launch checks.
