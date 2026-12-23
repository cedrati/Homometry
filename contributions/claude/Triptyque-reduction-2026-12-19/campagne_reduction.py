#!/usr/bin/env python3
"""Campagne : critère exact de réduction (reduction.py) sur les 90 paires singulières des corpus bornés de la PR #43
(k = 8 : D ≤ 24 ; k = 9 : D ≤ 22 ; k = 10 : D ≤ 20). Les paires lisses sont régulières donc réduites [D] et ne sont pas recalculées."""
import json, time
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "reduction.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
res = []
for n in ("k8", "k9", "k10"):
    for p in json.load(open(ICI / "copies_pr43" / f"resultats_branches_{n}.json"))["paires"]:
        if p["lisse"]: continue
        t = time.time(); e = etude(p["A"], p["B"]); e["corpus"] = n; res.append(e)
        print(n, e["A"], e["type_PR43"], "E_tan", e["E_tangent"], "E_coll", e["E_collision"], "b", e["nb_branches"], "réduit", e["reduit"], "d*", e["premier_degre_non_reduction"],
              [(h["d"], h["dim_I"], h["dim_J"]) for h in e["fonction_de_Hilbert"]], f"{time.time()-t:.1f}s", flush=True)
def cat(e):
    if e["E_tangent"] > 0: return "défaut tangent (⇒ non réduit)"
    return "non réduit sans défaut tangent" if not e["reduit"] else "réduit"
tab = Counter((e["corpus"], e["type_PR43"], cat(e)) for e in res)
bil = dict(paires_singulieres=len(res), tableau={f"{a} | {b} | {c}": v for (a, b, c), v in sorted(tab.items())},
           reduites=sum(e["reduit"] for e in res), non_reduites=sum(not e["reduit"] for e in res),
           non_reduites_sans_defaut_tangent=sum((not e["reduit"]) and e["E_tangent"] == 0 for e in res),
           coherence_E_tangent_implique_non_reduit=all((not e["reduit"]) for e in res if e["E_tangent"] > 0))
print("BILAN", json.dumps(bil, ensure_ascii=False, indent=1))
Path("resultats_reduction.json").write_text(json.dumps(dict(bilan=bil, paires=res), ensure_ascii=False, indent=1))
