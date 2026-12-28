# Academic Website design principles

1. This website is the professional front door for students, collaborators and visitors. Education, Research and Games are the three dashboard categories; biography and publications remain accessible outside them.
2. Use an academic, astronomy-inspired identity: readable navy, white and gold, supported by distinct category colors; use actual scientific and professional imagery where available.
3. Display only curated public repositories belonging to saturnaxis. Avoid collecting unrelated forks or exposing private projects. Verify public accessibility when adding entries.
4. Direct launch links should require one click. Details use accessible modal dialogs with clear labels, Escape dismissal and links to source/release information. Never invent version information.
5. Support desktop, tablet and mobile without horizontal scrolling; preserve readable text and visible keyboard focus. Use semantic HTML and native controls.
6. Keep the site static, maintainable and deployment-independent. No backend or third-party JavaScript is required for the prototype. Use relative internal paths.
7. Do not publish professional email addresses, credentials or private CV data. Contact delivery requires a separately configured external form endpoint. Collect only required contact information; never send contact fields to analytics.
8. Google Analytics counts visits by default and can be turned off under Privacy (owner decision, December 26, 2026, replacing the earlier opt-in rule). Advertising features stay off. No tracker loads when the configuration is empty, after a visitor turns it off, or in a browser that asks not to be tracked. Confirm analytics settings and privacy disclosures before launch.
9. Preserve existing production URLs and keep GitHub project websites independent. Use an independent Pages project repository and add the custom domain only when migration is approved.
10. Follow the Instant-first development procedure in DEVELOPMENT_WORKFLOW.md. Maintain VERSION, CHANGELOG and Design documentation; keep README user-facing. Obtain explicit permission before any agentic handoff.
11. Public repository; no private email, secrets, or unpublished personal information in any commit. Review assets and documents before committing.
12. Category tiles navigate to dedicated pages; project titles and Details open modal summaries; external launches open new tabs. Shared navigation and contact on every page.
13. X.Y.ZZ versioning; accepted X.Y.00 milestones create GitHub releases. Successful main-branch pushes deploy the preview; official releases require explicit milestone approval. Development pages use noindex, follow until launch.

14. Keep the changelog concise and cumulative at parent-release level; the newest heading must match VERSION exactly, including any subrelease suffix. Detailed subrelease decisions belong in the development narrative.
15. Prioritize a compact academic homepage, readable affiliation, and prominent category entry points. Preserve original imagery and avoid unnecessary decorative dependencies.

16. Use shared 16:9 project artwork, cropped to its middle square on project tiles (see “Project tiles”), local category fallbacks, readable HTML titles and aligned launch/details actions; follow PROJECT_ARTWORK.md.

Project dialogs reuse catalog artwork and metadata, distinguish website launches from repository-only projects, and restore focus to their opener. Category navigation uses real links and current-page semantics.

Responsive acceptance: check all primary pages at desktop, tablet and narrow phone widths; prioritize 44px interactive targets, visible keyboard focus, functional skip links, bounded dialogs and local artwork fallback. Offline checks do not replace deployed browser and assistive technology acceptance.

## Academic portfolio architecture (v0.0.07)
- Audience-neutral homepage: four work tiles and curated recent activity, including four latest distinct research papers and selected teaching/game milestones. Explain what the work is, why it matters in astronomy (or learning), and why a visitor should care/use it. Verify paper selection and claims before publishing.
- Research themes have dedicated pages; individual repository details retain dialogs. Scientific Postcards use a natural paper-like border, original paper title, accessible overview, main result and a verified representative figure with caption, credit and alt text. Optional audio and video appear only when available; no autoplay; provide transcripts/captions and privacy-preserving external media activation.
- Research includes Students, Talks, Grants, software and Research Opportunities linking to the exoplanet-binary research book and shared Contact dialog. Confirm student permissions.
- Teaching opens with three or four configurable active resources and an Open Teaching Dashboard tile. The dedicated dashboard groups all eligible public resources by theme. Below the action bar describe current ETAMU teaching, then VSU, then Nebraska teaching history; verify against CV.
- Publications contains scholarly records only, with JS search and topic, year and lead-author filters, and citation export; see “Publications list”. On December 25, 2026 the owner asked for overall metrics (paper count, total citations, h-index) from SciX, planned for v0.5.02, which supersedes their exclusion of December 23. ORCID and SciX/ADS metadata synchronization requires manual review before publication. Deduplicate preprints and published versions; preserve curated classifications. Core content remains readable without JS.
- About contains biography, qualifications, awards, professional experience and service, with the CV on a page of its own; see “About and the CV”. Review privacy before publishing.
- Dark theme uses credited NASA/JPL Kepler-16b artwork; light theme uses a coordinated original cartoon interpretation. Respect system preference, allow persistent explicit selection, and verify contrast in both themes. Keep Contact reserved in top header on mobile; shared footer includes verified GitHub, X and LinkedIn links.
- Stable identifiers connect research, publications, teaching resources and highlights without duplicating records. Public route names are independent of internal repository classifications; retain education as a stable internal category; publish only the Teaching route. Publications is not a repository category.

### Coordinated astronomical artwork
Use locally hosted Kepler-16 imagery, with original NASA credit and distinct attribution for the generated light-theme adaptation. Keep text on a contrast-protected surface and preserve the central transit composition. Theme selection is deferred to 0.0.07.03.


### v0.0.07.03 — Coordinated themes
System preference is the default; explicit light/dark choices persist locally independently of analytics. The light header replaces the earlier space illustration with an AI-generated hypothetical rocky circumbinary landscape, not the surface of gaseous Kepler-16b. Scientific connection: Yadavalli, Quarles, Li & Haghighipour (2020), Effects of flux variation on the surface temperatures of Earth-analog circumbinary planets, MNRAS 499, 1506, ADS 2020MNRAS.499.1506Y. `kepler16-light.webp` is illustrative, not a simulation or NASA artwork. Dark artwork retains NASA credit. Mobile Contact placement remains deferred to .04.


### Responsive header (.04)
Header identity and Contact/theme controls occupy a reserved top row, followed by six navigation links. Tablets show the links in one row and phones behind a Menu button (v0.7.03). Visual and keyboard order agree; header controls have 44px minimum targets. Contact is not sticky during scrolling.


Professional profile URLs are validated at build time; unconfigured links are omitted. Social icons are local, labeled and do not embed tracking services. Scholarly profiles stand on Publications, on About and in the footer; see “Shorter paths”.

