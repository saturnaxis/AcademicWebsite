# UI/UX audit and domain milestone acceptance — v0.7.00

The milestone is based on v0.7.05 (commit f1a4662). The owner moved the site to www.billyquarles.com on December 27 and 28, 2026, reported on December 28 that it works, and accepts the milestone by publishing v0.7.00.

## What was accepted
The audit of December 26, 2026 had 15 findings. All were answered:

| Findings | Version | Result |
| --- | --- | --- |
| 7 to 12: titles, names, buttons, labels, small text | v0.7.01 | One size, one blue, one order and one name for each thing; no text below 14px |
| 1, 2, 3, 14, 15: paths to papers, opportunities, the CV and other pages | v0.7.02 | Links on the home page, the portrait on About, and page links in the footer |
| 4, 5, 13: long pages and the menu on phones | v0.7.02.02, v0.7.03 | Smaller tiles, sections that start closed on phones, an earlier search and a menu button |
| 6: search engines and shared links | v0.7.04, v0.7.05 | Icon, link previews, page addresses, site map, a page for missing addresses, and the domain |

Finding 1 was answered twice. v0.7.02 made paper titles links. The owner then chose plain titles beside their own buttons, because the arXiv button already leads to the paper (v0.7.02.01). The titles on the CV and Students are still links.

The owner also asked for logos and pictures on the project tiles, shorter image credits (v0.7.02.03) and faster checks on GitHub (v0.7.03.01).

v0.7.00 changes the version and the documents; the site itself is the same.

## Seen from outside on December 28, 2026
- www.billyquarles.com answers over a secure connection and shows v0.7.05. The site map lists 17 pages, all at the new address.
- billyquarles.com, without www, answers too, and `/about-me/` leads to About. The earlier GitHub address forwards to the domain.
- The DNS records are the ones GitHub Pages asks for.

## Open after acceptance
- The earlier GitHub address was seen to forward to `http://`, not `https://`. Enforce HTTPS in the repository's Pages settings should be on; only the owner can see that setting.
- Domain verification in the GitHub profile, a test message through the contact form at the new address, and Google Search Console. Only the owner can confirm these.
- Search engines need days or weeks to list the new pages.
- The Wix plan stays until the new address has worked for a while. It ends on June 20, 2027. The old blog posts should be saved before that.
- Checks by a person with a screen reader, on real phones, and in browsers other than Chromium.
- The open points of CONTACT_ACCEPTANCE.md and PUBLICATIONS_ACCEPTANCE.md.

## Confirm on GitHub before the next work starts
- The commit on `main` has VERSION 0.7.00 and passed all browser checks.
- The site is deployed, and the release v0.7.00 exists with a matching tag and its source archive. The archive leaves out `assets/media/`.
