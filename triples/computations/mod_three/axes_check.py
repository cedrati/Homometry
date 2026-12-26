"""Note 30. Independent check of axes.c: every product is computed again with dictionaries, from the definition,
up to the degree given (default 6), with coefficients 0 and 1. Then the counterexamples to the first form of the conjecture."""
import itertools
from collections import Counter

def tri(p):
    c = Counter()
    for (i, a), (j, b), (k, e) in itertools.product([(i, a) for i, a in enumerate(p) if a], repeat=3):
        c[i - k, j - k] += a * b * e
    return c

def antisym(p):
    c = tri(p); d = tri(p[::-1])
    return {k: c[k] - d[k] for k in set(c) | set(d) if c[k] != d[k]}

def product(f, g):
    c = Counter()
    for (i, j), a in f.items():
        for (k, l), b in g.items():
            c[i + k, j + l] += a * b
    return {k: v for k, v in c.items() if v}

def look(p, q):
    f = product(antisym(p), antisym(q))
    n = sum(map(abs, f.values())); assert n % 24 == 0
    return n // 24, any(not i or not j or i == j for i, j in f), abs(sum(p) * sum(q))

def polys(dmax, values):
    for d in range(2, dmax + 1):
        for mid in itertools.product(values, repeat=d - 1):
            p = (1, *mid, 1)
            if p != p[::-1]:
                yield p

if __name__ == '__main__':
    import sys
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    cnt = Counter(); least = {}
    L = list(polys(dmax, (0, 1))); P = [antisym(p) for p in L]
    for a, b in itertools.combinations_with_replacement(range(len(L)), 2):
        f = product(P[a], P[b]); n = sum(map(abs, f.values())); assert n % 24 == 0
        ax = any(not i or not j or i == j for i, j in f); w = sum(L[a]) * sum(L[b])
        if n <= 144: cnt[ax, w] += 1
        if w != 9: least[ax] = min(least.get(ax, 10**9), n // 24)
    print(f'degree <= {dmax}, coefficients 0 and 1: {len(L)} polynomials')
    for ax in (False, True):
        print('  axes', 'not empty:' if ax else 'empty:', {w: c for (x, w), c in sorted(cnt.items()) if x == ax}, 'smallest m, weight not 9:', least.get(ax))
    print('ends not equal to 1 (P, Q, m, axes not empty, weight):')
    for p, q in [((2, 3, 1), (1, 1, 0, 0, 1)), ((1, 0, -1, 1), (2, 2, 0, 1, 1)), ((2, 0, 0, 1), (1, 1, -1, 0, 1)),
                 ((2, 0, 1), (1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1))]:
        print('  ', p, q, *look(p, q))
