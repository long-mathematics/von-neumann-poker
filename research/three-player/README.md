# Canonical three-player pure equilibria

The [density theorem](three_player_density.md) proves an exact natural density for deck sizes admitting the equal-caller-threshold family of pure equilibria in Kulhia and Kuikanmäki, [Theorems 77–78 and Corollary 79](https://zenodo.org/records/24840890).

For a fixed bet $b>0$, let $A< C< B$ be the continuous thresholds, and put

```math
L=(2b+3)C-b,\qquad
K=(2b+3)A+\frac{L(b+3)C}{3A}+\frac{bB}{3B-C}.
```

If $1,A,B,C$ are linearly independent over $\mathbb Q$, the natural density is

```math
\boxed{d_b=\frac{(2b+3)A}{K}.}
```

The proof establishes this independence for $b=1,2,3,4$ by exact finite-field irreducibility certificates. Analytic dependence on the bet then establishes the density formula outside a countable exceptional set of positive bets. The argument does not assert that density fails on that exceptional set.

| Bet $b$ | Density, numerical illustration | Certificate prime |
|---:|---:|---:|
| 1 | 0.0824268667888629866 | 11 |
| 2 | 0.0451085084195397456 | 37 |
| 3 | 0.0258034439282460257 | 11 |
| 4 | 0.0157239807356394251 | 151 |

The density theorem concerns the source's canonical family with equal caller thresholds. A classification of all pure equilibria, including other strategy forms, remains a separate question. See the [current open problems](../../docs/open-problems.md).

## Reproduce the exact certificates

From the repository root:

```bash
python3 -m pip install -r requirements-theory.txt
python3 research/three-player/verify_three_player_density.py
```

The [checker](verify_three_player_density.py) reconstructs each degree-eight polynomial, verifies that its degree is preserved modulo the displayed prime, and proves irreducibility over that finite field by the exact Frobenius-power and polynomial-gcd criteria. The analytic proof then converts irreducibility to rational independence of the thresholds.

These checks also run with the other symbolic certificates under `make check-theory`. The displayed decimal densities are illustrations; the formula and irreducibility certificates establish the result.

The [all-bet density proof](all-bet-density.md) extends existence to dependent threshold frequencies and gives the phase-subgroup formula, including boundary components. Every exceptional bet is algebraic.
