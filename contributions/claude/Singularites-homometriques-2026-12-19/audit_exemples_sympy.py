#!/usr/bin/env python3
"""Audit sympy (indépendant de branches.py) des trois exemples k = 9 témoins des trois types de singularité :
dim ker Φ, rang des M_σ témoins, inclusion K_σ ⊂ ker Φ, dimensions des intersections et sommes de branches,
et, pour la dégénérescence pure, un vecteur explicite v ∈ ker Φ hors de toute branche avec l'obstruction d'ordre 2
Q_ℓ(v) = Σ_{e∈ℓ,A} δ_e(v)² − Σ_{f∈ℓ,B} δ_f(v)² ≠ 0 dans une classe ℓ (Proposition 5 du rapport)."""
import itertools, json
from collections import defaultdict
from pathlib import Path
import sympy as sp
ICI = Path(__file__).resolve().parent
exec((ICI / "audit_k8_sympy.py").read_text().split("cert = json.load")[0])
exec((ICI / "branches.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
EX = {"collision pure": ([0,1,3,6,7,8,14,16,20], [0,1,7,9,13,14,15,17,20]),
      "dégénérescence pure": ([0,1,3,4,7,15,16,18,21], [0,1,3,6,14,15,17,18,21]),
      "mixte": ([0,1,3,4,7,11,12,14,17], [0,1,3,6,10,11,13,14,17])}
out = {}
for nom, (A, B) in EX.items():
    k = len(A); L, P = Phi(A, B); KPhi = P.nullspace(); r = analyse(A, B, True)
    Ks = []; rangs = []
    for s in r["temoins_sigma"]:
        M = M_sigma(A, B, s); K = M.nullspace(); assert all((P * v).is_zero_matrix for v in K); Ks.append(K); rangs.append(M.rank())
    d = dict(A=A, B=B, dim_ker_Phi=len(KPhi), rangs_M_sigma_temoins=rangs, dims_branches=[len(K) for K in Ks],
             dim_somme_branches=dim([v for K in Ks for v in K]))
    if len(Ks) >= 2: d["dims_intersections"] = [dim(inter(Ks[i], Ks[j])) for i, j in itertools.combinations(range(len(Ks)), 2)]
    # vecteur de ker Φ hors des branches : premier vecteur de base de ker Φ non contenu dans la somme des branches
    S = [v for K in Ks for v in K]
    hors = [v for v in KPhi if dim(S + [v]) > dim(S)]
    if hors:
        v = hors[0]; cl = defaultdict(lambda: [[], []])
        for i, j in itertools.combinations(range(k), 2):
            cl[A[j]-A[i]][0].append(v[j] - v[i]); cl[B[j]-B[i]][1].append(v[k+j] - v[k+i])
        Q = {l: sum(x**2 for x in cl[l][0]) - sum(x**2 for x in cl[l][1]) for l in L}
        S1 = {l: sum(cl[l][0]) - sum(cl[l][1]) for l in L}
        assert all(x == 0 for x in S1.values())                          # v ∈ ker Φ : sommes par classe égales
        d["vecteur_hors_branches"] = [str(x) for x in v]
        d["obstructions_ordre_2_non_nulles"] = {str(l): str(q) for l, q in Q.items() if q != 0}
    out[nom] = d
    print(nom, json.dumps({x: y for x, y in d.items() if x != "vecteur_hors_branches"}, ensure_ascii=False))
Path("resultats_audit_exemples_sympy.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
