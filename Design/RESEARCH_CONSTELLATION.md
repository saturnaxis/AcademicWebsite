# The Heart of the Lion — v0.3.02 visualization plan

Owner-approved concept: use Leo to connect astronomy, research and East Texas A&M’s Lion identity. Regulus (the heart of the lion) represents the unifying question: How do gravitational interactions shape the formation, evolution and habitability of planetary systems? The visualization is the primary Research landing-page navigation, with ordinary accessible links to all six existing theme routes retained.

## Astronomical and visual design
- Right-facing Leo: head and Sickle on the right, Denebola on the left. Derive fixed anchors from verified right ascension and declination, using a documented projection and orientation; record source and epoch. Do not treat the earlier stylized prototype as measured coordinates. Supporting stars such as Chertan may be structural only. Regulus is the conceptual, not geometric, center. Theme-to-star assignments remain provisional until layout review.
- Keep principal stars and constellation lines fixed as the bibliography grows. Use restrained secondary nodes, collision avoidance and progressive disclosure. Distinguish astronomical lines, curated conceptual connections and publication-derived edges with labels and line styles, not color alone.
- Dark mode resembles a night sky; light mode resembles a traditional astronomical atlas. Gold highlights Regulus and selection, with tested contrast. No continuous motion; honor reduced-motion preferences. Preserve responsive layout and compact footer.

## Data and rendering
- Derive graph data from canonical research.json, publications.json and projects.json. Preserve stable IDs, explicit leaf membership and umbrella references without implicit inheritance. No duplicate bibliographic dataset. Count unique papers per theme and shared papers per pair; use minimum visible node size and bounded halo scaling. Do not equate publication volume with importance or claim that topical similarity proves software provenance.
- Clearly label the current four-paper selection as incomplete; do not present it as career totals or infer historical trends from missing records. Timeline uses verified publication years and discloses coverage. Add reviewed metadata through the canonical inventory; full bibliography presentation and citation metrics remain on Publications.
- Prefer locally vendored, version-pinned D3.js with license and provenance; no CDN, tracking or runtime external dependency. Separate graph derivation from rendering; native JS/SVG fallback consumes the same graph. Keep a static text/link alternative even with JS disabled. D3 may position secondary nodes, never principal anchors.
- Keyboard-operable selection, visible focus, accessible names and descriptions, non-hover-only details, Escape/focus restoration for dialogs, touch targets and responsive layout. Provide equivalent information in text; optional pan/zoom must not trap keyboard or page scrolling.
- Default constellation overview; optional publication network and evolution/year view. Theme selection reveals description, topics, scoped publication counts, related work and links to theme pages. No invented results, private CV or unverified scientific figures. Owner-supplied creative portrait is separate from scientific visualization.

## Six independently verifiable subreleases
| Version | Scope | Acceptance gate |
|---|---|---|
| 0.3.02.01 | Research introduction, Leo identity and design | Approved narrative, portrait provenance, verified anchor source and right-facing projection plan |
| 0.3.02.02 | D3 constellation prototype | Local pinned library, stable principal anchors, recognizable Leo in both themes |
| 0.3.02.03 | Publication-driven graph data | Deterministic unique counts and shared edges, explicit incomplete-data disclosure, canonical validation |
| 0.3.02.04 | Topic expansion and navigation | Accessible selection, details, canonical theme links and resource roles |
| 0.3.02.05 | Publication and evolution views | Verified years, filters, scoped counts and empty states |
| 0.3.02.06 | Native SVG fallback and audit | Renderer parity, no-JS links, keyboard/touch, reduced motion, all supported widths/themes, measured performance |
| 0.3.02 | Consolidation | Regression evidence, matching VERSION/CHANGELOG and cumulative patch |

Use Instant only; ask explicit permission before agentic handoff. Preserve two-worker verification, existing coverage, Teaching, privacy, media packaging and milestone-only official publication. Reuse the existing browser gate; measure additional cost rather than promise zero overhead. No constellation implementation in v0.3.01.

