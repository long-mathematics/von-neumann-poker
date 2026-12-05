#!/usr/bin/env python3
"""Check the small floating-point hull/direct-optimization comparison."""

import json
from pathlib import Path
import sys

data = json.loads(Path(sys.argv[1]).read_text())
assert data["N"] == 1000, "The smoke check is specified through deck size 1000"
assert data["infeasible_selected"] == 0
assert data["brute_force_max_error_through_1000"] < 1e-8
assert data["prefixes"][-1]["N"] == 1000
print("Numerical smoke check passed: no infeasible selections; direct comparison < 1e-8.")
print("This floating-point comparison is not an exact or interval certificate.")
