#!/usr/bin/env python3
"""[Calc] Recherche INVERSE de paires homométriques de 6 points dans Z/p, sans énumérer les sous-ensembles.
Idée : (a) = P·Q (deux premiers de degré 1 au-dessus de l ≡ 1 mod p) ; les éléments a de l'idéal avec
Tr(a·ā) = 6(p−6) sont, par le lemme S, des ±ζ^s·(somme 0/1 de 6 racines). On les trouve par qfminim
sur le réseau de l'idéal muni de la forme trace ; puis on cherche b dans P·Q̄ avec b·b̄ = a·ā.
Claude, 18/12/2026. usage : python3 inverse_reseau2.py p lmax
v2 : (a) = P_l · σ(P_l') pour l ≤ l' premiers ≡ 1 mod p (éventuellement égaux)."""
import sys, itertools
import cypari2; pari = cypari2.Pari(); pari.allocatemem(2*10**9)
p, lmax = int(sys.argv[1]), int(sys.argv[2]); k = 6; B = k*(p-k)
pari(f"K = nfinit(polcyclo({p}, t)); n = {p-1};")
pari("Q = matrix(n, n, i, j, if(i==j, %d, 0) - 1);" % p)   # forme trace en base 1, t, ..., t^(n-1)
def courts(I):
    """vecteurs de l'idéal I (HNF) de forme trace exactement B, modulo ±"""
    pari(f"M = {I}; G = M~*Q*M; L = qfminim(G, {B}, 200000, 2);")
    vs = pari("vector(#L[3], i, M*L[3][, i])")
    out = []
    for v in vs:
        c = [int(x) for x in v] + [0]
        if p*sum(x*x for x in c) - sum(c)**2 != B: continue
        # normalisation : coordonnées sur ζ^0..ζ^(p-1), à constante près ; lemme S → deux valeurs
        vals = sorted(set(c))
        if len(vals) != 2 or vals[1]-vals[0] != 1: continue
        hi = [i for i in range(p) if c[i] == vals[1]]; lo = [i for i in range(p) if c[i] == vals[0]]
        S = hi if len(hi) == k else lo
        if len(S) == k: out.append(tuple(S))
    return out
def canon(A):
    best = None
    for s in (1, -1):
        Bs = sorted((s*a) % p for a in A)
        for tt in Bs:
            C = tuple(sorted((b - tt) % p for b in Bs))
            if best is None or C < best: best = C
    return best
def delta(A):
    D = [0]*p
    for a in A:
        for b in A:
            if a != b: D[(a-b) % p] += 1
    return tuple(D)
trouve = {}
ls = [l for l in range(p+1, lmax+1, p) if pari(f"isprime({l})")]
for i1, l1 in enumerate(ls):
  for l2 in ls[i1:]:
    pari(f"P = idealprimedec(K, {l1})[1]; F = idealprimedec(K, {l2});")
    pairs = 0
    for j in range(1, p):
        if l1 == l2 and j == 1: continue
        I = pari(f"idealmul(K, P, F[{j}])"); Ib = pari(f"idealmul(K, P, nfgaloisapply(K, t^{p-1}, F[{j}]))")
        A_list = courts(I)
        if not A_list: continue
        B_list = courts(Ib)
        for A in A_list:
            dA = delta(A)
            for Bv in B_list:
                if delta(Bv) == dA and canon(Bv) != canon(A):
                    key = tuple(sorted((canon(A), canon(Bv))))
                    if key not in trouve: trouve[key] = (l1, l2); pairs += 1
    if pairs: print(f"p={p} (l, l')=({l1}, {l2}) : nouvelles paires : {pairs}", flush=True)
print(f"p={p} : total {len(trouve)} paires homométriques non triviales de type « deux premiers »")
for key, l in list(trouve.items())[:4]: print("  ", l, key)
