#!/usr/bin/env python3
"""Recherche de relations entre invariants combinatoires des signatures et géométrie locale (excès, branches).
Chaque relation candidate est testée sur toutes les paires ; on rapporte le nombre de cas conformes et un contre-exemple."""
import json
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
P = []
for n in ("k6", "k7", "k8", "k9", "k10"): P += json.load(open(ICI / f"resultats_branches_{n}.json"))["paires"]
S = [p for p in P if not p["lisse"]]
def test(nom, f, dom):
    ok = [p for p in dom if f(p)]; ko = [p for p in dom if not f(p)]
    ce = None if not ko else {x: ko[0][x] for x in ("A", "B", "exces_total", "exces_non_reduit", "exces_collision", "nb_branches", "borne_inf_max_classes", "borne_sup_somme_classes", "somme_classes_dim_inter_D", "produit_nb_D_minimaux")}
    print(f"{nom:78s} {len(ok):4d}/{len(dom):4d}" + ("" if not ko else f"   contre-exemple : {json.dumps(ce)}"))
    return dict(relation=nom, conformes=len(ok), domaine=len(dom), contre_exemple=ce)
R = []
print(f"paires : {len(P)} ; singulières : {len(S)}")
R.append(test("[D attendu] max_ℓ min dim D_ℓ ≤ excès ≤ Σ_ℓ min dim D_ℓ", lambda p: p["borne_inf_max_classes"] <= p["exces_total"] <= p["borne_sup_somme_classes"], P))
R.append(test("excès = Σ_ℓ min dim D_ℓ (additivité)", lambda p: p["exces_total"] == p["borne_sup_somme_classes"], S))
R.append(test("excès = max_ℓ min dim D_ℓ", lambda p: p["exces_total"] == p["borne_inf_max_classes"], S))
R.append(test("excès = nombre de classes fautives", lambda p: p["exces_total"] == len(p["classes_fautives"]), S))
R.append(test("excès non réduit = dim Σ_ℓ (∩_{σ_ℓ} D_{σ_ℓ})", lambda p: p["exces_non_reduit"] == p["somme_classes_dim_inter_D"], P))
R.append(test("nb branches = Π_ℓ nb de D_ℓ minimaux", lambda p: p["nb_branches"] == p["produit_nb_D_minimaux"], S))
R.append(test("nb branches ≥ 2  ⇔  excès de collision > 0", lambda p: (p["nb_branches"] >= 2) == (p["exces_collision"] > 0), P))
R.append(test("toutes les branches ont la même dimension", lambda p: len(set(p["dims_branches"])) == 1, P))
R.append(test("somme des branches = K_+ (Σ de tous les K_σ)", lambda p: p["dim_somme_branches"] == p["dim_K_plus"], P))
R.append(test("excès de collision = dim K_+ − dim max ≤ nb branches − 1", lambda p: p["exces_collision"] <= p["nb_branches"] - 1, P))
R.append(test("K_∩ ⊇ translations+dilatation (T3) et dim K_∩ = 3 sur les singuliers", lambda p: p["K_inter_egal_T3"], S))
R.append(test("deux branches : intersection de codimension 1 dans chacune", lambda p: all(k.split("->")[1] == str(int(k.split(",")[0]) - 1) for k in p["intersections_branches"]) , [p for p in S if p["nb_branches"] == 2]))
typ = Counter((p["k"], p["type"]) for p in P)
print("types par k :", {f"{k}:{t}": v for (k, t), v in sorted(typ.items())})
Path("resultats_classification.json").write_text(json.dumps(dict(relations=R, types_par_k={f"{k}:{t}": v for (k, t), v in sorted(typ.items())}), ensure_ascii=False, indent=1))
