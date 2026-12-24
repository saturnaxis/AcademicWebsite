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

## Figures from the original research page — v0.3.03.23, 2026-12-23

The owner asked to add the figures in `wix-media files.zip` where they help. The original page groups them by paper, and each was then compared by content with the figure captions of the arXiv version. Publisher artwork was not compared.

**Reuse.** All eight papers appeared in AAS journals before 11 October 2021, so they are not under CC BY 4.0. AAS holds the copyright and [leaves control of reproduction with the original authors](https://journals.aas.org/article-charges-and-copyright). The owner is an author of all eight. The credits say "© AAS" and "Reproduced by permission of the AAS", the wording AAS suggests.

| Figure | File in the archive | Source SHA-256 | Published file |
|---|---|---|---|
| Quarles et al. (2020), Figure 7 | `SType_ac_Incl.png` | `0664cd887bec8edb623547c44aeb6409f8529de10125de25a9167d926d85c9af` | `figure-quarles-2020-stability-limits.webp` |
| Quarles et al. (2020), Figure 5 | `LK_samp.png` | `22e15ee0a59401d71981b5a18ed69246ddfac5ddb00a86c6b7917332d0199f9e` | `figure-quarles-2020-sample-paths.webp` |
| Quarles, Li & Lissauer (2019), Figure 4 | `Fig3_aCen_orig.png` | `0fc8d3c1381de78712799f77baf75c7755ebdb8f25cefe573a90f93f205afe39` | `figure-quarles-2019-obliquity-maps.webp` |
| Hong et al. (2019), Figure 6 | `Hong_fig.jpg` | `a0cd163a0720610d86ad5999b255588f6c6bff1be3cd2f4705c72414b129ce3b` | `figure-hong-2019-hidden-planet.jpg` |
| Quarles et al. (2018), Figure 5 | `CBPs_ac.png` | `22bd2b3ddadb303afe8fa271beb71a94447f059ed8bc9cc2ad70b0c9b3e1c463` | `figure-quarles-2018-circumbinary-limits.webp` |
| Quarles et al. (2018), Version of Figure 1 | `MuEcc_bin0_emax.png` | `d907b5a2b74c994e9a664924c2a5811407c4abcd6c63c928f4d182f1e392121d` | `figure-quarles-2018-circumbinary-grid.webp` |
| Quarles & Lissauer (2018), Figure 6 | `aCenA_circ_235.png` | `bcf64c8a13de2b78447ff67cfc7837ba36af7e4485b30f4798caa809f3000ee0` | `figure-quarles-2018-packing-a-circular.webp` |
| Quarles & Lissauer (2018), Figure 7 | `aCenB_circ_235.png` | `f17c2d801c9c2e953c08522b603beeffb81bf8b017a7e956ebfeb9868d110193` | `figure-quarles-2018-packing-b-circular.webp` |
| Quarles & Lissauer (2018), Figure 8 | `aCenA_ecc_235.png` | `70b26739777d8b5d5eecae717cc1443d72f79fd1edd70a561afc0dc459490b52` | `figure-quarles-2018-packing-a-matched.webp` |
| Quarles & Lissauer (2018), Figure 9 | `aCenB_ecc_235.png` | `74904f5f7e26ab6f90023c458a45f9408138b8b7ce3055402eb6bba52e75f34f` | `figure-quarles-2018-packing-b-matched.webp` |
| Quarles, Lissauer & Kaib (2018), Figure 8 | `aCenB_lifetime_both.png` | `6868b8b09590371e6eebebbf65a0cd803202144b4ed6c0e93411d143083fbf10` | `figure-quarles-2018-matched-lifetimes.webp` |
| Quarles, Lissauer & Kaib (2018), Figure 4 | `EccVec_Pro.png` | `d94bade4e1aaaaed317bb362540c3eba4d828b208c2053286790b2faf2fdb306` | `figure-quarles-2018-matched-forward.webp` |
| Quarles, Lissauer & Kaib (2018), Figure 5 | `EccVec_Retro.png` | `3ccb454e457bfa23fdc5be9783f6bb8ff13766716df1f50fee5317c3a86ba66c` | `figure-quarles-2018-matched-backward.webp` |
| Quarles, Lissauer & Kaib (2018), Figure 2 | `aCenB_ew.png` | `218f0469a07cbe7a70d9699a492cd70cf2f20e8eff5fa777e46dcf72e3221464` | `figure-quarles-2018-matched-map.webp` |
| Quarles et al. (2017), Figure 1 | `Initial_positions.png` | `a2580a4bf5fa9503c438033512b9edb804f46cda649605c5e72ef9c059ab85d4` | `figure-quarles-2017-trappist-orbits.webp` |
| Quarles & Lissauer (2016), Version of Figure 11 | `aCen_sum_alt_a.png` | `f55412f0e117ff2a4a454a33d852ef69be1fc88528fd442f7f120de954dfc1ac` | `figure-quarles-2016-tilts.webp` |
| Quarles & Lissauer (2016), Version of Figure 11 | `aCen_sum_alt_b.png` | `26a829157fa4158012358dd7469a07e3512c943d394c177aff527aec4a6f4bb9` | `figure-quarles-2016-shapes.webp` |
| Quarles & Lissauer (2016), Figure 9 | `cloud_panel3.png` | `81259536f6588cf4f00fd2c49f1f0676fea1f4d8fa5eec5d8ba3caed8893cc05` | `figure-quarles-2016-sky.webp` |
| Quarles & Lissauer (2016), Figure 8 | `aCen_CBP_ia.png` | `134363dc1c00e1f1dafa3040a88b53099b8e29ebfc001d4c044dfba4f38680a9` | `figure-quarles-2016-around-both.webp` |

PNG sources are lossless WebP at up to 2000px wide. The Hong file is unchanged.

**Three figures differ from the paper.** `MuEcc_bin0_emax.png` has black limit lines where the caption of Figure 1 describes cyan. `aCen_sum_alt_a.png` and `aCen_sum_alt_b.png` are later versions of Figure 11 with the habitable zone added. All three are labeled "Version of". The last two do not name the star; the author confirmed on December 23, 2026 that both show Alpha Centauri B.

**Early Venus (v0.3.03.24).** `Fig3.png` (SHA-256 `08f52114bb0e45950ca14bb9d46d0b30baf3dcb4bf0d45f21e1521fa14a93fb5`) is published as `figure-barnes-2016-venus-tilt.webp` with Barnes et al. (2016). It corresponds to Figure 11, without the billion-year range, so it is labeled "Version of". The paper is in *Astrobiology* (Mary Ann Liebert). The owner, an author, stated on December 23, 2026 that the journal's standard license lets authors use it with attribution. The license text itself was not seen.

**Not used.** `QL16_AJ.png` and `Trappist_ApJL.png` are pictures of the papers' first pages, not figures.

The author approved the nineteen captions of .23 on December 23, 2026. The caption of the early Venus figure still needs author review. The alternative texts were not part of that review.
