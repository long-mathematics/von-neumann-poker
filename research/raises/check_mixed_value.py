"""Verify the exact mixed equilibrium of the 13-card game with a bet of 2 and raise of 6."""


def payoff(i, p, j, q):
    if i == j:
        return 0
    sign = 1 if i > j else -1
    if p == 0:
        return sign
    if q == 0:
        return 1
    if q == 1:
        return 3*sign
    return -3 if p == 1 else 9*sign


def check():
    actions = range(3)
    first = [1] + [0]*10 + [1, 2]
    fold, call = (6, 0, 0), (0, 6, 0)
    second = [fold, fold, (5, 0, 1), fold, fold, call, call, fold, fold,
              (4, 2, 0), call, call, (0, 4, 2)]
    assert all(sum(row) == 6 and min(row) >= 0 for row in second)
    lower = [min(sum(payoff(i, p, j, q) for i, p in enumerate(first)) for q in actions)
             for j in range(13)]
    upper = [max(sum(row[q]*payoff(i, p, j, q) for j, row in enumerate(second) for q in actions)
                 for p in actions) for i in range(13)]
    assert sum(lower) == 16 and sum(upper) == 6*16
    print("Bet 2, raise 6, 13 cards: exact mixed value 4/39, with a pure first-player optimum.")


if __name__ == "__main__":
    check()
