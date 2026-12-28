# Migration checklist
Done on December 27 and 28, 2026. AUDIT_ACCEPTANCE.md lists what is still open.

The move to www.billyquarles.com follows the UI/UX audit of v0.7.00 and its corrections (decided by the owner on December 26, 2026).

- Keep Squarespace registration and Wix production unchanged during development.
- Export Wix DNS records, preserve mail and verification records, review DNSSEC.
- Verify GitHub domain ownership; restore Squarespace DNS and configure Pages records after approval.
- Verify both domain variants, HTTPS, legacy routes, sitemap, canonical URLs, contact delivery and analytics.
- Change Restrict to Domain at Formspree from saturnaxis.github.io to the owner's domain when the site moves, then send a test message. Otherwise messages go to spam.
- Google Analytics uses the measurement ID of the old site. The ID is not tied to an address, so it needs no change at the move; both sites are counted together until then and can be told apart by host name.
- Set the custom domain in this repository's Pages settings only. On a user site it would also move the course sites and games, which must stay at saturnaxis.github.io. No CNAME file is needed, because the site is published by a workflow.
- Order: get the verification record in the GitHub profile settings, set the custom domain in the repository, publish v0.7.05, enter the DNS records at Squarespace, change the name servers, then verify the domain, switch on Enforce HTTPS and change Formspree.
- Point `www` with a CNAME to `saturnaxis.github.io` and the bare domain to the addresses GitHub Pages lists. Add no wildcard record. Keep every mail and verification record. Never put the DNS export in this repository.
- The DNS export of December 26, 2026 holds only Wix's own web records and name servers, with no mail or verification records, so none of them is carried over.
- Google Search Console was verified through a tag in the old site's pages. Verify it again after the move, with a DNS record.
- `/latest-research`, `/about-me` and `/contact-me` already lead to the new pages; `/teaching` and `/publications` keep their addresses. The old blog had 11 posts under `/blog-1` and `/post/`. They end, and their addresses show the "page not found" page (approved plan of v0.7.00).
- Since v0.7.04 the address is one setting. v0.7.05 sets `address` in `data/site.json` to `https://www.billyquarles.com/` and `searchable` to `true`. This changes the canonical links, link previews, site map and the page for missing addresses together, and removes noindex.
- Publish v0.7.05 after the custom domain is set in the repository and before the name servers change. From then on the GitHub address forwards to the domain, so nobody sees the new version at the old path, and the domain never shows a version that is hidden from search engines.
- Squarespace turns DNSSEC off by itself when a domain uses other name servers, as this one does with Wix. It offers DNSSEC again after the change back; it stays off until the domain works.
- To go back: enter Wix's name servers again (`ns8.wixdns.net`, `ns9.wixdns.net`), and remove the custom domain in the repository's Pages settings.
- After the move, submit `sitemap.xml` in Google Search Console and look at one shared link.
- noindex goes with the move, as v0.7.05 does. Disable Wix renewal separately after confirming expiration.
