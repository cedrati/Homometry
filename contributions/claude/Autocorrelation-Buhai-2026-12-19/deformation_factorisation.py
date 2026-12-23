#!/usr/bin/env python3
"""Invariant « côté factorisation » de dimension de famille [Adapt, Calc].
Données : P_A = F·G (F = facteur retourné, irréductible non réciproque ; G = P_A/F, peut contenir des facteurs
réciproques) et P_B = F*·G (à translation près). On cherche les DÉFORMATIONS des exposants :
  phi_s (s ∈ supp F), psi_t (t ∈ supp G), et F* déformé par phi*_s = phi_{smax} + phi_{smin} - phi_s (réflexion
  étiquetée), telles que, dans les deux produits développés F·G et F*·G, chaque GROUPE de termes de même exposant
  reste un groupe (phi_s + psi_t égaux à l'intérieur de chaque groupe). Un point générique de cet espace conserve
  tous les coefficients, donc donne une paire homométrique (P̃_A = F̃G̃, P̃_B = F̃*G̃) de même structure.
  d_fact = dim(espace) - 2  (on retire les translations de phi et de psi ; la dilatation globale reste : d_fact >= 1).
Comparaison avec la dimension de famille des appariements (2 pour F1, 1 pour les sporadiques).
On essaie les deux choix de facteur retourné (T ou l'autre facteur non réciproque) et on retient le maximum."""
import json, itertools, math
import sympy as sp
from collections import defaultdict
x = sp.symbols('x')
def rank(M):
    M = [list(r) for r in M]; r = 0
    if not M: return 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                a, b = M[i][c], M[r][c]; M[i] = [u*b - v*a for u, v in zip(M[i], M[r])]
                g = math.gcd(*M[i]) or 1; M[i] = [u//g for u in M[i]]
        r += 1
    return r
def terms(Pl): return {e[0]: c for e, c in Pl.terms()}
def dfact(F, G):
    tF, tG = terms(F), terms(G); SF, SG = sorted(tF), sorted(tG)
    nF, nG = len(SF), len(SG); n = nF + nG
    smin, smax = SF.index(min(SF)), SF.index(max(SF))
    rows = []
    for refl in (False, True):
        groups = defaultdict(list)
        for i, s in enumerate(SF):
            e_s = (max(SF) + min(SF) - s) if refl else s
            for j, t in enumerate(SG): groups[e_s + t].append((i, j))
        # vérifie que les coefficients du produit sont bien 0/1 (sinon F,G mal choisis)
        for e, members in groups.items():
            def vec(i, j):
                v = [0]*n
                if refl: v[smax] += 1; v[smin] += 1; v[i] -= 1
                else: v[i] += 1
                v[nF + j] += 1; return v
            v0 = vec(*members[0])
            for m in members[1:]:
                rows.append([a - b for a, b in zip(vec(*m), v0)])
    dim = n - rank(rows)
    return dim - 2
res = json.load(open("sortie_campagne.json"))
lignes = []
for r in res:
    A = sorted(r["A"]); PA = sp.Poly(sum(x**a for a in A), x)
    nonrec = [sp.Poly(sp.sympify(f), x) for f, e, _, _ in r["facteurs"]]
    best = None; detail = []
    for F in nonrec:
        rv = sp.Poly(sp.expand(x**F.degree()*F.as_expr().subs(x, 1/x)), x)
        if rv == F or rv == -F: continue
        q, rem = sp.div(PA, F)
        if not rem.is_zero: continue
        for Fs in (F, -F):
            G = sp.Poly(sp.expand(q.as_expr()*(1 if Fs == F else -1)), x)
            Fstar = sp.Poly(sp.expand(x**Fs.degree()*Fs.as_expr().subs(x, 1/x)), x)
            PB = Fstar*G
            if not all(c in (0, 1) for c in PB.all_coeffs()): continue
            d = dfact(Fs, G); detail.append((str(Fs.as_expr())[:30], d))
            best = d if best is None else max(best, d)
    lignes.append(f"{r['type']:13s} {r['nom']:15s} d_fact={best}  (choix : {detail})")
open("sortie_deformation_factorisation.txt", "w").write("\n".join(lignes) + "\n"); print("\n".join(lignes))
