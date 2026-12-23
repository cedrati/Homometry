#!/usr/bin/env python3
"""Critère exact de réduction du schéma d'homométrie H_k en un point p = (A,B) — triptyque K_max ⊆ K_+ ⊆ T = ker Φ.

Théorème R (rapport §3) [D, modulo deux résultats classiques cités] : le germe schématique de H_k en p est isomorphe au germe
en 0 du CÔNE défini dans T (coordonnées a ∈ Q^r sur une base de ker Φ) par l'idéal HOMOGÈNE
      I = ( P_{ℓ,q}|_T : ℓ classe, 2 ≤ q ≤ m_ℓ ),   P_{ℓ,q}(a) = Σ_{e∈A_ℓ} (s(e)·a)^q − Σ_{f∈B_ℓ} (s(f)·a)^q.
Donc : H_k réduit en p ⇔ I radical ⇔ I = J := idéal de ∪_σ K_σ (= réunion des branches).
Par Derksen–Sidman, J est engendré en degré ≤ b (b = nombre de branches) ; comme I ⊆ J :
      H_k réduit en p  ⇔  dim I_d = dim J_d pour tout d ≤ b       (algèbre linéaire exacte sur Q, degré par degré).
Calculé ici : dim I_d, dim J_d pour d = 1..max(b, 2) (+ un degré de plus à titre d'information),
premier degré de non-réduction d*, et contrôle I_d ⊆ J_d."""
import itertools, json, math, sys
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "branches.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
def monomes(r, d): return list(itertools.combinations_with_replacement(range(r), d))
def puissance_lineaire(s, q, r):
    """(s·a)^q développé : dict monôme (tuple trié d'indices) -> Fraction"""
    out = defaultdict(Fr); nz = [i for i in range(r) if s[i] != 0]
    for mono in itertools.combinations_with_replacement(nz, q):
        c = Counter(mono); coef = Fr(math.factorial(q))
        for i, e in c.items(): coef = coef / math.factorial(e) * s[i]**e
        out[mono] += coef
    return out
def generateurs(A, B, base, r, qmax=None):
    k = len(A); eA = defaultdict(list); eB = defaultdict(list)
    for i, j in itertools.combinations(range(k), 2):
        eA[A[j]-A[i]].append(tuple(v[j] - v[i] for v in base)); eB[B[j]-B[i]].append(tuple(v[k+j] - v[k+i] for v in base))
    G = []
    for l in sorted(eA):
        if Counter(eA[l]) == Counter(eB[l]): continue                      # classe non fautive : P ≡ 0 sur T
        m = len(eA[l])
        for q in range(2, (m if qmax is None else min(m, qmax)) + 1):
            P = defaultdict(Fr)
            for s in eA[l]:
                for mo, c in puissance_lineaire(s, q, r).items(): P[mo] += c
            for s in eB[l]:
                for mo, c in puissance_lineaire(s, q, r).items(): P[mo] -= c
            P = {mo: c for mo, c in P.items() if c != 0}
            G.append(dict(classe=l, m=m, q=q, poly=P))
    return G, eA, eB
import flint
def entiers(rows):
    """lignes rationnelles -> lignes entières (chaque ligne multipliée par le ppcm de ses dénominateurs : rang inchangé)"""
    out = []
    for r in rows:
        den = 1
        for x in r: den = den * x.denominator // math.gcd(den, x.denominator)
        out.append([int(x * den) for x in r])
    return out
def rang(rows, ncols):
    """rang exact sur Q (python-flint, fmpz_mat.rank : arithmétique entière exacte)"""
    if not rows: return 0
    return flint.fmpz_mat(entiers(rows)).rank()
def espace_I(G, r, d):
    cols = {mo: x for x, mo in enumerate(monomes(r, d))}; rows = []
    for g in G:
        if g["q"] > d or not g["poly"]: continue
        for mu in monomes(r, d - g["q"]):
            row = [Fr(0)]*len(cols)
            for mo, c in g["poly"].items(): row[cols[tuple(sorted(mo + mu))]] += c
            rows.append(row)
    return rows, len(cols)
