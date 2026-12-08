"""Exact examples for balanced_algebraic_bounds.md. Uses no Roth input."""

from fractions import Fraction as F
from math import comb, gcd


def ceil_root(x, degree):
    """Least positive integer m with m**degree >= positive rational x."""
    lo, hi = 0, 1
    while hi**degree < x:
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**degree < x:
            lo = mid
        else:
            hi = mid
    return hi


def transform(g):
    """Primitive coefficients of (1-t)^d g(2t/(1-t)), in ascending order."""
    d = len(g) - 1
    f = [sum(g[i] * 2**i * comb(d-i, j-i) * (-1)**(j-i)
             for i in range(j+1)) for j in range(d+1)]
    content = gcd(*f)
    return tuple(a // content for a in f)


def bounds(f, lower, upper, tolerance):
    """Assumes f defines alpha and 0 < lower <= b <= upper."""
    if not 0 < lower <= upper or tolerance <= 0 or len(f) < 3 or not f[-1]:
        raise ValueError("invalid bracket, tolerance or polynomial degree")
    lower, upper, tolerance = map(F, (lower, upper, tolerance))
    d = len(f) - 1
    r = 2*d - 1
    K = d * sum(map(abs, f))
    D = (lower+1)*(lower+4)
    A = max(upper/D * (3*(upper+3)/2)**2, 3*(upper+1)*(upper+2)**2/D)
    M = max(4*(upper+3), 2+4/lower)
    C = 2*A*M*ceil_root(K*K, r)
    N = max(2, ceil_root((2*C/tolerance)**r, 2*d))
    return K, C, N


def check():
    for d, expected in ((2, (-1, 2, 1)), (3, (-1, 3, -3, 5))):
        # g(X)=X^d-2 is Eisenstein at 2 and has its positive root in (1,2).
        f = transform([-2] + [0]*(d-1) + [1])
        if f != expected:
            raise ArithmeticError(f)
        tol = F(1, 1000)
        K, C, N = bounds(f, 1, 2, tol)
        r = 2*d-1
        # For this bracket A=72/5 and M=20. Check both integer roundings.
        root = C / 576
        if root.denominator != 1 or not (root-1)**r < K*K <= root**r:
            raise ArithmeticError("constant rounding")
        if not (N-1)**(2*d) < (2*C/tol)**r <= N**(2*d):
            raise ArithmeticError("value cutoff rounding")
        print(f"b=2^(1/{d}), f={f}, K={K}, C={C}, N={N}")


if __name__ == "__main__":
    check()