## v0.0.07.06 — Structured content

Validated content collections and reusable static Scientific Postcards established; see [CONTENT_SCHEMA.md](CONTENT_SCHEMA.md). Actual research records and homepage activity remain deferred to v0.0.07.07. Public CV requires explicit privacy review before publication.

Recent activity uses reviewed publication records and curated project references; never fabricate figures or imply an unverified release date. Missing media are omitted. Candidate discoveries must remain explicitly conditional.

### Efficient dashboards and artwork visibility (v0.0.09)
- Use available horizontal space before adding rows; align actions within each card row.
- Use category labels instead of separate sparse sections when grouping does not aid discovery.
- Keep containers content-sized and use continuous theme-aware scrims instead of large opaque artwork overlays. Readability takes priority over artwork visibility on narrow screens.

## Integrated decorative backgrounds
Keep hero artwork integrated into the page rather than isolating it in a rectangular panel. Use gradual theme-aware scrims, responsive focal positioning and measured text contrast. On narrow screens the artwork may fade vertically into the content; avoid abrupt image edges. Prioritize readability over showing every feature at every width.


## v0.2.00.01
Use compact shared header controls, preserve DOM focus order and 44px targets; default appearance to system and expose current and next theme through accessible button labels.

### Curated action bars
Resolve featured actions from stable public project identifiers, not duplicated metadata. Keep curated actions independent of catalog filters; use compact responsive artwork and a distinct internal dashboard action.

- Teaching resources use a validated thematic directory; cross-listed games retain their primary project identity. Accepted milestone pushes automatically publish only X.Y.00 versions after verification and deployment.


Institutional course portfolios distinguish taught courses from planned offerings. Integrate instructional methods in course descriptions and resolve public resource links through canonical project records. Do not imply current-semester enrollment or expose private course records.


Historical teaching records use documented titles, appointment dates and positions; omit undocumented codes and methods. Related current public resources do not imply historical adoption.


Course links display compact role labels and canonical destinations. Historical related resources do not imply textbook adoption. Professional service belongs under About at v0.5.00, not Teaching.

Owner correction (v0.2.00.06): retain VSU teaching history without course-resource links; projects remain independent for future ETAMU reuse. Superseded at v0.2.00.09.03: neither VSU nor UNK courses cross-list projects; preserve ETAMU associations and dashboard projects.


v0.2.00.07: Teaching introduction uses the optimized owner-supplied caricature; desktop utilities follow primary navigation, narrow layouts retain upper-right controls with responsive DOM order. Remove redundant category navigation globally; contextual filters and dashboard access remain. Course data and workflows unchanged.

## v0.2.00.08 — Persistent media
Manually managed media under assets/media/ is deployed but excluded from custom source and patch archives. See Design/MEDIA.md for installation, checksums and privacy review. Hosted milestone confirmation remains mandatory.


## v0.2.00.08.01 — Canonical baseline synchronization
Before issuing an incremental patch, obtain the exact canonical GitHub commit or an owner-supplied checkout and verify its SHA and VERSION. Compare the entire tracked source inventory, apply the patch to a clean copy of that baseline, and run the unchanged regression gates. If canonical access is unavailable, explicitly mark the comparison unverified; do not claim hosted parity. Synchronize dependent data, validators, renderers and tests atomically. Preserve manually managed media and exclude payloads from custom packages. The failed commit a4bae18f36c045326983de88ccdffc2ee54714f0 could not be downloaded in this environment. The supplied logs show 25 shared reference-validation errors; exact hosted IDs are not known.

### Tiered CI verification
Every push retains Python, JavaScript, required-media integrity, generated-site link checks, real HTTP browser checks, mock privacy and UNK overlay checks before deployment. Routine metadata/documentation changes use desktop and phone in both themes. Content/assets changes add responsive, activity and dialog coverage and the full HTTP matrix; shared code, tests, workflows, unknown changes, accepted milestones and manual full runs use all nine browser suites. Unknown Git diff fails closed to full verification. Reuse the generated site and the HTTP suite's browser instance; cache pip dependencies. Do not cancel active Pages or milestone runs: pending runs may be superseded by GitHub concurrency, but active publication must not be interrupted. Automatic release may reuse comprehensive verification only for the exact same push SHA after successful Pages deployment; manual historical recovery independently verifies. Keep full coverage and measure hosted timings before further reductions.

## Compact course tiles and version hierarchy
Use concise 15–25 word summaries with full details in keyboard-accessible dialogs. Historical institutions have no project links. Use X.Y.00 for accepted milestones, X.Y.ZZ for minor releases, and X.Y.ZZ.SS for development subreleases. Completed minor releases (X.Y.ZZ, ZZ=01–99) may occur before or after acceptance of the X.Y.00 milestone. Four-component X.Y.ZZ.SS versions are reserved for in-progress development subreleases; five-component X.Y.ZZ.SS.NN versions are permitted only for explicitly planned nested development subreleases. Historical identifiers remain unchanged. Only explicitly accepted X.Y.00 versions publish official releases. VERSION, newest CHANGELOG heading and package version must agree. After owner acceptance of Teaching on December 21, 2026, begin Research planning only after hosted milestone publication is confirmed.


## Visual polish — v0.2.00.11
Interactive tiles use theme-aware tinted surfaces, subtle elevation and visible keyboard focus. Decorative icons are omitted when labels suffice. Overview postcards abbreviate authors to four in canonical order; full metadata remains authoritative. Align actions at row bottoms without stretching text.


### Browser performance (v0.2.00.12)
Run selected independent browser suites with two isolated processes sharing the existing static build and installed dependencies. Preserve all tier selections and fail deployment if any suite fails. Report per-suite elapsed times and total wall time in the Actions summary; use `python tests/ci_browser.py --full --workers 1` for sequential comparison. Retain historical manual release verification unchanged. Do not remove overlapping navigation, theme or dialog assertions until equivalent coverage is demonstrated. Matrix jobs may increase runner usage and repeat setup; benchmark before adopting them. Hosted verification measured 312 s sequential versus 161.91 s with two workers (48.1% reduction).


## Research constellation
Use right-facing Leo and Regulus as the stable astronomical framework for the evolving research network. Verify coordinates and distinguish astronomical, conceptual and publication-derived relationships. Derive graph data from canonical records, disclose incomplete coverage, prefer local pinned D3 with native JS/SVG fallback and static accessible links. Preserve both themes, reduced motion, privacy and keyboard/touch access. See RESEARCH_CONSTELLATION.md.

