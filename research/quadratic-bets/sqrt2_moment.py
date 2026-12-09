"""Rational enclosure of the first logarithmic moment at bet sqrt(2)."""

from fractions import Fraction as F
from math import ceil

SCALE = 10**6
ROOT_LO = F(1414213562373, 10**12)
ROOT_HI = F(1414213562374, 10**12)


def phase_grid(bins):
    """Bound each endpoint of an equal-mass log-phase bin, in units of 1/SCALE."""
    start = F(5, 8)
    edges = []
    for i in range(bins+1):
        bounds = []
        for root in (ROOT_LO, ROOT_HI):
            target = (1+root)**i * (start*SCALE)**bins
            lo, hi = 0, 2*SCALE
            while hi-lo > 1:
                mid = (hi+lo)//2
                if mid**bins * target.denominator <= target.numerator:
                    lo = mid
                else:
                    hi = mid
            bounds.append(lo)
        edges.append((bounds[0], bounds[1]+1))
    return edges


def vertex_upper(p, t):
    """Round the two positive cost coefficients upward at a torus grid vertex."""
    x = [t/2 + root*(p+t)/4 for root in (ROOT_LO, ROOT_HI)]
    y = [-p + (root-1)*t for root in (ROOT_LO, ROOT_HI)]
    A = 3-ROOT_LO
    B, C = (2+3*ROOT_HI)/7, (6+2*ROOT_HI)/7
    return ceil(SCALE*A*max(v*v for v in x)), ceil(SCALE*max(0, B*max(y), -C*min(y)))


def enclose(n=48, bins=32):
    assert ROOT_LO**2 < 2 < ROOT_HI**2
    # The torus union area gives lower_mean^3 = 27/(125 * area(K_1)^2).
    B, C = (2+3*ROOT_LO)/7, (6+2*ROOT_LO)/7
    cube_lower = F(27*9, 125*16) * (3-ROOT_HI) * (B*C/(B+C))**2
    lower = F(37463, 100000)
    assert lower**3 < cube_lower

    p = [F(j, n)-F(1, 2) for j in range(-n, 2*n+1)]
    values = [[vertex_upper(i, j) for j in p] for i in p]
    cells = []
    for i in range(n):
        for j in range(n):
            options = []
            for m in range(3):
                for k in range(3):
                    a, b = i+n*m, j+n*k
                    corners = (values[a][b], values[a+1][b], values[a][b+1], values[a+1][b+1])
                    options.append(tuple(map(sum, zip(*corners))))
            cells.append(options)
    edges = phase_grid(bins)
    total = 0
    for (lo, hi), (lo2, hi2) in zip(edges, edges[1:]):
        wx = ceil((F(SCALE**3, lo*lo)+F(SCALE**3, lo2*lo2))/2)
        wy = (hi+hi2+1)//2
        total += sum(min(wx*x+wy*y for x, y in options) for options in cells)
    return lower, F(total, 4*SCALE**2*n*n*bins)


if __name__ == "__main__":
    low, high = enclose()
    assert high < F(38951, 100000)
    print("Lower endpoint:", low)
    print("Upper endpoint:", high)
    print("Verified 0.37463 < mean < 0.38951.")
