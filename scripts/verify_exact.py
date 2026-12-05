#!/usr/bin/env python3
"""Reproduce exact certificates and independently check retained raise witnesses.

Uses only Python's standard library. It does not run an optimizer or prove
the infinite theorems by finite testing. Historical result files are read-only.
"""

from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def stable(value):
    """Ignore elapsed time and informational decimal field renderings."""
    if isinstance(value, dict):
        return {key: stable(item) for key, item in value.items()
                if key != "seconds" and not key.startswith("decimal_")}
    if isinstance(value, list):
        return [stable(item) for item in value]
    return value


def reproduce(script: str, expected: str) -> dict:
    result = subprocess.run(
        [sys.executable, str(ROOT / script)],
        cwd=(ROOT / script).parent,
        check=True,
        capture_output=True,
        text=True,
        timeout=300,
    )
    actual = json.loads(result.stdout)
    saved = json.loads((ROOT / expected).read_text())
    if stable(actual) != stable(saved):
        raise AssertionError(f"Exact output differs from retained certificate: {script}")
    print(f"PASS {script}")
    return {"script": script, "expected": expected, "status": actual["status"],
            "counts": actual.get("counts"), "saved_output_matches": True}


def payoff(first: int, second: int, sign: int, bet: Fraction,
           raise_amount: Fraction) -> Fraction:
    """Direct game tree; independent of the MILP and its prefix aggregation."""
    if first == 0:
        return Fraction(sign)  # check and showdown
    if second == 0:
        return Fraction(1)  # second player folds
    if second == 1:
        return sign * (1 + bet)  # called opening bet
    if first == 1:
        return -(1 + bet)  # first player folds to a raise
    return sign * (1 + bet + raise_amount)


def check_witnesses(path: str) -> list[dict]:
    document = json.loads((ROOT / path).read_text())
    bet = Fraction(document["bet"])
    raise_amount = Fraction(document["raise_amount"])
    if not document["results"]:
        raise AssertionError(f"No retained witnesses in {path}")
    verified = []
    for result in document["results"]:
        if result["evidence"] != "exact_pure_equilibrium":
            raise AssertionError(f"Expected a retained positive witness in {path}")
        n = result["n"]
        first, second = result["first_player_plans"], result["second_player_plans"]
        if n < 2 or len(first) != n or len(second) != n:
            raise AssertionError("Malformed strategy length")
        if any(plan not in (0, 1, 2) for plan in first + second):
            raise AssertionError("Unknown pure plan")
        first_total = Fraction(0)
        second_total = Fraction(0)
        for i in range(n):
            gains = [sum((payoff(plan, second[j], 1 if i > j else -1,
                                bet, raise_amount)
                          for j in range(n) if j != i), Fraction(0))
                     for plan in range(3)]
            if gains[first[i]] != max(gains):
                raise AssertionError(f"First-player improving deviation at n={n}, card={i}")
            first_total += gains[first[i]]
        for j in range(n):
            losses = [sum((payoff(first[i], plan, 1 if i > j else -1,
                                 bet, raise_amount)
                           for i in range(n) if i != j), Fraction(0))
                      for plan in range(3)]
            if losses[second[j]] != min(losses):
                raise AssertionError(f"Second-player improving deviation at n={n}, card={j}")
            second_total += losses[second[j]]
        audit = result["exact_audit"]
        if first_total != second_total or first_total != Fraction(audit["payoff_total"]):
            raise AssertionError("Retained total disagrees with direct ordered-deal payoff")
        value = first_total / (n * (n - 1))
        if value != Fraction(audit["payoff_per_deal"]):
            raise AssertionError("Retained normalized value disagrees")
        verified.append({"file": path, "n": n, "bet": str(bet),
                         "raise_amount": str(raise_amount), "value": str(value),
                         "per_hand_plans_checked": 6 * n,
                         "arithmetic": "fractions.Fraction"})
        print(f"PASS {path}: n={n}, exact value={value}")
    return verified


def main() -> None:
    certificates = [
        reproduce("research/newman/newman_extension_check.py",
                  "research/newman/newman_verification.json"),
        reproduce("research/newman/newman_pure_player2_check.py",
                  "research/newman/newman_pure_player2_verification.json"),
        reproduce("research/quadratic-bets/sqrt2_overlap_certificate.py",
                  "research/quadratic-bets/sqrt2_overlap_certificate.json"),
    ]
    witnesses = []
    for path in ("research/raises/examples/raise_smoke_31.json",
                 "research/raises/examples/raise_smoke_rational.json"):
        witnesses.extend(check_witnesses(path))
    report = {"status": "all exact checks passed", "certificates": certificates,
              "retained_raise_witnesses": witnesses,
              "scope": "Exact finite verification; infinite theorems are proved in the notes."}
    output = ROOT / "build" / "exact_verification.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n")
    print("All exact checks passed; report: build/exact_verification.json")


if __name__ == "__main__":
    main()
