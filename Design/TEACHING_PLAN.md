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
