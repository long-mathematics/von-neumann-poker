"""Evaluate every pure first-player strategy on eight cards at b = sqrt(2).

Payoffs are integer pairs (a, c) representing a + c sqrt(2). At each
opponent card, minimize the two decisions separately using terminal payoffs.
"""

from itertools import product


def sign(a, c):
    if not c:
        return (a > 0) - (a < 0)
    if c < 0:
        return -sign(-a, -c)
    return 1 if a >= 0 or 2 * c * c > a * a else -1


def smaller(x, y):
    return x if sign(x[0] - y[0], x[1] - y[1]) <= 0 else y


def guarantee(plan):
    total_a = total_c = 0
    for responder in range(len(plan)):
        fold = call = checked = raised_a = raised_c = 0
        for opener, action in enumerate(plan):
            if opener == responder:
                continue
            win = 1 if opener > responder else -1
            if action == "B":
                fold += 1
                call += win
            else:
                checked += win
                raised_a += win if action == "K" else -1
                raised_c += win if action == "K" else 0
        a, c = smaller((fold, 0), (call, call))
        d, e = smaller((checked, 0), (raised_a, raised_c))
        total_a += a + d
        total_c += c + e
    return total_a, total_c


def main():
    best = None
    for plan in product("BFK", repeat=8):
        value = guarantee(plan)
        if best is None or sign(value[0] - best[0], value[1] - best[1]) > 0:
            best, witness = value, "".join(plan)
    assert best == (-6, 0) and guarantee("FFFFKKKK") == best
    print(f"Eight cards at sqrt(2): best summed pure guarantee {best}, witness {witness}.")


if __name__ == "__main__":
    main()