### Three papers for each topic (v0.5.03)
Asked for by the owner on December 25, 2026.

- Each of the six topics shows its most cited paper, the one the owner finds most interesting and the newest, in this order, each with its reason above the card. Stellar binaries is the parent of two topics and has no star.
- A paper with two of these places keeps both reasons, and the next most cited ("Highly cited") or next newest ("Recent") fills the free place. No reason is ever untrue.
- The build chooses the most cited paper from the saved SciX counts and the newest from the list, so both may change after a monthly reading. No count of a single paper is shown.
- Rings and dashed lines cover every paper of the Publications page, not only the three shown. The note below the drawing says so and links to the list.
- A paper without a story has the same card and popup, without a main finding and a View button.
- The explorer below keeps to the studies with a story.

### Heart of the Lion and the research explorer (v0.3.03.21)
The section shows the constellation, its topic buttons and the selected topic. It no longer switches views. "Research through time" and "Connected research" live in one optional explorer below it, titled "Explore papers by topic and year". This supersedes the three-mode control, the in-place paper details and the "Only show topics with papers" choice.

- The explorer is closed when the page loads and opens on one topic: the first, or the one last selected in Leo. "All topics" and a year menu widen or narrow it. Topics without a match are left out, and an empty result says so.
- Every paper title is an ordinary link to its study, and every topic name to its theme page. Nothing needs a second click. Pointing at or focusing an item in "Connected research" highlights its lines.
- "Research through time" comes first because it suits phones and needs no drawing. The build writes it as a complete list, so it works without JavaScript, and "Connected research" is drawn from that list. Both views therefore always offer the same studies.
- Back from a study returns to the open explorer with the same view, topic and year.
- The hint beside the constellation names the star and its topic. Regulus shows no details below it, because the section already states the central question (v0.3.03.22). Labels stay clear of the selection ring.
- Targets, contrast and focus follow the shared rules. The lines are decorative for assistive technology; the list carries the same relations in words.


Public interactive language explains the research and how to explore it, not implementation details. Scope disclosures remain plain and accurate.

## CI dependency isolation
Standard-library unit tests must run before optional browser dependencies are installed. Mocked browser orchestration tests must isolate dependency stubs and never replace real browser execution. Verify changes in a clean environment matching the CI dependency stage as well as the browser-enabled environment; preserve strict gates and bounded parallelism.

## CI performance measurement
Measure dependency preparation separately from regression execution. Record runner image and tool versions; use successful hosted suite timings to prioritize longer workloads deterministically without changing coverage, worker limits or isolation. Distinguish modeled improvements from measured results. Evaluate caching and dependency changes against comparable cold/warm runs before adoption. Never bypass required dependencies or failure gates.


## v0.3.02.10

Content H2 headings use theme-aware blue and H3 headings gold; semantic hierarchy and contextual component styling remain independent of color. Self-explanatory visualizations use direct labels, native accessible controls and contextual details; legends explain encodings only.


Contextual artwork attribution: decorative credits are page-scoped, accessible in native footer disclosures, and do not interrupt artwork. Scientific figure credits remain visible in captions.

## Regression contract synchronization
When shared UI is removed, renamed or relocated, audit every regression suite for affected selectors and behavioral assumptions. Replace obsolete assertions with equivalent or stronger checks; verify actual behavior rather than retaining dummy markup.

**Image-local decorative attribution.** Prefer a single circled information glyph on hover or keyboard focus, visible on touch devices. Open credits over the associated artwork without changing layout; dismiss by click or Escape, preserve source links and restore focus. Native page-scoped footer credits remain available without JavaScript. Scientific captions remain visible.


State-aware interaction testing: measure conditional controls after activating their intended state; assert closed states separately and report selector, element, viewport and geometry on failure. Do not silently skip hidden controls.


**Proportional overlay sizing.** Large content-bearing hero backgrounds use compact anchored, content-sized attribution popovers; show the active artwork credit while retaining complete footer attribution. Preserve image-local overlays elsewhere.

## v0.3.03.01
Scientific evidence and presentation: use canonical publication records across compact, standard and detail variants; preserve scientific qualifiers, natural figure aspect ratio, axes, units and annotations. Publish only permission-reviewed scientific figures with visible provenance and meaningful alt text. Decorative artwork is not scientific evidence. Missing or unapproved figures yield complete text-only presentations. See SCIENTIFIC_POSTCARDS.md.

### Independent scientific postcard identity
Scientific postcards must read as curated scholarly exhibits in both themes even with no figure. Use distinct surfaces, restrained gold accents, blue publication titles, gold question headings, secondary metadata, visible results, depth and accessible scholarly actions. Dark mode is intentionally designed, not merely a color inversion. Educational resource cards remain visually and semantically distinct. Preserve natural scientific image aspect ratios and complete text-only fallbacks.

## SciX bibliography and complementary scholarly destinations (v0.3.03.04)
Supersedes earlier multi-provider synchronization proposals. SciX alone supplies external paper lists, metadata, citation entries and, from v0.5.02, the owner's overall metrics; locally curated scientific interpretation, figures, themes and software remain protected. Retrieval runs at the first deployment from `main` and then once a month, and is kept in `data/scix-citations.json`, as the owner asked on December 23, 2026 (v0.3.03.20), and never during local builds or tests. It uses server-side GitHub Actions secrets, and retains last-known-good data. Live storage and republication require documented SciX permission. Publication titles and SciX actions link to SciX details; Journal links through DOI; verified Software links remain optional. External scholarly links open securely in new tabs; unavailable actions are omitted and graph selections stay internal. See PUBLICATION_SYNC.md.

## Scientific figure reuse (.09.01)
Separate asset acquisition from reuse authorization. Record actual source and independent license authority, verify correspondence and third-party credits before public approval. See SCIENTIFIC_POSTCARDS.md.

## Research information density and contextual layout (v0.3.03.12)
Optimize the reading experience through hierarchy, layout and progressive disclosure, not smaller body type. Use 18px Research body text by default, compact 32–48px page headings and blue/gold major/minor headings. Use stable direct theme navigation plus sectional shortcuts; keep keyboard-accessible constellation selectors even when they duplicate graph nodes. Present compact selected-topic context next to the visualization when space allows, and retain the same full details below it on all widths. Do not add redundant standalone highlights or decorative labels. Keep software-card widths bounded even in one-item groups, align scholarly actions at the bottom, and limit full scientific postcards to two columns. Network connections should meet visible node edges, and timeline modes must use explicit year labels and disclose incomplete coverage. Preserve 44px targets and navigation without JS. Keep author visual selection approval and separate figure reuse authorization independent.

