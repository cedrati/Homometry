"""Other cases of the proposition of note 34. The signs are read in double precision: not a proof."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod
import numpy as np


def found(sets, d2, k):
    """Twins among `sets` (d2 = squared distance), groups of k: pairs, same lists, changes found."""
    classes = defaultdict(list)
    for s in sets:
        classes[tuple(sorted(d2(a, b) for a, b in combinations(s, 2)))].append(s)
    result, same, hist = 0, 0, (Counter(), Counter())
    for c in classes.values():
        # one set for each list of products: congruent sets have the same list
        lists = {}
        for s in c:
            q = Counter(prod(d2(a, b) for a, b in combinations(g, 2)) for g in combinations(s, k))
            lists[frozenset(q.items())] = q
        for x, y in combinations(lists.values(), 2):
            x = Counter(x); x.subtract(y)
            v = [(p, m) for p, m in sorted(x.items()) if m]
            p2, m = np.array([float(p) for p, _ in v]), np.array([float(m) for _, m in v])
            result += 1
            for bell, z in enumerate((np.sqrt(p2), p2)):
                t = np.geomspace(1e-4 / z[-1], 100 / z[0], 500)
                w = np.exp(-np.outer(t, z - z[0])) * m
                d = w.sum(1)
                s = np.sign(d[abs(d) > 1e-13 * abs(w).sum(1)])
                hist[bell][int((s[1:] != s[:-1]).sum())] += 1
    return result, [dict(sorted(h.items())) for h in hist]


line = lambda a, b: (a - b) ** 2
plane = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def integer_sets(D):
    for d in range(3, D + 1):
        for r in range(1, d):
            for m in combinations(range(1, d), r):
                yield (0, *m, d)


def grid(n, k):
    for s in combinations(product(range(n), repeat=2), k):
        if min(a for a, _ in s) == 0 and min(b for _, b in s) == 0:
            yield s


if __name__ == "__main__":
    print("pairs of different lists, then {changes found: pairs} for exp(-t p) and for exp(-(t p)^2)")
    for k in (3, 4, 5):
        print(f"integers, diameter <= 16, groups of {k}:", *found(integer_sets(16), line, k))
    print("plane, 4 points of a 7 x 7 grid, groups of 3:", *found(grid(7, 4), plane, 3))
    print("plane, 5 points of a 5 x 5 grid, groups of 3:", *found(grid(5, 5), plane, 3))
    # chords of 12 equally spaced points on a circle: 4 sin^2(pi d / 12), rounded
    chord = lambda a, b: round(4 * np.sin(np.pi * abs(a - b) / 12) ** 2, 9)
    print("circle of 12 points, {0,1,4,6} and {0,1,3,7}:", *found([(0, 1, 4, 6), (0, 1, 3, 7)], chord, 3))
    # Repetitions of the distances count: here only the sets of distances agree.
    x = lambda s: sorted(prod(b - a for a, b in combinations(g, 2)) for g in combinations(s, 3))
    A, B = x((0, 1, 2, 4)), x((0, 1, 3, 4))
    t = np.geomspace(1e-3, 3, 400)
    print("{0,1,2,4} and {0,1,3,4}:", A, B, "first set wins at every width tested:",
          bool((sum(np.exp(-t * p) for p in A) > sum(np.exp(-t * p) for p in B)).all()))
