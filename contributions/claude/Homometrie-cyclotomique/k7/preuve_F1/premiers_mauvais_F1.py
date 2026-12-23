#!/usr/bin/env python3
"""[D, vérification finie] Premiers p pour lesquels l'argument sur Q (injectivite_F1 + speciaux_F1) pourrait ne pas
se transporter à F_p : premiers divisant un facteur invariant non nul (chute de rang modulo p) de l'un des systèmes
linéaires des 3840 bijections signées (inconnues u', c', t ; formes homogènes avec u et c), ou une différence de
coefficients internes/croisés. Si tous ces premiers sont <= 199, la vérification directe 13 <= p <= 199 complète la preuve."""
import itertools, sympy as sp
from sympy.matrices.normalforms import smith_normal_form
src = [(1,0),(3,0),(5,0),(-1,1),(0,1)]
mauvais = set()
for perm in itertools.permutations(range(5)):
    for sg in itertools.product((1, -1), repeat=5):
        # système homogène en (u', c', u, c) : α'u' + β'c' - s(γ u + δ c) = 0
        M = sp.Matrix([[src[i][0], src[i][1], -sg[i]*src[perm[i]][0], -sg[i]*src[perm[i]][1]] for i in range(5)])
        snf = smith_normal_form(M, domain=sp.ZZ)
        for i in range(min(snf.shape)):
            dd = abs(int(snf[i, i]))
            if dd > 1:
                for q in sp.factorint(dd): mauvais.add(q)
# coïncidences de coefficients (internes, croisés, entre eux) : |k - k'|, |k + k'|, petits entiers
KI = (1,2,3,4,5,6); KX = (-6,-5,-3,-2,-1,0,1,2,4,5)
for x, y in itertools.product(KI + KX + (0,), repeat=2):
    for v in (x - y, x + y, 2):
        if v: mauvais |= set(sp.factorint(abs(v)))
print("premiers « mauvais » possibles :", sorted(mauvais))