## Regression before promotion (v0.3.03.12.05)
Test conditional interactions in their real responsive state: distinguish DOM inventory from accessibility exposure, open native disclosures through user actions before measuring targets, assert the hidden state, and restore the initial state. For layout changes, inspect dependent browser assertions in the same patch. Validate on a non-deploying branch before promoting to main once the proposed .13 workflow is accepted; require exact candidate identity and comprehensive verification rather than modifying assertions to make deployment pass. A missing local browser is a verification limitation, never a passing gate.

## Reader-first Research contract (v0.3.03.14.01–.02)
This supersedes earlier landing-sidebar, no-featured-studies, two-column full-postcard and dialog-first requirements. See ROADMAP.md. Retain compact portrait, six direct theme links (three columns desktop, two tablet, one narrow phone), leaf sidebars, and 18px reading text. Future three curated inline postcards expose overview, main finding and approved primary figure interpretation without dialogs. Stable publication anchors and at most two activations from Research, excluding scrolling. Canonical records; directly associated video uses explicit click-to-load, no autoplay or unsolicited third-party requests, captions and ordinary links. Missing or unapproved media have text fallbacks. Preserve 44px controls, both themes, no-JS navigation and figure reuse approval. Leo remains available; explorer separation is later work.

## In-depth Scientific Postcard (v0.3.03.15)
This supersedes the visible three-question layout and the two-column limit for full postcards. The three questions remain an editorial checklist. One study fills one row. Reading order: headline, original paper title, year and journal, authors, overview, main finding, links. When the content width of the card is 640px or more, the overview sits beside the finding. Below that width everything stacks in reading order. The card's own width decides, so the same component works on the landing page, theme pages and in the details dialog. Overview and finding use 18px text. Figures and videos open in popups, described below. Studies without them show no button or placeholder. Headline 6–14 words, overview 60–90 and finding 25–45. Homepage and Leo contextual cards keep their compact form. The executable values are in `tests/design_contract.py`.

### Figures and videos in postcards (v0.3.03.18)
The owner asked on December 23, 2026 to keep postcards compact. This supersedes the inline figures and the separate "Load YouTube player" step of .16. Cards show text only, and each figure, video or simulation opens in its own popup from the action bar.

**Action bar.** The owner asked on December 23, 2026 for one dedicated bar at the bottom of each postcard. It replaces "Read paper" and applies to the full, homepage and contextual cards. It runs edge to edge, closes the card, and shows only available actions in this order: "View" on cards that do not show the full study, then arXiv, Journal, Main figure, YouTube or Simulation, GitHub, Audio overview, Cite. View moved to the front in v0.7.01, as in the list of papers. The owner chose the short labels "YouTube", "GitHub" and "View" so that the bar stays on one line: that is required from tablets up, also in a wide system font such as DejaVu Sans, while phones may wrap. Cards therefore stand one per row wherever two would break the bar: below 1200px on the homepage, and always in the Leo topic list. arXiv and Journal open in a new tab, because a journal version may need a subscription. The owner asked on December 23, 2026 for consistent buttons that do not look like links, and found "Study page" superfluous (v0.3.03.20): every action has the same solid fill, edge, shape and type without an underline, with visible hover, pressed and focus states, and "Study page" is gone. Resource cards beside the postcards use the same button. The order lives in `tests/design_contract.py`.

**Citation popup.** "Cite" shows a BibTeX and an AASTeX entry in the ADS default formats, each with its own copy button and a spoken confirmation. If the browser refuses to copy, the entry is selected for the reader. The site uses the entries saved from SciX once a month, with reviewed corrections where SciX has an error, and entries built from the reviewed record are the backup (see PUBLICATION_SYNC.md). The reader's browser never contacts SciX. Without JavaScript the button opens the paper's SciX record.

**Figure popup.** From 850px wide, the image fits the window, down to a width of 420px, so a square or tall figure keeps both axes in view (v0.3.03.23). On smaller screens it is never narrower than 720px, so phones scroll it sideways instead of shrinking its axes. Caption, credit, license, source and a link to the image file stay with it.

**Several figures (v0.3.03.23).** The owner asked on December 23, 2026 for a carousel like the one on the original site. A study with more than one figure has one "Figures" button in place of "Main figure". Its popup opens on the main figure. "Previous" and "Next" stand above the image with "Figure 2 of 4" between them and stay in place while the figures change. The left and right arrow keys do the same, except inside the figure, where they scroll. The last figure leads to the first. Nothing advances by itself, each image loads when the reader reaches it, and each keeps its own caption, credit, license, source and image link. Six figures per study is the limit. Without JavaScript every figure is linked in the card's credit.

**Video popup.** Opening it loads the YouTube player at once, without a second button and without autoplay. The page requests nothing from YouTube before that: no thumbnail, script, preconnect or iframe. The player uses the standard youtube.com address, as the owner asked on December 23, 2026, so YouTube can recognize a signed-in Premium member and leave out ads. This supersedes the privacy-enhanced address of .16 to .19. A browser that blocks YouTube's cookies on other sites may still show ads; the ordinary YouTube link avoids that. The player sends only the site's origin as the referrer. The privacy dialog says when YouTube receives data and that it may use cookies. A study may have either one YouTube video or one simulation stored with the site. A simulation uses the browser's own controls, a preview frame and no sound, and downloads nothing before the popup opens. A YouTube Short plays in an upright 9:16 frame. Players are at least 200px high. Title, what to watch for, creator or credit, confirmed captions and an ordinary link remain visible, so a blocked player still leaves a usable route. Label files with an open license only when one applies.

Closing a popup stops playback and returns focus to its button. Popups also open from the details dialog and return to it. Without JavaScript the buttons are ordinary links, and the figure or simulation credit appears on the card.

### Featured research selection (v0.3.03.18)
The landing page shows one figure-led result, one simulation and one collaborator explanation. `data/research-featured.json` holds the choice and is independent of the homepage's recent activity. Present disputed findings as candidates and mention the later debate in the finding.

### Theme pages (v0.3.03.17)
Each theme page reads in this order: introduction, study index, studies, software and projects, guides and methods, related themes. Groups without entries are omitted. A theme without studies points to Publications instead of showing an empty section. The index lists every headline and year on the page, stays visible on phones, and appears when there is more than one study. Index links meet the 44px target and 4.5:1 contrast in both themes.

