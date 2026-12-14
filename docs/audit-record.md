# Audit and verification record

Prepared 5 December 2026. The machine-readable preparation record is [verification.json](verification.json).

## Analytic distribution and growth proof

Three independent review passes checked:

1. The source identities, the feasible region, and the direction and size of the bounded correction.
2. Convergent-block feasibility and uniformity, the determinant obstruction, phase counting including rational slopes and shrinking intervals, exact growth, endpoint power bounds, and the Liouville case.
3. Both directions of the affine-lattice comparison, compact convergent bases, moving-basis Fourier estimates, the asymmetric difference-body formula, first overlap, nonconstancy, prefix averaging, and the common lower tail.

The [audit reports](../papers/diophantine-distributions/audits/) are included. A final integration pass checked the complete standalone source and all theorem dependencies. The publication edit adds author metadata without altering the mathematical body. The paper was rebuilt and checked for unresolved references and layout problems. A live GitHub review prompted math-fence formatting so Markdown preserves norm bars, set delimiters, and multiline formulas; all 401 imported display equations were compared with the original packages after this presentation change.

## Companion research

- **Newman:** both exact checkers reproduced their saved output apart from elapsed time. The duplicate extension note was consolidated with its previously missing checker and result file.
- **Quadratic bets:** the exact field certificate reproduced its saved JSON. A fresh 100,000-deck run selected no infeasible profile; its direct comparison through 1000 had discrepancy $1.734723475976807\times10^{-18}$. All 47 shared prefix records matched the retained 40-million run. A regenerated PNG was pixel-identical.
- **Raises:** both retained profiles were re-audited against every ordered deal; the two LP exports reproduced byte-for-byte. Both HiGHS smoke cases were rerun successfully. The public `make check` additionally checks the retained profiles using a separate standard-library rational implementation.
- **Dependent hands:** sparse and independently assembled dense LP values agreed on grids of sizes 80, 160, and 320. This checks the discretized formulation; it does not certify a continuum equilibrium.

The exact finite checks and analytic proofs have different roles. Numerical consistency checks do not establish an infinite theorem, and a floating-point infeasibility status is not an exact exclusion certificate.

## Further theory publication

The subsequent theory package was integrated after separate derivation and review passes. Its source/public hashes are in the [extension manifest](theory_extensions_manifest.json); the retained execution report is [theory_extensions_verification.json](theory_extensions_verification.json).

- **Three-player density:** checked the bounded-deviation step through the invertible Jacobian, the limiting parallelepiped, its width below one and injectivity modulo the integer lattice, the sign of the torus phase, the degree-eight elimination, and the countable-exceptional-set argument. All 19 original mathematical displays were preserved algebraically; the boxed theorem additionally states the definition of natural density. Exact irreducibility is certified modulo 11, 37, 11, and 151 for bets 1, 2, 3, and 4.
- **Newman leading constant:** checked the finite-cap-to-infinite-objective passage, global Lipschitz constant two, the bounded optimization remainder, the three-range Riemann-sum limit, and absolute integrability of the Fourier-series interchange. The leading constant is analytic; decimal evaluations are illustrations.
- **Metric growth:** checked admissibility of the adjacent-denominator upper estimate, the necessity argument at the excursion scale, the endpoint logarithmic criterion, the countable full-measure intersection, and the classical exact-level dimension attribution.
- **Logarithmic laws:** checked compact prefix tracking, Abel summation and removal of the exponential smoothing, the exact occupation-mixture criterion, and the continued-fraction block construction. The counterexample uses the same fixed poker cost on both periodic lattice limits; their distinct first-overlap thresholds prove distinct laws.
- **Negative FGM:** checked the boundary gain factorization, all three physical polynomial equations, the endpoint sign proof, the universal window, and the physical guard intervals. The exact elimination identity and the two degree-23 Sturm certificates were reproduced. A separate implementation using rational fractions and Euclidean polynomial remainders agreed with all 96 endpoint signs and all retained rational isolations.

The new `make check-theory` target reconstructs the algebraic certificates with pinned SymPy 1.14.0 and also runs the independent rational Sturm implementation. The existing `make check` remains standard-library-only and passed during integration. CI includes both exact targets and the existing numerical smoke check.

