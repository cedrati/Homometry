#!/usr/bin/env python3
"""Audit de la Proposition L : sur les 1035 paires de diamètre <= 112 (liste z7b) et sur des 0/1-polynômes aléatoires
réductibles, on construit h (facteur irréductible non réciproque de N avec N/h non réciproque) puis w = f·h#/h, et on
vérifie : w ∈ Z[x], coefficients 0/1, exactement k termes, homométrique à supp f, non trivial. Moteur : PARI."""
# v2 (verrouillage) : chemins relatifs (dossier deps/), aucune dépendance à l'environnement de travail.
from pathlib import Path as _P
DEPS = _P(__file__).resolve().parent / 'deps'

import cypari2, sys, random, itertools
pari = cypari2.Pari()
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
def recip(g): r = pari.polrecip(g); return r == g or r == -g
def proposition_L(S):
    f = pari(" + ".join(f"x^{s}" for s in S)); k = len(S)
    fa = pari.factor(f); facs = []
    for i in range(int(pari.matsize(fa)[0])):
        g = fa[0][i]; e = int(fa[1][i])
        if pari.poldegree(g) > 0 and not recip(g): facs += [g]*e
    if len(facs) < 2: return "N irréductible ou 1"
    N = pari(1)
    for g in facs: N *= g
    for h in facs:
        if not recip(N / h):
            w = f * pari.polrecip(h) / h
            if str(pari.type(w)) != "t_POL": return "ERREUR w non polynomial"
            co = [int(c) for c in pari.Vec(w)]
            if any(c not in (0, 1) for c in co): return "ERREUR coefficients"
            W = [i for i, c in enumerate(reversed(co)) if c == 1]
            if len(W) != k: return "ERREUR nombre de termes"
            dA = sorted(abs(a - b) for a, b in itertools.combinations(S, 2)); dW = sorted(abs(a - b) for a, b in itertools.combinations(W, 2))
            if dA != dW: return "ERREUR homométrie"
            if canon(W) == canon(S): return "ERREUR trivial"
            return "OK"
    return "ERREUR pas de h"
from collections import Counter
st = Counter(); n = 0
for line in open(sys.argv[1] if len(sys.argv) > 1 else DEPS / 'z7b_6_112.txt'):
    for s in line.strip().split(";"):
        if s.strip(): st[proposition_L(list(map(int, s.split())))] += 1; n += 1
print("ensembles de la liste z7b (chacun appartient à une paire non triviale) :", n, dict(st))
random.seed(7); st2 = Counter(); tested = 0
while tested < 3000:
    S = sorted(random.sample(range(0, 30), 7))
    if S[0] != 0: continue
    tested += 1; st2[proposition_L(S)] += 1
print("7-ensembles aléatoires de [0,29] :", dict(st2))
