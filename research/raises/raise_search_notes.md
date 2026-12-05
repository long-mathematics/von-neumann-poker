# Finite poker with one raise: unrestricted pure-equilibrium research

## Research target

Theorem 62 and Corollary 63 of Kulhia and Kuikanmäki, *Solutions to Twenty-Eight Problems on von Neumann Poker* (December 4, 2026), characterize equilibria in a particular six-threshold family. Chapter 23 leaves open whether other deck sizes admit pure equilibria of another form. The first target is eventual completeness of the **deck-size existence classification**, beginning with opening bet B=2 and additional raise R=6. It is not a claim that every equilibrium profile has six thresholds: indifferent actions can be rearranged into nonthreshold profiles.

Source: https://zenodo.org/records/24840890 . The source-code version examined was https://github.com/jaakkokulhia/game-theory-pack/tree/0d1d468 .

## Game and complete feasibility formulation

Two distinct cards are dealt uniformly without replacement from 1,...,n. Each player antes 1. Player 1's reduced plans at each card are check, bet-and-fold, and bet-and-call. Player 2's reduced plans are fold, call, and raise. B is the additional opening bet, and R is the additional raise. After a call the winner's net payoff is 1+B; after a called raise it is 1+B+R. Checking gives the higher card 1. Folding to an initial bet loses 1; folding to a raise loses 1+B.

Let A[ip,jq] be Player 1's payoff, with its same-card diagonal set to zero. Binary one-hot variables x[ip] and y[jq] choose a plan at every private card. Introduce payoff bounds l[j] and u[i]:

```
sum_p x[i,p] = 1                      for every i
sum_q y[j,q] = 1                      for every j
l[j] <= sum_i,p A[i,p,j,q] x[i,p]     for every j,q
u[i] >= sum_j,q A[i,p,j,q] y[j,q]     for every i,p
sum_i u[i] <= sum_j l[j]
```

This model has no big-M coefficients or products of decision variables and does not assume a strategy shape. Its feasibility is equivalent to pure-equilibrium existence: the lower bound on Player 1's guaranteed total cannot exceed the profile payoff, which cannot exceed the upper bound on Player 2's conceded total. The last inequality forces equality throughout. Per-card pure deviations suffice because payoffs are linear in each player's randomized strategy.

The conceptual model has 6n binary variables and 2n payoff auxiliaries. The supplied implementation adds 6n continuous prefix-count variables, giving **14n variables, 14n+1 constraints, and O(n) nonzeros**. Prefix counts exactly aggregate lower and higher opposing cards and avoid a dense n-by-n payoff matrix. The prefix variables require no integrality declaration: their recurrence and the binary plan choices make their feasible values integral automatically.

If the binary requirements on x and y are relaxed to the interval [0,1], the same inequalities characterize mixed equilibria: the weak-duality sandwich still forces both strategies to be optimal. This gives an immediate sparse LP research direction for values at deck sizes without pure equilibria. The supplied CLI currently searches pure profiles; implementing rational reconstruction and exact primal-dual verification for the relaxed LP is a separate next step.

Rational B and R are multiplied by their common denominator to obtain integer coefficients. The solver still uses floating-point arithmetic. An accepted positive profile is checked independently using Python's unbounded integers and the terminal game rules. `--direct-audit` additionally enumerates every distinct ordered deal; it is slower, O(n^2), and cross-checks the default exact aggregation audit.

**Solver-reported infeasibility is not an exact proof.** The JSON marks it as numerical evidence, with `infeasibility_exactly_certified: false`. Formal exclusion needs an independently checked infeasibility certificate or a mathematical argument. Time limits and backend errors remain unresolved cases. A finite sweep does not establish an eventual theorem.

## Running the search

Python 3.10 or newer, NumPy, and SciPy are required. The HiGHS backend is provided through SciPy. Gurobi additionally requires `gurobipy` and a usable license.

```
python raise_pure_search.py --backend highs --bet 2 --raise 6 --n-min 2 --n-max 140 --time-limit 30 --threads 1 --output raise_B2_R6.json

python raise_pure_search.py --backend gurobi --bet 3/2 --raise 2 --n-min 2 --n-max 500 --time-limit 60 --threads 4 --output raise_B3over2_R2.json

python raise_pure_search.py --backend highs --bet 2 --raise 6 --n-min 31 --n-max 31 --direct-audit --export-lp lp_models --output raise_check_31.json
```

