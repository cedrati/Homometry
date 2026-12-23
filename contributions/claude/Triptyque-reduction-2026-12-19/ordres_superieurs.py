#!/usr/bin/env python3
"""Les équations d'ordre q ≥ 3 sont-elles dans l'idéal des quadriques ? Pour chaque P_{ℓ,q}|_T (q ≥ 3), test exact
P_{ℓ,q} ∈ (I_{≤q-1})_q (idéal engendré par les ordres < q). Si toutes y sont : I = I_{≤2} (le schéma est défini par les quadriques).
Sinon : premier ordre « schématiquement nouveau » (même support ensembliste, cf. radical.py)."""
import json
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "radical.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
res = []
for n in ("k8", "k9", "k10"):
    for p in json.load(open(ICI / "copies_pr43" / f"resultats_branches_{n}.json"))["paires"]:
        if p["lisse"]: continue
        A, B = p["A"], p["B"]; r0 = analyse(A, B); r = r0["dim_ker_Phi"]; k = len(A); L, P = phi(A, B); base = noyau(P, 2*k)
        G, eA, eB = generateurs(A, B, base, r); nouveaux = Counter(); cache = {}
        for q in sorted({g["q"] for g in G if g["q"] >= 3}):
            Gm = [g for g in G if g["q"] < q]; cache = {}
            for g in G:
                if g["q"] == q and g["poly"] and not appartient(g["poly"], Gm, r, q, cache): nouveaux[q] += 1
        e = dict(A=A, B=B, k=k, corpus=n, type_PR43=r0["type"], ordres_presents=sorted({g["q"] for g in G}),
                 generateurs_nouveaux_par_ordre={str(q): c for q, c in sorted(nouveaux.items())}, I_egal_I2=(sum(nouveaux.values()) == 0))
        res.append(e); print(n, A, e["type_PR43"], "ordres", e["ordres_presents"], "nouveaux", e["generateurs_nouveaux_par_ordre"], "I = I_≤2 :", e["I_egal_I2"], flush=True)
bil = dict(paires=len(res), I_egal_I2=sum(e["I_egal_I2"] for e in res),
           par_type={f"{t} | I=I≤2 {v}": c for (t, v), c in sorted(Counter((e["type_PR43"], e["I_egal_I2"]) for e in res).items())},
           premier_ordre_nouveau=dict(Counter(str(min(map(int, e["generateurs_nouveaux_par_ordre"]))) if e["generateurs_nouveaux_par_ordre"] else "aucun" for e in res)))
print("BILAN", json.dumps(bil, ensure_ascii=False, indent=1))
Path("resultats_ordres_superieurs.json").write_text(json.dumps(dict(bilan=bil, paires=res), ensure_ascii=False, indent=1))
