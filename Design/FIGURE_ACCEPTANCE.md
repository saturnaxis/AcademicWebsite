# Figure acceptance register — v0.3.03.09.06

Status: all four active candidates have author visual/selection approval recorded; reuse clearance pending for all four; no public promotion. Review inputs: four supplied versioned arXiv archives, manifest and .09.03 private review ZIP. All four archive, original and optimized SHA-256 values independently matched the manifest/provenance; original bytes matched archive members. Numbered TeX figure environments and captions rechecked. All optimized pixels exactly matched a fresh MuPDF rasterization or original PNG. Contact sheet visually inspected; not a substitute for author full-resolution inspection.

| Candidate | Source correspondence | Dimensions | Reuse evidence and remaining gate |
|---|---|---|---|
| Briseño Fig. 2 | Six panels; lifetime and eccentricity | 2400 × 1253 | Prior publisher CC BY 4.0 report; preprint distribution license does not grant reuse. Published artwork match or explicit permission required. |
| Patel Fig. 2 | Four lifetime maps | 2400 × 1671 | Prior arXiv CC BY 4.0 report; verify license record and credits. |
| Wagner Fig. 3 | Sixteen recovery/error panels | 3153 × 3043 | Prior arXiv CC BY 4.0 report; verify license record and credits. |
| Beichman Fig. 2 | JWST/MIRI three epochs; candidate S1 only August 2024 | 2400 × 1807 | Prior arXiv CC BY 4.0 report; verify license, observatory/data credits and JPEG warning. Manuscript confirms programs 1618, 6797, 9252. |

No fresh external license verification or publisher artwork comparison performed. TeX source does not itself establish a reuse license. Prior evidence links are in SCIENTIFIC_POSTCARDS.md. No third-party exclusion clearance inferred from captions. Author selection/visual approval is distinct from reuse authorization. For Beichman, require explicit acceptance of the rendering warning or replacement with a clean licensed source. Candidate versus archived independent Poppler rendering mean absolute RGB differences: Briseño 4.6940, Patel 3.0354, Beichman 1.9224 (0–255); archived Beichman diagnostics report three premature JPEG termination warnings. This is a screening comparison, not proof of undamaged embedded data. No figure promoted. Preserve originals and candidate hashes; no crop/recolor/inversion. PNG native dimensions retained; PDF rasterization at 2400 px long edge. Author approvals recorded below. Dense plots require full-size viewing and responsive figure testing after approval.

## Author decision — 2026-12-22

| Candidate | Visual and selection approval | Reuse authorization |
|---|---|---|
| Briseño et al., Figure 2 | Approved | Pending |
| Patel et al., Figure 2 | Approved | Pending |
| Wagner et al., Figure 3 | Pending (not selected) | Pending |
| Beichman et al., Figure 2 | Approved; current rendering visually accepted despite JPEG warning | Pending |

Author acceptance does not establish reuse rights or resolve the underlying JPEG diagnostic. Retain the warning in provenance. No public promotion authorized; retain text-only fallbacks, disabled live SciX requests and existing deployment gates.

## Author selection revision — 2026-12-22

Wagner et al. Figure 1 replaces Figure 3 (historical candidate only). Selection approved by author; visual fidelity approval and reuse authorization remain pending. Supplied arXiv 2509.13513v1, Exomoons.tex first active figure environment, label orbit, asset f1.png, 2882 × 1028 pixels. Two panels illustrate an intentionally exaggerated hypothetical 30 Earth-mass moon around a Saturn-mass planet and the actual-scale zoom; not an observed moon. Archive checksum matched; original SHA-256 `c3b7015d99be0fea2f60d4e3af953fa588e635a86c9f83befe4937215221a396`; lossless WebP decoded RGBA pixels exactly match source; candidate SHA-256 `662a1a52c078b9cde4ef470f292d6b22b8abc1378d4ead098bcae56d3499f796`. Publisher correspondence, license and credit clearance not newly verified. Prior Figure 3 review results are historical and do not transfer. Other three author approvals unchanged. No public promotion; VERSION unchanged.

## Final author visual and selection acceptance — 2026-12-22

The author explicitly approved Wagner et al. Figure 1 for visual fidelity and selection. This completes author acceptance for the four active candidates and supersedes earlier pending author statuses.

| Active candidate | Author selection and visual fidelity | Reuse authorization |
|---|---|---|
| Briseño et al. Figure 2 | Approved | Pending |
| Patel et al. Figure 2 | Approved | Pending |
| Wagner et al. Figure 1 | Approved | Pending |
| Beichman et al. Figure 2 | Approved, including current rendering despite JPEG warning | Pending |

Wagner Figure 3 is historical only. Retain Beichman JPEG diagnostics in provenance. Author approval is not reuse clearance; publisher correspondence, applicable licenses and credits still require verification. No public promotion authorized. Preserve text-only fallbacks, canonical records, disabled live SciX requests and strict deployment gates. Research navigation work may proceed independently. VERSION remains 0.3.03.09.06. Documentation-only update; no executable changes or new regression results.

## Reuse clearance and publication — v0.3.03.16, 2026-12-23

The site owner confirmed that the four selected figures may be reused with attribution under CC BY 4.0. This closes the reuse gate that earlier entries record as pending. All four are now public. The entries in `data/publication-figures.json` describe the earlier private arXiv candidates and keep their review status.

**License authority.** [AAS Journals](https://journals.aas.org/article-charges-and-copyright) state that authors of articles accepted after 11 October 2021 keep copyright and that the articles carry a CC BY 4.0 license. All four papers are in AAS journals and were published in 2025 or 2026. The [Astronomy Image Explorer](https://www.astroexplorer.org/) pages list each figure as "© The Author(s). Published by the American Astronomical Society." None of the captions reviewed there credits a third party.

| Figure | Source used | Source SHA-256 | Change |
|---|---|---|---|
| Briseño Fig. 2 | `figures/reference/figure02_luna_lifetime_reference.pdf` in AlanB2006/Moon-Packing, identical to the approved arXiv PDF | `80aa69983ce632b2a54112aede93a54d365d7c9416ff08081ac3c125d43c5eaf` | Rendered at 2400px, lossless WebP |
| Patel Fig. 2 | [ajae1b8cf2](https://www.astroexplorer.org/details/ajae1b8cf2), 3263 × 2273 | `774fbd8b75eae0de0219be4c7c68b999da8f96a9d9533bf92ceda8026f1e3f94` | Resized to 2400px, WebP quality 92 |
| Wagner Fig. 1 | [apjlae0741f1](https://www.astroexplorer.org/details/apjlae0741f1), 1088 × 390 | `b6cff5343a6698bf72d5532fb04fb3779e5e6c8cf8385565b8f59bdf374c396d` | None |
| Beichman Fig. 2 | [apjladf53ff2](https://www.astroexplorer.org/details/apjladf53ff2), 1280 × 953 | `f4dbd7dc0bd412bca3edb22252d4575a95d2c9e5120102319a26adddab675586` | None |

The published Briseño figure (apjae8c33f2, 1280 × 670) was compared by eye with the repository PDF and shows the same six panels. The published Beichman file avoids the damaged JPEG data recorded for the arXiv candidate. The Wagner and Beichman files are smaller than the arXiv originals; replace them if higher-resolution copies are supplied.

Captions and alternative text were written for the site from the published captions and need author review.