Every study has one shareable address: its first dedicated theme page and `#paper-<publication ID>`. Do not rename publication IDs. The study index leads to it, and full cards carry no link to themselves. "View" on compact cards is an ordinary link to that address. With JavaScript it opens the details in place, and a modified click still opens the page.

From six studies, a theme page offers a title and author search and, when only some studies have a video, a "Has video" choice. An address that names a filtered study clears the filters and shows it. Back keeps the filters and reading position. The controls stay hidden without JavaScript, when all studies are listed. Related themes come only from shared studies, projects or guides.

### Buttons, links and targets on Research (v0.3.03.22)
The two actions under "Research with Billy" use the same button style as the postcard action bar. Every visible control on a Research page, including a link that stands on its own line, is at least 44px high; links inside a sentence are exempt. In the study index on phones the year stays at the right of its title.

### Students, Talks and Grants (v0.3.04)
These are three pages under Research, linked from Research opportunities and from the menu on every theme page. Each uses the theme page layout and one shared list: the date at the left and the entry at the right from 700px wide, stacked on phones. Current students come first, then former graduate and undergraduate students; talks and grants start with the latest. Every entry is visible without JavaScript.

Name a student only with their permission, and show only name, level, institution, dates, a PhD year and papers. A talk with a recording has the same YouTube button and popup as a postcard. State the role on every grant.

### In the media (v0.3.06)
The owner asked on December 24, 2026 for a homepage carousel of articles that mention them, using the media list of the CV, and then for the newest ones there and a fuller carousel on another page. The homepage shows the nine newest between the category tiles and Recent activity, with a link to all of them. The full carousel closes the About page. Both are one component. Nine, because the newest six are all university news.

- Each card shows the outlet, the printed headline, the month and one button, latest first. The button opens the article in a new tab.
- Show no photograph or logo of an outlet without its permission, and request nothing from an outlet before the reader opens its article.
- Three cards are in view on wide windows, two up to 1000px and one up to 640px. "Previous" and "Next" move by the cards in view, with "4–6 of 21" between them; the last cards lead back to the first. The arrow keys do the same on the buttons, and a swipe or trackpad scrolls the cards. Nothing advances by itself, and the movement is instant for readers who prefer reduced motion.
- Tab reaches only the cards in view. Without JavaScript the buttons are hidden, and every card can be reached by scrolling or with Tab.

### About and the CV (v0.5.04)
The owner chose on December 25, 2026 to show service, reviewing and working groups.

- The biography opens with a personal paragraph (owner, December 26, 2026), taken from the owner's own words on the About page of the old website: how the interest began and how it became a career. The paragraphs on research, teaching and earlier experience follow it unchanged.
- About starts with the biography, "View my CV", "Contact me" and the research profiles, with Education beside them on wide windows. Positions, honors, collaborations, service and reviewing follow in the list of Students, Talks and Grants, and the media carousel closes the page. Student assistantships and short teaching posts are only in the CV.
- The CV is an ordinary page at `about/cv/`, built from the same records as the other pages, so it needs no upkeep of its own. "Print or save as PDF" opens the print window of the browser; without JavaScript the button is hidden. This replaces a PDF in the repository, which would soon be out of date.
- On paper the CV has no menu, links or buttons, and dates stay beside their lines.
- Neither page shows an email, office address or telephone number. Contact uses the form. Never copy the owner's own CV into the repository.

### On this page on Teaching, Publications and About (v0.5.05.05)
The owner asked on December 26, 2026 for the "On this page" sidebar on these three pages, to reduce scrolling, and for a hamburger menu on tablets and phones. It is the section index of Research, with the same width, breakpoint, targets, focus and dismissal; see v0.3.03.14.09.

- Teaching lists the featured projects and each institution; Publications the search, the book and every year; About each section. Years stand two in a row, so that the whole list fits a laptop window.
- When a search hides a year, its link disappears too. The link to the search is offered only with JavaScript.
- At the end of a page the chosen section is marked as current, or the last one, because the last sections cannot reach the top of a tall window.
- The page itself keeps the remaining width: on About the biography no longer has a band across the window, and on Publications the buttons stand below a paper up to 1100px instead of 900px.

### Raised boxes on About and Publications (v0.5.05.06)
The owner asked on December 26, 2026 for the Education box to begin at the biography, and for a 3D appearance with highlights and shadows on it and on the introduction to Publications.

- `.raised-panel` has a border, a lit top edge, a shaded bottom edge and a shadow below, in both themes. Its color stays flat, so that text contrast is the same everywhere in the box. It does not react to the pointer, because it is not a control.
- On About the title spans the page; the biography and Education start level below it. On phones Education follows the biography.
- On Publications the box holds the introduction, the counts, their note and the profile links. The title stays above it.

### One look (v0.7.01)
The owner approved the plan that follows the UI/UX audit on December 26, 2026. These rules hold on every page and replace earlier sizes for single pages.

- Page titles are 48px on wide windows and at least 32px on phones. Section titles are 32px on wide windows and at least 26px on phones. Titles of groups inside a section, such as a year of papers, are 22px. The name in the hero keeps its own size.
- The main button of a card, list or section uses one blue, `--action`, in each theme. Games keep purple. Buttons that stand alone have 16px text. Those in cards and lists have 14.4px, so that an action bar stays on one line.
- No visible text is smaller than 14px.
- A search box has a visible label above or beside it. A gray hint inside it is not a label.
- A tile carries one label. A paper's result is always called "Main finding", and the way back from a research page always reads "Research overview".
- `verify_one_look` in `tests/http_browser.py` measures these on every page; the values are in `tests/design_contract.py`.

### Shorter paths (v0.7.02)
The owner approved these with the plan of December 26, 2026. They answer what the UI/UX audit found hard to reach.

- The title of a paper is plain text wherever the paper has its own buttons: on study cards, in popups and in the list of Publications. The owner decided this on December 26, 2026, after v0.7.02 had made every title a link, because the arXiv button already leads there. The title has the color of the text, without an underline, so that it does not look like a link. On the CV and on Students a paper has no buttons, so its title stays a link: to arXiv in a new tab, or to the journal when there is no arXiv version. On Students a paper with a study of its own opens that study.
- The hero of Home leads to the CV, to Research opportunities ("Work with me") and to GitHub. "Explore projects" is gone: it only moved the page to the tiles below.
- Research opportunities follow Research themes, before Featured research, on the page and in "On this page".
- About shows the portrait of Home below Education, no wider than 220px. On phones it stands at the top right of the biography, whose text flows around it.
- The footer has two rows. The first lists the pages and the CV at the left, and ORCID, Google Scholar and the SciX library at the right. The second has Privacy, Contact and Back to top at the left, and GitHub, X and LinkedIn at the right. Up to 1000px wide the groups are centered under each other.

