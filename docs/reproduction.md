# Reproduction

Run commands from the repository root unless a note explicitly says otherwise. Temporary output goes under `build/` and is ignored by Git. Preserved historical JSON is not overwritten.

## Exact certificates: standard library only

Requirements: Python 3.10 or newer and GNU Make.

```bash
make check
```

This runs three supplied exact checkers and compares their JSON with the retained results, excluding elapsed time and informational decimal renderings:

| Checker | Scope |
|---|---|
| Newman extensions | 880 objective identities, 390 exact values, 275 arithmetic cases, 48 saturation-boundary cases |
| Pure Player 2 | 25 finite-reduction levels, 165 rounding-witness comparisons, 401 independent objective/threshold comparisons, 44 canonical strategies |
| Quadratic overlap | Exact field inequalities in $\mathbb{Q}(\sqrt2)$, two distinct local CDFs at $47/100$, and common-tail constants |

The same command independently verifies both retained raise witnesses by evaluating every ordered deal and every per-hand plan with `fractions.Fraction`. This part does not use the MILP or a solver. A report is written to `build/exact_verification.json`.

These checks support the analytic proofs and finite reductions. They are not a proof-assistant formalization or a replacement for the infinite arguments.

The standard-library target also runs [the algebraic cutoff checker](../scripts/check_algebraic_bounds.py). For the square and cube roots of two it verifies the transformed polynomials, rounded constants and smallest integers satisfying the [sufficient value-error inequalities](../research/diophantine-extensions/balanced_algebraic_bounds.md).

The [Kuhn checker](../research/kuhn/check_loss.py) also runs under `make check`. It reconstructs terminal payoffs on each ordered deal, exhausts all 78,732 pure first-player plans at the two pairs $(n,b)=(9,2),(10,3/2)$, and checks the finite mismatch inequality. Forty-five block plans across five decks exercise the boundary formulas in the pure-strategy construction, the exact sum on the post-check ramp, its quadratic upper bound, and the residual opening-bet regret. All these checks use rational arithmetic.

The [rational-bet checker](../research/kuhn/check_rational_periods.py) runs as part of `make check`. It enumerates the finite bet-two first-player boundary patterns, evaluates the second-player slope and intercept candidates, and prints the coefficients in residue order. It also compares the two-block reduction rank by rank with all 6,096 betting sets in its six small-deck bet suites. The infinite-deck-size conclusions use the [analytic reduction](../research/kuhn/rational-periods.md).

The [sharp-onset checker](../research/kuhn/check_sharp_onsets.py) verifies the first legal deck in each bet-two class, including mixed-value certificates for 3–6 cards and all finite-to-infinite polynomial checks. To print the second-player formula, first deck and full exception list for each residue at another rational bet, run the following command with the desired positive fraction. Its time and memory use depend on the bet.

```bash
python3 research/kuhn/second_onsets.py 1/2
```

The standard-library target also checks the rational von Neumann cutoff, the Newman first-player criterion, the quadratic moment bound, the 139 raised-game certificates, the finite-menu and suited-deck examples, the exceptional three-player density, the rational copula profile, and the unique continuum equilibrium in the polynomial benchmark. To query specific bets or decks use, for example,

```bash
python3 research/finite-cutoffs/von_neumann_cutoff.py 7/5
python3 research/newman/newman_pure_player1.py --cap 2 --deck 40
python3 research/three-player/check_exceptional_density.py
```

The [war-of-attrition enumeration](../research/attrition/check_concessions.py) also runs under `make check`. It enumerates ordered pairs of nondecreasing pure bid schedules with the value and bid grids both equal to $\{0,\ldots,x\}$ and random allocation at ties. It reproduces the published counts for $3\le x\le6$ and extends them to $x=7,8$. Every unilateral bid is available when testing a best reply.

## Exact symbolic theory certificates

Install SymPy 1.14.0 from the pinned requirements. The all-bet negative-FGM resultant certificate also requires the PARI/GP executable `gp` (Debian/Ubuntu package `pari-gp`).

```bash
python3 -m pip install -r requirements-theory.txt
make check-theory
```

The first two checkers write `build/theory_verification.json`. The target also runs the all-bet resultant certificate and the real-interval Kuhn checker.

| Checker | Scope |
|---|---|
| Three-player density | The threshold-elimination identity; four degree-eight finite-field irreducibility certificates for bets 1–4; four rank-four coefficient checks excluding rational relations |
| Negative-FGM transitions | Full resultant reconstruction and factorization; two degree-23 specialized polynomials; physical guard intervals; Sturm root counts; rational root enclosures |

The negative-FGM checker also computes the two Sturm sequences with a separate standard-library rational-polynomial implementation and compares all 96 endpoint signs with the symbolic implementation. Informational decimal fields are excluded from proof inputs. The two earlier programs use explicit verification conditions that remain active under Python's `-O` option. Run the full suite with normal Python settings because several new finite certificates use assertions.

For individual checks run the corresponding program.

