# Migration checklist
The move to www.billyquarles.com follows the UI/UX audit of v0.7.00 and its corrections (decided by the owner on December 26, 2026).

- Keep Squarespace registration and Wix production unchanged during development.
- Export Wix DNS records, preserve mail and verification records, review DNSSEC.
- Verify GitHub domain ownership; restore Squarespace DNS and configure Pages records after approval.
- Verify both domain variants, HTTPS, legacy routes, sitemap, canonical URLs, contact delivery and analytics.
- Change Restrict to Domain at Formspree from saturnaxis.github.io to the owner's domain when the site moves, then send a test message. Otherwise messages go to spam.
- Google Analytics uses the measurement ID of the old site. The ID is not tied to an address, so it needs no change at the move; both sites are counted together until then and can be told apart by host name.
- Set the custom domain in this repository's Pages settings only. On a user site it would also move the course sites and games, which must stay at saturnaxis.github.io. No CNAME file is needed, because the site is published by a workflow.
- Order: verify the domain in the GitHub profile settings, set the custom domain, then change the DNS records, then switch on Enforce HTTPS.
- Point `www` with a CNAME to `saturnaxis.github.io` and the bare domain to the addresses GitHub Pages lists. Add no wildcard record. Keep every mail and verification record. Never put the DNS export in this repository.
- The DNS export of December 26, 2026 holds only Wix's own web records and name servers, with no mail or verification records, so none of them is carried over. Whether DNSSEC is on is still to be checked at Squarespace before the name servers change.
- Google Search Console was verified through a tag in the old site's pages. Verify it again after the move, with a DNS record.
- `/latest-research`, `/about-me` and `/contact-me` already lead to the new pages; `/teaching` and `/publications` keep their addresses. The old blog has 11 posts under `/blog-1` and `/post/`, and the owner decides where those lead.
- Remove noindex only at production launch; disable Wix renewal separately after confirming expiration.
