"""Exact total-frequency polygons of all good strategies for three simultaneous bids."""
from fractions import Fraction as F
from itertools import combinations


def add(u, v):
    return tuple(x+y for x, y in zip(u, v))


def scale(k, u):
    return tuple(k*x for x in u)


def sub(u, v):
    return add(u, scale(-1, v))


def evaluate(u, point):
    return u[0]*point[0] + u[1]*point[1] + u[2]


def clip(poly, form):
    """Intersect a convex polygon, including a segment or a point, with form >= 0."""
    out = []
    for before, after in zip(poly[-1:]+poly[:-1], poly):
        x, y = evaluate(form, before), evaluate(form, after)
        if x*y < 0:
            t = x/(x-y)
            out.append(add(before, scale(t, sub(after, before))))
        if y >= 0:
            out.append(after)
    return list(dict.fromkeys(out))


def area2(poly):
    return sum(x*v-y*u for (x, y), (u, v) in zip(poly, poly[1:]+poly[:1]))


def catalogue(bids, hands):
    """Each returned polygon's points are (total highest-bid, total middle-bid)."""
    a = tuple(map(F, bids))
    if len(a) != 3 or not a[0] > a[1] > a[2] > 0 or hands < 1:
        raise ValueError("Use three strictly descending positive bids and positive hand count")
    zero = (F(0),)*3
    one = (F(0), F(0), F(1))
    total = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(-1), F(-1), F(hands))]
    start = []
    for i in range(3):
        h = scale(a[i], total[i])
        for j in range(3):
            if j < i:
                h = sub(h, scale(a[i], total[j]))
            if j > i:
                h = add(h, scale(a[j], total[j]))
        start.append(h)
    support = [I for k in (1, 2, 3) for I in combinations(range(3), k)]
    cells = [([(F(0), F(0)), (F(hands), F(0)), (F(0), F(hands))], start)]
    for _ in range(hands):
        next_cells = []
        for poly, height in cells:
            for I in support:
                level = scale(-1, one)
                for i in I:
                    level = add(level, scale(1/a[i], height[i]))
                level = scale(1/sum(1/a[i] for i in I), level)
                gap = [sub(h, level) for h in height]
                if any(gap[i] == zero for i in I):
                    continue
                piece = poly
                for i in range(3):
                    piece = clip(piece, gap[i] if i in I else scale(-1, gap[i]))
                    if len(piece) < 3:
                        break
                if len(piece) >= 3 and area2(piece):
                    next_cells.append((piece, [sub(h, scale(2, gap[i])) if i in I else h
                                              for i, h in enumerate(height)]))
        cells = next_cells
    answers = set()
    for piece, height in cells:
        for i in range(3):
            balance = sub(sub(start[i], height[i]), scale(2*a[i], total[i]))
            piece = clip(clip(piece, balance), scale(-1, balance))
        if piece:
            answers.add(tuple(sorted(piece)))
    return sorted(answers)


def strategy(bids, hands, totals):
    """Reconstruct each hand's bid probabilities from its menu's totals."""
    bids, totals = tuple(map(F, bids)), tuple(map(F, totals))
    height = [a*(totals[i]-sum(totals[:i])) + sum(b*t for b, t in zip(bids[i+1:], totals[i+1:]))
              for i, a in enumerate(bids)]
    rows = []
    for _ in range(hands):
        order = sorted(range(len(bids)), key=height.__getitem__, reverse=True)
        weight, mass = F(0), F(-1)
        for j, i in enumerate(order):
            weight += 1/bids[i]
            mass += height[i]/bids[i]
            level = mass/weight
            if j+1 == len(order) or level >= height[order[j+1]]:
                break
        row = [max(F(0), h-level)/a for h, a in zip(height, bids)]
        rows.append(tuple(row))
        height = [h-2*a*p for h, a, p in zip(height, bids, row)]
    return rows[::-1]


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("hands", type=int)
    p.add_argument("bids", nargs=3, type=F)
    args = p.parse_args()
    for piece in catalogue(args.bids, args.hands):
        print("vertices:", " ".join(f"({x},{y})" for x, y in piece))
