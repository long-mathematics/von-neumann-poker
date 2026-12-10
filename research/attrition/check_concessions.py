"""Enumerate ordered, nondecreasing pure-strategy equilibria with randomly broken ties.

Both private values and bids range from 0 to x. Payoffs are scaled by 2(x+1)
so ties and uniform probabilities require only integer arithmetic.
"""
from functools import lru_cache
from itertools import combinations_with_replacement


def check(x):
    grid = range(x + 1)

    @lru_cache(None)
    def best_replies(opponent):
        # For each bid b, expected payoff is affine in the player's own value.
        slopes = [sum(2 * (b > r) + (b == r) for r in opponent) for b in grid]
        costs = [2 * sum(min(b, r) for r in opponent) for b in grid]
        choices = []
        for value in grid:
            gains = [value * slope - cost for slope, cost in zip(slopes, costs)]
            maximum = max(gains)
            choices.append(tuple(b for b in grid if gains[b] == maximum))
        return tuple(choices)

    def monotone_replies(choices, prefix):
        if len(prefix) == x + 1:
            yield tuple(prefix)
            return
        for bid in choices[len(prefix)]:
            if not prefix or bid >= prefix[-1]:
                prefix.append(bid)
                yield from monotone_replies(choices, prefix)
                prefix.pop()

    total = 0
    neither_concedes = 0
    for second in combinations_with_replacement(grid, x + 1):
        for first in monotone_replies(best_replies(second), []):
            if all(b in choices for b, choices in zip(second, best_replies(first))):
                total += 1
                if any(first) and any(second):
                    neither_concedes += 1
    best_replies.cache_clear()
    return total, neither_concedes


if __name__ == '__main__':
    # First four counts reproduce Remark 15, with the last two grids extending it.
    expected = {3: (17, 3), 4: (34, 0), 5: (76, 0), 6: (194, 0),
                7: (464, 0), 8: (1208, 0)}
    print('x  ordered_equilibria  neither_concedes')
    for x in range(3, 9):
        total, neither = check(x)
        assert (total, neither) == expected[x], (x, total, neither)
        print(f'{x}  {total:18d}  {neither:16d}', flush=True)
