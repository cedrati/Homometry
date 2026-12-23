#!/usr/bin/env python3
"""Expérience E1 (Claude, 17/12/2026) : PR-16 à actifs parallèles = Cauchy–Davenport ; égalité = Vosper ?
Actifs de pente 1 : Y_b : x = b + t. Visites de V : t = v − b, donc T(A) = V − B (aucun croisement).
On énumère V (0 ∈ V, 1 ∈ V si n ≥ 2), B (0 ∈ B), tous les X ; on garde les supports RET et l'on teste :
  (i)  |T| = |V − B| ≥ min(p, n + |B| − 1)                (Cauchy–Davenport)
  (ii) égalité RET avec n, |B| ≥ 2 et |T| ≤ p − 2  ⇒  V et B progressions arithmétiques de même raison (Vosper)
usage : python3 vosper_pr16.py p nmax kmax"""
import itertools, sys
p, nmax, kmax = map(int, sys.argv[1:4])
inv = {x: pow(x, p-2, p) for x in range(1, p)}
def meet(L1, L2):
    (w1,a1),(w2,a2) = L1, L2
    return None if w1 == w2 else ((a2-a1)*inv[(w1-w2) % p]) % p
def is_ap(S, d):
    S = set(S)
    if len(S) <= 1: return True
    for s in S:
        if all(((s + i*d) % p) in S for i in range(len(S))): return True
    return False
def common_diff(V, B):
    return [d for d in range(1, p) if is_ap(V, d) and is_ap(B, d)]
stats = dict(ret=0, cd_viol=0, eq=0, eq_vosper_dom=0, eq_ap=0, eq_nonap=0)
ex = []
for n in range(1, nmax+1):
    Vs = [(0,)] if n == 1 else [tuple([0,1]+list(c)) for c in itertools.combinations(range(2,p), n-2)]
    for V in Vs:
        for k in range(1, kmax+1):
            for c in itertools.combinations(range(1,p), k-1):
                B = (0,) + c
                A = [(1,b) for b in B]
                T = {(v - b) % p for v in V for b in B}
                for X in [(w,a) for w in range(1,p) for a in range(p)]:
                    if X in A: continue
                    def free(S):
                        H = {meet((0,v), X) for v in V} | {m for Y in S if (m := meet(Y, X)) is not None}
                        TS = {(v - Y[1]) % p for v in V for Y in S}
                        return H <= TS
                    if not free(A): continue
                    if any(free([Z for Z in A if Z != Y]) for Y in A): continue
                    stats['ret'] += 1
                    if len(T) < min(p, n + k - 1): stats['cd_viol'] += 1
                    if k == len(T) - n + 1:
                        stats['eq'] += 1
                        if n >= 2 and k >= 2 and len(T) <= p - 2:
                            stats['eq_vosper_dom'] += 1
                            if common_diff(V, B): stats['eq_ap'] += 1
                            else:
                                stats['eq_nonap'] += 1
                                if len(ex) < 5: ex.append((V, B, X))
print(f"p={p} n≤{nmax} |A|≤{kmax} :", stats)
for e in ex: print("  NON-AP :", e)
