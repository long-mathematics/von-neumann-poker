#!/usr/bin/env python3
"""Run exact symbolic certificates and write a bounded report under build/."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import platform
from time import perf_counter

try:
    import sympy
except ModuleNotFoundError as error:
    raise SystemExit(
        "SymPy is required: python -m pip install -r requirements-theory.txt"
    ) from error

ROOT = Path(__file__).resolve().parents[1]


def run_checker(relative_path: str) -> dict:
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(path.stem, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load checker: {relative_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    start = perf_counter()
    result = module.verify()
    if result.get("status") != "passed" or not result.get("cases"):
        raise AssertionError(f"Checker did not certify any cases: {relative_path}")
    elapsed = perf_counter() - start
    print(f"PASS {relative_path}: {len(result['cases'])} cases ({elapsed:.3f}s)")
    return {"script": relative_path, "elapsed_seconds": elapsed, **result}


def main() -> None:
    start = perf_counter()
    checks = [
        run_checker("research/three-player/verify_three_player_density.py"),
        run_checker("research/dependent-hands/verify_fgm_b1_b2.py"),
    ]
    report = {
        "status": "all exact theory certificates passed",
        "python_version": platform.python_version(),
        "sympy_version": sympy.__version__,
        "elapsed_seconds": perf_counter() - start,
        "checks": checks,
        "scope": "Exact finite algebraic certificates; the analytic theorems are proved in the accompanying notes.",
    }
    output = ROOT / "build" / "theory_verification.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(f"All theory certificates passed (SymPy {sympy.__version__}); report: build/theory_verification.json")


if __name__ == "__main__":
    main()
