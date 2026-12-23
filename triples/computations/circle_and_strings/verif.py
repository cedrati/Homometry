# 1. identite modulo 4 dans Z_n et Z^2 avec poids entiers quelconques ; 2. parite et m pour des paires homometriques de Z^2 (produits P+Q / P-Q)
import random
from collections import Counter
from itertools import combinations
random.seed(3)
def mul(a,b,ad):
    r=Counter()
    for i,x in a.items():
        for j,y in b.items():r[ad(i,j)]+=x*y
    return r
def ph(k,a,sc):
    r=Counter()
    for i,x in a.items():r[sc(k,i)]+=x
    return r
bad=0
for t in range(3000):
    if t%2:n=random.randint(3,30);ad=lambda i,j:(i+j)%n;sc=lambda k,i:k*i%n;el=lambda:random.randrange(n)
    else:ad=lambda i,j:(i[0]+j[0],i[1]+j[1]);sc=lambda k,i:(k*i[0],k*i[1]);el=lambda:(random.randint(-3,3),random.randint(-3,3))
    A=Counter()
    for _ in range(random.randint(1,8)):A[el()]+=random.randint(-3,3)
    R=ph(-1,A,sc);N=mul(A,R,ad)
    L=mul(mul(A,A,ad),ph(-2,A,sc),ad);L.update(mul(mul(R,R,ad),ph(2,A,sc),ad))
    L.subtract(ph(2,N,sc));L.subtract(mul(N,N,ad));bad+=any(v%4 for v in L.values())
print("identite modulo 4 : essais 3000, echecs",bad)
def neg(v):return tuple(-x for x in v)
def typ(S):
    c=Counter()
    for t in combinations(sorted(S),3):
        k=[]
        for T in(t,tuple(neg(x) for x in t)):
            T=sorted(T);k.append(tuple((x[0]-T[0][0],x[1]-T[0][1]) for x in T))
        c[min(k)]+=1
    return c
H=Counter();n=0;pb=0
while n<4000:
    P={(0,0)}|{(random.randint(0,3),random.randint(0,3)) for _ in range(random.choice((2,2,3)))};Q={(0,0)}|{(random.randint(0,4),random.randint(0,4)) for _ in range(random.choice((2,2,3)))}
    A={(p[0]+q[0],p[1]+q[1]) for p in P for q in Q};B={(p[0]-q[0],p[1]-q[1]) for p in P for q in Q}
    if len(A)!=len(P)*len(Q) or len(B)!=len(A):continue
    x,y=typ(A),typ(B);d=Counter(x);d.subtract(y);m=sum(v for v in d.values() if v>0)
    if not m:continue
    n+=1;H[m]+=1;w=Counter()
    for t,c in d.items():
        for u in range(3):
            a=t[u];b,e=t[(u+1)%3],t[(u+2)%3];z=(b[0]+e[0]-2*a[0],b[1]+e[1]-2*a[1]);z=max(z,neg(z))
            if z!=(0,0):w[z]+=abs(c)
    pb+=any(v%2 for v in w.values())
print("Z^2 : paires",n,"parite violee",pb,"plus petits m",sorted(H.items())[:6])
