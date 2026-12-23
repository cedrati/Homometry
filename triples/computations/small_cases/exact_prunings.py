# Exact replacement of the modular test: for each pruning, find polynomials c_i with sum c_i*(row i) = (0,0,0,0,D), D != 0.
# Then list the rays inside the cone on which D vanishes: only there can the pruning fail.
import re,sys
from itertools import combinations
from collections import defaultdict
from math import gcd
def cl(p): return {k:v for k,v in p.items() if v}
def add(p,q,c=1):
    r=defaultdict(int,p)
    for k,v in q.items(): r[k]+=c*v
    return cl(r)
def mul(p,q):
    r=defaultdict(int)
    for a,x in p.items():
        for b,y in q.items(): r[a[0]+b[0],a[1]+b[1]]+=x*y
    return cl(r)
def det(M):
    if not M: return {(0,0):1}
    r={}
    for j in range(len(M)):
        if M[0][j]: r=add(r,mul(M[0][j],det([x[:j]+x[j+1:] for x in M[1:]])),(-1)**j)
    return r
L=open('prunings.txt').read().split('PRUNE cone ')[1:]
fam=[re.findall(r'\((-?\d+) (-?\d+) \)',l) for l in open(sys.argv[1])]
fam=[[tuple(map(int,x)) for x in f] for f in fam]
out=set(); mt=0
for l in L:
    z=l.split('\n'); c=list(map(int,z[0].split())); d1,d2=c[:2],c[2:]
    N=tuple(map(int,z[1].split()[1:])); t=list(map(int,z[2].split()[1:])); tr=[(t[i],(t[i+1],t[i+2]),(t[i+3],t[i+4])) for i in range(0,len(t),5)]
    pts=lambda s:[tuple(map(int,x)) for x in zip(*[iter(s.split()[1:])]*2)]
    A,B,M=map(lambda s:list(dict.fromkeys(pts(s))),z[3:6])
    sub=lambda x,y:(x[0]-y[0],x[1]-y[1]); plus=lambda x,y:(x[0]+y[0],x[1]+y[1])
    val=lambda x:(x[0]*(d1[0]+d2[0])+x[1]*(d1[1]+d2[1]))
    rows=[]
    for m in M:
        row=[]
        for s,X in((1,A),(-1,B)):
            S=defaultdict(int);Sp=defaultdict(int);XS=set(X)
            for c_ in X:
                o=sub(m,c_)
                if val(o)>=0 and sub(N,o) in XS: S[(-c_[0],-c_[1])]+=s; Sp[(-o[0],-o[1])]+=s
            row+=[cl(S),cl(Sp)]
        u=sub(N,m);T=defaultdict(int)
        # exact x-slice of <T>+<T°> summed over both orders of the gaps
        for w,p,q in tr:
            for a,b in((p,q),(q,p)):
                # oriented triple with gaps a,b: exponents (x,y) for the 6 ordered triples (reference point, +u, +v)
                for f,g_ in((a,plus(a,b)),(plus(a,b),a),((-a[0],-a[1]),b),(b,(-a[0],-a[1])),((-a[0]-b[0],-a[1]-b[1]),(-b[0],-b[1])),((-b[0],-b[1]),(-a[0]-b[0],-a[1]-b[1]))):
                    if f==u: T[g_]+=w
        rows.append(row+[cl(T)])
    ok=None
    for r in range(0,5):
        for R in combinations(range(len(rows)),r+1):
            if len(rows)-1 not in R: continue
            for C in combinations(range(4),r):
                co=[det([[rows[i][k] for k in C] for i in R if i!=h]) for h in R]; co=[{k:v*(-1)**j for k,v in x.items()} for j,x in enumerate(co)]
                if not any(co): continue
                tot=[{} for _ in range(5)]
                for x,i in zip(co,R):
                    for k in range(5): tot[k]=add(tot[k],mul(x,rows[i][k]))
                if not any(tot[:4]) and tot[4]: ok=(r+1,tot[4]);break
            if ok:break
        if ok:break
    if not ok: print('NO CERTIFICATE',l[:80]);sys.exit(1)
    mt=max(mt,ok[0]);D=ok[1];K=list(D); ds=set()
    for a,b in combinations(K,2):
        e=sub(a,b);d=(-e[1],e[0]);g=gcd(*d);d=(d[0]//g,d[1]//g)
        if d[0]<0 or(d[0]==0 and d[1]<0):d=(-d[0],-d[1])
        if (d1[0]*d[1]-d1[1]*d[0])*(d[0]*d2[1]-d[1]*d2[0])>0 and d[0]>=0 and d[1]>=0:ds.add(d)
    fi=[i+1 for i,f in enumerate(fam) if [x[1] for x in tr]==f[0::2] and [x[2] for x in tr]==f[1::2]]
    assert len(fi)==1,fi
    for d in ds:
        v=defaultdict(int)
        for k,x in D.items(): v[k[0]*d[0]+k[1]*d[1]]+=x
        if not any(v.values()): out.add((fi[0],)+d)
print('prunings',len(L),'all with an exact certificate; at most',mt,'equations; extra rays',len(out),file=sys.stderr)
fi=0
for l in open('cones.txt'):
    if l.startswith('FAMILY'): fi+=1
    m=re.match(r'   ray \((\d+),(\d+)\)',l)
    if m: out.add((fi,int(m[1]),int(m[2])))
for x in sorted(out): print(*x)
