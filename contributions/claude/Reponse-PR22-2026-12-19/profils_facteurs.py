#!/usr/bin/env python3
"""[Calc] Profils de factorisation (Rosenblatt–Seymour) des 1035 paires de 7 points de Z, diamètre <= 112.
Pour chaque paire (A,B) : factorisation de A(x) dans Z[x] ; partie non réciproque N ; recherche du facteur « retourné »
F (produit de facteurs irréductibles non réciproques de A) tel que B = A·F*/F à x^k près (après réflexion éventuelle de B).
On normalise par la dilatation (pgcd des exposants) pour regrouper les formes."""
import itertools, sympy as sp
from math import gcd
from functools import reduce
from collections import Counter
x = sp.symbols('x')
def P(S): m = min(S); return sp.Poly(sum(x**(s-m) for s in S), x)
def rev(f): d = f.degree(); return sp.Poly(sp.expand(x**d * f.as_expr().subs(x, 1/x)), x)
def is_recip(f): return rev(f) == f or rev(f) == -f
def normshape(f):
    e = [m[0] for m in f.monoms()]; g = reduce(gcd, [a - min(e) for a in e]) or 1
    return tuple(sorted(((m[0]-min(e))//g, int(c)) for m, c in zip(f.monoms(), f.coeffs()))), g
prof = Counter(); exemples = {}
for line in open("z7b_6_112.txt"):
    forms = [list(map(int, s.split())) for s in line.split(";")]
    for A, B in itertools.combinations(forms, 2):
        PA = P(A); fac = [(sp.Poly(f, x), e) for f, e in sp.factor_list(PA.as_expr())[1]]
        nonrec = [(f, e) for f, e in fac if not is_recip(f)]
        nN = sum(e for f, e in nonrec)
        targets = {P(B), P([-b for b in B])}
        found = None
        # sous-produits de facteurs non réciproques (avec multiplicité)
        items = [f for f, e in nonrec for _ in range(e)]
        for r in range(1, len(items)+1):
            for sub in itertools.combinations(range(len(items)), r):
                F = sp.Poly(1, x)
                for i in sub: F = F * items[i]
                Q, R = sp.div(PA, F)
                if not R.is_zero: continue
                cand = Q * rev(F)
                if cand.LC() < 0: cand = -cand
                if cand in targets: found = F; break
            if found is not None: break
        key = (nN, len(nonrec), normshape(found)[0] if found is not None else None)
        prof[key] += 1; exemples.setdefault(key, (A, B))
for k, v in sorted(prof.items(), key=lambda t: -t[1]):
    print(f"{v:5d} paires | facteurs non réciproques (avec mult.) = {k[0]}, distincts = {k[1]} | facteur retourné (forme normalisée) = {k[2]} | ex. {exemples[k]}")