Publication formula checks preserved all 26 Newman displays. In the bounded-type logarithmic note, 41 of 42 original displays were unchanged modulo notation normalization; the opening definitions were split and supplemented, giving 43 public displays. The metric note preserved its 24 substantive growth/dimension displays and moved its duplicate logarithmic-law development to the dedicated note. Norm bars, set braces, and line spacing were checked after Markdown conversion. The exact-level Hausdorff citation was sharpened to the direct 2001 Beresnevich–Dickinson–Velani paper and Güting's original theorem.

The integration preserves the main manuscript, historical numerical records, and the original negative-FGM polynomial/certificate bytes. General negative-FGM uniqueness, unrestricted three-player pure-equilibrium classification, and a logarithmic law for typical unbounded-type bets remained open at that stage. The review passes are part of the research workflow and do not constitute external peer review or proof-assistant formalization.

## Effective algebraic-bet addition — 7 December 2026

The [effective algebraic-bet note](../research/diophantine-extensions/effective_algebraic_bets.md) adds a quantified forward version of the existing continued-fraction criterion and its algebraic application, conditional on the announced effective Roth proposition.

- Checked the exact `EffectiveRoth.lean` proposition against the supplied archive: degree and irreducibility hypotheses, coefficient-sum height, natural logarithm, `Nat.log 2`, discrete exponent $1/(m+1)$, all positive denominators, and absence of a coprimality assumption. Both source hashes are retained in the note and provenance record.
- Recorded the source's `sorry` and kept the algebraic effectivity claim conditional. No external proof verification or new proof of effective Roth is claimed.
- Derived the global Diophantine constant from the polynomial derivative bound on $[0,1]$ and the announced threshold. The finite denominator range needs no enumeration.
- Checked the rational transformation from the bet to $\alpha=b/(b+2)$, preservation of degree and irreducibility, and the coefficient-height bound.
- Quantified the existing feasible convergent-block construction, gave explicit $A_b$ and $N$, and included all small decks through the no-bet upper bound. This establishes effectivity beyond the qualitative big O criterion.
- Checked the exponent identity $\gamma_m=(2m+4)/(3m+5)=2/3+2/(9m+15)$, the accuracy-parameter choice, division by $n(n-1)$, and the value-error cutoff.
- Separated the unconditional quadratic endpoint from the higher-degree conclusion and retained the existing growth/distribution distinctions.

The addition changes companion mathematical documentation and status indices. The main manuscript, checkers, exact certificates, and retained numerical data are unchanged. The mathematical checks are analytic review within the research workflow, not a numerical proof or proof-assistant formalization.

## 8 December 2026 review

