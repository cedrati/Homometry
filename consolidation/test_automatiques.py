#!/usr/bin/env python3
"""Tests automatiques de la consolidation (code 1 si échec)."""
import json, gzip, sys
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
E_ = []
def t(n, c):
    print(("OK      " if c else "ÉCHEC   ") + n)
    if not c: E_.append(n)
S = json.load(open(ICI / "resultats_singular.json")); cas = [d for d in S["cas"] if not d.get("delai_depasse") and not d.get("exclu_par_defaut")] + [S["cas_long"]]
t("Singular : 90 cas décidés (89 + cas long)", len(cas) == 90)
t("Singular : I = I_≤2 (90/90)", all(d["egal_I_I2"] == 1 for d in cas))
t("Singular : rad I = J (nos générateurs) (90/90)", all(d["egal_rad_Jn"] == 1 for d in cas))
t("Singular : premiers minimaux = nos branches (90/90)", all(d["nb_premiers_minimaux"] == d["nb_branches_nous"] == d["correspondances_premiers_branches"] for d in cas))
R = {f"{e['corpus']}_{'_'.join(map(str, e['A']))}": e for e in json.load(open(ICI / "copies_pr44" / "resultats_reduction.json"))["paires"]}
t("Singular : verdict de réduction = critère de la PR #44 (90/90)", all(d["I_radical"] == int(R[d["cas"]]["reduit"]) for d in cas))
t("Singular : dim de Krull = max dim K_σ (90/90)", all(d["dim_krull"] == max(R[d["cas"]]["dims_branches"]) for d in cas))
t("immergés : GTZ = SY sur les 89 cas où SY a été exécuté", all(d["nb_premiers_immerges"] == d["nb_premiers_immerges_SY"] for d in cas if "nb_premiers_immerges_SY" in d))
t("immergés : aucun dans les cas réduits", all(d["nb_premiers_immerges"] == 0 for d in cas if d["I_radical"] == 1))
T3 = json.load(open(ICI / "resultats_immerges_T3.json"))
t("immergés : 25 cas, tous égaux à I(T3)", sum(d["nb_premiers_immerges"] for d in cas) == 25 == sum(x["immerges_egaux_T3"] for x in T3) == sum(x["immerges"] for x in T3))
N = json.load(open(ICI / "resultats_nilpotence.json"))
t("nilpotence : Sym²(J1) → S2/I2 de rang 0 pour dim J1 > 1", all(x["rang_Sym2_vers_S2_mod_I2"] == 0 for x in N["cas"] if x["dim_J1"] > 1))
t("nilpotence : indice Singular = exposant maximal (cas décidés)", all(x["exposant_max_J1"] == {d["cas"]: d for d in cas}[x["cas"]]["indice_nilradical"] for x in N["cas"]))
t("nilpotence : indices 2 (45) et 3 (1)", Counter(d["indice_nilradical"] for d in cas if d["I_radical"] == 0) == Counter({2: 45, 3: 1}))
C = json.load(gzip.open(ICI / "certificats_quadratiques.json.gz", "rt", encoding="utf-8"))["cas"]
t("certificats : 90 cas, 754 générateurs", len(C) == 90 and sum(len(c["certificats"]) for c in C) == 754)
t("vérificateur autonome : 754 vérifiés, 0 échec", "certificats vérifiés : 754 ; échecs : 0" in open(ICI / "sortie_verifier_certificats.txt").read())
M = json.load(open(ICI / "resultats_mecanisme_quadratique.json"))["bilan"]
t("mécanisme : récurrence de Newton vérifiée ; Lemme N couvre 44/90", M["recurrence_Newton_ok"] and M["cas_expliques_par_lemme_N"] == 44)
B = json.load(open(ICI / "resultats_bijection_murs.json"))
t("murs : 35 = 35, bijection explicite, lemme des formes", B["egalite_des_ensembles"] and len(B["bijection"]) == 35 and B["lemme_formes_B_egales_formes_A_au_signe_pres"])
O = json.load(open(ICI / "resultats_transition_k7_k8.json"))["observation_multiplicite"]
t("transition : mult ≤ 3 ⇒ lisse (1174/1174), singulier ⇒ mult ≥ 4 (90/90)", O["paires_mult_max_le_3"] == O["dont_lisses"] == 1174 and O["singulieres_mult_max_ge_4"] == O["singulieres"] == 90)
J = json.load(open(ICI / "resultats_jouet_1_1_2.json"))
t("jouet Théorème R : d = (1,1,2) égalité locale", J[0]["sortie"] == "egal=1")
print("échecs :", len(E_)); sys.exit(1 if E_ else 0)
