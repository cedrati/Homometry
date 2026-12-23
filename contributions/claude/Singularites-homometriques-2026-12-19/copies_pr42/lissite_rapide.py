#!/usr/bin/env python3
"""Test exact et rapide de la relation (R) « un K_σ égale ker Φ » (⇔ lissité du schéma d'homométrie en (A,B), Théorème 4),
sans énumérer les appariements.
Lemme [D] : soit (v_1..v_r) une base de ker Φ. Il existe σ avec ker Φ ⊂ K_σ ssi, pour chaque classe de longueur ℓ, le
multiensemble des vecteurs s(e) = (δ_e(v_1), ..., δ_e(v_r)) sur les arêtes e de A de longueur ℓ coïncide avec celui des
arêtes de B de longueur ℓ (δ_e(v) = variation de longueur de e sous v). Dans ce cas K_σ = ker Φ (car K_σ ⊂ ker Φ toujours),
et ce sous-espace est l'unique K_σ de dimension maximale.
Usage : python3 lissite_rapide.py k Dmax  (énumération exhaustive des paires non triviales comme contre_exemples_k.py)"""
import itertools, json, sys
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "contre_exemples_k.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
def lisse(A, B):
    k = len(A); n = 2*k; L = sorted({b - a for a, b in itertools.combinations(A, 2)}); col = {l: x for x, l in enumerate(L)}
    Phi = [[0]*n for _ in L]
    for i, j in itertools.combinations(range(k), 2):
        Phi[col[A[j]-A[i]]][j] += 1; Phi[col[A[j]-A[i]]][i] -= 1; Phi[col[B[j]-B[i]]][k+j] -= 1; Phi[col[B[j]-B[i]]][k+i] += 1
    base = ker(Phi, n); c = len(L) - (n - len(base))
    sA = defaultdict(Counter); sB = defaultdict(Counter)
    for i, j in itertools.combinations(range(k), 2):
        sA[A[j]-A[i]][tuple(v[j] - v[i] for v in base)] += 1
        sB[B[j]-B[i]][tuple(v[k+j] - v[k+i] for v in base)] += 1
    return dict(A=A, B=B, k=k, nb_longueurs=len(L), c=c, dim_ker_Phi=len(base), R=(sA == sB),
                d_app_si_R=(len(base) - 2) if sA == sB else None)
if __name__ == "__main__":
    k, Dmax = int(sys.argv[1]), int(sys.argv[2]); paires = fibres(k, Dmax); res = [lisse(A, B) for A, B in paires]
    for r in res:
        if not r["R"]: print("CONTRE-EXEMPLE", json.dumps(r), flush=True)
    bil = dict(k=k, Dmax=Dmax, paires=len(res), R=sum(r["R"] for r in res), d_app=dict(Counter(r["d_app_si_R"] for r in res)),
               nb_longueurs_c=dict(Counter(f"{r['nb_longueurs']},{r['c']}" for r in res)))
    print("BILAN", json.dumps(bil), flush=True)
    Path(f"resultats_lissite_k{k}_D{Dmax}.json").write_text(json.dumps(dict(bilan=bil, paires=res), indent=1))
