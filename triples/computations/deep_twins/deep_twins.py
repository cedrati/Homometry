"""Deep twins: stacks of layers that light cannot tell apart, and the rule that finds them all (note 27).

Python 3.10 or later, no other package.   python3 deep_twins.py [width]   (default 17; 21 takes a few minutes)

A set S of whole numbers from 0 to w is a stack of w + 1 layers: material 1 at the positions of S, the host elsewhere.
"""
from cmath import exp
from itertools import combinations
from math import pi
import random
import sys


def product(ms):
    a, b, c, d = 1, 0, 0, 1
    for p, q, r, s in ms:
        a, b, c, d = a * p + b * r, a * q + b * s, c * p + d * r, c * q + d * s
    return a, b, c, d


def wave(layers, n0):
    """(transmitted amplitude, reflected intensity) of a list of layers (index, phase), inside a host of index n0."""
    ms = []
    for n, p in layers:
        c, s = (exp(1j * p) + exp(-1j * p)) / 2, (exp(1j * p) - exp(-1j * p)) / 2
        ms.append((c, s / n, s * n, c))
    a, b, c, d = product(ms)
    down = n0 * a + n0 * n0 * b + c + n0 * d
    return 2 * n0 / down, abs((n0 * a + n0 * n0 * b - c - n0 * d) / down) ** 2


def stack(s, n1, n0, p1, p0):
    return [(n1, p1) if i in s else (n0, p0) for i in range(max(s) + 1)]


def twins_for_light(s, t, settings):
    return all(abs(wave(stack(s, *x), x[1])[1] - wave(stack(t, *x), x[1])[1]) < 1e-9 for x in settings)


# --- the rule -------------------------------------------------------------------------------

def faces(s):
    """Distances between the successive faces (changes of material)."""
    w = [0] + [int(i in s) for i in range(max(s) + 1)] + [0]
    p = [i for i in range(1, len(w)) if w[i] != w[i - 1]]
    return tuple(b - a for a, b in zip(p, p[1:]))


def build(x, gaps):
    """Copies of the cluster of faces x at the given distances. Two faces at distance 0 cancel."""
    out = x
    for g in gaps:
        out = out + (g,) + x if g else out[:-1] + (out[-1] + x[0],) + x[1:]
    return out


