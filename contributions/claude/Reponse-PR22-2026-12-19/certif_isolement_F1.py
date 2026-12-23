#!/usr/bin/env python3
"""[Calc, moteur indépendant de PARI et de sympy : entiers Python seuls]
Certificats d'isolement de F1.
 (a) Partition générique : les 21 différences de A(u,c) sont des formes linéaires l(u,c) = alpha*u + beta*c.
     Coïncidence |l1(1,t)| = |l2(1,t)| non formelle <=> t dans un ensemble fini R' (calculé ici). Hors R', les
     appariements réalisés sont les appariements FORMELS (l_A = ±l_B identiquement), indépendants de t, et
     M_sigma ne dépend pas de (u,c) : un seul calcul vaut pour tous les t génériques.
 (b) Pour chaque t spécial admissible et chaque sigma réalisé : rang de M_sigma (élimination exacte), M_sigma E = 0
     pour E = base attendue, et SATURATION de E (pgcd des mineurs maximaux = 1) ; si rang(E) = 14 - rang(M_sigma),
     E ⊂ ker et E saturé  =>  L_sigma = Z-span(E) EXACTEMENT (égalité de réseaux, pas seulement d'espaces).
 Base attendue : F1 générique -> E = (1_A, 1_B, U, C) ; sigma propre au rapport t -> E = (1_A, 1_B, X_t/pgcd)."""
import itertools, math
from fractions import Fraction as Fr
from collections import defaultdict, Counter
LA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]   # points de A comme (coef u, coef c)
LB = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
def rank(M):
    M = [list(r) for r in M]; r = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                a, b = M[i][c], M[r][c]; M[i] = [x*b - y*a for x, y in zip(M[i], M[r])]
                g = math.gcd(*M[i]) or 1; M[i] = [x//g for x in M[i]]
        r += 1
    return r
def det(M):  # Bareiss
    M = [list(r) for r in M]; n = len(M); s = 1; prev = 1
    for k in range(n-1):
        if M[k][k] == 0:
            p = next((i for i in range(k+1, n) if M[i][k]), None)
            if p is None: return 0
            M[k], M[p] = M[p], M[k]; s = -s
        for i in range(k+1, n):
            for j in range(k+1, n): M[i][j] = (M[i][j]*M[k][k] - M[i][k]*M[k][j]) // prev
        prev = M[k][k]
    return s*M[n-1][n-1]
def satur(E):  # E : liste de r vecteurs de Z^14 ; pgcd des mineurs r x r
    r = len(E); g = 0
    for rows in itertools.combinations(range(14), r):
        g = math.gcd(g, det([[E[j][i] for j in range(r)] for i in rows]))
        if g == 1: return 1
    return g
def diffs(L):  # formes des 21 différences (i<j) : (i, j, (du, dc))
    return [(i, j, (L[j][0]-L[i][0], L[j][1]-L[i][1])) for i, j in itertools.combinations(range(7), 2)]
DA, DB = diffs(LA), diffs(LB)
# (a) partition formelle et R'
fA = Counter(min(f, (-f[0], -f[1])) for _, _, f in DA); fB = Counter(min(f, (-f[0], -f[1])) for _, _, f in DB)
assert fA == fB, "Delta formel différent"
forms = list(fA)
Rp = set()
for (a1, b1), (a2, b2) in itertools.combinations(forms + [(0, 0)], 2):
    for s in (1, -1):   # a1 + b1 t = s (a2 + b2 t)
        if b1 - s*b2 != 0: Rp.add(Fr(s*a2 - a1, b1 - s*b2))
print(f"(a) formes distinctes (au signe près) : {len(forms)} ; profil formel {dict(Counter(fA.values()))} ; |R'| = {len(Rp)}")
def realized(u, c):
    val = lambda f: f[0]*u + f[1]*c
    gA = defaultdict(list); gB = defaultdict(list)
    for i, j, f in DA: v = val(f); gA[abs(v)].append((i, j, 1 if v > 0 else -1))
    for i, j, f in DB: v = val(f); gB[abs(v)].append((i, j, 1 if v > 0 else -1))
    keys = sorted(gA); assert keys == sorted(gB) and all(len(gA[k]) == len(gB[k]) for k in keys)
    for perms in itertools.product(*[itertools.permutations(gB[k]) for k in keys]):
        rows = []
        for k, pb in zip(keys, perms):
            for (i, j, sa), (kk, l, sb) in zip(gA[k], pb):
                e = sa*sb; r = [0]*14; r[j] += 1; r[i] -= 1; r[7+l] -= e; r[7+kk] += e; rows.append(r)
        yield tuple(map(tuple, rows))
oneA = [1]*7 + [0]*7; oneB = [0]*7 + [1]*7
U = [p[0] for p in LA] + [p[0] for p in LB]; C = [p[1] for p in LA] + [p[1] for p in LB]
EF1 = [oneA, oneB, U, C]
print("    saturation de E_F1 = (1_A,1_B,U,C) : pgcd des mineurs 4x4 =", satur(EF1))
def classify(rows, Xt):
    rk = rank(rows); r = 14 - rk
    kills = lambda v: all(sum(a*b for a, b in zip(row, v)) == 0 for row in rows)
    if r == 4 and all(kills(v) for v in EF1): return "F1 (réseau égal)"
    g = math.gcd(*Xt); X = [x//g for x in Xt]
    if r == 3 and all(kills(v) for v in (oneA, oneB, X)):
        return "propre, rang 3, réseau égal" if satur([oneA, oneB, X]) == 1 else "propre, rang 3, INDICE > 1"
    if all(kills(v) for v in EF1) or kills(X): return f"AUTRE r={r} (contient F1/X)"
    return f"AUTRE r={r}"
# générique : un point hors R'
tg = next(Fr(n) for n in range(20, 200) if Fr(n) not in Rp)
cl = Counter(classify(rows, None or [0]*14) for rows in realized(1, int(tg)))
print(f"    point générique t = {tg} : {dict(cl)}")
def canon(S): return min(tuple(sorted(s*x - min(s*y for y in S) for x in S)) for s in (1, -1))
print("(b) rapports spéciaux :")
nb = 0; bad = 0
for t in sorted(Rp):
    u, c = t.denominator, t.numerator
    A = [p[0]*u + p[1]*c for p in LA]; B = [p[0]*u + p[1]*c for p in LB]
    if len(set(A)) < 7 or len(set(B)) < 7 or canon(A) == canon(B): continue
    nb += 1
    cl = Counter(classify(rows, A + B) for rows in realized(u, c))
    bad += sum(v for k, v in cl.items() if "AUTRE" in k or "INDICE" in k)
    print(f"    t = {str(t):6s} : {dict(cl)}")
print(f"rapports admissibles non triviaux : {nb} ; appariements hors F1 / propres non saturés : {bad}")
