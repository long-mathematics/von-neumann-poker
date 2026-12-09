"""Exact finite checks for Kuhn mismatch, block strategies, and post-check regret."""

from fractions import Fraction
from itertools import product
from math import floor, lcm


def thresholds(n, bet):
    mu = bet * (n - 1) / ((1 + bet) * (2 + bet))
    nu = (n - 1) / (1 + bet)
    lam = mu + nu
    return mu, nu, lam, floor(mu) + 1, n - floor(lam), n - floor(nu)


def scaled_payoffs(n, bet):
    """The equilibrium value and terminal payoffs in common integer units."""
    mu, nu, lam, d1, d0, d2 = thresholds(n, bet)
    unit = lcm(mu.denominator, nu.denominator, lam.denominator)
    chip = bet.denominator
    stake = chip + bet.numerator
    value = (-bet * (n - 1) * (bet * n + 2) / ((1 + bet) * (2 + bet) ** 2)
             + (mu % 1) * (1 - mu % 1) + bet * (nu % 1) * (1 - nu % 1))
    mixed = value * unit * chip
    assert mixed.denominator == 1
    # Each tuple gives payoff with the opponent folding and checking,
    # then the two changes when she calls or bets, in units of 1/chip.
    choices = []
    against_y = []
    for c in range(1, n + 1):
        choices_at_c = {}
        payoffs_at_c = {}
        for action in "BKF":
            base, changes_z, changes_w = 0, [], []
            against = 0
            for d in range(1, n + 1):
                sign = (c > d) - (c < d)
                first = after_call = after_bet = 0
                if c != d:
                    if action == "B":
                        first, after_call = chip, sign * stake
                        after_bet = first
                    else:
                        first = after_call = sign * chip
                        after_bet = sign * stake if action == "K" else -chip
                z, w = after_call - first, after_bet - first
                gamma = (lam % 1 if d == d0 else int(d > d0))
                eta = (mu % 1 if d == d1 else nu % 1 if d == d2
                       else int(d < d1 or d > d2))
                against += first * unit + z * int(gamma * unit) + w * int(eta * unit)
                base += first
                changes_z.append(z)
                changes_w.append(w)
            choices_at_c[action] = (base, changes_z, changes_w)
            payoffs_at_c[action] = against
        choices.append(choices_at_c)
        against_y.append(payoffs_at_c)
    assert sum(max(row.values()) for row in against_y) == mixed
    for c in range(1, n + 1):
        row = against_y[c - 1]
        if c < d1:
            cost = (2 + 2 * bet) * (mu - c) + 2 + bet
            action = "K"
        elif d1 < c < d2:
            if c < d0:
                cost = 2 * (c - 1 - mu)
            elif c == d0:
                cost = bet * floor(lam) - 2 * mu
            else:
                cost = bet * (1 + 2 * (n - c) - 2 * nu)
            action = "B"
        elif c > d2:
            cost = (2 + 2 * bet) * (nu - (n - c)) - (2 + bet)
            action = "F"
        else:
            continue
        assert max(row.values()) - row[action] == cost * chip * unit
    return choices, against_y, int(mixed), unit


def responses(choices, plan):
    rows = [card[action] for card, action in zip(choices, plan)]
    z = [sum(column) for column in zip(*(row[1] for row in rows))]
    w = [sum(column) for column in zip(*(row[2] for row in rows))]
    guarantee = sum(row[0] for row in rows) + sum(min(a, 0) + min(b, 0) for a, b in zip(z, w))
    return guarantee, z, w


def check_all_plans(n, bet):
    choices, against, mixed, unit = scaled_payoffs(n, bet)
    _, _, _, d1, d0, d2 = thresholds(n, bet)
    radius = min(d0 - d1, d2 - d0) - 1
    assert radius >= 1
    band = against[d0 - radius - 1:d0 + radius]
    price = min(max(row.values()) - row["B"] for row in band)
    assert price > 0
    for plan in product("BKF", repeat=n):
        guarantee, _, _ = responses(choices, plan)
        low, high = plan[:d0 - 1].count("B"), plan[d0:].count("B")
        mismatch = bet.numerator * high - (2 * bet.denominator + bet.numerator) * low
        assert mixed - guarantee * unit >= min(price, unit * radius * abs(mismatch))
    return 3 ** n


def check_construction(n, bet, radius):
    choices, against, mixed, unit = scaled_payoffs(n, bet)
    mu, _, _, d1, d0, d2 = thresholds(n, bet)
    middle = d2 - d1 - 1
    s = 2 / ((1 + bet) * (2 + bet))
    chip = bet.denominator
    center = round(s * (n - 1))
    for high in range(center - radius, center + radius + 1):
        low = round(bet * high / (2 + bet))
        calls = n - d2 - high
        plan = ("B" * low + "F" * (d1 - low + middle - calls)
                + "K" * (2 * calls + 1) + "B" * high)
        assert 0 < low < d1 and 0 < calls < middle and len(plan) == n
        assert all(row[a] == max(row.values()) for a, row in zip(plan, against))
        guarantee, z, w = responses(choices, plan)
        delta = (bet * high - (2 + bet) * low) * chip
        assert z[d0 - 1] == delta and all(v >= delta for v in z[:d0 - 1])
        assert all(v <= delta for v in z[d0:])
        u = ((2 + 2 * bet) * calls + bet - 2 * middle) * chip
        assert (w[d1 - 1], w[d2 - 1]) == (u, 0)
        assert all(w[d1 - i - 1] == u - 2 * i * chip for i in range(1, d1 - low + 1))
        assert all(w[d1 + i - 1] == u + 2 * i * chip for i in range(1, middle - calls + 1))
        assert all(w[d2 - i - 1] == 2 * bet.numerator * i for i in range(1, calls + 1))
        assert all(w[d2 + i - 1] == -2 * bet.numerator * i for i in range(1, calls + 1))
        assert all(v < 0 for v in w[:low - 1] + w[n - high:])

        # w and u are measured in units of 1/chip. At d2, w is zero.
        boundary = (mu % 1) * max(u, 0) + (1 - mu % 1) * max(-u, 0)
        outside = w[:d1 - 1] + w[d2:]
        post_check = (sum(max(v, 0) for v in outside)
                      + sum(max(-v, 0) for v in w[d1:d2 - 1]) + boundary)
        steps = floor(abs(u) / (2 * chip))
        assert steps <= (d1 - low if u >= 0 else middle - calls)
        ramp_cost = steps * abs(u) - chip * steps * (steps + 1)
        assert post_check == boundary + ramp_cost
        assert post_check <= abs(u) + u**2 / (4 * chip)
        total_loss = Fraction(mixed, unit) - guarantee
        assert 0 <= total_loss - post_check <= n * abs(delta)
    return 2 * radius + 1


if __name__ == "__main__":
    total = check_all_plans(9, Fraction(2)) + check_all_plans(10, Fraction(3, 2))
    cases = [(67, Fraction(7, 5), 2), (80, Fraction(5, 3), 2), (101, Fraction(2), 2),
             (157, Fraction(3, 2), 6), (211, Fraction(5, 3), 8)]
    blocks = sum(check_construction(n, bet, radius) for n, bet, radius in cases)
    print(f"Verified the mismatch bound for {total:,} pure plans and both regret costs for {blocks} block plans.")
