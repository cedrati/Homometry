#!/usr/bin/env python3
"""Axe 3 — contrôles exacts des deux lemmes élémentaires :
 (L-a) a(y)^2 - y b(y)^2 = Φ7(y), avec a = (1+y)(1+y^2), b = 1+y+y^2 ;
 (L-b) a et b sont premiers entre eux ; a(1/y) = y^-3 a(y), b(1/y) = y^-2 b(y) (réciprocité) ;
 (L-c) S(y, y^4) = Φ7(y).
Et contrôle PARI (u <= 30, |c| <= 300, pgcd = 1, admissible) : facteurs réciproques de S(x^u,x^c) = gcd(S, S^#)."""
import sympy as sp, math, cypari2
y = sp.symbols('y'); a = (1+y)*(1+y**2); b = 1+y+y**2
print("(L-a)", sp.expand(a**2 - y*b**2 - sp.cyclotomic_poly(7, y)) == 0)
print("(L-b) pgcd(a,b) =", sp.gcd(a, b), "; a réciproque :", sp.expand(y**3*a.subs(y, 1/y) - a) == 0, "; b réciproque :", sp.expand(y**2*b.subs(y, 1/y) - b) == 0)
print("(L-c)", sp.expand(a + y**4*b - sp.cyclotomic_poly(7, y)) == 0)
pari = cypari2.Pari(); bad = []; n = 0
def canon(S): return min(tuple(sorted(s*v - min(s*w for w in S) for v in S)) for s in (1, -1))
for u in range(1, 31):
    for c in range(-300, 301):
        if math.gcd(u, abs(c)) != 1: continue
        A = [0,u,3*u,6*u,c,c+u,c+5*u]; B = [0,3*u,5*u,6*u,c,c+4*u,c+5*u]
        if len(set(A)) < 7 or len(set(B)) < 7 or canon(A) == canon(B): continue
        sh = -min(0, c)
        f = pari(f"(1+x^{u})*(1+x^{2*u})*x^{sh} + x^{c+sh}*(1+x^{u}+x^{2*u})")
        g = pari.gcd(f, pari.polrecip(f)); n += 1
        attendu = pari("polcyclo(7)") if (c - 4*u) % 7 == 0 else pari(1)
        if pari.poldegree(g) != pari.poldegree(attendu) or (pari.poldegree(g) > 0 and pari.gcd(g, attendu) != g / pari.pollead(g)):
            bad.append((u, c, str(g)))
print(f"contrôle gcd(S, S#) sur {n} couples admissibles : écarts = {len(bad)} {bad[:5]}")
