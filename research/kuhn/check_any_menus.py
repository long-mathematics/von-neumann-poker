"""Reproduce the exact independent-menu checks. Python 3.10+.
Optionally pass --lp to compare against the unrestricted numerical minimax LP (SciPy).
"""

import sys
from fractions import Fraction as Q
from itertools import combinations
from random import Random

from kuhn_any_menus import g, menu, peak, solve
from kuhn_menu import three_cards


def unrestricted(n, A, R):
    """Uncompressed P2 LP. Each card can call independently against each opening.
    P2's bet probabilities are unrestricted subject to the simplex on each card.
    Per-reply auxiliary variables let P1 decide separately after every wager.
    """
    import numpy as np
    from scipy.optimize import linprog

    A, R = sorted(A), sorted(R)
    m = n - 1
    na, nz = len(A), len(R)
    C = n * na
    E = n * nz
    Q0 = C + 2 * E
    count = Q0 + n
    rows = []
    rhs = []

    def row(upper):
        v = np.zeros(count)
        rows.append(v)
        rhs.append(upper)
        return v

    for i in range(n):
        for j, a in enumerate(A):
            v = row(-m)
            v[n * j : n * j + i] = a
            v[n * j + i + 1 : n * j + n] = -a - 2
            v[Q0 + i] = -1
        simplex = row(1)
        check = row(m - 2 * i)
        check[Q0 + i] = -1
        for j, z in enumerate(R):
            k = C + j * n
            simplex[k + i] = 1
            check[k + i + E] = 1
            fold = row(0)
            call = row(0)
            fold[k + i + E] = call[k + i + E] = -1
            fold[k : k + i] = -2
            call[k : k + i] = z
            call[k + i + 1 : k + n] = -z
    obj = np.zeros(count)
    obj[Q0:] = 1
    res = linprog(obj, rows, rhs, bounds=[(0, 1)] * (C + E) + [(None, None)] * (E + n))
    if not res.success:
        raise RuntimeError(res.message)
    return res.fun / (n * m)


def check_cases(lp):
    # Each solve() internally verifies the entire strategies by original game payoffs.
    grid = menu("1/4,1,2,5")
    subsets = [s for j in range(5) for s in combinations(grid, j)]
    count = 0
    for n in range(2, 7):
        for A in subsets:
            for R in subsets:
                v, x, y = solve(n, A, R)
                if n == 2 or (not A and not R):
                    assert v == 0
                if n == 3 and A == R and len(A) == 1:
                    b = A[0]
                    assert v == -b * min(b, max(2 - b, 0)) / (6 * (b + 2))
                if not A:
                    assert v <= 0
                if not R:
                    assert v >= 0
                if R and not A:
                    assert solve(n, R, [])[0] == -v
                if lp:
                    assert abs(float(v) - unrestricted(n, A, R)) < 1e-8, (n, A, R)
                count += 1
    print("All subset pairs including empty menus:", count, flush=True)
    rng = Random(20261213)
    for _ in range(120):
        n = rng.randint(3, 13)
        A, R = [
            menu(Q(rng.randint(1, 65), rng.randint(1, 20)) for _ in range(rng.randint(1, 6)))
            for j in range(2)
        ]
        v, x, y = solve(n, A, R)
        if lp:
            assert abs(float(v) - unrestricted(n, A, R)) < 1e-8, (n, A, R)
        for M in (A, R):
            w, k = rng.randint(0, 40), rng.randint(0, 40)
            a = peak(M, w, k)
            assert 2 * w * g(a) - a * k == max(2 * w * g(z) - z * k for z in M)
    print("Seeded rational games:", 120, flush=True)
    if lp:
        print("Numerical unrestricted LP comparisons:", count + 120)
    grid = menu("1/10,1/2,4/5,1,3,7")
    sets = [s for k in range(1, 4) for s in combinations(grid, k)]
    for A in sets:
        for R in sets:
            assert solve(3, A, R)[0] == three_cards(A, R)[0]
    print("Exact three-card planar comparisons:", len(sets) ** 2)
    assert solve(3, "1/10,1,2", "2")[0] == Q(7, 180)
    assert solve(14, "29/5", "29/5")[0] == Q(-471, 5915)
    v, x, y = solve(8, "3/4,1,3", "1/4,1/2,3/4,1,2,3")
    assert v == Q(-427949, 9720480)
    A, R = list(x["open"]), list(y["bet"])
    print("Eight-card value:", v)
    # Losses reported in the table on page 6, ordered by increasing size.
    opening_losses = [Q(752911, 33049632), Q(143, 88368), Q(352013, 29161440)]
    reply_losses = [
        Q(11293, 16127160), Q(3172, 29870225), Q(5573, 10125500),
        Q(114203, 65613240), Q(1, 2630), Q(29803, 7327180),
    ]
    for a, expected in zip(A, opening_losses, strict=True):
        assert sum(x["open"][a]) > 0
        loss = v - solve(8, [t for t in A if t != a], R)[0]
        assert loss == expected > 0
        print("Delete opening", a, "P1 loss", loss)
    for z, expected in zip(R, reply_losses, strict=True):
        assert sum(e * (sum(x["check"]) - x["check"][i]) for i, e in enumerate(y["bet"][z])) > 0
        loss = solve(8, A, [t for t in R if t != z])[0] - v
        assert loss == expected > 0
        print("Delete post-check bet", z, "P2 loss", loss)
    print("All checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Tests require assertions.")
    if sys.argv[1:] not in ([], ["--lp"]):
        sys.exit(__doc__)
    check_cases("--lp" in sys.argv)
