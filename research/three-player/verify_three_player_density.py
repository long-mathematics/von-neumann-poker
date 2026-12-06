#!/usr/bin/env python3
"""Reconstruct the exact algebraic certificates for three-player densities.

Requires the SymPy version pinned in requirements-theory.txt. No approximate
threshold or decimal density is used. The geometric and equidistribution
arguments are proved in three_player_density.md; these checks certify their
algebraic input at bets 1, 2, 3, and 4.
"""

from __future__ import annotations

import json

import sympy as s
from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_gcd, gf_monic, gf_pow_mod, gf_sub


def require(condition: bool, message: str) -> None:
    """Keep certificate checks active even when Python is run with -O."""
    if not condition:
        raise AssertionError(message)


def verify() -> dict:
    z, b, a = s.symbols("z b a")
    ell = (2 * b + 3) * z - b
    upper = (b + 3) * z**2 - b
    numerator = 2 * b**2 * (1 - z) + upper * ell**2
    denominator = 2 * b * (3 - z) * ell

    # Eliminating B=1-A*ell/b from its threshold equation gives N-D*A=0
    # after using 3*A**2=U. Check the polynomial identity before specialization.
    second_threshold = 3 * (1 - a * ell / b) ** 2 - 2 * z * (1 - a * ell / b) - 1
    identity = (
        b**2 * second_threshold
        - (numerator - denominator * a)
        - ell**2 * (3 * a**2 - upper)
    )
    require(s.expand(identity) == 0, "Continuous threshold elimination identity failed")

    r0, r1, r2, r3 = s.symbols("r0 r1 r2 r3")
    relation = (
        (r0 + r2 + r3 * z) * denominator
        + (r1 - r2 * ell / b) * numerator
    )
    cases = []
    for bet, prime in ((1, 11), (2, 37), (3, 11), (4, 151)):
        polynomial = s.Poly(
            (3 * numerator**2 - upper * denominator**2).subs(b, bet), z,
            domain=s.QQ,
        ).clear_denoms()[1].primitive()[1]
        coefficients = [int(coefficient) % prime for coefficient in polynomial.all_coeffs()]
        require(s.isprime(prime), f"b={bet}: modulus is not prime")
        require(polynomial.degree() == 8, f"b={bet}: eliminant degree is not eight")
        require(coefficients[0] != 0, f"b={bet}: degree drops modulo {prime}")
        _, monic = gf_monic(coefficients, prime, ZZ)

        # Rabin's degree-eight criterion: the only prime divisor of 8 is 2.
        fourth_power = gf_pow_mod([1, 0], prime**4, monic, prime, ZZ)
        eighth_power = gf_pow_mod([1, 0], prime**8, monic, prime, ZZ)
        gcd = gf_gcd(monic, gf_sub(fourth_power, [1, 0], prime, ZZ), prime, ZZ)
        require(gcd == [1], f"b={bet}: finite-field gcd certificate failed")
        require(eighth_power == [1, 0], f"b={bet}: Frobenius certificate failed")

        # A rational relation among 1,A,B,C produces this degree-at-most-five
        # polynomial in C. Full column rank forces all four coefficients zero.
        low_degree_relation = s.Poly(relation.subs(b, bet), z)
        require(low_degree_relation.degree() <= 5, f"b={bet}: relation degree exceeds five")
        matrix = s.Matrix([
            [s.diff(coefficient, variable) for variable in (r0, r1, r2, r3)]
            for coefficient in low_degree_relation.all_coeffs()
        ])
        require(matrix.rank() == 4, f"b={bet}: rational-relation coefficient rank is not four")
        cases.append({
            "bet": bet,
            "degree": polynomial.degree(),
            "prime": prime,
            "finite_field_irreducibility_checks": 2,
            "rational_relation_rank": 4,
        })

    return {
        "status": "passed",
        "scope": "Exact algebraic input for the canonical equal-caller-threshold density theorem",
        "symbolic_elimination_identities": 1,
        "cases": cases,
        "decimal_inputs_used": False,
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
