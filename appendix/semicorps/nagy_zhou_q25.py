#!/usr/bin/env python3
"""[Calc] Cas q = 25 (p = 5 ≡ 2 mod 3), n = 5 de la famille P_{w,s} de Nagy–Zhou (Claude, 17/12/2026).
F = F_{5^10} = F_5[x]/(f) ; K = F_25 ⊂ F ; w ∈ K racine de w² − w + 1 ; σ = Frob^{2s} (x ↦ x^{25^s}) ; γ = Frob (x ↦ x^5).
Tests : (1) identité γ(x ⋆_w y) = γ(x) ⋆_{w⁻¹} γ(y) sur des couples aléatoires (l'identité de ChatGPT) ;
        (2) MUTATION : la même identité avec w au lieu de w⁻¹ à droite doit échouer ;
        (3) non-singularité par échantillonnage : rang F_5 de L_y (matrice 10×10) pour des y aléatoires.
usage : python3 nagy_zhou_q25.py s nb_essais"""
import sys, random
p, N = 5, 10
s, E = int(sys.argv[1]), int(sys.argv[2])
random.seed(20261217)
def mul(a, b, f):
    r = [0]*(2*N-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i+j] = (r[i+j] + x*y) % p
    for d in range(2*N-2, N-1, -1):
        c = r[d]
        if c:
            for i in range(N+1): r[d-N+i] = (r[d-N+i] - c*f[i]) % p
    return r[:N]
def pw(a, e, f):
    res = [1]+[0]*(N-1); b = a[:]
    while e:
        if e & 1: res = mul(res, b, f)
        b = mul(b, b, f); e >>= 1
    return res
X = [0, 1] + [0]*(N-2)
def pgcd(a, b):  # pgcd de polynômes sur F_p (listes, degré croissant)
    def trim(v):
        while v and v[-1] == 0: v.pop()
        return v
    a, b = trim(a[:]), trim(b[:])
    while b:
        inv = pow(b[-1], p-2, p)
        while len(a) >= len(b):
            c = a[-1]*inv % p; sh = len(a) - len(b)
            for i in range(len(b)): a[sh+i] = (a[sh+i] - c*b[i]) % p
            trim(a)
        a, b = b, a
    return a
def irreducible(f):  # Rabin : x^{p^10} ≡ x et pgcd(x^{p^{10/r}} − x, f) = 1 pour r ∈ {2, 5}
    if pw(X, p**N, f) != X: return False
    for d in (5, 2):
        h = pw(X, p**d, f); h = [(c - (1 if i == 1 else 0)) % p for i, c in enumerate(h)]
        if len(pgcd(f[:], h)) > 1: return False
    return True
while True:
    f = [random.randrange(p) for _ in range(N)] + [1]
    if f[0] and irreducible(f): break
add = lambda a, b: [(x+y) % p for x, y in zip(a, b)]
sm = lambda c, a: mul(c, a, f)
def frob(a, k): return pw(a, pow(p, k % N), f)
# w : élément d'ordre 6 avec w² − w + 1 = 0
while True:
    g = [random.randrange(p) for _ in range(N)]
    if not any(g): continue
    w = pw(g, (p**N - 1)//6, f)
    if add(add(mul(w, w, f), [(-c) % p for c in w]), [1]+[0]*(N-1)) == [0]*N: break
winv = pw(w, 5, f)  # w^5 = w^{-1}
assert mul(w, winv, f) == [1]+[0]*(N-1)
def star(x, y, ww):
    S = lambda a, k: frob(a, 2*s*k)      # σ^k = Frob^{2sk}
    t = add(add(mul(S(x,1), S(y,2), f), mul(S(x,1), S(y,-1), f)), mul(S(x,-2), S(y,-1), f))
    u = add(add(mul(S(x,2), S(y,1), f), mul(S(x,-1), S(y,1), f)), mul(S(x,-1), S(y,-2), f))
    return add(t, mul(ww, u, f))
gam = lambda a: frob(a, 1)
ok = bad = mut_ok = 0
for _ in range(E):
    x = [random.randrange(p) for _ in range(N)]; y = [random.randrange(p) for _ in range(N)]
    if gam(star(x, y, w)) == star(gam(x), gam(y), winv): ok += 1
    else: bad += 1
    if gam(star(x, y, w)) == star(gam(x), gam(y), w): mut_ok += 1
def rank(M):
    M = [r[:] for r in M]; rk = 0
    for c in range(N):
        piv = next((i for i in range(rk, N) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; iv = pow(M[rk][c], p-2, p); M[rk] = [(v*iv) % p for v in M[rk]]
        for i in range(N):
            if i != rk and M[i][c]:
                fc = M[i][c]; M[i] = [(a - fc*b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
basis = [[1 if i == j else 0 for i in range(N)] for j in range(N)]
sing = 0
for _ in range(E):
    yv = [random.randrange(p) for _ in range(N)]
    if not any(yv): continue
    M = [star(basis[i], yv, w) for i in range(N)]   # lignes : e_i ⋆ y
    if rank(M) < N: sing += 1
print(f"q=25, n=5, s={s} : identité γ(x⋆_w y) = γ(x)⋆_(w⁻¹)γ(y) vraie {ok}/{ok+bad} ; MUTATION (w au lieu de w⁻¹) vraie {mut_ok}/{E}")
print(f"  non-singularité par échantillonnage : {E} y aléatoires, L_y singulier pour {sing}")
