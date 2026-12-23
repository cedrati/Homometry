#!/usr/bin/env python3
"""Les cinq sporadiques S1–S5 (forme de base, non dilatée) : calcul exact complet (y compris D_fact).
Les quantités combinatoires (|L|, c, ker Φ, K_σ) sont invariantes par dilatation [D] : ce calcul couvre toutes les dilatations."""
import json
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "dualite.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
S = {"S1": ([0,4,5,8,10,15,17], [0,2,4,7,11,12,17]), "S2": ([0,1,7,9,11,12,15], [0,1,3,4,9,11,15]), "S3": ([0,3,5,7,10,11,12], [0,2,4,5,7,11,12]),
     "S4": ([0,2,7,8,9,12,15], [0,5,6,8,12,13,15]), "S5": ([0,3,4,6,11,15,16], [0,1,4,5,11,13,16])}
out = {}
for nom, (A, B) in S.items():
    r = etudier(A, B); D = max(ch["d_fact"] for ch in r["choix"])
    r.update(D_fact=D, formule=(D == 12 - r["nb_longueurs"] + r["dim_W_commun"]), V_max_egal_ker_Phi=any(ch["codim_V_dans_ker_Phi"] == 0 for ch in r["choix"]),
             K_max_unique_egal_ker_Phi=(r["nb_sous_espaces_K_max_distincts"] == 1 and r["dim_K_max"] == r["dim_ker_Phi"]))
    out[nom] = r
    print(nom, "|L|", r["nb_longueurs"], "c", r["dim_W_commun"], "kerΦ", r["dim_ker_Phi"], "Kmax", r["dim_K_max"], "K∩", r["dim_K_inter"], "σ", r["nb_appariements"],
          "D_fact", D, "formule", r["formule"], "Kmax=kerΦ", r["K_max_unique_egal_ker_Phi"], "V=kerΦ", r["V_max_egal_ker_Phi"])
Path("resultats_sporadiques_base.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str))
