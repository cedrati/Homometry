# identite testee : T_A+T_A*-T_B-T_B* = (p-p*)(q-q*), p=P(x)P(y)P(z), xyz=1 ; et nombre de triplets differents m = |Delta|_1/24
import random,itertools
from collections import Counter
def cube(P):
    r=Counter()
    for (a,u),(b,v),(c,w) in itertools.product(P.items(),repeat=3): r[(a-c,b-c)]+=u*v*w
    return r
star=lambda r:Counter({(-a,-b):v for (a,b),v in r.items()})
def sub(a,b):
    r=Counter(a)
    for k,v in b.items(): r[k]-=v
    return {k:v for k,v in r.items() if v}
def mul(a,b):
    r=Counter()
    for (i,j),u in a.items():
        for (k,l),v in b.items(): r[(i+k,j+l)]+=u*v
    return {k:v for k,v in r.items() if v}
def pm(P,Q):
    r=Counter()
    for a,u in P.items():
        for b,v in Q.items(): r[a+b]+=u*v
    return {k:v for k,v in r.items() if v}
random.seed(1);ok=0
for _ in range(200):
    P={i:random.randint(-2,2) for i in range(5)};Q={i:random.randint(-2,2) for i in range(4)}
    A=pm(P,Q);B=pm(P,{-k:v for k,v in Q.items()})
    a,b,p,q=cube(A),cube(B),cube(P),cube(Q)
    L=sub(Counter(a)+Counter() if 0 else {k:a[k]+star(a)[k] for k in set(a)|set(star(a))},{k:b[k]+star(b)[k] for k in set(b)|set(star(b))})
    ok+=L==mul(sub(p,star(p)),sub(q,star(q)))
print("identite:",ok,"/200")
