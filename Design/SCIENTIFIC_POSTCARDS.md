# Scientific postcards — v0.3.03 design contract

## Inventory (v0.3.03.01)
Baseline: GitHub archive comment f5026c2f0fc6731329709bb7aafa1753ee79c018 matches hosted run 137643618295 (68 unit tests, nine browser suites exit 0, 244.9 s browser wall time, successful deployment). Overlaying consolidated v0.3.02 changes only VERSION, CHANGELOG and three Design documents; all functional files match the tested snapshot. Owner visual approval: eight checks.

| Surface | Current source | Gap / next action |
|---|---|---|
| Home | content.py recent_activity → postcard(compact=True), highlights.json | Keep four paper cards and two resource cards; compact omits result today; provide concise result in future |
| Theme routes | content.py research_theme_page | Replace selected-paper lists with standard cards; preserve empty states and explicit memberships |
| Research landing / Leo | build.py derived theme details, leo.js theme selection | Keep concise linked paper list and route to standard cards; avoid crowding constellation |
| Connected research / Research through time | build.py derived papers, leo.js shared renderDetails | Shared detail variant; currently full author list, about and result only, no figure or importance/relevance |
| Publications | Existing bibliographic resources | Preserve full author metadata and defer full bibliography |
| CSS | scientific-postcard, activity-grid, postcard-links | Reuse paper surfaces, natural image containment, aligned actions and 44px links; test both themes |

## Canonical inventory
Four records, all figure=null, all projects=[] (direct project IDs), all DOI links present. Two explicit software URLs. No inferred software associations. Six leaf themes plus stellar-binaries umbrella; no automatic inheritance. Current leaf counts: exomoons 3, circumstellar-planets 2, other four leaves 0. Umbrella has 2 papers; counts overlap and are not a complete bibliography.

| ID | Scientific status to preserve | Candidate figure to review (not selected or licensed) | Software |
|---|---|---|---|
| briseno-2026-moon-packing | Numerical tidal evolution; modeled moon packing, conditional long survival | Stability/survival map or tidal evolution plot | AlanB2006/Moon-Packing |
| patel-2026-tidally-torn | Numerical prediction of moon escape, not observed occurrence | Survival time or tidal evolution plot | None recorded |
| wagner-2025-astrometry | Hypothetical planet and simulated detection sensitivity, not a detection | Astrometric signal or sensitivity plot | astrowagner/exomoonsim |
| beichman-2025-worlds-next-door | Observational candidate, not confirmed planet | Published imaging or observational constraints | None recorded |

All existing summaries and results are retained; scientific accuracy and figure selection must be checked against original papers in .02. Historical article-level CC BY evidence in RESEARCH_HIGHLIGHTS is not figure-level permission. Existing images are portraits, header art, project illustrations and teaching poster, not approved paper figures. Do not import private CV or use decorative art as scientific evidence.

## Presentation contract (planned, not implemented)
One canonical record in publications.json; highlights and themes reference IDs. Python static renderer remains authoritative for static cards. JS consumes a derived projection from build.py, not a second manually edited collection. Shared labels and author formatting should be generated or tested for parity. Preserve title, year, journal, first four authors then et al. only when needed; full authors remain canonical and accessible through bibliography/original paper. Preserve three guiding questions and scientific qualifiers. Use semantic headings appropriate to parent, unique instance IDs, escaped text, validated URLs, ordinary links (no embeds).

- Compact: homepage; concise three-question summary, brief main result, optional approved figure and caption, paper/software links. Keep row-bottom actions and resource cards distinct in semantics.
- Standard: theme pages; full three-question summary and result, optional approved figure with visible caption and attribution, links. Preserve empty states, relative paths, no-JS access and explicit leaf memberships.
- Detail: shared network/timeline panel; concise summary/result and expandable additional context if needed; optional approved figure only when readable, otherwise link to standard card. Keep graph selection, keyboard focus, filtering and native SVG/D3 parity. Leo theme selection remains a concise list with links to theme cards, not a second full graph/card renderer.