The time limit applies to each deck size. The JSON is checkpointed after each completed instance. It includes solver versions/status, model dimensions, selected plans, exact deviation gains, and exact rational payoffs. A value in `payoff_total` is summed over n(n-1) ordered deals; `payoff_per_deal` is the expected net payoff.

`--export-lp DIRECTORY` writes standard CPLEX LP-format models, suitable for import into CPLEX, Gurobi, COPT, and other compatible solvers. Export filenames depend on deck size; use a separate export directory for each bet/raise pair to prevent overwriting. Solving an exported model externally does not automatically invoke this script's exact audit; import the selected binary plans and call `audit_profile` or implement the same independent game-rule check. The export path is portable, but the Gurobi backend and commercial imports were not exercised in the recorded environment.

On a multicore workstation, benchmark several independent single-thread or small-thread runs against a single many-thread run. Different bet/raise pairs are naturally independent. No speedup or maximum solvable deck size is promised; MILP search can become difficult despite the small sparse formulation.

## Pilot evidence already obtained

An earlier dense prototype, using SciPy 1.17.0 / HiGHS in the original research environment, tested all 139 deck sizes n=2,...,140 for B=2,R=6 in about **31.6 seconds**. It found 62 feasible cases, all independently checked with exact integer payoffs, and reported 77 infeasible cases, with no timeouts. This timing belongs to the earlier dense prototype, not a benchmark of the new prefix formulation of a separate workstation.

The feasible deck sizes were:

```
2, 3, 7-12, 31-36, 40-45, 49-54, 73-78, 82-87, 91-96,
115-120, 124-129, 133-138.
```

They agree exactly with the paper's Table 14, whose search was restricted to thresholds within two cards of the continuous cut points. The pilot allowed all plan profiles. This is stronger computational evidence for the same existence pattern, not an all-n proof. The preserved [raise_pilot_summary.json](raise_pilot_summary.json) contains the complete feasible/infeasible deck-size lists and aggregate evidence. Per-instance timing logs and all individual pilot profiles were not retained, so that file is explicitly a summary, not a fabricated raw solver log.

The polished implementation was smoke-checked on n=31,B=2,R=6 and n=2,B=1/2,R=3/2, including the independent direct-deal audit and LP export. The larger positive case has exact total payoff 90 and expected payoff 3/31.

## Two partial canonicalization lemmas

These elementary deductions help reduce the open classification problem. They concern existence of a reordered equilibrium, not the shape of every equilibrium. Their priority against all earlier literature has not been checked.

### 1. Sort Player 1's responses to raises among his betting cards

Any pure equilibrium can be changed without altering Player 1's betting set, so all of his bet-fold cards precede all of his bet-call cards among the cards with which he bets.

Let s=1+B and r[j] be Player 2's raising probability. The difference between bet-call and bet-fold at card i is

```
D(i) = 2(s+R) sum_{j<i} r[j] - R sum_j r[j] + R r[i].
D(i+1)-D(i) = (2s+R) r[i] + R r[i+1] >= 0.
```

If a lower card i uses bet-call while a higher card k uses bet-fold, optimality forces D(i)=D(k)=0. Thus Player 2 never raises on [i,k]. Swap the two plans. Player 1 remains indifferent at both cards. Player 2's fold/call payoffs are unchanged; her raise becomes weakly less attractive only on [i,k], where she never used it. The pair remains an equilibrium. Repeating removes inversions.

### 2. Sort Player 2's calls above her folds among her nonraising cards

Any pure equilibrium can also be changed so that all fold cards precede all call cards among Player 2's nonraising cards. Her call-versus-fold comparison is monotone in rank. A lower call and a higher fold force indifference and force Player 1 never to bet on the intervening interval. Moving the call upward preserves her payoff and weakly worsens Player 1's betting deviations on that interval, where he checks.

These transformations are compatible: the first preserves Player 1's betting set, and the second preserves Player 2's raising set. The implementation does not need or impose either restriction; it remains an unrestricted reference model. In a stronger implementation, the restrictions can be added as rigorously justified existence-preserving constraints.

The remaining work is to control the arrangement of checks and raises, prove a canonical threshold equilibrium exists beyond a finite exceptional range, and then apply the paper's arithmetic criteria.
