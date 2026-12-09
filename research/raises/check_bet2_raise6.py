"""Verify exact mixed values and unrestricted pure existence for B=2, R=6, n=2..140."""
import argparse
import json
from fractions import Fraction
from math import lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_strategy(encoded):
    rows = []
    for run in encoded.split():
        count, pair = run.split(":")
        a, b = map(Fraction, pair.split(","))
        assert min(a, b, 1-a-b) >= 0
        rows.extend([(1-a-b, a, b)]*(int(count[1:]) if count else 1))
    den = lcm(*(v.denominator for row in rows for v in row))
    return [[int(den*v) for v in row] for row in rows], den


def gains(n, j, weight, totals, below, current, first):
    """Action totals for the opponent at rank j, given the fixed player's counts."""
    hi = [t-l-a for t, l, a in zip(totals, below, current)]
    l0, l1, l2 = below
    h0, h1, h2 = hi
    if first:
        # Opponent folds, calls, or raises. The opening player's checks add h0-l0.
        return (h0-l0+l1+h1+l2+h2, h0-l0+3*(h1-l1+h2-l2),
                h0-l0-3*(h1+l1)+9*(h2-l2))
    # Opening player checks, bets and folds, or bets and calls.
    fold = l0+h0
    return (weight*(2*j-n+1), fold+3*(l1-h1)-3*(l2+h2), fold+3*(l1-h1)+9*(l2-h2))


def best_replies(strategy, den, first):
    n = len(strategy)
    totals = list(map(sum, zip(*strategy)))
    below = [0]*3
    options, support = [], []
    result = 0
    for j, row in enumerate(strategy):
        values = gains(n, j, den, totals, below, row, first)
        best = min(values) if first else max(values)
        result += best
        options.append(tuple(i for i, x in enumerate(values) if x == best))
        support.append(tuple(i for i, x in enumerate(row) if x))
        below = [l+a for l, a in zip(below, row)]
    return Fraction(result, den), options, support


def has_pure(allowed, opponent_support, first):
    """Feasible iff a best reply to the mixed opponent also makes it a best reply."""
    n = len(allowed)
    mins, maxes = [[0]*3 for _ in range(n+1)], [[0]*3 for _ in range(n+1)]
    for j in reversed(range(n)):
        mins[j] = [v+(allowed[j] == (i,)) for i, v in enumerate(mins[j+1])]
        maxes[j] = [v+(i in allowed[j]) for i, v in enumerate(maxes[j+1])]
    for t1 in range(mins[0][1], maxes[0][1]+1):
        for t2 in range(mins[0][2], maxes[0][2]+1):
            total = (n-t1-t2, t1, t2)
            if not mins[0][0] <= total[0] <= maxes[0][0]:
                continue
            active = {(0, 0)}
            for j, options in enumerate(allowed):
                next_states = set()
                for l1, l2 in active:
                    for a in options:
                        h1, h2 = t1-l1-(a == 1), t2-l2-(a == 2)
                        h0 = n-j-1-h1-h2
                        lo, hi = mins[j+1], maxes[j+1]
                        if not (lo[0] <= h0 <= hi[0] and lo[1] <= h1 <= hi[1]
                                and lo[2] <= h2 <= hi[2]):
                            continue
                        # In the first case the checked hands add the same amount to
                        # each action. Omit that common term in this inner comparison.
                        if first:
                            pay = (l1+h1+l2+h2, 3*(h1-l1+h2-l2), -3*(l1+h1)+9*(h2-l2))
                            best = min(pay)
                        else:
                            fold = total[0]-(a == 0)
                            pay = (2*j-n+1, fold+3*(l1-h1)-3*(l2+h2),
                                   fold+3*(l1-h1)+9*(l2-h2))
                            best = max(pay)
                        if all(pay[o] == best for o in opponent_support[j]):
                            next_states.add((l1+(a == 1), l2+(a == 2)))
                active = next_states
                if not active:
                    break
            if (t1, t2) in active and j == n-1:
                return True
    return False


def check(low=2, high=140, verbose=False):
    pilot = json.loads((HERE / "raise_pilot_summary.json").read_text())
    expected = set(pilot["feasible_deck_sizes"])
    verified = []
    for line in (HERE / "bet2_raise6_certificates.txt").read_text().splitlines():
        if line.startswith("#"):
            continue
        deck, first, second = line.split("|")
        n = int(deck)
        if not low <= n <= high:
            continue
        x, dx = read_strategy(first)
        y, dy = read_strategy(second)
        assert len(x) == len(y) == n
        guarantee, allowed_y, support_x = best_replies(x, dx, True)
        concession, allowed_x, support_y = best_replies(y, dy, False)
        assert guarantee == concession
        # A best reply to a pure plan can be pure. All n(n-1) terminal payoffs
        # are odd, so a separate pure optimum requires an even summed value.
        first_pure = guarantee % 2 == 0 and has_pure(allowed_x, support_y, True)
        second_pure = guarantee % 2 == 0 and has_pure(allowed_y, support_x, False)
        assert (first_pure and second_pure) == (n in expected)
        verified.append(n)
        if verbose:
            print(n, guarantee, int(first_pure), int(second_pure))
    assert verified == list(range(low, high+1))
    return len(expected.intersection(verified)), len(verified)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=2)
    parser.add_argument("--last", type=int, default=140)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    if not 2 <= args.first <= args.last <= 140:
        parser.error("use 2 <= first <= last <= 140")
    yes, total = check(args.first, args.last, args.details)
    print(f"Verified {total} mixed values, {yes} pure-equilibrium decks, {total-yes} exclusions.")
