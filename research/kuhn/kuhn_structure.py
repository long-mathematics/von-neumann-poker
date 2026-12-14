"""Exact structure of optimal play in finite Kuhn poker. Python 3.10+, standard library.
Run python3 kuhn_structure.py 14 29/5 or python3 kuhn_structure.py --test.
Arguments use n >= 3 and a positive rational (int, Fraction, or string).
The equations and dimension checks here do not import the value solver.
"""

from fractions import Fraction as Q
from itertools import product
from math import ceil, floor, gcd


def params(n, b):
    if isinstance(b, float):
        raise TypeError("Use a decimal string or Fraction.")
    b = Q(b)
    if not isinstance(n, int) or n < 3 or b <= 0:
        raise ValueError("n >= 3 and b > 0 required")
    m = n - 1
    g = b / (2 + b)
    h = m / (1 + b)
    mu = g * h
    u, v = 1 + floor(mu), n - floor(h)
    return b, g, h, mu, u, v, v - u - 1


def face_cutoff(b):
    b = params(3, b)[0]
    if b <= 1:
        return 2 + ceil(1 / b)
    k = ceil(b / 4)
    if ceil((1 + b) * k) - 1 < (b + 3) * k - 2 - b / 2:
        k -= 1
    return 1 + ceil((1 + b) * k)


def faces(n, b):
    """Case, affine dimension for Player 1, affine dimension for Player 2."""
    b, g, h, mu, u, v, M = params(n, b)
    if b > 2 * (n - 2):
        return "over", 2, 2
    if b == 2 * (n - 2):
        return "zero-edge", 0, n + 2
    if b * (n - 2) < 1:
        return "small", 0, 1
    if b * (n - 2) == 1:
        return "small-edge", n - 2, 0
    E = M - b / 2 - (1 + b) * floor(h)
    if E >= 0:
        return ("left" if not E else "gap"), M - 1, n + int(E == 0)
    return "ordinary", n - 4 + 2 * (mu % 1 == 0) + 2 * (h % 1 == 0), M


def pure_test(m, b):
    """Periodic P1 test extended to all integer m=n-1; certificate (d,H) or None."""
    b = Q(b)
    g = b / (b + 2)
    h = m / (1 + b)
    mu = g * h
    j = floor(h)
    M = m - floor(mu) - j - 1
    for d in range(3 if h == j else 1):
        H = ceil((2 * M - b + (2 + b) * d) / (2 + 2 * b))
        A = (2 + 2 * b) * H + b - 2 * M - (2 + b) * d
        if A <= 2 * (mu % 1 == 0) and g * (j - H) % 1 == 0:
            return d, H
    return None


def pure(n, b):
    """Return pure optimal plans or None separately for each seat; low ranks first."""
    b, g, h, mu, u, v, M = params(n, b)
    j = floor(h)
    if b >= 2 * (n - 2):
        return "F" * (n - 1) + "K", [(int(c == n), 0) for c in range(1, n + 1)]
    y = x = None
    if h == j and mu % 1 == 0:
        y = [(int(c > n - j - mu), int(c <= mu or c > v)) for c in range(1, n + 1)]
    cert = pure_test(n - 1, b)
    if cert is not None:
        d, H = cert
        low = int(g * (j - H))
        x = "B" * low + "F" * (u - low + M - H + d) + "K" * (2 * H - d + 1) + "B" * (j - H)
        assert len(x) == n
    return x, y


