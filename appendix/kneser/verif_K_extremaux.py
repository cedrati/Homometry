#!/usr/bin/env python3
"""Contrôles ponctuels de l'inégalité candidate K : |D(U)| ≥ |U| − m(U) + 2 (Claude, 17/12/2026).
(a) Ensemble de Lovász–Schrijver/Rédei U = {(x, x^((p+1)/2))} sur F_p : valeur de |D|, m, et marge.
(b) Parallélogramme de AG(2,4) (caractéristique 2) : diagonales parallèles, contre-exemple attendu."""
def dirs_and_m(U, q, add, sub, mul, inv):
    D = set(); m = 0
    slopes = list(range(q)) + ['v']
    for d in slopes:
        cnt = {}
        for (a, b) in U:
            key = a if d == 'v' else sub(b, mul(d, a))
            cnt[key] = cnt.get(key, 0) + 1
        mx = max(cnt.values())
        if mx >= 2: D.add(d)
        m = max(m, mx)
    return len(D), m
for p in (7, 11, 13, 17, 19):
    U = [(x, pow(x, (p+1)//2, p)) for x in range(p)]
    D, m = dirs_and_m(U, p, lambda a,b:(a+b)%p, lambda a,b:(a-b)%p, lambda a,b:(a*b)%p, None)
    print(f"(a) p={p} : |U|={p} |D|={D} (attendu (p+3)/2={(p+3)//2}) m={m} ; |U|−m+2={p-m+2} ; marge={D-(p-m+2)}")
# GF(4) = {0,1,2,3} avec 2 = ω, 3 = ω+1 = ω² ; addition = XOR
MUL4 = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
U = [(0,0),(1,0),(0,1),(1,1)]
D, m = dirs_and_m(U, 4, lambda a,b:a^b, lambda a,b:a^b, lambda a,b:MUL4[a][b], None)
print(f"(b) AG(2,4), parallélogramme {U} : |D|={D} m={m} ; |U|−m+2={4-m+2} → {'VIOLATION' if D < 4-m+2 else 'ok'}")
