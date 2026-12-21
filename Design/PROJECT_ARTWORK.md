# Project tile artwork

All categories use the same 16:9 tile component. The category color and original local SVG illustration are the default, not a screenshot of a project. Use real project screenshots or scientific figures in later subreleases, with permission and attribution. Prefer WebP or optimized PNG/JPEG, 640 × 360 or larger at the same aspect ratio, ideally under 150 KB. Keep important content in the central area; avoid text embedded in images. Use descriptive alt text for informative images and empty alt text for decorative images. Store artwork locally under assets/images/; do not hotlink. Optional project JSON artwork object: `{"path":"assets/images/example.webp","alt":"Description","credit":"Source and permission"}`. The build validates local file existence and credit; failed image loads revert to the category illustration. Titles and summaries remain HTML, with no truncation. Launch links open a new tab; title and Details open the existing modal. Keep actions at least 44 px high. Review image rights and mobile crops before milestone acceptance.

Education artwork uses original subject-specific schematic illustrations (not screenshots or quantitative plots), with decorative empty alt text because adjacent titles identify the resources.

Research illustrations are conceptual, not quantitative figures. Do not imply that schematic orbits, curves or points are measured or simulated results.

Games artwork uses purple-and-gold conceptual illustrations of gameplay genres, not actual screenshots.

## Asset-level inventory — 0.0.04.04

Existing schematic credits are recorded as supplied, not independent proof of ownership or licensing. All files are local; permission confirmation remains pending. No new artwork added.

| Asset | Use / recorded provenance | Rights status |
|---|---|---|
| `carina.jpg` | Hero background; original source and license not documented | Pending owner confirmation |
| `portrait.jpg` | Professional portrait; photographer and permission not documented | Pending owner confirmation |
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
