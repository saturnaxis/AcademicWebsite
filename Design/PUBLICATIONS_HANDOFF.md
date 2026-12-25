# Publications and About milestone continuity — v0.5.00

Baseline: accepted Games v0.4.00. Confirm its release on GitHub first; see GAMES_ACCEPTANCE.md. DESIGN_PRINCIPLES.md stays the authority on design, DEVELOPMENT_WORKFLOW.md on versions, packages and checks, and PUBLICATION_SYNC.md on SciX.

## What exists
The Publications page links to the ADS library and other profiles. `data/publications.json` holds the seventeen studies of the Research pages, with citations read from SciX once a month. The About page has the profile and all media coverage.

## Settled
- Publications becomes a complete searchable list, without citation metrics (ROADMAP.md).
- SciX supplies paper lists, metadata and citations only. It is read once in full, then once a month, and saved as JSON.
- Publish no paper that the owner has not confirmed. Do not publish the owner's email address or private CV.

## To settle with the owner before building
- Which list is complete: the ADS library or the CV. The owner confirms the papers before they are published.
- Whether conference abstracts, theses and preprints belong in it.
- What About should contain beyond the present page.

## Known fault
On About, "Academic background" skips a heading level.

Keep the shared header, themes, dialogs, analytics rules and privacy rules. Work in this thread unless the owner allows a handoff.