### Phones (v0.7.03)
From finding 4, 5 and 13 of the audit, which the owner approved on December 26, 2026. "Phone" means a window up to 600px wide.

- The header is one line: the name, Menu, Contact and the color theme. Menu opens the same six links in three columns. Escape closes it and returns to the button. Up to 359px the line "Planetary Dynamicist" is left out. From 601 to 900px the six links stand in one row.
- On Teaching every university but the present one, and on Research the software, stand in a section that starts closed on phones. Its title is the button, and a note says what is inside, such as "2021–2024 · 9 courses". The section is open on wider windows.
- A link to such a section, or to something inside it, opens it. So does a window that becomes wider than 600px. What is open never closes by itself.
- Without JavaScript the menu and every section are open. On paper every section is complete.
- `open_menu`, `verify_menu` and `open_folds` in `tests/browser_support.py` and `check_folds` in `tests/http_browser.py` test this; the limits are in `tests/design_contract.py`.

### Address, icon and link previews (v0.7.04)
From finding 6 of the audit, which the owner approved on December 26, 2026.

- `data/site.json` holds the address of the site and whether search engines may list it. Links between pages stay relative. `scripts/addresses.py` makes everything that needs the full address: canonical links, link previews, `sitemap.xml`, `robots.txt` and the page for missing addresses. A move changes this file only.
- While `searchable` is false, every page says `noindex`. `robots.txt` still allows crawling, because a crawler has to open a page to read that. The page for missing addresses always says `noindex` and has no canonical address.
- The icon shows two suns above a dark horizon and must be recognizable at 16px. It holds no letters.
- Every page shares one preview picture: the two-star landscape of the home page with the name and role. The title and description come from the page. The home page is titled with the name.
- GitHub Pages shows `404.html` for every address that does not exist, at any depth, so it names files and pages from the root of the site. It says that the page is missing, offers the home page and the paper search, and repeats the four tiles of the home page.
- The posts of the old blog have no new address (decided with the plan). They reach this page, which says that the blog has ended.
- `tests/test_addresses.py` and `check_missing_page` in `tests/http_browser.py` test this.

### Project tiles (v0.7.02.02, covers and credits v0.7.02.03)
The owner asked on December 26, 2026 for better covers on the project tiles of Teaching and Research, for smaller tiles so that the pages are shorter, and for Students, Talks and Grants as tiles.

- A project tile is a row: a square cover, 112px wide or 80px on phones, then the kind, the title, one sentence and the two buttons. On phones the sentence and the buttons stand below the cover and use the whole width. This replaces the 16:9 cover on top. The Teaching Dashboard and the catalog on Research share it; Games keeps its own tiles.
- A JupyterBook shows its own logo. Any other cover is a photograph, a painting or a realistic rendering. The owner rejected cartoon drawings on December 26, 2026. What matters stays in the middle square, because the tile shows only that. The popup and the featured projects show the whole 16:9 picture.
- An image credit says who made the picture, with its license and a link to its source where there is one, and nothing else. It does not say what the picture is not, or what is unknown; that belongs in PROJECT_ARTWORK.md. A picture that needs no credit has none, and then no ⓘ button.
- The credit of a cover opens over the whole tile, because the cover is too small to hold it.
- Students, Talks and Grants are tiles of the same kind under Research opportunities. The whole tile opens the page, so any credits of these covers stand only under Image credits in the footer.
- `verify_project_tiles` in `tests/http_browser.py` measures the covers and heights; the values are in `tests/design_contract.py`.

### Visitor counts (v0.6.02.01)
The owner chose Google Analytics on December 26, 2026, first with a question to each visitor, and on the same day decided to count visits by default without a banner, as the old site did. The measurement ID is in `data/config.json`; without it there is no analytics.

- Privacy, at the bottom of each page, says what is counted and holds the choice to turn it off or on. The choice is kept in the browser and reaches other open tabs. Turning it off stops the counting and expires Google's cookies.
- In the European Economic Area, the United Kingdom and Switzerland, analytics storage is denied by region through Google's consent defaults. Google then sets no cookies but still receives a signal without them. Choosing "Count my visits" allows the cookies there too.
- A browser that sends Global Privacy Control or Do Not Track is not counted unless its visitor chooses to be. One that cannot keep the choice is never counted.
- Counted: page addresses without query and fragment, the referring page likewise, and `select_content` events. Their `content_type` is a kind of project, "paper: arXiv", "paper: Journal" or "paper: SciX", and their `content_id` is the record's id. Opening the form and sending a message are counted without any content.
- Never sent: names, email addresses, messages and search words. Advertising storage, Google signals and personalization are off, so Google reports country, language and device but not age, gender or interests. Enhanced measurement must be off at Google, because it would record activity in the contact form.
- Browser checks play a visitor who has turned analytics off, so that no check is counted. `verify_analytics` alone tries it, with a stand-in for Google.

### Contact form (v0.6.01)
The owner connected the form to Formspree on December 26, 2026. `data/config.json` holds the form's public address. The owner's email address exists only at Formspree.

- The request sends the site's origin as its referrer, never the page's path. Formspree's domain restriction needs the origin and marks messages without it as spam. No cookies are sent.
- Every outcome has its own sentence below the button: sent, an email address to correct, too many messages, a problem at the service, no messages accepted, no connection, and no confirmation within 20 seconds. After a failure the text stays in the form.
- The button keeps the keyboard focus while a message is on its way, and a second press does nothing.
- The privacy window names Formspree and what it receives, exactly when the form can send.
- Automatic checks answer in Formspree's place. They must never send a real message.

### Game cards and details (v0.4.01)
The owner approved the Games plan on December 24, 2026. A visitor should be able to learn what a game teaches, whether it runs on their device and how finished it is before opening it.

