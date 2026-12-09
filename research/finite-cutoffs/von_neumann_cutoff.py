"""Sharp deck-size cutoff in Theorem 14(b), via crossings of guarantee lines."""

from fractions import Fraction as F
from math import ceil, floor, gcd
import argparse


def sharp_cutoff(b):
    b = F(b)
    if b <= 0:
        raise ValueError("The bet must be positive.")
    u, v = b.numerator, b.denominator
    h = gcd(u, 2)
    A, B = u//h, (u+2*v)//h
    D = (b+1)*(b+4)
    L = A+(b+2)*B
    last = 1
    for imbalance in range(-B, A+1):
        if imbalance == 0:
            continue
        sigma = F(h*imbalance, v)
        # First representative with p positive. All other solutions add (A,B).
        p = 1 + ((-imbalance*pow(B, -1, A)-1) % A)
        t = (imbalance+B*p)//A
        y = D/b*(p-max(-sigma, F(0))/2)
        if sigma > 0:
            slope, intercept = (b+2)*sigma/b, 0
        else:
            s = -sigma
            slope, intercept = (b+2)*s, D*s*(2+(b-1)*s)/(4*b)
        penalty = slope*y+intercept
        d = y % L
        if d == 0:
            continue
        f = L-d
        lo = max(0, ceil(F(1-t, B)), ceil(F(1+p-t, B-A)))
        hi = ceil((d*f-penalty)/(slope*L))-1
        lower = y+F(1, 2)-d/2+penalty/(2*d)
        upper = y+F(1, 2)+f/2-penalty/(2*f)
        lower_step = L*(1+slope/(2*d))
        upper_step = L*(1-slope/(2*f))
        for j in range(lo, hi+1):
            candidate = ceil(upper+j*upper_step)-1
            if (candidate > last and candidate >= p+t+j*(A+B)
                    and candidate > lower+j*lower_step):
                last = candidate
    return last+1


def strip_fails(n, b):
    """Direct Theorem 15 optimization for an independent finite comparison."""
    c = F(2*n-1, 2)
    D = (b+1)*(b+4)
    h = gcd(b.numerator, 2)
    L = b.denominator*D/h
    e = abs(c-round(c/L)*L)
    balanced = b*(c*c-e*e)/D
    for p in range(1, n):
        lo = max(1, ceil((b+2)*(p-1)/b))
        hi = min(n-p, floor((b+2)*p/b)+1)
        for t in range(lo, hi+1):
            sigma = b*t-(b+2)*p
            E = p*(2*n-1-p)-(b+2)*p*t-max(-sigma, 0)*(n-p-t)
            if E > balanced:
                return True
    return False


def check():
    source = {F(1): 2, F(2): 2, F(3): 99, F(4): 14, F(5): 461, F(6): 89,
              F(7): 1366, F(8): 191, F(9): 3317, F(10): 349, F(11): 6572,
              F(12): 575, F(1, 2): 10, F(2, 3): 8, F(1, 3): 29, F(3, 2): 126}
    for b, expected in source.items():
        assert sharp_cutoff(b) == expected, b
    for b in (F(1, 2), F(2, 3), F(1, 3), F(3, 2), F(2, 5)):
        D = (b+1)*(b+4)
        v = b.denominator
        L = v*D/gcd(b.numerator, 2)
        bound = ceil(max(v*(L*L+(b+2)*(b+4))/(4*(b+2)),
                         b*v*L*L/(4*(b+2))+(b+2)/(4*b*v)+F(1, 2)))
        last = max([1]+[n for n in range(2, bound) if strip_fails(n, b)])
        assert last+1 == sharp_cutoff(b)
    print("Verified twelve integer cutoffs and five directly enumerated rational cutoffs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bet", type=F, nargs="?")
    args = parser.parse_args()
    if args.bet is None:
        check()
    else:
        print(sharp_cutoff(args.bet))
