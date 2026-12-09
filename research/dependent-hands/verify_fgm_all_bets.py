"""Exact projection and interval certificates for the all-bet negative-FGM curve.

Requires SymPy and PARI/GP (the gp executable). Run from any directory.
"""
from pathlib import Path
import subprocess

import sympy as s

from dyadic_interval import Interval, SCALE

HERE = Path(__file__).resolve().parent
MILLION = 10**6
# Each entry k denotes the rational interval [k/10^6, (k+1)/10^6].
COMMON = [4329, 645145, 653207, 685296, 917093]
SLABS = {
    "fold": sorted(COMMON + [578151, 588367, 880240]),
    "stationary": sorted(COMMON + [33941, 515177, 585253, 605333, 895379, 998585]),
}


def check_projections():
    """Recompute integer resultants and certify every real root in (0,1)."""
    al, v = s.symbols("al v")
    expr = s.sympify((HERE / "fgm_critical_polynomial.txt").read_text(), locals={"al": al, "v": v})
    # x has higher priority than y in GP, ensuring elimination of x=v.
    polynomial = str(expr.subs({al: s.Symbol("y"), v: s.Symbol("x")})).replace("**", "^")
    script = r"""
check(proj,starts)={
  my(factors=factor(proj), counts=vector(#starts), total=0);
  for(i=1,matsize(factors)[1],
    my(f=factors[i,1]);
    if(subst(f,y,0)==0 || subst(f,y,1)==0, next);
    total+=polsturm(f,[0,1]);
    for(j=1,#starts,
      my(lo=starts[j]/10^6,hi=(starts[j]+1)/10^6);
      if(subst(f,y,lo)*subst(f,y,hi)==0,error("root on isolation endpoint"));
      counts[j]+=polsturm(f,[lo,hi])
    )
  );
  if(total!=#starts || counts!=vector(#starts,j,1),error("Sturm isolation failed"))
};
"""
    script += f"p={polynomial};\n"
    script += "h=deriv(p,y)*(y+2*y*x+x^2)+x*(1+x)*deriv(p,x);\n"
    script += (f'iferr(check(polresultant(p,deriv(p,x),x),{SLABS["fold"]});'
               f'check(polresultant(p,h,x),{SLABS["stationary"]});'
               'print("PROJECTIONS VERIFIED"),e,print(e);quit(1));\n')
    result = subprocess.run(["gp", "-q", "-f", "-s", "256M"], input=script, text=True,
                            capture_output=True, check=True)
    if result.stdout.splitlines() != ["PROJECTIONS VERIFIED"] or result.stderr.strip():
        raise ArithmeticError(f"GP verification failed: {result.stdout} {result.stderr}")


def original_equations():
    al, v, a, z = variables = s.symbols("al v a z")
    scaled_w = v*(1 - 2*al - v)
    lower = v*(1+v)**2*(1-a)*(1-2*a) - (1-v)*(al+v)
    upper = (2*z*(1+v)*(al-v**2+v*(1+v)*z*(3-2*z))
             - (1-al)*(al+v)*(1-v+2*v*z))
    balance = al*z*(al+v+scaled_w*(1-z)) - a*(al+v-scaled_w*(1-a))
    equations = (lower, upper, balance)
    values = [s.lambdify(variables, eq, "math", cse=True) for eq in equations]
    partials = [s.diff(eq, var) for eq in equations for var in variables]
    return values, s.lambdify(variables, partials, "math", cse=True)


def determinant(partials, al, v, a, z, mode):
    ds = partials(al, v, a, z)
    if mode == "fold":
        along = [ds[i+1] for i in (0, 4, 8)]
    else:
        dl, dv = al+2*al*v+v**2, v*(1+v)
        along = [dl*ds[i] + dv*ds[i+1] for i in (0, 4, 8)]
    ld, ud, bd = along
    la, uz, ba, bz = ds[2], ds[7], ds[10], ds[11]
    # Columns are the chosen direction, a and z. The two endpoint equations
    # depend on a and z separately.
    return -ld*uz*ba-la*(ud*bz-uz*bd)


def certify_slab(start, mode, values, partials):
    al = Interval(start*SCALE//MILLION, -((-(start+1)*SCALE)//MILLION))
    cells = [(Interval(0, SCALE), Interval(0, SCALE//2), Interval(0, SCALE//2))]
    count = 0
    while cells:
        v, a, z = cells.pop()
        count += 1
        if (v**2 - al).lo > 0 or ((1+v)*z - (1-al)).lo > 0:
            continue
        if any(value(al, v, a, z).excludes_zero() for value in values):
            continue
        if determinant(partials, al, v, a, z, mode).excludes_zero():
            continue
        box = [v, a, z]
        i = max(range(3), key=lambda j: box[j].hi-box[j].lo)
        interval = box[i]
        mid = (interval.lo+interval.hi)//2
        if mid == interval.lo:
            raise ArithmeticError(f"Undecided interval on slab {start}, mode {mode}")
        for half in (Interval(interval.lo, mid), Interval(mid, interval.hi)):
            child = box.copy()
            child[i] = half
            cells.append(child)
    return count


if __name__ == "__main__":
    check_projections()
    values, partials = original_equations()
    for mode, starts in SLABS.items():
        count = sum(certify_slab(k, mode, values, partials) for k in starts)
        print(f"{mode}: covered all {len(starts)} projected roots, checked {count:,} boxes")
