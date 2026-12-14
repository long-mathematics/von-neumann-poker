"""Opening-menu extension. Put kuhn_structure.py and kuhn.py beside this file.
Only the first player has extra opening sizes. After a check the bet remains b.
Use --test for the standard-library checks, --test-lp to include SciPy comparisons.
"""

from fractions import Fraction as Q

from kuhn_structure import faces, params


def opening_floor(n, a, c):
    """Smallest payoff at rank c compatible with deterring the lowest rank."""
    m = n - 1
    r = n - c
    z = 2 * m / (2 + a)
    return m - (2 + a) * min(z, r) + a * max(0, z - r - 1)


def larger_cap(n, b):
    b, g, h, mu, u, v, M = params(n, b)
    case = faces(n, b)[0]
    if case in ("zero-edge", "over"):
        return Q(0)
    H = n - v + 1 if case in ("gap", "left") else h
    return b * ((1 + g) * H - 1)


def larger_harmless(n, b, a):
    b = params(n, b)[0]
    a = Q(a)
    if a < b:
        raise ValueError("The constant-time test requires a >= b.")
    return a * (2 * (n - 1) / (2 + a) - 1) <= larger_cap(n, b)


def caps(n, b):
    """Endpoints of the line segment of all rankwise payoffs against optimal P2."""
    b, g, h, mu, u, v, M = params(n, b)
    case = faces(n, b)[0]
    m = n - 1

    def row(c, t):
        S = 2 * c - n - 1
        if case in ("over", "zero-edge"):
            if c == 1:
                return -m
            return S + (b if c == n else -2) * t
        if case in ("small", "small-edge"):
            if c == 1:
                return -m
            if c == 2:
                return S - 2 * g * (n - 2)
            return opening_floor(n, b, c)
        if c <= u:
            return -m
        if c < v:
            return S - 2 * g * t
        if c == v:
            return S - 2 * g * t + b * (t - n + v)
        return S + b * ((1 + g) * t - 1 - 2 * (n - c))

    lo, hi = {
        "zero-edge": (0, g),
        "over": (0, 0),
        "left": (h, n - v + 1),
        "gap": (n - v + 1, n - v + 1),
    }.get(case, (h, h))
    return [(row(c, lo), row(c, hi)) for c in range(1, n + 1)]


def witness(n, b, extra):
    """Empty tuple if value unchanged. Otherwise one or two sufficient new sizes."""
    endpoints = caps(n, b)
    low, high = Q(0), Q(1)
    lbet = hbet = None
    for a in extra:
        if isinstance(a, float) or Q(a) <= 0:
            raise ValueError("Use exact positive sizes.")
        a = Q(a)
        for c, (p, q) in enumerate(endpoints, 1):
            z = opening_floor(n, a, c)
            if z > max(p, q):
                return (a,)
            if z <= min(p, q):
                continue
            r = Q(z - p, q - p)
            if q > p and r > low:
                low, lbet = r, a
            if q < p and r < high:
                high, hbet = r, a
            if low > high:
                return tuple(dict.fromkeys((lbet, hbet)))
    return ()


def lp(n, b, extra):
    """Independent numerical minimax LP with every opening size a separate action."""
    import numpy as np
    from scipy.optimize import linprog

    b = float(b)
    bets = [b] + [float(Q(a)) for a in extra]
    N = n * (2 + len(bets))
    obj = np.zeros(N)
    obj[-n:] = 1
    R = []
    rhs = []
    for c in range(n):
        for t, a in enumerate(bets):
            r = np.zeros(N)
            r[-n + c] = -1
            r[t * n : t * n + c] = a
            r[t * n + c + 1 : (t + 1) * n] = -(2 + a)
            R.append(r)
            rhs.append(1 - n)
        for k in range(2):
            r = np.zeros(N)
            r[-n + c] = -1
            r[N - 2 * n : N - 2 * n + c] = b if k else -2
            if k:
                r[N - 2 * n + c + 1 : N - n] = -b
            R.append(r)
            rhs.append(n - 1 - 2 * c)
    ans = linprog(obj, R, rhs, bounds=[(0, 1)] * (N - n) + [(None, None)] * n)
    assert ans.success
    return ans.fun


def three_cards(openings, replies):
    """Exact equilibrium for any two finite nonempty positive menus.
    Returns (per-deal value, P1 strategy, P2 strategy). For each size, each vector
    is in low-to-high order. P1 check_calls are joint realization probabilities.
    """
    A = sorted(set(map(Q, openings)))
    R = sorted(set(map(Q, replies)))
    if not A or not R or min(A + R) <= 0:
        raise ValueError("Need two positive menus.")
    d = min(Q(2), A[0])
    a = max(A, key=lambda z: z * (2 - z) / (2 + z))
    f = max(Q(0), a * (2 - a) / (2 + a))
    points = [(Q(0), Q(0), None)] + [(z / (2 + z), z * z / (2 + z), z) for z in R]
    choices = []
    corners = {(Q(p), Q(q)) for p in range(2) for q in range(2)}
    for (x, y, i), (X, Y, j) in zip(points, points[1:]):
        ratio = 2 * (X - x) / (Y - y)
        corners.add((min(ratio, Q(1)), min(1 / ratio, Q(1))))
        for t in [Q(0), Q(1), (f - y) / (Y - y), (d / 2 - x) / (X - x)]:
            if 0 <= t <= 1:
                W = max(f, y + t * (Y - y)) - min(d, 2 * (x + t * (X - x)))
                choices.append((W, {i: 1 - t, j: t}))
    W, u = min(choices, key=lambda z: z[0])

    def guaranteed(p, q):
        # Concavity puts the maximum cost at one of the two ranks of the
        # sorted menu bracketing the slope. A direct scan suffices here.
        return (1 - p) * f - (1 - q) * d - max(2 * q * x - p * y for x, y, i in points)

    p, q = max(corners, key=lambda pair: guaranteed(*pair))
    if not f:
        p = Q(1)
    if d == 2:
        q = Q(1)
    assert guaranteed(p, q) == W
    opens = {z: [0, 0, 0] for z in A}
    opens[a][0] = (1 - p) * a / (2 + a)
    opens[a][2] = 1 - p
    opens[A[0]][1] = 1 - q
    cc = {z: [0, max(0, (2 * q - z * p) / (2 + z)), p] for z in R}
    calls = {z: [min(1, max(0, 4 / (2 + z) - r)) for r in (2, 1, 0)] for z in A}
    bets = {z: [u.get(z, 0) * z / (2 + z), 0, u.get(z, 0)] for z in R}
    return W / 6, dict(opens=opens, check_calls=cc), dict(calls=calls, bets=bets)


