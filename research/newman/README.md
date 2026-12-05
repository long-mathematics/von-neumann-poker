# Finite Newman poker

The first player may choose an integer opening bet from $1,\ldots,b$; there are no raises. Two distinct cards are dealt without replacement, and each player antes one.

## Proof notes

- [Value, correction, and saturation](newman_extension_notes.md): the exact lattice objective, four-candidate value formula, correction sign/zeros/reflection, exact bet-saturation cutoff, and $\Theta(n^{-3/2})$ convergence of the unlimited-cap finite value.
- [Pure optimal Player 2 strategies](newman_pure_player2_notes.md): the full classification for all integer caps $b\ge2$, including the residue classes and exceptional small games.

These are deductions from the source's Theorem 45 and the scalar identities developed in the notes. The Player 2 result concerns that player's separate pure optimality; it does not require a pure optimal strategy for Player 1. Player 1's classification remains open here.

## Exact arithmetic checks

Both scripts use only Python's standard library:

```bash
python3 research/newman/newman_extension_check.py
python3 research/newman/newman_pure_player2_check.py
```

The retained outputs are [extension checks](newman_verification.json) and [Player 2 checks](newman_pure_player2_verification.json). `make check` compares fresh output with these records, ignoring elapsed time and informational decimal renderings. The checkers supplement the proofs; finite testing is not the justification for the all-cap statements.

The original two research packages contained identical copies of the extension note. This directory retains one copy together with its checker, repairing the missing-companion problem in the later package.
