import sys
from itertools import permutations,product,groupby
from collections import Counter
def canon(l):
    v=list(map(int,l.split()));m,k,n=v[:3];r=[v[3+12*i:15+12*i] for i in range(n)];bs=v[3+12*n:]
    A=[(tuple(x[2*i] for x in r),tuple(x[2*i+1] for x in r)) for i in range(m)]
    sl=lambda x,s: x[s//3*2]+x[s//3*2+1] if s%3==2 else x[s//3*2+s%3]
    B=[(tuple(sl(x,bs[2*i]) for x in r),tuple(sl(x,bs[2*i+1]) for x in r)) for i in range(m)]
    def key(j): return min((tuple(sorted(tuple(sorted((p[j],q[j]))) for p,q in X)),tuple(sorted(tuple(sorted((p[j],q[j]))) for p,q in Y))) for X,Y in((A,B),(B,A)))
    o=sorted(range(n),key=key);gr=[list(g) for _,g in groupby(o,key=key)]
    best=None;c=1
    for g in gr:
        for i in range(2,len(g)+1): c*=i
    if c>5040: return ('raw',l)
    for ps in product(*[permutations(g) for g in gr]):
        q=[j for g in ps for j in g]
        f=lambda X:tuple(sorted(tuple(sorted((tuple(p[j] for j in q),tuple(s[j] for j in q)))) for p,s in X))
        a,b=f(A),f(B);z=min((a,b),(b,a))
        if best is None or z<best: best=z
    return (k,best)
S={}
for f in sys.argv[1:]:
    for l in open(f): S.setdefault(canon(l),l)
L=sorted(S.values(),key=lambda l:(int(l.split()[1]),int(l.split()[2])))
open('families6.txt','w').writelines(L);print(len(L),Counter(tuple(map(int,l.split()[1:3])) for l in L))
