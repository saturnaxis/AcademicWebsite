# Changelog

## v0.3.03.24 — Early Venus figure (in development)
- Add the figure of early Venus tilt changes to Barnes et al. (2016).

## v0.3.03.23 — More figures (in development)
- Add nineteen figures from the original research page to eight studies.
- Step through a study's figures with Previous and Next in one popup, or with the arrow keys.
- Show square and tall figures whole on large screens.
- Add a short Kurzgesagt video about Earth's possible moons to Satyal et al. (2022).
- Give the gain for backward orbits at Alpha Centauri as about an astronomical unit.

## v0.3.03.22 — Complete Research review (in development)
- Give the two actions under "Research with Billy" the same button style as the postcards.
- Show the years beside the titles in the study list on phones, so the list is shorter.
- Remove repeated text from Heart of the Lion, and move the Regulus label clear of its ring.
- Make "All research themes" and "View publications" easier to tap.
- Retire eight browser test scripts that no longer ran. The main browser suite now makes their useful checks.

## v0.3.03.21 — Simpler Heart of the Lion (in development)
- Keep the Leo constellation at the center of its section, and move "Research through time" and "Connected research" into an optional explorer below it.
- Open the explorer on one research topic, so it stays short as papers are added. Topic and year menus widen the view.
- Link every title in the explorer straight to its study. Back returns to the same view.
- List every paper by topic and year when JavaScript is off.
- Correct three citations from SciX: Marie Ygouf's name in Beichman et al. (2025), S. Pete Worden's name in Wagner et al. (2025), and the issue number and month of Kipping et al. (2022).

## v0.3.03.20 — More studies and long lists (in development)
- Add stories for the seven remaining papers on the original research page, for seventeen studies in all.
- Search titles and authors, and filter by video, on Circumstellar planets and Exomoons and tides.
- Give every postcard action the same button style, without underlines, on one line from tablets up. "YouTube", "GitHub" and "View" replace "YouTube video", "Software" and "View research", and "Study page" is gone.
- Play YouTube videos from youtube.com, so signed-in Premium members can watch without ads where their browser allows it.
- Keep SciX citations in one JSON file and ask SciX only for the first reading and then once a month.
- Keep "Research through time" readable as studies are added: each topic lists only the years that have a paper.

## v0.3.03.19 — SciX connection (in development)
- Read arXiv numbers and citations from SciX each time the site is deployed.
- Keep the stored, checked values as a backup, so a SciX outage never stops a deployment.
- Match the backup AASTeX entries to the SciX format: papers with four or more authors now list the first three and "et al."

## v0.3.03.18 — Curated stories (in development)
- Add stories for six studies from the original research page, so every research theme now has at least one.
- Close every postcard with one action bar: the arXiv version, the journal version, the main figure, the video or simulation, software and a citation.
- Copy a BibTeX or AASTeX entry for any study from its citation popup.
- Keep postcards compact: figures and videos now open in popups, and the YouTube player loads as its popup opens without playing by itself.
- Remove the "Link to this study" button; the study list and existing shared links lead to the same place.
- Play two simulations directly on the site: an early Solar System that loses a planet, and planet orbits around Alpha Centauri A at four tilts.
- Add David Kipping's video about the exomoon candidate Kepler-1708 b-i, with a note on the later debate.
- Feature a figure, a simulation and a collaborator's explanation on the Research page.

## v0.3.03.17 — Theme pages (in development)
- Open each research theme with its studies, followed by software, guides and related themes.
- Add a study list that leads straight to each article, and a shareable link for every study.
- Link homepage and featured studies to the full study, including when JavaScript is off.
- Add the American Astronomical Society interview about Patel et al. (2026), which loads only on request.
- Prepare a title and author search with a video filter for themes with six or more studies.

## v0.3.03.16 — Figures, simulations and video (in development)
- Show a published figure with each of the four studies, with a short explanation, credit and links to the license and paper.
- Enlarge a figure in place at a readable size on phones and desktops.
- Support one reviewed YouTube simulation or explanation per study, loaded only after the reader asks for the player.
- Keep an ordinary YouTube link, creator, source and caption details visible when the player is not loaded or is blocked.
- Stop a video when its details dialog closes, and check every media record strictly on each build.

