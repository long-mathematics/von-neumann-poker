"""Finite two-player Kuhn poker with independent bet menus. Python 3.10+.
Ante 1, uniform distinct ranks, no raises. Exact arithmetic, no dependencies.
Example: python3 kuhn_any_menus.py 6 1/4,1,2 1/2,3/2,4
Use '-' for an empty menu. Programmatic entry: solve(n, openings, replies).
Rows are low to high. Call masses for Player 1 are unconditional on checking.
"""

import sys
from fractions import Fraction as Q


def menu(seq):
    if isinstance(seq, str):
        seq = [] if seq == "-" else seq.split(",")
    seq = list(seq)
    if any(isinstance(a, float) for a in seq):
        raise TypeError("Use integer, string, or Fraction for exact stakes.")
    out = sorted(set(map(Q, seq)))
    if out and out[0] <= 0:
        raise ValueError("Stakes must be positive")
    return out


def g(z):
    return z / (2 + z)


def block(n, t, high=True):
    low = [max(0, min(1, t - i)) for i in range(n)]
    return low[::-1] if high else low


def simplex(cost, rows, rhs):
    """Maximize cost*x with rows*x <= rhs, x >= 0, rhs >= 0.
    Slack start, sparse rational tableau, Bland's pivot rule. Return primal
    and dual optima. Intended for exact research examples, not large LPs.
    """
    N = len(cost)
    base = [N + i for i in range(len(rhs))]
    T = [{**{j: Q(t) for j, t in row.items() if t}, N + i: Q(1)} for i, row in enumerate(rows)]
    b = list(map(Q, rhs))
    reduced = {j: Q(v) for j, v in enumerate(cost) if v}

    def eliminate(row, other, mult):
        for j, v in other.items():
            new = row.get(j, 0) - mult * v
            if new:
                row[j] = new
            else:
                row.pop(j, None)

    while True:
        j = min((c for c, w in reduced.items() if w > 0), default=None)
        if j is None:
            break
        leaving = min(
            ((b[i] / r[j], base[i], i) for i, r in enumerate(T) if r.get(j, 0) > 0),
            default=None,
        )
        if leaving is None:
            raise RuntimeError("Unbounded LP")
        _, _, i = leaving
        base[i] = j
        a = T[i][j]
        pivot = T[i] = {k: v / a for k, v in T[i].items()}
        b[i] /= a
        for k, r in enumerate(T):
            if k != i and j in r:
                b[k] -= b[i] * r[j]
                eliminate(r, pivot, r[j])
        eliminate(reduced, pivot, reduced[j])
    x = [Q(0)] * N
    for j, v in zip(base, b):
        if j < N:
            x[j] = v
    y = [-reduced.get(N + i, Q(0)) for i in range(len(b))]
    return x, y


def matrix(n, A, R):
    # Player 1's fold plan is the missing mass in each card constraint.
    columns = []
    cost = []
    balance = {}
    rows = [{} for _ in range(n)]
    for i in range(n):
        r = n - i - 1
        opts = [("protect", None, 0, 0)]
        if A:
            opts.extend([("bluff", None, 2 * r, 2), ("price", A[0], -A[0] * r, 0)])
            opts.extend(("value", a, -a * (2 * r + 1), -2 * g(a)) for a in A)
        for role, a, U, w in opts:
            j = len(columns)
            columns.append((role, i, a))
            rows[i][j] = 1
            if w:
                balance[j] = w
            cost.append(2 * i + U)
    rows.extend([balance, {j: -v for j, v in balance.items()}])
    guards = {i: j for j, (kind, i, a) in enumerate(columns) if kind == "protect"}
    for d in range(n):
        k = len(cost)
        columns.append(("cost", d, None))
        cost.append(-1)
        for z in R:
            row = {j: 2 * g(z) - z * ((i == d) + 2 * (i > d)) for i, j in guards.items()}
            row[k] = -1
            rows.append(row)
    return columns, cost, rows, [1] * n + [0] * (len(rows) - n)


def first_strategy(n, A, R, columns, x):
    opens = {a: [Q(0)] * n for a in A}
    bluff = [Q(0)] * n
    volume = {a: Q(0) for a in A}
    p = [Q(0)] * n
    for (role, i, a), w in zip(columns, x):
        if role == "bluff":
            bluff[i] = w
        if role == "protect":
            p[i] = w
        if role in ("price", "value"):
            opens[a][i] += w
        if role == "value":
            volume[a] += w * g(a)
    total = sum(bluff)
    if total:
        for a in A:
            for i in range(n):
                opens[a][i] += bluff[i] * volume[a] / total
    cc = {}
    for z in R:
        amount = sum(p) * 2 / (2 + z)
        cc[z] = [Q(0)] * n
        for i in reversed(range(n)):
            cc[z][i] = min(amount, p[i])
            amount -= cc[z][i]
    checks = [1 - sum(o[i] for o in opens.values()) for i in range(n)]
    return dict(open=opens, check=checks, check_call=cc)


