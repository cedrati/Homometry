import re
src=open('audit_prop.py').read().split("ok=n=0;rec=0")[0];exec(src)
V={0:1,2:-1,3:1};q1={0:1};q2={0:1,3:-1,6:1}
v=cube(V);F=add(v,star(v),-1)
r={(0,1):1,(1,0):1,(4,3):1,(3,4):1,(3,1):1,(1,3):1};lo=lambda f:(min(i for i,_ in f),min(j for _,j in f))
P=mul(dl,r);a,b=lo(P),lo(F);P=sh(P,b[0]-a[0],b[1]-a[1]);print("r(V) = r de la survivante, au signe pres :",P==F or {k:-c for k,c in P.items()}==F)
g=mul(sh(r,-lo(r)[0],-lo(r)[1]),E(q1,q2));print("g = r.E :",sorted(g.items()))
from collections import Counter
def un(S):
    S=sorted(S);c=Counter()
    for i in range(len(S)):
        for j in range(i+1,len(S)):
            for k in range(j+1,len(S)):c[tuple(sorted((S[j]-S[i],S[k]-S[j])))]+=1
    return c
ok=0
for M in range(9,60):
    N={i:c for i,c in q1.items()}
    for i,c in q2.items():N[M-i]=N.get(M-i,0)-c
    Q=div1(N);A=pmul(V,Q);B=pmul({3-i:c for i,c in V.items()},Q);assert set(A.values())|set(B.values())=={1}
    n=len(A);C={0,*range(3,n-3),n-1,n,n+5};f1=C|{1,n+1};f2=C|{n-2,n+4};mi=lambda X:{max(X)-x for x in X}
    d=un(A);e=un(B);same={frozenset(A),frozenset(B)}<={frozenset(f1),frozenset(f2),frozenset(mi(f1)),frozenset(mi(f2))}
    if n>=10: ok+=same and sum((d-e).values())==7
print("M de 9 a 59 : 0/1, famille des sept triplets, m=7 :",ok,"cas ; n(M=20) =",end=" ")
print(len(pmul(V,div1({0:1,20:-1,17:1,14:-1}))))