## Figure provenance contract (proposed schema for .02)
Current validator requires exactly path, alt, caption, credit for non-null figures. Do not change validator or production schema in .01. Extend in .02 with source_url (HTTPS), source_figure (number/panel or original calculation identifier), license (identifier or explicit permission basis), license_url where applicable, permission_status (approved only for public rendering), modifications (explicit none or description), and review evidence/date. Keep pending/denied candidates in a development inventory, not public figure objects. For author-generated figures record reproducible source/code and data provenance. Inspect third-party credits and license scope; attribution includes authors/source/license and changes. Do not assume article-level license covers every panel. Local optimized assets only; validate paths and metadata. Preserve natural aspect ratio, axis labels, units, legends, uncertainty and annotations; no cropping or decorative recoloring. Meaningful alt and visible caption explain scientific content. Text-only fallback omits figure entirely, with all summary/result/link content intact; no empty image frame or fabricated placeholder. Test null, approved, malformed and unapproved states in .02.

## Delivery and verification
.01 documentation and inventory only; no runtime/schema changes. .02 verify original papers and figure rights, extend schema and tests, import only approved assets. .03 implement responsive compact/standard components. .04 integrate theme pages and derived visualization detail data, preserve no-JS navigation. .05 audit all surfaces, both themes and 1440/768/390/320 widths, 44px targets, contrast, keyboard/touch, focus, figure containment, unique IDs, links, no external requests and full regression gate. Reuse existing suites rather than add redundant browser initialization. Consolidate only after acceptance. Preserve Teaching, privacy, media and CI/CD. Full bibliography and metrics remain later milestones.

## .02 implementation
Strict provenance validation implemented in scripts/content.py, including renderer rejection of unapproved figures. See CONTENT_SCHEMA.md for exact fields and RESEARCH_HIGHLIGHTS.md for pending review. Existing natural-aspect-ratio CSS and text-only behavior retained. No frontend redesign. Figure selection/import remains open pending primary assets and rights review.

## .03 implementation and revised sequence
Static compact cards now display the existing canonical result, grouped questions, blue titles, gold headings, secondary metadata, theme-specific surfaces and shadows, and 44px scholarly links. Resource cards use a separate class and neutral surface. No figure or publication metadata changes. .04 is approved figure selection/import when primary materials and permissions are available; .05 integrates theme and visualization surfaces; .06 performs final acceptance. Do not treat absent figures as approved or block useful text-only styling. Standard/detail integration remains pending.

## .04 bibliography-first revision
PUBLICATION_SYNC.md supersedes the previous sequence. Preserve current postcard visual identity and curated content. Future titles and SciX actions link to SciX, Read paper to DOI, Software to verified repositories; external links open securely in new tabs. Missing identifiers omit actions. Figure import moves to .09 subject to materials and permission; research integration .08, acceptance .10. No rendering change in .04.

## Versioned arXiv candidates (read-only audit carried forward in .08)

| Publication | Manuscript | Figure | Reported manuscript license | Outstanding review |
|---|---|---|---|---|
| Briseño | https://arxiv.org/abs/2607.14323v1 | 2 | arXiv distribution license | Separate author/publisher reuse rights |
| Patel | https://arxiv.org/abs/2511.03625v1 | 2 | CC BY 4.0 | Figure-level credits and source asset |
| Wagner | https://arxiv.org/abs/2509.13513v1 | 3 | CC BY 4.0 | Figure-level credits and source asset |
| Beichman | https://arxiv.org/abs/2508.03814v1 | 2 | CC BY 4.0 | Observatory/data credits and source asset |

These are prior audit findings, not fresh license verification. Original archives were listed but not inspected (0/4); no figure is cleared or imported. Prefer original source assets, then vector PDF extraction, then faithful PDF crop. Preserve scientific colors, labels, aspect ratio and credits; no dark-mode inversion. Require author selection and figure-level rights approval before publication. Expanded accessible figure dialog planned for .09.04.

## .09.01 — Source and authorization audit (2026-12-22)
**Permanent principle: separate asset acquisition from reuse authorization.** Acquire from versioned arXiv source, author repository or publisher; record the actual acquisition URL independently of the license authority. A publisher CC BY 4.0 license can authorize matching published material acquired elsewhere. Do not relabel a restrictive preprint license. Verify correspondence, third-party exclusions, credits and modifications before approving any asset. If correspondence cannot be established, use the licensed publisher figure instead. Record original filename, format, version/commit, checksum and comparison evidence in the development inventory before promotion. No change to public schema or figure=null records in this release.

