"""Distinct pairs in the files written by by_factors.c, up to mirror images and scaling."""
import sys
from collections import defaultdict
from math import gcd
R = defaultdict(set)
for f in sys.argv[1:]:
    for l in open(f):
        m, n, D, a, b = map(int, l.split())
        S = lambda x: tuple(i for i in range(D + 1) if x >> i & 1)
        A, B = S(a), S(b); g = gcd(*A, *B)
        A, B = [min(s, tuple(sorted(D - i for i in s))) for s in (A, B)]
        R[m].add((n, D // g) + tuple(sorted((tuple(i // g for i in A), tuple(i // g for i in B)))))
for m in sorted(R):
    sizes = sorted({x[0] for x in R[m]})
    print(f'level {m}: {len(R[m])} pairs, sizes {sizes}')
    if m == 7: print('  diameter minus size:', {x[1] - x[0] for x in R[m]}, '- one pair per size:', len(sizes) == len(R[m]))
    if m in (8, 9):
        for x in sorted(R[m]): print('  ', *x)
