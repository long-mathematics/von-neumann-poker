# Working on this repository

Read `README.md`, `docs/results.md`, and `docs/open-problems.md` before changing mathematical claims.

## Mathematical status

- The current distribution/growth proof is `papers/diophantine-distributions/poker_diophantine_distribution.tex`.
- The quadratic notes retain additional periodic/logarithmic laws and exact tail information not replaced by the general paper.
- Newman and positive-FGM results have separate model assumptions. Do not transfer a conclusion between models without an argument.
- `research/history/` contains historical work. Its unresolved-problem lists can be superseded by the current catalogue.
- Keep proved results, exact finite certificates, floating-point observations, and conjectures explicitly distinguished.
- A reported infeasible MILP is not an exact negative certificate. A nonthreshold equilibrium does not refute a conjecture about existence of some threshold equilibrium.

## Reproduction and edits

- Run `make check` after changing exact arithmetic code or its expected results.
- Run `make paper` after editing the manuscript, and inspect the resulting PDF.
- Keep scratch output under `build/`, which is ignored. Do not overwrite preserved historical JSON to conceal differences.
- Update the relevant result status, citations, and audit record when changing mathematical content.
- Preserve attribution to the finite-game input in Kulhia and Kuikanmäki, Zenodo record 24840890. Their paper is not part of this repository's MIT-licensed contents.
- Do not commit credentials, temporary transfer metadata, compiled executables, or LaTeX build logs.