## v0.3.03.15 — Scientific Postcard (in development)
- Present each in-depth study as one full-width article with a plain-language headline, the original paper title, a short overview and the main finding, all readable without opening a dialog.
- Place the overview beside the finding or figure on wide screens and stack them in reading order on phones.
- Add short stories for the four current studies, with word limits checked on every build.
- Prepare a figure area with its natural proportions, caption, credit and an enlargement link. No scientific figure is published yet.
- Keep the compact homepage cards, study links and paper actions unchanged.

## v0.3.03.14 — Research landing page (in development)
- Open Research with a short introduction, the wizard portrait, six direct theme tiles and three featured studies readable without opening dialogs.
- Add research opportunities with a contact action, keep Heart of the Lion as an optional exploration, and group software and resources in one section.
- Add a persistent section menu on desktop and an accessible "On this page" menu on smaller screens, with reader-facing wording across the site.
- Check approved layout, typography, target sizes, script versions and image files automatically before packaging and deployment.
- Fix the image loading race that failed hosted checks, and report full image details on any failure.
- Release from main alone, with all nine browser suites on four workers.

## v0.3.03.13.02 — Isolated candidate validation (in development)

- Add read-only development branch and PR validation, exact SHA diagnostics, optional focused checks and a distinct full promotion gate. Production workflows unchanged.

## v0.3.03.13.01 — Shared preflight validation (in development)

- Add dependency-free selection contracts and a static preflight command; focused real HTTP checks run smallest viewport first, using existing assertions.
- Keep comprehensive browser and deployment workflows unchanged.

## v0.3.03.12.05 — Responsive browser navigation contract (in development)
- Exercise native Research sidebar disclosure states before checking accessible navigation and 44px targets; strengthen filtered visualization checks. Document proposed non-deploying preflight. No frontend or workflow changes.

## v0.3.03.12.04 — Research UI regression contract (in development)
- Verify new navigation, contextual panel, network endpoints, timeline filtering and card dimensions in existing regression gates; retain full scientific content and reuse safeguards.

## v0.3.03.12.03 — Research density optimization (in development)
- Bound software tile widths, reduce redundant spacing and limit full postcards to two columns; retain every project, summary and action.

## v0.3.03.12.02 — Research interactive optimization (in development)
- Add an immediate contextual desktop panel, mode-specific instructions, compact network nodes with edge-aligned lines, and an optional populated-lane timeline filter.

## v0.3.03.12.01 — Research hierarchy (in development)
- Compact introduction and heading sizes, retain 18px body type, enlarge sidebar labels and add section shortcuts.

## v0.3.03.11.07 — Stabilize Research selector geometry (in development)
- Reserve wrapped hint height and keep selector border and font metrics constant; retain selected underline, color and accessible state.
- Assert exclusive selection, contextual visibility, shared connections and repeated transitions in the existing HTTP gate.

## v0.3.03.11.06 — Research browser selector hotfix (in development)
- Locate contextual resources by semantic headings and verify exact links, accessible names and empty-section suppression.

## v0.3.03.11.05 — Research redesign (in development)
- Local acceptance and cumulative packaging; hosted and author acceptance pending.

## v0.3.03.11.04 — Research redesign (in development)
- Share theme navigation across all six leaf routes.

## v0.3.03.11.03 — Research redesign (in development)
- Place contextual related themes and resources in a proportional right rail on wide layouts.

## v0.3.03.11.02 — Research redesign (in development)
- Increase Research typography, compact result headings and use responsive publication grids.

## v0.3.03.11.01 — Research redesign (in development)
- Widen Research layout and introduce persistent, collapsible canonical theme navigation.


## v0.3.03.10.04 — Research verification (in development)
- Verify local Research presentation and widen compact wizard attribution popover; retain outstanding hosted and author acceptance gates.

## v0.3.03.10.03 — Research visualization and theme polish (in development)
- Remove duplicate central label, strengthen network edges, compact filtered timeline and render nonempty resource tiles.

## v0.3.03.10.02 — Research landing layout (in development)
- Compact the landing portrait and move direct theme navigation above Leo; reuse Teaching tile surfaces and preserve leaf pages.

## v0.3.03.10.01 — Research visual architecture audit (in development)
- Document measured Research baseline, six theme routes and acceptance criteria for .10.02–.10.04; preserve all author figure approvals and pending reuse gates. No frontend changes.

