# Development map

## v0.0.01 — initial prototype
Baseline first release: data-driven dashboard, profile, research summary, publication links, contact preview, deployment workflow.

## v0.0.02 — content refinement
- Review homepage hierarchy with owner; improve project tile visual treatments using project-specific approved covers/screenshots.
- Confirm each project's public title, intended audience, release/development status and featured ordering.
- Integrate current teaching and prior teaching archive, service and mentorship where appropriate.
- Confirm image credits and review public CV for email exposure.
- Add current publication catalog from approved BibTeX/ADS source, searchable by year/topic and optionally student coauthorship.

## v0.0.03 — functional services
- Set up Formspree (or approved equivalent), configure spam/rate limits, validate real delivery privately.
- Set up GA4, test consent and events without personal data.
- Check SEO metadata, accessibility, legacy URLs, and mobile/tablet layouts.
- Add automated browser tests to CI after establishing dependencies.

## Pre-launch and transition
Target May 15, 2027; Wix Light plan expires June 20, 2027.
- Existing domain registered via Squarespace, DNS currently served by Wix (owner reported).
- Keep Wix and Squarespace live during test. Review existing DNS and export/record all records, including verification, email and DNSSEC.
- Restore Squarespace DNS only with approved migration plan; preserve current Wix pointing during DNS transition if practical.
- Verify custom domain in GitHub first, configure custom domain on dedicated project, then change only required DNS records per current GitHub/Squarespace documentation.
- Validate www and apex, HTTPS, legacy paths, analytics, contact, accessibility and rollback.
- Keep domain renewal active. No site or DNS changes in v0.0.01.
