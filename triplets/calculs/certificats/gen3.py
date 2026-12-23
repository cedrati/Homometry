# Certificat pour Lean : 12 longueurs (A : p0<=q0.. ranges par somme decroissante ; B idem). Regles : inf, com, side, par.
import sys,json,time
T0=time.time()
from fractions import Fraction as Q
from math import lcm
import numpy as np
from scipy.optimize import linprog
sys.setrecursionlimit(10000)
m=int(sys.argv[1]);W=4*m
def u(i):v=[0]*W;v[i]=1;return v
def ad(a,b,s=1):return [x+s*y for x,y in zip(a,b)]
p=[u(2*i) for i in range(2*m)];q=[u(2*i+1) for i in range(2*m)];S=[ad(a,b) for a,b in zip(p,q)]
side=[x for i in range(2*m) for x in(p[i],q[i],S[i])];SA,SB=side[:3*m],side[3*m:]
V=[x for i in range(2*m) for x in(ad(S[i],p[i]),ad(S[i],q[i]),ad(q[i],p[i],-1))]
N=[ad(q[i],p[i],-1) for i in range(2*m)]+[ad(S[i],S[i+1],-1) for i in range(2*m-1) if i!=m-1];P=p
def rref(rows,w):
    M=[list(map(Q,r)) for r in rows];pv=[];r=0
    for c in range(w):
        k=next((i for i in range(r,len(M)) if M[i][c]),None)
        if k is None:continue
        M[r],M[k]=M[k],M[r];v=M[r][c];M[r]=[x/v for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                z=M[i][c];M[i]=[x-z*y if y else x for x,y in zip(M[i],M[r])]
        pv.append(c);r+=1
    return M[:r],pv
def solve(cols,t): # combinaison des colonnes = t (variables libres = 0) ou None
    k=len(cols);h=len(t);M,pv=rref([[cols[i][c] for i in range(k)]+[t[c]] for c in range(h)],k+1)
    if k in pv:return None
    l=[Q(0)]*k
    for i,c in enumerate(pv):l[c]=M[i][k]
    return l
def ints(l):
    k=lcm(*[x.denominator for x in l]) if l else 1;return k,[int(x*k) for x in l]
memo={}
def farkas(E,key):
    if key in memo:return memo[key]
    R=[list(r) for r in key];c=R+N+P;nr=len(R);G=len(c)
    A=np.array([[float(f[i]) for f in c] for i in range(W)]+[[0]*(nr+len(N))+[1]*len(P)]);b=[0]*W+[1]
    r=linprog([0]*nr+[1]*(len(N)+len(P)),A_eq=A,b_eq=b,bounds=[(None,None)]*nr+[(0,None)]*(len(N)+len(P)),method='highs-ds')
    if r.status==2:memo[key]=None;return None
    assert r.status==0,r
    sp=[j for j in range(nr,G) if r.x[j]>1e-9]
    use=list(range(nr))+sp
    l=solve([list(c[j])+[1 if j>=nr+len(N) else 0] for j in use],[0]*W+[1]);assert l is not None
    d=dict(zip(use,l));assert all(d[j]>=0 for j in sp)
    memo[key]={j-nr:d[j] for j in sp if d[j]};return memo[key]
def norm(E):
    M,pv=rref(E,W);return tuple(tuple(r) for r in M),pv
def red(f,key,pv):
    f=list(map(Q,f))
    for r,c in zip(key,pv):
        if f[c]:z=f[c];f=[x-z*y for x,y in zip(f,r)]
    return tuple(f)
stats={}
def prf(E,t):
    k,z=ints(solve(E,t) if any(t) else [Q(0)]*len(E));return [k,z]
def ext(key,pv,f):
    f=red(f,key,pv)
    c=next((i for i in range(W) if f[i]),None)
    if c is None:return key,pv
    z=f[c];f=tuple(x/z if x else x for x in f)
    R=[(tuple(x-r[c]*y if y else x for x,y in zip(r,f)) if r[c] else r) for r in key]
    k=sorted(list(zip(pv,R))+[(c,f)]);return tuple(r for _,r in k),[c for c,_ in k]
def com(key,pv):
    for i in range(m):
        for j in range(m,2*m):
          for sw in(0,1):
            a,b=ad(p[i],(p,q)[sw][j],-1),ad(q[i],(q,p)[sw][j],-1)
            if not any(red(a,key,pv)) and not any(red(b,key,pv)):return (2*(i*m+j-m)+sw,a,b)
def leaf(st,f):
    key,pv=ext(*st,f) if f else st
    c=com(key,pv)
    if c:return ('com',c),key,pv
    mu=farkas(None,key)
    return (('inf',mu) if mu is not None else None),key,pv
def emit(E,lf):
    if lf[0]=='com':return ['com',lf[1][0],prf(E,lf[1][1]),prf(E,lf[1][2])]
    mu=lf[1];t=[Q(0)]*W
    for j,c in mu.items():t=[x-c*y for x,y in zip(t,(N+P)[j])]
    k,z=ints(solve(E,t)+[mu.get(j,Q(0)) for j in range(len(N)+len(P))]);a=len(E)
    return ['inf',z[:a],z[a:a+len(N)],z[a+len(N):]]
def build(E,L,depth=0):
    lf,key,pv=L
    if lf:stats[lf[0]]=stats.get(lf[0],0)+1;return emit(E,lf)
    st=(key,pv)
    ra=[red(f,key,pv) for f in SA];rb=[red(f,key,pv) for f in SB];cand=[]
    for v in dict.fromkeys(ra+rb):
        a=[i for i in range(3*m) if ra[i]==v];b=[i for i in range(3*m) if rb[i]==v]
        if len(a)>len(b):cand.append((0,a,b))
        elif len(b)>len(a):cand.append((1,b,a))
    best=None
    if cand:
        for d,a,b in cand:
            X,Y=(SA,SB) if d==0 else (SB,SA);res=[]
            for j in range(3*m):
                if j in b:continue
                f=ad(X[a[0]],Y[j],-1);res.append((f,leaf(st,f)))
            sc=(sum(r[1][0] is None for r in res),len(res))
            if best is None or sc<best[0]:best=(sc,('side',d,a,b),res)
            if sc[0]<=0:break
    else:
        rv=[red(f,key,pv) for f in V]
        for v in dict.fromkeys(rv):
            g=[i for i in range(6*m) if rv[i]==v]
            if not any(v) or len(g)%2==0:continue
            fs=[V[g[0]]]+[ad(V[g[0]],V[j],-1) for j in range(6*m) if j not in g];res=[(f,leaf(st,f)) for f in fs]
            sc=(sum(r[1][0] is None for r in res),len(res))
            if best is None or sc<best[0]:best=(sc,('par',g),res)
            if sc[0]==0:break
        if best is None:print("SOLUTION",[list(map(str,r)) for r in key]);sys.exit()
    if depth<4:print(' '*depth,best[1][0],best[0],len(memo),round(time.time()-T0),file=sys.stderr,flush=True)
    stats[best[1][0]]=stats.get(best[1][0],0)+1
    h=best[1]
    if h[0]=='side':
        _,d,a,b=h;X,Y=(SA,SB) if d==0 else (SB,SA);x=X[a[0]]
        h=('side',d,a[0],[[i,*prf(E,ad(x,X[i],-1))] for i in a],[[i,*prf(E,ad(x,Y[i],-1))] for i in b])
    else:g=h[1];h=('par',g[0],[[i,*prf(E,ad(V[g[0]],V[i],-1))] for i in g])
    return [*h,[build([f]+E,L2,depth+1) for f,L2 in best[2]]]
if __name__=="__main__":
    f0=ad(S[0],S[m],-1);f1=[sum(S[i][c] for i in range(m))-sum(S[i][c] for i in range(m,2*m)) for c in range(W)]
    E=[f1,f0];st=ext(*ext((),[],f0),f1)
    t=build(E,leaf(st,None));json.dump(t,open(f'arbre_m{m}.json','w'),separators=(',',':'));print("m",m,stats,round(time.time()-T0),"s")
