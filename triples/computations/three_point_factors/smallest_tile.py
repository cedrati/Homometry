# W_P = -(<P> - <P°>)/((1-x)(1-y)(1-z)), xyz=1 : exact division for every P ; norm of W_P
from itertools import product
from collections import Counter,defaultdict
def cube(p):
    r=Counter()
    for a,u in p.items():
        for b,v in p.items():
            for c,w in p.items(): r[a-c,b-c]+=u*v*w
    return r
def divx(f,ax): # divide by (1-monomial ax)
    g=dict(f);lines=defaultdict(list)
    out={}
    dx,dy=ax
    f={k:v for k,v in f.items() if v}
    if not f: return {}
    key=lambda k:(k[0]*dy-k[1]*dx)
    for k in f: lines[key(k)].append(k)
    for L in lines.values():
        t=lambda k:(k[0]*dx+k[1]*dy)
        L.sort(key=t);s=0;k=L[0];end=L[-1]
        while True:
            s+=f.get(k,0)
            if s: out[k]=s
            if k==end: break
            k=(k[0]+dx,k[1]+dy)
        if s: return None
    return out
def W(co):
    p={i:c for i,c in enumerate(co) if c};a=cube(p);b=Counter({(-i,-j):v for (i,j),v in a.items()});a.subtract(b)
    f=dict(a)
    for ax in((1,0),(0,1),(-1,-1)):
        f=divx(f,ax)
        if f is None: return None
    return f
bad=0;R=defaultdict(list);tot=0
for n,C in((2,3),(3,3),(4,2),(5,2),(6,1),(7,1),(8,1)):
    for mid in product(range(-C,C+1),repeat=n-1):
        co=(1,)+mid+(1,)
        if co==co[::-1]: continue
        if co>co[::-1]: continue
        w=W(co);tot+=1
        if w is None: bad+=1;continue
        R[sum(map(abs,w.values()))].append((sum(co),co))
print('polynomials',tot,'not divisible',bad)
for k in sorted(R)[:8]: print('norm of W',k,'count',len(R[k]),R[k][:6])
