#!/usr/bin/env python3
"""Point 3 — Rang jacobien sur toute la famille F1, par certificat algébrique exact.
Positions étiquetées (u = 1) : A_i(t) = α_i + β_i t, B_j(t) = α'_j + β'_j t. Équations : p_k(A) - p_k(B), k = 1..21,
p_k = Σ_{i<j} (x_j - x_i)^{2k}. Jacobienne J(t) (21 x 14), coefficients polynomiaux en t.
(a) [D] rang J(t) <= 10 pour tout t admissible : les 21 équations s'annulent identiquement sur le plan de F1
    (dimension 4 : 2 translations, u, c), donc dJ tue l'espace tangent de ce plan, de dimension 4. (Contrôle : J·U = J·C = 0.)
(b) Le lieu de chute (rang < 10) est l'ensemble des zéros COMMUNS de tous les mineurs 10x10. Chaque mineur est un
    polynôme en t ; on en calcule plusieurs (lignes k = 1..10, plusieurs choix de 10 colonnes), on prend leur pgcd,
    et on teste exactement le rang aux racines rationnelles et sur les autres racines (pgcd sans racine rationnelle ->
    racines irrationnelles : aucun point entier admissible t = c/u rationnel ne peut y tomber).
(c) Homogénéité [D] : pour (u,c) = λ(1,t), la ligne k est multipliée par λ^{2k-1} : rang J(u,c) = rang J(1,t), u ≠ 0."""
import itertools, random
import sympy as sp
from pathlib import Path
t = sp.symbols('t')
LA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]; LB = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]
A = [a + b*t for a, b in LA]; B = [a + b*t for a, b in LB]
def J(K=21):
    rows = []
    for k in range(1, K+1):
        row = [0]*14
        for side, X in ((0, A), (1, B)):
            sg = 1 if side == 0 else -1
            for i, j in itertools.combinations(range(7), 2):
                g = sg*2*k*(X[j] - X[i])**(2*k-1)
                row[side*7 + j] += g; row[side*7 + i] -= g
        rows.append([sp.expand(e) for e in row])
    return sp.Matrix(rows)
M = J()
U = sp.Matrix([b for a, b in LA] + [b for a, b in LB]); Cv = sp.Matrix([a for a, b in LA] + [a for a, b in LB])
one = sp.Matrix([1]*7 + [0]*7); oneB = sp.Matrix([0]*7 + [1]*7)
ok_tangent = all(sp.simplify(e) == 0 for v in (U, Cv, one, oneB) for e in (M*v))
out = [f"(a) J·v = 0 identiquement pour v ∈ {{1_A, 1_B, ∂/∂t (formes β), formes α}} : {ok_tangent}  -> rang J(t) <= 10 partout"]
random.seed(11); g = None; mineurs = []
cols_choices = [list(range(1, 7)) + list(range(8, 12)), list(range(0, 5)) + list(range(7, 12)), [1,2,3,4,5,6,9,10,11,12],
                [0,2,3,5,6,8,9,11,12,13], [1,3,4,5,6,8,9,10,12,13]]
for cols in cols_choices:
    sub = M.extract(list(range(10)), cols)
    d = sp.factor(sub.det(method="bareiss"))
    P = sp.Poly(sp.expand(d), t)
    mineurs.append(P)
    g = P if g is None else sp.gcd(g, P)
    out.append(f"   mineur lignes 1..10, colonnes {cols} : degré {P.degree()} ; nul identiquement : {P.is_zero}")
gfac = sp.factor_list(g.as_expr())
out.append(f"(b) pgcd des mineurs = {sp.factor(g.as_expr())}")
rats = sorted({r for r in sp.Poly(g, t).ground_roots() if r.is_rational} if g.degree() > 0 else set())
out.append(f"    racines rationnelles du pgcd : {rats}")
def rang_en(tv):
    Mv = M.subs(t, tv); return Mv.rank()
for r in rats:
    Av = [x.subs(t, r) for x in A]; Bv = [x.subs(t, r) for x in B]
    out.append(f"    t = {r} : rang J = {rang_en(r)} ; points distincts A,B : {len(set(Av)) == 7 and len(set(Bv)) == 7}")
out.append("(c) homogénéité : rang J(u,c) = rang J(1, c/u) pour u ≠ 0 (lignes multipliées par u^(2k-1)).")
Path("sortie_rang_jacobien.txt").write_text("\n".join(map(str, out)) + "\n"); print("\n".join(map(str, out)))
