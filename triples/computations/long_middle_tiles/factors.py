"""Note 24: factors of the long parts of the three candidates. W must be a product of factors invariant under all permutations of x, y, z = 1/(xy)."""
from sympy import symbols, factor_list, Poly, expand, cancel, together, fraction
x,y=symbols('x y')
def g(s):
    r,b=s.split('|'); P=lambda t:sum(x**u*y**v+x**v*y**u for u,v in (map(int,e.split('-')) for e in t.split()))
    return expand(P(r)-P(b))
S={"l=5 s=2, the family":"0-4 1-3 3-7 6-10 7-9|0-7 1-9 3-4 3-10 6-7",
   "l=5 s=2, other":"0-13 1-12 3-16 4-15 7-9|0-7 1-15 3-4 9-16 12-13",
   "l=6 s=1":"0-1 0-1 3-16 4-15 7-9 12-13|0-7 0-13 1-12 1-15 3-4 9-16"}
for k,s in S.items():
    c,f=factor_list(g(s)); print(k,c)
    for h,e in f:
        P=Poly(h,x,y); print('   ',e,h,'| norm',sum(abs(a) for a in P.coeffs()))
        # is the factor invariant (up to a monomial and a sign) under x->y->z, z=1/(xy)?
        def norm(q):
            n,d=fraction(together(q)); n=Poly(expand(n),x,y); m=[min(t[i] for t in n.monoms()) for i in (0,1)]
            r=expand(n.as_expr()/(x**m[0]*y**m[1])); return r
        h0=norm(h); inv=[norm(h.subs({x:a,y:b},simultaneous=True)) for a,b in ((y,x),(x,1/(x*y)),(1/x,1/y))]
        print('       invariant under swap, x<->z type, inversion:',[expand(h0-i)==0 or expand(h0+i)==0 for i in inv])