- Game tiles are compact since v0.4.03 (owner, December 24, 2026), so that the page stays short as games are added: the picture, the kind of game, the title, one sentence on what the game is about, Play and Details. A new row starts when a tile would be narrower than 230px. Up to 600px wide a tile is a row, with the picture at the left. All other information is in Details.
- Details states what to explore, the devices the game suits and what is ready to play, in that order, then a large first download if there is one. The facts come from the game's own repository, in words written for a player. Do not state a game version, because it would soon be wrong.
- "Play" replaces "Visit project" for games everywhere. It opens the game's own site in a new tab. No game, or part of one, loads inside this site.
- The Details popup stays short (owner, December 24 and 25, 2026): the pictures, a synopsis, the facts, Play and GitHub. The synopsis has at most 280 characters: the style of play, then one or two sentences on how the story begins, taken from the game's story bible, without spoilers. Do not reassure the reader ("nothing chases you", "a wrong answer costs nothing"), and leave places, controls and tips to the game itself. End with one line saying that a game is a separate website, and the artwork credit.
- From 601px wide the popup takes 92% of the window, up to 1120px, with 18px text; tiles use 17px for their sentence. Above 1000px, and on a window at least 601px wide but at most 600px high, such as a phone held sideways, the pictures stand beside the synopsis, the buttons and the facts. Upright phones keep one column and the compact sizes.
- Play and GitHub share one button style, that of the postcard action bar in the Games color. Give away no puzzle answers.
- Since v0.4.02 a card shows a real screenshot, cropped to 16:9 so that its subject is clear at card size. The popup starts with a gallery of up to six, one at a time, with a caption that says where in the game it is. It is the "In the media" carousel in one-card form: Previous, Next, arrow keys and swiping, and nothing advances by itself. The images are requested when the popup opens. The frame takes the shape of the game's first picture; letterbox a picture of another shape instead of cropping it.
- Choose scenes that show a place, not a solution: no solved apparatus, code, clue text or final area. Give each a short description for readers who cannot see it.
- The Games page has no search or project count, because a few tiles do not need them. Add them again if the list outgrows two rows on a computer.
- Since v0.4.03 a guide to PhysicsQuest RPG at an event follows the tiles, with a link under the page introduction. Give at most three pieces of advice, each under a bold name and addressed to the host.
- The Lost Laboratory belongs to PHYS 2425 only. Do not promote its use in class until the owner says that the game is finished (owner, December 25, 2026).
- The role-playing game is named "PhysicsQuest RPG". Mechanics Castle is its first area, not its name.

### Steady loading and printing (v0.3.05)
On phones the theme menu and the section menu close while the page is read, before `site.js` arrives, so the text below does not jump. Without JavaScript both stay open.

Every page prints in black on white, whichever theme is on. Menus, search, and buttons are left out, except a button that is also a title. An entry of a list or a guide is not split between two sheets when it fits on one.

A button that needs JavaScript is hidden without it. Play, a plain link, stays.

### Scientific terminology
In the site's own text write "Solar System", and use "Luna-mass" instead of "Moon-mass" or "Moon-sized". Published titles and quotations stay as printed.

## Design compliance before packaging (v0.3.03.14.05)
This document remains the authoritative design standard; no parallel style guide is introduced. Read applicable component documents before editing. Approved changes must update the standard, implementation and dependent assertions together. Never relax a constraint merely to pass a test. Shared CSS should implement approved dimensions; source and generated HTML checks enforce fixed and structural requirements, while rendered behavior requires browser evidence. The executable companion `tests/design_contract.py` records the initial Research constraints, not an independent authority. Research landing order: theme directory, three featured studies, opportunities, optional constellation, software/resources. No absolute constellation top-position limit. Six direct theme links; grid columns 1 at <=600px, 2 at <=900px, 3 above; 18px reading text and 44px action targets. Verify light/dark at 1440, 768, 390 and 320px. These values are inherited from .14.02–.04, not new dimensions. Other component constraints remain in force. Mandatory static design compliance before packaging is implemented in .14.06; targeted rendered checks when affected, comprehensive local checks when warranted and supported. All nine genuine hosted browser suites remain mandatory before promotion. Environmental blocks are not passes.

### v0.3.03.14.06
The .14.06 static validator enforces the existing Research body declaration (1.125rem at default 16px), named shared action minimum heights, header/postcard minimum widths, exact Research grid breakpoints and single-column featured layout. Generated HTML checks enforce section order, canonical direct theme links, full featured anchors and inline content, and contact action. This is a bounded source check, not a CSS cascade engine; rendered dimensions, other selectors, focus and overflow remain browser responsibilities.


### v0.3.03.14.07
Shared browser assertions consume approved target dimensions, Research typography, grid rules and viewport matrix from the executable companion. Static checks include shared navigation, footer and dialog minimum dimensions. Rendered checks remain independent measurements; no design values changed.


### v0.3.03.14.08 — Shared layout and asset consistency
Research uses the existing `.wrap` container (1160px maximum, existing responsive gutters); no independent Research width override. Landing uses one grid column without sidebar. Tile links inherit heading typography. Generated local CSS/JS URLs include full SHA-256 content fingerprints, checked against built bytes before packaging. Static negative tests reject width, grid and title overrides. Targeted Chromium Research checks passed 8/8 at 1440, 768, 390 and 320px in both themes, including header alignment, allocated width and heading hierarchy. Static preflight passed 113 tests. Hosted HTTP and author visual acceptance remain pending; no deployment or consolidation performed.

### v0.3.03.14.09 — Research navigation and public language

This revision supersedes the .14.08 single-column desktop landing rule and earlier miniature portrait treatments. Preserve the shared 1160px maximum wrapper and header gutters. Keep the wizard portrait and introduction in one vertically centered row with the original 220px portrait column. At 600px and below, place the portrait beneath the introduction, centered at up to 180px. Maintain the original aspect ratio, alternative text, local credit and footer provenance.

- Above 900px reserve 180px on the right for a sticky section index with the existing 20px gap. Keep the six topic tiles in the main column and the separate theme-page navigation on theme pages.
- At 900px and below use one full-width reading column. With JavaScript, pin a labeled **On this page** button and expand its list below it. With scripts unavailable, show all five links in normal flow. Keep 44px targets, visible focus, named destinations, current-location feedback and native fragment history. Dismiss on selection, focus leaving, outside click or Escape. Restore focus to the button on Escape and to the chosen section on navigation.
- Write headings, prompts, empty states, accessible names and dialog messages for readers. Explain what they can do and what the evidence covers. Keep implementation details in Design. Preserve publication limits, uncertainty, reuse disclosures, teaching dates, privacy information and unavailable service warnings.
- Update the executable contract and real browser assertions together. Check the outer wrapper against the header, then account for the section column and gap when checking available reading width. Verify actual placement after scrolling and opening the menu.

