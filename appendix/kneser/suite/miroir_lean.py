#!/usr/bin/env python3
"""[Calc] Miroir LITTÉRAL des définitions de Enonces_Tstar_K.lean (dir, D, proj, N, Aligne, couples, maxCol)
sur ZMod p (énoncé K' : avec |U| ≤ p+1), pour tester la fidélité des énoncés T, T*, K avant compilation (Claude, 17/12/2026).
Un échec signalerait une définition mal traduite (ou un énoncé faux)."""
import itertools, sys
p, nmax = int(sys.argv[1]), int(sys.argv[2])
inv = {x: pow(x, p-2, p) for x in range(1, p)}
def dir_(P, Q): return None if P[0] == Q[0] else ((Q[1]-P[1]) * inv[(Q[0]-P[0]) % p]) % p
def D(U): return {dir_(P, Q) for P in U for Q in U if P != Q}
def proj(d, P): return P[0] if d is None else (P[1] - d*P[0]) % p
def N(U, d): return len({proj(d, P) for P in U})
dirs = [None] + list(range(p))
def aligne(U): return any(len({proj(d, P) for P in U}) <= 1 for d in dirs)
def couples(U, d): return sum(1 for P in U for Q in U if P != Q and dir_(P, Q) == d)
def maxCol(U): return max([sum(1 for P in U if proj(d, P) == c) for d in dirs for c in range(p)] + [0])
pts = [(a, b) for a in range(p) for b in range(p)]
viol = {'T*': 0, 'T': 0, 'K (tout |U|)': 0, "K' (|U| ≤ p+1)": 0}; cnt = 0
for n in range(1, nmax+1):
    for U in itertools.combinations(pts, n):
        if U[0] != (0, 0): continue
        cnt += 1; DU = D(U)
        if not aligne(U):
            for y in DU:
                if N(U, y) + 1 > len(DU): viol['T*'] += 1
            if p != 2 and len(U) + 2 > len(DU) + maxCol(U):
                viol['K (tout |U|)'] += 1
                if len(U) <= p + 1: viol["K' (|U| ≤ p+1)"] += 1
        if len(U) >= 3:
            for y in dirs:
                if couples(U, y) == 2 and len(U) > len(DU): viol['T'] += 1
print(f"p={p} |U|≤{nmax} (0,0)∈U : {cnt} ensembles ; violations {viol}")
