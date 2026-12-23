#!/usr/bin/env python3
"""Test complémentaire : (A,B) et (A, max(B)-B) sont deux représentants du même couple non orienté (même Δ).
W_commun (forme intrinsèque) doit coïncider ; W_somme n'a aucune raison de coïncider."""
import json
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "cycles_communs.py").read_text().split('if __name__ == "__main__":')[0])
r = json.load(open(ICI / "resultats_cycles_communs_109.json")); out = []
for x in r:
    A, B = x["A"], x["B"]; Br = sorted(max(B) - b for b in B)
    dc, ds = direct(A, Br)
    out.append(dict(indice1=x["indice1"], dim_commun=(x["dim_commun_direct"], dc), dim_somme=(x["dim_somme"], ds)))
    print(x["indice1"], "W_commun (B, B réfléchi) :", x["dim_commun_direct"], dc, " W_somme :", x["dim_somme"], ds, flush=True)
Path("resultats_reflexion_partielle_109.json").write_text(json.dumps(out, indent=1))
print("W_commun invariant :", sum(a == b for a, b in (o["dim_commun"] for o in out)), "/", len(out))
print("W_somme invariant  :", sum(a == b for a, b in (o["dim_somme"] for o in out)), "/", len(out))
