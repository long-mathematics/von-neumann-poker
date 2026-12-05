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