def residues(b):
    """Least eventual period and sorted residue classes of n, for P1, P2 and both.
    Use pure(n,b) directly near the zero regime. O(c) candidates, g=a/c.
    """
    b, g, *_ = params(3, b)
    a, c = g.numerator, g.denominator
    D, S = c - a, c + a
    e = gcd(D, S)
    L = c * c * (S // e)
    P = L // c
    invD = pow(D, -1, c * c)
    invS = pow(S // e, -1, D // e)
    invC = pow(c * c, -1, D // e)

    def lift(t, R):
        j0 = (-R * invD) % (c * c)
        j1 = (-(t // e) * invS) % (D // e)
        j = j0 + c * c * (((j1 - j0) * invC) % (D // e))
        return ((S * j + t) // D + 1) % L

    joint = [lift(0, 0)]
    if b <= 2:
        joint.append(lift(0, -c))
    wins = set(joint)
    for t in range(0, S, e):
        for d in range(1 if t else 3):
            for r in range(3):
                z = c * (1 - d) - D * r - t
                f = S * (c * (1 - d) + S * r) - D * t
                if z % 2 == 0 and 0 < f < 2 * c * S:
                    wins.add(lift(t, z // 2))
    joint = sorted(joint)
    return (L, sorted(wins)), (P, [1]), ((P, [1]) if b == 2 else (L, joint))


def best(n, b, x, y):
    """Per-card plan payoffs, and P2 changes to P1's payoff. Strictly higher/lower sums."""
    totals = list(map(sum, zip(*(s + t for s, t in zip(x, y)))))
    lo = [0] * 5
    w = []
    z = []
    for c, (s, t) in enumerate(zip(x, y), 1):
        row = s + t
        hi = [r - p - q for r, p, q in zip(totals, lo, row)]
        bm, km, fm, cm, em = lo
        bp, kp, fp, cp, ep = hi
        w.append(
            (
                n - 1 + b * cm - (2 + b) * cp,
                2 * c - n - 1 + b * (em - ep),
                2 * c - n - 1 - 2 * em,
            )
        )
        z.append((b * bp - (2 + b) * bm, b * (kp - km) - 2 * fp))
        lo = [p + q for p, q in zip(lo, row)]
    return w, z


def strict(x, y, b):
    """Every unused plan or binary choice has strictly positive regret."""
    w, z = best(len(x), b, x, y)
    for s, ws, t, zs in zip(x, w, y, z):
        if min(s) < 0 or sum(s) != 1 or min(t) < 0 or max(t) > 1:
            return False
        if any((p > 0) != (v == max(ws)) for p, v in zip(s, ws)):
            return False
        if any((p > 0) != (v <= 0) or (p < 1) != (v >= 0) for p, v in zip(t, zs)):
            return False
    return True


def interior(n, b):
    """Relative-interior pair (B,K,F), (call,bet) low to high. Exact fractions."""
    b, g, h, mu, u, v, M = params(n, b)
    case = faces(n, b)[0]
    j = n - v
    lam = (1 + g) * h

    def top(c, t):
        return max(0, min(1, t - n + c))

    def blocks(c, H):
        return top(n + 1 - c, g * H) + top(c, H)

    eps = Q(1, 4)
    while True:
        x = []
        y = []
        for c in range(1, n + 1):
            if case == "over":
                B, K = 0, 0
                if c == n:
                    K = (1 + lam) / 2
                    B = (1 - K) / 2
                C, E = ((1 + lam) / 2, Q(1, 2)) if c == n else (0, 0)
            elif case == "zero-edge":
                B, K = 0, int(c == n)
                C = 1 - eps / 2 if c == n else eps
                E = g / 4 if c == 1 else Q(1, 2) if c == n else 0
            elif case.startswith("small"):
                p = eps if case == "small-edge" else 0
                B, K = (
                    (g * j * (1 - p), 0)
                    if c == 1
                    else (0, 1 - g - g * j * p)
                    if c == 2
                    else (1 - p, p)
                )
                C = top(c, lam)
                E = g * j if c == 1 else (lam - (1 + g) * j) / 2 if c == 2 else 1
            elif case in ("gap", "left"):
                k = j + 1
                H = k if case == "gap" else (h + k) / 2
                T = 2 * (n - k) / (b + 2)
                B = 0
                K = 0 if c <= k else 1 if c >= v else (T - k) / M
                C = (1 - eps) * top(c, (lam + (1 + g) * H) / 2) + eps / 2
                E = blocks(c, H)
            else:
                e = eps if mu % 1 == 0 else 0
                f = eps if h % 1 == 0 else 0
                X = (2 * M - b + (2 + b) * f + e - b * e - f) / (2 + 2 * b)
                H = X + e + f / b
                low = g * (j - H) / u
                if c <= u:
                    B, K = low, e if c == u else 0
                elif c < v:
                    B, K = 0, X / M
                elif c == v:
                    B, K = 0, 1 - f
                else:
                    B, K = 1 - H / j, H / j
                C = (
                    0
                    if c <= u
                    else 1
                    if c > v
                    else (1 - eps) * top(c, lam) + eps * (lam - j) / (v - u)
                )
                E = blocks(c, h)
            x.append((B, K, 1 - B - K))
            y.append((C, E))
        if strict(x, y, b):
            return x, y
        eps /= 2
        if eps.denominator.bit_length() > 50 + 4 * (
            b.numerator.bit_length() + b.denominator.bit_length() + n.bit_length()
        ):
            raise ArithmeticError((case, n, b))


def dimensions(x, y, b):
    """Exact nullities from supports. Uses neither the dimension formulas nor floor parameters."""
    rows = []
    for i, (C, E) in enumerate(y):
        for p in range(2):
            if 0 < y[i][p] < 1:
                rows.append((i, p))
    cols = []
    for i, s in enumerate(x):
        active = [p for p in range(3) if s[p]]
        cols.extend((i, p, active[0]) for p in active[1:])

    # Restricted payoff cross-differences. The two systems are transposes.
    def coefficient(i, p, j, q):
        if i == j:
            return 0
        if not p:
            return (b if j > i else -b - 2) if q == 0 else 0
        if q == 1:
            return b if j > i else -b
        return -2 if q == 2 and j > i else 0

    piv = {}
    for i, p in rows:
        row = [Q(coefficient(i, p, j, q) - coefficient(i, p, j, r)) for j, q, r in cols]
        for k in range(len(cols)):
            if not row[k]:
                continue
            if k not in piv:
                piv[k] = [v / row[k] for v in row]
                break
            row = [v - row[k] * u for v, u in zip(row, piv[k])]
    return len(cols) - len(piv), len(rows) - len(piv)


def regression():
    """Exact tests. Cross-check with kuhn.py in the same directory."""
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    from collections import Counter

    from kuhn import formula

    counts = Counter()
    periods = 0
    games = 0
    # Enumerate whole residue periods and verify minimality by translations.
    for c in range(2, 15):
        for a in range(1, c):
            if gcd(a, c) > 1:
                continue
            b = Q(2 * a, c - a)
            (L, r1), (P, r2), (J, r12) = residues(b)
            periods += 1
            A = set(r1)
            for m in range(L):
                games += 1
                assert ((m + 1) % L in A) == (pure_test(m, b) is not None), (b, m)
                assert ((m + 1) % J in r12) == ((m + 1) % L in A and (m + 1) % P in r2)
            for length, rs in ((L, r1), (P, r2), (J, r12)):
                assert all({(r + k - 1) % length for r in rs} != set(rs) for k in rs if k != 1)
    # Include exact parameter boundaries, plus a regular fraction grid.
    grid = {Q(i, j) for j in range(1, 7) for i in range(1, 8 * j + 1)}
    for n in range(3, 33):
        m = n - 1
        bets = grid | {Q(1, n - 2), Q(2 * (n - 2)), Q(2 * n)}
        for k in range(1, 6):
            for r in [Q(m, k) - 1, Q(2 * (m - 3 * k + 2), 2 * k - 1)]:
                if r > 0:
                    bets.update((r, r + Q(1, 100), r - Q(1, 100)))
        for b in bets:
            name, dx, dy = faces(n, b)
            counts[name] += 1
            x, y = interior(n, b)
            assert dimensions(x, y, b) == (dx, dy), (n, b, name, dx, dy)
            v = formula(n, b)[0] * n * m
            assert sum(map(max, best(n, b, x, y)[0])) == v
            plan, resp = pure(n, b)
            if plan:
                xx = [tuple(int(p == s) for s in "BKF") for p in plan]
                w, z = best(n, b, xx, y)
                assert all(sum(p * q for p, q in zip(s, o)) == max(o) for s, o in zip(xx, w))
                assert all(
                    p * t == min(0, t) for row, vals in zip(y, z) for p, t in zip(row, vals)
                )
            if resp:
                assert sum(map(max, best(n, b, x, resp)[0])) == v
            if n == face_cutoff(b) - 1:
                assert name not in ("ordinary", "small-edge")
            if n >= face_cutoff(b):
                assert name in ("ordinary", "small-edge")
    # Exhaust all pure plans, ignoring all block structure and the equilibrium support.
    brute = 0
    for n in range(3, 8):
        m = n - 1
        for b in map(
            Q, ["1/5", "1/2", "2/3", "1", "4/3", "3/2", "2", "5/2", "3", "4", "6", "10", "14"]
        ):
            brute += 1
            a, d = b.numerator, b.denominator
            v = formula(n, b)[0] * n * m * d
            p1, p2 = pure(n, b)

            # Best opposing response to each deterministic P1 plan.
            def guarantee(s):
                B, K, F = map(s.count, range(3))
                bm = km = fm = score = 0
                for p in s:
                    B -= p == 0
                    K -= p == 1
                    F -= p == 2
                    score += min(d * (B + bm), (a + d) * (B - bm))
                    score += min(d * (K + F - km - fm), (a + d) * (K - km) - d * (F + fm))
                    bm += p == 0
                    km += p == 1
                    fm += p == 2
                return score

            # Best opposing response to each deterministic P2 plan.
            def concession(s):
                C = sum(p & 1 for p in s)
                E = sum(p >> 1 for p in s)
                cm = em = score = 0
                for i, p in enumerate(s):
                    C -= p & 1
                    E -= p >> 1
                    score += max(
                        m * d + a * cm - (a + 2 * d) * C,
                        (2 * i - m) * d + a * (em - E),
                        (2 * i - m - 2 * em) * d,
                    )
                    cm += p & 1
                    em += p >> 1
                return score

            assert (max(map(guarantee, product(range(3), repeat=n))) == v) == bool(p1), (
                n,
                b,
                "p1",
            )
            assert (min(map(concession, product(range(4), repeat=n))) == v) == bool(p2), (
                n,
                b,
                "p2",
            )
    print("Exact dimensions, values and strategy checks:", sum(counts.values()), dict(counts))
    print("Full periods:", periods, "residues tested:", games, "exhaustive games:", brute)


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--test"]:
        regression()
    elif len(sys.argv) == 3:
        n, b = int(sys.argv[1]), Q(sys.argv[2])
        print("Case, P1 and P2 dimensions:", faces(n, b))
        print("Strategy cutoff:", face_cutoff(b))
        print("Pure plans (None if absent):", pure(n, b))
        if (b / (2 + b)).denominator <= 200:
            print("Eventual periods and n classes for P1, P2, both:", residues(b))
        print("Relative-interior strategies, low to high")
        print("card open check-call check-fold | call bet-after-check")
        for c, (x, y) in enumerate(zip(*interior(n, b)), 1):
            print(c, *x, "|", *y)
    else:
        sys.exit(__doc__)
