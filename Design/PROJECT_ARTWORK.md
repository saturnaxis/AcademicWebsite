# Project tile artwork

All categories use the same 16:9 tile component. The category color and original local SVG illustration are the default, not a screenshot of a project. Use real project screenshots or scientific figures in later subreleases, with permission and attribution. Prefer WebP or optimized PNG/JPEG, 640 × 360 or larger at the same aspect ratio, ideally under 150 KB. Keep important content in the central area; avoid text embedded in images. Use descriptive alt text for informative images and empty alt text for decorative images. Store artwork locally under assets/images/; do not hotlink. Optional project JSON artwork object: `{"path":"assets/images/example.webp","alt":"Description","credit":"Source and permission"}`. The build validates local file existence and credit; failed image loads revert to the category illustration. Titles and summaries remain HTML, with no truncation. Launch links open a new tab; title and Details open the existing modal. Keep actions at least 44 px high. Review image rights and mobile crops before milestone acceptance.

Education artwork uses original subject-specific schematic illustrations (not screenshots or quantitative plots), with decorative empty alt text because adjacent titles identify the resources.

Research illustrations are conceptual, not quantitative figures. Do not imply that schematic orbits, curves or points are measured or simulated results.

Games artwork uses real screenshots since v0.4.02. The purple-and-gold illustrations `tile-game-lab.svg`, `tile-game-rpg.svg` and `tile-game-run.svg` are no longer shown; `tile-games.svg` remains the fallback.

## Asset-level inventory — 0.0.04.04

Existing schematic credits are recorded as supplied, not independent proof of ownership or licensing. All files are local; permission confirmation remains pending. No new artwork added.

| Asset | Use / recorded provenance | Rights status |
|---|---|---|
| `carina.jpg` | Hero background; original source and license not documented | Pending owner confirmation |
| `portrait.jpg` | Updated professional portrait supplied by Billy Quarles; owner confirms it is his | Owner-confirmed; photographer not separately identified |
| `tile-edu-astrobio.svg` | Astrobio — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-calculusguide.svg` | CalculusGuide — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-collegephysics.svg` | CollegePhysics — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-compphysics.svg` | CompPhysics — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-cosmology.svg` | Cosmology — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-etamu-thesis.svg` | ETAMU-Thesis — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-introastro.svg` | IntroAstro — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-introphysics.svg` | IntroPhysics — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-lifeintheuniverse.svg` | LifeInTheUniverse — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-modernastro.svg` | ModernAstro — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-edu-modernphysics.svg` | ModernPhysics — Original schematic illustration for AcademicWebsite; not a project screenshot. | Pending owner confirmation |
| `tile-education.svg` | Category fallback schematic | Pending owner confirmation |
| `tile-game-lab.svg` | PhysicsQuest_LostLab — Original conceptual game illustration for AcademicWebsite; not a gameplay screenshot. | Pending owner confirmation |
| `tile-game-rpg.svg` | PhysicsQuestRPG — Original conceptual game illustration for AcademicWebsite; not a gameplay screenshot. | Pending owner confirmation |
| `tile-game-run.svg` | PhysicsQuest — Original conceptual game illustration for AcademicWebsite; not a gameplay screenshot. | Pending owner confirmation |
| `tile-games.svg` | Category fallback schematic | Pending owner confirmation |
| `tile-research-cbp-stability.svg` | CBP_stability — Original conceptual schematic for AcademicWebsite; not research data or a project screenshot. | Pending owner confirmation |
| `tile-research-exomoon-in-binaries.svg` | exomoon-in-binaries — Original conceptual schematic for AcademicWebsite; not research data or a project screenshot. | Pending owner confirmation |
| `tile-research-exomoons-in-mdwarfs.svg` | exomoons-in-Mdwarfs — Original conceptual schematic for AcademicWebsite; not research data or a project screenshot. | Pending owner confirmation |
| `tile-research-exoplanet-binary.svg` | exoplanet-binary — Original conceptual schematic for AcademicWebsite; not research data or a project screenshot. | Pending owner confirmation |
| `tile-research-ice-ages-in-alphacen.svg` | Ice-ages-in-AlphaCen — Original conceptual schematic for AcademicWebsite; not research data or a project screenshot. | Pending owner confirmation |
| `tile-research-spock-tutorial.svg` | spock-tutorial — Original conceptual schematic for AcademicWebsite; not research data or a project screenshot. | Pending owner confirmation |
| `tile-research-threebody-stability.svg` | ThreeBody_Stability — Original conceptual schematic for AcademicWebsite; not research data or a project screenshot. | Pending owner confirmation |
| `tile-research-trojans-in-alpha-cen.svg` | Trojans-in-Alpha-Cen — Original conceptual schematic for AcademicWebsite; not research data or a project screenshot. | Pending owner confirmation |
| `tile-research.svg` | Category fallback schematic | Pending owner confirmation |

