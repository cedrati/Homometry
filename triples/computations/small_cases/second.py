# Second implementation of the search on the families, written from notes 16 and 17 only, in exact arithmetic.
# Differences with famsearch.cpp: no modular arithmetic (compatibility of two equations is an identity between
# integer polynomials); a cone is cut on the spot instead of restarting; each equation is
# read coefficient by coefficient, straight from the formula of note 17; final pairs are recomputed from their distances and triples.
import re,sys
from math import gcd
from collections import Counter,defaultdict
from itertools import combinations,product
sys.setrecursionlimit(10000)
fams=[[tuple(map(int,x)) for x in re.findall(r'\((-?\d+) (-?\d+) \)',l)] for l in open(sys.argv[1])]
add=lambda x,y:(x[0]+y[0],x[1]+y[1]); sub=lambda x,y:(x[0]-y[0],x[1]-y[1]); O=(0,0)
class Cut(Exception): pass
def norm(d):
    g=gcd(*d); d=(d[0]//g,d[1]//g); return d if d[0]>0 or(d[0]==0 and d[1]>0) else (-d[0],-d[1])
class Cone:
    def __init__(s,u,v): s.u,s.v=u,v
    def sg(s,f):
        a=f[0]*s.u[0]+f[1]*s.u[1]; b=f[0]*s.v[0]+f[1]*s.v[1]
        if a>=0 and b>=0: return 1 if a+b else 0
        if a<=0 and b<=0: return -1
        raise Cut(norm((-f[1],f[0])))
    def has(s,d): return (s.u[0]*d[1]-s.u[1]*d[0])*(d[0]*s.v[1]-d[1]*s.v[0])>0
def pmul(p,q):
    r=defaultdict(int)
    for a,x in p.items():
        for b,y in q.items(): r[add(a,b)]+=x*y
    return r
def psub(p,q):
    r=defaultdict(int,p)
    for k,v in q.items(): r[k]-=v
    return {k:v for k,v in r.items() if v}
def search(f):
    m=len(f)//4; tr=[(f[2*i],f[2*i+1],1 if i<m else -1) for i in range(2*m)]; res=Counter(); rays=set(); st=Counter()
    # slices of <T>+<T°>: for each x-exponent, a polynomial in y
    F=defaultdict(lambda:defaultdict(int))
    for p,q,w in tr:
        for a,b in((p,q),(q,p)):
            P=(O,a,add(a,b))
            for i in range(3):
                j,k=[P[x] for x in range(3) if x!=i]
                F[sub(j,P[i])][sub(k,P[i])]+=w; F[sub(k,P[i])][sub(j,P[i])]+=w
    sides=[x for p,q,_ in tr for x in(p,q,add(p,q))]
    def row(c,N,m_,A,B):
        r=[]
        for s,X in((1,A),(-1,B)):
            S=defaultdict(int);Q=defaultdict(int)
            for x in X:
                y=sub(m_,x)
                if c.sg(y)>=0 and sub(N,y) in X: S[sub(O,x)]+=s; Q[sub(O,y)]+=s
            r+=[dict(S),dict(Q)]
        return r+[{k:v for k,v in F[sub(N,m_)].items() if v}] if sub(N,m_) in F else r+[{}]
    def coefficients(c,N,K,A,B,rows):
        Z=[A,frozenset(sub(N,x) for x in A),B,frozenset(sub(N,x) for x in B)]
        lo=c.sg(sub(N,add(K,K)))<=0   # everything is placed
        for r in rows:
            for e in {add(a,x) for i in range(4) for a in r[i] for x in Z[i]}|set(r[4]):
                t=0
                for i in range(4):
                    for a,w in r[i].items():
                        x=sub(e,a)
                        if c.sg(x)<0 or c.sg(sub(N,x))<0: continue
                        if x in Z[i]: t+=w
                        elif not lo and c.sg(sub(x,K))>0 and c.sg(sub(sub(N,x),K))>0: break # unknown position
                    else: continue
                    break
                else:
                    if t!=r[4].get(e,0): return False
        return True
    def compatible(c,rows):
        new=rows[-1]
        if not any(new[:4]): 
            if new[4]: bad({**new[4]},c); return False
            return True
        for old in rows[:-1]:
            if any(psub(pmul(old[i],new[j]),pmul(old[j],new[i])) for i,j in combinations(range(4),2)): continue
            for i in range(4):
                if old[i] or new[i]:
                    d=psub(pmul(old[i],new[4]),pmul(new[i],old[4]))
                    if d: bad(d,c); return False
        return True
    def bad(d,c): # the rejection may only fail on a direction where d vanishes
        st['cuts']+=1
        for a,b in combinations(d,2):
            e=sub(a,b); r=norm((-e[1],e[0]))
            if c.has(r):
                v=Counter()
                for k,x in d.items(): v[k[0]*r[0]+k[1]*r[1]]+=x
                if not any(v.values()): rays.add(r)
    def key(X): return Counter(add(O,sub(y,x)) for x,y in combinations(X,2))
    def final(c,N,A,B):
        import functools
        so=lambda X:sorted(X,key=functools.cmp_to_key(lambda x,y:c.sg(sub(x,y))))
        A,B=so(A),so(B)
        if len(A)!=len(B) or A==B or A==[sub(N,x) for x in B[::-1]] or key(A)!=key(B): return
        def t(X):
            r=Counter()
            for x,y,z in combinations(X,3):
                p,q=sub(y,x),sub(z,y); r[(p,q) if p<=q else (q,p)]+=1
            return r
        d=t(A); d.subtract(t(B))
        for p,q,w in tr: d[(p,q) if p<=q else (q,p)]-=w
        if not any(d.values()): res[len(A)]+=1
    def rec(c,N,K,A,B,rows):
        st['nodes']+=1
        # next position given by the ends lemma
        near=lambda X:[x for x in X if c.sg(sub(N,add(x,x)))>=0]
        cand=[sub(N,s) for s in sides]
        for X in(A,B): cand+=[add(x,y) for x in near(X) for y in near([sub(N,z) for z in X])]
        b=None
        for x in set(cand):
            if c.sg(sub(x,K))>0 and c.sg(sub(N,add(x,x)))>=0 and (b is None or c.sg(sub(b,x))>0): b=x
        if b is None: final(c,N,A,B); return
        o=sub(N,b)
        for ch in product((0,1),repeat=4):
            if o==b and(ch[0]!=ch[1] or ch[2]!=ch[3]): continue
            A2=A|({b} if ch[0] else set())|({o} if ch[1] else set()); B2=B|({b} if ch[2] else set())|({o} if ch[3] else set())
            R=rows+[row(c,N,b,A2,B2)]
            if coefficients(c,N,b,A2,B2,R) and compatible(c,R): rec(c,N,b,A2,B2,R)
    def start(c):
        N=None
        for s in sides:
            if N is None or c.sg(sub(s,N))>0: N=s
        r=[row(c,N,O,{O,N},{O,N})]
        if compatible(c,r): rec(c,N,O,frozenset({O,N}),frozenset({O,N}),r)
    todo=[Cone((1,0),(0,1))]; ok=0
    while todo:
        c=todo.pop(); keep=None
        # a cone where a gap is negative is outside the domain
        try:
            if any(c.sg(x)<=0 for x in f): continue
            keep=res.copy(); start(c); ok+=1
        except Cut as e:
            d=e.args[0]
            if keep is not None: res.clear(); res.update(keep)
            rays.add(d); todo+=[Cone(c.u,d),Cone(d,c.v)]
        if ok+len(todo)>2000: print('STOP');sys.exit(1)
    inside=sorted(r for r in rays if all(x[0]*r[0]+x[1]*r[1]>0 for x in f))
    return ok,dict(res),inside,dict(st)
tot=0;L=[]
for i,f in enumerate(fams,1):
    ok,res,rays,st=search(f); print('family',i,'cones',ok,'sizes',res,'special directions',len(rays),st,flush=True); L+=[(i,)+r for r in rays]
if len(sys.argv)>2: open(sys.argv[2],'w').writelines('%d %d %d\n'%x for x in L)
