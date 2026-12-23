#!/usr/bin/env python3
"""(1) Certificats explicites pour des contre-exemples à (R) (k = 8, 9, 10), sans énumération des appariements
    (impossible : jusqu'à ~4,6·10^12 appariements). Par le lemme du test rapide [D], (R) est fausse ssi pour une classe
    de longueur ℓ les multiensembles de signatures s(e) diffèrent entre A et B. Le certificat donne une base exacte de
    ker Φ, la classe ℓ fautive et les deux multiensembles : vérifiable à la main.
    Conséquence [D] : tout K_σ est un sous-espace strict de ker Φ, donc d_app + 2 < dim ker Φ (schéma singulier en (A,B)).
(2) Test rapide exact de (R) sur toutes les paires à 7 points de deps/z7b_6_112.txt (diamètres 6 à 112)."""
import json, itertools
from collections import Counter, defaultdict
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "lissite_rapide.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
def certificat(A, B):
    k = len(A); n = 2*k; L = sorted({b - a for a, b in itertools.combinations(A, 2)}); col = {l: x for x, l in enumerate(L)}
    Phi = [[0]*n for _ in L]
    for i, j in itertools.combinations(range(k), 2):
        Phi[col[A[j]-A[i]]][j] += 1; Phi[col[A[j]-A[i]]][i] -= 1; Phi[col[B[j]-B[i]]][k+j] -= 1; Phi[col[B[j]-B[i]]][k+i] += 1
    base = ker(Phi, n); assert all(sum(r[x]*v[x] for x in range(n)) == 0 for r in Phi for v in base)
    sA = defaultdict(Counter); sB = defaultdict(Counter)
    for i, j in itertools.combinations(range(k), 2):
        sA[A[j]-A[i]][tuple(str(v[j] - v[i]) for v in base)] += 1; sB[B[j]-B[i]][tuple(str(v[k+j] - v[k+i]) for v in base)] += 1
    fautives = [l for l in L if sA[l] != sB[l]]
    l = fautives[0] if fautives else None
    return dict(A=A, B=B, k=k, nb_longueurs=len(L), dim_ker_Phi=len(base), rang_Phi=n - len(base), c=len(L) - (n - len(base)),
                base_ker_Phi=[[str(x) for x in v] for v in base], classes_fautives=fautives,
                certificat=None if l is None else dict(longueur=l, signatures_A={";".join(s): m for s, m in sA[l].items()},
                                                        signatures_B={";".join(s): m for s, m in sB[l].items()}))
cas = [([0,1,3,4,7,8,9,13], [0,1,5,6,7,9,10,13]), ([0,1,3,4,7,9,10,14], [0,1,5,7,8,10,11,14]),
       ([0,1,2,5,6,7,9,11,14], [0,1,5,6,7,9,10,12,14]), ([0,1,2,3,4,7,8,10,14,17], [0,1,7,8,10,11,13,14,15,17])]
out = {"certificats": [certificat(A, B) for A, B in cas]}
for c in out["certificats"]:
    print("k", c["k"], c["A"], c["B"], "|L|", c["nb_longueurs"], "c", c["c"], "dim kerΦ", c["dim_ker_Phi"], "classes fautives", c["classes_fautives"])
    print("   classe", c["certificat"]["longueur"], ": A ->", c["certificat"]["signatures_A"], " B ->", c["certificat"]["signatures_B"])
res = []
for line in open(ICI / "deps" / "z7b_6_112.txt"):
    s = [sorted(map(int, t.split())) for t in line.strip().split(";") if t.strip()]
    for A, B in itertools.combinations(s, 2): q = lisse(A, B); q["D"] = max(A); res.append(q)
bil = dict(paires=len(res), R=sum(q["R"] for q in res), diametres=[min(q["D"] for q in res), max(q["D"] for q in res)],
           formule_d_app_12_moins_L_plus_c=sum(q["R"] and q["d_app_si_R"] == 12 - q["nb_longueurs"] + q["c"] for q in res),
           triplets_L_c_dapp={f"{a},{b},{d}": v for (a, b, d), v in Counter((q["nb_longueurs"], q["c"], q["d_app_si_R"]) for q in res).most_common()})
out["z7b"] = dict(bilan=bil, paires=res)
print("z7b 6–112 :", json.dumps(bil))
Path("resultats_verif_contre_exemples.json").write_text(json.dumps(out, indent=1))
