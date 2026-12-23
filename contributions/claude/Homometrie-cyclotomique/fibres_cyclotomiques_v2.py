#!/usr/bin/env python3
"""[Calc] (version avec fraction de répartitions non triviales principales) Homométrie dans Z/p : décomposition arithmétique des fibres (Claude, 17/12/2026).

Cadre (preuve dans la note) : pour A ⊂ Z/p avec |A| = k, on pose a = Σ_{x∈A} ζ^x ∈ O_K, avec K = Q(ζ_p).
B est homométrique à A  ⇔  |B| = k  et  b·b̄ = a·ā  (norme vers K⁺).
Les translations multiplient b par ζ^t ; la réflexion échange b et b̄.
Donc : partenaires homométriques ↔ idéaux I avec I·Ī = (a·ā) (« répartitions » des facteurs premiers décomposés
dans K/K⁺), PRINCIPAUX, dont un générateur g (corrigé par une unité) vérifie g·ḡ = a·ā, et dont un multiple
±ζ^t·g est l'image d'une partie 0/1 de cardinal k.

Pour chaque fibre (représentant A), on compte :
  cand    = nombre de répartitions I (à conjugaison près : I ~ Ī)
  princ   = nombre de répartitions principales
  unit_ok = nombre de répartitions où l'équation unitaire u·ū = η est soluble
  real    = nombre de répartitions réalisées par une partie 0/1 (= G-orbites dans la fibre)
  orbits  = nombre de G-orbites dans la fibre par énumération directe (contrôle : doit être = real)
usage : python3 fibres_cyclotomiques.py p k"""
import itertools, sys
from collections import defaultdict, Counter
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
p, k = int(sys.argv[1]), int(sys.argv[2])

def canon(A):
    best = None
    for s in (1, -1):
        B = sorted((s*a) % p for a in A)
        for t in B:
            C = tuple(sorted((b - t) % p for b in B))
            if best is None or C < best: best = C
    return best
def delta(A):
    D = [0]*p
    for a in A:
        for b in A:
            if a != b: D[(a-b) % p] += 1
    return tuple(D)
fib = defaultdict(set)
for A in itertools.combinations(range(p), k):
    if 0 in A: fib[delta(A)].add(canon(A))

pol = pari(f"polcyclo({p},t)")           # corps K = Q(ζ), variable t (priorité plus basse que x)
bnf = pari.bnfinit(pol, 1)
nf = bnf
h = int(pari('(b)->b.no')(bnf))
sigma = pari(f"t^{p-1}")                     # automorphisme ζ ↦ ζ^{-1}
def M(e): return pari(f"Mod({e}, {pol})")
def conj(e): return M(pari.subst(pari.lift(e), 't', sigma))
def elt(A): return M('+'.join(f't^{a}' for a in A))
mu = [M(f"{s}*t^{u}") for s in (1, -1) for u in range(p)]
def sqrt_in_K(e):
    """racine carrée de e dans K, ou None"""
    r = pari.nfroots(pol, pari(f"x^2 - ({pari.lift(e)})"))
    return M(r[0]) if len(r) else None

def zero_one_set(e):
    """e ∈ Z[ζ] : partie B ⊆ Z/p, |B| = k, avec Σ_{x∈B} ζ^x = e ? Renvoie B ou None."""
    v = pari.lift(e)
    d = [int(pari.polcoef(v, i, 't')) for i in range(p)]
    s = sum(d)
    if (k - s) % p: return None
    u = (k - s) // p
    c = [di + u for di in d]
    if all(ci in (0, 1) for ci in c): return tuple(i for i in range(p) if c[i] == 1)
    return None

stats = Counter(); rows = []
nt_cand = 0; nt_princ = 0   # répartitions non triviales (≠ (a), (ā)) : candidates, principales
for D, orbs in fib.items():
    A = sorted(orbs)[0]
    a = elt(A); N = a * conj(a)
    fa = pari.idealfactor(nf, pari.lift(N))
    P = fa[0]; E = fa[1]
    primes = [P[i] for i in range(len(P))]; exps = [int(E[i]) for i in range(len(E))]
    # appariement p ↔ p̄ : on applique la conjugaison aux idéaux premiers
    pairs = []; fixed = []
    used = set()
    for i, pr in enumerate(primes):
        if i in used: continue
        prb = pari.nfgaloisapply(nf, sigma, pr)
        hb = pari.idealhnf(nf, prb)
        j = next(j for j in range(len(primes)) if pari.idealhnf(nf, primes[j]) == hb)
        used.add(i); used.add(j)
        if j == i: fixed.append((i, exps[i]))
        else: pairs.append((i, j, exps[i]))
    assert all(e % 2 == 0 for _, e in fixed)
    cand = princ = unit_ok = real = 0; real_sets = set()
    seen = set()
    for choice in itertools.product(*[range(e+1) for _, _, e in pairs]):
        key = tuple(choice); keyc = tuple(e - f for (_, _, e), f in zip(pairs, choice))
        if keyc in seen: continue        # I ~ Ī
        seen.add(key)
        cand += 1
        trivial = (cand == 1)
        I = pari.idealhnf(nf, 1)
        for (i, j, e), f in zip(pairs, choice):
            I = pari.idealmul(nf, I, pari.idealpow(nf, primes[i], f))
            I = pari.idealmul(nf, I, pari.idealpow(nf, primes[j], e - f))
        for i, e in fixed: I = pari.idealmul(nf, I, pari.idealpow(nf, primes[i], e // 2))
        Ia = pari.idealhnf(nf, pari.lift(a)); Iab = pari.idealhnf(nf, pari.lift(conj(a)))
        trivial = (I == Ia or I == Iab)
        if not trivial: nt_cand += 1
        r = pari.bnfisprincipal(bnf, I)
        if any(int(c) != 0 for c in r[0]): continue
        princ += 1
        if not trivial: nt_princ += 1
        g = M(pari.lift(pari.nfbasistoalg(nf, r[1])))
        eta = N / (g * conj(g))                 # unité de K⁺
        rr = sqrt_in_K(eta)                     # u·ū = η avec u = ζ^j·r, r réel  ⇔  η = r²
        if rr is None: continue
        unit_ok += 1
        b = g * rr                              # (g·r)(ḡ·r) = g·ḡ·η = a·ā
        found = False
        for e in mu:
            for cand_elt in (e * b, e * conj(b)):
                B = zero_one_set(cand_elt)
                if B is not None: real_sets.add(canon(B)); found = True
        real += found
    stats[(cand, princ, unit_ok, len(real_sets), len(orbs))] += 1
    rows.append((A, cand, princ, unit_ok, len(real_sets), len(orbs)))
print(f"p={p} k={k} : {len(fib)} fibres ; nombre de classes h(Q(ζ_{p})) = {h}")
print("  (répartitions, principales, équation unitaire soluble, orbites réalisées, orbites énumérées) → nombre de fibres")
for kk, v in sorted(stats.items()): print("   ", kk, "→", v)
bad = [r for r in rows if r[4] != r[5]]
print(f"  répartitions non triviales : {nt_cand} candidates, {nt_princ} principales (fraction {nt_princ/max(nt_cand,1):.4f}) ; 1/h = {1/h:.4f}")
print(f"  contrôle : fibres où « orbites réalisées » ≠ « orbites énumérées » : {len(bad)}" + (f" ; ex. {bad[:2]}" if bad else ""))
