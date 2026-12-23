from itertools import combinations,product
from collections import Counter,defaultdict
import random,sys
# 1. identite modulo 9 pour des polynomes entiers quelconques
def mul(a,b):
    r=Counter()
    for i,x in a.items():
        for j,y in b.items():r[i+j]+=x*y
    return r
def sc(k,a):return Counter({k*i:x for i,x in a.items()})
random.seed(1);bad=0
for _ in range(2000):
    A=Counter({random.randint(-6,6):random.randint(-4,4) for _ in range(random.randint(1,7))});R=sc(-1,A);N=mul(A,R)
    L=mul(mul(mul(A,A),A),sc(-3,A));L.update(mul(mul(mul(R,R),R),sc(3,A)));L.subtract(sc(3,N));L.subtract(mul(mul(N,N),N))
    bad+=any(v%9 for v in L.values())
print("identite mod 9 :",bad,"echec sur 2000")
# G(A) = sum over ordered 4-tuples of w^(a+b+c-3d) + mirror, in group Z or Z_n
def G(S,n=None):
    c=Counter()
    for a,b,cc,d in product(S,repeat=4):
        v=a+b+cc-3*d
        if n:v%=n;c[v]+=1;c[(-v)%n]+=1
        else:c[v]+=1;c[-v]+=1
    return c
def quads(S,n=None):
    c=Counter()
    for t in combinations(sorted(S),4):
        if n:
            ks=[]
            for s in(1,-1):
                T=sorted(s*x%n for x in t)
                for r in T:ks.append(tuple(sorted((x-r)%n for x in T)))
            c[min(ks)]+=1
        else:
            g=(t[1]-t[0],t[2]-t[1],t[3]-t[2]);c[min(g,g[::-1])]+=1
    return c
def trip(S,n=None):
    c=Counter()
    for t in combinations(sorted(S),3):
        if n:
            ks=[]
            for s in(1,-1):
                T=sorted(s*x%n for x in t)
                for r in T:ks.append(tuple(sorted((x-r)%n for x in T)))
            c[min(ks)]+=1
        else:
            g=(t[1]-t[0],t[2]-t[1]);c[min(g,g[::-1])]+=1
    return c
def diff(c1,c2):d=Counter(c1);d.subtract(c2);return {k:v for k,v in d.items() if v}
# 2. cercle : paires de memes triplets
res=defaultdict(list)
for l in open('zeros.txt'):
    _,n,a,b=l.split();n=int(n);A=[i for i in range(n) if int(a)>>i&1];B=[i for i in range(n) if int(b)>>i&1]
    assert not diff(trip(A,n),trip(B,n))
    g=diff(G(A,n),G(B,n));ok=all(v%9==0 for v in g.values())
    q=diff(quads(A,n),quads(B,n));m4=sum(v for v in q.values() if v>0)
    res[n].append((len(A),m4,ok))
for n in sorted(res):print("cercle",n,": paires de memes triplets",len(res[n]),"| (points, quadruplets differents, mod 9 ok) :",sorted(set(res[n])))