## v0.3.03.09.06 — Scientific postcards and bibliography (in development)
- Recheck private figure checksums, manuscript correspondence and pixel fidelity; record unresolved reuse and author approval gates; retain text-only postcards.
- Implement condensed homepage, contextual visualization and full theme-page scientific postcards with shared accessible detail dialogs; retain text-only pending figures.
- Audit existing scientific postcards and canonical publication relationships.
- Establish compact, standard and detail presentation contracts and scientific figure provenance requirements.
- Preserve existing website presentation while preparing verified figure selection.
- Require reviewed scientific figure provenance and retain text-only cards until assets and permissions are verified.
- Give scientific postcards a distinct light and dark exhibit style, visible main results and accessible scholarly actions.

- Plan monthly SciX bibliography and personal metrics synchronization with curated research content and complementary scholarly links.
- Add offline-only synthetic retrieval, bounded pagination, identity validation, scoped metrics and atomic fixture snapshots.
- Add isolated canonical merge candidates and secure complementary scholarly links; preserve curated records and defer unverified bibcodes.
- Add monthly/manual offline synchronization workflow with hard-disabled credential boundary and isolated rollback smoke test.
- Project explicit research associations separately from bibliography-only records; document versioned arXiv figure candidates.

- Audit versioned figure captions and license authorities; separate acquisition from authorization and retain pending asset verification.

- Record four verified manuscript figure references and checksums in a disabled acquisition manifest; keep original assets and previews outside the deployable tree.

- Add offline bounded archive extraction, lossless WebP review candidates, independent PDF rendering and isolated failure handling; keep all figures pending.

- Add isolated figure synchronization verification, bounded arXiv staging for private repositories only, and hard-disabled SciX probe boundary.

## v0.3.02 — Heart of the Lion and visual usability
- Establish the sourced Leo constellation, fixed stellar anchors, accessible theme selection and local D3/native SVG rendering.
- Add canonical publication relationships, directly labeled research network and thematic timeline with contextual details and explicit bibliography scope.
- Introduce theme-aware blue/gold section headings and credited research portraits.
- Provide page-scoped footer credits, image-local artwork overlays and compact active-theme hero attribution popovers.
- Improve CI timing diagnostics and suite scheduling; synchronize regression contracts and conditional-control accessibility checks without weakening gates.
- Consolidate fifteen subreleases with owner visual acceptance; final hosted nine-suite verification remains pending.

## v0.3.01 — Research inventory and architecture
- Start Research development from accepted Teaching source; place research overview before the existing software catalog.
- Align shared footer utilities and professional profiles on one desktop row, retaining mobile wrapping and keyboard access.
- Inventory existing research records and establish six CV-grounded canonical themes; retain the stellar-binaries umbrella and existing publication associations.
- Validate research project and reference roles; add six static theme routes and refine Alpha Centauri publication associations without expanding umbrella references.
- Extend integrated HTTP checks to all six leaf routes with complementary desktop/mobile theme coverage and canonical link and empty-state assertions.

## v0.2.00 — Teaching milestone acceptance
- Accept the institutional portfolio of 21 courses, accessible details dialogs and ETAMU-only resource associations.
- Deliver the curated Teaching action bar and thematic dashboard, with responsive layouts and coordinated themes.
- Integrate the UNK laboratory video with persistent media management and privacy safeguards.
- Retain comprehensive deployment gates and two-worker browser verification, measured at 161.91 seconds versus 312 seconds sequentially.
- Consolidate acceptance and Research continuity documentation; publish automatically only after successful milestone verification and Pages deployment.

## v0.2.12 — Browser regression performance and Teaching progress
- Correct the deployed v0.2.00.12 version label without rewriting history; Teaching milestone acceptance was pending at that release.
- Hosted browser verification improved from 312 s to 161.91 s with two workers (48.1% reduction).
- Add ETAMU, Valdosta State and Nebraska at Kearney teaching portfolios with verified historical appointments, typed canonical resource relationships and distinct planned offerings; expand historical descriptions and teaching methods from private syllabi, separate UNK physics courses and add VSU Directed Studies.
- Organize the dedicated dashboard by five themes, cross-list educational games and add theme filters.
- Automatically publish accepted milestone releases after successful main deployment; support exact-commit recovery.
- Add four curated Teaching project tiles and a distinct dashboard action using canonical project metadata.
- Retire the short-lived Education route; retain stable internal project classifications.
- Establish validated Teaching routes and content relationships; compact the shared header, move utilities to the right, remove redundant navigation and feature the teaching caricature; integrate manually managed UNK video and exclude large media from custom milestone archives; synchronize course data and improve reference diagnostics; center UNK course tiles alongside compact video with accessible play overlay; synchronize browser course counts, IDs and UNK column expectations; tier CI verification and reuse verified milestone deployment; remove UNK course links and frame the laboratory video in a matching card.

