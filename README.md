# Finite poker games

Research by **Christopher D. Long** on von Neumann, Kuhn, and Newman poker with finite decks, including the cost of deterministic play, Diophantine approximation, dependent hands, and games with raises.

The starting point is Jaakko Kulhia and Jari Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (4 December 2026), [Zenodo record 24840890](https://zenodo.org/records/24840890). Source theorems are attributed separately from the deductions developed here. The repository contains analytic proofs, exact finite certificates, numerical illustrations, and explicitly identified open questions.

## Start here

- **Main paper:** [Diophantine growth and empirical distributions of pure-strategy loss in finite poker](papers/diophantine-distributions/poker_diophantine_distribution.pdf) · [standalone LaTeX](papers/diophantine-distributions/poker_diophantine_distribution.tex).
- **All results and their status:** [results catalogue](docs/results.md).
- **Reproduction:** [build and verification commands](docs/reproduction.md).
- [Conjecture status and sources](#conjecture-status-and-sources) tracks prior answers, project proofs, partial results, and open problems.
- **Remaining questions:** [open problems](docs/open-problems.md).
- **Attribution and history:** [sources and provenance](docs/provenance.md).

## Conjecture status and sources

**Literature checked 9 December 2026.** This register covers one-card Kuhn, von Neumann, and Newman poker and their mathematical extensions with dependence, several bets, raises, or additional players. Each entry gives the rules under which its answer holds. “Project proof” means an argument in a linked research draft awaiting independent mathematical review. For open entries, we found no general resolution in the primary literature checked. Kulhia and Kuikanmäki's two problem lists supply the numbering below. [Von Neumann questions, Chapters 2 and 23][vn-source] · [Kuhn questions, §§2, 10 and 12][kuhn-source] · [Authors' verification repository][kk-code]

### Questions previously resolved by others

| Question | Answer and attribution |
| --- | --- |
| In fixed-bet von Neumann poker, which deck sizes admit a pure equilibrium? What is the value of randomization? | Krityakierne, Thanatipanonda and Zeilberger asked about pure equilibria and computed small decks. Kulhia and Kuikanmäki classified joint and separate pure optimality on distinct ranks, gave the value for every deck and bet, and proved that Player 1's total loss is bounded exactly at rational bets. Player 2's total loss is bounded at every bet. [Original finite study][ktz] · [Theorems 2–16][vn-source] |
| What survives of the unit-bet Kuhn solution as the deck grows? | Kuhn solved three cards. Following Ganzfried's finite-deck computations, Kulhia and Kuikanmäki obtained exact values and pure losses for every deck size at bet one. A pure equilibrium exists exactly at $n\equiv1,13\pmod{18}$ for $n\ge3$. For other fixed bets they obtain the equilibrium and value above explicit deck-size bounds. [Kuhn's paper][kuhn-classic] · [Ganzfried, §6.2][ganzfried] · [Theorems 2 and 6–12][kuhn-source] |
| Does allowing every positive integer opening bet recover Newman's continuous-bet value $1/7$ as the deck grows? | **Disproved.** The finite computations suggested this limit. With ante one, the integer-bet limit is $(4\pi^2-39)/(4\pi^2-36)$. Newman's $1/7$ allows arbitrary positive real bets. For integer caps $b\ge2$, the joint pure-equilibrium deck sizes are also classified. [Newman's model][newman-original] · [Finite computations][ktz] · [Theorems 46–49][vn-source] |
| Can the continuous one-raise solution extend to an arbitrary prescribed sequence of raise sizes? | Ferguson, Ferguson and Gawargy treated one raise. Kulhia and Kuikanmäki give an equilibrium for any finite sequence in this continuous alternating-bid model and characterize all optimal strategies. Finite-deck completeness is tracked below. [Continuous poker models][fgfg] · [Theorems 58–61][vn-source] |
| Can correlated hands force randomization? | For the Farlie–Gumbel–Morgenstern (FGM) family, Kulhia and Kuikanmäki solve both signs of dependence. Positive dependence requires both players to mix on a middle interval. Negative dependence admits a pure equilibrium. [Ferguson and Ferguson, §5.4][ff] · [Theorems 40–41][vn-source] |
| Is the proposed continuous three-player von Neumann threshold profile an equilibrium? | The answer is yes for every positive bet in the Krityakierne–Thanatipanonda–Zeilberger model. Kulhia and Kuikanmäki also give an explicit equilibrium test for that form on distinct finite cards. The density question concerns those finite decks. [Original model][ktz] · [Theorems 77–78][vn-source] |

### Questions resolved in our research drafts

| Question | Project proof and scope |
| --- | --- |
| How large can irrational-bet losses get in von Neumann poker? Do normalized losses have an ordinary limiting distribution? | The upper growth exponent is $2(\mu(b)-1)/(2\mu(b)-1)$, interpreted as one for Liouville bets. The ordinary empirical laws of $W_1(n)/n^{2/3}$ converge exactly at rational bets. For almost every bet, logarithmic weighting gives a limit. [Source question, §23.1][vn-source] · [Growth and ordinary laws][vn-proof] · [Logarithmic law](research/diophantine-extensions/haar_logarithmic_law.md) |
| Is $W_1(n)$ unbounded for every irrational bet in Kuhn poker, and at what upper exponent? | Yes. Every fixed sublevel set has deck-size density zero, with a bounded subsequence along convergents. The upper exponent is the same function of $\mu(b)$ as in von Neumann poker. The proof supplies a pure plan that controls the extra post-check decision. [Source question, §12][kuhn-source] · [Unboundedness](research/kuhn/irrational-loss.md) · [Exact exponent](research/kuhn/exact-growth.md) |
| **Kuhn Conjecture 28.** For rational $b$, is the first player’s total pure loss eventually periodic with modulus $L(b)$? | **Yes for every positive rational bet.** Bounded regret leaves finitely many possible boundary actions and counts on each residue class. The minimum of their fixed costs gives the period. At bet two all 12 constants hold from their first legal decks. The least common cutoff is **3**. A finite procedure determines the sharp onset for any input rational bet. [Original conjecture and computations][kuhn-source] · [Period theorem](research/kuhn/rational-periods.md) · [Sharp onsets](research/kuhn/sharp-onsets.md) |
| **Kuhn Conjecture 29.** Is the second player’s total pure loss eventually affine on each class modulo $D_2(b)$? | **Yes for every positive rational bet.** The class of 1 eventually has zero loss. Every other class has strictly positive slope. All six bet-two lines hold from their first legal decks. The exact algorithm gives least common cutoffs **39, 9, 3, 24** for bets **1/2, 1, 2, 3**, respectively. [Original conjecture and computations][kuhn-source] · [Period theorem](research/kuhn/rational-periods.md) · [Sharp onsets](research/kuhn/sharp-onsets.md) |
| What is the periodic finite-deck correction in Newman poker, and when does increasing the integer cap cease to help? | A four-candidate formula gives the value. For integer caps $b\ge2$, the correction is nonpositive, has exactly the two zero classes $0,1$, and is invariant under $n\mapsto1-n$. The least sufficient cap is determined exactly. The unlimited-cap correction has an explicit leading constant at order $n^{-3/2}$. [Source questions, §23.4][vn-source] · [Correction and saturation](research/newman/newman_extension_notes.md) · [Leading constant](research/newman/newman_leading_constant.md) |
| When can Player 2 alone play optimally without mixing in finite Newman poker? | Complete classification for every integer cap $b\ge2$, including exceptional small decks. The classification for Player 1 is a separate problem. [Source question, §23.4][vn-source] · [Player 2 proof](research/newman/newman_pure_player2_notes.md) |
| In the positive-FGM equilibrium, does the sign observed in the source's numerical table hold at every bet? | Yes. The parameter $\mu$ of source Theorem 41 is strictly negative for every positive dependence parameter and positive bet. This $\mu$ is an equilibrium parameter, distinct from the irrationality exponent above. [Source question, §23.3][vn-source] · [Sign proof](research/dependent-hands/fgm_positive_sign_proof.md) |

### Partial resolutions and their limits

| Question | Established | What remains |
| --- | --- | --- |
| Finite Newman poker, Player 1's separate pure optimality | At cap two the source reports ten candidate residue classes modulo 41 over $41\le n\le90$. The joint-equilibrium and separate Player 2 classifications are proved. | Prove or refute the eventual cap-two pattern, account for small decks and classify arbitrary caps. [Source, §23.4][vn-source] · [Residues and exact scope](docs/open-problems.md) |
| Under negative FGM dependence, is there exactly one transition at which the lowest hands stop betting? | Our proof gives existence and bounds at every positive bet and proves uniqueness at bets 1 and 2 by exact certificates. | Uniqueness at all positive bets. [Source, §23.3][vn-source] · [Transition proof](research/dependent-hands/negative_fgm_transition.md) |
| Which finite three-player von Neumann decks admit pure equilibria? | For the equal-caller-threshold family our draft proves a density formula at bets 1–4 and outside a countable exceptional set. | Determine the exceptional cases and which additional decks admit other equilibrium forms. [Source, §23.5][vn-source] · [Density theorem](research/three-player/three_player_density.md) |
| With a finite deck and raises, does existence of any pure equilibrium imply existence of one in the continuous threshold order? | Source Theorems 62 and 75 test that order. Our one-raise work supplies two partial reductions and exact unrestricted witnesses, including a 31-card example. | Prove completeness or give a deck admitting a pure equilibrium but none in that order. The unrestricted value at other deck sizes is also open in general. [Source, §§23.2 and 23.5][vn-source] · [Witnesses and evidence](research/raises/README.md) |
| With repeated ranks or arbitrary sets of opening bets, which decks admit pure optimal play? | Source Theorems 33–35 cover mixed values and suited-deck equilibrium criteria in the stated $b\ge1$ case. Theorem 44 gives sufficient deck sizes for general bet sets. | For suited decks classify the extra equilibria at $b\lt 1$, their periodicity, and each player's separate pure loss. For general bet sets characterize further deck sizes and losses. [Source, §23.2][vn-source] |
| Does three-player Kuhn poker have a general analytic solution as the deck and bet vary? | Szafron, Gibson and Sturtevant prove a family of equilibria in the four-card game. Billingham computes larger-deck solution branches numerically. Ganzfried tests approximation algorithms on generalized games. | An all-deck analytic classification and corresponding deterministic-play results for the multiplayer extension. [Four-card proof][sgs] · [Numerical continuation][billingham] · [Approximation study][ped] · [Kuhn §12][kuhn-source] |
| Are the deck-size cutoffs in the two-player formulas sharp? | The Kuhn preprint gives sufficient bounds for its equilibrium and optimal-strategy formulas. Its unit-bet case covers every deck. The von Neumann rational-bet loss formula also holds beyond a known bound. | Give the least cutoffs and classify the exceptional small decks in the respective models. [Kuhn §12][kuhn-source] · [Von Neumann §23.1][vn-source] |

### Open questions with no general answer located

| Question | Starting point |
| --- | --- |
| **Kuhn loss distributions** (project question). Which ordinary and logarithmically weighted laws arise for $W_1(n)/n^{2/3}$ at irrational bets? | The new theorem gives comparisons by multiplicative constants. A limiting distribution would require finer control of the Kuhn loss. [Kuhn growth proof](research/kuhn/exact-growth.md) · [Von Neumann distribution theorem][vn-proof] |
| **Dependent hands outside FGM.** Which joint laws admit optimal pure strategies for both players? What is the equilibrium for two shares of a uniform random division into $N\ge4$ parts below the zero-value threshold? | Ferguson and Ferguson formulate the dependence problem. The later preprint solves particular families and gives the zero-value threshold for the share model. [Original dependence question][ff] · [Proposition 38 and §23.3][vn-source] |
| **Several bids and raises together.** Can one give all good simultaneous-bid strategies with at least three bids for every discrete hand count? Can one solve arbitrary opening and raise menus when all three features of the classical model are present? | Transfer from continuous cut points works on special divisible hand counts. One combined game is solved on multiples of 10,988. The general catalogues remain open. [Chapter 19 and §23.5][vn-source] |
| **Sharper asymptotics** (project questions). What is the next term after the unlimited integer-bet Newman correction? For exceptional von Neumann bets, when do logarithmically weighted losses stay tight as their associated lattices escape? | The leading Newman term and the probability-limit transfer for von Neumann poker give the respective starting formulas. [Newman asymptotic](research/newman/newman_leading_constant.md) · [Logarithmic transfer](research/diophantine-extensions/haar_logarithmic_law.md) |

[vn-source]: https://zenodo.org/records/24840890
[kuhn-source]: https://zenodo.org/records/24950569
[ktz]: https://arxiv.org/abs/2407.16155
[kk-code]: https://github.com/jaakkokulhia/game-theory-pack
[kuhn-classic]: https://sites.math.rutgers.edu/~zeilberg/akherim/PokerPapers/Kuhn1951.pdf
[ganzfried]: https://arxiv.org/abs/2104.14744v5
[newman-original]: https://sites.math.rutgers.edu/~zeilberg/akherim/PokerPapers/newman59.pdf
[ff]: https://www.math.ucla.edu/~tom/papers/poker1.pdf
[fgfg]: https://www.math.ucla.edu/~tom/papers/poker2.pdf
[sgs]: https://poker.cs.ualberta.ca/publications/AAMAS13-3pkuhn.pdf
[billingham]: https://arxiv.org/abs/1802.04670
[ped]: https://arxiv.org/abs/2606.29169
[vn-proof]: papers/diophantine-distributions/poker_diophantine_distribution.tex

## Rational bets in Kuhn poker

The [rational-bet theorem](research/kuhn/rational-periods.md) proves the two eventual loss formulas proposed by Kulhia and Kuikanmäki. At bet two the first player’s loss is periodic modulo 12 and the second player’s loss is affine on each of six residue classes. All 18 expressions hold on every legal deck. The least onsets are computable for each positive rational bet. The second-player program prints the formula and every exception in each class. [Sharp onsets and proofs](research/kuhn/sharp-onsets.md) · [Bet-two certificates](research/kuhn/check_sharp_onsets.py) · [Rational-bet calculator](research/kuhn/second_onsets.py)

## Irrational bets in Kuhn poker

In Kuhn poker, the second player can bet after an opening check. For every irrational fixed bet, the first player’s loss from playing a pure strategy, summed over the ordered deals, exceeds every fixed threshold on a set of deck sizes of density one. It returns to a bounded range infinitely often. The proof bounds the cost of mismatching bluffs and value bets even when the first player optimizes every decision after a check. [Proof and bounded-subsequence construction](research/kuhn/irrational-loss.md) · [Kuhn source and open question](https://zenodo.org/records/24950569)

The exact upper growth exponent in this game is $2(\mu(b)-1)/(2\mu(b)-1)$, with value one at infinite irrationality exponent. The loss remains sublinear even in that case. [Kuhn growth theorem](research/kuhn/exact-growth.md)

## Distribution and exact growth in von Neumann poker

Fix a positive real bet $b$. In the distinct-card game without raises, let $V(n)$ be the mixed-strategy value and $V_1(n)$ the first player's best guaranteed value when that player must use a pure strategy. Define

```math
W_1(n)=n(n-1)(V(n)-V_1(n)),\qquad
Y_n=\frac{W_1(n)}{n^{2/3}},\qquad
P_N=\frac1{N-1}\sum_{n=2}^{N}\delta_{Y_n}.
```

**Ordinary empirical distributions converge exactly for rational bets:**

```math
P_N\Longrightarrow\text{a probability law on }[0,\infty)
\quad\Longleftrightarrow\quad b\in\mathbb{Q}.
```

The rational limit is $\delta_0$. For bounded-type irrational bets, the laws have a common compact support and distinct subsequential limits, all described by an explicit lattice formula. For unbounded type, entire prefix laws escape every bounded interval along suitable continued-fraction scales.

**For every irrational bet,** $W_1(n)=o(n)$ and

```math
\limsup_{n\to\infty}\frac{\log(1+W_1(n))}{\log n}
=\frac{2(\mu(b)-1)}{2\mu(b)-1},
\qquad
\liminf_{n\to\infty}\frac{\log(1+W_1(n))}{\log n}=0,
```

where $\mu(b)$ is the irrationality exponent and the fraction is interpreted as $1$ when $\mu(b)=\infty$.

Put $\alpha=b/(b+2)$ and let $q_k$ be its convergent denominators. For $2/3\le\gamma<1$, with $a=\gamma/[2(1-\gamma)]$,

```math
W_1(n)=O(n^\gamma)
\iff q_{k+1}=O(q_k^a)
\iff \inf_{q\ge1}q^a\|q\alpha\|>0.
```

In particular, the bound $O(n^{2/3})$ holds exactly for bounded partial quotients. No irrational bet admits a smaller uniform power. The main paper also proves a quantitative escape estimate and an exact common $z^{3/2}$ lower tail for bounded-type bets.

### Effective algebraic bets

The [effective algebraic-bet theorem](research/diophantine-extensions/effective_algebraic_bets.md) makes the forward continued-fraction criterion explicit. Assuming the announced effective Roth statement, every positive algebraic irrational bet has computable constants $C_{b,m}$, for integers $m\ge0$, such that

```math
W_1(n)\le C_{b,m}n^{(2m+4)/(3m+5)},\qquad
V(n)-V_1(n)\le2C_{b,m}n^{-(4m+6)/(3m+5)}
\quad(n\ge2).
```

Thus $W_1(n)=O_{b,\varepsilon}(n^{2/3+\varepsilon})$ has effective constants and value-error cutoffs for every $\varepsilon>0$. The note gives the announced threshold, a global Diophantine constant, and all-deck poker constants. The supplied Roth file is statement-only (`sorry`); the general algebraic application is conditional on that external input. Quadratic bets already have an unconditional effective endpoint $O(n^{2/3})$ from an elementary polynomial estimate. The endpoint for higher degree does not follow from this addition.

The [unconditional degree bound](research/diophantine-extensions/balanced_algebraic_bounds.md) gives explicit constants for the exponent $2(d-1)/(2d-1)$ in degree $d\ge2$. It includes two exactly checked value-error cutoffs.

## Further theory

The [Diophantine extensions](research/diophantine-extensions/README.md) sharpen this picture. For every irrational bet and every $\eta\ge0$,

```math
W_1(n)=O\!\left(n^{2/3}(\log n)^\eta\right)
\iff q_{k+1}=O\!\left(q_k(\log q_k)^{3\eta/2}\right).
```

For almost every positive bet, this bound holds exactly when $\eta>2/3$; the endpoint bound fails. The exact Hausdorff dimension of the bet set with power growth exponent $\gamma\in[2/3,1)$ is $4(1-\gamma)/(2-\gamma)$.

For **almost every positive bet**, the [logarithmically weighted distribution](research/diophantine-extensions/haar_logarithmic_law.md) of the normalized loss converges. Its limit is obtained by drawing a Haar-random unimodular lattice, translating it uniformly modulo that lattice, and minimizing the bet's cost. The proof also covers subsequences with any probability limit of the lattice occupation measures.

Logarithmic averaging has a complete occupation-measure criterion for bounded-type bets. An explicit continued fraction with alternating, rapidly lengthening blocks of 1s and 2s proves that bounded partial quotients alone do not guarantee a logarithmic distribution.

Further results include an [exact three-player threshold-equilibrium density](research/three-player/README.md), the [leading Newman correction](research/newman/newman_leading_constant.md)

```math
V_\infty-V(n,\infty)
\sim\frac{(\sqrt2-1)\zeta(3/2)}{\pi}
\sqrt{\frac3{4\pi^2-36}}\,n^{-3/2},
```

and [negative-FGM transition theorems](research/dependent-hands/negative_fgm_transition.md): a transition exists for every positive bet, and exact algebraic certificates prove uniqueness for bets 1 and 2. Uniqueness for every bet remains open.

## Other results and research

| Topic | Contents | Status |
|---|---|---|
| [Diophantine extensions](research/diophantine-extensions/README.md) | Sharp logarithmic growth, almost-everywhere endpoint behavior, Hausdorff spectrum, Haar logarithmic law, and a bounded-type counterexample | Analytic proofs, including the almost-everywhere logarithmic law |
| [Effective algebraic bets](research/diophantine-extensions/effective_algebraic_bets.md) | Explicit Diophantine-to-poker constants, algebraic-bet power bounds, and finite-deck value-error cutoffs | Transfer proved; general algebraic effectivity assumes the announced effective Roth statement; quadratic endpoint unconditional |
| [Quadratic bets](research/quadratic-bets/README.md) | Periodic phase laws, logarithmic distribution, exact common-tail endpoint, an exact $\sqrt2$ overlap certificate, and a preserved 40-million-deck numerical illustration | Proof notes and exact certificate; floating-point illustration separately identified |
| [Finite Newman poker](research/newman/README.md) | Four-candidate exact value, correction sign/zeros/reflection, exact saturation, the explicit $n^{-3/2}$ leading constant, and complete pure-optimal Player 2 classification for integer caps $b\ge2$ | Analytic proofs and reproducible exact arithmetic checks |
| [Three-player poker](research/three-player/README.md) | Natural density of the equal-caller-threshold family for bets 1–4 and all positive bets outside a countable exceptional set | Analytic proof and exact degree-eight irreducibility certificates; unrestricted pure equilibrium forms remain open |
| [Dependent hands](research/dependent-hands/README.md) | Positive-FGM sign, negative-FGM transition existence and window, unique transitions for bets 1 and 2, polynomial copulas and sparse LP | FGM proofs and exact resultant/Sturm certificates; general transition uniqueness and richer continuum phases remain open |
| [Raises](research/raises/README.md) | Unrestricted pure-equilibrium MILP, exact positive-witness verification, two canonicalization lemmas, portable models, and retained experiments | Finite positive certificates; no general pure-existence classification |
| [Research history](research/history/README.md) | Earlier distribution proof and research overviews | Historical snapshots with supersession notices |

## Quick verification

Python 3.10 or newer, with its standard library, runs the core exact certificates:

```bash
make check
```

The three-player and negative-FGM algebraic certificates additionally use the pinned SymPy dependency:

```bash
python3 -m pip install -r requirements-theory.txt
make check-theory
```

To compile the paper with Tectonic:

```bash
make paper
```

NumPy and SciPy are required only for the optimization tools; Matplotlib is used for the figure. Gurobi is an optional licensed backend. See [reproduction](docs/reproduction.md) for numerical smoke checks, solver commands, and evidence limits.

## Proof and evidence policy

The distribution, growth, logarithmic-law, and Newman leading-constant results are analytic. Exact certificates support the three-player algebraic independence and the two negative-FGM uniqueness cases. The other Newman notes provide proofs with exact arithmetic checks, and the quadratic example has an exact field-arithmetic certificate. A finite numerical sweep is supporting evidence; floating-point solver infeasibility is not an exact impossibility certificate. Historical pilot aggregates are labeled when raw profiles were not retained.

These are research manuscripts with recorded audits, not proof-assistant formalizations or a claim of publication priority throughout the literature. The independent source paper is referenced rather than redistributed. Original material in this repository is released under the [MIT license](LICENSE).
