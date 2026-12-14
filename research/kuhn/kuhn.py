"""Finite Kuhn poker with ante one. Python 3.10+, standard library only.

python3 kuhn.py 14 29/5     # n and bet, exact rational or decimal
python3 kuhn.py --test      # deterministic exact regression suite

solve(n,b) returns the per-deal value, case, and strategies from low to high.
Player 1's tuples are (open, check-call, check-fold) realization probabilities.
Player 2's tuples are (call an opening, bet after a check).
Use int, Fraction, or str for b. The mathematical proof also covers real bets.
"""

from fractions import Fraction as Q
from math import ceil, floor


def bet(b):
    if isinstance(b, float):
        raise TypeError("Use an exact fraction or a decimal string.")
    b = Q(b)
    if b <= 0:
        raise ValueError("bet must be positive")
    return b


def cutoff(b):
    """Least N >= 3 with the baseline value correct for every n >= N."""
    b = bet(b)
    if b <= 1:
        return 2 + ceil(1 / b)
    k = ceil(b / 4)
    m = ceil((1 + b) * k) - 1
    if m <= (b + 3) * k - 2 - b / 2:
        k -= 1
    return max(3, 1 + ceil((1 + b) * k))


def baseline_sum(n, b):
    """Theorem 2 of Kulhia and Kuikanmäki, extrapolated, summed over deals."""
    b = bet(b)
    m = n - 1
    phi = b * m / ((1 + b) * (2 + b)) % 1
    psi = m / (1 + b) % 1
    return (
        -b * m * (b * n + 2) / ((1 + b) * (2 + b) ** 2) + phi * (1 - phi) + b * psi * (1 - psi)
    )


def formula(n, b):
    """Constant number of arithmetic operations, no deck construction."""
    b = bet(b)
    if not isinstance(n, int) or n < 3:
        raise ValueError("n must be an integer >= 3")
    m = n - 1
    g = b / (2 + b)
    h = m / (1 + b)
    k = floor(h) + 1
    r = (b + 3) * k - 2 - b / 2
    w = baseline_sum(n, b)
    if b * (m - 1) <= 1:
        return (w - b * g * (h - m + 1)) / (n * m), "small"
    if b >= 2 * (m - 1):
        return Q(0), "zero"
    if m > r:
        return (w - 2 * g * (m - r) * (k - h)) / (n * m), "interval"
    return w / (n * m), "regular"


def clip(z):
    return min(Q(1), max(Q(0), z))


def solve(n, b):
    b = bet(b)
    value, case = formula(n, b)
    m = n - 1
    g = b / (b + 2)
    h = m / (1 + b)
    i, j = floor(g * h), floor(h)
    lam = 2 * m / (b + 2)
    cards = range(1, n + 1)
    if case == "zero":
        x = [(0, int(c == n), int(c != n)) for c in cards]
        y = [(int(c == n), 0) for c in cards]
    elif case == "small":
        a = g * (m - 1)
        x = [(a, 0, 1 - a), (0, 1 - g, g)] + [(1, 0, 0)] * (m - 1)
        y = [(clip(lam - n + c), a if c == 1 else int(c > 2)) for c in cards]
    else:
        if case == "interval":
            H = j + 1
            p, s, t = 0, n - 2 * (n - H) / (b + 2), n
        else:
            H = h
            s = i + 1 + b * (m - i - j - Q(1, 2)) / (1 + b)
            t = 2 * (n - j) - 1 - s
            p = g * (n - t)
        x, y = [], []
        for c in cards:
            left, mid, right = (clip(u - c + 1) for u in (p, s, t))
            x.append((left + 1 - right, right - mid, mid - left))
            y.append((clip((1 + g) * H - n + c), clip(g * H - c + 1) + clip(H - n + c)))
    return value, case, x, y


