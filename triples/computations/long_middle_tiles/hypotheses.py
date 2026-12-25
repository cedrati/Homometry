"""Note 24: for each long-middle pair, the hypotheses of Schinzel's theorem, and whether the tile divides both ends."""
import sys
from math import gcd as igcd
from sympy import Poly, symbols, gcd, div, quo, factor_list
y=symbols('y'); W=12
def poly(s): return Poly(sum(y**i for i,c in enumerate(s) if c=='1'),y)
def rev(p): return Poly(list(reversed(p.all_coeffs())),y)
def mults(p):
    c,f=factor_list(p.as_expr()); return [e for _,e in f]
stat={'pairs':0,'tile divides both ends':0,'c = +-d':0,'maybe Capellian':0}
for line in open(sys.argv[1]):
    m,a,b=line.split(); A,B=poly(a),poly(b); N=len(a)-1
    c=(Poly(1-y,y)*A).all_coeffs()[::-1]
    al=Poly(sum(c[i]*y**i for i in range(W+1)),y); be=Poly(sum(c[i]*y**(i-(N-W)) for i in range(N-W,N+2)),y)
    while be.eval(0)==0: be=quo(be,Poly(y,y))
    g=gcd(al,be); a1=quo(al,g); b1=quo(be,g)
    P=min((quo(A,gcd(A,Bo)) for Bo in (B,rev(B))),key=lambda p:p.degree())
    stat['pairs']+=1; stat['tile divides both ends']+=div(g,P)[1].is_zero
    d,cc=a1,rev(b1)
    two=sum(1 for x in a1.all_coeffs() if x)+sum(1 for x in b1.all_coeffs() if x)==2
    if cc==d or cc==-d: stat["c = +-d"]+=1; stat["of which F has 2 terms"]=stat.get("of which F has 2 terms",0)+two
    e=0
    for z in mults(a1)+mults(b1): e=igcd(e,z)
    if e!=1: stat["maybe Capellian"]+=1; stat["of which F has 2 terms (C)"]=stat.get("of which F has 2 terms (C)",0)+two
print(sys.argv[1],stat)