def contraintes_J(branches_K, r, d):
    """f ∈ J_d ⇔ f(Σ t_j k_j) ≡ 0 pour chaque branche K = vect(k_j) : lignes = coefficients en t"""
    mons = monomes(r, d); rows = []
    for K in branches_K:
        kd = len(K); tm = {tm: x for x, tm in enumerate(monomes(kd, d))}
        M = [[Fr(0)]*len(mons) for _ in tm]
        for x, mo in enumerate(mons):
            # monôme a_{i1}...a_{id} avec a_i = Σ_j t_j K[j][i]
            poly = {(): Fr(1)}
            for i in mo:
                nouv = defaultdict(Fr)
                for t, c in poly.items():
                    for j in range(kd):
                        if K[j][i] != 0: nouv[tuple(sorted(t + (j,)))] += c * K[j][i]
                poly = nouv
            for t, c in poly.items(): M[tm[t]][x] += c
        rows += M
    return rows, len(mons)
def etude(A, B, dmax_extra=1):
    r0 = analyse(A, B, True); r = r0["dim_ker_Phi"]; k = len(A); n = 2*k
    L, P = phi(A, B); base = noyau(P, n)
    G, eA, eB = generateurs(A, B, base, r)
    Ds = [[tuple(Fr(x) for x in row) for row in D] for D in r0["branches_D"]]
    Ks = [noyau(D, r) if D else [tuple(Fr(int(i == j)) for j in range(r)) for i in range(r)] for D in Ds]
    b = len(Ks); dsup = max(b, 2) + (dmax_extra if math.comb(r + max(b, 2), max(b, 2) + 1) <= 2000 else 0); hil = []; d_star = None
    for d in range(1, dsup + 1):
        I_rows, nc = espace_I(G, r, d); Jc, _ = contraintes_J(Ks, r, d)
        dimJ = nc - rang(Jc, nc); dimI = rang(I_rows, nc)
        # contrôle I_d ⊆ J_d : chaque ligne de I satisfait les contraintes de J
        inclus = (flint.fmpz_mat(entiers(I_rows)) * flint.fmpz_mat(entiers(Jc)).transpose()).is_zero() if (I_rows and Jc) else True
        assert inclus, "I_d ⊄ J_d"
        hil.append(dict(d=d, dim_I=dimI, dim_J=dimJ, monomes=nc))
        if d_star is None and dimI < dimJ and d <= b: d_star = d
    reduit = all(h["dim_I"] == h["dim_J"] for h in hil if h["d"] <= b)
    return dict(A=A, B=B, k=k, r=r, type_PR43=r0["type"], nb_branches=b, dims_branches=r0["dims_branches"],
                E_total=r0["exces_total"], E_tangent=r0["exces_non_reduit"], E_collision=r0["exces_collision"],
                generateurs=[dict(classe=g["classe"], m=g["m"], q=g["q"], nb_termes=len(g["poly"])) for g in G],
                multiplicites_classes_fautives=sorted({(g["classe"], g["m"]) for g in G}),
                fonction_de_Hilbert=hil, degre_borne_Derksen_Sidman=b, reduit=reduit, premier_degre_non_reduction=d_star)
if __name__ == "__main__":
    for A, B in [([0,1,3,4,7,8,9,13], [0,1,5,6,7,9,10,13]), ([0,1,3,4,7,15,16,18,21], [0,1,3,6,14,15,17,18,21])]:
        e = etude(A, B); print(json.dumps({x: e[x] for x in ("A", "type_PR43", "E_tangent", "E_collision", "nb_branches", "fonction_de_Hilbert", "reduit", "premier_degre_non_reduction")}, ensure_ascii=False))
