"""Certify the continuum value of the bet-two, theta=0, eta=4/5 benchmark."""
import json
from fractions import Fraction as F
from math import comb
from pathlib import Path


def bernstein_inverse(degree):
    """Map equally spaced point values to Bernstein coefficients on one interval."""
    rows = []
    size = degree+1
    for j in range(size):
        x = F(j, degree)
        line = [comb(degree, k)*x**k*(1-x)**(degree-k) for k in range(size)]
        rows.append(line + [F(j == k) for k in range(size)])
    for i in range(size):
        pivot = rows[i][i]
        rows[i] = [v/pivot for v in rows[i]]
        for j in range(size):
            if j != i:
                factor = rows[j][i]
                rows[j] = [v-factor*w for v, w in zip(rows[j], rows[i])]
    return [row[size:] for row in rows]


def primitive(x):
    return x*(1-x)*(1-2*x)


def weighted_prefix(profile):
    n = len(profile)
    mass, moment = [F(0)], [F(0)]
    for i, prob in enumerate(profile):
        left, right = F(i, n), F(i+1, n)
        mass.append(mass[-1]+prob/n)
        moment.append(moment[-1]+prob*(primitive(right)-primitive(left)))
    return mass, moment


def verify():
    data = json.loads(Path(__file__).with_name("polynomial_profile.json").read_text())
    n, denominator = data["cells"], data["denominator"]

    def unpack(name):
        result = [F(num, denominator) for count, num in data[name] for _ in range(count)]
        if len(result) != n or any(not 0 <= v <= 1 for v in result):
            raise ValueError("Invalid strategy probabilities")
        return result

    beta, gamma = unpack("beta"), unpack("gamma")
    bm, bf = weighted_prefix(beta)
    cm, cf = weighted_prefix(gamma)
    inverse = bernstein_inverse(5)
    lower, upper = F(0), F(0)
    for i in range(n):
        left = F(i, n)
        gain, change, baseline = [], [], []
        for j in range(6):
            x = left+F(j, 5*n)
            f = F(4, 5)*(6*x*x-6*x+1)
            always_fold = 2*(1-x-f*primitive(x))
            increment = (x-left)+f*(primitive(x)-primitive(left))
            calls_below = cm[i]+f*cf[i]+gamma[i]*increment
            bets_below = bm[i]+f*bf[i]+beta[i]*increment
            gain.append(always_fold+6*calls_below-4*(cm[-1]+f*cf[-1]))
            change.append(2*(bm[-1]+f*bf[-1])-6*bets_below)
            baseline.append(beta[i]*always_fold)
        for row in inverse:
            def coefficient(values):
                return sum(w*v for w, v in zip(row, values))
            upper += max(0, coefficient(gain))
            lower += coefficient(baseline) + min(0, coefficient(change))
    return lower/(6*n), upper/(6*n)



def threshold_payoff(d, intervals):
    """Payoff of a given betting set when all hands above d call."""
    eta = F(4, 5)
    def baseline(x):
        fx = primitive(x)
        return (4*d-2)*x-x*x-eta*fx*fx+4*eta*primitive(d)*fx
    def extra(x):
        fx = primitive(x)
        return 3*x*x-6*d*x+3*eta*fx*fx-6*eta*primitive(d)*fx
    return sum(baseline(right)-baseline(left)+extra(right)-extra(min(right,max(d,left)))
               for left,right in intervals)


def exclude_monotone_callers():
    increasing = [(F(0), F(102, 1000)), (F(170, 1000), F(179, 1000)), (F(792, 1000), F(1))]
    decreasing = [(F(1, 2), F(1))]
    target = F(871, 10000)
    inverse = bernstein_inverse(6)
    for direction, betting in ((1, increasing), (-1, decreasing)):
        ends = sorted({F(0), F(1), *(x for pair in betting for x in pair)})
        constant = threshold_payoff(F(0), betting) + threshold_payoff(F(1), betting)
        pending = list(zip(ends, ends[1:]))
        while pending:
            left, right = pending.pop()
            scores = [threshold_payoff(left+(right-left)*j/6, betting) for j in range(7)]
            if direction == -1:
                scores = [constant-v for v in scores]
            coefficients = [sum(w*v for w, v in zip(row, scores)) for row in inverse]
            if min(coefficients) > target:
                continue
            if min(scores) <= target or right-left < F(1, 10**8):
                raise ArithmeticError("Threshold bound failed")
            mid = (left+right)/2
            pending.extend([(left,mid), (mid,right)])
    return target


if __name__ == "__main__":
    lo, hi = verify()
    if not F(86864, 10**6) < lo <= hi < F(86926, 10**6):
        raise ArithmeticError("Continuum value outside certified enclosure")
    threshold = exclude_monotone_callers()
    print(f"Exact continuum bounds: {lo} <= V <= {hi}")
    print(f"Every nondecreasing or nonincreasing calling rule concedes more than {threshold}.")
