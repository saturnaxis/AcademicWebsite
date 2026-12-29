# Roadmap
0.0.01 prototype; 0.0.02 multipage architecture; 0.0.03 artwork; 0.0.04 architecture corrections; 0.1.00 architecture acceptance; 0.2.00 Teaching; 0.3.00 research; 0.4.00 games; 0.5.00 publications and CV; 0.6.00 contact and analytics; 0.7.00 whole-site UI/UX audit, then SEO/accessibility/performance; 0.8.00 migration audit; 0.9.00 beta; 1.0.00 launch. Target May 15, 2027; Wix expires June 20, 2027.

## Current Research development map — 23 December 2026

**Planning baseline** — v0.3.03.13.02. v0.3.03.13.03 is conditionally accepted by the owner. v0.3.03.14.01 establishes the reader-experience contract; remaining infrastructure evidence is mandatory before promotion to main. No milestone acceptance or publication is implied.

**Reader goal** — Someone asking “What do you research?” can see the question, evidence and main finding by scrolling. Someone looking for a particular paper can go directly to its postcard. The constellation is an optional way to explore connections.

This plan supersedes the earlier restrictions on featured studies and landing-page tiles, the two-column publication grid and the requirement to open details for the main story. Earlier entries below record previous decisions and test results. Keep a single theme directory on each page. Retain existing routes, stable IDs and shared components.

**Current checkpoint** — v0.3.03 is consolidated with the owner's approval of December 23, 2026, after v0.3.03.24 passed the hosted checks and was deployed. v0.3.04 added Students, Talks and Grants and is on `main` since December 24, 2026, and so is v0.3.05, the acceptance check of all Research pages. The owner accepted the Research milestone, v0.3.00, the same day; see RESEARCH_ACCEPTANCE.md. v0.3.06 adds carousels of media coverage to the homepage and About, which the owner asked for on December 24, 2026. v0.4.01 to v0.4.04 built the Games page, and the owner accepted the Games milestone, v0.4.00, on December 25, 2026; see GAMES_ACCEPTANCE.md. v0.5.01 to v0.5.05.06 built Publications and About, and the owner accepted the milestone, v0.5.00, on December 26, 2026; see PUBLICATIONS_ACCEPTANCE.md. Earlier checkpoints below are historical. See DEVELOPMENT_MAP.md for what remains open.

### Delivery order

The numbers below are proposed work packages. Complete each in order with a reviewable change and focused checks. Preserve the existing validation and release policies.

