# Working on this repository

Read `README.md`, `docs/results.md`, and `docs/open-problems.md` before changing mathematical claims.

## Mathematical status

- The current distribution/growth proof is `papers/diophantine-distributions/poker_diophantine_distribution.tex`.
- The later logarithmic growth, Hausdorff spectrum, occupation-measure criterion, and bounded-type logarithmic counterexample are in `research/diophantine-extensions/`.
- The quadratic notes retain additional periodic/logarithmic laws and exact tail information not replaced by the general paper.
- Newman and positive-FGM results have separate model assumptions. Do not transfer a conclusion between models without an argument.
- The Newman leading-constant theorem concerns unrestricted positive integer opening bets, interpreted by stabilization of finite caps; it does not concern arbitrary real opening bets.
- The three-player density counts the source's equal-caller-threshold family, including exceptional bets via its phase orbit closure. The all-bet negative-FGM uniqueness and monotonicity proof uses two exact resultants and outward-rounded interval certificates.
- `research/history/` contains historical work. Its unresolved-problem lists can be superseded by the current catalogue.
- Keep proved results, exact finite certificates, floating-point observations, and conjectures explicitly distinguished.
- A reported infeasible MILP is not an exact negative certificate. A nonthreshold equilibrium does not refute a conjecture about existence of some threshold equilibrium.

## Reproduction and edits

- Run `make check` after changing exact arithmetic code or its expected results.
- Run `make check-theory` after changing the three-player or negative-FGM algebraic certificates or checkers. Install `requirements-theory.txt` and PARI/GP (`gp`) for the symbolic certificates.
- Run `make paper` after editing the manuscript, and inspect the resulting PDF.
- Keep scratch output under `build/`, which is ignored. Do not overwrite preserved historical JSON to conceal differences.
- Update the relevant result status, citations, and audit record when changing mathematical content.
- Preserve attribution to the finite-game input in Kulhia and Kuikanmäki, Zenodo record 24840890. Their paper is not part of this repository's MIT-licensed contents.
- Do not commit credentials, temporary transfer metadata, compiled executables, or LaTeX build logs.
