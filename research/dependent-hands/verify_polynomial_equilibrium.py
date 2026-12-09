"""Certify mixed equilibrium boundaries and best responses at (b,theta,eta)=(2,0,4/5)."""
from itertools import product

from dyadic_interval import Interval, SCALE, rational


E = rational(4, 5)
PRECONDITIONER = [[rational(num, 1000) for num in row] for row in
                  ((-465, -83, -144), (22, -187, 7), (-62, 164, 290))]


def f(x):
    return 6*x*x-6*x+1


def primitive(x):
    return x*(1-x)*(1-2*x)


def parameters(low, mid, high):
    def inverse_root(x):
        return 1/(1+E*f(x)**2).sqrt()
    il, im = inverse_root(low), inverse_root(mid)
    gl, gm = f(low)*il, f(mid)*im
    fl, fm, fh = map(primitive, (low, mid, high))
    c = -E*(2*fl+fh)/(im+2*il)
    t = E*(fl+8*fm)/(3*(2*im+il))
    calls = (mid-low)/3+mid+t*(gm-gl)
    call_moment = (4*fm-fl)/3-t*(im-il)/E
    bets = low+1-high+c*(gm-gl)
    bet_moment = fl-fh-c*(im-il)/E
    return c, t, calls, call_moment, bets, bet_moment, gl, gm


def equations(low, mid, high):
    c, t, calls, moment, _, _, gl, gm = parameters(low, mid, high)
    return (1-high-2*low+c*(gm+2*gl), 2-2*low-4*calls-6*t*gl,
            2*calls+4*(high-1)+E*f(high)*(2*moment+4*primitive(high)))


def partition(interval, pieces):
    edges = [interval.lo + i*(interval.hi-interval.lo)//pieces for i in range(pieces+1)]
    return [Interval(a,b) for a,b in zip(edges,edges[1:])]


def root_box():
    centers = [rational(v, 10**14) for v in (10034064972369, 36891874225107, 79278322883199)]
    radius = rational(1, 10**12).hi
    cube = [Interval(x.lo-radius, x.hi+radius) for x in centers]
    for i in range(3):
        for side in (-1, 1):
            edge = cube[i].lo if side == -1 else cube[i].hi
            axes = [partition(iv, 32) if j != i else [Interval(edge,edge)]
                    for j,iv in enumerate(cube)]
            for point in product(*axes):
                vals = equations(*point)
                weighted = sum(w*v for w,v in zip(PRECONDITIONER[i], vals))
                if (side*weighted).lo <= 0:
                    raise ArithmeticError("Face sign not certified")
    return cube


def verify_signs(cube):
    low, mid, high = cube
    d = 1-mid
    c, t, calls, cj, bets, bj, _, _ = parameters(*cube)
    def fold_gain(x):
        return 2*(1-x-E*f(x)*primitive(x))
    def fold_derivative(x):
        return -2-2*E*((12*x-6)*primitive(x)+f(x)**2)

    # Each pair (function, derivative) is used on just one pure region.
    def low_gain(x):
        return fold_gain(x)-4*(calls+E*f(x)*cj)
    def low_rate(x):
        return fold_derivative(x)-4*E*(12*x-6)*cj
    def gap_gain(x):
        return low_gain(x)+6*((calls-mid)+E*f(x)*(cj-primitive(mid)))
    def gap_rate(x):
        return low_rate(x)+6*E*(12*x-6)*(cj-primitive(mid))
    def high_gain(x):
        return 2*calls+4*(x-1)+E*f(x)*(2*cj+4*primitive(x))
    def high_rate(x):
        return 4+E*((12*x-6)*(2*cj+4*primitive(x))+4*f(x)**2)
    def low_change(x):
        return 2*bets-6*x+E*f(x)*(2*bj-6*primitive(x))
    def low_change_rate(x):
        return -6+E*((12*x-6)*(2*bj-6*primitive(x))-6*f(x)**2)
    def high_change(x):
        return 2*bets-6*(bets+x-1)+E*f(x)*(2*bj-6*(bj+primitive(x)))
    def high_change_rate(x):
        return -6+E*((12*x-6)*(-4*bj-6*primitive(x))-6*f(x)**2)

    def positive(left, right, sign, gain, rate, left_zero=False, right_zero=False):
        # A sign-correct derivative on an entire path from a known endpoint
        # zero certifies the gain on that path, even in cells touching the root.
        cells = partition(Interval(left.lo, right.hi), 1024)
        from_left = 0
        if left_zero:
            while from_left < len(cells) and (sign*rate(cells[from_left])).lo > 0:
                from_left += 1
        until = len(cells)
        if right_zero:
            while until > from_left and (sign*rate(cells[until-1])).hi < 0:
                until -= 1
        for x in cells[from_left:until]:
            if (sign*gain(x)).lo <= 0:
                raise ArithmeticError(f"Best-response sign failed at {x.lo/SCALE}")

    zero, one = rational(0), rational(1)
    positive(zero,low,1,low_gain,low_rate,right_zero=True)
    positive(mid,d,-1,gap_gain,gap_rate,left_zero=True)
    positive(d,high,-1,high_gain,high_rate,right_zero=True)
    positive(high,one,1,high_gain,high_rate,left_zero=True)
    positive(zero,low,1,low_change,low_change_rate,right_zero=True)
    positive(high,one,-1,high_change,high_change_rate)
    for x in partition(Interval(low.lo, mid.hi), 256):
        r = 1+E*f(x)**2
        deriv = (12*x-6)/(r*r.sqrt())
        for p in (c*deriv, rational(1,3)+t*deriv):
            if p.lo <= 0 or p.hi >= SCALE:
                raise ArithmeticError("Profile leaves the open probability interval")


def equilibrium_value(cube):
    low, _, high = cube
    _, _, calls, cj, _, _, _, _ = parameters(*cube)
    def low_primitive(x):
        fx = primitive(x)
        return 2*x-x*x-E*fx**2-4*calls*x-4*E*cj*fx
    def high_primitive(x):
        fx = primitive(x)
        return 2*calls*x+2*x*x-4*x+E*(2*cj*fx+2*fx**2)
    return low_primitive(low)+high_primitive(rational(1))-high_primitive(high)


if __name__ == "__main__":
    box = root_box()
    verify_signs(box)
    value = equilibrium_value(box)
    print(f"V in [{value.lo}/{SCALE}, {value.hi}/{SCALE}]")
    print("Certified all six boundary-face signs, both mixed profiles and all pure-region best replies.")
