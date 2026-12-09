"""Exact sharp-onset certificates for Kuhn Conjectures 28 and 29 at bet two."""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor

from second_onsets import planes, pure_reply, sharp_second
from check_rational_periods import direct_first_loss, mixed_value, second_loss


FIRST = (F(2, 3), 0, F(1, 3), 0, 1, F(2, 3), F(5, 3), 0, F(4, 3), 2, 0, F(2, 3))
SECOND = ((F(1, 6), -F(2, 3)), (0, 0), (F(1, 6), F(4, 3)),
          (F(1, 3), -1), (F(1, 2), 1), (F(1, 3), -F(1, 3)))
# (low bets, folds, check-calls) in order of first legal deck, 3 through 14.
SEEDS = ((0, 2, 1), (0, 2, 2), (0, 3, 2), (0, 3, 3), (0, 4, 3), (0, 5, 3),
         (0, 5, 4), (1, 4, 3), (1, 5, 3), (1, 5, 4), (1, 6, 4), (1, 6, 5))


def small_mixed_values():
    """Both players' exact strategies, in twelfths, for decks below Theorem 2."""
    # Opening and check-call probabilities, then opponent call and bet probabilities.
    certificates = [
        ([0, 0, 0], [0, 0, 12], [0, 0, 12], [0, 0, 12]),
        ([6, 0, 0, 12], [0, 0, 12, 0], [0, 0, 6, 12], [6, 0, 0, 12]),
        ([4, 0, 0, 0, 8], [0, 0, 4, 12, 4], [0, 2, 0, 10, 12], [8, 0, 0, 4, 12]),
        ([2, 0, 0, 0, 0, 4], [0, 0, 0, 8, 12, 8], [0, 1, 0, 5, 12, 12], [10, 0, 0, 0, 8, 12]),
    ]
    for n, (opening, calling, gamma, eta) in enumerate(certificates, 3):
        assert all(0 <= v <= 12 for row in (opening, calling, gamma, eta) for v in row)
        z, w = [0]*n, [0]*n
        best, base = 0, 0
        for c, (op, call) in enumerate(zip(opening, calling)):
            fold = 12 - op - call
            assert fold >= 0
            payoffs = [0, 0, 0]
            for d in range(n):
                if c == d:
                    continue
                sign = 1 if c > d else -1
                payoffs[0] += 12 + gamma[d]*(3*sign - 1)
                payoffs[1] += 12*sign + eta[d]*2*sign
                payoffs[2] += 12*sign - eta[d]*(1 + sign)
                base += op + (call + fold)*sign
                z[d] += op*(3*sign - 1)
                w[d] += call*2*sign - fold*(1 + sign)
            best += max(payoffs)
        guarantee = base + sum(min(0, a) + min(0, b) for a, b in zip(z, w))
        assert F(guarantee, 12) == mixed_value(n) == F(best, 12)