| Candidate | Versioned manuscript and figure | License authority | Caption-level review | Asset status |
|---|---|---|---|---|
| Briseño | [2607.14323v1](https://arxiv.org/html/2607.14323v1), Fig. 2 | Published ApJ [DOI](https://doi.org/10.3847/1538-4357/ae8c33), CC BY 4.0; preprint remains non-exclusive distribution | Two Luna-mass moons, lifetime and eccentricity versus spacing, three tidal regimes; author contribution credits Briseño for plots | Repository PDF candidates; exact file and published correspondence pending |
| Patel | [2511.03625v1](https://arxiv.org/html/2511.03625v1), Fig. 2 | arXiv CC BY 4.0 | Four M2-dwarf lifetime panels, numerical and secular models; no explicit reproduction credit in caption | HTML image listed; source filename/format unknown |
| Wagner | [2509.13513v1](https://arxiv.org/html/2509.13513v1), Fig. 3 | arXiv CC BY 4.0 | Simulated recovery sensitivity, period and amplitude errors; no explicit reproduction credit in caption | HTML image listed; source filename/format unknown |
| Beichman | [2508.03814v1](https://arxiv.org/html/2508.03814v1), Fig. 2 | arXiv CC BY 4.0 | JWST/MIRI processed images; S1 candidate only in August 2024; programs 1618, 6797, 9252; retain applicable observatory/data credits | HTML image listed; source filename/format and credit review pending |

Evidence: [published Briseño article copy](https://www.researchgate.net/publication/412238474_Tidal_Evolution_of_Packed_Moon_Systems_around_an_Earth-mass_Planet) explicitly lists CC BY 4.0 and author contribution; [license terms](https://creativecommons.org/licenses/by/4.0/). The published discussion and preprint caption agree on the subject of Figure 2, not proof of identical artwork. No assumption about why the preprint license was selected.

Acquisition audit: all four https://arxiv.org/src/ versioned downloads were inaccessible to the retrieval tool. HTML captions inspected, binary assets not inspected. [Moon-Packing](https://github.com/AlanB2006/Moon-Packing) README and [figure map](https://github.com/AlanB2006/Moon-Packing/blob/main/docs/FIGURE_MAP.md) identify four manuscript-ready PDFs under `figures/reference/`, and Figure 2 reproduction from `data/sweeps/Luna/` using `moon-packing-figures --figures 2`. Directory listing inaccessible; no exact filename or claim that Figure 2 is among the four PDFs. Repository MIT covers code; README describes data/figure CC BY as proposed, not confirmed. Use journal license for matching published artwork. Published paper cites [Zenodo 21324826](https://doi.org/10.5281/zenodo.21324826); record inaccessible, repository README lists older DOI 20408204, do not substitute without verification. No repository code executed. All four assets remain pending, not approved. Next .09.02 acquire and compare original assets or faithful licensed PDF/HTML alternatives, request owner selection approval; .09.03 optimize and complete provenance; .09.04 integrate only approved assets. No public figures or live SciX changes.


## v0.3.03.09.02 — Curated figure acquisition
Four supplied versioned archives inspected; each selected asset occurs in the expected numbered figure environment after removing TeX comments. Original bytes and PNG previews are delivered separately for private review; no files under assets/ changed. Manifest records SHA-256, source filename, canonical publication ID, DOI, dimensions and pending permissions. Beichman PDF rendered with embedded JPEG truncation warnings; independent renderer and published comparison required before approval. All four previews visually inspected; publisher artwork correspondence and credit clearance remain pending. No figure is approved by extraction alone.


### v0.3.03.09.03
Offline candidates use lossless WebP, original PNG resolution or PDF crop-box rendering at 2400 px long edge. No recoloring or additional crop. Exact decoded pixel roundtrip verified. Independent MuPDF/Poppler comparisons are screening only; author visual and license approval remain required. Beichman JPEG warnings persist (mean RGB difference 1.9224/255); prior 2000×1125 preview aspect is superseded by 2400×1807 crop-box candidate, pending visual review.


## v0.3.03.09.04
Review candidates remain nonpublic. GitHub Actions artifacts in public repositories are not private; real candidate uploads are restricted to private repositories. Use local acquisition for the current public repository until a private review channel or reuse approval exists. Approved assets will be committed by reviewed human change with checksums and credits, not promoted by automation.

## Owner-directed presentation hierarchy (2026-12-22)
Home: four condensed recent research entries, with optional approved thumbnail, title, brief main finding and full detail action. Research landing: contextual previews in all three visualization modes; no standalone duplicate highlights. Theme pages and shared expanded dialog: full postcard with three questions, main result, approved figure/caption and available resource links. Publications: bibliographic records only. Reuse canonical records and shared components; omit unapproved figures and unavailable actions. See ROADMAP.md for implementation and acceptance.


### v0.3.03.09.05
The shared static renderer emits condensed and contextual main-result cards and full three-question cards. Inert templates provide contextual previews and full dialogs without duplicating canonical records. Existing scholarly links remain available without JavaScript. The shared modal lifecycle restores focus. Pending figure manifest entries are not rendered; canonical null figures remain text-only.

### v0.3.03.09.06
See FIGURE_ACCEPTANCE.md for the current per-figure review register, superseding earlier acquisition status. Author selection and reuse clearance remain separate gates.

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

## Reader-first Research contract (v0.3.03.14.01–.02)
This supersedes earlier landing-sidebar, no-featured-studies, two-column full-postcard and dialog-first requirements. See ROADMAP.md. Retain compact portrait, six direct theme links (three columns desktop, two tablet, one narrow phone), leaf sidebars, and 18px reading text. Future three curated inline postcards expose overview, main finding and approved primary figure interpretation without dialogs. Stable publication anchors and at most two activations from Research, excluding scrolling. Canonical records; directly associated video uses explicit click-to-load, no autoplay or unsolicited third-party requests, captions and ordinary links. Missing or unapproved media have text fallbacks. Preserve 44px controls, both themes, no-JS navigation and figure reuse approval. Leo remains available; explorer separation is later work.

## v0.3.03.15 — In-depth postcard
The full variant uses the optional `story` in each publication record (see CONTENT_SCHEMA.md) and the layout in DESIGN_PRINCIPLES.md. A record without a story keeps the earlier three-question layout; featured studies must have one. Condensed and contextual cards still use `summary` and `result`.

All four current records have stories, written from the versioned manuscripts below. The author corrected the terminology and the coronagraph sentence on December 23, 2026; approval of the complete text is not yet recorded.

| Study | Statement checked | Limit kept in the text |
|---|---|---|
| Briseño, arXiv 2607.14323v1 | At most two Luna-mass, three Pluto-mass or five Ceres-mass satellites | Simulation; long survival needs tides weaker than the present Earth–Moon system |
| Patel, arXiv 2511.03625v1 | M4 lifetimes typically under 10 million years; M0 up to about a billion | Simulation of Luna-mass companions; survival beyond five billion years needs smaller moons or weaker tides |
| Wagner, arXiv 2509.13513v1 | About 0.2 Earth masses at 0.1 mas, hourly, for five years | Forecast for a hypothetical planet, not a detection |
| Beichman, arXiv 2508.03814v1 | Source seen in August 2024, not in February or April 2025 | Candidate only; more observations needed |

The figure layout is tested with approved site artwork as a private fixture. No scientific figure is public. All four selected figures still await reuse clearance; see FIGURE_ACCEPTANCE.md.

## v0.3.03.16 — Figures, simulations and video
All four records show their author-approved figure under CC BY 4.0. Each caption explains what to compare in 30–50 words and links the license and the published paper. Compact and contextual cards stay text-only. See FIGURE_ACCEPTANCE.md for sources.

The video component is tested with private fixtures in `tests/postcard_fixtures.py`. No public record has a video, because none was confirmed for the four current studies.

**Simulations from the original site.** The owner supplied the [original Research page](https://www.billyquarles.com/latest-research) media in `wix-media files.zip`. All files below play without errors from start to finish.

| File | Content | Study | Use |
|---|---|---|---|
| `Nice_5pl[26.197].mp4` | 68 s, 1920 × 1080, 35.6 MB. Five giant planets and a planetesimal disk over about 50 million years | Instabilities in the Early Solar System Due to a Self-gravitating Disk (2019AJ....157...67Q) | Add in .18 with a reviewed record. Re-encode first: it is large, and jumping ahead shows decoding errors |
| `alphaCenA_[1.000,000]`, `045`, `090` and `180` (MP4 and GIF) | 10–13 s each. A planet orbit around Alpha Centauri A at mutual inclinations of 0°, 45°, 90° and 180° | Quarles & Lissauer (2016), Long-term Stability of Planets in the α Centauri System ([2016AJ....151..111Q](https://ui.adsabs.harvard.edu/abs/2016AJ....151..111Q/abstract), DOI 10.3847/0004-6256/151/5/111), confirmed by the owner on December 23, 2026 | Add in .18 with a reviewed record |

**Patel et al. interview (public in .17).** The owner matched https://www.youtube.com/watch?v=eJvsEVhTSzw to Patel et al. (2026). YouTube's oEmbed service gives the title "AAS Journal Author Series: Billy Quarles on 2026AJ....171...11P" and the channel AAS. The series listing at https://cococubed.com/journal_pages/author_series_listing.shtml links the same video and paper. The video itself could not be opened from the development environment, so its description names only the speaker and series, and `captions` is `unconfirmed`. Set it after checking the caption button on YouTube.

**Kipping video.** The owner supplied https://www.youtube.com/watch?v=Blej3YvveCI: "We Discovered a New Exomoon Candidate!!", Cool Worlds, January 13, 2022, 29:16, presented by David Kipping. Its description links Kipping et al. (2022), "An Exomoon Survey of 70 Cool Giant Exoplanets and the New Candidate Kepler-1708 b-i" (2022NatAs...6..367K). Use `kind` `explanation` and `source` `authors` in .18. Check caption availability on YouTube first, and present the moon as a candidate.

**Rights for the two older simulations.** Both papers predate the CC BY 4.0 policy of October 2021. [AAS Journals](https://journals.aas.org/article-charges-and-copyright) leave control of reproduction with the original authors, and the owner is the first author of both. Record the owner's approval and the citation; do not label these files CC BY 4.0.

## v0.3.03.18 — Stories from the original research page
Facts come from the papers themselves (arXiv versions), and titles, authors, journals and DOIs from Crossref. Stories await author review.

| Study | Main support | Media |
|---|---|---|
| Kipping et al. (2022) | [arXiv 2201.04643](https://arxiv.org/abs/2201.04643): 70 planets, one candidate, about 2.6 Earth radii. Disputed by [Heller & Hippke (2024)](https://ui.adsabs.harvard.edu/abs/2024NatAs...8..193H/abstract); defended in [arXiv 2401.10333](https://arxiv.org/abs/2401.10333) | Cool Worlds video, captions unconfirmed |
| Quarles & Kaib (2019) | [arXiv 1812.08710](https://arxiv.org/abs/1812.08710): delays limited to a few tens of millions of years; 8 of 32 five-planet runs lost an ice giant within 50 million years | `early-solar-system.mp4`, which matches the example run in Figure 9 |
| Quarles, Li & Lissauer (2019) | [arXiv 1911.08431](https://arxiv.org/abs/1911.08431): median variation 1.43° around alpha Centauri A with three neighboring planets; roughly 30° to 50° around B with a Luna-like moon | None |
| Quarles et al. (2018) | [arXiv 1802.08868](https://arxiv.org/abs/1802.08868): about 150 million simulations; no strong evidence for a pile-up; room for an interior planet in five of nine systems | None |
| Quarles et al. (2017) | [arXiv 1704.02261](https://arxiv.org/abs/1704.02261): 18,527 simulations; planet f likely rich in volatiles. The 2021 sentence rests on [Agol et al.](https://arxiv.org/abs/2010.01074) | None |
| Quarles & Lissauer (2016) | [arXiv 1604.04917](https://arxiv.org/abs/1604.04917): habitable-zone orbits persist; broad instability at 75° to 105°; larger retrograde region | `alpha-centauri-tilts.mp4` |

**Prepared files.** `early-solar-system.mp4` is the full 68 s original at 1280 × 720, 9.4 MB instead of 35.6 MB, and decodes without errors. `alpha-centauri-tilts.mp4` places the four original clips side by side in step, crops empty space and replaces the small tilt labels with larger ones. The 90° original ends at 77.5 stellar orbits, so its last frame stays on screen while the others run to 100. No orbit was redrawn. Older figures from the original page stay unpublished until their reuse is approved.

**Citation details.** Volume, issue, page and issue month come from each journal's Crossref record, read on December 23, 2026. The formats follow the [ADS export help](https://ui.adsabs.harvard.edu/help/actions/export): all authors in BibTeX, and in AASTeX all authors up to three, otherwise the first three and "et al." The help page describes a limit of five, which .18 followed; the code SciX runs uses three, so .19 corrected it. Two differences from an ADS download are deliberate: the keywords and the ADS credit note are omitted. Author names are written as in the study record, which can differ slightly from ADS. The month and issue number of Kipping et al. (2022) are those of the journal issue, March 2022.

## v0.3.03.20 — Remaining stories from the original research page

Journal details come from Crossref and, for the MNRAS issue month, from the journal's issue page. None of these studies has an approved figure yet, so the cards are text only. The stories await author review.

| Study | Main support | Limit kept in the text |
|---|---|---|
| Satyal et al. (2022) | [arXiv 2208.03604](https://arxiv.org/abs/2208.03604): 7 ± 1 Ceres-mass, 4 ± 1 Pluto-mass or 3 ± 1 Luna-mass moons; ten million orbits of the innermost moon | Tides left out; Briseño et al. (2026) found lower limits with tides |
| Quarles et al. (2021) | [arXiv 2105.00034](https://arxiv.org/abs/2105.00034): outer limit can be much less than half the Hill radius; timing shifts typically 10 minutes or less | Predictions, not detections |
| Quarles et al. (2020) | [arXiv 1912.11019](https://arxiv.org/abs/1912.11019): about 700 million simulations; limits near 8%, 4% and 10% of the binary separation | Likelihood within the simulated star pairs |
| Hong et al. (2019) | [arXiv 1904.07929](https://arxiv.org/abs/1904.07929): a planet of about 30 Earth masses or more near the stability limit is highly unlikely. The orbit of about 1,100 days is from [arXiv 1512.00189](https://arxiv.org/abs/1512.00189) | Lighter planets are not ruled out |
| Quarles & Lissauer (2018) | [arXiv 1801.06131](https://arxiv.org/abs/1801.06131): up to nine Earth-mass planets, four around A and five around B; runs up to ten billion years | What is possible, not planets that exist |
| Quarles, Lissauer & Kaib (2018) | [arXiv 1801.06116](https://arxiv.org/abs/1801.06116): about 0.1 to 0.3 au more room for prograde orbits and about 1 au for retrograde ones | Simulations of up to a billion years |
| Barnes et al. (2016) | [arXiv 1602.00053](https://arxiv.org/abs/1602.00053): low-tilt cases vary about as little as Earth with its Moon; one main chaotic zone at high prograde tilt | Hypothetical fast-spinning Venus; tides left out |

Software links: [exomoon-in-binaries](https://github.com/saturnaxis/exomoon-in-binaries) and [ThreeBody_Stability](https://github.com/saturnaxis/ThreeBody_Stability). The README of each names its paper.

## v0.3.03.23 — Original figures and a short video

**Figures.** Nineteen figures join eight studies; FIGURE_ACCEPTANCE.md lists sources and reuse. Studies with several show them in this order: the figure that answers the headline first, then supporting ones.

**Kurzgesagt video.** The owner matched https://www.youtube.com/shorts/28T91fgkpkA to Satyal et al. (2022). YouTube's oEmbed service gives the title "How Many Moons Could Earth Handle?" and the channel Kurzgesagt – In a Nutshell. [TheTVDB](https://thetvdb.com/series/kurzgesagt-in-a-nutshell/episodes/9922617) gives July 27, 2023, one minute and the topic. The video could not be opened from the development environment, so the description states only that much, and it is labeled "Independent source".

**Review.** The author approved the seventeen stories on December 23, 2026, with one correction to Quarles, Lissauer & Kaib (2018). This closes the "await author review" notes above. The paper gives the gain for backward orbits as about 1 AU. YouTube creates captions automatically, so the author asked not to pursue them; `captions` stays `unconfirmed` and the site makes no statement.
