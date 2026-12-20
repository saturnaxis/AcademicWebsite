# Billy Quarles — Academic Website

A personal academic portfolio connecting publicly available education resources, research repositories and science games in one place.

Browse Education, Research and Games for course materials, scientific software and interactive adventures. Project details include descriptions and links to public repositories. Publications and About provide academic context. This preview is independent of the currently hosted Wix website.

## Preview

Python 3.10+ is the only build dependency.

```bash
python scripts/build.py
python -m http.server 8080 --directory _site
```

Open http://localhost:8080. The generated site contains separate category pages.

## Update project listings

Edit `data/projects.json` and rebuild. The list contains public, non-fork repositories belonging to saturnaxis, and is curated rather than exposing the entire account automatically. A project with a Pages URL opens that site; a code-only project opens its repository. Details link back to the project's README/release information instead of guessing development versions.

## Deploy

1. Create a dedicated public repository named `AcademicWebsite` (or choose another name).
2. Commit the source contents, including the hidden `.github` directory.
3. In repository **Settings → Pages**, select **GitHub Actions** as the source.
4. Push to `main` to verify; run the Pages workflow manually for an approved preview. For an accepted X.Y.00 milestone, run Publish accepted milestone with the matching VERSION, which explicitly dispatches the Pages workflow from the resulting tag (releases created with GITHUB_TOKEN do not trigger ordinary release events).
5. Test the resulting project Pages URL before changing a custom domain.

No domain configuration is included. The prototype intentionally does not migrate or replace the Wix site.

## Optional integrations

Set a GA4 measurement ID and/or a Formspree form endpoint in `data/config.json`, then rebuild. Both are empty by default. Configure the recipient and rate-limiting/spam controls at Formspree, never in this repository. Test actual delivery before public launch. Analytics is opt-in; review the privacy notice and GA4 enhanced measurement settings before enabling it. Do not configure analytics to collect contact form fields, message content or search input.

## Tests

```bash
python -m unittest discover -s tests -v
node --check js/site.js
```

See `Design/VERIFICATION.md` for test scope.

## Assets

The website uses the portrait and Carina Nebula image displayed on the current Wix homepage. The preview copies these images from the existing homepage; original credits and rights still require confirmation. Confirm original asset rights and preferred credit before production. All other text is a new concise summary; no credentials or email address are included.
