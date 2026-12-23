# Controle independant : enumeration Python + pgcd exact sur Z, sans filtre polygone ni modulo
import sympy as sp,itertools,sys
from collections import defaultdict
from multiprocessing import Pool
from surv_lib import pol,rho,y,z
T=lambda e:sp.Poly(e,y,z)
D0,D1,D2=T((1-y)*(1-z)),T((1-z)*(1-y*z)),T((1-y)*(1-y*z))
def ex(a,b):
    q,r=sp.div(a,b);assert r.is_zero;return q
def loops(M,S):
    ed=list(itertools.combinations(range(S+1),2));g=defaultdict(list)
    for m in itertools.combinations_with_replacement(ed,M):
        d=[0]*(S+1)
        for i,j in m:d[i]+=1;d[j]+=1
        if d[0] and d[S]: g[tuple(d)].append(m)
    for L in g.values():
        for a,b in itertools.combinations(L,2):
            if not set(a)&set(b): yield a,b
def G(ab):
    f=defaultdict(int)
    for s,m in((1,ab[0]),(-1,ab[1])):
        for i,j in m:f[i,j]+=s;f[j,i]+=s
    f=dict(f);a=ex(pol(f),D0);b=ex(pol(rho(f)),D1);g=sp.gcd(a,b)
    if g.total_degree()==0:return None
    g=sp.gcd(g,ex(pol(rho(rho(f))),D2));return frozenset(map(frozenset,(ab[0],ab[1]))) if g.total_degree()>0 else None
def key(l):
    A,B=l[1:].split(' deg')[0].split('|');h=lambda s:tuple(sorted(tuple(map(int,e.split(','))) for e in s.split()));return h(A),h(B)
if __name__=="__main__":
    cpp=defaultdict(set)
    for l in open('r_all.txt'):
        a,b=key(l);cpp[len(a),max(max(e) for e in a+b)].add(frozenset((a,b)))
    tot=0
    with Pool(2) as P:
        for M,S in [(2,s) for s in range(3,16)]+[(3,s) for s in range(4,9)]+[(4,s) for s in range(3,6)]+[(5,s) for s in (4,5)]:
            L=list(loops(M,S));R=P.map(G,L,chunksize=40);mine={frozenset(tuple(sorted(x)) for x in L[i]) for i,r in enumerate(R) if r is not None};tot+=len(L)
            print(M,S,"boucles",len(L),"survivantes exactes",len(mine),"identiques au C++",mine==cpp[M,S],flush=True)
    print("total controle exactement",tot)
