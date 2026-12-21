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
