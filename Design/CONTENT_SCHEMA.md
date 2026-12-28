# Structured academic content

Five JSON arrays in data/ are validated on every build by scripts/content.py. Production arrays contain curated records; test fixtures are isolated in tests/test_content.py. IDs are lowercase hyphenated stable identifiers, unique within each collection. Unknown fields and dangling references fail validation.

- research: id, title, overview; optional keywords (a list of terms shown on the topic's page, for leaf themes only) and children (nonempty unique leaf theme IDs). Umbrellas preserve broad publication references and are not rendered as leaf cards. No nested umbrellas or multiple parents. Existing publication associations are not automatically expanded.
- publications: id, title, authors (array), year (integer), type, themes (research IDs), summary (about, importance, relevance), result, figure (null or strict provenance object; see below), links (optional publication/software/audio/video HTTPS URLs), projects (existing project IDs).
- courses: id, title, institution, resources (resource IDs).
- resources: id, project (existing education project ID), group.
- highlights: id, kind (publications/resources/projects), target (ID in the selected collection).

The postcard renderer accepts a validated publication and relative asset prefix; compact mode omits the main result. Use unique article IDs within each page and place cards beneath an h2. Figures are local, credited and require meaningful alt text. Media links do not embed remote players. Before publication verify scientific claims, figure permissions, transcripts/captions for media, and external destinations. Bibliographic metadata extensions and synchronization belong to later milestones. No live postcard route or homepage feed is added in this subrelease.

## Public CV privacy
Never copy the private source CV into public assets or Git history. Prepare a separate reviewed PDF and HTML summary, removing personal contact details, private addresses, sensitive student information, hidden metadata and annotations. Verify the redacted PDF text and metadata and obtain explicit approval before adding it to the public repository. Use the shared contact dialog instead of publishing an email address. Review student names and media permissions independently.


Optional course resource_roles maps every referenced resource ID to primary, related, companion, computation or game. When present, coverage must be complete; legacy records without roles render as related. Game roles must match game projects; historical institutions cannot claim primary adoption without a future evidence-backed schema revision.

## Students, talks and grants (v0.3.04)
`scripts/records.py` validates three lists and stops the build on an unknown field.

- `data/students.json`: `id`, `name`, `level` (`graduate` or `undergraduate`), `institution`, `start` and `end` as `YYYY-MM`. A current student has `end: null`. Optional: `phd`, the year of the degree, and `papers`. A paper is the ID of a study on this site, which the student must have co-authored, or a `title`, `year` and `bibcode` for a paper that has no study yet.
- `data/talks.json`: `id`, `kind` (`invited` or `conference`), `title`, `venue` and `date`, latest first. Optional: `coauthors` and `youtube_id`.
- `data/grants.json`: `id`, `title`, `program`, `role` (`co-investigator` or `collaborator`), `years` (`calendar` or `fiscal`), `start` and `end`. Optional: `amount` in US dollars, and `student_support`, which must be `true`.

There is no field for a student's email address, photograph or grades. Remove a student's record when they ask. Titles of talks, papers and grants stay as printed.

## Google Scholar numbers (v0.5.05.02)
`data/scholar-metrics.json` holds `source` (`by hand` or `SerpApi`), `retrieved` (`YYYY-MM-DD`), `citations` and `h`, from the "All" column of the owner's Google Scholar profile. Since v0.5.05.03 the monthly run writes it; see "Google Scholar through SerpApi" in PUBLICATION_SYNC.md. To correct it by hand, change the date and both numbers and set `source` to `by hand`; the next deployment then reads the profile again. Leave this file out of changed-files ZIPs once the workflow has updated it.

## Career (v0.5.04)
`data/career.json` feeds About and the CV, and `scripts/career.py` validates it. Lists with dates start with the latest.

- `education`: `degree`, `institution`, `place` and `year`. Optional: `dissertation` and `supervisors`.
- `interests`: a list of texts.
- `positions`: `id`, `kind` (`faculty`, `research` or `early`), `title`, `organization`, `place`, `start` and `end` as `YYYY-MM`; `end` is `null` for a current position. `early` positions are only in the CV.
- `honors`: `title` and `organization`. Optional: `year`.
- `collaborations`: `title`, `start` and `end` as years, and `groups`.
- `service`: `institution` and `roles`, each with a `level` and `groups`.
- `reviewing`: `journals` and `programs`.

There is no field for contact details, and any text with an "@" stops the build. The CV takes courses, grants, papers, talks, students and media coverage from their own files. The biography is in `sections/about.html`.

## Media mentions (v0.3.06)
`data/media-mentions.json` feeds the carousels on the homepage, which takes the nine newest, and on About, which takes them all, and `scripts/media_mentions.py` validates it. Every entry has exactly `id`, `outlet`, `title`, `date` as `YYYY-MM`, `kind` (`article` or `video`) and `url`, which must use HTTPS. Start with the latest. Keep the headline as printed. Open the address before you add it, and take out an entry when its page is gone.

## Research relationships and routes (.03)
Research records may contain `projects` (public research project IDs excluding guides/tutorials) and `references` (public research guide/tutorial IDs). Each list is unique and validated; a project can support several themes. Publication `themes` is the sole paper-to-theme mapping; `projects` on publications denotes direct project association, not general topical similarity. No automatic umbrella inheritance. Six leaf routes are generated at `research/<id>/`; umbrella IDs remain valid but do not generate a page. Shared relative navigation, privacy and project metadata remain canonical. Theme pages show selected recent publications only, not a complete bibliography.

## v0.3.03.01
v0.3.03.01: current publication schema and validator unchanged. SCIENTIFIC_POSTCARDS.md defines proposed provenance extension and presentation contracts for subsequent implementation; do not treat pending figure candidates as public metadata.

## v0.3.03.02 figure schema
Non-null figures require exactly path, alt, caption, credit, source_url, source_figure, license, license_url, permission_status, modifications, review_evidence, review_date. All are nonempty strings except license_url may be null for explicit permission without a public license URL. CC-* requires HTTPS license URL; source_url is HTTPS; review_date is ISO calendar date. Only approved status is accepted; pending/denied candidates stay in development documentation. Local existing image paths are required. Validation checks structure, not truth of rights claims; human review remains mandatory. Caption displays credit, license, changes and figure identifier. Existing CSS preserves aspect ratio.

## Planned bibliographic extension (.04 architecture only)
See PUBLICATION_SYNC.md for allowlisted facts, stable local IDs, bibcode/DOI reconciliation, curated overrides and dated metrics scope. Ordinary bibliographic records will not require postcard summaries; existing strict curated schema and figure validation remain unchanged until .06. Compact cards now include the canonical result (supersedes earlier omission description). No runtime schema change in .04.

## Figure authorization clarification (.09.01)
Acquisition URL and reuse authority may differ. Record license authority URL and correspondence evidence in review_evidence; source_url identifies actual acquired asset or versioned manuscript. Preserve original license distinctions. Pending candidates stay outside public records. No schema change.

## v0.3.03.15 publication story
`story` is an optional publication object with exactly `headline` (6–14 words), `overview` (60–90) and `finding` (25–45), all plain text. The build rejects other keys, empty text and lengths outside these limits. Words are counted between spaces. Records in `data/research-featured.json` require a story. `summary` and `result` remain required and supply the compact cards. The `figure` schema is unchanged.

## v0.3.03.16 publication video
`video` is an optional publication object that requires a `story` and cannot be combined with `links.video`. All fields are required:

| Field | Value |
|---|---|
| `youtube_id` | 11-character YouTube ID |
| `title`, `creator` | As shown on YouTube |
| `kind` | `simulation`, `explanation`, `interview` or `coverage` |
| `source` | `authors`, `publisher` or `independent` |
| `description` | What to watch for |
| `start` | Start time in seconds, or null |
| `captions` | `available`, `automatic`, `none` or `unconfirmed`. Unconfirmed captions show no caption statement until a person checks YouTube. |
| `review_evidence`, `review_date` | How a person confirmed that the video belongs to this study, and when |

The build checks structure. It cannot confirm that a video exists, belongs to the study or may be used. When any record has a video, the privacy dialog gains one sentence about YouTube.

## v0.3.03.18 publication simulation
`simulation` is an optional publication object for a local, silent video. It requires a `story` and cannot be combined with `video` or `links.video`. The separate `poster` field of YouTube videos was removed in .18, because the player now loads with its popup. All simulation fields are required nonempty strings: `path`, `poster`, `title`, `description`, `credit`, `permission_status` (`approved` only), `modifications`, `review_evidence` and `review_date`. `path` and `poster` must match one required entry in `data/media.json`, which holds the file's size and SHA-256.

## v0.3.03.18 arXiv number and citation
`arxiv` is an optional publication string such as `2511.03625`, without a version, so the link opens the latest one. `citation` is an optional object with exactly `volume` and `number` (positive integers), `page` (the first page or article number, `L44` for Letters, or a range such as `367-380`) and `month` (`jan` to `dec`, the issue month), plus an optional `corrects` list of fields that SciX has wrong (`author`, `month`, `number`; see PUBLICATION_SYNC.md). It requires a `https://doi.org/` publication link. Every public study currently has both. The design check requires the arXiv and Cite buttons whenever the record or SciX supplies the value.

`scripts/citation.py` builds the ADS identifier and both entries from the record. `type` selects the journal name and macro; add new journals to `JOURNALS` there. Entries assume the arXiv class `astro-ph.EP`, which was checked for all seventeen papers. A character without a known LaTeX form stops the build; add it to `LATEX`. Do not enter whole entries by hand. These stored values are used until SciX has been read for a study, and whenever its answer is missing; see PUBLICATION_SYNC.md. `data/scix-citations.json` is written by the monthly update only; do not edit it by hand.

## v0.3.03.23 further figures and upright videos
`gallery` is an optional publication list of one to five figures, shown after `figure` in the same popup. It requires a `story` and a `figure`, each entry follows the figure schema above, and no image may appear twice in a study. `video` accepts one optional field, `vertical`, which must be `true` and marks a YouTube Short.

## Game details (v0.4.01)
`data/games.json` holds one object per game, keyed by its project identifier in `data/projects.json`. The build stops if a game has no details or the details have no game.

| Field | Meaning |
|---|---|
| `topics` | Physics topics, most important first |
| `devices` | What the game plays on, in one phrase |
| `status` | How far development has come, in one phrase without a version number |
| `download` | A note on a large first download, or null |
| `screenshots` | Two to six of `path` (`assets/images/game-….webp`, under 150 KB), `alt` (what is in the picture) and `caption` (where in the game it is). Added in v0.4.02 |
| `synopsis` | The style of play and how the story begins, at most 280 characters. The popup shows it; the tile shows the one-sentence `description` of `data/projects.json`. Since v0.4.03; replaces `story`, `parts`, `controls` and `tips` |

`data/game-guides.json` (v0.4.03) lists the guides below the tiles. Each has `id` (the address on the page), `game`, `title`, `lead` and `tips` (`name` and `text`).

The build cannot check these against the games. Read each repository's README again when a game gains a chapter or an area.

## Papers (v0.5.01)

`data/papers.json` lists the papers and books that have no study in `data/publications.json`. A paper belongs in one file only: the build stops on a repeated ID, title or DOI. When a listed paper becomes a study, move it.

- Required: `id` (first author, year, short name; never rename it), `kind` (`article`, `chapter`, `note`, `preprint` or `book`), `year`, `title` as published, `authors`, `venue` (journal or book in full) and `themes` (IDs from `data/research.json`, or a topic of `LIST_TOPICS` in `scripts/papers.py` such as `exoplanet-observations`; only a book may have none).
- `authors` is in printed order, as "B. Quarles". Write a surname of several words first: "El Moutamid, M.". Set `more_authors` to `true` when the list is shortened.
- Optional: `month` (1 to 12, only used for the order within a year; without it the paper comes first), `volume`, `page` (first page or article number), `arxiv` and `bibcode`.
- `doi` is required, except for a preprint, which needs `arxiv` instead. When a preprint is published, change its `kind`, add the DOI and keep its `id`. Until then the page shows the journal version that SciX reports.

Since v0.5.02 `data/scix-citations.json` adds to this list without changing the file: the identifier, both citation entries, the rest of a shortened author list, the volume and first page of an article listed without a volume, and the journal version of a preprint. Reviewed values win everywhere else.

## Constellation (v0.5.03)

`data/constellation.json` names one paper for each of the six topics with a star: the one the owner finds most interesting. The paper may be in `data/publications.json` or `data/papers.json` and must have that topic; otherwise the build stops. `constellation` in `scripts/papers.py` finds the most cited and the newest.
