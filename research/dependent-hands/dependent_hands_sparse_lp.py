#!/usr/bin/env python3
"""Exploratory sparse LP for the two-polynomial dependent-hand poker family.

The fixed bet is 2. Hands are cell averages of the symmetric density
1 + theta*p1(x)*p1(y) + eta*p2(x)*p2(y), with uniform marginal distributions.
Sufficient density positivity: abs(theta) + abs(eta) <= 1.

Requires NumPy and SciPy. This is the previously tested floating-point prototype;
it does not certify the continuous game or exclude alternative pure equilibria.
"""

import time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def solve(n, theta, eta, *, with_strategies=False):
    """Return value, mixed fractions, timing, and sparse coefficient count."""
    b = 2.0
    edges = np.linspace(0, 1, n + 1)
    w = 1 / n
    basis = np.array([
        np.ones(n),
        np.diff(edges - edges**2) / w,
        np.diff(2 * edges**3 - 3 * edges**2 + edges) / w,
    ])
    coeff = np.array([1.0, theta, eta])
    kcount = 3
    # Variables: gamma[0:n], t[n:2n], prefix[k,i] for i=0,...,n.
    ix = lambda k, i: 2 * n + k * (n + 1) + i
    ar, ac, av, rhs = [], [], [], []
    suffix = np.cumsum((w * basis)[:, ::-1], axis=1)[:, ::-1] - w * basis
    for i in range(n):
        ar.extend([i, i])
        ac.extend([i, n + i])
        av.extend([(b + 1) * w * np.sum(coeff * basis[:, i] ** 2), -1])
        for k in range(kcount):
            ar.extend([i, i])
            ac.extend([ix(k, i), ix(k, n)])
            av.extend([
                2 * (b + 1) * coeff[k] * basis[k, i],
                -(b + 2) * coeff[k] * basis[k, i],
            ])
        rhs.append(-np.sum(coeff * basis[:, i] * (2 * suffix[:, i] + w * basis[:, i])))

    er, ec, ev = [], [], []
    for k in range(kcount):
        for i in range(n):
            row = k * n + i
            er.extend([row, row, row])
            ec.extend([ix(k, i + 1), ix(k, i), i])
            ev.extend([1, -1, -w * basis[k, i]])

    nvar = 2 * n + kcount * (n + 1)
    aub = coo_matrix((av, (ar, ac)), shape=(n, nvar)).tocsr()
    aeq = coo_matrix((ev, (er, ec)), shape=(kcount * n, nvar)).tocsr()
    bounds = [(0, 1)] * n + [(0, None)] * n
    for _ in range(kcount):
        bounds.extend([(0, 0)] + [(None, None)] * n)

    started = time.time()
    result = linprog(
        np.r_[np.zeros(n), np.full(n, w), np.zeros(kcount * (n + 1))],
        A_ub=aub,
        b_ub=rhs,
        A_eq=aeq,
        b_eq=np.zeros(kcount * n),
        bounds=bounds,
        method="highs",
        options={"dual_feasibility_tolerance": 1e-9, "primal_feasibility_tolerance": 1e-9},
    )
    if not result.success:
        raise RuntimeError(result.message)
    beta = -result.ineqlin.marginals / w
    gamma = result.x[:n]
    mixed = lambda z: np.count_nonzero((z > 1e-6) & (z < 1 - 1e-6)) / n
    summary = {
        "cells": n,
        "value": float(result.fun),
        "mixed_betting_fraction": float(mixed(beta)),
        "mixed_calling_fraction": float(mixed(gamma)),
        "seconds": round(time.time() - started, 3),
        "variables": nvar,
        "stored_nonzeros": aub.nnz + aeq.nnz,
    }
    if with_strategies:
        summary.update(beta=beta, gamma=gamma)
    return summary


if __name__ == "__main__":
    for cells in [80, 160, 320, 640, 1280, 2560]:
        print(solve(cells, theta=0.0, eta=0.8), flush=True)
