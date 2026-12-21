# Teaching milestone plan — v0.2.00

Accepted baseline: v0.1.00. Instant-first; explicit permission before handoff. Four featured projects plus dashboard tile; separate ETAMU, VSU and University of Nebraska at Kearney sections; teaching methods integrated into courses; featured owner-supplied caricature. Verify historical details before publication.

| Subrelease | Scope |
|---|---|
| 0.2.00.01 | Routes, schemas, shared header and theme control |
| 0.2.00.02 | Four featured project tiles plus dashboard tile |
| 0.2.00.03 | Thematic dashboard, search and filters; move catalog from landing |
| 0.2.00.04 | ETAMU courses and teaching methods |
| 0.2.00.05 | VSU and Nebraska history |
| 0.2.00.06 | Course resource relationships |
| 0.2.00.07 | Caricature and visual refinement |
| 0.2.00.08 | Accessibility and responsive verification |
| 0.2.00.09 | Consolidation and acceptance preparation |

Use changed-files archives, continuous main deployment and explicit milestone acceptance before official release. No private course or student records. The existing catalog remains on both routes temporarily, using one source of project metadata. Optional course fields: code, description, methods (nonempty strings when present); resources reference public education or game projects. No invented course records.

### v0.2.00.01 route cleanup
Owner requested removal of the short-lived Education route. The build no longer generates it; tests require its absence and navigate directly to Teaching. Internal education category and stable identifiers remain unchanged. Other redirects are unaffected.

### v0.2.00.02 implementation
Four featured project IDs are curated in `data/teaching-featured.json`; rendering resolves titles, artwork and destinations from the public project inventory. The five-tile action bar uses five desktop columns, two tablet columns with a spanning dashboard action, and compact horizontal artwork on single-column phones. Featured actions are independent of catalog search. The existing catalog remains until .03.

- v0.2.00.03: dedicated thematic catalog, five groups, three cross-listed educational games, and automatic milestone publication.


v0.2.00.04: ETAMU portfolio includes seven CV-listed courses and PHYS 321 as planned Spring 2027 (owner syllabus planning). Four canonical course resource relationships; other resource integration deferred to .06.


v0.2.00.05: VSU (8 courses) and UNK (3 CV entries) added in reverse chronological institutional order. Historical course codes omitted where not documented. Seven relevant canonical resource links; no unsupported historical methods.


v0.2.00.06: 12 typed course-resource relationships across 19 courses; no new project records. Professional service deferred to About (v0.5.00).

Owner correction: IntroAstro is not cross-listed on VSU or UNK course cards; retain the course records and dashboard project.

Owner correction: VSU is historical teaching only; no course-project cross-listings. Retain projects in the dashboard for future ETAMU reuse.

### Historical course description sources
Descriptions are paraphrased catalog topic summaries, not claims about individual teaching methods. VSU: [2010–11 astronomy catalog](https://www.valdosta.edu/academics/catalog/1011/ugrad/documents/ug284-329cours.pdf#page=18) (ASTR 1000, 1010K, 1020K, 3220, 3800, 4410); [2012–13 physics catalog](https://amp.valdosta.edu/academics/catalog/1213/ugrad/documents/UG_405-468cour.pdf#page=31) (PHYS 2700, 3820). UNK: [2026–27 physics catalog](https://catalog.unk.edu/undergraduate/courses/phys/) (likely equivalents PHYS 205/206, 100, 210). Appointment-year editions were not verified; retain CV titles and do not assign unverified UNK codes. No resource relationships changed.


v0.2.00.07: Teaching introduction uses the optimized owner-supplied caricature; desktop utilities follow primary navigation, narrow layouts retain upper-right controls with responsive DOM order. Remove redundant category navigation globally; contextual filters and dashboard access remain. Course data and workflows unchanged.

## v0.2.00.08 — Persistent media
Manually managed media under assets/media/ is deployed but excluded from custom source and patch archives. See Design/MEDIA.md for installation, checksums and privacy review. Hosted milestone confirmation remains mandatory.

## v0.2.00.09 consolidation
See [Teaching acceptance](TEACHING_ACCEPTANCE.md) for syllabus provenance, revised inventory, UNK layout, verification evidence and remaining gates. Canonical baseline comparison blocked by DNS; retained synchronization archive verified locally.


v0.2.00.09.03: Owner requests zero VSU and UNK course project associations (11 ETAMU links retained; 21 courses unchanged). UNK video heading, player and caption share a course-style bordered card with existing centered responsive layout.


## v0.2.00 — Accepted Teaching milestone
Owner approved formal acceptance on December 21, 2026, based on v0.2.12. Historical development identifiers are retained. See TEACHING_ACCEPTANCE.md for current evidence and outstanding hosted checks, and RESEARCH_HANDOFF.md for next milestone continuity.
