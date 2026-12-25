# Games milestone acceptance — v0.4.00

The owner accepted the Games milestone on December 25, 2026, based on v0.4.04 (commit 1fbd1d0).

## What was accepted
- A Games page with three compact tiles. Each shows a screenshot, the kind of game, one sentence, Play and Details.
- A Details popup for each game: up to five screenshots, a synopsis without spoilers, the facts, Play and GitHub. The popup also opens from Teaching and the Teaching Dashboard.
- A guide for hosts who bring PhysicsQuest RPG to an event.
- The owner's permission to publish the screenshots, and the credit that the games' images were generated with ChatGPT 6.2 Sol.

v0.4.00 changes the version and documents only. Development versions v0.4.01 to v0.4.04 keep their own changelog entries. v0.3.06, the media coverage on the homepage and About, is also new since the last milestone.

## Postponed by the owner
- The use of The Lost Laboratory in class, until the game is finished. GAMES_HANDOFF.md keeps the match between its chapters and the PHYS 2425 book.

## Open after acceptance
- A look at the New Scientist link among the media coverage, which could not be opened during development.
- Checks by a person with a screen reader, on real phones and printers, and in browsers other than Chromium.
- When a game gains a chapter or an area, its status and synopsis in `data/games.json` need another reading.

## Confirm on GitHub before work on Publications starts
- The commit on `main` has VERSION 0.4.00 and passed all nine browser suites.
- The site is deployed, and the release v0.4.00 exists with a matching tag and its source archive. The archive leaves out `assets/media/`.