## v0.3.02.01 anchor specification
Coordinates in `data/leo-anchors.json` are decimal degrees transcribed from the IAU WGSN Bulletin 2 (seven named stars) and the SIMBAD J2000 positions reproduced by Arcosmos (epsilon and eta). The IAU table does not explicitly specify epoch in the retrieved excerpt; treat its values as fixed catalog reference positions, not epoch-of-date astrometry. Cross-check against Heavens-Above rounded positions and the IAU OAE Leo chart. Local equirectangular projection: x = 320 − 15 cos(19°)(RA − 162°), y = 150 − 15(Dec − 19°), north up, east left. No proper motion or independent astrometric reduction. The static SVG is a framework, not a live sky chart. Edges are a selected conventional figure, not official IAU boundaries.

Provisional theme assignments retain adjacent binary themes at Algieba and Adhafera, exomoons at Rasalas adjacent to habitability at Algenubi, multiplanet dynamics at Zosma near solar-system dynamics at Denebola. Regulus is the central question; Chertan and eta Leonis are structural. These are spatial metaphors, not claims about planets orbiting these stars.

Sources: https://www.iau.org/static/science/scientific_bodies/working_groups/280/WGSN_bulletin2.pdf ; https://arcosmos.space/constellations/leo ; https://www.astro4edu.org/media/diagrams/pdf/leo-constellation-map_en.pdf .

## v0.3.02.02 implementation status
Native SVG progressive enhancement implemented first because npm registry DNS access failed. D3 7.9.0 remains the preferred candidate, not an installed or verified dependency. Do not vendor an unrelated bundled legacy D3 without upstream provenance and license. The native renderer uses fixed build-generated SVG anchors and canonical theme card content; no publication weights or motion. Seven native buttons provide full keyboard and touch selection, with a live details region and ordinary canonical links. D3 acceptance remains open until an authentic distribution and license are available. Static SVG and links remain when scripts are unavailable.

## v0.3.02.03
Owner-supplied D3 7.9.0 minified distribution and ISC license from supplied d3-7.9.0 source archive are vendored under js/vendor. Research only loads the library, locally, before leo.js. D3 square-root scaling and SVG attribute selection have native equivalents. Fixed anchors are unchanged. Canonical unique paper counts and pairwise intersections drive bounded halos and dashed shared-paper edges; no implicit umbrella inheritance, animation or invented connections. The current selection is incomplete. Network and timeline views remain deferred. No independent upstream checksum verification.


## v0.3.02.04
Selected themes expand inline into canonical projects, guides, selected papers and related leaf themes. Related themes are derived only from explicit sibling membership or shared selected papers. Related-theme buttons return focus to the new selector; Regulus clears expansion. No new astronomical nodes or timeline. Resource links open in a new tab with explicit accessible labels.


## v0.3.02.05
Optional network and categorical publication-year views use canonical paper IDs, explicit leaf memberships and recorded years. Stable full-catalog positions survive filtering; no inferred citation edges, continuous animation or career trends. Default constellation and static links remain. Shared SVG attribute helper supports D3 and native rendering.


v0.3.02.06: shared-paper edges are visible only for the selected endpoint; Regulus and mode changes reset selection. Contextual star names and full topic tooltips, gold selection and compact controls preserve fixed geometry. Wizard on Research; Tatooine on Circumbinary planets.


## v0.3.02.10

v0.3.02.10: labeled native HTML publication and topic controls, SVG membership edges, thematic year lanes, shared canonical details and filter-stable slots. Both renderers share the same controls.

## v0.3.03.21 — constellation and explorer
The network and evolution modes of .05 and .10 left the constellation. `research_explorer` in `scripts/build.py` writes them as one closed `<details>` with a list by topic and year, and the second part of `js/leo.js` adds the menus and the connected view from that list. The constellation keeps its fixed anchors, topic buttons, summary panel, topic cards and local D3 with the native fallback. The embedded graph data now holds only what the constellation shows. See DESIGN_PRINCIPLES.md for the rules.

## v0.5.03 — three papers for each topic
Counts, rings and shared lines come from the complete list of papers. The embedded data holds up to three papers for each topic with their reasons. See DESIGN_PRINCIPLES.md for the rules.
