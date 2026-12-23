#!/usr/bin/env python3
"""Tests automatiques (code 1 si échec)."""
import json, sys, itertools
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
E_ = []
def t(nom, c):
    print(("OK      " if c else "ÉCHEC   ") + nom)
    if not c: E_.append(nom)
R = json.load(open(ICI / "resultats_reduction.json")); RA = json.load(open(ICI / "resultats_radical.json")); O = json.load(open(ICI / "resultats_ordres_superieurs.json"))
ref = []
for n in ("k6", "k7", "k8", "k9", "k10"): ref += json.load(open(ICI / "copies_pr43" / f"resultats_branches_{n}.json"))["paires"]
sing = [p for p in ref if not p["lisse"]]
t("90 paires singulières dans les corpus bornés de la PR #43", len(sing) == 90 == len(R["paires"]) == len(RA["paires"]) == len(O["paires"]))
t("A.1 nombre de branches des singuliers : 1:35, 2:49, 3:5, 4:1", dict(Counter(p["nb_branches"] for p in sing)) == {1: 35, 2: 49, 3: 5, 4: 1})
t("triptyque : E_total = E_collision + E_tangent (1776 paires)", all(p["exces_total"] == p["exces_collision"] + p["exces_non_reduit"] for p in ref))
t("E_collision > 0 ⇔ ≥ 2 branches (1776 paires)", all((p["exces_collision"] > 0) == (p["nb_branches"] >= 2) for p in ref))
t("E_tangent > 0 ⇒ non réduit (critère de réduction)", all(not e["reduit"] for e in R["paires"] if e["E_tangent"] > 0))
t("critère de réduction (fonction de Hilbert) = test des puissances (s = 1)", all(a["reduit"] == b["reduit_par_s"] for a, b in zip(R["paires"], RA["paires"])))
t("collisions pures : toutes réduites (44)", sum(e["reduit"] for e in R["paires"] if e["type_PR43"] == "collision pure") == 44)
t("aucun point non réduit sans défaut tangent dans le corpus", R["bilan"]["non_reduites_sans_defaut_tangent"] == 0)
t("I_d ⊆ J_d contrôlé (assertion du moteur) et dim I_d ≤ dim J_d", all(h["dim_I"] <= h["dim_J"] for e in R["paires"] for h in e["fonction_de_Hilbert"]))
t("quadriques suffisantes ensemblistement : 90/90 certificats", RA["bilan"]["quadriques"] == {"oui [certificat]": 90})
t("I = I_≤2 (schéma défini par les quadriques) : 90/90", O["bilan"]["I_egal_I2"] == 90)
t("nilpotence du défaut tangent : [2] × 45, [3] × 1, sans défaut × 44", RA["bilan"]["nilpotence"] == {"[]": 44, "[2]": 45, "[3]": 1})
t("cohérence : nilpotence ≥ 2 ⇔ E_tangent > 0", all(bool(b["nilpotence_defaut_tangent"]) == (a["E_tangent"] > 0) for a, b in zip(R["paires"], RA["paires"])))
t("exemple abstrait (x²y, xy²) vérifié", "≠ 0" in open(ICI / "sortie_exemple_abstrait.txt").read())
print("échecs :", len(E_)); sys.exit(1 if E_ else 0)