## Kepler-16 header artwork (0.0.07.02)
- `kepler16-dark.webp`: owner-supplied WebP reproduction of NASA/JPL-Caltech PIA14724, Where the Sun Sets Twice (2011-09-15), https://commons.wikimedia.org/wiki/File:Kepler-16.jpg. US public-domain designation reported by Commons; uploaded derivative not byte-matched to original.
- `kepler16-light.webp`: AI-generated illustrated adaptation of the supplied composition; not NASA artwork or scientific data.
- Both local, decorative, optimized WebP. Retain old carina.jpg for now to avoid ZIP deletion ambiguity; unused in CSS.


### v0.0.07.03 — Coordinated themes
System preference is the default; explicit light/dark choices persist locally independently of analytics. The light header replaces the earlier space illustration with an AI-generated hypothetical rocky circumbinary landscape, not the surface of gaseous Kepler-16b. Scientific connection: Yadavalli, Quarles, Li & Haghighipour (2020), Effects of flux variation on the surface temperatures of Earth-analog circumbinary planets, MNRAS 499, 1506, ADS 2020MNRAS.499.1506Y. `kepler16-light.webp` is illustrative, not a simulation or NASA artwork. Dark artwork retains NASA credit. Mobile Contact placement remains deferred to .04.

The owner-supplied caricature is retained at `Design/FutureAssets/portrait-caricature.webp` for future Teaching/About use; not copied to the generated site. Original creator/license not independently verified.

## v0.0.10.02 — Current provenance status (supersedes historical pending entries)
Updated portrait supplied by Billy Quarles with ownership confirmation; photographer not independently identified. Caricature supplied by owner, retained under Design/FutureAssets, not published by the build; creator/license unverified. Dark hero: NASA/JPL-Caltech PIA14724, https://www.jpl.nasa.gov/images/pia14724-where-the-sun-sets-twice-artist-concept/; derivative not byte-matched. Light hero: AI-generated hypothetical terrestrial circumbinary landscape, not a scientific simulation. Unused carina.jpg has unknown rights; remove manually from assets/images after applying patch (no runtime references). Original conceptual SVG credits remain recorded; no independent rights certification.

## v0.2.00.07 — Teaching artwork
`teaching-caricature.webp`: 384 × 480 WebP derivative of owner-supplied `Design/FutureAssets/portrait-caricature.webp`; original retained, creator/license not independently verified.

`unk-lab-poster.webp`: frame at 10 seconds from owner-supplied UNK_lab_video_web.mp4, optimized WebP; publication permission and privacy review remain owner responsibilities.

Research portrait: `research-portrait.webp`, 480 × 480 derivative of owner-supplied `ChatGPT_Tatooine_Me.webp` (1024 × 1024). Creative Tatooine-inspired twin-sunset portrait, not a scientific visualization or documentary photograph. Creator/license not independently verified; original retained by owner. Public caption and image credits identify creative provenance.

## v0.3.02.03
`wizard-portrait.webp`: 320 × 480 derivative of owner-supplied ChatGPT_Wizard_Me.webp, creative artwork used on the Research landing page; creator/license not independently verified. Tatooine portrait relocated to the Circumbinary planets page. Public credits updated.


v0.3.02.11: data/artwork-credits.json transcribes current decorative provenance; project artwork credits remain canonical in data/projects.json. Both home header variants are credited together.

Published study figures: `figure-briseno-2026-moon-packing.webp`, `figure-patel-2026-tidally-torn.webp`, `figure-wagner-2025-astrometry.jpg` and `figure-beichman-2025-worlds-next-door.jpg`. These are scientific figures under CC BY 4.0, credited in their captions. Sources and checksums are in FIGURE_ACCEPTANCE.md.

