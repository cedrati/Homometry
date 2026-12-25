"""Note 21, section 7: two published kinds of pairs on a clock with the same small shapes, checked again.
Shapes are taken up to rotation and reflection of the clock."""
from collections import Counter
from itertools import combinations

def shapes(S, k, n):
    c = Counter()
    for t in combinations(sorted(S), k):
        g = [(t[(i + 1) % k] - t[i]) % n for i in range(k)]
        c[min(tuple(x[i:] + x[:i]) for x in (g, g[::-1]) for i in range(k))] += 1
    return c

def congruent(A, B, n):
    B = set(B)
    return any({(e * a + s) % n for a in A} == B for e in (1, -1) for s in range(n))

def report(name, A, B, n, kmax):
    print(name, f'| {len(A)} and {len(B)} points of {n} | congruent: {congruent(A, B, n)}')
    for k in range(2, kmax + 1):
        a, b = shapes(A, k, n), shapes(B, k, n)
        print(f'   {k}-point shapes that differ: {sum((a - b).values())} of {sum(a.values())}', flush=True)

# Mandereau, Ghisi, Amiot, Andreatta, Agon (2011)
report('Clock with 36 positions',
       [0, 1, 2, 3, 4, 5, 7, 10, 12, 15, 19, 20, 22, 23, 24, 25, 27, 28],
       [0, 1, 2, 3, 4, 5, 6, 9, 14, 17, 18, 19, 21, 22, 24, 26, 27, 29], 36, 6)

# Construction of Domina and Ceriotti (2026) for 154 = 2 * 7 * 11: a pattern modulo 7 on the even positions and
# another modulo 11 on the odd ones. The second set reflects the pattern modulo 7 only. The patterns are our choice.
def ring(a, b): return [t for t in range(154) if (t % 7 in a if t % 2 == 0 else t % 11 in b)]
report('Clock with 154 positions', ring({0, 1, 3}, {0, 1, 3}), ring({0, 6, 4}, {0, 1, 3}), 154, 5)