| Stage | Scope | Ready for review when |
|---|---|---|
| v0.3.03.13.03 | Verify the development and PR workflow before UI work | Conditionally accepted: exact source, nine suites, two workers, full promotion gate and no candidate deployment verified. Actual focused rejection, intentional failure isolation, PR validation and branch protection remain mandatory before main promotion. |
| v0.3.03.14 | Simplify the Research landing page | **Consolidated December 23, 2026.** A compact introduction and six direct theme links precede the existing interactive. No duplicate theme directory. Preserve existing links while moving sections. |
| v0.3.03.15 | Build one responsive Scientific Postcard | **Uploaded to `main`.** One full-width article per row, with the overview and result visible inline. Verify a long title, text-only study and approved test media. Preserve the compact homepage variant. |
| v0.3.03.16 | Integrate figures, simulations and YouTube | **Implemented; four figures public, video tested with private fixtures.** Verify media associations, enlargement, click-to-load video, captions, source links, privacy and unavailable-media behavior. Use private fixtures where rights are pending. |
| v0.3.03.17 | Apply the template to all six theme pages | **Implemented.** Study index and shareable anchors lead directly to readable postcards. Move related software below the studies. Verify keyboard navigation, Back and direct URLs. |
| v0.3.03.18 | Migrate selected stories and curate the landing page | **Deployed; stories approved December 23, 2026.** Reconcile the original research page with reviewed records. Choose three complementary studies, verify the media or use text fallbacks, and complete the landing layout. |
| v0.3.03.19 | Read citations from SciX | **On `main`; monthly since .20.** SciX supplies arXiv numbers and citations by DOI. Answers are checked and saved in one JSON file, with stored values as the backup. SciX's agreement is still open. |
| v0.3.03.20 | Expand coverage and test scale | **Deployed; stories approved December 23, 2026.** Add reviewed studies in batches. Validate cross-theme reuse, search, video filtering, deep links and performance using private 50-, 100- and 200-record fixtures. |
| v0.3.03.21 | Simplify Heart of the Lion | **On `main`.** Keep Leo on Research. Move Connected research and Research through time to an optional explorer with direct links back to studies. Verify equivalent navigation without the graph. |
| v0.3.03.22 | Review the complete reader experience | **Deployed December 23, 2026.** Meet the acceptance checks below, record outstanding content permissions and obtain hosted and owner review before proposing minor consolidation. |
| v0.3.03.23 | Add the original figures and a carousel | **Deployed December 23, 2026.** Requested by the owner during the .22 review. Nineteen figures for eight studies, one popup per study, and a short video for Satyal et al. (2022). |
| v0.3.03.24 | Add the early Venus figure | **Deployed December 23, 2026.** The owner confirmed reuse with attribution, and that both 2016 stability maps show Alpha Centauri B. |
| v0.3.03 | Consolidate the reader experience | **Consolidated December 23, 2026.** The steps above are one release. |
| v0.3.04 | Students, Talks and Grants | **On `main` December 24, 2026.** Three pages under Research, from the owner's CV. The owner confirmed that the students agree to be named. Linked from Research opportunities and the theme page menu. |
| v0.3.05 | Check all Research pages | **Deployed December 24, 2026.** Links, reading order, accessibility, text, speed, loading and printing on ten pages. See VERIFICATION.md. |
| v0.3.00 | Research milestone | **Accepted December 24, 2026.** Version and documents only. Its deployment publishes the official GitHub release. |
| v0.3.06 | In the media | **On `main` December 24, 2026.** |
| v0.4.01 | Clearer game cards | **On `main` December 24, 2026.** The full Games plan is in GAMES_HANDOFF.md. |
| v0.4.02 | Game screenshots | **On `main` December 24, 2026.** v0.4.02.01, on `main` the same day, widens the popup and rewrites the details for players. |
| v0.4.03 | Compact games page | **On `main` December 25, 2026.** |
| v0.4.04 | Check all Games pages | **On `main` December 25, 2026.** See VERIFICATION.md. |
| v0.4.00 | Games milestone | **Accepted December 25, 2026.** Version and documents only. Its deployment publishes the official GitHub release. |
| v0.5.01–v0.5.05 | Publications and About | **On `main` December 26, 2026.** The steps are in PUBLICATIONS_HANDOFF.md. |
| v0.5.00 | Publications and About milestone | **Released December 26, 2026.** Version and documents only. |
| v0.6.01 | Contact form | **On `main` December 26, 2026.** The owner received real messages from a phone and a computer. |
| v0.6.02 | Visitor counts with permission | **On `main` December 26, 2026.** |
| v0.6.02.01 | Visitor counts without a banner | **On `main` December 26, 2026.** The owner saw a visit arrive. |
| v0.6.03 | Final check | **Done December 26, 2026.** Nothing to change, so not released. |
| v0.6.00 | Contact and analytics milestone | **On `main` December 26, 2026.** Version and documents only. |
| v0.7.01 | One look | **On `main` December 26, 2026.** Not deployed: a browser check failed. v0.7.02 carries it. |
| v0.7.02 | Shorter paths | **On `main` December 26, 2026.** |
| v0.7.02.01 | Paper titles as plain text | **On `main` December 26, 2026.** |
| v0.7.02.02 | Smaller project tiles with new covers | **On `main` December 26, 2026.** Shortens the Dashboard and Research, which was planned for v0.7.03. |
| v0.7.02.03 | Logos and pictures on project tiles, shorter image credits | **On `main` December 26, 2026.** |
| v0.7.03 | Shorter pages on phones | **On `main` December 27, 2026.** |
| v0.7.03.01 | Faster checks on GitHub | **On `main` December 27, 2026.** Four computers share the browser checks. |
| v0.7.04 | Ready for the domain: icon, link previews, page addresses, site map and a "page not found" page | **On `main` December 27, 2026.** |
| v0.7.05 | The move to www.billyquarles.com | **On `main` December 27, 2026.** The owner changed the settings at GitHub and Squarespace, and the site answers at its own domain since December 28. |
| v0.7.00 | Audit and domain milestone | **On `main` December 28, 2026.** Version and documents only. |
| v0.8.01 | Links and browsers: outside links checked monthly, labels for search engines, X and LinkedIn, checks in Firefox and WebKit | **On `main` December 28, 2026.** |
| v0.8.02 | Plainer descriptions of the research topics, reviewed by the owner; keywords on the topic pages; retired files and unused drawings leave the repository | **On `main` December 28, 2026.** The owner deleted the retired files. |
| v0.8.03 | A tint behind every other section of Research and Teaching | **On `main` December 28, 2026.** |
| v0.8.04 | Textbook links on course tiles, the section in view on the phone menu button, a filter for papers with a story | **On `main` December 28, 2026.** Not deployed: a check stopped it. |
| v0.8.04.01 | A steadier check of the textbook buttons; the pages stay the same | **Built.** |
| v0.8.00 | Launch checks milestone | Planned, after the first monthly update on January 1, 2027. |

