# Verification — 0.0.02

Static build and Python regression tests passed for all six pages, 22 preserved catalog entries, relative links, heading structure, noindex and email checks. JavaScript syntax check passed. Browser smoke test was updated but local HTTP navigation was blocked by the browser environment; interactive and responsive regression tests remain pending. GitHub workflows have not been run remotely.

## 0.0.03.01
Static build, both existing Python regression tests and JavaScript syntax check passed. Documentation-only scope apart from version metadata; no visual changes. Prior browser and remote workflow checks remain pending. No handoff or external deployment performed.

## 0.0.03.02
Static build, both Python regression tests and JavaScript syntax passed. Chromium inline HTML/CSS layout check passed at 1440, 768, 390 and 320 px (no horizontal overflow). Local HTTP and file navigation blocked by browser policy; full navigation, interaction and visual acceptance remain pending. No external deployment or handoff.

## 0.0.03.03
Static build, two Python regression tests (including 22 local artwork references and dimensions), and JavaScript syntax passed. Browser interaction, fallback runtime and visual acceptance remain pending. No external deployment or handoff.

0.0.03.04: Static build, three regression tests and JS syntax passed. Eleven distinct education SVGs; browser visual acceptance and remote workflow tests pending.

0.0.03.05: Static build, four regression tests and JavaScript syntax passed. Eight distinct research SVGs and theme search metadata verified. Browser interaction and remote workflow verification remain pending.

0.0.03.06: Static build, five regression tests and JavaScript syntax passed on reconstructed baseline; browser and remote workflow checks pending.

### v0.0.03.07
Static build, six regression tests and JavaScript syntax passed. Offline injected Chromium test passed all 22 dialogs, launch URLs, repository visibility, category links, Escape and focus restoration. Local HTTP navigation blocked by administrator; full navigation and actual asset loading remain unverified. Baseline reconstructed from prior patches and preview assets/config.

### v0.0.03.08
Six static regression tests, JS syntax and build passed. Offline Chromium checks passed six pages at 1440×900, 768×1024, 390×844 and 320×568: no page overflow, skip focus, dialog bounds, 44px close controls, Escape and focus restoration. Forced card artwork fallback passed on all category pages at all four sizes with embedded local assets. Seven selected foreground/white contrast pairs meet 4.5:1. All 22 dialog smoke tests passed. Full network navigation, popup asset delivery, exhaustive WCAG audit, physical devices and remote Actions remain pending.

### v0.0.03.09 — Consolidated v0.0.03
Fresh static build, six regression tests, JS syntax, all 22 offline dialog checks and 24 offline responsive combinations passed. Responsive suite also checks seven selected contrast pairs and 12 forced card fallback cases. Reconstructed baseline uses the v0.0.02 patch and preview assets/config, not a verified full original source checkout. Live navigation, deployed asset delivery, physical devices, screen readers, comprehensive WCAG review, remote Actions, repository visibility and original image rights remain pending. Contact and analytics remain disabled. No deployment or milestone advancement.

## 0.0.04.01
Main pushes deploy after regression gates; milestone publishing remains manual and main-only. Local baseline is consolidated 0.0.03; prior browser inspection confirms matching workflow contents and version, but GitHub clone failed (DNS), so byte-level reconciliation is pending. Remove obsolete PATCH-INSTRUCTIONS.txt manually if present. No remote changes.

Local results: six Python tests, JS syntax, static build, stale output removal, unrecognized directory protection, version/noindex and YAML structure checks passed. Hosted Actions execution pending.
