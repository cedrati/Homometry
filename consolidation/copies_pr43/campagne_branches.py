#!/usr/bin/env python3
"""Campagne : moteur des branches (branches.py) sur toutes les paires non triviales énumérées exhaustivement
(k = 6 : D ≤ 40 ; k = 7 : 109 fibres + 132 paires z7b 46–60 + 1035 paires z7b 6–112 ; k = 8 : D ≤ 24 ; k = 9 : D ≤ 22 ; k = 10 : D ≤ 20).
Contrôle de cohérence avec le test de lissité de la PR #42 (copies_pr42/resultats_lissite_*.json)."""
import json, sys, itertools, time
from collections import Counter, defaultdict
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "branches.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
def fibres(k, Dmax):
    def cl(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
    out = []
    for D in range(k - 1, Dmax + 1):
        g = defaultdict(set)
        for mid in itertools.combinations(range(1, D), k - 2):
            S = (0,) + mid + (D,); g[tuple(sorted(b - a for a, b in itertools.combinations(S, 2)))].add(cl(S))
        for v in g.values():
            if len(v) >= 2:
                for A, B in itertools.combinations(sorted(v), 2): out.append((list(A), list(B)))
    return out
def z7b():
    out = []
    for line in open(ICI / "deps" / "z7b_6_112.txt"):
        s = [sorted(map(int, t.split())) for t in line.strip().split(";") if t.strip()]
        out += [(A, B) for A, B in itertools.combinations(s, 2)]
    return out
nom = sys.argv[1]
paires = {"k6": lambda: fibres(6, 40), "k7": z7b, "k8": lambda: fibres(8, 24), "k9": lambda: fibres(9, 22), "k10": lambda: fibres(10, 20)}[nom]()
res = []; t0 = time.time()
for A, B in paires:
    r = analyse(A, B); res.append(r)
    if not r["lisse"]: print(json.dumps({x: r[x] for x in ("A", "B", "dim_ker_Phi", "max_dim_K", "nb_K_distincts", "nb_K_dim_max", "nb_branches", "dims_branches", "intersections_branches", "dim_K_plus", "exces_total", "exces_non_reduit", "exces_collision", "type")}, ensure_ascii=False), flush=True)
bil = dict(corpus=nom, paires=len(res), lisses=sum(r["lisse"] for r in res), types=dict(Counter(r["type"] for r in res)),
           exces=dict(Counter(f"total={r['exces_total']},non_reduit={r['exces_non_reduit']},collision={r['exces_collision']}" for r in res)),
           nb_branches=dict(Counter(r["nb_branches"] for r in res)), K_inter_egal_T3=sum(r["K_inter_egal_T3"] for r in res),
           duree_s=None)
ref = {"k8": "resultats_lissite_k8_D24.json", "k9": "resultats_lissite_k9_D22.json", "k10": "resultats_lissite_k10_D20.json"}.get(nom)
if ref:
    R = {(tuple(p["A"]), tuple(p["B"])): p["R"] for p in json.load(open(ICI / "copies_pr42" / ref))["paires"]}
    bil["concordance_lissite_PR42"] = sum(R[(tuple(r["A"]), tuple(r["B"]))] == r["lisse"] for r in res)
print("BILAN", json.dumps(bil, ensure_ascii=False), flush=True)
Path(f"resultats_branches_{nom}.json").write_text(json.dumps(dict(bilan=bil, paires=res), ensure_ascii=False, indent=1))