def readings(a):
    """All ways to read a as copies of one cluster."""
    for m in range(1, len(a)):
        clusters = {a[:m]}
        if m == 1 and a[0] % 2 == 0:
            clusters.add((a[0] // 2,))
        if m > 1 and a[m - 1] > a[0]:
            clusters.add(a[:m - 1] + (a[m - 1] - a[0],))
        for x in clusters:
            todo = [(x, ())]
            while todo:
                cur, gaps = todo.pop()
                if cur == a:
                    yield x, gaps
                elif sum(cur) < sum(a):
                    n = len(cur)
                    if n < len(a) and cur == a[:n]:
                        todo.append((cur + (a[n],) + x, gaps + (a[n],)))
                    if n <= len(a) and cur[:-1] == a[:n - 1] and cur[-1] + x[0] <= a[n - 1]:
                        todo.append((cur[:-1] + (cur[-1] + x[0],) + x[1:], gaps + (0,)))


def rule(s, t):
    """(cluster, distances) if t is s with the same clusters at the opposite distances; None otherwise."""
    a, b = faces(s), faces(t)
    for start in (a, a[::-1]):
        for x, gaps in readings(start):
            other = build(x, gaps[::-1])
            if other != start and other in (b, b[::-1]):
                return x, gaps


# --- all pairs with the same distances ------------------------------------------------------

def pairs(w):
    groups = {}
    for r in range(1 << (w - 1)):
        m = 1 | r << 1 | 1 << w
        key = tuple((m & (m >> d)).bit_count() for d in range(1, w + 1))
        groups.setdefault(key, set()).add(min(m, int(bin(m)[:1:-1], 2)))
    for g in groups.values():
        if len(g) > 1:
            yield from combinations([tuple(i for i in range(w + 1) if m >> i & 1) for m in sorted(g)], 2)


# --- two states, three states ---------------------------------------------------------------

def history(x, waits):
    n = len(x)
    m = x
    for z in waits:
        m = [[sum(m[i][k] * z[k] * x[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    return m


def largest_gap(n, rng, trials=500, balanced=False):
    """Largest difference of |amplitude to come back| between a history and the history with opposite waits."""
    worst = 0
    for _ in range(trials):
        x = [[complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)] for _ in range(n)]
        if balanced:
            x = [[(x[i][j] + x[j][i]) * (1 + i) for j in range(n)] for i in range(n)]
        size = max(sum(map(abs, row)) for row in x)
        x = [[v / size for v in row] for row in x]
        waits = [[exp(2j * pi * rng.random()) for _ in range(n)] for _ in range(rng.randint(2, 5))]
        a, b = history(x, waits), history(x, waits[::-1])
        worst = max(worst, max(abs(abs(a[i][i]) - abs(b[i][i])) for i in range(n)))
    return worst


# --- pairs and triples as loops -------------------------------------------------------------

def scattered(s, angle):
    return sum(exp(2j * pi * k * angle) for k in s)


def loop(s, angles):
    """Product of F(angle i - angle j) around the cycle of angles."""
    out = 1
    for a, b in zip(angles, angles[1:] + angles[:1]):
        out *= scattered(s, a - b)
    return out


def oriented_triples(s, n):
    """Patterns of three points on a clock with n positions, up to rotation only."""
    return tuple(sorted(min(tuple(sorted((x - y) % n for x in t)) for y in t) for t in combinations(s, 3)))


def first_blind_clock():
    for n in range(6, 20):
        seen = {}
        for r in range(1 << (n - 1)):
            s = (0,) + tuple(i + 1 for i in range(n - 1) if r >> i & 1)
            if 3 <= len(s) <= n // 2 and s == min(tuple(sorted((x - y) % n for x in s)) for y in s):
                other = seen.setdefault(oriented_triples(s, n), s)
                if other != s:
                    return n, other, s, [j for j in range(1, n) if abs(scattered(s, j / n)) < 1e-9]


if __name__ == "__main__":
    rng = random.Random(27)
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 17

    worst = [0, 0]
    for _ in range(2000):
        n0 = rng.uniform(1.3, 1.6)
        block = [(rng.uniform(1.2, 2.6), rng.uniform(0, 3)) for _ in range(rng.randint(2, 4))]
        gaps = [(n0, rng.uniform(0, 6)) for _ in range(rng.randint(2, 4))]
        one, two = (sum(([g] + block for g in order), list(block)) for order in (gaps, gaps[::-1]))
        (t1, r1), (t2, r2) = wave(one, n0), wave(two, n0)
        worst = [max(worst[0], abs(t1 - t2)), max(worst[1], abs(r1 - r2))]
    print("Theorem 1 on 2000 random stacks: largest difference in transmission %.0e, in reflection %.0e" % tuple(worst))

    equal = [(rng.uniform(1.2, 3), rng.uniform(1.2, 3), p, p) for p in (rng.uniform(0.2, 2.9) for _ in range(5))]
    free = [(rng.uniform(1.2, 3), rng.uniform(1.2, 3), rng.uniform(0.2, 2.9), rng.uniform(0.2, 2.9)) for _ in range(5)]
    print("width  pairs  twins for light (equal / any thickness)  rule: false alarms, misses")
    total = [0] * 5
    for w in range(7, top + 1):
        line = [0] * 5
        for s, t in pairs(w):
            light, found = twins_for_light(s, t, equal), rule(s, t) is not None
            line = [u + v for u, v in zip(line, (1, light, light and twins_for_light(s, t, free), found and not light, light and not found))]
        total = [u + v for u, v in zip(total, line)]
        print("%5d  %5d  %5d / %-5d  %d, %d" % (w, *line), flush=True)
    print("total  %5d  %5d / %-5d  %d, %d" % tuple(total))

    a, b = (0, 1, 3, 4, 5, 6, 9, 10, 11, 15), (0, 3, 4, 5, 6, 8, 9, 10, 14, 15)
    print("Twins of Cedra: cluster and distances", rule(a, b))
    print("Order of the waits, largest difference: 2 states %.0e, 3 states %.2f, 3 balanced states %.0e"
          % (largest_gap(2, rng), largest_gap(3, rng), largest_gap(3, rng, balanced=True)))

    a, b = (0, 1, 2, 3, 4, 6, 7, 8, 11), (0, 1, 4, 5, 6, 7, 8, 9, 11)
    flipped = tuple(-x for x in a)
    rows = [[rng.random() for _ in range(3)] for _ in range(500)]
    print("Loops of the twins with 9 points, largest difference: 2 steps %.0e, 3 steps %.0f; flip and conjugate, 3 steps %.0e"
          % (max(abs(loop(a, r[:2]) - loop(b, r[:2])) for r in rows), max(abs(loop(a, r) - loop(b, r)) for r in rows),
             max(abs(loop(a, r).conjugate() - loop(flipped, r)) for r in rows)))
    print("First clock where oriented triples fail (positions, two sets, zeros):", *first_blind_clock())
