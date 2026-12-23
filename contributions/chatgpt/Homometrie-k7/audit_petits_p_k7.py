#!/usr/bin/env python3
"""Audit exact des petits premiers pour l'homométrie k=7.
Aucune dépendance externe. Énumère toutes les 7-parties de F_p, groupe par
multiensemble exact des 21 distances circulaires, puis quotient par translations
et réflexions. Compare chaque paire à F1 et aux cinq formes sporadiques.
"""
from itertools import combinations

RIG = [
    ([0,4,5,8,10,15,17], [0,2,4,7,11,12,17]),
    ([0,1,7,9,11,12,15], [0,1,3,4,9,11,15]),
    ([0,3,5,7,10,11,12], [0,2,4,5,7,11,12]),
    ([0,2,7,8,9,12,15], [0,5,6,8,12,13,15]),
    ([0,3,4,6,11,15,16], [0,1,4,5,11,13,16]),
]

def canon(S, p):
    return min(tuple(sorted((e*x+t) % p for x in S))
               for e in (1, -1) for t in range(p))

def profile(S, p):
    return tuple(sorted(min(abs(a-b), p-abs(a-b))
                        for a,b in combinations(S, 2)))

def f1_pair(A, B, p):
    X, Y, X2, Y2 = (0,1,3,6), (0,1,5), (0,3,5,6), (0,4,5)
    for u in range(1,p):
        for c in range(p):
            P = tuple(sorted({u*x % p for x in X} |
                             {(c+u*y) % p for y in Y}))
            Q = tuple(sorted({u*x % p for x in X2} |
                             {(c+u*y) % p for y in Y2}))
            if len(P)==7 and len(Q)==7 and {canon(P,p),canon(Q,p)}=={A,B}:
                return True
    return False

def sporadic_pair(A, B, p):
    for P0,Q0 in RIG:
        for u in range(1,p):
            P = tuple(sorted({u*x % p for x in P0}))
            Q = tuple(sorted({u*x % p for x in Q0}))
            if len(P)==7 and len(Q)==7 and {canon(P,p),canon(Q,p)}=={A,B}:
                return True
    return False

def scan(p):
    fibres = {}
    for S in combinations(range(p),7):
        fibres.setdefault(profile(S,p),set()).add(canon(S,p))
    nontrivial = [sorted(v) for v in fibres.values() if len(v)>1]
    partition = {"F1_only":0,"sporadic_only":0,"both":0,"neither":0}
    mixed = 0
    witnesses = []
    for orbit_pair in nontrivial:
        # The audit primes have only two G-orbits in every nontrivial fibre.
        if len(orbit_pair) != 2:
            raise RuntimeError(f"unexpected fibre size {len(orbit_pair)} at p={p}")
        A,B = orbit_pair
        hf, hs = f1_pair(A,B,p), sporadic_pair(A,B,p)
        key = "both" if hf and hs else "F1_only" if hf else "sporadic_only" if hs else "neither"
        partition[key] += 1
        if bool([u for u in range(p) if {((u-x)%p) for x in A}==set(A)]) != bool(
            [u for u in range(p) if {((u-x)%p) for x in B}==set(B)]
        ):
            mixed += 1
            witnesses.append((A,B))
    print(f"p={p}: total nontrivial G-orbit pairs={len(nontrivial)}")
    print("  partition:", partition)
    print("  mixed involution/non-involution pairs:", mixed)
    for A,B in witnesses:
        print("   ", A, "<->", B)

if __name__ == "__main__":
    for p in (13,17):
        scan(p)
