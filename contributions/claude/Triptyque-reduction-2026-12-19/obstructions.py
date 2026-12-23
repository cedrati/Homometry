#!/usr/bin/env python3
"""Obstructions d'ordre supérieur P_{ℓ,q} (q ≥ 2) sur T = ker Φ, pour les 90 paires singulières (corpus bornés de la PR #43).
Définitions : ord(v) = min{ q ≥ 2 : ∃ℓ, P_{ℓ,q}(v) ≠ 0 } (= ∞ ⇔ v ∈ ∪ K_σ, Proposition C de la PR #43) ; V_q = {v : P_{ℓ,j}(v) = 0, j ≤ q}.
« Les quadriques suffisent » ⇔ V_2 = ∪ K_σ (ensemblistement).
(1) Critère suffisant [D] : toutes les classes fautives ont m_ℓ ≤ 2 ⇒ V_2 = ∪ K_σ (deux nombres sont déterminés par somme et somme des carrés).
(2) Témoins [D, certificat exact] : si x ∈ S (une branche), tous les P s'annulent en x et P_{ℓ,2}(x+u) = 2 B_ℓ(x,u) + P_{ℓ,2}(u)
    est AFFINE en x. On résout B_ℓ(x,u) = −P_{ℓ,2}(u)/2 (∀ℓ) pour x ∈ S, u parcourant une liste déterministe de vecteurs de T ;
    si v = x + u a un P_{ℓ,q}(v) ≠ 0 pour un q ≥ 3, alors v ∈ V_2 \\ ∪K : direction non obstruée à l'ordre 2, bloquée à l'ordre ord(v) ≥ 3.
(3) Ordre générique : plus petit q tel qu'un P_{ℓ,q}|_T ≢ 0 ; ordre des directions de collision v = k1 + k2 (k_i ∈ branches)."""
import itertools, json, math
from fractions import Fraction as Fr
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "reduction.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
def evaluer(eA, eB, v):
    out = {}
    for l in eA:
        a = [sum(x*y for x, y in zip(s, v)) for s in eA[l]]; b = [sum(x*y for x, y in zip(s, v)) for s in eB[l]]
        for q in range(2, len(a) + 1):
            d = sum(x**q for x in a) - sum(y**q for y in b)
            if d != 0: out[(l, q)] = d
    return out
def ordre(eA, eB, v):
    o = evaluer(eA, eB, v); return (min(q for (l, q) in o), o) if o else (None, o)
def resoudre(eA, eB, S, u):
    """x = Σ c_j S_j avec 2 B_ℓ(x,u) + P_{ℓ,2}(u) = 0 pour toute classe ℓ (m_ℓ ≥ 2) ; renvoie une solution particulière ou None"""
    lignes = []
    for l in eA:
        if len(eA[l]) < 2: continue
        su = [sum(x*y for x, y in zip(s, u)) for s in eA[l]]; tu = [sum(x*y for x, y in zip(s, u)) for s in eB[l]]
        coef = [2*(sum(sum(x*y for x, y in zip(s, Sj)) * a for s, a in zip(eA[l], su)) - sum(sum(x*y for x, y in zip(s, Sj)) * a for s, a in zip(eB[l], tu))) for Sj in S]
        rhs = -(sum(a*a for a in su) - sum(a*a for a in tu))
        lignes.append(coef + [rhs])
    if not lignes: return [Fr(0)]*len(u)
    R = rref(lignes, len(S) + 1); piv = [next(c for c in range(len(S) + 1) if row[c] != 0) for row in R]
    if len(S) in piv: return None                                   # système incompatible
    c = [Fr(0)]*len(S)
    for row, pc in zip(R, piv): c[pc] = row[len(S)]
    return [sum(cj * Sj[i] for cj, Sj in zip(c, S)) for i in range(len(u))]
def etude_obs(A, B):
    r0 = analyse(A, B, True); r = r0["dim_ker_Phi"]; k = len(A); L, P = phi(A, B); base = noyau(P, 2*k)
    G, eA, eB = generateurs(A, B, base, r)
    Ds = [[tuple(Fr(x) for x in row) for row in D] for D in r0["branches_D"]]
    Ks = [noyau(D, r) if D else [tuple(Fr(int(i == j)) for j in range(r)) for i in range(r)] for D in Ds]
    fautives = sorted({(g["classe"], g["m"]) for g in G})
    ordre_generique = min((g["q"] for g in G if g["poly"]), default=None)
    critere_m2 = all(m <= 2 for _, m in fautives)
    # vecteurs u : base canonique de T, sommes de deux, puis combinaisons 1..3 déterministes
    us = [tuple(Fr(int(i == j)) for j in range(r)) for i in range(r)]
    us += [tuple(Fr(int(i == j) + int(i2 == j)) for j in range(r)) for i, i2 in itertools.combinations(range(r), 2)]
    us += [tuple(Fr(((7*i + 3*j) % 5) - 2) for j in range(r)) for i in range(6)]
    temoins = []
    for bi, S in enumerate(Ks):
        for u in us:
            x = resoudre(eA, eB, S, list(u))
            if x is None: continue
            v = [a + b for a, b in zip(x, u)]; o, vals = ordre(eA, eB, v)
            assert all(q != 2 for (l, q) in vals), "v ∉ V_2"
            if o is not None:
                temoins.append(dict(branche=bi, u=[str(t) for t in u], v=[str(t) for t in v], ordre=o,
                                    obstruction={f"{l},{q}": str(d) for (l, q), d in sorted(vals.items()) if q == o}))
                break
    ord_coll = None
    if len(Ks) >= 2:
        v = [sum(K[0][i] for K in Ks[:2]) + sum(K[-1][i] for K in Ks[:2]) for i in range(r)]
        o, vals = ordre(eA, eB, v); ord_coll = o
    if critere_m2: verdict = "quadriques suffisantes [D, critère m ≤ 2]"
    elif temoins: verdict = "quadriques insuffisantes [témoin exact]"
    else: verdict = "non décidé (aucun témoin trouvé)"
    return dict(A=A, B=B, k=k, r=r, type_PR43=r0["type"], classes_fautives_m=fautives, ordre_generique=ordre_generique,
                ordre_direction_collision=ord_coll, critere_m_le_2=critere_m2, temoins=temoins[:3],
                ordres_temoins=sorted({t["ordre"] for t in temoins}), verdict=verdict)
if __name__ == "__main__":
    res = []
    for n in ("k8", "k9", "k10"):
        for p in json.load(open(ICI / "copies_pr43" / f"resultats_branches_{n}.json"))["paires"]:
            if p["lisse"]: continue
            e = etude_obs(p["A"], p["B"]); e["corpus"] = n; res.append(e)
            print(n, e["A"], e["type_PR43"], "ord gén", e["ordre_generique"], "ord coll", e["ordre_direction_collision"], "témoins ordres", e["ordres_temoins"], "|", e["verdict"], flush=True)
    bil = dict(paires=len(res), verdicts=dict(Counter(e["verdict"] for e in res)), ordre_generique=dict(Counter(str(e["ordre_generique"]) for e in res)),
               ordres_temoins=dict(Counter(str(e["ordres_temoins"]) for e in res)),
               par_type={f"{t} | {v}": c for (t, v), c in sorted(Counter((e["type_PR43"], e["verdict"]) for e in res).items())})
    print("BILAN", json.dumps(bil, ensure_ascii=False, indent=1))
    Path("resultats_obstructions.json").write_text(json.dumps(dict(bilan=bil, paires=res), ensure_ascii=False, indent=1))
