"""Replay the mathematical checks in submission-review.md.

Requires Python 3 and SymPy. Run in this directory with
    python -m pip install sympy
    python check_submission.py

Chip values are summed over ordered deals. The small-deck calculations use
exact rationals, the two branch identities use symbolic algebra, and the
geometric contact checks use floating-point arithmetic.
"""

import math
from fractions import Fraction
from itertools import product

import sympy as sp


def pure_guarantee(deck, bet):
    """Maximize over opening sets and minimize over replies for each opposing card."""
    # Multiplying by the bet denominator makes every terminal payoff integral.
    ante = bet.denominator
    called_stake = ante + bet.numerator
    best = 0
    for opens in range(1 << deck):
        score = 0
        for opponent in range(deck):
            fold = call = showdown = 0
            for rank in range(deck):
                if rank == opponent:
                    continue
                sign = 1 if rank > opponent else -1
                if opens & (1 << rank):
                    fold += ante
                    call += called_stake * sign
                else:
                    showdown += ante * sign
            score += min(fold, call) + showdown
        best = max(best, score)
    return Fraction(best, ante)


def check_finite_games():
    bets = map(Fraction, ("1/4", "1/2", "1", "2", "5/2", "7"))
    games = pairs = 0
    for b in bets:
        D = (b + 1) * (b + 4)
        for n in range(2, 10):
            c = n - Fraction(1, 2)
            best = 0  # Never opening guarantees zero.
            for p in range(1, n):
                for t in range(1, n - p + 1):
                    sigma = b * t - (b + 2) * p
                    if not -(b + 2) <= sigma <= b:
                        continue
                    e = c - (p + (b + 2) * t)
                    value = p * (2*n - 1 - p) - (b + 2)*p*t
                    value -= max(-sigma, 0) * (n - p - t)
                    best = max(best, value)
                    cost = b*c**2 - D*value
                    cutoff = b*c**2 / 4
                    sigma_bound = (b + 2) * min(b, Fraction(1, 2)) * abs(sigma) * (c - 1)
                    e_bound = b * max(0, abs(e) - (b + 2)/2)**2
                    upper = b * (abs(e) + (b + 2)/2)**2
                    upper += (b + 1) * (b + 2) * abs(sigma) * (c + abs(e) + 1)
                    assert min(cutoff, sigma_bound) <= cost, (b, n, p, t)
                    assert min(cutoff, e_bound) <= cost <= upper, (b, n, p, t)
                    pairs += 1
            assert pure_guarantee(n, b) == best, (b, n)
            games += 1
    print(f"Exact rational checks passed for {games} games and {pairs} admissible pairs.")


def check_symbolic_branches():
    b, s, c, e = sp.symbols("b s c e")
    R, x, y = sp.symbols("R x y", positive=True)
    D = (b + 1) * (b + 4)
    for negative in (False, True):
        # s is the magnitude of sigma, and y is the magnitude of scaled Y.
        sigma = -s if negative else s
        m = c - e
        p = (b*m - (b + 2)*sigma) / D
        t = (m - p) / (b + 2)
        n = c + sp.Rational(1, 2)
        value = p * (2*n - 1 - p) - (b + 2)*p*t
        if negative:
            value -= s * (n - p - t)
            branch = b*e**2 + b*s*e + b*(b + 2)*s*c + D*s/2 - (b + 1)*s**2
        else:
            branch = b*e**2 + (b + 2)*s*(c + e)
        assert sp.factor(b*c**2 - D*value - branch) == 0

        signed_y = -y if negative else y
        substitutions = {c: R**3, e: -D*R*x/(b + 2) + signed_y/R, s: (b + 2)*y/R}
        scaled = sp.expand(branch.subs(substitutions) / (D * R**2))
        leading = b*D*x**2/(b + 2)**2 + (b if negative else 1)*(b + 2)**2*y/D
        assert sp.factor(sp.limit(scaled, R, sp.oo) - leading) == 0
        assert sp.limit((scaled - leading)*R, R, sp.oo) == 0
    print("Symbolic checks passed for both cost identities and their scaled leading terms.")


def contact_threshold(A, B, C, X, Y):
    """Manuscript's least z for which (X,Y) belongs to the difference body."""
    low, high = min(B, C), max(B, C)
    if X == 0:
        return B*C*Y/(B + C)
    if Y >= A*(high - low)*X**2/(low*(B + C)):
        return B*C*Y/(B + C) + A*B*C*X**2/(B + C)**2
    return (A*X**2 + low*Y)**2/(4*A*X**2)


def maximum_height(A, B, C, z, X):
    """Maximize the defining difference of parabolic heights at level z."""
    a = math.sqrt(z / A)
    if X > 2*a and not math.isclose(X, 2*a):
        return -math.inf
    # Clip the stationary point to the feasible interval [X-a, a].
    x = min(max(B*X/(B + C), X - a), a)
    return (z - A*x**2)/B + (z - A*(x - X)**2)/C


def check_contact():
    cases = product((0.1, 1, 9), (0.3, 1, 8), (0.3, 1, 8), (0, 0.2, 1, 4), (0, 0.13, 1, 4, 25))
    count = 0
    for A, B, C, X, Y in cases:
        if (X, Y) == (0, 0):
            continue
        z = contact_threshold(A, B, C, X, Y)
        height = maximum_height(A, B, C, z, X)
        assert math.isclose(height, Y, abs_tol=1e-11, rel_tol=1e-11), (A, B, C, X, Y)
        assert maximum_height(A, B, C, z*(1 - 1e-5), X) < Y
        assert maximum_height(A, B, C, z*(1 + 1e-5), X) > Y
        count += 1
    print(f"Floating-point contact checks passed for {count} cost and displacement choices.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    check_finite_games()
    check_symbolic_branches()
    check_contact()
