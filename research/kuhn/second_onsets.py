"""Compute exact Conjecture 29 coefficients and sharp onsets for a positive rational bet."""

import argparse
from fractions import Fraction as F
from math import ceil, floor, lcm


def planes(p, q, n, calls, bets):
    """Rank envelope in units of 1/q chip for any positive rational bet p/q."""
    i = (p*bets)//(2*(p+q))
    middle = min(max(-2*q*j, p*(2*j-bets)) for j in (i, i+1))
    left = max(2*q*n - (2*q+p)*calls, 2*q)
    right = p*(max(calls, bets) - 1)
    return left, middle, right


def pure_reply(p, q, n, calls, bets):
    """Sum the three affine branches exactly, including overlapping ramps."""
    left, middle, right = planes(p, q, n, calls, bets)
    cross = max(0, min(n, (left + 2*p*n - right)//(2*q+2*p)))
    low = max(0, min(cross, (left-middle)//(2*q)))
    high = max(0, min(n-cross, (right-middle)//(2*p) + 1))
    return (n*middle + low*(left-middle) - q*low*(low+1)
            + high*(right-middle) - p*high*(high-1))


def small_game_value(b, n):
    """Exact rational simplex below the range of the source's mixed-value theorem.

    Start with every first-player rank checking and folding. The first 2n
    variables are opening and check-call probabilities. The next 2n shift
    each opponent rank's two worst-case payoff changes up by a fixed bound.
    """
    size = 4*n
    rows, rhs = [], []
    bound = (2+b)*n

    def constrain(entries, limit):
        row = [F(0)]*size
        for var, value in entries:
            row[var] = F(value)
        rows.append(row)
        rhs.append(F(limit))

    for c in range(n):
        constrain([(c, 1), (n+c, 1)], 1)
    for d in range(n):
        z, w = [(2*n+d, 1)], [(3*n+d, 1)]
        for c in range(n):
            if c == d:
                continue
            sign = 1 if c > d else -1
            # Replacing the default fold by B removes its post-check change.
            z.append((c, 1-(1+b)*sign))
            w.extend([(c, -(1+sign)), (n+c, -(1+(1+b)*sign))])
        constrain([(2*n+d, 1)], bound)
        constrain([(3*n+d, 1)], bound)
        constrain(z, bound)
        constrain(w, bound-2*(n-d-1))

    # The all-slack basis is feasible. Bland's pivot rule handles degeneracy.
    count = len(rows)
    basis = list(range(size, size+count))
    tableau = [row + [F(i == j) for j in range(count)] + [rhs[i]]
               for i, row in enumerate(rows)]
    costs = [2*(n-1-c) for c in range(n)] + [0]*n + [1]*(2*n)
    objective = [F(-v) for v in costs] + [F(0)]*(count+1)
    while True:
        entering = next((j for j, v in enumerate(objective[:-1]) if v < 0), None)
        if entering is None:
            return objective[-1]-2*n*bound
        leaving = min((i for i, row in enumerate(tableau) if row[entering] > 0),
                      key=lambda i: (tableau[i][-1]/tableau[i][entering], basis[i]))
        pivot = tableau[leaving][entering]
        row = [v/pivot for v in tableau[leaving]]
        for i, other in enumerate(tableau + [objective]):
            if i != leaving and other[entering]:
                factor = other[entering]
                other[:] = [a-factor*v for a, v in zip(other, row)]
        tableau[leaving] = row
        basis[leaving] = entering


def large_game_value(b, n):
    m = n-1
    phi = (b*m/((1+b)*(2+b))) % 1
    psi = (m/(1+b)) % 1
    return -b*m*(b*n+2)/((1+b)*(2+b)**2) + phi*(1-phi) + b*psi*(1-psi)


def prefix_pure_score(p, q, n):
    """For each total number of bets, the rank envelope is convex in calls."""
    best = None
    for bets in range(n+1):
        lo, hi = 0, n
        while lo < hi:
            mid = (lo+hi)//2
            if pure_reply(p, q, n, mid, bets) <= pure_reply(p, q, n, mid+1, bets):
                hi = mid
            else:
                lo = mid+1
        score = pure_reply(p, q, n, lo, bets)
        if best is None or score < best:
            best = score
    return F(best, q)


def residue_tail(b, period, residue, n0):
    """Certify a finite count box, ramp separation, and every crossing of lines."""
    p, q = b.numerator, b.denominator
    k, g = b/(1+b), b/(2+b)
    h = g/(1+b)
    delta = min(k*g, k*(1-g))/2
    n = n0+(residue-n0) % period
    while True:
        s, v = floor(h*(n-1)), floor((1-k)*(n-1))
        u = n-s-v
        a, d = b*v-k*u, k*u
        if min(a, (2+b)*s-a, d) >= delta*n:
            break
        n += period

    radius = ceil((max(2,b)+(2+b)/n)/delta)
    center = (1-g)*(n-1)
    pairs = [(c, c-z) for c in range(ceil(center-radius), floor(center+radius)+1)
             for z in range(-radius, radius+1) if abs(c-center)+abs(z) <= radius]
    advance = (1-g)*period
    assert advance.denominator == 1
    jump = int(advance)

    def separated(deck, c, t):
        if not (0 <= c <= deck and 0 <= t <= deck):
            return False
        left, mid, right = planes(p, q, deck, c, t)
        low, high = (left-mid)//(2*q), (right-mid)//(2*p)+1
        return min(low, high) >= 0 and low+high <= deck

    offset = 0
    while not all(separated(n+period*offset, c+jump*offset, t+jump*offset)
                  for c, t in pairs):
        offset += 1
    n += period*offset
    values = [large_game_value(b, n+i*period) for i in range(3)]
    lines = []
    for c, t in pairs:
        c, t = c+jump*offset, t+jump*offset
        losses = [F(pure_reply(p, q, n+i*period, c+i*jump, t+i*jump), q)-v
                  for i, v in enumerate(values)]
        slope = (losses[1]-losses[0])/period
        assert losses[2]-losses[1] == period*slope
        lines.append((slope, losses[0]))
    rate, value = min(lines)
    steps = max([0] + [ceil((value-start)/((other-rate)*period))
                       for other, start in lines if other > rate])
    return rate, value-rate*n, n+steps*period


def sharp_second(b):
    """Yield (residue, slope, intercept, first valid deck, exceptional decks)."""
    if b <= 0:
        raise ValueError("The fixed bet must be positive.")
    g, k = b/(2+b), b/(1+b)
    period = lcm((g/(1+b)).denominator, (1-k).denominator)
    n0 = ceil(max(4+b+2/b, 3+3*b/2+b*b/4))
    p, q = b.numerator, b.denominator
    for r in range(period):
        rate, intercept, safe = residue_tail(b, period, r, n0)
        first = 3+(r-3) % period
        exceptions = []
        for n in range(first, safe, period):
            mixed = small_game_value(b, n) if n < n0 else large_game_value(b, n)
            if prefix_pure_score(p, q, n)-mixed != rate*n+intercept:
                exceptions.append(n)
        yield r, rate, intercept, exceptions[-1]+period if exceptions else first, exceptions


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bet", type=F, help="Exact bet, for example 2 or 1/2")
    args = parser.parse_args()
    last = 2
    print("residue | slope | intercept | first deck in class | exceptions", flush=True)
    for r, rate, intercept, onset, exceptions in sharp_second(args.bet):
        print(r, rate, intercept, onset, exceptions, sep=" | ", flush=True)
        if exceptions:
            last = max(last, exceptions[-1])
    print("Least common cutoff:", last+1)
