#!/usr/bin/env python3
"""[Calc] Vérification indépendante (Claude, 17/12/2026) de la formule proposée par ChatGPT :
orbites des polynômes unitaires irréductibles F de degré s sur F_q (q premier) sous F ↦ F_λ(Y) = λ^s F(λ⁻¹Y), λ ∈ F_q^×.
  h(d) = #{0 ≤ j < s : d | (q−1)(q^j−1)} (stabilisateur, d = ordre d'une racine)
  C(q,s) = (1/(s(q−1))) Σ_{d | q^s−1, ord_d(q) = s} φ(d) h(d)
On compare à une énumération directe des orbites. usage : python3 orbites_scalaires.py"""
import itertools
from math import gcd
def phi(n):
    r, m, k = n, n, 2
    while k*k <= m:
        if m % k == 0:
            while m % k == 0: m //= k
            r -= r//k
        k += 1
    if m > 1: r -= r//m
    return r
def ordmod(q, d):
    if d == 1: return 1
    k, x = 1, q % d
    while x != 1: x = x*q % d; k += 1
    return k
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def formula(q, s):
    tot = 0
    for d in divisors(q**s - 1):
        if gcd(d, q) == 1 and ordmod(q, d) == s:
            h = sum(1 for j in range(s) if ((q-1)*(q**j - 1)) % d == 0)
            tot += phi(d)*h
    assert tot % (s*(q-1)) == 0
    return tot // (s*(q-1))
def irreducible(F, q):  # F : coefficients [c0..c_{s-1}] (unitaire implicite) ; test naïf : pas de facteur de degré ≤ s/2
    s = len(F)
    def polymod(a, m):  # a, m : listes degré croissant, m unitaire
        a = a[:]
        while len(a) >= len(m):
            c = a[-1]
            if c:
                sh = len(a) - len(m)
                for i in range(len(m)): a[sh+i] = (a[sh+i] - c*m[i]) % q
            a.pop()
        return a
    full = F + [1]
    for d in range(1, s//2 + 1):
        for G in itertools.product(range(q), repeat=d):
            r = polymod(full, list(G) + [1])
            if not any(r): return False
    return True
def brute(q, s):
    irr = [F for F in itertools.product(range(q), repeat=s) if irreducible(list(F), q)]
    S = set(irr); seen = set(); orbits = 0; stab = {}
    for F in irr:
        if F in seen: continue
        orbits += 1; orb = set()
        for lam in range(1, q):
            # F_λ(Y) = λ^s F(Y/λ) : coefficient de Y^i : c_i · λ^{s−i}
            G = tuple((F[i] * pow(lam, s - i, q)) % q for i in range(s))
            orb.add(G)
        seen |= orb
        stab[(q-1)//len(orb)] = stab.get((q-1)//len(orb), 0) + len(orb)
    return len(irr), orbits, stab
print("q s : #irréductibles, orbites (énumération), C(q,s) (formule), répartition {ordre du stabilisateur: nb de polynômes}")
for q, s in [(3,2),(5,2),(5,3),(7,3),(3,4),(7,2),(11,2),(13,3),(7,4),(5,4),(13,2),(11,3)]:
    n, o, st = brute(q, s); c = formula(q, s)
    print(f"  q={q:2d} s={s} : {n:5d}, {o:4d}, {c:4d} {'OK' if o == c else 'ÉCART'} {st}")
