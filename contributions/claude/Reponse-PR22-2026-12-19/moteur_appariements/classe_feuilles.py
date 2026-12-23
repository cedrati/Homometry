#!/usr/bin/env python3
"""Classe les PAIRE (feuilles rigides) du moteur : membres (spécialisations) d'une famille ADMISSIBLE, ou formes
rigides isolées. Méthode exacte : on énumère les membres entiers des réseaux admissibles (paramètres |t| <= T),
en ensembles canoniques (à translation, réflexion simultanée et échange A<->B près), et on compare."""
import sys, re, itertools
from fractions import Fraction as Fr
from math import gcd
sys.argv_saved = sys.argv
import importlib.util
spec = importlib.util.spec_from_file_location("pf", "post_familles.py")
src = open("post_familles.py").read().split("K = int(sys.argv[2])")[0]
ns = {}; exec(src, ns)
fichier, K, T = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
def canon_set(S):
    return min(tuple(sorted(s*x - min(s*y for y in S) for x in S)) for s in (1, -1))
def canon_pair(a, b):
    def nm(S, s): m = min(s*x for x in S); return tuple(sorted(s*x - m for x in S))
    g = 0
    for v in list(a) + list(b): g = gcd(g, v)
    opts = []
    for s in (1, -1):
        A, B = nm([x//g for x in a], s), nm([x//g for x in b], s)
        opts.append(tuple(sorted([A, B])))
    return min(opts)
fams = []; seen = set(); pairs = set()
for line in open(fichier):
    if line.startswith("PAIRE"):
        x = list(map(int, line.split()[1:K+1] + line.split()[K+2:2*K+2])); pairs.add(canon_pair(x[:K], x[K:]))
    if not line.startswith("FAMILLE"): continue
    vecs = [list(map(int, m.split(","))) for m in re.findall(r"\[([-\d,]+)\]", line)]
    key = ns['rref'](vecs)
    if key in seen: continue
    seen.add(key)
    if ns['analyse'](K, vecs)[0] == "ADMISSIBLE": fams.append(vecs)
membres = set()
for vecs in fams:
    P = [[v[i]-v[0] for i in range(K)] + [v[K+i]-v[K] for i in range(K)] for v in vecs]
    P = [r for r in ns['rref'](P) if any(r)]
    for t in itertools.product(range(-T, T+1), repeat=len(P)):
        x = [sum(ti*r[j] for ti, r in zip(t, P)) for j in range(2*K)]
        if any(v.denominator != 1 for v in x): continue
        x = [int(v) for v in x]; a, b = x[:K], x[K:]
        if len(set(a)) < K or len(set(b)) < K: continue
        if canon_set(a) == canon_set(b): continue
        membres.add(canon_pair(a, b))
print(f"k={K} : familles admissibles = {len(fams)} ; membres générés (|t|<={T}) = {len(membres)} ; feuilles distinctes = {len(pairs)}")
iso = sorted(p for p in pairs if p not in membres)
print("feuilles hors familles (rigides isolées) :", len(iso))
for p in iso: print("  ", p)
