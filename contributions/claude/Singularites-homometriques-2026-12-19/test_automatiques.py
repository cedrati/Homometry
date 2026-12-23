#!/usr/bin/env python3
"""Tests automatiques (code de sortie 1 si un test échoue).
T1 énumération C exhaustive (enum_*.json) = moteur des branches (histogramme des dimensions, nb de K distincts, effectifs).
T2 audit sympy k = 8 : |L|, c, rang Φ, dim ker Φ, rangs M_σ, dim K_σ, intersection = <1_A,1_B,(A,B)>, somme = ker Φ.
T3 audit sympy des trois types k = 9.
T4 campagne : concordance avec le test de lissité de la PR #42, encadrement de l'excès, (≥ 2 branches ⇔ excès de collision > 0),
   k = 6 et k = 7 tous lisses, effectifs des types."""
import json, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "branches.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
echecs = []
def verifie(nom, cond):
    print(("OK      " if cond else "ÉCHEC   ") + nom)
    if not cond: echecs.append(nom)
CAS = {"enum_k8_a.json": ([0,1,3,4,7,8,9,13], [0,1,5,6,7,9,10,13]), "enum_k8_b.json": ([0,1,3,4,7,9,10,14], [0,1,5,7,8,10,11,14]),
       "enum_k9_collision.json": ([0,1,3,6,7,8,14,16,20], [0,1,7,9,13,14,15,17,20]),
       "enum_k9_degenerescence.json": ([0,1,3,4,7,15,16,18,21], [0,1,3,6,14,15,17,18,21]),
       "enum_k9_mixte.json": ([0,1,3,4,7,11,12,14,17], [0,1,3,6,10,11,13,14,17])}
for f, (A, B) in CAS.items():
    if not (ICI / f).exists() or (ICI / f).stat().st_size == 0: verifie(f"T1 {f} présent", False); continue
    e = json.load(open(ICI / f)); r = analyse(A, B, True); n2 = 2*len(A)
    hist_C = {str(n2 - int(rg)): v for rg, v in e["hist_rang_p1"].items()}
    verifie(f"T1 {f} : histogramme des dim K_σ (p1 = p2 = Q)", hist_C == r["hist_dim_K"] and e["hist_rang_p1"] == e["hist_rang_p2"] and e["appariements"] == r["nb_appariements"])
    verifie(f"T1 {f} : nombre de K_σ distincts", e["K_distincts_p1"] == r["nb_K_distincts"])
    eff_C = sorted(e["effectifs_par_rang"][str(n2 - r["max_dim_K"])]); verifie(f"T1 {f} : effectifs des K_σ de dimension maximale", eff_C == sorted(r["effectifs_branches"]) or eff_C == sorted(c for c in r["effectifs_branches"]))
a = json.load(open(ICI / "resultats_audit_k8_sympy.json"))
for x in a:
    verifie(f"T2 k=8 {x['A']} : rang Φ = 11, dim ker Φ = 5", x["rang_Phi"] == 11 and x["dim_ker_Phi"] == 5)
    verifie(f"T2 k=8 {x['A']} : rangs M_σ = 12, dim K_σ = 4", x["rangs_M_sigma"] == [12, 12] and x["dims_K_sigma"] == [4, 4])
    verifie(f"T2 k=8 {x['A']} : K1∩K2 = <1_A,1_B,(A,B)>, K1+K2 = ker Φ", x["intersection_egale_T3"] and x["somme_egale_ker_Phi"])
verifie("T2 premier cas : |L| = 12, c = 1", a[0]["nb_longueurs"] == 12 and a[0]["c"] == 1)
s = json.load(open(ICI / "resultats_audit_exemples_sympy.json"))
verifie("T3 collision pure : branches 4,4, ∩ = 3, somme = 5 = dim ker Φ", s["collision pure"]["dims_branches"] == [4, 4] and s["collision pure"]["dims_intersections"] == [3] and s["collision pure"]["dim_somme_branches"] == s["collision pure"]["dim_ker_Phi"] == 5)
verifie("T3 dégénérescence pure : une branche de dim 4 < dim ker Φ = 5, obstruction d'ordre 2 non nulle", s["dégénérescence pure"]["dims_branches"] == [4] and s["dégénérescence pure"]["dim_ker_Phi"] == 5 and len(s["dégénérescence pure"]["obstructions_ordre_2_non_nulles"]) > 0)
verifie("T3 mixte : somme des branches 5 < dim ker Φ = 6", s["mixte"]["dim_somme_branches"] == 5 and s["mixte"]["dim_ker_Phi"] == 6)
tout = []
for n in ("k6", "k7", "k8", "k9", "k10"):
    d = json.load(open(ICI / f"resultats_branches_{n}.json")); tout += d["paires"]
    if "concordance_lissite_PR42" in d["bilan"]: verifie(f"T4 {n} : concordance avec la PR #42", d["bilan"]["concordance_lissite_PR42"] == d["bilan"]["paires"])
    if n in ("k6", "k7"): verifie(f"T4 {n} : toutes lisses", d["bilan"]["lisses"] == d["bilan"]["paires"])
verifie("T4 encadrement max_ℓ ≤ excès ≤ Σ_ℓ", all(p["borne_inf_max_classes"] <= p["exces_total"] <= p["borne_sup_somme_classes"] for p in tout))
verifie("T4 (≥ 2 branches) ⇔ excès de collision > 0", all((p["nb_branches"] >= 2) == (p["exces_collision"] > 0) for p in tout))
verifie("T4 excès = excès non réduit + excès de collision", all(p["exces_total"] == p["exces_non_reduit"] + p["exces_collision"] for p in tout))
print("échecs :", len(echecs)); sys.exit(1 if echecs else 0)
