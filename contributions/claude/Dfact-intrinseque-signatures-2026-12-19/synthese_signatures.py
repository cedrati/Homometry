#!/usr/bin/env python3
"""Distribution de (dim Γ∩, dim Γ+) et signatures complètes (avec profil des supports minimaux de W_commun) par famille."""
import json
from collections import Counter, defaultdict
from pathlib import Path
ICI = Path(__file__).resolve().parent
g = json.load(open(ICI / "resultats_graphes_transport_109.json")); c = json.load(open(ICI / "resultats_cycles_communs_109.json"))
fam = {tuple(x["A"]): x["famille"] for x in json.load(open(ICI / "resultats_109.json"))}
print("(dim Γ∩, dim Γ+) :", dict(sorted(Counter((o["dim_Gamma_inter"][0], o["dim_Gamma_plus"][0]) for o in g).items())))
sig = defaultdict(set)
for o, x in zip(g, c):
    s = (o["dim_Gamma_inter"][0], o["dim_Gamma_plus"][0], json.dumps(x["profil_supports_minimaux_aretes"], sort_keys=True))
    f = fam[tuple(x["A"])]; sig[s].add(f.split(" ×")[0] if "spora" in f else "F1")
print("signatures complètes distinctes :", len(sig))
for s, f in sorted(sig.items()): print(s[:2], sorted(f), s[2])
