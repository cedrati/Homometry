#!/usr/bin/env python3
"""[Calc] Recherche de spécialisations où un facteur universel de F1 ÉCLATE en plusieurs facteurs non réciproques.
Factorisation universelle (Z[y,z]) : P(y,z) = T(y) · S(y,z), T = 1 - y^2 + y^3, S = (1+y)(1+y^2) + z(1+y+y^2).
Pour y = x^u, z = x^c (pgcd(u,c) = 1, configuration à 7 points distincts, non triviale), on factorise séparément
T(x^u) et S(x^u, x^c) sur Q (PARI factor) et on compte les facteurs irréductibles non réciproques de chacun.
Un éclatement (>= 2 facteurs non réciproques dans T(x^u) ou dans S(x^u,x^c)) donnerait m >= 3 paires dans H_A :
contre-exemple à C1, et cible pour C2' (choix F non couverts par f·R). Facteurs réciproques consignés (piste C5)."""
import sys, math, itertools, cypari2
from collections import Counter
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
U, C = int(sys.argv[1]), int(sys.argv[2])
def nonrec_count(pol):
    fa = pari.factor(pol); nr = 0; rec = []
    for i in range(int(pari.matsize(fa)[0])):
        f = fa[0][i]; e = int(fa[1][i])
        if pari.poldegree(f) == 0: continue
        if pari.polrecip(f) == f or pari.polrecip(f) == -f: rec.append((str(f), e))
        else: nr += e
    return nr, rec
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
stats = Counter(); recips = Counter(); eclat = []
Tcache = {}
for u in range(1, U+1):
    Tcache[u] = nonrec_count(pari(f"1 - x^{2*u} + x^{3*u}"))
    for c in range(-C, C+1):
        if math.gcd(u, abs(c)) != 1: continue
        A = [0, u, 3*u, 6*u, c, c+u, c+5*u]; B = [0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u]
        if len(set(A)) < 7 or len(set(B)) < 7 or canon(A) == canon(B): continue
        if c < 0 and (u - c) <= C: continue        # symétrie sigma1 : (u,c) ~ (u,u-c), on garde un représentant
        m = min(A)
        y = f"x^{u}"; zexp = c - 0
        # S(x^u, x^c) avec c éventuellement négatif : on multiplie par x^{-min} pour rester polynomial
        sh = -min(0, c)
        S = pari(f"(1+x^{u})*(1+x^{2*u})*x^{sh} + x^{c+sh}*(1+x^{u}+x^{2*u})")
        nT, rT = Tcache[u]; nS, rS = nonrec_count(S)
        stats[(nT, nS)] += 1
        for f, e in rT + rS: recips[f] += 1
        if nT >= 2 or nS >= 2: eclat.append((u, c, nT, nS, rT, rS))
print(f"u <= {U}, |c| <= {C} : instances = {sum(stats.values())}")
print("répartition (non réc. dans T(x^u), non réc. dans S(x^u,x^c)) :", dict(stats))
print("ÉCLATEMENTS :", len(eclat))
for e in eclat[:50]: print("   ", e)
print("facteurs réciproques rencontrés (nombre d'instances) :", recips.most_common(15))
