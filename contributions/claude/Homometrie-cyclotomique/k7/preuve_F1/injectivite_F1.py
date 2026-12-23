#!/usr/bin/env python3
"""[D, vérification symbolique finie] Fibres de F1 : si Δ(u',c') = Δ(u,c) pour un paramètre (u,c) GÉNÉRIQUE,
alors (u',c') est dans l'orbite du groupe d'ordre 4.
Formes linéaires α u + β c à coefficients entiers. Pour (u,c) générique, les 21 classes ± de Δ(u,c) sont :
 internes  u·{1,1,2,3,3,4,5,5,6}            (doublées : u, 3u, 5u)
 croisées  c + u·{-6,-5,-3,-2,-1,-1,0,0,1,2,4,5}   (doublées : c - u, c)
Les classes doublées D2(u,c) = {u, 3u, 5u, c-u, c} (au signe près) sont un invariant de Δ.
On énumère les 5!·2^5 = 3840 bijections signées D2(u',c') -> D2(u,c) ; chacune impose 5 relations linéaires
(α'u' + β'c') = ±(αu + βc). On cherche les solutions u' = a u + b c, c' = d u + e c valables IDENTIQUEMENT (formes),
puis on vérifie que Δ entier coïncide. Les bijections cohérentes seulement sur une droite c = r u donnent des
rapports spéciaux r (finis), à traiter à part."""
import itertools, sympy as sp
u, c, a, b, d, e = sp.symbols('u c a b d e')
Up, Cp = a*u + b*c, d*u + e*c
def D2(U, C): return [U, 3*U, 5*U, C - U, C]
def Delta(U, C):
    I = [k*U for k in (1,1,2,3,3,4,5,5,6)]
    X = [C + k*U for k in (-6,-5,-3,-2,-1,-1,0,0,1,2,4,5)]
    return I + X
def canon_multiset(L):
    # forme ± canonique : signe tel que le premier coefficient non nul (u puis c) soit positif
    out = []
    for f in L:
        f = sp.expand(f); cu, cc = f.coeff(u), f.coeff(c)
        s = 1 if (cu > 0 or (cu == 0 and cc > 0)) else -1
        out.append((s*cu, s*cc))
    return sorted(out)
target = D2(u, c); src = D2(Up, Cp)
identites = set(); speciaux = set()
for perm in itertools.permutations(range(5)):
    for signs in itertools.product((1, -1), repeat=5):
        eqs = []
        for i in range(5):
            diff = sp.expand(src[i] - signs[i]*target[perm[i]])
            eqs += [diff.coeff(u), diff.coeff(c)]
        sol = sp.solve(eqs, [a, b, d, e], dict=True)
        if sol:
            s = sol[0]
            if all(v in s for v in (a, b, d, e)):
                identites.add((s[a], s[b], s[d], s[e]))
        else:
            # cohérence seulement sur une droite c = r u ? on résout avec c = r u
            pass
print("solutions formelles (u',c') = (a u + b c, d u + e c) compatibles avec les classes doublées :")
ok = []
for (A_, B_, D_, E_) in sorted(identites):
    U2, C2 = A_*u + B_*c, D_*u + E_*c
    good = canon_multiset(Delta(U2, C2)) == canon_multiset(Delta(u, c))
    print(f"   u' = {sp.expand(U2)}, c' = {sp.expand(C2)}  -> Δ complet identique : {good}")
    if good: ok.append((U2, C2))
print("nombre de transformations formelles préservant Δ :", len(ok))