### Research landing page

1. **Research** — Answer the central question in a few sentences. Pair the introduction with the 220px wizard portrait and center it below the text at up to 180px on phones. Use a sticky section index on the right and a sticky On this page menu at 900px and below. Retain the Tatooine portrait on Circumbinary planets.
2. **Explore my research** — Use a 3 × 2 desktop grid of direct links to Circumstellar planets, Circumbinary planets, Exomoons and tides, Planetary habitability and climate, Multiplanet and co-orbital dynamics, and Solar System dynamics. Use two columns at 601–900px and one at 600px or below. Keep the sidebar on theme pages.
3. **Research opportunities** — Give students an obvious starting point through the binary research book and Contact. Link to research software, Students, Talks and Grants as available. Retain access to the complete software catalog throughout the transition.
4. **Featured research** — Show three complete postcards selected for complementary stories. Aim for a figure-led result, a simulation and a collaborator explanation. Draw from the same publication records as the theme pages. Home continues to show compact recent activity. Avoid automatically repeating that feed here.
5. **Heart of the Lion** — Keep Leo right-facing, fixed stellar anchors, Regulus, the ETAMU connection and accessible topic selection. Papers by topic and year, and their connections, are in one optional explorer below the constellation (.21). Retain local D3, native SVG, ordinary links, reduced motion and incomplete-coverage disclosures. On phones offer a readable topic list and a timeline grouped by year.
6. **Software and resources** — Keep the searchable project catalog directly accessible.

### Theme pages and direct access

Start with a brief theme introduction, then **Browse studies**, complete postcards, related software and resources, and related themes. Omit empty groups. Keep the desktop theme sidebar compact. Use an accessible jump-to-study control on phones. Provide title search and a **Has video** filter when useful. Keep ordinary links available without JavaScript.

Give each study a stable primary theme URL and publication-ID fragment. An illustrative pattern is `/research/exomoons/#study-<publication-id>`. Render the same record on other relevant theme pages. Links from Home, Publications, featured stories and the explorer should reach the study directly. A shared URL must work on first load and reveal the target even when filters would hide it. Preserve scroll position and filters on Back.

| Starting on Research | Maximum activations, excluding scrolling |
|---|---|
| Read a featured overview or finding | 0 |
| Open a featured figure or video, or open a theme with readable studies | 1 |
| Reach a named study in a theme, open a paper from its inline card or activate its video | 2 for each independent task |

Keep the study index visible or directly actionable on mobile so opening navigation does not consume an extra step. Count access to the video player separately from any play gesture required by the browser.

### Scientific Postcard standard

- Lead with an approachable question or headline of 6–14 words. Retain the complete publication title, year, journal and abbreviated author credit. Keep full authors and citations in the publication record.
- Write a 60–90 word overview covering the question, astronomical significance and relevance to the reader. Use the three questions as an editorial checklist. Present a 25–45 word main finding with the study's limitations and uncertainty intact.
- Show one legible primary figure with a 30–50 word explanation of what to compare and what the comparison reveals. Keep meaningful alternative text, source, figure number and credit visible. Offer enlargement and optional secondary figures. Treat word counts as editorial targets.
- Use subtle paper borders, theme-aware depth and existing blue/gold hierarchy. On desktop place text and figure side by side within a single wide card. Stack on narrow screens in reading order, with the figure immediately following the overview and finding. Never shrink axes to force a second column.
- Provide descriptive actions only when available, in one action bar: arXiv, Journal, Main figure, YouTube video or Simulation, Software, Audio overview and Cite. Reserve dialogs for optional detail. The core explanation must remain visible without interaction.