- Compact all 21 course tiles with concise summaries and accessible details dialogs; retain full descriptions, methods and ETAMU resource links.

- Add theme-aware teaching tile elevation, simplify homepage category tiles and abbreviate postcard authors while preserving canonical metadata.

- Run selected browser suites with bounded parallel workers and report individual durations without dropping coverage.

## v0.1.00 — Architecture acceptance
- Accept the six-page academic portfolio architecture, shared navigation, themes, privacy safeguards and project catalog.
- Record successful hosted verification of v0.0.11 and retain continuous deployment with milestone-only official releases.
- Correct portrait provenance and establish the accepted baseline for Teaching development.

## v0.0.11 — Integrated hero composition
- Restore continuous astronomical backgrounds in both themes with localized contrast gradients.
- Center the updated portrait on desktop and retain responsive readability.
- Replace the obsolete separate-panel assertion with integrated-background regression checks.

## v0.0.10 — Architecture acceptance corrections
- Replace the professional portrait and retain the supplied caricature for future use.
- Separate light hero artwork from the text area and correct search placeholder contrast.
- Update Node 24-compatible CI dependencies and reconcile live audit evidence, provenance and cleanup requirements.

## v0.0.09 — Visual layout refinement
- Unify Games into a responsive grid while retaining searchable gameplay labels and project actions.
- Replace the opaque hero panel with theme-aware gradient scrims and a narrower introduction.
- Document dashboard grouping and artwork visibility principles; add layout regression coverage.

## v0.0.08 — HTTP regression reliability
- Scope primary navigation checks to the named landmark and verify all six labels and destinations.
- Trigger lazy image loading before decoding; verify header/footer controls and dialog focus restoration.
- Add shared offline DOM regression checks, static navigation coverage and page/theme/viewport failure diagnostics.

## v0.0.07 — Academic architecture refinement
- Establish Teaching as the canonical route with a legacy Education redirect.
- Add Publications to the homepage without adding a repository category.
- Record the accepted content architecture, validated professional profiles, shared social footer, structured content collections, reusable scientific postcards and curated recent activity.
- Replace the hero with optimized Kepler-16 artwork and prepare an illustrated light-theme asset.
- Add persistent system/light/dark preferences and a planetary-view light header linked to circumbinary illumination research.
- Reserve Contact and theme controls above a balanced mobile navigation grid; add real HTTP and internal-link regression gates; repair malformed workflow insertion during consolidation.

## v0.0.06 — Dialog reliability
- Track explicit dialog triggers and synchronize cancellation, closure and focus restoration.
- Verify keyboard activation, bidirectional focus containment and repeated dialog interactions.
- Capture browser failure screenshots and traces in CI while retaining all deployment gates.

## v0.0.05 — Hosted browser compatibility
- Pin CI runners to Ubuntu 24.04 for Playwright 1.57.0.
- Wait for dialog dismissal and focus restoration with contextual failure diagnostics.
- Preserve browser regression gates and milestone-only release publication.

## v0.0.04 — Architecture corrections
- Deploy verified main-branch updates continuously; reserve official releases for accepted milestones.
- Clean generated output and strengthen repository hygiene.
- Validate accepted milestone versions and publish only their changelog entry with restricted workflow permissions.
- Prevent native contact submission and validate public metadata; enforce analytics opt-in and withdrawal.
- Validate project classifications and destination paths, derive regression counts from the catalog, and record eligibility and artwork evidence.
- Gate deployment and milestone publication on portable browser checks; improve accessible launch labels, catalog headings and page metadata.

## v0.0.03 — Visual Identity
- Formalized the incremental development workflow.
- Refined homepage typography, portrait placement and category hierarchy.
- Established reusable project tiles and local artwork fallbacks.
- Organized education, research and game resources with individual schematic artwork.
- Refined project detail dialogs and shared category navigation.
- Improved responsive layouts, keyboard access, touch targets and artwork fallback verification.

## v0.0.02 — Website Architecture
- Converted the prototype into a multipage website.
- Added shared navigation, contact and project dialogs.
- Established milestone release automation and preview indexing controls.
- Added development and migration documentation.

## v0.0.01 — Initial Prototype
- Created the academic homepage and professional profile.
- Integrated 22 public GitHub projects across three categories.
- Added search, project details and responsive layouts.
- Introduced contact and analytics configuration previews.
