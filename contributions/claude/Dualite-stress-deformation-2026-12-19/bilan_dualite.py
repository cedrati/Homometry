#!/usr/bin/env python3
"""Bilan des sorties de dualite.py : relations candidates, comptées paire par paire et choix par choix."""
import json, sys
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
fam = {tuple(x["A"]): x["famille"] for x in json.load(open(ICI / "resultats_109.json"))}
for nom in ("109", "z7b_46_60"):
    R = json.load(open(ICI / f"resultats_dualite_{nom}.json")); n = len(R); ch = [c for r in R for c in r["choix"]]
    D = [max(c["d_fact"] for c in r["choix"]) for r in R]
    print(f"== {nom} : {n} paires, {len(ch)} choix admissibles")
    print("  Maxwell agrégé dim kerΦ - c = 14 - |L| :", sum(r["maxwell_collapse"] for r in R), "/", n)
    print("  tous les K_σ égaux (un seul sous-espace)  :", sum(r["nb_sous_espaces_K_max_distincts"] == 1 and len(r["hist_dim_K_sigma"]) == 1 for r in R), "/", n)
    print("  K_∩ = K_σ = Σ K_σ = ker Φ                  :", sum(r["dim_K_inter"] == r["dim_K_somme"] == r["dim_ker_Phi"] and r["K_somme_egal_ker_Phi"] for r in R), "/", n)
    print("  tout K_σ ⊂ ker Φ                           :", sum(r["tout_K_sigma_dans_ker_Phi"] for r in R), "/", n)
    print("  V_F ⊂ ker Φ (tous choix)                   :", sum(c["V_dans_ker_Phi"] for c in ch), "/", len(ch))
    print("  V_F = ker Φ (choix maximaux)               :", sum(c["codim_V_dans_ker_Phi"] == 0 for c in ch), "/", len(ch), "; codim :", dict(Counter(c["codim_V_dans_ker_Phi"] for c in ch)))
    print("  max_F V_F = ker Φ (au moins un choix)      :", sum(any(c["codim_V_dans_ker_Phi"] == 0 for c in r["choix"]) for r in R), "/", n)
    print("  Σ_F V_F = Σ_σ K_σ                          :", sum(r["somme_V_egal_K_somme"] for r in R), "/", n)
    print("  D_fact = 12 - |L| + c                      :", sum(d == 12 - r["nb_longueurs"] + r["dim_W_commun"] for d, r in zip(D, R)), "/", n)
    print("  (|L|, c, D_fact) :", dict(sorted(Counter((r["nb_longueurs"], r["dim_W_commun"], d) for d, r in zip(D, R)).items())))
    if nom == "109":
        print("  sporadiques :", sorted({(fam[tuple(r["A"])].split(" ×")[0], r["nb_longueurs"], r["dim_W_commun"], d) for d, r in zip(D, R) if "spora" in fam[tuple(r["A"])]}))