```bash
python3 research/three-player/verify_three_player_density.py
python3 research/dependent-hands/verify_fgm_b1_b2.py
python3 research/dependent-hands/verify_fgm_all_bets.py
python3 research/kuhn/check_value_interval.py
```

The geometric density argument, physical transition existence, Newman leading-constant asymptotic, metric consequences, and logarithmic-law proofs are analytic arguments in their respective notes. Exact polynomial computation checks their finite algebraic inputs; it does not replace those analytic arguments. The retained [publication check record](theory_extensions_verification.json) describes the environment and evidence scope.

## All-deck Kuhn drafts

Run these commands from the repository root. The exact suite is part of `make check`. The optional comparison requires SciPy and uses a numerical minimax LP.

```bash
make check-kuhn
make check-kuhn-lp
make kuhn-drafts
```

The last command uses pdfLaTeX with the New TX fonts and runs twice per source. It leaves logs in `build/paper/`. See [examples and conventions](../papers/kuhn-all-bets/README.md) and [test coverage](audit-record.md#13-december-2026-all-deck-kuhn-drafts).

To run the [independent-menu solver](../research/kuhn/kuhn_any_menus.py) and its checks separately, use

```bash
python3 research/kuhn/kuhn_any_menus.py 8 3/4,1,3 1/4,1/2,3/4,1,2,3
python3 research/kuhn/check_any_menus.py
python3 research/kuhn/check_any_menus.py --lp
```

Only the last command needs SciPy. It adds comparisons with a numerical linear program that allows an independent call probability at every rank and opening size. [Independent-menu audit](audit-record.md#13-december-2026-independent-kuhn-menus)

## Compile the manuscripts

With Tectonic and pdfLaTeX installed:

```bash
make paper
```

The build writes logs to `build/paper/` and copies the six PDFs into their respective paper directories. Each standalone source also compiles with two passes of `pdflatex`. The [Diophantine audit](../papers/diophantine-distributions/audits/submission-review.md), [rational-bet Kuhn audit](../papers/rational-bet-kuhn/audits/submission-review.md), and [irrational-bet Kuhn audit](../papers/irrational-bet-kuhn/audits/submission-review.md) document the source checks and independent calculations.

## Numerical distribution illustration

Requirements: a C++17 compiler. The quick numerical comparison is:

```bash
make check-numerics
```

It compares the streaming-hull computation with direct finite optimization through deck size 1000 and checks that no infeasible profile was selected. This is a floating-point smoke check, not an interval or exact certificate.

The preserved large run evaluated every deck size through 40,000,000. To repeat it:

```bash
make build/quadratic_loss_probe
./build/quadratic_loss_probe 40000000 > build/sqrt2_40m.json
```

The default bet is $\sqrt2$; a second argument `phi` selects the golden ratio. The recorded JSON contains selected prefix summaries, not all individual deck values. The computed quantity is the stable proxy $Z_n=Q_n/(Dn^{2/3})$; the theorem controls its difference from the true normalized loss $Y_n$. Long-double rounding error is not enclosed by the analytic correction band.

For the figure, install the optional dependencies and run:

```bash
python3 -m pip install -r requirements.txt
make figures
```

This reads the preserved JSON and writes PNG/PDF figures to `build/figures/`. The figure's proxy CDF is at $z=0.6$; the independent exact nonconstancy certificate is at $z=47/100$. Distinct laws do not by themselves imply distinct means; the displayed mean differences are numerical observations.

## Raised-bet optimization

With NumPy and SciPy installed:

```bash
python3 research/raises/raise_pure_search.py \
  --backend highs --bet 2 --raise 6 \
  --n-min 31 --n-max 31 --direct-audit \
  --export-lp build/raises/lp_B2_R6 \
  --output build/raises/smoke_31.json
```

This solves a small example, exports a portable LP, and exactly verifies a positive witness. Rational stakes such as `--bet 1/2 --raise 3/2` are supported. Use distinct export directories for different stake pairs. Solver-reported infeasibility is numerical evidence only.

For a licensed local Gurobi installation:

```bash
python3 research/raises/raise_pure_search.py \
  --backend gurobi --bet 2 --raise 6 \
  --n-min 2 --n-max 500 --time-limit 60 --threads 4 \
  --output build/raises/gurobi_B2_R6.json
```

The 60-second limit is per deck size. This command is an experimental setup, not a runtime guarantee or a previously executed commercial-backend run. Benchmark independent jobs and thread counts on the target machine. Commercial solvers and licenses are optional and are not part of `make check` or CI.

## Dependent hands

```bash
python3 research/dependent-hands/dependent_hands_sparse_lp.py
```

The supplied script evaluates the polynomial-copula example with bet $2$ on a grid sequence. Values and mixing fractions are exploratory floating-point outputs; a continuum certificate requires the additional analytic work described in the notes.

## Continuous integration

The GitHub Actions workflow runs `make check`, installs `requirements-theory.txt`, runs `make check-theory`, and then runs `make check-numerics` on Python 3.12. Actions are pinned to full commit hashes. CI requires no proprietary solver and does not rerun the 40-million-deck illustration.
