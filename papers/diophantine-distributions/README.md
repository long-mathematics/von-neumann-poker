# Diophantine growth and empirical distributions

**Christopher D. Long — 5 December 2026**

[Read the paper](poker_diophantine_distribution.pdf) · [Standalone LaTeX](poker_diophantine_distribution.tex)

This is the authoritative consolidated proof of the ordinary rational–irrational distribution dichotomy and exact Diophantine growth exponent. It also gives the uniform power-bound criterion, quantitative escape for unbounded type, the complete bounded-type cluster family, and the common lower tail.

The finite-game inputs are Theorem 15 and Lemma 27 of Kulhia and Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker*, [Zenodo 24840890](https://zenodo.org/records/24840890). The asymptotic arguments are supplied in full.

## Audits

- [Growth and uniform power bounds](audits/audit_growth.md).
- [Source identities, localization, and quantitative escape](audits/audit_escape_source.md).
- [Bounded-type distribution, Fourier averaging, and geometry](audits/audit_bounded_distribution.md).

The audits preceded the final integration. Suggestions described as optional in those reports—using the exponent of the bet itself, quantitative escape, and the common small tail—were incorporated into the final paper. The public manuscript includes author metadata and credits the finite-deck experiments of Krityakierne, Thanatipanonda and Zeilberger. The audits were internal project reviews. See [provenance](../../docs/provenance.md) and the [verification record](../../docs/verification.json).

## Build

From the repository root:

```bash
make paper
```

Alternatively, use a standard LaTeX installation and run `pdflatex -interaction=nonstopmode -halt-on-error poker_diophantine_distribution.tex` twice from this directory. The source has no external section files or bibliography dependencies. The included PDF can be read without compiling.

The [quadratic supplement](../../research/quadratic-bets/README.md) contains additional periodic and logarithmic laws and an exact arithmetic tail endpoint. Ordinary counting and logarithmically weighted distributions are distinct notions.
