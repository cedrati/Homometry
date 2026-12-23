#!/usr/bin/env python3
"""Vérification directe (sans l'énumérateur) des familles F6 et F2 pour plusieurs p (Claude, 17/12/2026).
F6 : V={0,1}, A={x=w t : w∈F_p^*}, X : x=1+t  → libre, RET, INC, égalité, Q=∅.
F2 : V={0}, actifs parallèles de pente 1 visitant aux instants S, X de pente wX visitant en tX, S = {tX} ∪ orbites de φ."""
import itertools, sys
def run(p, V, A, X):
    inv = {x: pow(x, p-2, p) for x in range(1, p)}
    def meet(L1, L2):
        (w1,a1),(w2,a2) = L1, L2
        return None if w1 == w2 else ((a2-a1)*inv[(w1-w2) % p]) % p
    def T(S):
        t = set()
        for Y in S:
            for v in V: t.add(meet((0,v), Y))
        for Y, Z in itertools.combinations(S, 2):
            m = meet(Y, Z)
            if m is not None: t.add(m)
        return t
    def free(S):
        H = {meet((0,v), X) for v in V} | {meet(Y, X) for Y in S if meet(Y, X) is not None}
        return H <= T(S)
    TA = T(A); fr = free(A)
    ret = fr and all(not free([Z for Z in A if Z != Y]) for Y in A)
    inc = None
    if len(A) <= 14:
        inc = fr and not any(free(list(S)) for r in range(len(A)) for S in itertools.combinations(A, r))
    eq = len(A) == len(TA) - len(V) + 1
    # Q vide ?
    Qe = 0
    for t in TA:
        pairs = [(Y, ('h',v)) for Y in A for v in V if meet((0,v),Y) == t] + [(Y,Z) for Y,Z in itertools.combinations(A,2) if meet(Y,Z) == t]
        pin = [Y for Y in A if all(Y in pr for pr in pairs)]
        if len(pin) == 2: Qe += 1
    return fr, ret, inc, eq, len(TA), Qe
for p in (5, 7, 11, 13):
    A = [(w, 0) for w in range(1, p)]
    print(f"F6 p={p}: (libre, RET, INC, égalité, |T|, |Q|) =", run(p, [0,1], A, (1,1)))
for p in (7, 11, 13):
    for wX in (2, 3):
        lam = (1 * pow((1 - wX) % p, p-2, p)) % p
        tX = 0
        orb, s = [], 1
        while True:
            orb.append(s); s = (tX + lam*(s - tX)) % p
            if s == 1: break
        S = [tX] + orb
        A = [(1, (-t) % p) for t in S]          # x = t - t_i  visite 0 en t_i
        X = (wX, (-wX*tX) % p)
        print(f"F2 p={p} λ={lam} d={len(orb)} |A|={len(A)}:", run(p, [0], A, X))
