"""Note 30. (1) A triple is balanced: 1 - (pairs equal modulo 3) + 3 (all three equal modulo 3), on random sets.
(2) The best lower bound for m that |F| at one point of |x| = |y| = |z| = 1 can give, for the family with 7 (numerical)."""
import random
from collections import Counter
from itertools import combinations
import numpy as np
random.seed(1)
for _ in range(3000):
    A = random.sample(range(-40, 40), random.randint(3, 14))
    assert sum((a+b+c) % 3 == 0 for a, b, c in combinations(A, 3)) == sum(
        1 - (a % 3 == b % 3) - (b % 3 == c % 3) - (a % 3 == c % 3) + 3*(a % 3 == b % 3 == c % 3) for a, b, c in combinations(A, 3))
print('balanced triples: formula checked on 3000 random sets')

def types(S):
    return Counter(tuple(sorted((b-a, c-b))) for a, b, c in combinations(sorted(S), 3))

for n in range(10, 22):
    A = [0, 1, *range(3, n-3), n-1, n, n+1, n+5]
    B = [0, 1, 5, 6, 7, *range(9, n+3), n+5]
    d = types(A); d.subtract(types(B)); m = sum(v for v in d.values() if v > 0)
    assert len(A) == len(B) == n and m == 7
    def F(u, v):
        e = (u, v, -u-v); r = 0
        for (p, q), w in d.items():
            if w:
                for i, j in ((0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1)):
                    r = r + 2*w*np.cos(p*e[i] + (p+q)*e[j])
        return abs(r)
    g = np.linspace(0, 2*np.pi, 721)[:-1]; U, V = np.meshgrid(g, g); X = F(U, V); best = 0
    for k in np.argsort(X, axis=None)[-20:]:
        u, v = U.flat[k], V.flat[k]; h = 0.01
        for _ in range(12):
            s = np.linspace(-h, h, 21); a, b = np.meshgrid(u+s, v+s); Y = F(a, b); t = Y.argmax(); u, v = a.flat[t], b.flat[t]; h /= 4
        best = max(best, Y.max())
    print(f'family with 7, {n} points: largest |F| / 24 = {best/24:.3f}')
