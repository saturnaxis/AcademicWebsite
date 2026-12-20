# v0.0.01 Verification — 2026-12-20

## Passed

- Read-only GitHub API inventory: 22 public non-fork repositories; 18 forks excluded.
- 15/15 project website homepages (including CollegePhysics URL discovered from Pages status) returned HTTP 200; 7 code-only projects link to public repository pages.
- Unit tests: project catalog validation, rendered HTML structure, unique IDs, internal anchors, modal detail targets, static build outputs, legacy redirect files, offline preview bundling and absence of active custom domain. Three tests passed.
- JavaScript syntax: node --check passed.
- Playwright Chromium headless smoke tests: 1440 × 1000, 768 × 900 and 390 × 900 viewports; no horizontal overflow at tablet/mobile sizes; 22 default tiles, three games, search and empty-state behavior, modal title and project link, Escape dismissal, form preview without sending, privacy disabled in prototype, legacy contact URL, offline preview interactivity, zero JavaScript page errors.
- Visual inspection: desktop, tablet and mobile homepage screenshots reviewed. Hero compacted and mobile nav/portrait optimized; tests rerun after final styling.
- Locally downloaded profile portrait and Carina backdrop verified as JPEGs and visually inspected.

## Not tested / deliberately disabled

- No real contact delivery or analytics: configuration values empty. Future service setup must include spam controls, delivery tests, privacy review and consent verification.
- GitHub Actions workflow has not executed on GitHub; source repository not created or published.
- No DNS changes, domain verification, SSL commissioning, SEO redirects at production domain, or Wix cancellation performed.
- No exhaustive WCAG conformance assessment, cross-browser/device coverage, or current CV/publication review. Basic keyboard/accessibility features and tested responsive widths are not a certification.
- Actual research figures, project-specific cover art, detailed development status and complete bibliography deferred.
