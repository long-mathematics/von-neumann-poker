"""Symbolically certify the sharp mixed-value cutoff for every real bet from 1 to 2."""

from functools import cache

import sympy as sp


b, u = sp.symbols("b u")
ONE, TWO = sp.Integer(1), sp.Integer(2)


def verify_deck(n, lo, hi):
    point = (lo+hi)/2

    @cache
    def nonnegative(expr):
        """Send the open interval to the positive half-line and certify coefficients."""
        expr = sp.cancel(expr)
        if expr == 0:
            return
        num, den = sp.fraction(expr)
        # Multiplication by den^2 preserves sign as long as den does not vanish.
        for poly, strict in ((den, True), (num*den, False)):
            repl = sp.cancel(poly.subs(b, (lo+hi*u)/(1+u)))
            top, bottom = sp.fraction(repl)
            assert all(v >= 0 for v in sp.Poly(bottom, u).all_coeffs())
            coeffs = sp.Poly(top, u).all_coeffs()
            if strict and all(v <= 0 for v in coeffs):
                coeffs = [-v for v in coeffs]
            assert all(v >= 0 for v in coeffs) and any(v > 0 for v in coeffs)

    def highest(*values):
        values = [sp.cancel(v) for v in values]
        winner = max(values, key=lambda e: e.subs(b, point))
        for other in values:
            nonnegative(winner-other)
        return winner

    def bottom_mass(total, c):
        # Fraction of rank c lying in the bottom 'total' cards.
        return highest(0, -highest(-1, c-1-total))

    def whole(expr):
        k = sp.floor(expr.subs(b, point))
        nonnegative(expr-k)
        nonnegative(k+1-expr)
        return k

    m = n-1
    mu, nu, lam = b*m/((1+b)*(2+b)), m/(1+b), 2*m/(2+b)
    fm, fn = whole(mu), whole(nu)
    d1, d2 = 1+fm, n-fn
    split = (2*b*d2-b+2*d1)/(2+2*b)
    end = 2*d2-1-split
    low = b*(n-end)/(2+b)
    for length in (low, split-low, end-split, n-end):
        nonnegative(length)
    bets, calls, folds, gamma, eta = [], [], [], [], []
    for c in range(1, n+1):
        p, s, e = (bottom_mass(t, c) for t in (low, split, end))
        bets.append(p+1-e)
        calls.append(e-s)
        folds.append(s-p)
        gamma.append(bottom_mass(lam, n+1-c))
        eta.append(bottom_mass(mu, c)+bottom_mass(nu, n+1-c))
        for prob in (gamma[-1], eta[-1]):
            nonnegative(prob)
            nonnegative(1-prob)
    best, guarantee = 0, 0
    for i in range(n):
        show = 2*i-n+1
        best += highest(m+b*sum(gamma[:i])-(2+b)*sum(gamma[i+1:]),
                        show+b*(sum(eta[:i])-sum(eta[i+1:])), show-2*sum(eta[:i]))
        guarantee += m*bets[i]+show*(folds[i]+calls[i])
        z = b*sum(bets[i+1:])-(2+b)*sum(bets[:i])
        w = b*(sum(calls[i+1:])-sum(calls[:i]))-2*sum(folds[i+1:])
        guarantee -= highest(0, -z)+highest(0, -w)
    phi, psi = mu-fm, nu-fn
    value = -b*m*(b*n+2)/((1+b)*(2+b)**2)+phi*(1-phi)+b*psi*(1-psi)
    assert sp.cancel(best-value) == sp.cancel(guarantee-value) == 0


if __name__ == "__main__":
    for n in (4, 5, 6):
        breaks = (ONE, sp.Rational(4, 3), sp.Rational(3, 2), TWO) if n == 6 else (ONE, TWO)
        for lo, hi in zip(breaks, breaks[1:]):
            verify_deck(n, lo, hi)
    print("Mixed-value formula certified for decks 4–6 over the entire interval 1 <= b <= 2.")
