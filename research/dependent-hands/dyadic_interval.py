"""Outward-rounded intervals used by the dependent-hand certificates."""
from math import isqrt

SCALE = 1 << 64


class Interval:
    """Endpoints are integers in units of 2^-64. Every product rounds outwards."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        if isinstance(other, int):
            return Interval(self.lo + other*SCALE, self.hi + other*SCALE)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, int):
            endpoints = (self.lo*other, self.hi*other)
            return Interval(min(endpoints), max(endpoints))
        endpoints = (self.lo*other.lo, self.lo*other.hi, self.hi*other.lo, self.hi*other.hi)
        return Interval(min(endpoints)//SCALE, -((-max(endpoints))//SCALE))

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if not isinstance(exponent, int) or exponent < 1:
            raise ValueError("Expected a positive integer exponent")
        return self if exponent == 1 else self * self**(exponent-1)

    def reciprocal(self):
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("Interval contains zero")
        return Interval(SCALE*SCALE//self.hi, -((-SCALE*SCALE)//self.lo))

    def __truediv__(self, other):
        if isinstance(other, int):
            other = rational(other)
        return self * other.reciprocal()

    def __rtruediv__(self, other):
        return other * self.reciprocal()

    def sqrt(self):
        if self.lo < 0:
            raise ValueError("Negative square-root argument")
        return Interval(isqrt(self.lo*SCALE), isqrt(self.hi*SCALE)+1)

    def excludes_zero(self):
        return self.lo > 0 or self.hi < 0


def rational(numerator, denominator=1):
    return Interval(numerator*SCALE//denominator, -((-numerator*SCALE)//denominator))
