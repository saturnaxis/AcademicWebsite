# Publications and About milestone acceptance — v0.5.00

The owner accepted the Publications and About milestone on December 26, 2026, based on v0.5.05.06 (commit 1ccafbb).

## What was accepted
- A Publications page with 65 papers and book chapters and one book. Visitors can search titles and authors, filter by topic and year, open the arXiv and journal versions and SciX, and copy a citation.
- The number of papers, and the citations and h-index of SciX and Google Scholar. Both update once a month from saved files.
- Three papers for each topic in the Heart of the Lion: the most cited, the most interesting and the newest.
- An About page with the biography, education, positions, honors, collaborations, service, reviewing and media coverage, and a CV made for printing that follows the lists behind the other pages.
- An "On this page" sidebar on Teaching, Publications and About, with a hamburger menu on tablets and phones.
- Raised boxes for Education and the introduction to Publications.

v0.5.00 changes the version, the documents and the timing of one browser check; the site itself is the same. Development versions v0.5.01 to v0.5.05.06 keep their own changelog entries.

## Open after acceptance
- SciX's agreement to regular storage of its data. The owner decided not to send the drafted email for now.
- The six "most interesting" papers in `data/constellation.json`, which are proposals until the owner confirms them.
- A click on the SciX library link, which could not be opened during development, and a look at the New Scientist link.
- The retired files listed in DEVELOPMENT_MAP.md (v0.3.00, v0.5.01 and v0.5.02), which the owner can delete from `main`. No check uses them.
- Checks by a person with a screen reader, on real phones, tablets and printers, and in browsers other than Chromium.

## Planned later
- The whole-site UI/UX audit opens v0.7.00; see DEVELOPMENT_MAP.md.

## Confirm on GitHub before work on v0.6.00 starts
- The commit on `main` has VERSION 0.5.00 and passed all nine browser suites.
- The site is deployed, and the release v0.5.00 exists with a matching tag and its source archive. The archive leaves out `assets/media/`.
