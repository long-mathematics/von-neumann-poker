"""Eventual bet-two formulas from the finite reductions in rational-periods.md."""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor


def increment(left, right):
    """Change in the return to betting after a check at the next rank."""
    return 2 * int(right == "F") - 2 * (int(left == "K") + int(right == "K"))


def boundary_regret(actions, anchor, value, probability, left_bets):
    """Sum the opponent's gains on a boundary and its two adjacent ramps."""
    gains = [0] * len(actions)
    gains[anchor] = value
    for i in range(anchor - 1, -1, -1):
        gains[i] = gains[i + 1] - increment(actions[i], actions[i + 1])
    for i in range(anchor + 1, len(actions)):
        gains[i] = gains[i - 1] + increment(actions[i - 1], actions[i])
    result = probability * max(value, 0) + (1 - probability) * max(-value, 0)
    for i, gain in enumerate(gains):
        if i != anchor:
            bets = (i < anchor) == left_bets
            result += max(gain if bets else -gain, 0)
    # Beyond the two ends the canonical bulk has the correct signs.
    if left_bets:
        assert gains[0] <= 0 <= gains[-1]
    else:
        assert gains[-1] <= 0 <= gains[0]
    return result


def mixed_value(n):
    m = n - 1
    phi, psi = F(m, 6) % 1, F(m, 3) % 1
    return -F(n*n - 1, 12) + phi*(1 - phi) + 2*psi*(1 - psi)


def direct_first_loss(plan):
    """Compute an actual guarantee from opening and post-check best replies."""
    n = len(plan)
    totals = {a: plan.count(a) for a in "BKF"}
    below = dict.fromkeys("BKF", 0)
    guarantee = 0
    for rank, action in enumerate(plan, start=1):
        above_b = totals["B"] - below["B"] - (action == "B")
        above_k = totals["K"] - below["K"] - (action == "K")
        above_f = totals["F"] - below["F"] - (action == "F")
        guarantee += n - 1 if action == "B" else 2*rank - n - 1
        guarantee += min(0, 2*above_b - 4*below["B"])
        guarantee += min(0, 2*(above_k - below["K"]) - 2*above_f)
        below[action] += 1
    return mixed_value(n) - guarantee


def first_loss(residue):
    # Moving n by 12 leaves the four letters and both boundary returns invariant.
    n = 1200 + residue
    m = n - 1
    mu, nu = F(m, 6), F(m, 3)
    phi, psi = mu % 1, nu % 1
    d1, d2 = floor(mu) + 1, n - floor(nu)
    middle, high = d2 - d1 - 2, n - d2 - 1
    best = None
    witness = None
    for letters in product("BKF", repeat=4):
        a, b, c, d = letters
        defect = (4 * phi * (a == "K") + 2 * (1 - phi) * (b == "B")
                  + 2 * (1 - psi) * (c == "B") + 2 * psi * (c == "F")
                  + (2 + 6 * psi) * (d == "F"))
        if defect > 2:
            continue
        for q in range(ceil(F(middle, 3) - 6), floor(F(middle, 3) + 6) + 1):
            high_bets = high - q + (c == "B") + (d == "B")
            if high_bets % 2:
                continue
            low_bets = high_bets // 2 - (a == "B") - (b == "B")
            for u in range(q - 6, q + 7):
                w1 = 4 * u + 2 * q - 2 * middle + 2 * (letters[1:].count("K") - letters[1:].count("F"))
                w2 = 2 * (q - u + (d == "K") - letters[:2].count("K") - (d == "F"))
                if max(abs(w1), abs(w2)) > 6:
                    continue
                # The long runs which flank both pairs grow under every period shift.
                assert min(low_bets, d1 - 1 - low_bets, u, middle - u, q, high - q) >= 12
                left = "F" * 12 + a + b + "F" * 12
                right = "K" * 12 + c + d + "K" * 12
                loss = (defect + boundary_regret(left, 12, w1, phi, True)
                        + boundary_regret(right, 12, w2, psi, False))
                if best is None or loss < best:
                    best = loss
                    witness = (letters, (low_bets, d1 - 1 - low_bets, middle - u, u, q, high - q))
    assert best is not None and best <= 2
    letters, counts = witness
    for periods in (0, 1):
        runs = [action * (count + periods * growth)
                for action, count, growth in zip("BFFKKB", counts, (1, 1, 4, 2, 2, 2))]
        plan = (runs[0] + runs[1] + "".join(letters[:2]) + runs[2] + runs[3]
                + "".join(letters[2:]) + runs[4] + runs[5])
        assert len(plan) == n + 12*periods
        assert direct_first_loss(plan) == best
    return best


