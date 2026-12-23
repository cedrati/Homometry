import sympy as sp,sys
from collections import Counter,defaultdict
from multiprocessing import Pool
from surv_lib import build,pol,rho,y,z
from inverse import dic,norm,facteurs,inverser,divs
from exact import ex,D0,D1,D2
from sympy import Rational as Q
def coin(r):
    F=dic(r*sp.Poly((1-y)*(1-z)*(1-y*z),y,z));a=[i for i,_ in F];b=[j for _,j in F];ca,cb=Q(min(a)+max(a),2),Q(min(b)+max(b),2)
    p={(i-ca,j-cb):c for (i,j),c in F.items()};assert all(i%1==0 and j%1==0 for i,j in p)
    lv=lambda i,j:max(0,i,j)-min(0,i,j);L=max(lv(i,j) for i,j in p);return L,any(lv(i,j)==L and len({0,i,j})==2 for i,j in p)
def one(l):
    n,f=build(l);p0=pol(f);g=sp.gcd(sp.gcd(ex(p0,D0),ex(pol(rho(f)),D1)),ex(pol(rho(rho(f))),D2));ct=int(sp.gcd_list([abs(v) for v in f.values()]))
    best=0;out=[];R=facteurs(g);S=max(max(k) for k in f)
    if R: best=1
    for r in R:
        L,c0=coin(r)
        if c0: continue
        best=max(best,2)
        for c in divs(ct):
            H=ex(p0,r*c)
            for s in(1,-1):
                a=inverser(norm(H)*s)
                if not a: continue
                best=max(best,3);v=[int(sp.sympify(t).subs(y,1)) for t in a]
                if v[0]==v[1] and abs(v[0])==1: best=4;out.append((l.strip(),str(r.as_expr()*c),L,str(a)))
    return n,S,best,out
if __name__=="__main__":
    L=[l for l in open('r_all.txt') if l[0]=='G'];C=defaultdict(Counter)
    with Pool(2) as P:
        for n,S,b,o in P.imap(one,L,chunksize=20):
            for k in range(b+1): C[n][k]+=1
            for t in o: print("SURVIVANTE",t,flush=True)
    N=["facteur commun","divise par un r invariant","r sans coin (prop 3)","bords entiers (prop 2)","q1(1)=q2(1)=+-1"]
    for n in sorted(C): print("longs",n,{N[k]:C[n][k] for k in range(5)})
