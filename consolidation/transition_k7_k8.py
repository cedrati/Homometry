#!/usr/bin/env python3
"""Mission 3.2 — recherche d'un invariant expliquant la transition lisse (k ≤ 7) / singulier (k ≥ 8) dans les corpus bornés.
Invariants calculés par paire : k, N = C(k,2), |L|, nombre de coïncidences N − |L|, multiplicité maximale, nombre de classes de
multiplicité ≥ 3, c = dim W_commun, dim T, d_app ; puis, pour chaque invariant simple et chaque seuil, on teste s'il sépare
lisses et singulières (« singulier ⇔ invariant ≥ seuil ») et on rapporte le meilleur score et les contre-exemples.
Aucun énoncé universel n'est tiré : corpus bornés seulement."""
import json, itertools
from collections import Counter
from pathlib import Path
ICI = Path(__file__).resolve().parent
P = []
for n in ("k6", "k7", "k8", "k9", "k10"): P += json.load(open(ICI / "copies_pr43" / f"resultats_branches_{n}.json"))["paires"]
rows = []
for p in P:
    m = Counter(b - a for a, b in itertools.combinations(p["A"], 2)); N = p["k"] * (p["k"] - 1) // 2
    rows.append(dict(k=p["k"], singulier=not p["lisse"], N_moins_L=N - p["nb_longueurs"], mult_max=max(m.values()),
                     classes_m3=sum(v >= 3 for v in m.values()), c=p["c"], dim_T=p["dim_ker_Phi"], d_app=p["d_app"],
                     exces_naif=p["dim_ker_Phi"] - 2 - p["d_app"] if False else None,
                     rapport_coinc=round((N - p["nb_longueurs"]) / N, 3)))
inv = ["N_moins_L", "mult_max", "classes_m3", "c", "dim_T", "d_app"]
out = {}
for f in inv:
    best = None
    for s in sorted({r[f] for r in rows}):
        ok = sum((r[f] >= s) == r["singulier"] for r in rows)
        if best is None or ok > best[1]: best = (s, ok)
    s = best[0]; ce = [dict(k=r["k"], valeur=r[f], singulier=r["singulier"]) for r in rows if (r[f] >= s) != r["singulier"]]
    out[f] = dict(seuil=s, conformes=best[1], total=len(rows), contre_exemples=len(ce), exemples_contre=ce[:5])
    print(f"{f:12s} seuil ≥ {s} : {best[1]}/{len(rows)} conformes, {len(ce)} contre-exemples")
plages = {}
for k in (6, 7, 8, 9, 10):
    for f in inv:
        for sg in (False, True):
            v = [r[f] for r in rows if r["k"] == k and r["singulier"] == sg]
            if v: plages[f"k{k} {'sing' if sg else 'lisse'} {f}"] = [min(v), max(v)]
print(json.dumps({k: v for k, v in plages.items() if "N_moins_L" in k or "mult_max" in k}, ensure_ascii=False))
Path("resultats_transition_k7_k8.json").write_text(json.dumps(dict(separation=out, plages=plages), ensure_ascii=False, indent=1))
# Observation candidate : « multiplicité maximale ≤ 3 ⇒ lisse » et « singulier ⇒ multiplicité maximale ≥ 4 »
obs = dict(paires_mult_max_le_3=sum(r["mult_max"] <= 3 for r in rows), dont_lisses=sum(r["mult_max"] <= 3 and not r["singulier"] for r in rows),
           singulieres=sum(r["singulier"] for r in rows), singulieres_mult_max_ge_4=sum(r["singulier"] and r["mult_max"] >= 4 for r in rows),
           k7_mult_max=dict(Counter(r["mult_max"] for r in rows if r["k"] == 7)),
           lisses_mult_max_ge_4=sum((not r["singulier"]) and r["mult_max"] >= 4 for r in rows))
print("OBSERVATION", json.dumps(obs, ensure_ascii=False))
d = json.load(open(ICI / "resultats_transition_k7_k8.json")); d["observation_multiplicite"] = obs
Path("resultats_transition_k7_k8.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
