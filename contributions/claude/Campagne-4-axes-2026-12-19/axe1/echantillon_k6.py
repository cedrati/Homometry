#!/usr/bin/env python3
"""Axe 1 — contrôle de la conclusion du Théorème 3′ sur 40 points admissibles aléatoires (graine fixée) de la famille
k = 6 : D_fact (choix f·R, moteur rationnel) = d_app ? et le choix spécialisé F_v = pi(F_U) réalise-t-il le maximum ?"""
import json, itertools, random, sys, math
sys.path.insert(0, "/home/claude/autocorr")
from autocorr_fibres import fibre
src = open("/home/claude/formal/noyau_theta.py").read().split('if __name__ == "__main__":')[0]; NT = {}; exec(src, NT)
d = json.load(open("univ_k6.json")); coords = d["coords"]
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
random.seed(20261219); vus = set(); out = []
while len(out) < 40:
    xi = [random.randint(-12, 12) for _ in range(4)]
    val = lambda e: sum(a*b for a, b in zip(e, xi))
    A = [val(c) for c in coords[:6]]; B = [val(c) for c in coords[6:]]
    if len(set(A)) < 6 or len(set(B)) < 6 or canon(A) == canon(B): continue
    key = tuple(sorted([canon(A), canon(B)])); g = 0
    for v in key[0] + key[1]: g = math.gcd(g, v)
    key = tuple(tuple(v//g for v in S) for S in key)
    if key in vus: continue
    vus.add(key)
    f = fibre(list(key[0])); f.update({"type": "k6", "nom": str(xi), "B_attendu": list(key[1])})
    o = NT["instance"](f); dmax = max(c["d_fact"] for c in o["choix"])
    out.append(dict(A=list(key[0]), B=list(key[1]), d_app=o["d_app"], D_fact=dmax, m=f["nb_paires_non_reciproques"], classes=len(f["classes"])))
    print(out[-1])
json.dump(out, open("sortie_echantillon_k6.json", "w"), indent=1)
print("égalité D_fact = d_app :", sum(1 for o in out if o["D_fact"] == o["d_app"]), "/", len(out))