Simulation previews: `simulation-early-solar-system.webp` is the frame at 45 seconds of the owner-supplied Quarles & Kaib (2019) simulation, and `simulation-alpha-centauri-tilts.webp` is the frame at 10.3 seconds of the combined Quarles & Lissauer (2016) animations. Both share the owner approval of their videos; neither carries an open license.

`figure-barnes-2016-venus-tilt.webp` (v0.3.03.24) is © Mary Ann Liebert, Inc. and shown by an author with attribution.

Figures from the original research page (v0.3.03.23), © AAS and shown by permission of an author; sources and checksums are in FIGURE_ACCEPTANCE.md: `figure-hong-2019-hidden-planet.jpg`, `figure-quarles-2016-around-both.webp`, `figure-quarles-2016-shapes.webp`, `figure-quarles-2016-sky.webp`, `figure-quarles-2016-tilts.webp`, `figure-quarles-2017-trappist-orbits.webp`, `figure-quarles-2018-circumbinary-grid.webp`, `figure-quarles-2018-circumbinary-limits.webp`, `figure-quarles-2018-matched-backward.webp`, `figure-quarles-2018-matched-forward.webp`, `figure-quarles-2018-matched-lifetimes.webp`, `figure-quarles-2018-matched-map.webp`, `figure-quarles-2018-packing-a-circular.webp`, `figure-quarles-2018-packing-a-matched.webp`, `figure-quarles-2018-packing-b-circular.webp`, `figure-quarles-2018-packing-b-matched.webp`, `figure-quarles-2019-obliquity-maps.webp`, `figure-quarles-2020-sample-paths.webp`, `figure-quarles-2020-stability-limits.webp`.

## v0.4.02 — Game screenshots
Taken on December 24, 2026 in Chromium from local builds of the owner's repositories: Research Run 0.7.12, The Lost Laboratory 0.4.24 and PhysicsQuest RPG 0.3.03. The owner approved publishing screenshots that day. Research Run used its Enhanced graphics, without the page's own "Full screen" button. Later rooms were reached with the games' own development or test functions, so a room may show an earlier state than a player would see. Nothing was drawn, removed or recolored; pictures were only cropped, resized and saved as WebP.

| Asset | Scene |
|---|---|
| `game-run-card.webp`, `game-run-exoplanet.webp` | Exoplanet Explorer |
| `game-run-transit.webp` | Transit Light Curve |
| `game-run-core.webp` | Core Descent |
| `game-run-molecules.webp` | Molecular Materials |
| `game-lab-card.webp`, `game-lab-arrival-hall.webp` | Prologue, Arrival Hall |
| `game-lab-instrument-house.webp` | Chapter 1, fitting workshop |
| `game-lab-cartography-tower.webp` | Chapter 2, round upper room |
| `game-lab-museum.webp` | Chapter 3, central hall |
| `game-lab-coastal-station.webp` | Chapter 4, station approach |
| `game-rpg-card.webp`, `game-rpg-castle.webp` | Castle approach |
| `game-rpg-orchard.webp` | Alder Orchard |
| `game-rpg-observatory.webp` | Observatory Lobby |
| `game-rpg-nacre.webp` | Nacre Landing |

The owner stated on December 24, 2026 that the images were generated using ChatGPT 6.2 Sol, and the credits say so. The Lost Laboratory's development narrative mentions AI image generation without naming a tool; the other two repositories do not mention it. The Lost Laboratory's code has an MIT license; the other two repositories have none.

## v0.7.02.02 — New covers
All 19 covers of Teaching and Research projects were redrawn on December 26, 2026 under their old names (`tile-edu-*.svg`, `tile-research-*.svg`), and `tile-record-students.svg`, `tile-record-talks.svg` and `tile-record-grants.svg` are new. They were drawn as vector graphics by Claude for this site, from basic shapes, with no outside pictures, traced material or fonts. They are illustrations: orbits, sizes and curves show an idea, not data. Each is 640 × 360 with everything that matters between x = 140 and x = 500, the middle square that tiles show. The fallbacks `tile-education.svg` and `tile-research.svg` are unchanged. This replaces the rule above that all categories use one 16:9 tile.

