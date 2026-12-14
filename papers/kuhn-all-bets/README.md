# Finite Kuhn poker for every positive bet

Research drafts, 13 December 2026. Both players ante one chip, receive one distinct rank apiece and play without raises. Player 2 can bet after a check. Values from the solvers are net chips per hand for Player 1. The proofs also use the sum over all ordered deals, which is the per-hand value multiplied by $n(n-1)$.

| Question | Where to look | Implementation |
| --- | --- | --- |
| What is the value and one equilibrium for any $n\ge3$ and $b>0$? | [Value and sharp cutoff](kuhn-cutoff.pdf) · [Source](kuhn-cutoff.tex) | [kuhn.py](../../research/kuhn/kuhn.py) |
| What are all optimal strategies, their dimensions, and the precise conditions for deterministic play? | [Companion, pp. 2–6](kuhn-extensions.pdf#page=2) · [Source](kuhn-extensions.tex) | [kuhn_structure.py](../../research/kuhn/kuhn_structure.py) |
| Can extra opening bets help? How do independent bet menus work on three ranks? | [Companion, pp. 7–8](kuhn-extensions.pdf#page=7) | [kuhn_menu.py](../../research/kuhn/kuhn_menu.py) |
| What are the value and optimal strategies for two finite menus on any deck of $n\ge2$ ranks? | [Independent menus](kuhn-independent-menus.pdf) · [Source](kuhn-independent-menus.tex) | [kuhn_any_menus.py](../../research/kuhn/kuhn_any_menus.py) |

## Fixed bets and extra openings

Run from the repository root with Python 3.10 or later. Use integers, decimal strings or fractions as bets. The algebraic proofs cover real bets and the programs use exact rational arithmetic.

```bash
python3 research/kuhn/kuhn.py 14 29/5
python3 research/kuhn/kuhn_structure.py 14 6
python3 research/kuhn/kuhn_menu.py 3 2 1/10 1
```

1. At $b=29/5$, the earlier formula agrees with the game on 8–13 ranks but misses at 14. The correct value there is $-471/5915$. Agreement is permanent from 15.
2. At $b=6$, the value formula holds permanently from 8 ranks. The description of both optimal sets starts at 15. At 14 their dimensions are 9 and 15. Player 1 can check every card and call with the top three.
3. Start with $b=2$ on three ranks and add openings of $1/10$ and $1$. Either addition alone leaves value zero. Together they give $7/180$ per hand. The menu command finds a witness. To obtain the value and equilibrium directly, run the following inside `research/kuhn/`.

```python
from kuhn_menu import three_cards
value, first, second = three_cards(["1/10", 1, 2], [2])
print(value)
```

The pure-play periods concern the existence of an optimal deterministic plan. For the actual cost of restricting a player to such plans, see [pure-loss onsets](../../research/kuhn/sharp-onsets.md).

## Independent menus on eight cards

```bash
python3 research/kuhn/kuhn_any_menus.py 8 3/4,1,3 1/4,1/2,3/4,1,2,3
```

The first menu lists openings and the second lists bets after a check. Use `-` for an empty menu. Player 1 earns $-427949/9720480$ per deal. Removing any one of the nine choices strictly hurts its owner. The [checker](../../research/kuhn/check_any_menus.py) verifies the nine exact losses in the [table on page 6](kuhn-independent-menus.pdf#page=6).

Inside `research/kuhn/`, the same calculation is available in Python.

```python
from kuhn_any_menus import solve
value, first, second = solve(8, ["3/4", 1, 3], ["1/4", "1/2", "3/4", 1, 2, 3])
```

Rows run from low to high. For rank `i` and size `z`, divide `first["check_call"][z][i]` by `first["check"][i]` when positive to get the conditional call probability. The solver checks both players' guarantees against unrestricted best responses. It accepts finite rational menus. [Pages 7–8](kuhn-independent-menus.pdf#page=7) treat infinite menus and explain when a player can approach the value without attaining it.

## Evidence and provenance

Run `make check-kuhn` for the exact suites, `make check-kuhn-lp` for the optional SciPy comparison, and `make kuhn-drafts` to rebuild the three PDFs. See the [audit record](../../docs/audit-record.md#13-december-2026-all-deck-kuhn-drafts) and [reproduction notes](../../docs/reproduction.md#all-deck-kuhn-drafts).

The starting points are [Kulhia and Kuikanmäki, §§3–6, 9 and 12](https://zenodo.org/records/24950569) and the [earlier interval proof](../../research/kuhn/small-deck-values.md). These project proofs await independent review. The [provenance record](../../docs/provenance.md#two-player-kuhn-poker) describes the contemporaneous announcement and the use of AI assistance.