def check(n, b):
    """Evaluate both best-reply bounds independently using integer payoffs."""
    from math import lcm

    b = bet(b)
    v, case, x, y = solve(n, b)
    assert len(x) == len(y) == n
    D = lcm(*(p.denominator for row in x + y for p in row))
    a, d = b.numerator, b.denominator

    def scaled(rows):
        return [tuple(p.numerator * (D // p.denominator) for p in row) for row in rows]

    rows = [u + v2 for u, v2 in zip(scaled(x), scaled(y))]
    hi = list(map(sum, zip(*rows)))
    lo = [0] * 5
    lower = upper = 0
    for c, row in enumerate(rows, 1):
        B, K, F, C, E = row
        assert min(row) >= 0 and max(row) <= D and B + K + F == D
        hi = [u - p for u, p in zip(hi, row)]
        bm, km, fm, cm, em = lo
        bp, kp, fp, cp, ep = hi
        # P1 best response to P2 at rank c.
        showdown = (2 * c - n - 1) * d
        upper += max(
            (n - 1) * d * D + a * cm - (2 * d + a) * cp,
            showdown * D + a * (em - ep),
            showdown * D - 2 * d * em,
        )
        # P2 best response to P1 at rank c. Fold/call and check/bet
        # are independent choices at the two information sets.
        lower += min(d * (bp + bm), (d + a) * (bp - bm))
        lower += min(d * (kp + fp - km - fm), (d + a) * (kp - km) - d * (fp + fm))
        lo = [u + p for u, p in zip(lo, row)]
    assert lower == upper == v * (n * (n - 1) * d * D), (n, b, case, lower, upper, v)
    w = baseline_sum(n, b)
    assert (v * n * (n - 1) == w) == (
        not (
            b * (n - 2) < 1
            or b > 2 * (n - 2)
            or any(
                (b + 3) * k - 2 - b / 2 < n - 1 < (1 + b) * k
                for k in range(1, min(n, ceil(b / 4) + 1))
            )
        )
    ), (n, b)
    return case


def regression():
    from collections import Counter

    if not __debug__:
        raise RuntimeError("Run tests without -O")
    grid = {Q(p, q) for q in range(1, 10) for p in range(1, 10 * q + 1)}
    grid.update([Q(1, 97), Q(1, 50), Q(29, 5), Q(25, 2), Q(45, 2), Q(40)])
    # Both endpoints of failure intervals, including integer ties,
    # plus perturbations on either side.
    for k in range(1, 6):
        for m in range(max(2, (4 * k - 3) * k), (4 * k + 1) * k + 2):
            for r in (Q(m, k) - 1, Q(2 * (m + 2 - 3 * k), 2 * k - 1)):
                grid.update(r + e for e in (0, Q(1, 1000), -Q(1, 1000)) if r + e > Q(1, 10))
    counts = Counter()
    for b in sorted(grid):
        N = cutoff(b)
        last = 2
        for n in range(
            3, max(16, N + 3, ceil(4 + b + 2 / b), ceil(3 + 3 * b / 2 + b * b / 4)) + 1
        ):
            counts[check(n, b)] += 1
            if formula(n, b)[0] * n * (n - 1) != baseline_sum(n, b):
                last = n
        assert last + 1 == N, (b, N, last)
    print("Exact checks passed:", sum(counts.values()), "games,", len(grid), "bets")
    print(dict(counts))


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--test"]:
        regression()
    elif len(sys.argv) == 3:
        n, b = int(sys.argv[1]), bet(sys.argv[2])
        value, case, x, y = solve(n, b)
        check(n, b)
        print(
            "case",
            case,
            "value",
            value,
            "baseline",
            baseline_sum(n, b) / (n * (n - 1)),
            "cutoff",
            cutoff(b),
        )
        print("card open check-call check-fold | call bet-after-check")
        for c, (u, w) in enumerate(zip(x, y), 1):
            print(c, *u, "|", *w)
    else:
        sys.exit(__doc__)
