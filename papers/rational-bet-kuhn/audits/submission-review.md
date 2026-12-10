# Mathematical and reproducibility review of the rational-bet Kuhn manuscript

**9 December 2026.** An independent AI review within the project checked the standalone manuscript and its executable appendix. The proof establishes eventual constancy of the first player's summed loss on each prescribed residue class and eventual affinity of the second player's loss for every fixed positive rational bet. At a two-chip bet, all eighteen formulas hold from three cards onward. The first player's least period is twelve. The audit found no unresolved mathematical defect. External peer review and proof-assistant verification are separate from this project review. [Manuscript source](../rational-bet-kuhn.tex) · [Rendered manuscript](../rational-bet-kuhn.pdf)

The reviewed TeX source has SHA-256 `f9a6c5b70cfecd7051e031a9a4d0f32f3e84dfa7a8731c4dbc27ef27cbfb2342`. The replay script prints the digest of the copy it checks.

## Analytical checks

- **First-player localization.** The source's uniform bounded-loss theorem, together with explicit cardwise deficits, excludes forbidden actions outside fixed windows. The central opening imbalance belongs to a fixed rational lattice. A nonzero imbalance costs order $n$ on one side of the call cutoff and is therefore impossible on large decks. The adjacent swaps in the three intervals change the two affected post-check advantages by $(-2,0)$, $(b+2,b)$, and $(-b,-b)$, with the signs required for the defender's responses.
- **First-player periods and effective cutoff.** The two rational-valued post-check advantages at the window centers are uniformly bounded. Given the two window words, they determine the ordinary middle and high check-call counts by an invertible linear system. The opening balance then recovers the remaining sorted runs. Their six length increments over the proposed period are positive integers. The adjacent fold and call runs each reach the correct sign after a bounded distance, and the contribution of every fixed record is constant thereafter. All inequalities defining a sufficient cutoff can be tested by rational arithmetic. Taking the minimum over records and checking the finite prefix gives the asserted effectivity.
- **Second-player reduction.** The highest opening-call ranks and a bottom/top split of the post-check betting ranks simultaneously minimize the best return at each first-player rank for fixed counts $C,T$. At the movable boundary both neighboring integral split points are considered. The resulting maximum of three affine functions honors the exclusion of the equal-card deal, including when either or both extreme blocks are empty or touch.
- **Second-player periods and slopes.** The lower bound in the manuscript retains the middle-region integer-rounding error $J(T)+kT$. Its four offset penalties have strictly positive limiting coefficients. Hence all competing offsets lie in a fixed finite set on each residue class. The lengths of the two disjoint outer arithmetic progressions increase by fixed integers. The total is eventually quadratic or lower, and its difference from the mixed value is $O(n)$, so that difference is affine. Zero slope forces both offsets and the rounding error to vanish. Equivalently both equilibrium boundary counts are integral, which holds precisely on residue 1. Rational intersections of the candidate lines and a finite prefix determine each least onset.
- **Two-chip sharpness.** Adding twelve ranks changes both the four-block first-player guarantee and the summed mixed value by $-2n-12$. Every pure guarantee is even. On the sole class where the witness loses two chips, post-check indifference forces an odd number of high openings and opening-response balance forces an even number. For Player 2 the offset bound reduces the proof above 72 cards to six finite boxes. The disjoint-ramp formula makes every candidate excess affine throughout its progression. A nonnegative starting value and increment for each candidate, plus a zero witness, prove the six unrestricted minima. Exact mixed strategies verify the values below the source theorem's seven-card threshold.

These arguments use the finite-game mixed-equilibrium formula and rational-bet loss bounds of Kulhia and Kuikanmäki. The finite computations below test the game tree and the arithmetic certificates. The window and affine arguments justify extrapolation to arbitrarily large decks. [Source, Theorems 2 and 27 and Conjectures 28–29](https://doi.org/10.5281/zenodo.24950569)

## Reproduction

From the repository root, run the independent check with Python 3.10 or later. It uses the standard library and locates the manuscript relative to the script, so it also runs from another working directory.

```bash
python3 papers/rational-bet-kuhn/audits/check_submission.py
```

| Check | Coverage |
|---|---|
| Unrestricted pure defenses | 130,944 across 3–7 cards and bets $1/9,2/7,7/5,2,9/2,23$. For each fixed $C,T$, every rank attains at least the predicted best-return vector, and one defense attains every component simultaneously. |
| Unrestricted pure first-player plans | All 797,148 plans across 3–12 cards at a two-chip bet. Direct terminal-payoff best replies reproduce the period-12 loss formula on each tested deck. |
| Second-player two-chip finite prefix | All 132,335 count pairs on decks 3–72, evaluated by summing the three rank returns and taking the maximum at each rank. |
| Second-player infinite tail | All 273 candidate count pairs over base decks 73–78. Each candidate's gap from the proposed optimum has nonnegative initial value and increment and zero second difference at three period-spaced decks. Each residue has a zero witness. |
| Printed appendix | The script separately extracts and executes the exact Python listing from the reviewed TeX in an isolated Python process. |

The source also built cleanly in an empty directory using two pdfLaTeX passes. The resulting ten-page PDF had the correct title and author and no final-pass undefined references or box warnings. To reproduce the build from the repository root, with a standard TeX installation:

```bash
paper_dir="papers/rational-bet-kuhn"
build_dir="$(mktemp -d)"
cp "$paper_dir/rational-bet-kuhn.tex" "$build_dir/"
(cd "$build_dir" &&
  pdflatex -interaction=nonstopmode -halt-on-error rational-bet-kuhn.tex &&
  pdflatex -interaction=nonstopmode -halt-on-error rational-bet-kuhn.tex)
```

## Bibliographic checks

1. Harold W. Kuhn, “A Simplified Two-Person Poker,” in *Contributions to the Theory of Games*, vol. I, Annals of Mathematics Studies 24, edited by H. W. Kuhn and A. W. Tucker. Princeton lists publication on 21 December 1950 and copyright in 1951. The scanned contribution runs from printed page 97 through 103. The electronic chapter citation gives 97–104. [Princeton volume](https://press.princeton.edu/books/paperback/9780691079349/contributions-to-the-theory-of-games-volume-i) · [Scanned chapter](https://sites.math.rutgers.edu/~zeilberg/akherim/PokerPapers/Kuhn1951.pdf) · [Chapter DOI](https://doi.org/10.1515/9781400881727-010)
2. Sam Ganzfried, “Human Strategic Decision Making in Parametrized Games,” *Mathematics* **10**(7), 1147, published 2 April 2022. The revised arXiv version is dated 24 March 2026 and contains the generalized Kuhn poker material in §6.2 and Appendix C. [Journal article](https://doi.org/10.3390/math10071147) · [Revised preprint](https://arxiv.org/abs/2104.14744v5)
3. Jaakko Kulhia and Jari Kuikanmäki, *Kuhn Poker with n Cards and Any Bet Size: The Value and Optimal Play Without Randomisation*, Zenodo preprint, 7 December 2026. The finite-game theorems, conjecture statements and two-chip numerical predictions are attributed to this work in the manuscript. [Version of record cited](https://doi.org/10.5281/zenodo.24950569) · [Upstream code and formalizations](https://github.com/jaakkokulhia/game-theory-pack/tree/9f577b8/kuhn)