def check_three(A, R):
    """Verify both bounds against unrestricted actions, including size-specific calls."""
    v, x, y = three_cards(A, R)
    calls, bets = y["calls"], y["bets"]
    check = [1 - sum(row) for row in zip(*x["opens"].values())]
    assert all(min(row) >= 0 for row in x["opens"].values())
    assert all(0 <= p <= c for row in x["check_calls"].values() for p, c in zip(row, check))
    assert all(0 <= p <= 1 for v0 in calls.values() for p in v0)
    assert all(sum(r) <= 1 and min(r) >= 0 for r in zip(*bets.values()))
    lower = upper = 0
    for i in range(3):
        upper += max(
            [2 + z * sum(c[:i]) - (2 + z) * sum(c[i + 1 :]) for z, c in calls.items()]
            + [
                2 * i
                - 2
                + sum(
                    max(-2 * sum(e[:i]), z * (sum(e[:i]) - sum(e[i + 1 :])))
                    for z, e in bets.items()
                )
            ]
        )
        for a in calls:
            ps = x["opens"][a]
            lo, hi = sum(ps[:i]), sum(ps[i + 1 :])
            lower += min(lo + hi, (hi - lo) * (1 + a))
        actions = [sum(check[i + 1 :]) - sum(check[:i])]
        for z, K in x["check_calls"].items():
            F = [c - k for c, k in zip(check, K)]
            actions.append(
                (sum(K[i + 1 :]) - sum(K[:i])) * (1 + z) - sum(F[i + 1 :]) - sum(F[:i])
            )
        lower += min(actions)
    assert lower == upper == v * 6, (A, R, lower, upper, v * 6)
    return v


def regression(include_lp=False):
    from kuhn import formula

    if not __debug__:
        raise RuntimeError("Run without -O")
    from itertools import combinations

    stakes = [Q(1, 10), Q(1, 2), Q(1), Q(3, 2), Q(2), Q(5, 2), Q(4), Q(7)]
    menus = [s for k in range(1, 4) for s in combinations(stakes, k)]
    for A in menus:
        for R in menus:
            check_three(A, R)
    print("Exact three-card menu pairs:", len(menus) ** 2)
    # The two added sizes help together, although each alone leaves value zero.
    extra = [Q(1), Q(1, 10)]
    assert all(not witness(3, 2, [a]) for a in extra)
    assert set(witness(3, 2, extra)) == set(extra)
    assert check_three([2, *extra], [2]) == Q(7, 180)
    count = larger = improved = 0
    for n in range(3, 18):
        for b in {
            Q(1, 4),
            Q(1, 2),
            Q(1),
            Q(3, 2),
            Q(2),
            Q(3),
            Q(29, 5),
            Q(1, n - 2),
            Q(2 * (n - 2)),
            Q(2 * n),
            Q(2 * (n - 5), 3) if n >= 12 else Q(7, 3),
        }:
            v = formula(n, b)[0] * n * (n - 1)
            for a in [b, b + Q(1, 10), b + 1, 2 * b, 4 * b, 2 * n, 4 * (n - 1) / (b + 2) - 2]:
                if a >= b:
                    assert larger_harmless(n, b, a) == (not witness(n, b, [a]))
                    larger += 1
            if not include_lp:
                continue
            for extra in [
                [b + 1],
                [b / 2],
                [b + 1, b * 2],
                [Q(1, 2), Q(2), Q(6)],
                [b / 2, b * 3],
            ]:
                delta = lp(n, b, extra) - float(v)
                win = witness(n, b, extra)
                assert delta >= -1e-7 and (delta > 1e-7) == bool(win), (n, b, extra, win, delta)
                count += 1
                improved += bool(win)
    if include_lp:
        print("Opening menus checked by LP:", count, "strict improvements:", improved)
    print("Exact comparisons, larger-size test vs all ranks:", larger)


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--test"]:
        regression()
    elif sys.argv[1:] == ["--test-lp"]:
        regression(include_lp=True)
    elif len(sys.argv) > 3:
        n, b = int(sys.argv[1]), Q(sys.argv[2])
        W = witness(n, b, sys.argv[3:])
        print("Strict improvement via " + ", ".join(map(str, W)) if W else "Unchanged value")
    else:
        sys.exit(__doc__)