## Image verification (v0.3.03.14.10)

- A rendered image check waits for the image to finish loading, decodes it once and treats any failure as fatal. Wait on observed state, never on elapsed time, and do not retry.
- Displayed fallback artwork is correct behavior for readers but a failed check for the intended image. Dropped or truncated local requests also fail the HTTP suite.
- Failure output names the image URL, element, loading state, intrinsic and rendered dimensions, fallback state, viewport and theme.
- Before packaging, every local image, fallback, poster and stylesheet image must resolve with exact letter case, and each image file must be structurally complete.
- Injected fixtures use `strip_local_scripts`, which fails if the expected script tags are absent. No design values changed.

## Release checks on main (v0.3.03.14.11)

Supersedes the requirement to validate on a non-deploying branch before promotion. `main` deploys only from a successful build job containing the complete static checks and the browser suites selected by `ci_browser.py`. Keep that dependency strict. A failed run never publishes. Coverage, two-worker scheduling and assertions are unchanged.

## Browser check scheduling (v0.3.03.14.12)

Supersedes the two-worker rule. Use four workers and split a long suite only along independent screen sizes. A split must keep every page, theme, screen size and assertion, with a test that proves the full set is present. Never shorten the gate by dropping coverage.

Since v0.7.03.01 a suite may also be split by theme and by group of pages, and the parts run on several computers. The build job plans once, so the parts always add up to the whole, and deployment waits for all of them.

## Publications list (v0.5.01)

Approved with the v0.5.00 plan on December 25, 2026.

- The page lists every reviewed paper once: the studies of `data/publications.json` and the other papers of `data/papers.json`. Papers are grouped by year, newest first. The book has its own section above the list and below the search, which finds or hides it like a paper but does not count it (v0.7.03).
- Each entry shows the published title, up to five authors with the owner's name in bold, and the journal, volume and first page. "et al., including" names the owner when their name comes later. Chapters, research notes and preprints say so.
- Buttons use the postcard action style and stay on one line: View, arXiv, Journal, SciX, Cite. Cite opens the same popup as on a study, once SciX has supplied the entry (v0.5.02). Up to 360px the buttons sit closer together. Journal is the label for every published version, also a book or chapter (owner, December 25, 2026). Every paper on arXiv has an arXiv button; an unknown link is omitted. View appears only for a study with a story.
- Buttons sit beside the text from 1100px (900px before v0.5.05.05) and below it on smaller screens.
- The list is at least as tall as the window, so the search stays in its place when few or no papers match (v0.8.01).
- Search covers titles and all stored authors and ignores accents and capitals. Topic, year, "Papers I led" and "Has a research story" (v0.8.04) combine with it. The last one leaves the papers with a View button. The count is announced, and "Show all" resets every choice. "Exoplanet observations" is a topic of this list only, without a research page; the owner added it on December 25, 2026 for catalogs, surveys and discoveries of circumbinary planets.
- Controls appear only with JavaScript. Without it, and on paper, the whole list is there.
- `#paper-<ID>` is the address of an entry. It reveals the paper even when a filter hides it.
- Above the list stand the number of papers and, one line for each source, the total citations and h-index of SciX and of Google Scholar, then a short note for visitors, closed under "About these numbers" since v0.7.03: why the two differ, what an h-index means and the month of the last update (owner, December 25 and 26, 2026). It does not say how the numbers were collected. The CV shows the same lines. The SciX line appears after the first full reading. The counts cover everything on the page, the book included. If SciX has no record of some works, the note says how many it covers.
- Beside a single paper there is no citation count. The site shows no abstract.

## Labels for search engines (v0.8.01)

Approved by the owner on December 28, 2026.

- Home, About and Publications carry labels in the schema.org vocabulary that readers do not see (`scripts/labels.py`). Home names the site and the person, About describes the person, and Publications lists every paper and the book with authors, journal, date and addresses.
- Each research topic page names its title, description and keywords (v0.8.02).
- They only repeat what the page or the CV already shows, from the same data. They never contain an email address, a telephone number, a citation count or an abstract.

## Descriptions of research topics (v0.8.02)

Approved by the owner on December 28, 2026.

- A topic has two plain sentences: what it is, and what the owner studies. They explain or avoid technical terms.
- The technical terms stand in one muted line, "Keywords:", below the description on the topic's own page and nowhere else. They are never hidden: search engines ignore the keywords tag and ask that labels name only what readers can see.

## Shorter ways (v0.8.04)

Approved by the owner on December 28, 2026, after a review of the live site.

- A course with a book of its own, the resource with the role "primary", has the button "Open textbook" at the bottom of its tile. Related and companion resources stay in the details, because a link on the tile would imply that the course uses them. The rest of the tile still opens the details. There is no list of the current semester's courses, which would need care every term.
- A course note must stay true when the semester starts and ends: "Offered Spring 2027", not "Planned offering".
- On phones and tablets the button "On this page" shows the name of the section in view, on one line and without changing its height. Above the first section it says "On this page", and screen readers always hear those words first. A year reads "Papers from 2021" there. A name too long for the narrowest phones ends in "…".
- "View" keeps its short label, chosen by the owner on December 23, 2026.

## Bands on long pages (v0.8.03)

Chosen by the owner on December 28, 2026, from a comparison on the Research page.

- Research and Teaching have a tint behind every other section: `#e9f0f7` in the light theme and `#2b425c` in the dark one. On Research these are the themes, the featured research and the software; on Teaching the first and the last university. Short pages and Publications stay plain.
- A band (`.band`) spans the window, never makes the page wider, and the last one ends at the footer. Tiles inside take the color of the page, so that they stand out. "On this page" stays above the bands, and on phones its bar keeps the color of the page across the window.
- Text on the tint has a contrast of at least 4.5:1. Bands do not print and give way to the reader's own high-contrast colors.
- The colors and the sections are in `BAND` and `BANDS` of `tests/design_contract.py`.

## Links to other websites (v0.8.01)

- A link that has moved gets its new address. When a page is gone, link to another page about the same story and keep the original title and outlet; without one, remove the link.
- `scripts/check_links.py` opens all of them once a month, apart from the deployment: a website elsewhere never stops an update of this one.

## Browsers (v0.8.01)

- The site must work in current versions of Chrome, Edge, Firefox and Safari. Chromium runs every browser check. Firefox and WebKit, the engine of Safari, open every page and make every journey on a wide window and on a phone, before each deployment that is not limited to documents.
