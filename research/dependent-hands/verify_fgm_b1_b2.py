#!/usr/bin/env python3
"""Reconstruct the negative-FGM resultant and verify its exact root certificates.

Run from any directory. Requires requirements-theory.txt; companion polynomial
and JSON files are read-only. All checked values are exact. The q_decimal fields
are informational and are not proof inputs. Physical existence of a transition
is proved analytically in negative_fgm_transition.md, not inferred from a
resultant root or a numerical approximation.
"""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
import json
from math import gcd, lcm
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parent


def require(condition: bool, message: str) -> None:
    """Keep certificate checks active even when Python is run with -O."""
    if not condition:
        raise AssertionError(message)


def variations(signs: list[int]) -> int:
    nonzero = [sign for sign in signs if sign]
    return sum(left != right for left, right in zip(nonzero, nonzero[1:]))


def primitive_positive_scale(coefficients: list[Fraction]) -> list[Fraction]:
    """Clear denominators and content without changing the polynomial's sign."""
    while coefficients and coefficients[0] == 0:
        coefficients = coefficients[1:]
    if not coefficients:
        return []
    denominator = reduce(lcm, (value.denominator for value in coefficients), 1)
    integers = [int(value * denominator) for value in coefficients]
    content = reduce(gcd, (abs(value) for value in integers), 0)
    return [Fraction(value // content) for value in integers]


def negative_remainder(dividend: list[Fraction], divisor: list[Fraction]) -> list[Fraction]:
    remainder = list(dividend)
    while len(remainder) >= len(divisor):
        quotient = remainder[0] / divisor[0]
        remainder = [
            left - quotient * right
            for left, right in zip(remainder[:len(divisor)], divisor)
        ] + remainder[len(divisor):]
        while remainder and remainder[0] == 0:
            remainder = remainder[1:]
    return primitive_positive_scale([-value for value in remainder])


def rational_sturm_signs(coefficients: list[str], endpoints: tuple[str, str]) -> list[list[int]]:
    """A second Sturm implementation using only Fraction and Euclidean division."""
    polynomial = [Fraction(value) for value in coefficients]
    degree = len(polynomial) - 1
    derivative = [Fraction(degree - index) * value
                  for index, value in enumerate(polynomial[:-1])]
    chain = [primitive_positive_scale(polynomial), primitive_positive_scale(derivative)]
    while len(chain[-1]) > 1:
        remainder = negative_remainder(chain[-2], chain[-1])
        require(bool(remainder), "Specialized polynomial has a nonconstant repeated factor")
        chain.append(remainder)
    answer = []
    for endpoint in endpoints:
        point = Fraction(endpoint)
        signs = []
        for polynomial in chain:
            value = Fraction(0)
            for coefficient in polynomial:
                value = value * point + coefficient
            signs.append(int(value > 0) - int(value < 0))
        answer.append(signs)
    return answer


def verify() -> dict:
    alpha, v, a, z = s.symbols("al v a z")
    scaled_v = v * (1 + v)**2
    scaled_w = v * (1 - 2 * alpha - v)
    lower_endpoint = scaled_v * (1 - a) * (1 - 2 * a) - (1 - v) * (alpha + v)
    upper_endpoint = 2 * z * (1 + v) * (
        alpha - v**2 + 3 * v * (1 + v) * z - 2 * v * (1 + v) * z**2
    ) - (1 - alpha) * (alpha + v) * (1 - v + 2 * v * z)
    caller_balance = alpha * z * (alpha + v + scaled_w * (1 - z)) - a * (
        alpha + v - scaled_w * (1 - a)
    )

    polynomial_expression = s.sympify(
        (ROOT / "fgm_critical_polynomial.txt").read_text(), locals={"al": alpha, "v": v},
    )
    polynomial = s.Poly(polynomial_expression, alpha, v, domain=s.ZZ)
    require(polynomial.degree(alpha) == 18 and polynomial.degree(v) == 23,
            "Critical polynomial has unexpected bidegree")
    require(polynomial.total_degree() == 31 and len(polynomial.terms()) == 326,
            "Critical polynomial has unexpected total degree or term count")
    resultant = s.resultant(s.resultant(lower_endpoint, caller_balance, a), upper_endpoint, z)
    require(s.expand(resultant - 16 * v**7 * (v + 1)**8 * (alpha + v)**2
                     * polynomial_expression) == 0, "Resultant factorization failed")

    rows = json.loads((ROOT / "fgm_b1_b2_sturm_certificate.json").read_text())
    require(isinstance(rows, list) and len(rows) == 2,
            "Expected exactly two retained transition certificates")
    require([row["b"] for row in rows] == [1, 2], "Expected bets one and two, once each")
    cases = []
    for row in rows:
        bet = row["b"]
        alpha0 = s.Rational(row["alpha"])
        require(alpha0 == s.Rational(bet, bet + 2), f"b={bet}: wrong transformed bet")
        lo, hi = map(s.Rational, row["guard_interval"])
        require(0 < lo < hi < 1, f"b={bet}: invalid physical guard")
        onset_value = lo**2 * (3 + lo) - alpha0 * (1 - lo)
        upper_gap = hi**2 - alpha0
        require(onset_value < 0 and upper_gap > 0, f"b={bet}: guard does not enclose all transitions")
        require(onset_value == s.Rational(row["onset_polynomial_at_guard_lower"]),
                f"b={bet}: retained onset value differs")
        require(upper_gap == s.Rational(row["upper_guard_squared_minus_alpha"]),
                f"b={bet}: retained upper guard value differs")

        specialized = s.Poly(polynomial_expression.subs(alpha, alpha0), v,
                             domain=s.QQ).clear_denoms()[1].primitive()[1]
        coefficients = [str(coefficient) for coefficient in specialized.all_coeffs()]
        require(specialized.degree() == 23, f"b={bet}: specialized degree is not 23")
        require(coefficients == row["integer_polynomial_coefficients_descending"],
                f"b={bet}: retained polynomial coefficients differ")
        chain = s.sturm(specialized.as_expr(), v)
        signs_lo = [int(s.sign(term.subs(v, lo))) for term in chain]
        signs_hi = [int(s.sign(term.subs(v, hi))) for term in chain]
        require(signs_lo == row["sturm_signs_lower"] and signs_hi == row["sturm_signs_upper"],
                f"b={bet}: retained Sturm signs differ")
        independent_signs = rational_sturm_signs(coefficients, tuple(row["guard_interval"]))
        require(independent_signs == [signs_lo, signs_hi],
                f"b={bet}: independent rational Sturm implementation disagrees")
        counts = [variations(signs_lo), variations(signs_hi)]
        require(counts == row["sturm_variations"], f"b={bet}: retained variations differ")
        require(counts[0] - counts[1] == row["root_count"] == 1,
                f"b={bet}: expected exactly one algebraic candidate")

        lower, upper = map(s.Rational, row["v_isolation"])
        require(lo < lower < upper < hi, f"b={bet}: root isolation lies outside guard")
        require(specialized.eval(lower) * specialized.eval(upper) < 0,
                f"b={bet}: root isolation does not bracket a root")
        require(lower**2 * (3 + lower) > alpha0 * (1 - lower) and upper**2 < alpha0,
                f"b={bet}: isolated interval is outside the physical transition range")
        q_lower = lower * (1 + lower) / (alpha0 + lower)
        q_upper = upper * (1 + upper) / (alpha0 + upper)
        require([str(q_lower), str(q_upper)] == row["q_isolation"],
                f"b={bet}: transformed q isolation differs")
        cases.append({
            "bet": bet,
            "degree": specialized.degree(),
            "sturm_chain_length": len(chain),
            "sturm_variations": counts,
            "root_count": 1,
            "rational_root_isolations_checked": 2,
            "independent_fraction_sturm_agrees": True,
        })

    return {
        "status": "passed",
        "scope": "Exact elimination and root certificates; physical existence is established in the proof note",
        "resultant_identity_checked": True,
        "critical_polynomial_bidegree": [polynomial.degree(alpha), polynomial.degree(v)],
        "critical_polynomial_terms": len(polynomial.terms()),
        "cases": cases,
        "informational_fields_excluded": ["q_decimal"],
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
