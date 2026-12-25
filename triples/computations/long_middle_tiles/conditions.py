# 1) candidates b with W_b = +-W_P ; 2) s=0 => l multiple of 3 ; 3) edge conditions, on the 158 pairs
from collections import Counter
from sympy import symbols, expand, Poly, div
x,y=symbols('x y')
def W(c):
    b=lambda t:sum(a*t**i for i,a in enumerate(c)); d=len(c)-1
    E=expand((b(x)*b(y)*b(1/(x*y))-b(1/x)*b(1/y)*b(x*y))*(x*y)**d); D=expand((1-x)*(1-y)*(x*y-1))
    q,r=div(Poly(E,x,y),Poly(D,x,y)); assert r.is_zero; return sum(abs(k) for k in q.coeffs())
print('norm W:',{c:W(c) for c in ((1,0,-1,1),(1,-1,-2,1))})
def T(s):
    p=[i for i,c in enumerate(s) if c=='1'];C=Counter()
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            for k in range(j+1,len(p)):
                a,b=p[j]-p[i],p[k]-p[j];C[(min(a,b),max(a,b))]+=1
    return C
st=Counter(); bad=0
for line in open('pairs_middle34.txt'):
    m,a,b=line.split(); U=T(a)-T(b); V=T(b)-T(a); N=len(a)-1
    l=sum(c for t,c in U.items() if sum(t)>=30); s=int(m)-l
    l2=sum(c for t,c in V.items() if sum(t)>=30); st['l same both sides']+=l==l2
    if s==0: st['s=0']+=1; st['s=0, l mult of 3']+=l%3==0
    # edge {u,v} of a long triple (p,q): long sides N-u, N-v
    deg=Counter();sm=Counter();rf=Counter();ln=Counter()
    for X,sg in ((U,1),(V,-1)):
        for (p,q),c in X.items():
            if p+q>=30:
                u,v=N-p-q,N-q; deg[u]+=sg*c;deg[v]+=sg*c;sm[u+v]+=c;rf[2*u-v]+=c;rf[2*v-u]+=c;ln[p]+=sg*c
            else:
                for k in (p,q,p+q): ln[k]+=sg*c
    ok=not any(deg.values()) and all(c%2==0 for c in sm.values()) and all(c%2==0 for c in rf.values()) and not any(ln.values()); st['conditions hold']+=ok; st['pairs']+=1
print(dict(st))
