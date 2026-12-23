#!/usr/bin/env python3
"""[Calc] Critère EXACT de relèvement dans Z d'une paire homométrique (A, B) de k-parties de Z/p.
(A, B) est la réduction d'une paire homométrique de Z  <=>  il existe un appariement signé ADMISSIBLE σ
(bijection des paires de A vers celles de B, à l'intérieur de chaque classe de différences {d, -d})
tel que x = (a_1..a_k, b_1..b_k) mod p appartienne à la réduction mod p de ker_Z(M_σ).
Deux tests indépendants pour chaque σ :
  (K) noyau entier saturé (matkerint) : x ∈ Vect_Fp(K mod p) ;
  (S) forme de Smith U·M·V = D : (V^{-1} x)_i ≡ 0 mod p pour toute colonne i de D non nulle.
Tous les σ admissibles sont parcourus (aucun choix glouton). Comparé au test historique lift().
Claude, 18/12/2026. usage : python3 releve_exact.py p [k]"""
import itertools, sys, math
from collections import defaultdict, Counter
import cypari2; pari = cypari2.Pari(); pari.allocatemem(10**9)
p = int(sys.argv[1]); k = int(sys.argv[2]) if len(sys.argv) > 2 else 6
H = (p - 1)//2
def canon(A):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
def delta(A):
    D = bytearray(p)
    for a in A:
        for b in A:
            if a != b: D[(a-b) % p] += 1
    return bytes(D)
PAIRS = list(itertools.combinations(range(k), 2))
def classes(S):
    """classe c ∈ [1, H] et signe s (S_i − S_j ≡ s·c) pour chaque paire i<j"""
    out = defaultdict(list)
    for (i, j) in PAIRS:
        d = (S[i] - S[j]) % p
        c, s = (d, 1) if d <= H else (p - d, -1)
        out[c].append(((i, j), s))
    return out
def matchings(A, B):
    cA, cB = classes(A), classes(B)
    assert sorted((c, len(v)) for c, v in cA.items()) == sorted((c, len(v)) for c, v in cB.items())
    keys = sorted(cA)
    for perms in itertools.product(*[itertools.permutations(cB[c]) for c in keys]):
        rows = []
        for c, perm in zip(keys, perms):
            for ((i, j), sA), ((i2, j2), sB) in zip(cA[c], perm):
                eps = sA*sB                       # a_i − a_j ≡ eps·(b_i2 − b_j2)
                r = [0]*(2*k); r[i] += 1; r[j] -= 1; r[k+i2] -= eps; r[k+j2] += eps
                rows.append(r)
        yield rows
def nb_matchings(A):
    return math.prod(math.factorial(len(v)) for v in classes(A).values())
def test_sigma(rows, x):
    M = pari.matrix(len(rows), 2*k, [v for r in rows for v in r])
    X = pari.Col(x)
    # (K)
    Kb = pari.matkerint(M)
    rK = int(pari(f"matrank({Kb}*Mod(1,{p}))")); rKx = int(pari(f"matrank(concat({Kb},{X})*Mod(1,{p}))"))
    okK = (rKx == rK)
    # (S)
    U, V, D = pari.matsnf(M, 1)
    y = pari(f"{V}^(-1)*{X}")
    okS = True
    nc = int(pari(f"#{D}[1,]"))
    for col in range(1, nc+1):
        if any(int(pari(f"{D}[{r},{col}]")) != 0 for r in range(1, int(pari(f'#{D}[,1]'))+1)):
            if int(pari(f"({y}[{col}]) % {p}")) != 0: okS = False
    assert int(pari(f"matrank({U}*{M}*{V} - {D})")) == 0
    rq = int(pari.matrank(M)); rp = int(pari(f"matrank({M}*Mod(1,{p}))"))
    return okK, okS, rq, rp
def translates(A): return [tuple(sorted((a - t) % p for a in A)) for t in A]
dZ = lambda S: sorted(x - y for x in S for y in S if x != y)
def lift_hist(A, B):
    for m in range(1, p):
        mA = [(m*a) % p for a in A]; mB = [(m*b) % p for b in B]
        for TA in translates(mA):
            for TB in translates(mB) + translates([(-x) % p for x in mB]):
                if dZ(TA) == dZ(TB): return True
    return False
if __name__ == "__main__":
    fib = defaultdict(list)
    for R in itertools.combinations(range(1, p), k-1):
        A = (0,) + R
        if canon(A) == A: fib[delta(A)].append(A)
    res = Counter(); exemples = []; maxsig = 0
    for D, orbs in fib.items():
        for A, B in itertools.combinations(orbs, 2):
            x = list(A) + list(B)
            nsig = nb_matchings(A); maxsig = max(maxsig, nsig)
            sig_ok = 0; desacc = 0; profils = Counter()
            for rows in matchings(A, B):
                okK, okS, rq, rp = test_sigma(rows, x)
                if okK != okS: desacc += 1
                profils[(rq, rp, okK)] += 1
                if okK: sig_ok += 1
            h = lift_hist(A, B)
            exact = sig_ok > 0
            res[("relevable" if exact else "NON relevable", "hist=" + ("oui" if h else "non"), "desaccord K/S" if desacc else "K=S")] += 1
            if not exact and len(exemples) < 3: exemples.append((A, B, nsig, dict(profils)))
    print(f"p={p} k={k} : paires d'orbites distinctes dans une même fibre = {sum(res.values())} ; max #σ admissibles = {maxsig}")
    for key, v in sorted(res.items()): print("   ", key, v)
    for e in exemples: print("    non relevable :", e[0], e[1], "#σ =", e[2], "profils (rang_Q, rang_p, x∈réd.ker_Z) :", e[3])
