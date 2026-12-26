# Contact and analytics milestone acceptance — v0.6.00

The Contact and analytics milestone is based on v0.6.02.01 (commit f2daab3). The owner tried it on the live site on December 26, 2026, reported that everything works, and accepts it by publishing v0.6.00.

## What was accepted
- A contact form on every page. Formspree delivers the messages; the owner's address appears nowhere on the site or in this repository.
- Messages sent from a phone and a computer reached the owner, and a reply goes to the address that the sender typed.
- Google Analytics counts visits by default, without a banner. Privacy says what is counted and holds the choice to turn it off. The owner saw a visit arrive under Realtime.
- No analytics cookies in the European Economic Area, the United Kingdom and Switzerland without agreement, no counting in browsers that ask not to be tracked, and no advertising features.

v0.6.00 changes the version and the documents; the site itself is the same. v0.6.03, the final check, needed no change to any file and was not released.

## Open after acceptance
- How Formspree answers when the monthly limit of 50 messages is reached. The form has a message for it, tried with a stand-in only.
- How Google detects visitors from the regions without cookies. That rests with Google and was not tested.
- Enhanced measurement should be off in Google Analytics. Only the owner can see that setting.
- Checks by a person with a screen reader, and in browsers other than Chromium.
- The open points of PUBLICATIONS_ACCEPTANCE.md.

## Planned later
- v0.7.00 opens with the UI/UX audit of the whole site. The move to www.billyquarles.com follows the audit and its corrections; see MIGRATION_CHECKLIST.md.

## Confirm on GitHub before work on v0.7.00 starts
- The commit on `main` has VERSION 0.6.00 and passed all nine browser suites.
- The site is deployed, and the release v0.6.00 exists with a matching tag and its source archive. The archive leaves out `assets/media/`.