def second_strategy(n, A, R, y):
    s = max(0, min(n - 1, y[n] - y[n + 1]))
    calls = {a: block(n, 2 * s / (2 + a)) for a in A}
    high = {z: [Q(0)] * n for z in R}
    # Pack the highest wagers on the highest ranks. Remove low-end overlap.
    filled = 0
    for j in reversed(range(len(R))):
        z = R[j]
        amount = sum(y[n + 2 + j :: len(R)])
        high[z] = [q - p for p, q in zip(block(n, filled), block(n, filled + amount))]
        filled += amount
    B = sum(g(z) * sum(high[z]) for z in R)
    for i in range(n):
        if B <= i:
            break
        for z in R:
            cut = min(high[z][i], (B - i) / g(z))
            high[z][i] -= cut
            B -= g(z) * cut
    bets = {}
    filled = 0
    for z in R:
        size = g(z) * sum(high[z])
        bets[z] = [
            h + q - p
            for h, p, q in zip(high[z], block(n, filled, False), block(n, filled + size, False))
        ]
        filled += size
    return dict(call=calls, bet=bets)


def bounds(n, A, R, first, second):
    """Exact independent best replies computed by direct summation over deals."""
    A, R = menu(A), menu(R)
    O, C = first["open"], first["check_call"]
    G, E = second["call"], second["bet"]
    h = first["check"]
    if set(O) != set(A) or set(G) != set(A) or set(C) != set(R) or set(E) != set(R):
        raise ValueError("Wrong menu")
    for v in [h, *O.values(), *C.values(), *G.values(), *E.values()]:
        if len(v) != n or min(v) < 0 or max(v) > 1:
            raise ValueError("Invalid probability")
    for i in range(n):
        if h[i] + sum(O[a][i] for a in A) != 1 or any(C[z][i] > h[i] for z in R):
            raise ValueError("Infeasible first strategy")
        if sum(E[z][i] for z in R) > 1:
            raise ValueError("Infeasible second strategy")
    lower = upper = Q(0)
    for i in range(n):
        others = [j for j in range(n) if j != i]
        sign = {j: 1 if i > j else -1 for j in others}
        # First player maximizes, and can choose call/fold independently per size.
        checking = sum(sign.values())
        for z in R:
            checking += max(
                sum(E[z][j] * (-1 - sign[j]) for j in others),
                sum(E[z][j] * z * sign[j] for j in others),
            )
        upper += max(
            [checking]
            + [sum((1 - G[a][j]) + G[a][j] * (1 + a) * sign[j] for j in others) for a in A]
        )
        # Second player minimizes. Here i is the second player's card.
        for a in A:
            lower += min(
                sum(O[a][j] for j in others), sum(-O[a][j] * (1 + a) * sign[j] for j in others)
            )
        lower += min(
            [sum(-h[j] * sign[j] for j in others)]
            + [sum(-C[z][j] * (1 + z) * sign[j] - (h[j] - C[z][j]) for j in others) for z in R]
        )
    return lower / (n * (n - 1)), upper / (n * (n - 1))


def peak(M, w, k):
    """Maximize 2*w*g(a)-k*a on a sorted nonempty menu in log time."""
    lo, hi = 0, len(M) - 1
    while lo < hi:
        t = (lo + hi) // 2
        if 4 * w > k * (2 + M[t]) * (2 + M[t + 1]):
            lo = t + 1
        else:
            hi = t
    return M[lo]


def restricted(n, A, R):
    """Solve a restricted game, adding only sizes that violate a dual or primal bound."""
    liveA = set(A[:1])
    liveR = set()
    while True:
        a0, z0 = sorted(liveA), sorted(liveR)
        cols, cost, rows, rhs = matrix(n, a0, z0)
        x, y = simplex(cost, rows, rhs)
        s = max(0, min(n - 1, y[n] - y[n + 1]))
        p = [x[j] for j, (kind, i, a) in enumerate(cols) if kind == "protect"]
        P = sum(p)
        penalty = x[-n:]
        pending = P
        for i in range(n):
            if A:
                r = n - 1 - i
                a = peak(A, s, 2 * r + 1)
                if 2 * s * g(a) - (2 * r + 1) * a > y[i] - 2 * i:
                    liveA.add(a)
            pending -= p[i]
            if R:
                k = 2 * pending + p[i]
                z = peak(R, P, k)
                if 2 * P * g(z) - k * z > penalty[i]:
                    liveR.add(z)
        if len(liveA) == len(a0) and len(liveR) == len(z0):
            V = (sum(t * w for t, w in zip(cost, x)) - n * (n - 1)) / (n * (n - 1))
            return V, cols, x, y, z0


def solve(n, openings, replies):
    """Return (exact P1 net chips per hand, P1 plan, P2 plan)."""
    if not isinstance(n, int) or n < 2:
        raise ValueError("At least two ranks required")
    A, R = menu(openings), menu(replies)
    V, columns, x, y, z0 = restricted(n, A, R)
    first = first_strategy(n, A, R, columns, x)
    second = second_strategy(n, A, z0, y)
    second["bet"] = {z: second["bet"].get(z, [Q(0)] * n) for z in R}
    lo, hi = bounds(n, A, R, first, second)
    if not lo == hi == V:
        raise ArithmeticError((n, A, R, lo, V, hi))
    return V, first, second


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    v, first, second = solve(int(sys.argv[1]), sys.argv[2], sys.argv[3])
    print("Certified net value per deal for Player 1:", v)
    print("Ranks run from low to high. Check-call entries are joint probabilities.")
    for name, plan in [("Player 1", first), ("Player 2", second)]:
        print(name)
        for action, table in plan.items():
            if isinstance(table, list):
                print(action, *table)
            else:
                for a, row in table.items():
                    print(action, a, *row)
