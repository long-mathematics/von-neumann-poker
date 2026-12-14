# Sources, provenance, and publication scope

## Source research

The von Neumann source is Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, dated 4 December 2026, [Zenodo record 24840890](https://zenodo.org/records/24840890).

The investigated source-code snapshot was [jaakkokulhia/game-theory-pack at 0d1d468](https://github.com/jaakkokulhia/game-theory-pack/tree/0d1d468). The source paper and that external repository are not redistributed here or relicensed under this repository's MIT license.

| Development here | Source interface |
|---|---|
| Distribution and growth | Theorem 15 and Lemma 27; the exact finite-game optimization and bounded mixed-value correction |
| Quadratic phase laws | The same finite-game interface; subsequent lattice, unit, and averaging arguments are supplied in the notes |
| Newman extensions | Theorem 45's scalar objective; saturation is interpreted in the source's finite-support setting |
| Newman leading constant | The same scalar objective and its infinite rounding-energy reformulation; the scaling integral and zeta evaluation are supplied here |
| Positive-FGM sign | The endpoint equations and bounds in Theorem 41 |
| Negative-FGM transitions | Theorem 40 and §23.3; boundary parametrization, existence/window, elimination, and the two uniqueness certificates are supplied here |
| Three-player density | Theorems 77–78, Corollary 79, and §23.5; bounded deviations, torus injectivity, algebraic independence, and the density proof are supplied here |
| Metric and logarithmic extensions | The completed manuscript's upper/excursion estimates and compact prefix theorem, combined with the classical metric Diophantine results cited in the notes |
| Effective algebraic bets | The existing continued-fraction power criterion with explicit constants; the general algebraic application assumes the supplied announced effective Roth proposition |
| Raise investigation | Theorem 62, Corollary 63, Table 14, and the remaining unrestricted existence question |

The ordinary continued-fraction facts used in the main paper are referenced to Hardy and Wright, *An Introduction to the Theory of Numbers*, sixth edition, Chapters X–XI.

### Announced effective Roth input: 7 December 2026 addition

The [effective algebraic-bet note](../research/diophantine-extensions/effective_algebraic_bets.md) uses the exact proposition in `statements_only/EffectiveRoth.lean`, supplied in `statements_only.tar.gz` alongside the [ABC/Vojta announcement reference](https://www.alphaxiv.org/abs/2612.abc-vojta-announced-results). The source member was read and its bytes checked against the archive. Its SHA-256 is `c7f5da17aac794d893f722db38bf2534de79d57581eecdd2e53d6f3cf576f548`; the archive SHA-256 is `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The announcement page was not independently retrievable during the addition.

The file defines an explicit denominator threshold and an irrationality estimate with exponent $2+1/(m+1)$. Its final theorem is supplied with `sorry`. Accordingly, the general algebraic effectivity theorem is explicitly conditional on that announced input. The new note proves the global finite-denominator reduction and the explicit poker transfer; it does not claim to prove effective Roth or verify its announcement. The external archive is referenced, not redistributed or relicensed. The original main manuscript and prior analytic results are preserved.

## Two-player Kuhn poker

Jaakko Kulhia and Jari Kuikanmäki, *Kuhn Poker with n Cards and Any Bet Size*, 7 December 2026, §12, asks whether the first player's total loss from playing a pure strategy can be unbounded for irrational bets. The Kuhn note uses their equilibrium (Theorem 2), cardwise payoffs (Lemmas 1 and 14), and exact decomposition (Lemma 19 and the proof of Theorem 27). Theorem 27(a) gives the rational-bet bound. The mismatch inequality, localization for arbitrary near-optimal pure plans, density argument, and convergent subsequence are derived in this repository. [Zenodo record 24950569](https://zenodo.org/records/24950569) · [Kuhn research note](../research/kuhn/irrational-loss.md)

The [Kuhn growth note](../research/kuhn/exact-growth.md) extends the block construction to growing displacements. It proves a two-sided comparison for the actual Kuhn loss, then applies the grid and determinant arguments of the [von Neumann manuscript](../papers/diophantine-distributions/poker_diophantine_distribution.tex) with the Kuhn high-bet count. The [conjecture register](../README.md#conjecture-status-and-sources) gives attribution by question and by game.

Conjectures 28 and 29 and the predicted bet-two table are due to Kulhia and Kuikanmäki. The [rational-bet proof](../research/kuhn/rational-periods.md) uses their finite equilibrium, cardwise payoffs, interior optimal strategy of Lemma 26 and bounded-regret estimates of Theorem 27. The reduction of arbitrary betting sets, the bounded-offset residue arguments and the exact evaluation of the eventual bet-two coefficients are developed in the project. The [upstream authors’ record](https://github.com/jaakkokulhia/game-theory-pack/tree/9f577b8de9906895cd86e60296ff2b3e1ee268e2/kuhn) labels the conjectures open. The [sharp-onset sequel](../research/kuhn/sharp-onsets.md) proves the authors’ Table 5 from the first legal decks. It supplies the four-block first-player certificate, the exact three-piece second-player rank formula, and effective finite cutoffs. The project proofs have not been independently peer reviewed.

The [13 December drafts](../papers/kuhn-all-bets/README.md) start from the 7 December preprint, especially its payoff identities, Theorem 2, Theorem 24, Lemma 26 and the questions in §12, together with the [9 December interval result](../research/kuhn/small-deck-values.md). The authors of the source announced [all-deck results on 13 December](https://x.com/jarikuikanmaki/status/2132125005404082403). The project derived its corrections and extensions without a later proof from those authors. The drafts and verification programs were prepared with OpenAI Codex. They have not received independent mathematical review and make no priority claim.

The [independent-menu draft](../papers/kuhn-all-bets/kuhn-independent-menus.pdf) extends the project's [three-card solution](../papers/kuhn-all-bets/kuhn-extensions.pdf#page=8) to uniform distinct ranks and arbitrary positive menus without raises. Kulhia and Kuikanmäki's [Theorem 45](https://zenodo.org/records/24840890) treats the related one-bettor integer menu. The draft derives the two-player reduction from the deal payoffs and uses real stakes to construct the support lower bounds. The draft and exact solver were developed with OpenAI Codex and await independent review.

## Imported research packages

The repository consolidates work developed on 5 December 2026:

1. The completed distribution/Diophantine proof, standalone source, PDF, and three audits.
2. The earlier quadratic-bet package, including the periodic and logarithmic refinements, exact overlap certificate, C++ sweep, retained data, and figure.
3. The further-conjectures package, including the positive-FGM proof and pure-optimal Player 2 classification.
4. The optimization research package, including the earlier Newman extension checker, sparse dependent-hand LP, unrestricted raise MILP, and retained examples.
5. The subsequent theory package: three-player densities, the Newman leading constant, metric/logarithmic growth, bounded-type logarithmic laws and counterexample, and negative-FGM transitions with exact certificates.

All unique mathematical notes, code, retained data, and useful figures are included. Duplicate copies of the Newman extension note were identical; one canonical copy is retained. Intermediate TeX assembly fragments are replaced by the standalone manuscript. Temporary transfer metadata, compiler logs, executables, and the independent source paper are not repository contents.

The [import manifest](import_manifest.json) records original file hashes before publication edits. Its relative source-package identifiers are provenance labels, not runtime paths. The [verification record](verification.json) identifies the public manuscript and checks performed during preparation.

The [theory-extension manifest](theory_extensions_manifest.json) records the later package's original and public file hashes. The [theory-extension verification record](theory_extensions_verification.json) records its symbolic certificate checks and distinguishes them from analytic proofs and numerical illustrations. The later results are published as companion notes; the original main manuscript's mathematical content is preserved.

## Presentation and portability edits

The public manuscript adds Christopher D. Long's author metadata to the audited source. Its mathematical body is unchanged. The original audited standalone source hash is

```text
798206061f59915e96014b6f18294b104a2da0c6e5f3c20cbb39d158a663e93d
```

Display mathematics uses GitHub math fences to preserve double norm bars, set delimiters, and multiline formulas. Inline formulas use explicit delimiter macros where Markdown would consume backslashes. Other publication edits standardize Markdown math, companion links, and true-loss/proxy notation; remove conversational hardware wording; label superseded overviews; and allow the plot to write into a separate output directory. The retained mathematical checkers, historical numerical data, and MILP implementation preserve their original algorithms.

The quadratic material remains an active supplement. General nonconvergence is consolidated in the main paper, while the quadratic unit description, logarithmic law, optimal common-tail endpoint, and explicit certificate retain additional content.

The later theory notes remove draft-workflow wording, use the same Markdown math conventions, and link their hypotheses to the relevant existing results. The negative-FGM polynomial and rational certificate are preserved byte-for-byte. The new checkers add reproducible summaries and explicit dependency handling around the original algebraic calculations. General FGM uniqueness, unrestricted three-player equilibrium classification, and a typical unbounded-type logarithmic law were left open at that stage.

## Evidence and execution history

The original numerical experiments ran in the research session's execution environment, not on the researcher's personal workstation. No recorded commercial-backend or GPU benchmark is claimed. The raise pilot is an aggregate historical record; the two newer positive profiles and LP exports are retained in full.

During repository preparation, the exact Newman and quadratic certificate outputs were reproduced, the retained raise witnesses were independently checked, and the numerical programs were smoke-checked. See [audit and verification record](audit-record.md).

The audits were independent review passes within the AI-assisted research workflow. They are not external peer review or proof-assistant verification. Attribution to upstream results is explicit, and publication priority beyond the cited source has not been established.

## License and citation

Original research text, source code, data, and figures in this repository are provided under the [MIT license](../LICENSE), copyright 2026 Christopher D. Long. Third-party tools retain their own licenses. [CITATION.cff](../CITATION.cff) supplies repository citation metadata; cite the relevant manuscript or note when referring to a particular theorem.

## 8 December follow-up

The [logarithmic distribution](../research/diophantine-extensions/haar_logarithmic_law.md) and [balanced estimate](../research/diophantine-extensions/balanced_algebraic_bounds.md) are new companion arguments from this review. The first addresses the earlier typical-bet question. Neither is part of the earlier saved packages. The theory manifest records the historical publication bytes at [the pre-review revision](https://github.com/long-mathematics/von-neumann-poker/tree/a118847902bfcabcc8417adc11d3c952c714ed61). Subsequent Markdown repairs, links and status updates change some current file hashes.


## Conjecture follow-up, 9 December 2026

The [register](../README.md#conjecture-status-and-sources) attributes each question to the primary finite or continuous game source. The new Newman first-player criterion, noninteger von Neumann cutoff, all-bet FGM curve, random-share equilibrium, exceptional three-player density, finite-menu results, cusp classification and small-deck Kuhn proof are project research drafts. Billingham's three-player all-check threshold and the source authors' integer-bet cutoff and finite computations are prior results. The project independently certifies finite instances and states which general questions remain. [Von Neumann source](https://zenodo.org/records/24840890) · [Kuhn source](https://zenodo.org/records/24950569) · [Billingham](https://arxiv.org/abs/1802.04670)
