# Distribution of the cost of deterministic poker play at a quadratic bet

Research note and reproducible computations, December 5, 2026.

This project studies the fixed-bet von Neumann game in Kulhia and Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, especially Theorems 15–16 and Lemma 27. The source paper is at https://zenodo.org/records/24840890.

This is an active supplement to the [general distribution/growth paper](../../papers/diophantine-distributions/poker_diophantine_distribution.pdf). It adds periodic phase laws, a logarithmic limit, and an exact common-tail endpoint. The numerical proxy is denoted $Z_n$; $Y_n$ is the true normalized loss.

## Main mathematical conclusion

Fix a positive quadratic irrational bet b. Let W_1(n) be the first player's loss from being restricted to a pure strategy, summed over the n(n-1) distinct ordered deals. Put Y_n=W_1(n)/n^(2/3).

The ordinary empirical distributions of Y_n for 2<=n<=N do **not** converge to one probability measure. They have a continuous, nonconstant family of subsequential limits indexed by the phase of log N. A logarithmically weighted empirical distribution does converge.

The proof gives an explicit fixed quadratic lattice, an elementary cost function, and finite-area formulas for the local phase distributions. Full-prefix subsequential laws are explicit one-dimensional mixtures of those local laws.

All these laws share an exact lower tail C_b*z^(3/2) up to an explicitly determined positive endpoint. The same lower-tail frequencies converge along the full unweighted sequence despite failure of convergence for the whole distribution. For b=sqrt(2), the common-tail endpoint is

```math
\delta_* = \left(\frac{27(27\sqrt2-38)}{56}\right)^{1/3}
=0.445807234082549\ldots.
```

The coefficient is C_b=2.026780773884129... in this example. The common tail contains approximately 60.329% of the mass. At the threshold 47/100, the set of deck sizes satisfying Y_n<=47/100 has no natural density, while its logarithmic density exists.

**Status:** these are mathematical deductions developed in these notes from the source paper's exact formulas, with complete proofs in the theorem note. Their novelty across all earlier literature has not been checked, and no Lean verification is claimed. The numerical sweep illustrates the proof; it is not the proof.

## Contents

| File | Purpose |
|---|---|
| [quadratic_bet_distribution_theorem.md](quadratic_bet_distribution_theorem.md) | Complete theorem and proof: lattice reduction, quadratic unit, torus averaging, all subsequential laws, logarithmic limit, nonconstancy, and exact common lower tail. |
| [phase_nonconstancy_proof.md](phase_nonconstancy_proof.md) | Independent geometric proof that the phase laws differ, plus the explicit norm-form cutoff. |
| [numerical_and_overlap_notes.md](numerical_and_overlap_notes.md) | Numerical method, interpretation of the stable proxy, error bound, and an exact two-phase example. |
| [quadratic_loss_probe.cpp](quadratic_loss_probe.cpp) | Streaming convex-hull computation of the paper's scalar optimum. C++17 standard library only. |
| [sqrt2_40m.json](sqrt2_40m.json) | Preserved numerical results for every deck size through 40,000,000, summarized at selected prefixes. |
| [sqrt2_overlap_certificate.py](sqrt2_overlap_certificate.py) | Exact Fraction arithmetic in Q(sqrt(2)) verifying two different phase CDFs and the common-tail constants. |
| [sqrt2_overlap_certificate.json](sqrt2_overlap_certificate.json) | Recorded output of the exact certificate. |
| [plot_oscillation.py](plot_oscillation.py) | Recreates the research figure from the preserved JSON. Requires NumPy and Matplotlib. |
| [sqrt2_log_scale_oscillation.png](sqrt2_log_scale_oscillation.png) and `.pdf` | Figure of the persistent scale dependence. |

## The exact certificate

From the unpacked directory:

```bash
python3 sqrt2_overlap_certificate.py
```

This uses only the Python standard library. It bounds every potentially overlapping lattice vector at the two specified phases, checks all eight remaining nonzero integer pairs exactly, and proves different local CDFs at z=47/100. It also verifies the algebraic simplifications for the common-tail endpoint and mass. The separate theorem note proves the asymptotic transfer to deck-size averages.

## Reproduce the numerical illustration

```bash
g++ -O3 -std=c++17 quadratic_loss_probe.cpp -o quadratic_loss_probe
./quadratic_loss_probe 40000000 > sqrt2_40m.json
python3 plot_oscillation.py --output-dir ../../build/figures
```

The figure can be regenerated from the included JSON without rerunning the C++ sweep. The original execution history is documented in the repository provenance record.

The sweep uses long-double floating-point arithmetic. It computes the stable proxy Z_n=Q_n/(D*n^(2/3)). The proof bounds the difference from Y_n by O_b(n^(-2/3)), and the figure shows the resulting analytic bound on prefix means. Floating-point roundoff is not enclosed by that band. Proxy CDFs are labeled as such.

Every selected maximizing profile in the 40-million-deck run was feasible. An independent brute-force check through n=1000 agreed to long-double precision. These are numerical validation checks, not formal certificates for all 40 million optimizations.

## Further work

The full distributions are specified by area and one-dimensional integration formulas. One can expand them into piecewise expressions for selected bets, compute rigorous interval enclosures for moments, or formalize the proof in Lean. The first exact lower-tail segment and the nonexistence of an ordinary global limit are already proved in the included note.

The [certified first moment and CDF algorithm](sqrt2-moment-and-cdf.md) enclose the logarithmic mean at the square-root-of-two bet and handle every overlap at a fixed phase.
