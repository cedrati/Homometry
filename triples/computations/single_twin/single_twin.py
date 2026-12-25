"""Checks for note 23: each A_n (n >= 10) has exactly one twin, B_n. Needs SymPy."""
from itertools import combinations
from sympy import Poly, symbols, factor_list
y = symbols('y')

def A_set(n): return [0, 1] + list(range(3, n - 3)) + [n - 1, n, n + 1, n + 5]
def B_set(n): return [0] + list(range(3, n - 3)) + [n - 2, n - 1, n, n + 4, n + 5]
def Q_set(n): return list(range(0, n - 3)) + [n, n + 1, n + 2]
def poly(S): return Poly(sum(y**i for i in S), y)
P = Poly(1 - y**2 + y**3, y); Pt = Poly(1 - y + y**3, y)

def signed_autocorr(terms):
    c = {}
    for (a, s), (b, t) in combinations(sorted(terms), 2):
        c[b - a] = c.get(b - a, 0) + s * t
    return {d: v for d, v in c.items() if v}

def four_point_solutions(n):
    """All signed 4-point sets {0<x<z<n+3} with the signed autocorrelation of N."""
    N = [(0, 1), (n - 3, -1), (n, 1), (n + 3, -1)]
    target = signed_autocorr(N); sols = []
    for x in range(1, n + 2):
        for z in range(x + 1, n + 3):
            for s in [(1, a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)]:
                T = list(zip([0, x, z, n + 3], s))
                if signed_autocorr(T) == target: sols.append(T)
    return sols

def rec(p):
    c = p.all_coeffs(); return c == c[::-1] or c == [-a for a in c[::-1]]

for n in range(10, 201):
    # 1. A = P*Q and B = P~*Q
    assert poly(A_set(n)) == P * poly(Q_set(n)) and poly(B_set(n)) == Pt * poly(Q_set(n))
    # 2. the only signed 4-point sets with the autocorrelation of N are +-N and +-mirror(N)
    sols = four_point_solutions(n)
    supports = sorted({tuple(p for p, _ in T) for T in sols})
    assert supports == sorted({(0, 3, 6, n + 3), (0, n - 3, n, n + 3)}), (n, supports)
    assert len(sols) == 2  # first sign fixed to +, so one sign pattern per support
print("identity and 4-point step: ok for n = 10..200")

counts = {}
for n in range(10, 41):
    f = factor_list(poly(A_set(n)).as_expr(), y)[1]
    k = sum(e for g, e in f if not rec(Poly(g, y)))
    counts[k] = counts.get(k, 0) + 1
print("non-reciprocal irreducible factors of A_n, n = 10..40:", counts)
