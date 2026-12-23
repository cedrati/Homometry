import re
from collections import Counter,defaultdict
from itertools import product
from sympy import Poly,symbols,factor_list
z=symbols('z')
def br(c): # <P>-<P°>, l1 norm /12 ; c: dict exp->coef
    I=list(c.items()); r=defaultdict(int)
    for a,x in I:
        for b,y in I:
            for d,w in I: r[(a-d,b-d)]+=x*y*w; r[(d-a,d-b)]-=x*y*w
    return sum(map(abs,r.values()))/12
def dic(p): return {m[0]:int(c) for m,c in p.terms()}
def rec(p): return Poly(p.all_coeffs()[::-1],z)
def sym(p): r=rec(p); return r==p or r==-p
res=defaultdict(Counter); ex={}; tot=Counter()
for l in open('pairs.txt'):
    m=re.match(r'N=(\d+) n=(\d+) m=(\d+) A=([\d ]+)B=([\d ]+)',l)
    if not m: continue
    N,n,k=map(int,m.groups()[:3]); A,B=[list(map(int,x.split())) for x in m.groups()[3:]]
    pa=Poly({(x,):1 for x in A},z);pb=Poly({(x,):1 for x in B},z)
    f=[(Poly(g,z),e) for g,e in factor_list(pa.as_expr(),z)[1]]
    S=[(g,e) for g,e in f if sym(g)]; W=[(g,e) for g,e in f if not sym(g)]
    ca={}
    # splits: every factor of A is kept or reversed in B; symmetric ones go anywhere
    best=None;alls=set()
    for w in product(*[range(e+1) for _,e in W]):
        P=Poly(1,z);Q=Poly(1,z)
        for (g,e),i in zip(W,w): P*=g**i;Q*=g**(e-i)
        T=P*rec(Q)
        for g,e in S: T*=g**e
        if not(T==pb or T==-pb or rec(T)==pb or rec(T)==-pb): continue
        for s in product(*[range(e+1) for _,e in S]):
            P2,Q2=P,Q
            for (g,e),i in zip(S,s): P2*=g**i;Q2*=g**(e-i)
            t=tuple(sorted((br(dic(P2)),br(dic(Q2)))));
            if t[0]==0: continue
            alls.add((t[0]*t[1],t,str(sorted(dic(P2).items())),str(sorted(dic(Q2).items()))))
    if not alls: print('NO SPLIT',l);continue
    b=min(alls); tot[n,k]+=1; res[n,k][b[1]]+=1
    if (n,k,b[1]) not in ex: ex[n,k,b[1]]=(A,B,b[2],b[3])
for k in sorted(res): print(k,tot[k],dict(res[k].most_common(8)))
for k in sorted(ex):
    if k[1]<=7 and res[k[0],k[1]][k[2]]>0: print(k,ex[k])
