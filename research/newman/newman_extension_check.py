#!/usr/bin/env python3
"""Exact checks for the session's Newman-poker extensions.

Derived from Theorem 45 of Kulhia and Kuikanmaki (2026).
Priority has not been checked; no Lean verification is claimed.
Python standard library only. Run: python3 newman_extension_check.py
"""

from fractions import Fraction as F
from functools import lru_cache
from math import floor, lcm
import json
import random
import time


def triangles(b):
    return tuple((s + 1) * (s + 2) // 2 for s in range(1, b + 1))


@lru_cache(None)
def u_of(b):
    return 1 / (F(1) + sum((F(1, t * t) for t in triangles(b)), F(0)))


def phi(z):
    z = F(z)
    q = floor(z + F(1, 2))
    return 2 * q * z - q * q


def energy(x, b):
    x = F(x)
    terms = [x + F(1, 2)] + [x / t for t in triangles(b)]
    return sum(((z - floor(z + F(1, 2))) ** 2 for z in terms), F(0))


def lattice_objective(x, n, b):
    x = F(x)
    c = F(2 * n - 1, 2)
    return phi(c - x) + sum((phi(x / t) for t in triangles(b)), F(0))


def original_objective(m, n, b):
    """The paper's original Theorem 45 objective, with no hinge simplification."""
    m = F(m)
    total = F(0)
    for k in range(n):
        actions = [F(0), 2 * k - m]
        actions.extend(s * m / (s + 2) - s * (2 * k + 1)
                       for s in range(1, b + 1))
        total += max(actions)
    return total


def original_value(n, b):
    """Exact minimization over original envelope breakpoints.

    The list contains all possible changes of active action. Convexity permits
    binary search of their (unimodal) objective values.
    """
    right = F(2 * n - 2)
    points = {F(0), right}
    for k in range(n):
        points.add(F(2 * k))
        points.add(F(3 * (2 * k + 1)))
        for s in range(1, b):
            points.add(F((2 * k + 1) * (s + 2) * (s + 3), 2))
    points = sorted(x for x in points if 0 <= x <= right)
    cache = {}

    def at(i):
        if i not in cache:
            cache[i] = original_objective(points[i], n, b)
        return cache[i]

    lo, hi = 0, len(points) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if at(mid) <= at(mid + 1):
            hi = mid
        else:
            lo = mid + 1
    return at(lo)


def four_value(n, b):
    """The new four-candidate formula; returns the total over ordered deals."""
    center = u_of(b) * F(2 * n - 1, 2)
    r = floor(2 * center)
    return min(lattice_objective(F(r + j, 2), n, b)
               for j in (-1, 0, 1, 2))


def kappa(n, b):
    return four_value(n, b) - (1 - u_of(b)) * n * (n - 1)


def paper_period(b):
    u = u_of(b)
    return lcm(*[(1 - 2 * u / (s + 2)).denominator
                 for s in range(1, b + 1)])


def sufficient_bet_limit(n):
    b = 1
    while (b + 1) * (b + 2) < 6 * n:
        b += 1
    return b


def saturation_cutoff(b):
    h = F((b + 2) * (b + 3), 4)
    ssum = sum((F(floor(h / t + F(1, 2)), t)
                for t in triangles(b)), F(0))
    return 1 + floor(h) + floor(ssum)


def main():
    start = time.perf_counter()
    rng = random.Random(24840890)
    counts = dict(objective_identities=0, exact_values=0,
                  arithmetic_checks=0, saturation_checks=0)

    # Equality of objectives over the physical minimization interval.
    for n in range(2, 24):
        for b in range(1, 9):
            samples = [F(0), F(n - 1)]
            samples.extend(F(rng.randrange(8 * (n - 1) + 1), 8)
                           for _ in range(3))
            for x in samples:
                assert lattice_objective(x, n, b) == original_objective(2 * x, n, b)
                assert energy(x, b) >= (1 - u_of(b)) / 4
                counts["objective_identities"] += 1

    # The new constant-size candidate list against the original scalar problem.
    for n in range(2, 41):
        for b in range(1, 11):
            assert four_value(n, b) == original_value(n, b), (n, b)
            counts["exact_values"] += 1

    # Large deck sizes and periods, using the proved four-candidate formula.
    for b in range(2, 13):
        u = u_of(b)
        a = 1 - u
        H = lcm(*triangles(b))
        L = paper_period(b)
        assert H == lcm(*range(3, b + 3)) // 2
        assert (F(H) / u).numerator == L
        assert energy(u / 2, b) == a / 4
        assert energy(H - u / 2, b) == a / 4
        samples = [L, L + 1, L + 2, 2 * L, 2 * L + 1]
        samples.extend(rng.randrange(2, max(3, 3 * L)) for _ in range(20))
        for n in samples:
            kap = kappa(n, b)
            assert -(b + u) / 4 <= kap <= 0, (n, b, kap)
            assert (kap == 0) == (n % L in (0, 1)), (n, b, kap)
            nmirror = ((n // L) + 2) * L + 1 - n
            assert nmirror >= 2
            assert kap == kappa(nmirror, b)
            assert kap == kappa(n + L, b)
            counts["arithmetic_checks"] += 1

    # Compare both sides of each exact cutoff with the original rational solver.
    cutoff_table = []
    for b in range(1, 13):
        cutoff = saturation_cutoff(b)
        cutoff_table.append([b, cutoff])
        for n in range(max(2, cutoff - 1), cutoff + 3):
            capped = original_value(n, b)
            unlimited = original_value(n, sufficient_bet_limit(n))
            assert (capped == unlimited) == (n <= cutoff), (n, b, cutoff)
            counts["saturation_checks"] += 1

    print(json.dumps({
        "status": "All exact checks passed",
        "counts": counts,
        "saturation_cutoffs": cutoff_table,
        "seconds": round(time.perf_counter() - start, 3),
        "scope": "Checks of new formulas against Theorem 45; not Lean verification or priority audit"
    }, indent=2))


if __name__ == "__main__":
    main()
