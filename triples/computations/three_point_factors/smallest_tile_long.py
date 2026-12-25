# Is there another P with norm(W)=6 ? Then W = s * orbit of (x/y)^a, deg P = 2a+1, P - P* = +-(y^(a+1)-y^a). Slices fix all coefficients but one.
from collections import Counter
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'smallest_tile.py')).read().split('bad=0')[0])
def orbit(a): return {(a,-a):1,(-a,a):1,(2*a,a):1,(a,2*a):1,(-2*a,-a):1,(-a,-2*a):1}
def mul(f,g):
    r=Counter()
    for (a,b),u in f.items():
        for (c,d),v in g.items(): r[a+c,b+d]+=u*v
    return {k:v for k,v in r.items() if v}
D=mul(mul({(0,0):1,(1,0):-1},{(0,0):1,(0,1):-1}),{(0,0):1,(-1,-1):-1})
def U(p):
    a=cube({i:c for i,c in enumerate(p) if c});r=Counter(a)
    for (i,j),v in a.items(): r[-i,-j]-=v
    return {k:v for k,v in r.items() if v}
for a in range(1,16):
    n=2*a+1;hits=[]
    for s in(1,-1):
        T={k:s*v for k,v in mul(orbit(a),D).items()}
        # c_j for j<a : slice x^(n-j) must equal S_j (P-P*), S_j = sum c_i c_(j-i) y^-i
        top={j:v for (i,j),v in T.items() if i==n}   # = P-P* 
        c=[1];ok=True
        for j in range(1,a):
            sl={k:v for (i,k),v in T.items() if i==n-j}
            # lowest y-exponent gives c_j
            lo=a-j; val=sl.get(lo,0)*1; base=top[a]
            c.append(val//base if val%base==0 else None)
            if c[-1] is None: ok=False;break
        if not ok: continue
        for b in range(-60,61):
            P=c+[b,b+top[a+1]]+c[::-1]
            if U(P)==T: hits.append(P)
    print(a,hits,end='; ')
print()
