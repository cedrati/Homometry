#!/usr/bin/env python3
"""Point 1 — nécessité de (Max_σ) INSTANCE PAR INSTANCE sur F1 [Calc exact, illustrant la Proposition N].
Pour chacun des 22 rapports spéciaux (les seuls points admissibles de F1 ayant des appariements non maximaux) :
 - noyaux non maximaux réalisés : on vérifie qu'ils sont tous égaux à V' = <1_A, 1_B, X> (rang 3) ;
 - factorisation universelle pour V' : F' = P_A / pgcd(P_A, P_B) (cas univarié) ; on vérifie F' = T(x^u) ;
 - (H) pour V' est triviale (π_v = identité sur les exposants) ;
 - dim(Im Θ_{F',G'} + <τ_A,τ_B>) = 4 > 3 = dim V' : l'égalité échoue, donc (Max_σ') est nécessaire en ce point."""
import itertools
from fractions import Fraction as Fr
from pathlib import Path
DEPS = Path(__file__).resolve().parent / "deps"
NT = {}; exec(open(DEPS / "noyau_theta.py").read().split('if __name__ == "__main__":')[0], NT)
Pol, divmod_exact = NT["Pol"], NT["divmod_exact"]
KI = (1,1,2,3,3,4,5,5,6); KX = (-6,-5,-3,-2,-1,-1,0,0,1,2,4,5)
R = set()
for k in KX:
    for m in KI + (0,): R |= {Fr(m - k), Fr(-m - k)}
for k, k2 in itertools.combinations_with_replacement(KX, 2): R.add(Fr(-(k + k2), 2))
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
def pgcd(P, Q):
    import sympy as sp; x = sp.symbols('x')
    e = lambda p: sum(c*x**k for k, c in p.d.items())
    g = sp.Poly(sp.gcd(e(P), e(Q)), x)
    return Pol({m[0]: int(c) for m, c in g.terms()})
lignes = []
for t in sorted(R):
    u, c = t.denominator, t.numerator
    A = [0, u, 3*u, 6*u, c, c+u, c+5*u]; B = [0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u]
    if len(set(A)) < 7 or len(set(B)) < 7 or canon(A) == canon(B): continue
    A = sorted(a - min(A) for a in A); B = sorted(b - min(B) for b in B)
    noy = [NT["nullspace"](rows, 14) for rows in NT["noyaux_sigma"](A, B)]
    dmax = max(len(N) for N in noy); nonmax = [N for N in noy if len(N) < dmax]
    X = [Fr(a) for a in A] + [Fr(b) for b in B]; one = [Fr(1)]*7 + [Fr(0)]*7; oneB = [Fr(0)]*7 + [Fr(1)]*7
    Vp = [one, oneB, X]
    tous_egaux = all(NT["rank"](N + Vp, 14) == 3 and len(N) == 3 for N in nonmax)
    PA = Pol({a: 1 for a in A}); PB = Pol({b: 1 for b in B})
    G = pgcd(PA, PB); F = divmod_exact(PA, G)
    if F is None: F = divmod_exact(PA, G*(-1)); G = G*(-1)
    Tu = Pol({0: 1, 2*u: -1, 3*u: 1})
    estT = (F == Tu) or (F == Tu*(-1))
    e = NT["etude"](F, G); img = e["img"]; pb = e["ptsB"]
    if [v - pb[0] for v in pb] != [b - B[0] for b in B]: img = [row[:7] + [-v for v in reversed(row[7:])] for row in img]
    d = NT["rank"](img + [one, oneB], 14)
    lignes.append(f"t={str(t):6s} : appariements non maximaux {len(nonmax):5d}, tous de noyau V' (rang 3) : {tous_egaux} ; "
                  f"F' = T(x^u) : {estT} ; dim(Im+τ) = {d} > 3 : {d > 3}")
Path("sortie_necessite_instances.txt").write_text("\n".join(lignes) + "\n"); print("\n".join(lignes))