def first_certificate():
    for first, (low, folds, calls) in enumerate(SEEDS, 3):
        assert 3*low + folds + calls == first and folds >= calls
        for shift in range(3):  # quadratic identities on a fixed residue
            n = first + 12*shift
            l, f, k = low + shift, folds + 5*shift, calls + 4*shift
            h, t = 2*l, f-k
            guarantee = (2*l*n - l*(l+1) - 2*h*h - 2*l*t - t*(t-1)
                         - 2*((k*k)//4) - 2*k*h)
            loss = mixed_value(n) - guarantee
            assert loss == FIRST[n % 12]
            assert direct_first_loss("B"*l + "F"*f + "K"*k + "B"*h) == loss

    # At n = 9,21, the two mixed boundaries force d1 to B or F and d2 to K.
    # Enumerate the complete canonical zero-loss candidates of source Theorem 5(a).
    for n in (9, 21):
        d1, d2 = (n-1)//6 + 1, n - (n-1)//3
        mid = d2-d1-1
        for low in range(d1):
            for a in "BF":
                high_bets = 2*(low + (a == "B"))
                if high_bets > n-d2:
                    continue
                for u in range(mid+1):
                    plan = ("B"*low + "F"*(d1-1-low) + a + "F"*(mid-u) + "K"*u
                            + "K" + "K"*(n-d2-high_bets) + "B"*high_bets)
                    assert direct_first_loss(plan) > 0


def check_rank_envelope():
    for p, q in ((1, 4), (2, 3), (1, 1), (2, 1), (3, 1), (11, 7)):
        for n in range(3, 10):
            for calls, total in product(range(n+1), repeat=2):
                i = (p*total)//(2*(p+q))
                low = i + int(-2*q*i > p*(2*i+2-total))
                high = total-low
                left, middle, right = planes(p, q, n, calls, total)
                score = 0
                for c in range(1, n+1):
                    j = n-c
                    cb, ca = max(0, calls-j-1), min(j, calls)
                    bb = min(c-1, low) + max(0, c-1-(n-high))
                    ba = max(0, low-c) + min(high, j)
                    opening = 2*q*j + p*cb - (2*q+p)*ca
                    best = max(opening, -2*q*bb, p*(bb-ba))
                    assert best == max(left-2*q*c, middle, right-2*p*j)
                    score += best
                assert pure_reply(p, q, n, calls, total) == score


def second_certificate():
    # Exhaust all reduced strategies in the finite prefix.
    for n in range(3, 73):
        best = min(pure_reply(2, 1, n, c, t) for c, t in product(range(n+1), repeat=2))
        rate, intercept = SECOND[n % 6]
        assert best - mixed_value(n) == rate*n + intercept

    for n in range(73, 79):
        rate, intercept = SECOND[n % 6]
        # All four coefficients in the localization inequality exceed n/4.
        # Each grows by 2 for six more cards.
        s, v = (n-1)//6, (n-1)//3
        u = n-s-v
        a, d = 2*v-F(2*u, 3), F(2*u, 3)
        assert min(a, 4*s-a, d, 2*v-d) >= F(n, 4)
        assert F(n, 2) + 2 + 4 < 3*F(n, 4)
        center = F(n-1, 2)
        witness = False
        for calls in range(ceil(center-3), floor(center+3)+1):
            for bets in range(calls-3, calls+4):
                assert 0 <= min(calls, bets) <= max(calls, bets) <= n
                left, middle, right = planes(2, 1, n, calls, bets)
                low, high = (left-middle)//2, (right-middle)//4+1
                assert min(low, high) >= 0 and low+high <= n
                gaps = []
                for step in range(3):
                    deck, c, t = n+6*step, calls+3*step, bets+3*step
                    score = pure_reply(2, 1, deck, c, t)
                    # The independent evaluator reads all three actions at every rank.
                    loss = score-mixed_value(deck)
                    assert loss == second_loss(deck, c, t//3, t-t//3)
                    gaps.append(loss-(rate*deck+intercept))
                assert gaps[0] >= 0 and gaps[1] >= gaps[0]
                assert gaps[2]-gaps[1] == gaps[1]-gaps[0]
                witness |= gaps[0] == gaps[1] == 0
        assert witness


if __name__ == "__main__":
    small_mixed_values()
    first_certificate()
    check_rank_envelope()
    second_certificate()
    for bet, expected in [(F(1, 2), [3, 4, 8, 13, 17, 23, 28, 38]), (F(1), [8]),
                          (F(2), []), (F(3), [3, 4, 10, 23])]:
        rows = list(sharp_second(bet))
        assert sorted(n for *_, exceptions in rows for n in exceptions) == expected
        if bet == 2:
            assert [(a, b) for _, a, b, _, _ in rows] == list(SECOND)
    print("Bet two: all 12 first-player and six second-player formulas hold from n = 3.")
    print("First decks, W1 residues 0..11:", [3+(r-3) % 12 for r in range(12)])
    print("First decks, W2 residues 0..5:", [3+(r-3) % 6 for r in range(6)])
