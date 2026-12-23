#!/usr/bin/env python3
"""Contrôle ÉTAPE PAR ÉTAPE de la preuve de T* sur GF(q), q ∈ {4,5,7,8,9} (code neuf, Claude, 17/12/2026).

Le script ne teste pas seulement la conclusion : il vérifie chaque lemme intermédiaire de la preuve (§2 de
AUDIT_Tstar_CRET_NOUVEAUTE.md) sur des ensembles U aléatoires où la verticale est déterminée.
  E1  degré total de R = (X^q − X) mod H  ≤ q            (lemme de degré)
  E2  r_j ≡ 0 pour j > d_f                                (annulation ; d_f = nb de pentes finies déterminées)
  E3  R(X,m) = 0 pour m non déterminée                    (pentes non déterminées)
  E4  R(X,m) = (X^q − X) mod H(X,m)                       (commutation de la spécialisation, H unitaire)
  E5  X^q − X ≡ −(X − c) mod (X − c)^k, 2 ≤ k ≤ q         (lemme local)
  E6  m déterminée : R(X,m) ≠ 0 et ∏_c (X − c) | R(X,m)   (divisibilité par les facteurs distincts)
  E7  N_m ≤ deg R(X,m) ≤ d_f = |D| − 1                     (conclusion T*)
Usage : python3 verif_etapes_Tstar.py q essais   (graine 20261217)
"""
import sys, random

