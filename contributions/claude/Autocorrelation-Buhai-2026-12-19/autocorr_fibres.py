#!/usr/bin/env python3
"""Axe « reconstruction par autocorrélation » [D pour la méthode, Calc pour les instances].
Pour un ensemble A ⊂ Z (7 points), P_A(x) = Σ x^a, h(x) = P_A(x)·x^D·P_A(1/x) (autocorrélation, D = diamètre).
Toute partie B de Z avec Δ(B) = Δ(A) vérifie P_B·P_B^# = h (normalisé), donc P_B | h dans Z[x] (Gauss) :
la fibre COMPLÈTE de Δ(A) dans Z s'obtient en énumérant les répartitions des facteurs irréductibles de h
(ici : pour chaque paire {f, f*} non réciproque de multiplicité e dans h, P reçoit f^α f*^(e-α), α = 0..e ;
 pour f réciproque (f* = ±f) de multiplicité 2m, P reçoit f^m), puis en gardant les P à coefficients 0/1.
Certificat d'irréductibilité INDÉPENDANT de sympy.factor : pour chaque facteur, intersection des ensembles de degrés
de sous-produits possibles sur plusieurs premiers p (factorisation mod p) ; si l'intersection est {0, deg} -> irréductible."""
import sys, itertools, json
import sympy as sp
from sympy import Poly, symbols, factor_list, GF
from sympy.polys.galoistools import gf_factor_sqf
x = symbols('x')
def P_of(S):
    m = min(S); return Poly(sum(x**(s-m) for s in S), x)
def rev(f):
    d = f.degree(); return Poly(sp.expand(x**d * f.as_expr().subs(x, 1/x)), x)
def normalise(f):
    f = Poly(f, x); c = f.LC()
    return f if c > 0 else -f
def is_recip(f):
    r = rev(f); return r == f or r == -f
def degres_possibles_mod_p(f, p):
    fp = Poly(f.as_expr(), x, modulus=p)
    if fp.degree() != f.degree(): return None
    fl = fp.factor_list()[1]
    degs = []
    for g, e in fl: degs += [g.degree()]*e
    if sum(degs) != f.degree(): return None
    sums = {0}
    for d in degs: sums |= {s + d for s in sums}
    return sums
def certif_irreductible(f, primes=None):
    if f.degree() <= 1: return True, []
    if primes is None: primes = list(sp.primerange(3, 400))
    inter = None; used = []
    for p in primes:
        if f.LC() % p == 0: continue
        if sp.discriminant(f.as_expr(), x) % p == 0: continue   # p ne divise pas le discriminant : réduction sans carré
        s = degres_possibles_mod_p(f, p)
        if s is None: continue
        inter = s if inter is None else inter & s; used.append(p)
        if inter == {0, f.degree()}: return True, used
    return False, used
def canon(S):
    return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
def fibre(A):
    PA = P_of(A); D = PA.degree()
    h = PA * rev(PA)
    c, fl = factor_list(h.as_expr())
    facteurs = []
    for g, e in fl:
        g = normalise(Poly(g, x)); facteurs.append((g, e))
    # contrôle : produit = h
    prod = Poly(c, x)
    for g, e in facteurs: prod *= g**e
    assert prod == h, "factorisation incomplète"
    # certificats d'irréductibilité
    certs = []
    for g, e in facteurs:
        ok, used = certif_irreductible(g); certs.append((str(g.as_expr()), e, ok, used[:4]))
    # appariement f <-> f*
    rec = [(g, e) for g, e in facteurs if is_recip(g)]
    nonrec = [(g, e) for g, e in facteurs if not is_recip(g)]
    paires = []; vus = set()
    for g, e in nonrec:
        if str(g) in vus: continue
        gs = normalise(rev(g)); eg = next(ee for gg, ee in nonrec if gg == gs)
        assert eg == e
        paires.append((g, gs, e)); vus |= {str(g), str(gs)}
    base = Poly(1, x)
    for g, e in rec:
        if e % 2: return {"erreur": "facteur réciproque de multiplicité impaire", "f": str(g)}
        base *= g**(e//2)
    sols = []; nalloc = 0
    for alphas in itertools.product(*[range(e+1) for _, _, e in paires]):
        nalloc += 1
        P = base
        for (g, gs, e), a in zip(paires, alphas): P *= g**a * gs**(e-a)
        for sgn in (1, -1):
            Q = P*sgn; co = Q.all_coeffs()
            if all(cc in (0, 1) for cc in co) and co[-1] == 1:
                S = [i for i, cc in enumerate(reversed(co)) if cc == 1]
                sols.append((alphas, S))
    classes = sorted({canon(S) for _, S in sols})
    return {"A": list(A), "D": D, "facteurs": certs, "nb_paires_non_reciproques": len(paires),
            "multiplicites_paires": [e for _, _, e in paires], "allocations": nalloc,
            "solutions_01": [(list(a), S) for a, S in sols], "classes": [list(c) for c in classes]}
if __name__ == "__main__":
    A = [int(v) for v in sys.argv[1:]]
    print(json.dumps(fibre(A), ensure_ascii=False, indent=1))
