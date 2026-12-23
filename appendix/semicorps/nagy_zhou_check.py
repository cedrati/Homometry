#!/usr/bin/env python3
"""[Calc] Vérification indépendante (Claude, 17/12/2026) sur un petit cas de la famille P_{w,s} de Nagy–Zhou
(arXiv:2609.32651) : q = p premier ≡ 1 (mod 3) ou q = p² ; n = 5 ; w racine de w² − w + 1 = 0 dans F_q ; σ(x) = x^{q^s}.
  x *_{w,s} y = x^σ y^{σ²} + x^σ y^{σ⁻¹} + x^{σ⁻²} y^{σ⁻¹} + w(x^{σ²} y^σ + x^{σ⁻¹} y^σ + x^{σ⁻¹} y^{σ⁻²})
Tests : (1) non-singularité (x*y = 0 ⇒ x = 0 ou y = 0), via le rang de L_x sur F_q pour tout x ≠ 0 ;
        (2) symétrie cyclique du tenseur de trace T(x,y,z) = Tr_{F/K}((x*y)·z) sur des triplets aléatoires.
Restriction : q premier ici (corps de base K = F_p), donc p ≡ 1 (mod 3). usage : python3 nagy_zhou_check.py p n s"""
import sys, random, itertools
p, n, s = map(int, sys.argv[1:4])
assert p % 3 == 1
# polynôme irréductible unitaire de degré n sur F_p (recherche naïve : pas de racine dans les extensions de degré < n, n premier)
def polymulmod(a, b, f):
    r = [0]*(2*n-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i+j] = (r[i+j] + x*y) % p
    for d in range(2*n-2, n-1, -1):
        c = r[d]
        if c:
            for i in range(n+1): r[d-n+i] = (r[d-n+i] - c*f[i]) % p
    return r[:n]
def powmod(a, e, f):
    res = [1] + [0]*(n-1); base = a[:]
    while e:
        if e & 1: res = polymulmod(res, base, f)
        base = polymulmod(base, base, f); e >>= 1
    return res
def irreducible(f):  # n premier : irréductible ⇔ x^{p^n} = x et x^p ≠ x mod f
    x = [0, 1] + [0]*(n-2)
    return powmod(x, p**n, f) == x and powmod(x, p, f) != x
random.seed(20261217)
while True:
    f = [random.randrange(p) for _ in range(n)] + [1]
    if f[0] and irreducible(f): break
add = lambda a, b: [(x+y) % p for x, y in zip(a, b)]
smul = lambda c, a: [(c*x) % p for x in a]
def frob(a, k):  # a^{p^k}, k pris mod n
    return powmod(a, pow(p, k % n), f)
ws = [w for w in range(p) if (w*w - w + 1) % p == 0]
w = ws[0]
def star(x, y):
    S = lambda a, k: frob(a, s*k)
    t1 = polymulmod(S(x, 1), S(y, 2), f); t2 = polymulmod(S(x, 1), S(y, -1), f); t3 = polymulmod(S(x, -2), S(y, -1), f)
    u1 = polymulmod(S(x, 2), S(y, 1), f); u2 = polymulmod(S(x, -1), S(y, 1), f); u3 = polymulmod(S(x, -1), S(y, -2), f)
    return add(add(add(t1, t2), t3), smul(w, add(add(u1, u2), u3)))
basis = [[1 if i == j else 0 for i in range(n)] for j in range(n)]
def rank_mod_p(M):
    M = [r[:] for r in M]; rk = 0; cols = len(M[0])
    for c in range(cols):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p-2, p)
        M[rk] = [(v*inv) % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                fac = M[i][c]; M[i] = [(a - fac*b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
# L_y : x ↦ x * y est F_p-linéaire ; on teste rang(L_y) = n pour tout y ≠ 0 (par linéarité en y aussi, on calcule les L_{e_j})
Lb = [[star(basis[i], basis[j]) for i in range(n)] for j in range(n)]   # Lb[j][i] = e_i * e_j
singular = 0; tested = 0
for y in itertools.product(range(p), repeat=n):
    if not any(y): continue
    M = [[0]*n for _ in range(n)]
    for j, c in enumerate(y):
        if c:
            for i in range(n):
                M[i] = [(a + c*b) % p for a, b in zip(M[i], Lb[j][i])]
    tested += 1
    if rank_mod_p(M) < n: singular += 1
def tr(a):  # trace F_{p^n} → F_p
    t = [0]*n
    for k in range(n): t = add(t, frob(a, k))
    return t[0] if not any(t[1:]) else None
cyc_ok = 0; T = lambda x, y, z: tr(polymulmod(star(x, y), z, f))
for _ in range(200):
    x, y, z = ([random.randrange(p) for _ in range(n)] for _ in range(3))
    if T(x, y, z) == T(y, z, x) == T(z, x, y): cyc_ok += 1
print(f"p=q={p} n={n} s={s} w={w} (racines de w²−w+1 : {ws}) ; polynôme f={f}")
print(f"  non-singularité : {tested} éléments y ≠ 0 testés, L_y singulier pour {singular}")
print(f"  symétrie cyclique du tenseur de trace : {cyc_ok}/200 triplets aléatoires")
