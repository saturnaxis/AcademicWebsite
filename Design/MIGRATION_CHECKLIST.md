# Migration checklist
- Keep Squarespace registration and Wix production unchanged during development.
- Export Wix DNS records, preserve mail and verification records, review DNSSEC.
- Verify GitHub domain ownership; restore Squarespace DNS and configure Pages records after approval.
- Verify both domain variants, HTTPS, legacy routes, sitemap, canonical URLs, contact delivery and analytics.
- Change Restrict to Domain at Formspree from saturnaxis.github.io to the owner's domain when the site moves, then send a test message. Otherwise messages go to spam.
- Remove noindex only at production launch; disable Wix renewal separately after confirming expiration.
