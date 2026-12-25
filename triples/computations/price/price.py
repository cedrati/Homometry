"""Note 25: numerical checks on the price (Mahler measure) of a set with a twin. Illustration only, not a proof."""
import numpy as np
from collections import defaultdict
RHO = max(np.roots([1, 0, -1, -1]).real)
def price(A):
    c = np.zeros(max(A) - min(A) + 1); c[[a - min(A) for a in A]] = 1
    return float(np.prod(np.maximum(1, abs(np.roots(c)))))
def dist(A):
    d = np.bincount([b - a for a in A for b in A if b > a]); return tuple(d)
def copy(A, C):
    n = lambda X: tuple(sorted(x - min(X) for x in X)); return n(A) in (n(C), n([-x for x in C]))
print(f'rho = {RHO:.10f}   rho^2 = {RHO**2:.10f}')

print('\n1. The family of note 04')
for n in (10, 12, 15, 20, 30, 50, 100, 200):
    A = [0, 1, *range(3, n - 3), n - 1, n, n + 1, n + 5]; B = [0, *range(3, n - 3), n - 2, n - 1, n, n + 4, n + 5]
    print(f'  n={n:3d}  price A {price(A):.6f}  price B {price(B):.6f}')

print('\n2. Tile x tile enlarged by 3 x full block of length L (L <= 60)')
P = [1, 0, -1, 1]; P3 = [1, 0, 0, 0, 0, 0, -1, 0, 0, 1]
ok = []
for L in range(1, 61):
    a = np.convolve(np.convolve(P, P3), [1] * L); b = np.convolve(np.convolve(P, P3[::-1]), [1] * L)
    if set(a) | set(b) <= {0, 1}:
        A, B = [list(np.nonzero(v)[0]) for v in (a, b)]
        assert dist(A) == dist(B) and not copy(A, B) and abs(price(A) - RHO**2) < 1e-6 and abs(price(B) - RHO**2) < 1e-6
        ok.append(L)
        if len(ok) < 3: print('  L =', L, [int(x) for x in A], [int(x) for x in B])
print('  lengths giving two real sets:', ok)

print('\n3. All sets with a twin, by width N')
for N in range(7, 18):
    g = defaultdict(list); bits = np.arange(N + 1)
    for m in range(1 << (N - 1)):
        v = ((1 | m << 1 | 1 << N) >> bits) & 1
        r = int(''.join(map(str, v)), 2)
        if (1 | m << 1 | 1 << N) <= r: g[np.correlate(v, v, 'full')[N:].tobytes()].append(np.nonzero(v)[0])
    p = [(price(A), A) for G in g.values() if len(G) > 1 for A in G]
    if p:
        q = min(p, key=lambda t: t[0]); print(f'  N={N:2d}  sets with a twin {len(p):5d}  lowest price {q[0]:.6f}  {[int(x) for x in q[1]]}')
        assert q[0] > RHO**2 - 1e-6

print('\n4. How often the test answers: share of random sets with price below rho^2')
rng = np.random.default_rng(1)
for N in (10, 20, 40):
    for d in (.5, .9):
        S = [[0, *(1 + np.nonzero(rng.random(N - 1) < d)[0]), N] for _ in range(2000)]
        print(f'  width {N}, density {d}: {np.mean([price(A) < RHO**2 for A in S]):.3f}')