def block_slope(x, a, b):
    return (F(1, 6) * max(0, -4*x) + F(1, 2) * max(-2*a, 2*(a-b))
            + F(1, 3) * max(2*x, 2*(a+b)))


def second_loss(n, calls, low, high):
    """Best reply against the actual pure blocks, summed in chips."""
    m = n - 1
    payoff = 0
    for c in range(1, n + 1):
        call_below = max(0, c - 1 - (n - calls))
        call_above = min(n - c, calls)
        bet_below = min(low, c - 1) + max(0, c - 1 - (n - high))
        bet_above = max(0, low - c) + min(high, n - c)
        bet = m + 2 * call_below - 4 * call_above
        check = 2*c - n - 1
        payoff += max(bet, check + 2*(bet_below - bet_above), check - 2*bet_below)
    return payoff - mixed_value(n)


def second_affine(residue):
    n = 6000 + residue
    m = n - 1
    lam, mu, nu = F(m, 2), F(m, 6), F(m, 3)
    # Integer counts whose offsets fit the proved slope bounds.
    candidates = []
    for calls in range(ceil(lam - 2), floor(lam + 2) + 1):
        for low in range(ceil(mu - 2), floor(mu + 2) + 1):
            for high in range(ceil(nu - 5), floor(nu + 5) + 1):
                slope = block_slope(calls - lam, low - mu, high - nu)
                candidates.append((slope, calls, low, high))
    slope = min(row[0] for row in candidates)
    assert slope <= F(1, 2)
    intercepts = []
    for rate, calls, low, high in candidates:
        if rate == slope:
            loss = second_loss(n, calls, low, high)
            assert second_loss(n + 6, calls + 3, low + 1, high + 2) == loss + 6*slope
            intercepts.append(loss - slope*n)
    return slope, min(intercepts)


def check_two_block_dominance():
    """Compare with every pure betting set, including nonintegral pivot ratios."""
    sets = 0
    for bet in [F(1, 4), F(2, 3), F(1), F(2), F(3), F(11, 7)]:
        p, q = bet.numerator, bet.denominator
        for n in range(3, 10):
            for bets in product((0, 1), repeat=n):
                total = sum(bets)
                pivot_count = (p * total) // (2 * (p + q))
                # Move the pivot to the bottom only when the right plateau is better.
                low = pivot_count + int(-2 * q * pivot_count > p * (2 * pivot_count + 2 - total))
                high = total - low
                seen = 0
                for rank, current in enumerate(bets, start=1):
                    above = total - seen - current
                    original = max(-2 * q * seen, p * (seen - above))
                    low_seen = min(rank - 1, low)
                    high_seen = max(0, rank - 1 - (n - high))
                    block_below = low_seen + high_seen
                    block_above = max(0, low - rank) + min(high, n - rank)
                    reduced = max(-2 * q * block_below, p * (block_below - block_above))
                    assert reduced <= original
                    seen += current
                sets += 1
    return sets


if __name__ == "__main__":
    sets = check_two_block_dominance()
    print(f"Verified pointwise two-block dominance on {sets:,} pure betting sets across six bets.")
    first = [first_loss(r) for r in range(12)]
    second = [second_affine(r) for r in range(6)]
    assert first == [F(2, 3), 0, F(1, 3), 0, 1, F(2, 3), F(5, 3), 0, F(4, 3), 2, 0, F(2, 3)]
    assert second == [(F(1, 6), -F(2, 3)), (0, 0), (F(1, 6), F(4, 3)),
                      (F(1, 3), -1), (F(1, 2), 1), (F(1, 3), -F(1, 3))]
    print("Bet two, first-player loss by residue mod 12:", ", ".join(map(str, first)))
    print("Bet two, second-player (slope, intercept) by residue mod 6:",
          ", ".join(f"({a}, {b})" for a, b in second))
