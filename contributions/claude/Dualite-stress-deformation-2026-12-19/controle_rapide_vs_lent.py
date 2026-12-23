#!/usr/bin/env python3
"""Contrôle croisé : test rapide (lissite_rapide.py) contre test par énumération (contre_exemples_k.py / dualite.py)."""
import json
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "lissite_rapide.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
tot = acc = 0
for f in ["resultats_contre_exemples_k6_D28.json", "resultats_contre_exemples_k8_D20.json"]:
    for r in json.load(open(ICI / f))["paires"]:
        if r["ignore"]: continue
        q = lisse(r["A"], r["B"]); tot += 1; acc += (q["R"] == r["R"] and q["d_app_si_R"] == r["d_app"])
for f in ["resultats_dualite_109.json", "resultats_dualite_z7b_46_60.json"]:
    for r in json.load(open(ICI / f)):
        q = lisse(r["A"], r["B"]); R = (r["nb_sous_espaces_K_max_distincts"] == 1 and r["dim_K_max"] == r["dim_ker_Phi"])
        tot += 1; acc += (q["R"] == R and q["d_app_si_R"] == r["dim_K_max"] - 2)
print(f"concordance rapide/lent : {acc} / {tot}")