def build(q):
    for p in (2, 3, 5, 7):
        t, e = q, 0
        while t % p == 0:
            t //= p; e += 1
        if t == 1 and e > 0:
            break
    if e == 1:
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
    else:
        f = {4: [1, 1, 1], 8: [1, 1, 0, 1], 9: [1, 0, 1]}[q]
        dec = lambda a: [(a // p**i) % p for i in range(e)]
        enc = lambda v: sum(v[i] * p**i for i in range(e))
        add = [[enc([(x + y) % p for x, y in zip(dec(a), dec(b))]) for b in range(q)] for a in range(q)]
        mul = [[0] * q for _ in range(q)]
        for a in range(q):
            for b in range(q):
                x, y = dec(a), dec(b); pr = [0] * (2 * e - 1)
                for i in range(e):
                    for j in range(e):
                        pr[i + j] = (pr[i + j] + x[i] * y[j]) % p
                for d in range(2 * e - 2, e - 1, -1):
                    c = pr[d]
                    if c:
                        for i in range(e + 1):
                            pr[d - e + i] = (pr[d - e + i] - c * f[i]) % p
                mul[a][b] = enc(pr[:e])
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    inv = [None] + [next(b for b in range(q) if mul[a][b] == 1) for a in range(1, q)]
    return add, mul, neg, inv

q = int(sys.argv[1]); ESS = int(sys.argv[2])
ADD, MUL, NEG, INV = build(q)
def sub(a, b): return ADD[a][NEG[b]]

# Polynômes en Y : listes de coefficients (degré croissant). Polynômes en X à coefficients dans F[Y] : listes de ceux-ci.
def padd(u, v):
    r = [0] * max(len(u), len(v))
    for i, c in enumerate(u): r[i] = ADD[r[i]][c]
    for i, c in enumerate(v): r[i] = ADD[r[i]][c]
    while r and r[-1] == 0: r.pop()
    return r
def pmul(u, v):
    if not u or not v: return []
    r = [0] * (len(u) + len(v) - 1)
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v):
                r[i + j] = ADD[r[i + j]][MUL[a][b]]
    while r and r[-1] == 0: r.pop()
    return r
def pneg(u): return [NEG[c] for c in u]
def peval(u, m):
    s = 0
    for c in reversed(u): s = ADD[MUL[s][m]][c]
    return s
def deg(u): return len(u) - 1  # −1 pour le polynôme nul

def remXq(H):  # H : liste en X (degré croissant) de polynômes en Y, unitaire ; renvoie (X^q − X) mod H
    n = len(H) - 1
    R = [[] for _ in range(q + 1)]; R[q] = [1]; R[1] = padd(R[1], [NEG[1]])
    for e in range(q, n - 1, -1):
        c = R[e]
        if not c: continue
        R[e] = []
        for k in range(n):  # X^e = X^{e−n}·X^n ≡ −X^{e−n} Σ_k H[k] X^k
            R[e - n + k] = padd(R[e - n + k], pneg(pmul(c, H[k])))
    return R[:n] if n <= q else R
def remXq_1var(h):  # h unitaire en X à coefficients dans F
    n = len(h) - 1
    R = [0] * (max(q, n - 1) + 1); R[q] = 1; R[1] = ADD[R[1]][NEG[1]]
    for e in range(q, n - 1, -1):
        c = R[e]
        if not c: continue
        R[e] = 0
        for k in range(n):
            R[e - n + k] = ADD[R[e - n + k]][NEG[MUL[c][h[k]]]]
    R = R[:n] if n <= q else R
    while R and R[-1] == 0: R.pop()
    return R
def mul1(u, v):
    r = [0] * (len(u) + len(v) - 1)
    for i, a in enumerate(u):
        for j, b in enumerate(v): r[i + j] = ADD[r[i + j]][MUL[a][b]]
    return r
def divisible(R, c):  # (X − c) | R  ⇔ R(c) = 0
    s = 0
    for a in reversed(R): s = ADD[MUL[s][c]][a]
    return s == 0

# E5 : lemme local, indépendamment des ensembles U
fails = {k: 0 for k in range(1, 8)}
for c in range(q):
    for k in range(2, q + 1):
        mod = [1]
        for _ in range(k): mod = mul1(mod, [NEG[c], 1])
        r = remXq_1var(mod)
        target = [c, NEG[1]]  # −(X − c) = c − X
        if r != target: fails[5] += 1

rng = random.Random(20261217)
pts = [(a, b) for a in range(q) for b in range(q)]
tested = 0; Nm_tot = 0; mult_tot = 0
for _ in range(ESS):
    n = rng.randint(3, q + 2)
    U = rng.sample(pts, n)
    cnt = {}
    for i in range(n):
        for j in range(i + 1, n):
            (a1, b1), (a2, b2) = U[i], U[j]
            d = 'v' if a1 == a2 else MUL[sub(b2, b1)][INV[sub(a2, a1)]]
            cnt[d] = cnt.get(d, 0) + 1
    if 'v' not in cnt or len(cnt) < 2: continue  # on exige la verticale déterminée et U non aligné
    tested += 1
    dfin = len(cnt) - 1
    H = [[1]]  # ∏ (X − b + Y a)
    for (a, b) in U:
        fac = [[NEG[b], a], [1]]
        while fac[0] and fac[0][-1] == 0: fac[0].pop()
        newH = [[] for _ in range(len(H) + 1)]
        for i, c in enumerate(H):
            newH[i + 1] = padd(newH[i + 1], c)
            newH[i] = padd(newH[i], pmul(c, fac[0]))
        H = newH
    R = remXq(H)
    # E1
    if any(deg(R[j]) + j > q for j in range(len(R)) if R[j]): fails[1] += 1
    # E2
    if any(R[j] for j in range(len(R)) if j > dfin): fails[2] += 1
    for m in range(q):
        Rm = [peval(R[j], m) for j in range(len(R))]
        while Rm and Rm[-1] == 0: Rm.pop()
        hm = [peval(H[j], m) for j in range(len(H))]
        if Rm != remXq_1var(hm): fails[4] += 1  # E4
        if m not in cnt:
            if Rm: fails[3] += 1  # E3
        else:
            vals = set(sub(b, MUL[m][a]) for (a, b) in U)
            Nm_tot += 1; mult_tot += (len(vals) < n)
            if not Rm or not all(divisible(Rm, c) for c in vals): fails[6] += 1  # E6
            if not (len(vals) <= deg(Rm) <= dfin): fails[7] += 1  # E7
print(f"q={q} essais={ESS} ensembles testés (verticale déterminée, non alignés)={tested} directions finies déterminées testées={Nm_tot}")
print("échecs par étape :", {f"E{k}": v for k, v in fails.items()})
