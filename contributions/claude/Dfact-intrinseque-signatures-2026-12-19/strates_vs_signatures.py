#!/usr/bin/env python3
"""Compare la partition des 109 fibres par strate (famille sporadique, ou rapport t=c/u de F1 à t<->1-t près, générique sinon)
à la partition par signature symétrique (dim Γ∩, dim Γ+, profil des supports minimaux de W_commun)."""
import json, itertools
from fractions import Fraction as Fr
from collections import defaultdict
from pathlib import Path
ICI = Path(__file__).resolve().parent
g = json.load(open(ICI / "resultats_graphes_transport_109.json")); c = json.load(open(ICI / "resultats_cycles_communs_109.json"))
fam = {tuple(x["A"]): x["famille"] for x in json.load(open(ICI / "resultats_109.json"))}
def strate(f):
    if not f.startswith("F1"): return f.split(" ×")[0]
    u, cc = map(int, f.split("=")[1].strip("()").split(",")); t = Fr(cc, u); return f"F1 t~{min(t, 1-t)}"
S = defaultdict(set); T = defaultdict(set)
for o, x in zip(g, c):
    s = (o["dim_Gamma_inter"][0], o["dim_Gamma_plus"][0], json.dumps(x["profil_supports_minimaux_aretes"], sort_keys=True)); st = strate(fam[tuple(x["A"])])
    S[s].add(st); T[st].add(s)
print("strates (ratio exact) :", len(T), "; signatures :", len(S))
print("signature -> une seule strate :", all(len(v) == 1 for v in S.values()), "; strate -> une seule signature :", all(len(v) == 1 for v in T.values()))
for st, v in sorted(T.items()): print(f"  {st:16s} -> {[(a, b) for a, b, _ in v]}")
# Variante : toutes les strates F1 de signature (6,16) regroupées en « générique » (rapports hors des 11 classes exceptionnelles)
T2 = defaultdict(set); S2 = defaultdict(set)
for st, v in T.items():
    key = "F1 générique" if st.startswith("F1") and {(a, b) for a, b, _ in v} == {(6, 16)} else st
    for s in v: T2[key].add(s); S2[s].add(key)
print("après regroupement : strates", len(T2), "; signatures", len(S2), "; bijection :", all(len(v) == 1 for v in T2.values()) and all(len(v) == 1 for v in S2.values()))
