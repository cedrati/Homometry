"""Note 24, section 5: products of factors of g that are invariant under the permutations of x, y, z = 1/(xy)."""
# Which products of irreducible factors of g are invariant (up to sign and a monomial) under all permutations of x, y, z = 1/(xy)?
from itertools import product
from sympy import symbols, factor_list, Poly, expand, together, fraction
x,y=symbols('x y')
def g(s):
    r,b=s.split('|'); P=lambda t:sum(x**u*y**v+x**v*y**u for u,v in (map(int,e.split('-')) for e in t.split()))
    return expand(P(r)-P(b))
def nrm(q):
    n,d=fraction(together(q)); n=Poly(expand(n),x,y); m=[min(t[i] for t in n.monoms()) for i in (0,1)]
    n=Poly(expand(n.as_expr()/(x**m[0]*y**m[1])),x,y); c=n.coeffs()[0]; return expand(n.as_expr()/c*(1 if c>0 else 1))
def inv(h):
    h0=nrm(h); ok=True
    for a,b in ((y,x),(1/(x*y),y)):   # these two generate the permutations of x, y, z
        h1=nrm(h.subs({x:a,y:b},simultaneous=True))
        ok&=expand(h0-h1)==0 or expand(h0+h1)==0
    return ok
S={'family':"0-4 1-3 3-7 6-10 7-9|0-7 1-9 3-4 3-10 6-7",'l5s2 other':"0-13 1-12 3-16 4-15 7-9|0-7 1-15 3-4 9-16 12-13",
   'l6s1':"0-1 0-1 3-16 4-15 7-9 12-13|0-7 0-13 1-12 1-15 3-4 9-16"}
for k,s in S.items():
    c,f=factor_list(g(s)); found=[]
    for e in product(*[range(m+1) for _,m in f]):
        if not any(e): continue
        h=1
        for (q,_),n in zip(f,e): h*=q**n
        if inv(expand(h)): found.append(' * '.join(f'({q})^{n}' if n>1 else f'({q})' for (q,_),n in zip(f,e) if n))
    print(k,'| invariant products:',found if found else 'none')
