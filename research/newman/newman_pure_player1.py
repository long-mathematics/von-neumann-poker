"""Exact Player 1 pure-optimality criterion for finite integer-cap Newman poker."""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor, lcm
import argparse

from newman_extension_check import lattice_objective, triangles, u_of


def level(n, b):
    center = floor(u_of(b) * (2*n-1))
    candidates = {max(0, min(2*n-2, center+j)) for j in (-1, 0, 1, 2)}
    return min(candidates, key=lambda m: (lattice_objective(F(m, 2), n, b), m))


def cutoff(b):
    return ceil(F(5, 2) + 3*(b+2)/u_of(b))


def period(b):
    u = u_of(b)
    rates = [u/t for t in triangles(b)] + [F(0)]
    bluff_rates = [F(s, s+2)*(rates[s-1]-rates[s]) for s in range(1, b+1)]
    return lcm(u.denominator, *(v.denominator for v in rates+bluff_rates))


def balanced_counts(n, b, m):
    """Test each choice of value-bet tie and the optional last bluff."""
    high_counts = []
    for t in triangles(b):
        # Count nonnegative k with t(2k+1) < m, allowing equality as a choice.
        strict = (m+t-1)//(2*t)
        ties = (m % (2*t) == t)
        high_counts.append((strict, strict+1) if ties else (strict,))
    low_min = n-1-m//2
    low_max = low_min+int(m % 2 == 0)
    for highs in product(*high_counts):
        highs = (*highs, 0)
        bluffs = [F(s*(highs[s-1]-highs[s]), s+2) for s in range(1, b+1)]
        if all(x.denominator == 1 for x in bluffs) and low_min <= sum(bluffs) <= low_max:
            return True
    return False


def best_reply_menus(n, b, m):
    """List all maximizing actions at each rank against the scalar defense."""
    menus = []
    for k in range(n):
        gains = [F(0)]
        for s in range(1, b+1):
            count = F(m, s+2)
            gains.append(max(2*k-(s+2)*count, -s*k, s*(count-1-2*k)))
        best = max(gains)
        menus.append(tuple(s for s, val in enumerate(gains) if val == best))
    return menus


def guarantee(plan, b):
    """Sum terminal returns against Player 2's best response to the pure plan."""
    score = sum(2*k for k, s in enumerate(plan) if s)
    for s in range(1, b+1):
        total = plan.count(s)
        above = 0
        for a in plan:
            below = total-above-(a == s)
            score += min(0, s*above-(s+2)*below)
            above += (a == s)
    return score


def small_exact(n, b, m):
    value = lattice_objective(F(m, 2), n, b)
    if value.denominator != 1:
        return False
    return any(guarantee(plan, b) == value for plan in product(*best_reply_menus(n, b, m)))


def pure(n, b):
    if n < 2 or b < 1:
        raise ValueError("Require deck size at least two and positive integer cap.")
    m = level(n, b)
    return balanced_counts(n, b, m) if m >= 6*(b+2) else small_exact(n, b, m)


def classification(b):
    start, d = cutoff(b), period(b)
    residues = {n % d for n in range(start, start+d) if pure(n, b)}
    exceptions = [n for n in range(2, start) if pure(n, b) != (n % d in residues)]
    return d, sorted(residues), exceptions


def check():
    d, residues, exceptions = classification(2)
    assert d == 41 and residues == [0, 1, 2, 16, 17, 18, 24, 25, 26, 40]
    assert exceptions == []
    d3, r3, e3 = classification(3)
    assert (d3, len(r3), e3) == (517, 28, [])
    assert classification(4) == (519, [0, 1, 2, 165, 355, 518], [])
    for b in (1, 2, 3):
        for n in range(2, 8):
            value = lattice_objective(F(level(n, b), 2), n, b)
            best = max(guarantee(plan, b) for plan in product(range(b+1), repeat=n))
            assert pure(n, b) == (best == value)
        for n in range(cutoff(b), cutoff(b)+10):
            m = level(n, b)
            assert m >= 6*(b+2)
            assert balanced_counts(n, b, m) == small_exact(n, b, m)
            assert pure(n, b) == pure(n+period(b), b)
    print("Cap two residues:", residues)
    print("Cap two exceptional decks:", exceptions)
    return exceptions


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cap", type=int, help="integer cap to classify")
    parser.add_argument("--deck", type=int, help="test one deck at the specified cap")
    args = parser.parse_args()
    if args.cap is None:
        if args.deck is not None:
            parser.error("--deck requires --cap")
        check()
    elif args.cap < 1:
        parser.error("--cap must be positive")
    elif args.deck is None:
        d, rs, exc = classification(args.cap)
        print("Period:", d, "\nResidues:", rs, "\nExceptions:", exc)
    else:
        print(pure(args.deck, args.cap))
