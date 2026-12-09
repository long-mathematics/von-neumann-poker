"""Exact finite checks for simultaneous bids, suited decks and an extra opening menu."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

from bid_catalogue import catalogue, strategy


def test_bids():
    suites = [(3, (3, 2, 1), {(F(5, 3), F(1, 3))}),
              (12, (4, 2, 1), {(F(110, 21), F(52, 21)), (F(38, 7), F(20, 7))})]
    for hands, bids, expected in suites:
        pieces = catalogue(bids, hands)
        assert set.union(*(set(piece) for piece in pieces)) == expected
        assert any(set(piece) == expected for piece in pieces)
        for x, y in expected | {tuple(sum(coord)/len(expected) for coord in zip(*expected))}:
            totals = (x, y, hands-x-y)
            rows = strategy(bids, hands, totals)
            assert tuple(map(sum, zip(*rows))) == totals
            for s, row in enumerate(rows):
                assert sum(row) == 1 and min(row) >= 0
                returns = []
                for i, a in enumerate(bids):
                    value = F(0)
                    for t, opp in enumerate(rows):
                        for j, b in enumerate(bids):
                            payoff = b if a > b else -a if a < b else a*((s > t)-(s < t))
                            value += payoff*opp[j]
                    returns.append(value)
                assert all(value == max(returns) for v, value in zip(row, returns) if v)


def suited_game(n, m, p, q, rho):
    """Compute unrestricted pure scores directly on physical cards in units of 1/q."""
    N = n*m
    base, change = [], []
    for c in range(N):
        delta = []
        gain = 0
        for d in range(N):
            if rho and c == d:
                delta.append(0)
                continue
            sign = (c//m > d//m)-(c//m < d//m)
            gain += q*(1-sign)
            delta.append((p+q)*sign-q)
        base.append(gain)
        change.append(delta)
    plans = list(product((0, 1), repeat=N))

    def guarantee(X):
        return (sum(g*v for g, v in zip(base, X))
                + sum(min(0, sum(v*z for v, z in zip(X, col))) for col in zip(*change)))

    def concession(Y):
        return sum(max(0, g+sum(y*z for y, z in zip(Y, row))) for g, row in zip(base, change))

    pure1 = max(map(guarantee, plans))
    pure2 = min(map(concession, plans))
    assert min(concession([0]*(N-C)+[1]*C) for C in range(N+1)) == pure2

    def fixed_total(T):
        @lru_cache(None)
        def go(i, u):
            if i == n:
                assert u == T
                return 0
            options = []
            for a in range(max(0, T-u-(n-i-1)*m), min(m, T-u)+1):
                E = p*(T-u-a)-(p+2*q)*u-q*a
                gain = (a*base[i*m]+a*min(0, E+q*rho)+(m-a)*min(0, E))
                options.append(gain+go(i+1,u+a))
            return max(options)
        return go(0, 0)
    assert max(map(fixed_total, range(N+1))) == pure1

    def symmetric_gain(C, i):
        M = (n-i-1)*m
        if C <= M:
            return q*(2*M+m-rho)-(p+2*q)*C
        if C >= M+m:
            return p*(C-2*M-m)
        return F(q*(m-rho), m)*(M+m-C)-p*M

    breaks = {F(i*m) for i in range(n+1)}
    for i in range(n):
        for j in range(n):
            x0, x1 = F(j*m), F((j+1)*m)
            d0, d1 = symmetric_gain(x0,i), symmetric_gain(x1,i)
            if d0*d1 < 0:
                breaks.add(x0+(x1-x0)*d0/(d0-d1))

    def upper(C):
        return m*sum(max(0, symmetric_gain(C,i)) for i in range(n))
    C = min(sorted(breaks), key=upper)
    mixed = upper(C)
    choices = []
    for i in range(n):
        g = symmetric_gain(C, i)
        choices.append([m] if g>0 else [0] if g<0 else range(m+1))
    certified = False
    for counts in product(*choices):
        X = [v for a in counts for v in [1]*a+[0]*(m-a)]
        certified |= guarantee(X) == mixed
    assert certified == (pure1 == mixed)
    assert pure1 <= mixed <= pure2
    return pure1, mixed, pure2


def menu_witness():
    n = 9
    opens = (1,0,0,0,0,0,1,1,1)
    counts = {1:5, 16:1}
    total = 0
    for c in range(1,n+1):
        scores = {0:2*c-n-1}
        for b, C in counts.items():
            j = n-c
            scores[b] = n-1+b*max(0,C-j-1)-(2+b)*min(C,j)
        assert scores[opens[c-1]] == max(scores.values())
        total += max(scores.values())
    assert total == 7
    for d in range(1,n+1):
        for b, C in counts.items():
            z = b*opens[d:].count(b)-(2+b)*opens[:d-1].count(b)
            assert z <= 0 if d>n-C else z >= 0


if __name__ == "__main__":
    test_bids()
    for n, m, p, q in [(2,2,1,2), (3,2,1,3), (4,2,2,3), (3,3,1,3), (3,2,2,1)]:
        for rho in (0, 1):
            first, value, second = suited_game(n, m, p, q, rho)
            if (n,m,p,q,rho) == (3,3,1,3,1):
                assert first == value == second
    menu_witness()
    print("Verified two all-strategy catalogues, ten suited decks, and the nine-card opening menu.")
