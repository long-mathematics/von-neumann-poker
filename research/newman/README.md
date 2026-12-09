# Finite Newman poker

The first player may choose an integer opening bet from $1,\ldots,b$; there are no raises. Two distinct cards are dealt without replacement, and each player antes one.

## Proof notes

[Value, correction, and saturation](newman_extension_notes.md): the exact lattice objective, four-candidate value formula, correction sign/zeros/reflection, exact bet-saturation cutoff, and $\Theta(n^{-3/2})$ convergence of the unlimited-cap finite value.

[Exact leading constant](newman_leading_constant.md): the refinement

```math
V_\infty-V(n,\infty)\sim
\frac{(\sqrt2-1)\zeta(3/2)\sqrt u}{\pi}\,n^{-3/2},
\qquad u=\frac3{4\pi^2-36}.
```

The [remainder estimate](newman_remainder.md) gives an explicit finite-deck error bound and an asymptotic error of order $n^{-7/4}$ after the leading term. The leading constant is approximately $0.3198746222940454094$. The proof reduces the infinite lattice energy to a convergent improper integral and evaluates it analytically.

[Pure optimal Player 2 strategies](newman_pure_player2_notes.md): the full classification for all integer caps $b\ge2$, including the residue classes and exceptional small games.

These are deductions from [Kulhia and Kuikanmäki's source paper](https://zenodo.org/records/24840890), Theorem 45, and the scalar identities developed in the notes. The unrestricted value is the eventual stabilized value as the finite integer bet cap increases, as in the source's Theorem 47(b). The [Player 1 classification](newman_pure_player1_notes.md) gives a count criterion, effective periods and a finite exception calculation for every cap. At cap two exactly ten classes modulo 41 admit a pure optimal first player, with no small exceptions.

## Exact arithmetic checks

These checkers use the Python standard library.

```bash
python3 research/newman/newman_extension_check.py
python3 research/newman/newman_pure_player1.py
python3 research/newman/newman_pure_player2_check.py
```

The retained outputs are [extension checks](newman_verification.json) and [Player 2 checks](newman_pure_player2_verification.json). `make check` compares fresh output with these records, ignoring elapsed time and informational decimal renderings. The checkers supplement the proofs; finite testing is not the justification for the all-cap statements. The leading-constant refinement has a self-contained analytic derivation and does not depend on a numerical asymptotic fit.

The original two research packages contained identical copies of the extension note. This directory retains one copy together with its checker, repairing the missing-companion problem in the later package.
