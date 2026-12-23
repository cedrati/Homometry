#!/usr/bin/env python3
"""Vérification de la Proposition « déformation de factorisation ⟹ paires homométriques » sur les 34 instances :
pour le choix de facteur retourné réalisant d_fact, on tire 20 points entiers aléatoires de l'espace de déformation
(nullspace exact sympy), on reconstruit F̃, G̃, P̃_A = F̃G̃, P̃_B = F̃*G̃ (exposants déformés, mêmes coefficients) et on
vérifie : coefficients 0/1, 7 termes, homométrie directe, non-trivialité."""
import json, random, itertools, math
import sympy as sp
from collections import defaultdict, Counter
x = sp.symbols('x'); random.seed(1)
exec(open("deformation_factorisation.py").read().split("res = json.load")[0])
def espace(F, G):
    tF, tG = terms(F), terms(G); SF, SG = sorted(tF), sorted(tG); nF, nG = len(SF), len(SG); n = nF+nG
    smin, smax = SF.index(min(SF)), SF.index(max(SF)); rows = []
    for refl in (False, True):
        groups = defaultdict(list)
        for i, s in enumerate(SF):
            e_s = (max(SF)+min(SF)-s) if refl else s
            for j, t in enumerate(SG): groups[e_s+t].append((i, j))
        for e, members in groups.items():
            def vec(i, j):
                v = [0]*n
                if refl: v[smax] += 1; v[smin] += 1; v[i] -= 1
                else: v[i] += 1
                v[nF+j] += 1; return v
            v0 = vec(*members[0])
            for m in members[1:]: rows.append([a-b for a, b in zip(vec(*m), v0)])
    N = sp.Matrix(rows).nullspace()
    return SF, SG, tF, tG, N
def produit(SF, SG, tF, tG, phi, psi, refl):
    c = Counter()
    for i, s in enumerate(SF):
        e = (phi[SF.index(max(SF))] + phi[SF.index(min(SF))] - phi[i]) if refl else phi[i]
        for j, t in enumerate(SG): c[e + psi[j]] += tF[s]*tG[t]
    return {k: v for k, v in c.items() if v}
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
res = json.load(open("sortie_campagne.json")); lignes = []
for r in res:
    A = sorted(r["A"]); PA = sp.Poly(sum(x**a for a in A), x); ok_total = 0; essais = 0; dmax = -1
    for f, e, _, _ in r["facteurs"]:
        F = sp.Poly(sp.sympify(f), x); rv = sp.Poly(sp.expand(x**F.degree()*F.as_expr().subs(x, 1/x)), x)
        if rv == F or rv == -F: continue
        q, rem = sp.div(PA, F)
        if not rem.is_zero: continue
        Fstar = rv
        if not all(c in (0, 1) for c in (Fstar*q).all_coeffs()): continue
        if dfact(F, q) < dmax: continue
        dmax = dfact(F, q)
        SF, SG, tF, tG, N = espace(F, q); ok = 0
        for _ in range(20):
            coef = [random.randint(-50, 50) for _ in N]
            v = sum((c*b for c, b in zip(coef, N)), sp.zeros(len(N[0]), 1))
            L = 1
            for z in v: L = L*sp.fraction(z)[1]//math.gcd(L, sp.fraction(z)[1])
            v = [int(z*L) for z in v]
            phi, psi = v[:len(SF)], v[len(SF):]
            pA, pB = produit(SF, SG, tF, tG, phi, psi, False), produit(SF, SG, tF, tG, phi, psi, True)
            if sorted(pA.values()) != [1]*7 or sorted(pB.values()) != [1]*7: continue   # dégénéré (collision)
            Ad, Bd = sorted(pA), sorted(pB)
            dA = sorted(abs(a-b) for a, b in itertools.combinations(Ad, 2)); dB = sorted(abs(a-b) for a, b in itertools.combinations(Bd, 2))
            if dA == dB and canon(Ad) != canon(Bd): ok += 1
        ok_total = ok; essais = 20
    lignes.append(f"{r['type']:13s} {r['nom']:15s} d_fact={dmax} : {ok_total}/{essais} points aléatoires -> paire homométrique non triviale")
open("sortie_verif_deformation.txt", "w").write("\n".join(lignes)+"\n"); print("\n".join(lignes))
