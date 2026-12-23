#!/usr/bin/env python3
"""[Contre-exemple] à « égalité sans maximalité » dans le Théorème 3′ : F1 au rapport spécial t = 7, (u,c) = (1,7).
On prend un appariement sigma' réalisé de rang 3 (noyau V' = <1_A, 1_B, X>, non maximal : contenu dans le plan de F1).
Factorisation universelle pour V' : P_U = X0·P_A(X2), P_V = X1·P_B(X2) (dans Z[Λ'], Λ' de rang 3) ;
pgcd = G = pgcd(P_A,P_B), F_U = P_A/G. (H) en v : π_v = identité sur les exposants -> trivialement vérifiée.
Conclusion (i) : V' ⊂ Im Θ + <τ> ; on montre que Im Θ + <τ> est de dimension 4 = plan de F1 ≠ V' (dim 3)."""
# v2 (verrouillage) : chemins relatifs (dossier deps/), aucune dépendance à l'environnement de travail.
from pathlib import Path as _P
DEPS = _P(__file__).resolve().parent / 'deps'

import sys, itertools
from fractions import Fraction as Fr
src = open(DEPS / 'noyau_theta.py').read().split('if __name__ == "__main__":')[0]; NT = {}; exec(src, NT)
Pol = NT["Pol"]; divmod_exact = NT["divmod_exact"]
u, c = 1, 7
A = sorted([0, u, 3*u, 6*u, c, c+u, c+5*u]); B = sorted([0, 3*u, 5*u, 6*u, c, c+4*u, c+5*u])
PA = Pol({a: 1 for a in A}); PB = Pol({b: 1 for b in B})
T = Pol({0: 1, 2: -1, 3: 1}); G = divmod_exact(PA, T); assert G is not None
# v2 : l'assertion de v1 se terminait par « or True » (toujours vraie). Contrôle effectif :
PBc = T.rev()*G
def _norm(P):
    m = min(P.d); return {k - m: v for k, v in P.d.items()}
assert _norm(PBc) == _norm(PB) or _norm(PBc.rev()) == _norm(PB), 'T#·G ne redonne pas B (à translation/réflexion près)'
print('contrôle : T#·G = P_B à translation/réflexion près : OK')
# appariements réalisés et leurs noyaux
noy = [NT["nullspace"](rows, 14) for rows in NT["noyaux_sigma"](A, B)]
dims = sorted({len(N) for N in noy}); print("dimensions des noyaux réalisés :", dims)
Vp = next(N for N in noy if len(N) == 3)
X = [Fr(a) for a in A] + [Fr(b) for b in B]; one = [Fr(1)]*7 + [Fr(0)]*7; oneB = [Fr(0)]*7 + [Fr(1)]*7
print("V' = <1_A,1_B,X> :", NT["rank"](Vp + [one, oneB, X], 14) == 3)
e = NT["etude"](T, G)
img = e["img"]; pb = e["ptsB"]
Bref = [v - pb[0] for v in pb]; Bc = [v - B[0] for v in B]
if Bref != Bc: img = [row[:7] + [-v for v in reversed(row[7:])] for row in img]
dimIm = NT["rank"](img + [one, oneB], 14)
print("dim(Im Θ + <τ_A,τ_B>) =", dimIm, "; contient V' :", all(NT["in_span"](v, img + [one, oneB], 14) for v in Vp))
print("=> égalité Im Θ + τ = V' :", dimIm == 3, "  (attendu : False ; établit la NON-SUPPRESSIBILITÉ de (Max_σ) dans le théorème général, pas sa nécessité dans chaque instance)")
