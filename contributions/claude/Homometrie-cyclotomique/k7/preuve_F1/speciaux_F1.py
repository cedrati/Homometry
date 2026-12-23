#!/usr/bin/env python3
"""[D, vérification finie sur Q] Rapports spéciaux t = c/u de F1 :
 R' : t où le profil de multiplicités de Δ(1,t) n'est pas générique (coïncidences entre les 21 formes) ;
 R  : t où une bijection signée des classes doublées est cohérente sans être formelle.
Pour chaque t spécial admissible et non trivial, on calcule sur Q la fibre de Δ dans F1 :
tous les (u',c') rationnels avec Δ(u',c') = Δ(1,t) (multiensembles de classes ±)."""
import itertools
from fractions import Fraction as Fr
from collections import Counter
KI = (1,1,2,3,3,4,5,5,6); KX = (-6,-5,-3,-2,-1,-1,0,0,1,2,4,5)
def Delta(U, C): return [k*U for k in KI] + [C + k*U for k in KX]
def cls(L): return Counter(abs(x) for x in L)
def points(U, C):
    A = {0, U, 3*U, 6*U, C, C+U, C+5*U}; B = {0, 3*U, 5*U, 6*U, C, C+4*U, C+5*U}
    return A, B
def canonZ(S):
    best = None
    for s in (1, -1):
        T = sorted(s*x for x in S); Cc = tuple(x - T[0] for x in T)
        if best is None or Cc < best: best = Cc
    return best
# R' : coïncidences entre formes (u = 1) : k1 = ±k2 (internes, jamais pour t), t + k = ±m, 2t = -(k+k')
Rp = set()
for k in KX:
    for m in KI + (0,): Rp |= {Fr(m - k), Fr(-m - k)}
for k, k2 in itertools.combinations_with_replacement(KX, 2):
    Rp.add(Fr(-(k + k2), 2))
# R : bijections des classes doublées {1,3,5,t-1,t} (u'=1 normalisé via u', on cherche u',c' libres)
R = set()
D2 = lambda U, C: [U, 3*U, 5*U, C - U, C]
for perm in itertools.permutations(range(5)):
    for sg in itertools.product((1, -1), repeat=5):
        # inconnues u', c', t (u = 1) : forme α'u' + β'c' = sg*(α + β t) ; équations linéaires en (u', c', t)
        rows = []
        src = [(1,0),(3,0),(5,0),(-1,1),(0,1)]; tgt = [(1,0),(3,0),(5,0),(-1,1),(0,1)]
        for i in range(5):
            (al, be), (ga, de) = src[i], tgt[perm[i]]; s = sg[i]
            rows.append((Fr(al), Fr(be), Fr(-s*de), Fr(s*ga)))   # al u' + be c' - s de t = s ga
        # résoudre par élimination (3 inconnues, 5 équations)
        import sympy as sp
        M = sp.Matrix([[r[0], r[1], r[2]] for r in rows]); v = sp.Matrix([r[3] for r in rows])
        sol = sp.linsolve((M, v), *sp.symbols('x y z'))
        for s in sol:
            if all(getattr(q, 'is_number', False) for q in s): R.add(Fr(str(s[2])))
S = sorted(t for t in (R | Rp))
print("rapports spéciaux (R ∪ R') :", len(S))
res = []
for t in S:
    A, B = points(Fr(1), t)
    if len(A) != 7 or len(B) != 7 or canonZ(A) == canonZ(B): continue
    D = cls(Delta(Fr(1), t)); vals = sorted(D)
    fib = set()
    for d in vals:
        for k in set(KI):
            for su in (1, -1):
                U = su*Fr(d, k)
                for d2 in vals:
                    for k2 in set(KX):
                        for sc in (1, -1):
                            C = sc*d2 - k2*U
                            if cls(Delta(U, C)) == D:
                                A2, B2 = points(U, C)
                                if len(A2) == 7 and len(B2) == 7: fib.add((U, C))
    # orbite attendue de (1,t)
    orb = {(Fr(1), t), (Fr(1), 1 - t), (Fr(-1), t - 1), (Fr(-1), -t)}
    extra = fib - orb
    res.append((t, len(fib), extra))
bad = [r for r in res if r[2]]
print(f"rapports spéciaux admissibles et non triviaux : {len(res)} ; fibres = orbites (taille 4) : {sum(1 for r in res if not r[2])} ; fibres plus grosses : {len(bad)}")
for t, n, ex in bad: print(f"   t = {t} : fibre de taille {n}, paramètres hors orbite : {sorted(ex)[:6]}")
