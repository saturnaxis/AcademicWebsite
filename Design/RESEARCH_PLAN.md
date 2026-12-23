# Research inventory and architecture — v0.3.01
Baseline: accepted v0.2.00 source archive. Hosted official release and tag not independently confirmed.

Existing inventory: eight research projects, two stable research theme IDs (exomoons, stellar-binaries), four recent publication records. Existing catalog groups remain unchanged. Proposed theme taxonomy: circumstellar planets, circumbinary planets, exomoons and tides, habitability and climate, co-orbital dynamics, solar system dynamics. Preserve existing IDs and publication associations; refine them only with evidence. Solar system dynamics has no dedicated project in the current research catalog. Research guides and tutorials are resource types rather than scientific themes.

| Existing project ID | Proposed theme association |
|---|---|
| ThreeBody_Stability | Circumstellar planets |
| CBP_stability | Circumbinary planets |
| exomoon-in-binaries | Exomoons and tides; stellar binaries |
| exomoons-in-Mdwarfs | Exomoons and tides |
| Ice-ages-in-AlphaCen | Habitability and climate |
| Trojans-in-Alpha-Cen | Co-orbital dynamics |
| exoplanet-binary | Circumstellar and circumbinary planets; reference |
| spock-tutorial | Computational methods; theme association pending review |

These are provisional associations, not newly verified scientific claims. No external repository or figure rights verification was performed. Keep full bibliography and metrics on Publications.

## v0.3.01 sequence
- .01: inventory, overview ordering, compact shared footer.
- .02: reconcile taxonomy and stable identifiers with CV and existing metadata.
- .03: validate canonical project/theme relationships and plan dedicated routes.
- .04: regression audit and consolidate v0.3.01.

Later v0.3.02: theme pages and Research presentation, including owner-supplied creative portrait with provenance. No private CV publication.

## CV reconciliation (.02)
Reviewed the private CV research interests and publication entries 1–63. Six public leaf themes now render from data/research.json; stellar-binaries remains a compatibility umbrella with two children, not a seventh tile. Exomoons retains its existing ID. Existing publication records and links are unchanged; umbrella membership does not imply that a paper belongs to both children.

| Leaf ID | Representative CV entries (private source numbering) |
|---|---|
| circumstellar-planets | 27, 32, 41, 42, 46 |
| circumbinary-planets | 19, 29, 36, 40 |
| exomoons | 2, 5, 6, 8, 15, 22, 28 |
| habitability-climate | 18, 26, 34, 35, 39 |
| multiplanet-dynamics | 3, 12, 13, 41, 43, 62 |
| solar-system-dynamics | 11, 38, 44, 52 |

These are illustrative evidence references, not a complete bibliography or imported publication associations. Broaden co-orbital dynamics to multiplanet and co-orbital dynamics; formation spans circumstellar, circumbinary and solar-system work. Numerical integration, stability classifiers, astrometry, transit timing and climate modeling are methods, not additional theme records. Guides and tutorials remain resources. Existing project associations above are provisional; .03 will validate and encode them and plan routes. No private CV, new figures or results are included.

## Canonical relationships (.03)
The eight existing project IDs are now referenced by role in research.json. The binary exomoon project retains an umbrella association because its description does not establish a specific host orbital configuration. Alpha Centauri climate and Trojan projects also support circumstellar research. The binary guide supports both binary planet themes; SPOCK is a methods reference for circumstellar and multiplanet stability. No dedicated solar-system project is currently cataloged. The four recent publications retain their original associations; Wagner and Beichman additionally map to circumstellar planets based on their Alpha Centauri A titles (CV entries 6 and 7). Briseño and Patel remain exomoon papers (entries 2 and 5); habitable-zone wording alone does not establish a climate study. Direct publication/project links remain unchanged because topical similarity does not establish software provenance. Six leaf routes render minimal linked lists from canonical metadata; richer presentation is deferred to v0.3.02. No external repository or figure verification was performed.

## Architecture audit (.04)
All six leaf routes retain canonical project/reference roles and explicit publication membership. Empty catalog sections describe the current selection, not absence of scholarly work. Integrated HTTP coverage adds 12 targeted visits (each leaf in both themes, complementary 1440/390 widths), preserving the existing 56 comprehensive cases and two-worker gate. Static navigation and fail-closed contact markup tests now include all leaf routes. No extra browser suite or build. Hosted timing and complete browser verification remain pending. Consolidate v0.3.01 after hosted verification; v0.3.02 should develop landing-page hierarchy, accessible theme cards and richer theme presentation before importing figures.

## Consolidated v0.3.01
All four architecture subreleases are consolidated locally. Historical notes above remain as development evidence; current canonical relationships are those in research.json and publications.json. Hosted verification remains pending. The approved next deliverable is the right-facing Leo constellation centered conceptually on Regulus; see [RESEARCH_CONSTELLATION.md](RESEARCH_CONSTELLATION.md) for the authoritative six-subrelease plan, superseding earlier presentation proposals.

## v0.3.02.01
Research introduction and static right-facing Leo framework now precede the existing canonical theme links and software catalog. See RESEARCH_CONSTELLATION.md for coordinate sources and provisional assignments. No publication weights or D3 runtime yet.

## Bibliography-first revision (.04)
Use the reviewed canonical SciX-derived collection for future research views; only explicitly curated theme associations count toward graph memberships. Unclassified accepted papers remain bibliography-only. Preserve selected-scope labels until integration; personal metrics only on Publications. See PUBLICATION_SYNC.md and ROADMAP.md for revised sequence.

## Reader-first Research contract (v0.3.03.14.01–.02)
This supersedes earlier landing-sidebar, no-featured-studies, two-column full-postcard and dialog-first requirements. See ROADMAP.md. Retain compact portrait, six direct theme links (three columns desktop, two tablet, one narrow phone), leaf sidebars, and 18px reading text. Future three curated inline postcards expose overview, main finding and approved primary figure interpretation without dialogs. Stable publication anchors and at most two activations from Research, excluding scrolling. Canonical records; directly associated video uses explicit click-to-load, no autoplay or unsolicited third-party requests, captions and ordinary links. Missing or unapproved media have text fallbacks. Preserve 44px controls, both themes, no-JS navigation and figure reuse approval. Leo remains available; explorer separation is later work.


### v0.3.03.14.04 — Supporting Research sections
Research landing order: introduction, six themes, three featured studies, research opportunities, optional Heart of the Lion, complete software catalog. Opportunities use the canonical binary research guide and existing privacy-safe Contact dialog; no claim of funded openings. Existing constellation modes remain intact until .20. Students, Talks and Grants links await their actual routes. Hosted promotion safeguards remain mandatory.
