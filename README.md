# Billy Quarles — Academic Website

A personal academic portfolio connecting publicly available education resources, research repositories and science games in one place.

Browse Teaching, Research and Games for course materials, scientific software and interactive adventures. Project details include descriptions and links to public repositories. Publications and About provide academic context.

## Preview

Python 3.10+ is the only build dependency.

```bash
python scripts/build.py
python -m http.server 8080 --directory _site
```

Open http://localhost:8080. The generated site contains separate category pages.

## Teaching portfolio

Explore courses at ETAMU, VSU and UNK, with historical course summaries and instructional methods. The Teaching Dashboard organizes public learning resources. To enable the UNK laboratory video, install the original MP4 at `assets/media/teaching/UNK_lab_video_web.mp4`; see `Design/MEDIA.md`. Custom source archives omit manually managed media.

## Research portfolio

Research introduces seventeen studies in plain language. Each has an overview, its main finding and links to the paper, with figures, simulations or videos where available. Browse by theme, search longer lists, copy a citation, or explore the topics through the constellation Leo.

Research also has pages for students, talks and grants. Edit `data/students.json`, `data/talks.json` and `data/grants.json` to update them; `Design/CONTENT_SCHEMA.md` describes the fields. Name a student only with their permission.

## Publications

Publications lists every paper, with search and filters. Papers with a story come from `data/publications.json`; add any other paper to `data/papers.json`. `Design/CONTENT_SCHEMA.md` describes the fields.

## Update project listings

Edit `data/projects.json` and rebuild. The catalog is curated rather than imported automatically. It is intended for public, non-fork repositories belonging to saturnaxis; current eligibility is subject to verification. A project with a Pages URL opens that site; a code-only project opens its repository. Details link back to the project's README/release information instead of guessing development versions. A game also needs an entry in `data/games.json` with its topics, synopsis, devices and status; `Design/CONTENT_SCHEMA.md` describes the fields. The event guide on the Games page is in `data/game-guides.json`.

## Deploy

1. Create a dedicated public repository named `AcademicWebsite` (or choose another name).
2. Commit the source contents, including the hidden `.github` directory.
3. In repository **Settings → Pages**, select **GitHub Actions** as the source.
4. Push to `main` to verify and deploy. Accepted X.Y.00 milestone pushes also publish a GitHub release automatically after successful deployment. Other versions never create tags or releases.
5. Test the resulting project Pages URL before changing a custom domain.

`data/site.json` holds the address of the site (`address`) and whether search engines may list it (`searchable`). Link previews, the site map and the "page not found" page use this address, so change it together with a custom domain. No other domain configuration is included.

## Optional integrations

To read citations, author lists and citation counts from SciX, save a [SciX API token](https://scixplorer.org/user/settings/token) as a repository secret named `SCIX_API_TOKEN` under Settings, Secrets and variables, Actions. SciX asks for contact before regular use, so write to help@scixplorer.org first. The first deployment reads SciX and saves the answers in `data/scix-citations.json`; after that, SciX is asked once a month. Without a token the site uses its stored values. Never put the token in a file.

To update the Google Scholar numbers once a month, save a [SerpApi key](https://serpapi.com/manage-api-key) as a repository secret named `SERPAPI_KEY` in the same place. Without a key, or when a reading fails, the site keeps the numbers and date in `data/scholar-metrics.json`, which can also be edited by hand.

The contact form sends messages through [Formspree](https://formspree.io/). Its address is `contactEndpoint` in `data/config.json`; leave it empty to switch the form off. At Formspree, "Restrict to Domain" must name the domain where the site is published. Google Analytics needs a measurement ID as `analyticsMeasurementId` in the same file; visits are then counted unless a visitor turns it off under Privacy. Leave it empty to switch analytics off. These identifiers are public; never add credentials or private configuration. The contact form cannot submit natively and is enabled only after JavaScript installs its submission handler. Configure the recipient and rate-limiting/spam controls at Formspree, never in this repository. Test actual delivery before public launch. In Google Analytics, open Admin, then Data streams, and switch off Enhanced measurement, because it would record activity in the contact form. Do not configure analytics to collect contact form fields, message content or search input.

## Tests

```bash
python -m unittest discover -s tests -v
node --check js/site.js
```

See `Design/VERIFICATION.md` for test scope.

For browser checks, install `requirements-browser.txt` with pip and run `python -m playwright install chromium`. `python -m playwright install firefox webkit` and `python tests/ci_browser.py --engine firefox` (or `webkit`) add the other browsers. After building, run `python tests/responsive_injected.py`, `python tests/dialog_injected.py` and `python tests/privacy_browser.py`. Set `CHROMIUM_PATH` only to use an existing Chromium executable. CI uses Ubuntu 24.04; browser failure screenshots and traces are available in the workflow artifacts for seven days.

## Assets

The dark header uses NASA/JPL-Caltech Kepler-16 artwork; the light header illustrates a hypothetical rocky circumbinary planet. The current professional portrait was supplied by Billy Quarles, who confirmed ownership; the photographer has not been independently identified. Scientific figures appear with their credit, source and license; `Design/PROJECT_ARTWORK.md` records every image.

The professional footer displays configured public profiles only. To change or remove one, edit its URL in `data/profile.json`; `null` removes it.

Once a month GitHub opens every link to another website. The run "Check links to other websites" fails when one is broken, so GitHub sends an email, and its summary names the pages that use the link. It also lists links to websites that refuse automatic visits; open those yourself from time to time. The run never stops an update of the site. To check at any time, run it by hand under Actions, or run `python scripts/check_links.py` after building.

Course tiles provide concise summaries; select a tile for the full course description, teaching methods and available ETAMU resources.
