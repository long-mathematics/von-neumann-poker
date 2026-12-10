"""Independent Kuhn audit. Run with Python 3.10+ and the standard library."""

from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import ceil, floor
from pathlib import Path
import subprocess
import sys


FIRST = (Fraction(2, 3), 0, Fraction(1, 3), 0, 1, Fraction(2, 3),
         Fraction(5, 3), 0, Fraction(4, 3), 2, 0, Fraction(2, 3))
SECOND = ((Fraction(1, 6), -Fraction(2, 3)), (0, 0),
          (Fraction(1, 6), Fraction(4, 3)), (Fraction(1, 3), -1),
          (Fraction(1, 2), 1), (Fraction(1, 3), -Fraction(1, 3)))


def mixed(n):
    phi, psi = Fraction((n - 1) % 6, 6), Fraction((n - 1) % 3, 3)
    return -Fraction(n*n - 1, 12) + phi*(1-phi) + 2*psi*(1-psi)


def second_loss(n):
    slope, intercept = SECOND[n % 6]
    return slope*n + intercept


def subset_sums(rows):
    """Sum rows for each subset; its bit mask is the index of its sum."""
    totals = [(0,) * len(rows[0])]
    for row in rows:
        totals += [tuple(a+b for a, b in zip(total, row)) for total in totals]
    return totals


def terminal_matrices(n, p, q):
    """Integer payoffs in 1/q chips for all pairs, ordered as (own card, rival card).

    Equal ranks have zero mass, so contribute zero to every matrix.
    """
    sign = [[(c > d) - (c < d) for d in range(n)] for c in range(n)]
    showdown = [[q*s for s in row] for row in sign]
    opened_folded = [[abs(v) for v in row] for row in showdown]
    called = [[(p+q)*s for s in row] for row in sign]
    return showdown, opened_folded, called


def envelopes(n, p, q, calls, bets):
    """The rank formula above checked showdown; count pairs include both endpoints."""
    i = (p*bets) // (2*(p+q))
    flat = min(max(-2*q*j, p*(2*j-bets)) for j in (i, i+1))
    left = max(2*q*n-(2*q+p)*calls, 2*q)
    right = p*(max(calls, bets)-1)
    return tuple(max(left-2*q*c, flat, right-2*p*(n-c)) for c in range(1, n+1))


def all_defenses(n, p, q):
    """Exhaust the 4^n unrestricted conditional defenses; compare every rank."""
    show, fold_to_open, called = terminal_matrices(n, p, q)
    base_open = tuple(sum(fold_to_open[c])-sum(show[c]) for c in range(n))
    call_change = subset_sums([tuple(called[c][d]-fold_to_open[c][d] for c in range(n))
                               for d in range(n)])
    bet_vs_call = subset_sums([tuple(called[c][d]-show[c][d] for c in range(n))
                               for d in range(n)])
    bet_vs_fold = subset_sums([tuple(-fold_to_open[c][d]-show[c][d] for c in range(n))
                               for d in range(n)])
    opens = [tuple(a+b for a, b in zip(base_open, change)) for change in call_change]
    checks = [tuple(map(max, k, f)) for k, f in zip(bet_vs_call, bet_vs_fold)]
    targets = {(C, T): envelopes(n, p, q, C, T)
               for C, T in product(range(n+1), repeat=2)}
    attained = set()
    for cm, opening in enumerate(opens):
        for tm, checking in enumerate(checks):
            counts = cm.bit_count(), tm.bit_count()
            row = tuple(map(max, opening, checking))
            baseline = targets[counts]
            assert all(value >= bound for value, bound in zip(row, baseline))
            if row == baseline:
                attained.add(counts)
    assert attained == targets.keys()
    return 4**n


def first_plans(n):
    """Exhaust 3^n plans at bet 2, minimizing both conditional branches card by card."""
    show, fold_to_open, called = terminal_matrices(n, 2, 1)
    # The default plan checks and folds on every card.
    open_gain = [sum(fold_to_open[c])-sum(show[c]) for c in range(n)]
    call_open = subset_sums([tuple(called[c][d]-fold_to_open[c][d] for d in range(n))
                             for c in range(n)])
    fold_gain = [tuple(-fold_to_open[c][d]-show[c][d] for d in range(n)) for c in range(n)]
    all_fold = tuple(map(sum, zip(*fold_gain)))
    remove_fold = subset_sums([tuple(-v for v in row) for row in fold_gain])
    switch_to_call = subset_sums([tuple(called[c][d]-show[c][d]-fold_gain[c][d]
                                       for d in range(n)) for c in range(n)])
    full = (1 << n) - 1
    optimum = None
    count = 0
    for opens, response in enumerate(call_open):
        fixed = sum(v for c, v in enumerate(open_gain) if opens & (1 << c))
        fixed += sum(min(0, v) for v in response)
        betting = tuple(a+b for a, b in zip(all_fold, remove_fold[opens]))
        available = full ^ opens
        calls = available
        while True:
            postcheck = (a+b for a, b in zip(betting, switch_to_call[calls]))
            payoff = fixed + sum(v for v in postcheck if v < 0)
            if optimum is None or payoff > optimum:
                optimum = payoff
            count += 1
            if calls == 0:
                break
            calls = (calls-1) & available
    assert count == 3**n
    assert mixed(n)-optimum == FIRST[n % 12]
    return count


def check_second_table():
    prefix = tail = 0
    for n in range(3, 73):
        best = min(sum(envelopes(n, 2, 1, C, T)) for C, T in product(range(n+1), repeat=2))
        assert best - mixed(n) == second_loss(n)
        prefix += (n+1)**2
    for n in range(73, 79):
        center = Fraction(n-1, 2)
        witnesses = []
        for C in range(ceil(center-3), floor(center+3)+1):
            for T in range(C-3, C+4):
                gaps = []
                for s in range(3):
                    deck = n+6*s
                    score = sum(envelopes(deck, 2, 1, C+3*s, T+3*s))
                    gaps.append(score-mixed(deck)-second_loss(deck))
                assert gaps[0] >= 0
                assert gaps[2]-gaps[1] == gaps[1]-gaps[0] >= 0
                if gaps[0] == gaps[1] == 0:
                    witnesses.append((C-center, C-T))
                tail += 1
        assert witnesses
    return prefix, tail


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled (omit the -O option).")
    source = Path(__file__).resolve().parents[1] / "rational-bet-kuhn.tex"
    content = source.read_bytes()
    print("TeX SHA-256:", sha256(content).hexdigest(), flush=True)
    bets = [(1, 9), (2, 7), (7, 5), (2, 1), (9, 2), (23, 1)]
    defended = sum(all_defenses(n, p, q) for n in range(3, 8) for p, q in bets)
    assert defended == 130_944
    print(f"Passed {defended:,} unrestricted defense cases.", flush=True)
    plans = sum(first_plans(n) for n in range(3, 13))
    assert plans == 797_148
    print(f"Passed {plans:,} unrestricted first-player plans at bet two.", flush=True)
    prefix, tail = check_second_table()
    assert (prefix, tail) == (132_335, 273)
    print(f"Passed {prefix:,} finite-prefix count pairs and {tail} tail templates.", flush=True)
    appendix = content.decode().split(r"\appendix", 1)[1]
    listing = appendix.split(r"\begin{verbatim}", 1)[1].split(r"\end{verbatim}", 1)[0]
    subprocess.run([sys.executable, "-I", "-"], input=listing, text=True, check=True)
    print("Passed the Python certificate extracted from the manuscript.")


if __name__ == "__main__":
    main()
