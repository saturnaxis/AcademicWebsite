# Project tile artwork

All categories use the same 16:9 tile component. The category color and original local SVG illustration are the default, not a screenshot of a project. Use real project screenshots or scientific figures in later subreleases, with permission and attribution. Prefer WebP or optimized PNG/JPEG, 640 × 360 or larger at the same aspect ratio, ideally under 150 KB. Keep important content in the central area; avoid text embedded in images. Use descriptive alt text for informative images and empty alt text for decorative images. Store artwork locally under assets/images/; do not hotlink. Optional project JSON artwork object: `{"path":"assets/images/example.webp","alt":"Description","credit":"Source and permission"}`. The build validates local file existence and credit; failed image loads revert to the category illustration. Titles and summaries remain HTML, with no truncation. Launch links open a new tab; title and Details open the existing modal. Keep actions at least 44 px high. Review image rights and mobile crops before milestone acceptance.

Education artwork uses original subject-specific schematic illustrations (not screenshots or quantitative plots), with decorative empty alt text because adjacent titles identify the resources.

Research illustrations are conceptual, not quantitative figures. Do not imply that schematic orbits, curves or points are measured or simulated results.

Games artwork uses purple-and-gold conceptual illustrations of gameplay genres, not actual screenshots.