## v0.7.02.03 — Logos and pictures
Made on December 26, 2026 after the owner rejected the drawn covers of v0.7.02.02 and asked for the logos of the JupyterBooks. Each cover is 640 × 360 WebP, resized or cropped, with what matters between x = 140 and x = 500. The logos come from the owner's own repositories, whose books are CC BY 4.0. The six renderings were computed by Claude for this site with NumPy, without outside pictures; sizes and distances in them are not to scale. The drawn covers (`tile-edu-*.svg`, `tile-research-*.svg`, `tile-record-*.svg`) are no longer shown. `tile-education.svg`, `tile-research.svg` and `tile-games.svg` remain as fallbacks. The `credit` of a project cover may be empty, and `url` is an optional link to its source.

| Asset | Use | Source |
|---|---|---|
| `tile-edu-introphysics.webp` | IntroPhysics | book logo `IntroPhysics_Icon.png` |
| `tile-edu-collegephysics.webp` | CollegePhysics | book logo `PHYS1401_logo.png` |
| `tile-edu-modernphysics.webp` | ModernPhysics | book logo `modern_physics_logo.gif`, first frame |
| `tile-edu-lifeintheuniverse.webp` | LifeInTheUniverse | book logo `LITU_logo.png` |
| `tile-edu-calculusguide.webp` | CalculusGuide | book logo `calculus-icon.svg` |
| `tile-edu-compphysics.webp` | CompPhysics | book logo `Comp_Physics_diagram.png` |
| `tile-edu-astrobio.webp` | Astrobio | book logo `astrobiology.jpg`; credited to NASA as the owner stated on December 26, 2026 |
| `tile-edu-introastro.webp` | IntroAstro | book logo `jwst-galaxy-ngc1512.jpg`, Webb and Hubble image of NGC 1512; NASA, ESA, CSA, STScI, PHANGS Team, Janice Lee (STScI), Thomas Williams (Oxford) |
| `tile-edu-modernastro.webp` | ModernAstro | book logo `Diagram_of_stellar_evolution.jpg`; ESO/S. Steinhöfel, CC BY 4.0, https://eso.org/public/images/eso0948a/ |
| `tile-edu-cosmology.webp` | Cosmology | the book has no logo; Hubble image of M51 from its Chapter 26; NASA, ESA, S. Beckwith (STScI) and the Hubble Heritage Team (STScI/AURA) |
| `tile-edu-etamu-thesis.webp` | ETAMU-Thesis | two pages of the template itself, arranged on a dark background |
| `tile-research-exoplanet-binary.webp` | exoplanet-binary | book logo `CBP_logo.png` |
| `tile-research-spock-tutorial.webp` | spock-tutorial | book logo `logo.png` |
| `tile-research-cbp-stability.webp` | CBP_stability | painting of Kepler-16b, NASA/JPL-Caltech PIA14724 |
| `tile-research-threebody-stability.webp` | ThreeBody_Stability | rendering: a planet near one star of a pair |
| `tile-research-exomoon-in-binaries.webp` | exomoon-in-binaries | rendering: a giant planet with a moon and two stars |
| `tile-research-exomoons-in-mdwarfs.webp` | exomoons-in-Mdwarfs | rendering: a planet with a moon near a red dwarf |
| `tile-research-ice-ages-in-alphacen.webp` | Ice-ages-in-AlphaCen | rendering: an icy planet and two stars |
| `tile-research-trojans-in-alpha-cen.webp` | Trojans-in-Alpha-Cen | rendering: planets sharing one orbit |
| `tile-record-students.webp` | Students | Webb image of the Cosmic Cliffs in Carina; NASA, ESA, CSA, and STScI |
| `tile-record-talks.webp` | Talks | rendering: two suns setting over water |
| `tile-record-grants.webp` | Grants | part of `figure-beichman-2025-worlds-next-door.jpg`, Webb image of Alpha Centauri, CC BY 4.0 |

## Icon and link preview (v0.7.04)
- `icon.svg`: original drawing for this site, two suns above a dark horizon, after the landscape of the home page. `icon-48.png` and `icon-180.png` are the same drawing at the sizes that search results and phone home screens use; the largest is a full square, because phones round the corners themselves.
- `link-preview.jpg`: 1200 × 630, made from `kepler16-light.webp` (AI-generated illustration, see above) with the name and role from the home page.