- Matched the supplied statement archive and its Lean member against both hashes in the [effective note](../research/diophantine-extensions/effective_algebraic_bets.md). The threshold, integer parameters and strict inequality agree. The file ends in `sorry`. No verification of Roth's announced estimate is claimed.
- Rechecked the finite-game cost and strip against Theorem 15 and Lemma 27 in the [source paper](https://zenodo.org/records/24840890). The [balanced transfer](../research/diophantine-extensions/balanced_algebraic_bounds.md) covers the small-deck range with a linear estimate and balances the two terms in the convergent bound. The integer checker verifies the two worked examples independently of the announced estimate.
- For the [logarithmic law](../research/diophantine-extensions/haar_logarithmic_law.md), checked both directions of localization, the moving phase for each fixed frequency, the zero measure of vertical dual resonances, the order of the open-set limits, the summation weights and the expanding direction of the flow. Only bounded continuous tests enter the transfer. The occupation limit must have full mass. The external genericity input is identified in section 4 of that note.
- Matched all nine public hashes in the [theory manifest](theory_extensions_manifest.json) at `a118847` before presentation edits. Reran the exact, symbolic and numerical targets, including both retained raise witnesses. The 40-million-deck square-root-of-two run reproduced the archived JSON byte for byte (SHA-256 `f543b14f2479ca363da0e72794edabce1dcf629c0c8dce8c4791d0ca80df4a31`). This is a floating-point reproduction.
- Repaired Markdown displays inside lists, inline delimiters, escaped spaces, set braces and multiline equations. Historical certificates and the manuscript are unchanged. The companion proofs are research notes, without independent peer review or formal verification.

## 9 December 2026, irrational bets in Kuhn poker

The [proof](../research/kuhn/irrational-loss.md) uses the equilibrium and regret decomposition in Kulhia and Kuikanmäki's [7 December paper](https://zenodo.org/records/24950569). Checked the two different responses on the two sides of the calling boundary, the single boundary-card payoff, strict-rank counts at the post-check thresholds, and the slope of the required high-bet count. The density argument takes the deck-size limit before the integer-spacing limit. The construction on convergent denominators accounts for both fractional post-check boundary actions.

The [finite checker](../research/kuhn/check_loss.py) derives payoffs from the game tree. It verifies the mismatch inequality on 19,683 pure plans for nine cards at bet 2 and 59,049 pure plans for ten cards at bet 3/2. It also checks the signed boundary formulas on fifteen block plans. The irrational-bet conclusion follows from the analytic argument. This entry records an internal mathematical review.

## 9 December 2026, Kuhn upper growth exponent and conjecture survey

For the [growth theorem](../research/kuhn/exact-growth.md), checked both directions of the integer-minimum comparison, including the high-loss case in the lower estimate. A minimizing high-bet count moves by at most order square root of the deck size. The slack in the action blocks is linear, and the exposed post-check ramp has linear height and width in the displacement. The determinant uses the Kuhn center $2(n-1)/((1+b)(2+b))$. The proof treats unbounded partial quotients, infinite irrationality exponent, and attainment at the critical power separately.

The [finite checker](../research/kuhn/check_loss.py) evaluates post-check regret from the game tree and compares it with the exact arithmetic sum on the ramp and the total pure-plan loss in 45 constructions. The large-deck and irrational-bet statements follow analytically.

For the [README survey](../README.md#conjecture-status-and-sources), compared Chapters 2 and 23 of the von Neumann source and §§2, 10 and 12 of the Kuhn source with the repository proofs, the original finite computations, continuous-model papers, and three-player Kuhn studies cited in each row. Conjectures 28 and 29 have separate entries. Each entry distinguishes the relevant player, bet restriction and equilibrium family. Open status records the scope of the sources checked.

## 9 December 2026, the two rational-bet Kuhn conjectures

The [proof](../research/kuhn/rational-periods.md) gives the prescribed moduli for the conjectures in [§10 of the source](https://zenodo.org/records/24950569). For Player 1, checked the exact opening balance, the three directions of the adjacent action swaps, the six integer run increments under a period shift and the cancellation of the post-check returns at both windows. For Player 2, checked the pivot payoff in the two-block reduction, endpoint localization with both mixed actions present, the three bulk slopes and their zero set. The argument covers all positive rational bets. It provides eventual formulas without claiming a sharp onset.

The [exact certificate](../research/kuhn/check_rational_periods.py) reproduces the 12 constants and six affine functions reported experimentally in Table 5. The finite searches are sufficient by the boundary and slope bounds in §4. As a separate check of the rearrangement, the program compares every rank before and after reduction for each betting set on 3–9 cards at six bets. The two entries in the conjecture register now link to project proofs awaiting independent mathematical review.

## 9 December 2026, least deck sizes for the Kuhn loss formulas

The [sharp-onset note](../research/kuhn/sharp-onsets.md) and [bet-two checker](../research/kuhn/check_sharp_onsets.py) cover all 18 classes from their first legal decks. Checked both best replies for the mixed certificates on 3–6 cards, the parity obstruction, the two exceptional zero-loss searches on 9 and 21 cards, and the three substitutions for each four-block polynomial. For Player 2, checked the three-piece rank formula against direct action payoffs on six rational bets, the width of the finite competing box, separation of the two ramps under all shifts, and the intercept and slope inequalities.

The [general second-player algorithm](../research/kuhn/second_onsets.py) reproduces the source's unit-bet exception and finds all exceptions at bets 1/2 and 3. Independently compared its pure scores with the [authors' integer dynamic program](https://github.com/jaakkokulhia/game-theory-pack/blob/9f577b8de9906895cd86e60296ff2b3e1ee268e2/kuhn/kuhn_worth_bets.py) at all eight half-bet exceptions and at 53, at all four bet-three exceptions and at 43, and for both players at bet two on decks 3, 9, 14, 21 and 24. All scores agreed. The arbitrary-rational first-player result is a terminating enumeration proved in the note. The implemented first-player onset certificate covers bet two.


## 9 December 2026, pass through the remaining conjecture register

- **Kuhn and von Neumann cutoffs.** For Kuhn mixed values, verified the three-card best replies directly, the all-check big-bet equilibrium, and the two symbolic best-reply bounds over the continuum of bets between 1 and 2. The rational von Neumann cutoff uses the source strip reduction and the open winning interval between two adjacent balanced centers. Its checker compares twelve integer cases and five rational cases with independent finite evaluations. [Kuhn proof](../research/kuhn/small-deck-values.md) · [Von Neumann proof](../research/finite-cutoffs/von-neumann-rational-cutoff.md)
- **Newman.** Checked the exact call balance for each bet size, endpoint tie choices and integral period shifts. At cap two the ten classes hold on all decks. The new remainder uses the finite integral comparison and a second-derivative exponential sum estimate. [First-player criterion](../research/newman/newman_pure_player1_notes.md) · [Asymptotic remainder](../research/newman/newman_remainder.md)
- **Dependent hands.** The all-bet FGM certificate projects both Jacobian degeneracies and stationary points of the critical parameter; independent exact Sturm counts cover the parameter interval, and dyadic interval tests exclude the physical degeneracies on all 19 slabs. The random-share proof evaluates both best responses and integrates the gain. The reverse-TP2 criterion uses threshold optimality and measurable tie selections. The polynomial benchmark includes exact continuum bounds, monotone-strategy exclusion, a certified root with best-response signs, and an analytic uniqueness argument for arbitrary measurable strategies. [Proofs and checkers](../research/dependent-hands/README.md)
- **Limit laws.** Checked the two relevant ratios in a convergent excursion, including a phase that travels less than one full turn, the time cost of the transition strip and the separate transfer of finite lattice mass. The Kuhn examples use the established uniform comparison on compact bet intervals. The quadratic moment certificate bounds the actual limiting mean and the new phase CDF construction accounts for multiple overlaps. [Cusp proof](../research/diophantine-extensions/cusp_loss.md) · [Quadratic moment](../research/quadratic-bets/sqrt2-moment-and-cdf.md)
- **Additional finite games.** The equal-caller density proof retains the constant-order sign test on components lying in limiting faces. An interval certificate separates the actual two-slice density at one algebraic bet from the ambient determinant. Ordered unequal callers require a rational bet and add zero density at independent thresholds. Repeated ranks require the correction for the omitted identical card, and the several-bet reduction checks each last-fold/first-call rank even on ties. The simultaneous-bid reconstruction enforces both rankwise optimality and the total-frequency equations. [Three-player density](../research/three-player/all-bet-density.md) · [Finite extensions](../research/finite-extensions/README.md)
- **Raises.** The retained rational profiles certify both bounds on the unrestricted mixed value at every deck from 2 to 140. Rankwise supports and a finite integer count recurrence independently decide pure feasibility for both players. The 62 positive and 77 negative deck results cover one stake pair. The 13-card note gives a separate direct proof excluding all pure defenses. [Batch certificates](../research/raises/README.md) · [13-card example](../research/raises/mixed-value-13.md)

These entries record internal checks of the new research drafts. The [register](../README.md#conjecture-status-and-sources) and [open problems](open-problems.md) retain the unproved generalizations.

## 9 December 2026, four-paper source register and the two-chip proof

The [finite-game index](finite-game-problems.md) maps all 28 questions in Chapter 2 of the von Neumann paper to their stated origins and theorem numbers, then matches Chapters 23 and the Kuhn follow-ups to the project's existing proofs. The companion registers preserve the tie rules, strategy restrictions and numerical ranges used in the [war of attrition](finite-war-of-attrition.md) and [auction](discrete-auctions.md) papers. The historical discrete-time priority in W3 remains unresolved. The two-bidder result in A7 records the earlier paper's undominated-strategy convention.

For two-chip Kuhn poker, the [direct period shift and parity proof](../research/kuhn/sharp-onsets.md) simplifies the previous all-deck certificate. The pure witness and mixed value have identical increments on adding twelve ranks. The two boundary indifference equations exclude a pure optimum on the entire residue 9 class. An independent terminal-payoff calculation checked the witness through 72 cards, unrestricted pure optimization through 21, and direct enumeration through nine. The prior [exact checker](../research/kuhn/check_sharp_onsets.py) retains its checks of the two smallest exceptional-class decks.

The [private-value enumeration](../research/attrition/check_concessions.py) reproduces the random-tie, equal-grid ordered counts in Remark 15 for the largest four published grids and extends the calculation to 7 and 8. Its monotonicity restriction applies to the candidate equilibrium profiles. Best replies are tested against the full bid set.

## 9 December 2026, irrational-bet Kuhn manuscript

The six-page standalone paper derives the density and growth results from the two-sided loss comparison. The [review](../papers/irrational-bet-kuhn/audits/submission-review.md) traces the finite-game inputs to Kulhia and Kuikanmäki, checks the bounds at both post-check boundaries and verifies the convergent-denominator argument. The exact eight-card example gives summed loss $127\sqrt2-178$ at bet $\sqrt2$. The [checker](../papers/irrational-bet-kuhn/audits/check_eight_cards.py) enumerates all 6,561 pure strategies. Hexagon's private build matched the reviewed local PDF in text and rendered pixels on all six pages, and its source checks reported no warnings. The archive and the committed TeX matched the uploaded hashes. The submission receipt assigned version [2612.01000v1](https://hexagonmath.org/2612.01000v1).

## 13 December 2026, all-deck Kuhn drafts

The [value draft](../papers/kuhn-all-bets/kuhn-cutoff.pdf) and [companion draft](../papers/kuhn-all-bets/kuhn-extensions.pdf) use mutually optimal strategies and exact inequalities for the real-parameter arguments. The checks below cover finite samples. They are not independent peer review or proof-assistant verification.

- The [value checker](../research/kuhn/kuhn.py) cleared denominators and evaluated both best-response bounds in 31,096 games across 596 rational bets. It compared the last exceptions with the cutoff, including exact interval endpoints and nearby bets.
- The [structure checker](../research/kuhn/kuhn_structure.py) verified strict supports, dimensions by exact matrix rank, and values in 3,556 games. It checked 97,957 residues across 63 complete periods and compared the existence tests with exhaustive deterministic searches in 65 games on three through seven ranks.
- The [menu checker](../research/kuhn/kuhn_menu.py) checked both best replies for 8,464 pairs of independent three-card menus, allowing calls to depend on bet size. It compared the larger-opening shortcut with all ranks in 1,065 cases and verified the two-size example with value $7/180$ per hand.
- Separately, 805 numerical minimax LPs agreed with the predicted effect of adding openings at absolute tolerance $10^{-7}$. Of these, 618 gave strict improvement. This comparison is floating-point evidence only.

[Reproduction commands](reproduction.md#all-deck-kuhn-drafts)

## 13 December 2026, independent Kuhn menus

The [draft](../papers/kuhn-all-bets/kuhn-independent-menus.pdf) treats distinct ranks dealt without replacement, independent positive betting menus and no raises. The [rational solver](../research/kuhn/kuhn_any_menus.py) checks every returned pair of strategies by summing the original deal payoffs. Both players can respond to each observed size separately. The upper and lower guarantees must agree exactly with the reported value.

- The [test suite](../research/kuhn/check_any_menus.py) covered all 1,280 ordered pairs of subsets of $\{1/4,1,2,5\}$ on decks of two through six cards, including empty menus, and 120 seeded rational games. The optional SciPy comparison agreed within $10^{-8}$ per deal in all 1,400 games.
- The [earlier planar solver](../research/kuhn/kuhn_menu.py) gave the same exact value on 1,681 three-card menu pairs.
- The eight-card game gave $-427949/9720480$ per hand. The checker verified positive reach for each of the nine choices in the computed equilibrium and independently solved each deletion game to check every loss in the table on page 6.

The finite checks support the implementation. The support bounds, asymptotic constructions and infinite-menu results depend on the analytic arguments and await independent review. [Reproduction commands](reproduction.md#all-deck-kuhn-drafts)
