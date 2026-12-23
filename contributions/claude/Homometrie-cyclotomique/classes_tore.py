#!/usr/bin/env python3
"""[Calc] Prédiction a priori : classe dans Cl(T) (tore de norme un R¹_{K/K⁺}G_m) de l'« échange » J_𝔓 = 𝔓̄·𝔓⁻¹,
pour les premiers 𝔓 au-dessus des petits ℓ ≡ 1 (mod p). J est T-trivial ⇔ J = (g) avec g·ḡ = 1 après correction
par une unité ⇔ J principal ET l'unité ε = g·ḡ (totalement positive, dans K⁺) est un carré.
On relève aussi, pour les fibres d'une taille k donnée, quels ℓ apparaissent dans N(a·ā), et avec quelle fréquence.
Claude, 17/12/2026. usage : python3 classes_tore.py p k Lmax"""
import itertools, sys
from collections import Counter
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
p, k, Lmax = map(int, sys.argv[1:4])
pol = pari(f"polcyclo({p},t)"); bnf = pari.bnfinit(pol, 1); nf = bnf
sigma = pari(f"t^{p-1}")
def M(e): return pari(f"Mod({e}, {pol})")
def conj(e): return M(pari.subst(pari.lift(e), 't', sigma))
def tore_trivial(J):
    r = pari.bnfisprincipal(bnf, J)
    if any(int(c) != 0 for c in r[0]): return "non principal"
    g = M(pari.lift(pari.nfbasistoalg(nf, r[1])))
    eps = g * conj(g)
    ok = len(pari.nfroots(pol, pari(f"x^2 - ({pari.lift(eps)})"))) > 0
    return "T-trivial" if ok else "principal, unité bloquante"
print(f"p={p} : Cl(K) = {pari('(b)->b.cyc')(bnf)}")
res = {}
for l in range(2, Lmax+1):
    if not pari.isprime(l) or l % p != 1: continue
    P = pari.idealprimedec(nf, l)[0]
    J = pari.idealdiv(nf, pari.nfgaloisapply(nf, sigma, P), P)
    res[l] = tore_trivial(J)
    print(f"   ℓ={l:5d} : échange 𝔓̄/𝔓 → {res[l]} ; carré (𝔓̄/𝔓)² → {tore_trivial(pari.idealpow(nf, J, 2))}")
# fréquence des ℓ dans N(a) pour les parties de taille k
freq = Counter()
for A in itertools.combinations(range(p), k):
    if 0 not in A: continue
    a = M('+'.join(f't^{x}' for x in A))
    n = int(pari.norm(a))
    for l in pari.factor(abs(n))[0]:
        l = int(l)
        if l % p == 1: freq[l] += 1
print(f"  premiers ℓ ≡ 1 (mod {p}) divisant N(a), parties de taille {k} contenant 0 : " + ", ".join(f"{l}:{c} ({res.get(l, '?')})" for l, c in sorted(freq.items())[:12]))
