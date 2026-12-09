"""Certify the two horizontal slices for the explicit exceptional three-player bet."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dependent-hands"))
from dyadic_interval import SCALE, rational


def verify():
    root = rational(13).sqrt()
    b = 162/(81+(81**2+1296*(5-root)**2).sqrt())
    C, B, L = rational(1, 2), (1+root)/6, rational(3, 2)
    A = b*(5-root)/9
    width = (2*b+3)*A

    def thresholds(c):
        amin = (2*(b+3)*C*c+3*A-3*(b+3)*C+3*b)/(6*A)
        emin = (2*B*c+3*B-2*C-3)/(6*B-2*C)
        upper = -(L*amin+b*emin+A*((2*b+3)*c-2*b-6)+2*b*(1-B))
        return upper-width, upper

    assert (thresholds(rational(0))[0]-L-b).lo > 0
    assert thresholds(rational(1))[1].hi < 0
    low, high = thresholds(rational(1, 2))
    assert (low-b).lo > 0 and (L-low).lo > 0
    assert (high-L).lo > 0 and (L+b-high).lo > 0
    # Here b < low < L < high < b+L, so only the displayed square terms occur.
    bottom = low**2-(low-b)**2
    top = high**2-(high-b)**2-(high-L)**2
    density = (top-bottom)/(4*L*b)
    ambient = width/(width+L*(b+3)*C/(3*A)+b*B/(3*B-C))
    assert 20449884*SCALE < 10**8*density.lo <= 10**8*density.hi < 20449886*SCALE
    assert 8651686*SCALE < 10**8*ambient.lo <= 10**8*ambient.hi < 8651688*SCALE


if __name__ == "__main__":
    verify()
    print("Exceptional C=1/2 density in (0.20449884,0.20449886), ambient volume in (0.08651686,0.08651688).")
