#!/usr/bin/env python3
"""Confrontation des deux méthodes, instance par instance.
 (i)  fibre par factorisation de l'autocorrélation (campagne) ;
 (ii) fibre par énumération directe dans Z (liste z7b, diamètre <= 112, construite par différences, sans factorisation) ;
 (iii) dimension de famille (appariements signés : rang du réseau L_sigma max - 2, via rang exact entier) ;
 (iv) « espace des résidus » à la Buhai : b_P = (DP)P# - P(DP#) pour chaque solution P, rang du Q-espace engendré,
      et vecteur des résidus (constant sur chaque facteur irréductible) : ord_f(P) - ord_f(P#)."""
import json, itertools, math, sys
import sympy as sp
x = sp.symbols('x')
res = json.load(open("sortie_campagne.json"))
def canon(S): return tuple(min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1)))
# (ii) z7b
fibz = {}
# liste z7b : concaténation de Suite-2026-12-19/smith7/z7b_6_64.txt et z7b_65_112.txt (branche de la PR #21)
Z7B = sys.argv[1] if len(sys.argv) > 1 else "z7b_6_112.txt"
for line in open(Z7B):
    sets = [tuple(map(int, s.split())) for s in line.strip().split(";") if s.strip()]
    cl = sorted({canon(S) for S in sets})
    for S in cl: fibz[S] = cl
# (iii) rang des appariements (entiers purs)
def rank(M):  # rang exact (entiers), copie de certif_isolement_F1.py (PR #23)
    M = [list(r) for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                a, b = M[i][c], M[r][c]; M[i] = [x*b - y*a for x, y in zip(M[i], M[r])]
                g = math.gcd(*M[i]) or 1; M[i] = [x//g for x in M[i]]
        r += 1
    return r
from collections import defaultdict
def famdim(A, B):
    dA = defaultdict(list); dB = defaultdict(list)
    for i, j in itertools.combinations(range(7), 2):
        dA[A[j]-A[i]].append((i, j)); dB[B[j]-B[i]].append((i, j))
    best = 0
    for perms in itertools.product(*[itertools.permutations(dB[d]) for d in sorted(dA)]):
        rows = []
        for d, pb in zip(sorted(dA), perms):
            for (i, j), (k, l) in zip(dA[d], pb):
                r = [0]*14; r[j] += 1; r[i] -= 1; r[7+l] -= 1; r[7+k] += 1; rows.append(r)
        best = max(best, 14 - rank(rows))
    return best - 2
def residus(P, Pr, facteurs):
    out = []
    for f, e, _, _ in facteurs:
        F = sp.Poly(sp.sympify(f), x)
        def ordre(Q):
            o = 0; Q = sp.Poly(Q, x)
            while True:
                q, r = sp.div(Q, F)
                if not r.is_zero: return o
                Q = q; o += 1
        out.append(ordre(P) - ordre(Pr))
    return out
lignes = []
for r in res:
    A = sorted(r["A"]); B = sorted(r["B_attendu"])
    cl_fact = [tuple(c) for c in r["classes"]]
    cl_z = fibz.get(canon(A)) if r["D"] <= 112 else None
    dim = famdim(A, B)
    bs = []; rv = []
    for alpha, S in r["solutions_01"]:
        P = sp.Poly(sum(x**s for s in S), x); d = P.degree()
        Pr = sp.Poly(sp.expand(x**d * P.as_expr().subs(x, 1/x)), x)
        D = lambda Q: sp.Poly(x*sp.diff(Q.as_expr(), x), x)
        b = D(P)*Pr - P*D(Pr); bs.append(b.all_coeffs())
        rv.append(residus(P, Pr, r["facteurs"]))
    L = max(len(c) for c in bs); M = sp.Matrix([[0]*(L-len(c)) + c for c in bs])
    lignes.append(f"{r['type']:13s} {r['nom']:15s} classes_fact={len(cl_fact)} "
                  f"z7b={'—' if cl_z is None else ('IDENTIQUE' if cl_z == cl_fact else 'DIFFÉRENT')} "
                  f"dim_famille={dim} rang_W={M.rank()} résidus={sorted(set(map(tuple, rv)))}")
open("sortie_comparaison_methodes.txt", "w").write("\n".join(lignes) + "\n")
print("\n".join(lignes))
