#!/usr/bin/env python3
"""[Calc] Test du lemme « A (7 points de Z) a un partenaire homométrique non trivial ⇔ la partie non réciproque de
A(x) a au moins deux facteurs irréductibles (avec multiplicité) » sur TOUS les ensembles de diamètre D <= DMAX
(à translation/réflexion près). Comparaison avec la liste des paires de z7b."""
import sys, itertools, sympy as sp
x = sp.symbols('x'); DMAX = int(sys.argv[1])
def rev(f): d = f.degree(); return sp.Poly(sp.expand(x**d * f.as_expr().subs(x, 1/x)), x)
def nb_nonrec(S):
    f = sp.Poly(sum(x**s for s in S), x); n = 0
    for g, e in sp.factor_list(f.as_expr())[1]:
        g = sp.Poly(g, x)
        if not (rev(g) == g or rev(g) == -g): n += e
    return n
def cz(S):
    best=None
    for s in (1,-1):
        T=sorted(s*v for v in S); C=tuple(v-T[0] for v in T)
        if best is None or C<best: best=C
    return best
homo = set()
for line in open("z7b_6_112.txt"):
    for s in line.split(";"):
        S = list(map(int, s.split()))
        if max(S) <= DMAX: homo.add(cz(S))
red = set(); total = 0
for D in range(6, DMAX+1):
    for mid in itertools.combinations(range(1, D), 5):
        S = (0,) + mid + (D,)
        if cz(S) != S: continue
        total += 1
        if nb_nonrec(S) >= 2: red.add(S)
print(f"D <= {DMAX} : ensembles = {total} ; partie non réciproque réductible = {len(red)} ; ensembles dans une paire homométrique = {len(homo)}")
print("réductible sans partenaire :", sorted(red - homo)[:10], len(red - homo))
print("partenaire sans réductibilité :", sorted(homo - red)[:10], len(homo - red))
