from collections import Counter
from itertools import combinations_with_replacement as cwr
def orient(P):
    P=sorted(P);S=set(P);c=Counter()
    for i,a in enumerate(P):
        for j in range(i+1,len(P)):
            for k in range(j+1,len(P)): c[(P[j]-a,P[k]-P[j])]+=1
    return c
def t(P):
    c=orient(P);return sum(abs(c[(p,q)]-c[(q,p)]) for p,q in set(c)|{(b,a) for a,b in c} if p<q)
print("E_N, defauts N=6..120:",{t({0,1,*range(3,N-2),N}) for N in range(6,121)},"par N petit",[(N,t({0,1,*range(3,N-2),N})) for N in range(4,10)])
c=orient({0,1,*range(3,58),60});print([(k,v-c[(k[1],k[0])]) for k,v in c.items() if v>c[(k[1],k[0])]])
# deux triangles plats (p,q,p+q) contre deux autres avec les memes cotes : aucun cas ?
M=60;T=[(p,q,p+q) for p in range(1,M) for q in range(p,M) if p+q<=M];seen={};bad=0
for a,b in cwr(T,2):
    k=tuple(sorted(a+b));bad+=k in seen;seen[k]=1
print("m=2 contre-exemples jusqu'a 60:",bad)
seen={};ex=None
T=[x for x in T if x[2]<=14]
for a in cwr(T,3):
    k=tuple(sorted(sum(a,())))
    for b in seen.get(k,[]):
        if not set(a)&set(b): ex=ex or (a,b)
    seen.setdefault(k,[]).append(a)
print("m=3 : cotes compatibles, exemple",ex)