### Media and migration

| Available material | Presentation |
|---|---|
| Figure only | Visible figure and interpretation beside or below the story |
| Simulation or video only | Prominent preview with a centered play control and a sentence on what to watch for |
| Figure and video | Keep the figure visible and place the video preview directly below the main story. Avoid tabs and carousels. |
| No cleared media | Publish the reviewed text and source link without empty frames or inactive controls |

Start with the [original Research page](https://www.billyquarles.com/latest-research). Pilot the Alpha Centauri obliquity comparison, early Solar System instability simulation and Kepler-1708 b-i candidate explanation. Match each to a verified paper before migration. Preserve the distinction between simulations, candidates and confirmed observations.

Attach reviewed video references to the publication ID. Record title, creator, URL, relationship to the study, optional timestamp, caption availability and preview rights. Prefer the authors' explanation or simulation. Label interviews and third-party coverage clearly. Use a local authorized poster or a text play control. Load the YouTube player only after explicit activation, with no autoplay or initial third-party thumbnail requests. Keep an ordinary YouTube link, a text alternative and a fallback for blocked playback. Preserve persistent media and archive exclusions.

The owner confirmed CC BY 4.0 reuse of the four selected figures on December 23, 2026. Keep any other candidate out of public builds until reuse is documented. Public figure integration may remain deferred beyond v0.3.03. Record each exception explicitly and retain useful text-only versions.

### Acceptance and later milestones

Check Research and all six theme routes at 1440, 768, 390 and 320 CSS pixels in both themes. Verify direct access, readable plots and captions, 44 px controls, keyboard order, Escape and focus restoration, touch, contrast, reduced motion, no-JavaScript links and zero unsolicited video requests. Confirm optional media loads only as needed. Update superseded layout assertions with equivalent reader-task checks. Preserve privacy, Teaching and the full two-worker hosted gate.

Keep the remaining Research milestone work for Students, Talks, Grants and opportunities in scope. v0.5.00 owns the complete searchable bibliography, citations, overall metrics and a constellation of three papers per theme. v0.6.00 retains reviewed synchronization and verified citation relationships. The basic SciX connection, which supplies arXiv numbers and citations during deployment, was moved forward to v0.3.03.19 by the owner, ahead of wider coverage. Adding a bibliography entry does not automatically create an interpreted postcard or an inferred theme association.

## Historical roadmap and implementation notes

## v0.0.03 — visual identity and project presentation

| Subrelease | Scope | Status |
|---|---|---|
| 0.0.03.01 | Instant workflow and design principles | Complete |
| 0.0.03.02 | Homepage typography, spacing and identity | Complete |
| 0.0.03.03 | Reusable tiles and artwork standards | Complete |
| 0.0.03.04 | Education presentation | Complete |
| 0.0.03.05 | Research presentation | Complete |
| 0.0.03.06 | Games presentation | Complete |
| 0.0.03.07 | Details dialogs and shared navigation | Complete |
| 0.0.03.08 | Responsive, accessibility and regression checks | Complete |
| 0.0.03.09 | Consolidation, cleanup and packaging | Complete |

The v0.1.00 milestone was explicitly accepted by the owner on December 20, 2026; official publication remains a separate manual step.

## v0.0.04 — Architecture corrections

| Subrelease | Scope | Status |
|---|---|---|
| 0.0.04.01 | Source reconciliation, continuous deployment, clean builds | Implemented locally; reconciliation pending |
| 0.0.04.02 | Release automation and workflow hardening | Implemented locally; external acceptance pending |
| 0.0.04.03 | Security and privacy | Implemented locally; external acceptance pending |
| 0.0.04.04 | Inventory and asset provenance | Implemented locally; external acceptance pending |
| 0.0.04.05 | Accessibility and responsive verification | Implemented locally; external acceptance pending |
| 0.0.04.06 | Consolidation and acceptance | Implemented locally; external acceptance pending |

## v0.0.07 — Academic architecture refinement

| Subrelease | Scope | Status |
|---|---|---|
| 0.0.07.01 | Teaching route, four homepage tiles, accepted architecture | Implemented locally |
| 0.0.07.02 | NASA Kepler-16b artwork and cartoon alternative | Implemented locally |
| 0.0.07.03 | Light/dark themes and persistent preferences | Implemented locally |
| 0.0.07.04 | Mobile navigation and reserved Contact | Implemented locally |
| 0.0.07.05 | Social footer and professional profile configuration | Implemented locally |
| 0.0.07.06 | Scientific Postcard and structured content schemas | Implemented locally |
| 0.0.07.07 | Curated recent activity and four verified research summaries | Implemented; figures pending |
| 0.0.07.08 | Real HTTP browser tests and shared components | Implemented; hosted verification pending |
| 0.0.07.09 | Consolidation and comprehensive regression audit | Consolidated; acceptance pending |

Later milestones: 0.1.00 architecture accepted (publication pending); 0.2.00 Teaching action bar, thematic dashboard and institutional history; 0.3.00 dedicated research themes, scientific postcards, students, talks, grants and opportunities; 0.4.00 Games portfolio; 0.5.00 searchable scholarly publications and About/CV; 0.6.00 reviewed bibliographic synchronization, dated citation metrics, contact and analytics; 0.7.00 whole-site UI/UX audit, then accessibility/SEO/performance; 0.8.00 Wix migration audit; 0.9.00 beta; 1.0.00 launch. No DNS changes before approval.


### v0.0.07.03 — Coordinated themes
System preference is the default; explicit light/dark choices persist locally independently of analytics. The light header replaces the earlier space illustration with an AI-generated hypothetical rocky circumbinary landscape, not the surface of gaseous Kepler-16b. Scientific connection: Yadavalli, Quarles, Li & Haghighipour (2020), Effects of flux variation on the surface temperatures of Earth-analog circumbinary planets, MNRAS 499, 1506, ADS 2020MNRAS.499.1506Y. `kepler16-light.webp` is illustrative, not a simulation or NASA artwork. Dark artwork retains NASA credit. Mobile Contact placement remains deferred to .04.


0.0.07.05: shared social footer and validated profile configuration implemented; X and LinkedIn await confirmed URLs.

## v0.0.07.06 — Structured content

Validated content collections and reusable static Scientific Postcards established; see [CONTENT_SCHEMA.md](CONTENT_SCHEMA.md). Actual research records and homepage activity remain deferred to v0.0.07.07. Public CV requires explicit privacy review before publication.

## Current milestone status
Publications and About v0.5.00 accepted by owner December 26, 2026; and tagged. Contact and analytics v0.6.00 was accepted by owner December 26, 2026 and tagged. Audit and domain v0.7.00 is built; see AUDIT_ACCEPTANCE.md. Games v0.4.00 was accepted by owner December 25, 2026 and tagged. Research v0.3.00 was accepted by owner December 24, 2026 and tagged. Teaching v0.2.00 was accepted by owner December 21, 2026 and tagged. Begin with a scoped Instant-first subrelease plan after hosted confirmation. The site moved to its own domain in v0.7.05; the Wix plan stays until the new address has worked for a while.

Research development initiated at v0.3.01.01; see RESEARCH_PLAN.md for scoped subreleases.


## Research presentation — v0.3.02
v0.3.01 architecture consolidated locally; hosted verification pending. The owner-approved Heart of the Lion constellation supersedes the earlier theme-card presentation plan. See RESEARCH_CONSTELLATION.md for six subreleases and acceptance gates. Later Research and Publications milestones remain unchanged.


## v0.3.02.10

v0.5.00 development (revised by the owner on December 25, 2026): the constellation shows three papers for each theme, the most cited, the most interesting and the newest, instead of the complete bibliography. v0.6.00 development: synchronize reviewed bibliographic records and introduce citation edges only from verified relationships.

## v0.3.02 consolidation
v0.3.02 consolidated on owner authorization; visual acceptance complete, hosted regression pending. Next minor release v0.3.03: scientific postcards and research figures, after successful hosted verification.

## v0.3.03.01
v0.3.03.01 inventory and design contract complete. Next .02 figure selection and provenance, .03 responsive presentation, .04 integration, .05 acceptance; see SCIENTIFIC_POSTCARDS.md.

## v0.3.03.02
Provenance infrastructure implemented; scientific asset approval/import pending. Resolve before figure-specific acceptance; responsive presentation can be developed with null figures.

## v0.3.03.03
Independent postcard visual identity implemented. Revised sequence: .04 verified figure import (pending materials), .05 research integration, .06 accessibility and acceptance. Figure import may be deferred explicitly if materials remain unavailable; no fabricated assets or permissions.

## v0.3.03.04 — revised bibliography-first sequence
Supersedes .03's proposed sequence and moves basic SciX integration forward from v0.6. .04 architecture; .05 offline retrieval/validation; .06 canonical merge and scholarly links; .07 monthly/manual workflow with permission gate; .08 research associations and visualization integration; .09 approved figure import when available; .10 acceptance. Full searchable Publications UI remains v0.5; advanced integrations remain v0.6. See PUBLICATION_SYNC.md. No live activation until permission documented.

## v0.3.03.05
Offline fixture engine implemented; .06 canonical merge and links next. Live transport, actual metrics wire mapping and larger aggregate batches remain activation prerequisites.

## v0.3.03.06
Offline merge candidate and complementary links implemented. .07 workflow design remains next; live transport, permission, identity, metrics schema and aggregate capacity remain gates. Full bibliography promotion and display remain pending.

## v0.3.03.07
Monthly/manual offline workflow and isolated rollback smoke check implemented. Live job hard-disabled; reviewed human merge into main is the proposed future deployment trigger, not an implemented promotion path. .08 research integration next; permission, identity, actual API schema, metrics capacity and production promotion remain gates.

## v0.3.03.08
Research projection separates bibliography size from explicitly associated publications; synthetic candidates remain isolated. Revised figure sequence: .09.01 versioned arXiv source and license audit; .09.02 selection and extraction; .09.03 optimization and provenance; .09.04 approved postcard integration; .10 accessibility and acceptance. No figure import or live synchronization in .08.

## v0.3.03.09.01
Versioned captions and article-level licenses reviewed; Briseño publisher CC BY 4.0 resolves article-level concern. Source archives and Zenodo inaccessible; repository figure map provides PDF/reproduction leads. .09.02 extraction and correspondence/owner approval next; .09.03 optimization and provenance; .09.04 approved integration; .10 acceptance. No assets approved yet.


## v0.3.03.09.02 — Curated figure acquisition
Revised sequence: .09.02 manifest and private extraction; .09.03 offline reusable acquisition/optimization script with bounded safe archive handling, checksum verification and fixtures; .09.04 separate manual/manifest-triggered figure workflow and permission-gated SciX resolver probe; .09.05 approved postcard integration; .09.06 rendering and acquisition regression; .10.01 navigation audit; .10.02 landing page direct theme links; .10.03 theme page consistency; .10.04 accessibility and navigation depth verification; consolidate only after acceptance. Ordinary builds remain offline and use approved local assets.


### v0.3.03.09.03
.09.03 offline acquisition implemented. .09.04 remains separate workflow and permission-gated resolver probe; no live calls enabled. .09.05 integration only after approval.


## v0.3.03.09.04
Workflow and offline contracts implemented; hosted verification and private review channel remain pending. .09.05 approved postcard integration remains gated by reuse and visual acceptance; .09.06 regression and .10 navigation unchanged.

## Owner-directed organization and visual roadmap (2026-12-22)
This plan supersedes the remaining .09.05–.10 scopes above; it does not change VERSION or claim implementation. Desktop audit observed deployed .09.03 at 1363 × 936; mobile and hosted acceptance remain pending.

| Subrelease | Scope and acceptance target |
|---|---|
| 0.3.03.09.05 | Condense four homepage research entries to title, brief main finding, optional approved thumbnail and detail action; retain Teaching/Games activity. Research landing page has contextual previews in constellation, network and timeline, not a standalone duplicate highlights section. Dedicated theme pages use full postcards; shared expanded dialog and canonical publication data. Publications stays bibliographic. Text-only fallback for unapproved figures. |
| 0.3.03.09.06 | Verify figure correspondence, credits, reuse and author visual approval, Beichman independent render comparison, legibility, aspect ratio, responsive postcard variants and accessible dialog behavior. No unapproved assets in public output. |
| 0.3.03.10.01 | Audit actual navigation paths, spacing, theme tiles, duplicate Regulus label, faint network edges, sparse timeline, theme page consistency and mobile layouts; establish measurable baseline and acceptance checklist. |
| 0.3.03.10.02 | Compact introduction and wizard portrait whitespace; place all six direct theme links near top, before optional visualization; reuse Teaching-style tinted tile surfaces and subtle depth; target two clicks from homepage to primary theme content. Preserve deep links and software catalog. |
| 0.3.03.10.03 | Remove duplicate Regulus contextual label, improve network edge contrast in both themes, improve sparse timeline/empty states without inventing records; retain right-facing Leo, native SVG fallback and local D3. Theme pages retain shared navigation/theme controls, related project tiles, full postcards and hide empty guide sections. |
| 0.3.03.10.04 | Verify all six theme routes, all three modes, both themes, desktop/tablet/phone, keyboard/focus restoration, contrast, navigation depth, no duplicate landing-page highlights, figure fallback and existing nine hosted browser suites. |
| 0.3.03 | Consolidate only after author acceptance and hosted regression verification; explicitly document any approved deferrals. |

Figure synchronization hosted verification, public-repository review policy, renderer parity and authenticated SciX permission/response remain unresolved gates. No live requests or automatic promotion; ordinary builds remain offline. Text-only layout work may proceed without figure clearance, but public figure integration may not. No change to later milestones.


### v0.3.03.09.05 implementation
Shared condensed, contextual and full postcards implemented; .09.06 remains figure acceptance and regression. Navigation and visualization polish remain in .10.01–.10.04.

### v0.3.03.09.06
Private candidate integrity and manuscript correspondence verified; see FIGURE_ACCEPTANCE.md. Author approval, reuse clearance and Beichman warning disposition remain pending. Proceed with .10 navigation work without promoting figures; consolidation requires explicit disposition of outstanding gates.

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
Research architecture baseline complete; see RESEARCH_VISUAL_AUDIT.md for measurable .10.02–.10.04 acceptance targets. All four author figure approvals retained; reuse pending. Next .10.02 layout only.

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

## v0.3.03.12.01–.04 — Research interface optimization
Serial implementation following the live .11.07 audit: compact heading/intro/navigation; adjacent publication and topic context plus visualization density; bounded software cards and two-column scholarly exhibits; regression contract and cumulative patch. See RESEARCH_VISUAL_AUDIT.md and VERIFICATION.md. Hosted nine-suite success and new author visual review are required before v0.3.03 minor consolidation. Preserve all four private author-approved figure candidates with separate reuse gates and text-only public fallbacks. No automatic publication or live SciX enablement.

## v0.3.03.12.05 and proposed v0.3.03.13
Responsive sidebar regression synchronization (.12.05) precedes renewed hosted and author acceptance. Proposed .13 development: .13.01 common preflight contracts and targeted smallest-first checks; .13.02 non-deploying branch/PR validation with exact-candidate promotion safeguards; .13.03 demonstrate complete nine-suite success and failure isolation, review performance and owner acceptance. See DEVELOPMENT_WORKFLOW.md. No workflow changes in .12.05; no consolidation until approved. All existing release and figure reuse rules remain.


### v0.3.03.13.01 — Preflight candidate

Reconstructed .12.05 from archived incremental updates; hosted baseline run 138423470651 accepted. Run `python scripts/preflight.py` for static build, required media integrity, JS syntax and unit tests without installing browser dependencies. Add `--page research/` for real HTTP checks of the landing and all six theme routes at 320, 390, 768 and 1440 pixels in both themes. Add `--full` for the existing nine-suite two-worker gate. Focused checks are not comprehensive acceptance. No production workflow or site appearance changes. Chromium executable unavailable locally; hosted browser acceptance pending. .13.02 will introduce isolated branch/PR validation; .13.03 requires hosted evidence before .14 UI redesign. Portraits will occupy a stable right rail, duplicate theme navigation will be removed while retaining accessible alternatives, and contextual overlays must preserve focus and scroll.

### v0.3.03.13.02 — Isolated candidate validation

Added a read-only development push and main-target PR workflow with exact checkout SHA and VERSION diagnostics, shared static preflight, optional manual focused checks, all nine full suites with two workers, and a separate fail-closed full promotion check. Production Pages/release/sync workflows and frontend remain unchanged. Focused manual runs deliberately cannot pass the promotion check. Branch protection configuration and hosted positive/negative workflow evidence remain owner-controlled .13.03 acceptance requirements. See DEVELOPMENT_WORKFLOW.md for setup and bootstrap instructions.


## v0.3.03.13.03 — Conditional hosted acceptance (owner approved)

Runs 138423470651 (main) and 138761136655 (candidate) each passed nine suites with two workers. Browser wall times 274.90 and 280.28 seconds respectively (+5.38 s, +1.96%). Summed reported suite times 548.05 and 559.47 seconds. Candidate run had no deployment. Retain two workers; two observations do not establish a trend. Actual focused rejection, intentional failure isolation, main-target PR validation and branch protection evidence remain outstanding and mandatory before main promotion. No gate waiver.

## v0.3.03.14.01 — Reader experience contract

The current map above is normative for future Research work; historical conflicting decisions are superseded, not erased. The three-question framework is editorial rather than three mandatory visible headings. Full postcards are inline, with complete titles, accessible overview, qualified main finding and cleared figure interpretation. Related video is prominent, optional, explicitly activated and never a prerequisite for understanding. Keep canonical publication IDs and direct anchors; no nested interfaces for core content. Use one theme directory per page, readable mobile stacking and 44px controls. Preserve all nine suites and exact-source comprehensive promotion.

| Subrelease | Scope |
|---|---|
| .14.01 | Documentation and acceptance contract (this patch) |
| .14.02 | Compact introduction and six direct theme links |
| .14.03 | Three curated featured-study slots and direct access; text fallback until media cleared |
| .14.04 | Reposition existing constellation and opportunities; defer advanced explorer migration to .20 |
| .14.05 | Existing design principles and initial executable constraints |
| .14.06 | Automated design compliance and preflight integration |
| .14.07 | Browser assertion reconciliation and Research acceptance |

Documentation-only patch: no executable files or workflow changes. Hosted evidence applies to .13.02, not a new candidate. Full baseline source unavailable in this session; reconcile this map against other Design documents before .14.02 and run preflight on the applied repository. Public VERSION unchanged pending repository reconciliation.


### v0.3.03.14.03 — Featured research
Three editorial IDs in `data/research-featured.json` reference canonical publications: Briseño (moon packing), Patel (tidal survival), Beichman (nearby planetary systems). Full inline postcards and stable `paper-` anchors require no dialog or JavaScript. Existing figure permissions remain unchanged; no unapproved media or new video associations. Full visual redesign remains .15. Hosted acceptance and four infrastructure checks remain pending.


### v0.3.03.14.04 — Supporting Research sections
Research landing order: introduction, six themes, three featured studies, research opportunities, optional Heart of the Lion, complete software catalog. Opportunities use the canonical binary research guide and existing privacy-safe Contact dialog; no claim of funded openings. Existing constellation modes remain intact until .20. Students, Talks and Grants links await their actual routes. Hosted promotion safeguards remain mandatory.

### v0.3.03.14.06
.14.06: static CSS/HTML design gate integrated into shared preflight; .14.07: reconcile remaining browser assertions and complete Research acceptance. No changes to promotion requirements.


### v0.3.03.14.07
Next: hosted candidate acceptance of .14.07 before Research landing consolidation; preserve all promotion gates.


### v0.3.03.14.08 — Shared layout and asset consistency
Research uses the existing `.wrap` container (1160px maximum, existing responsive gutters); no independent Research width override. Landing uses one grid column without sidebar. Tile links inherit heading typography. Generated local CSS/JS URLs include full SHA-256 content fingerprints, checked against built bytes before packaging. Static negative tests reject width, grid and title overrides. Targeted Chromium Research checks passed 8/8 at 1440, 768, 390 and 320px in both themes, including header alignment, allocated width and heading hierarchy. Static preflight passed 113 tests. Hosted HTTP and author visual acceptance remain pending; no deployment or consolidation performed.

### v0.3.03.14.10 — Regression reliability

The hosted image decoding failure is reproduced and corrected. Next is .14.11, hosted and author visual acceptance, followed by Research landing consolidation as .14.

### v0.3.03.14.11 — Single-branch release checks

Uploads go to `main` and deploy only after all checks pass. This replaces the .13.03 requirement for pull request and branch protection evidence before promotion, unless pull requests are used again.

### v0.3.03.14.12 — Faster browser checks

Browser checks use four workers with the HTTP suite split by screen size. Next is author visual acceptance and Research landing consolidation as .14.
