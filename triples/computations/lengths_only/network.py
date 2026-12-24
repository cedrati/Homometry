from itertools import permutations, combinations
from collections import Counter
def net(E): 
    E={frozenset(e) for e in E}; return lambda a,b:1 if frozenset((a,b)) in E else 2
A=net([(i,i+1) for i in range(7)]); B=net([(i,(i+1)%5) for i in range(5)]+[(5,6),(6,7)])
def deck(c,k): return Counter(min(tuple(c(r[i],r[j]) for i,j in combinations(range(k),2)) for r in permutations(q)) for q in combinations(range(8),k))
print('same groups',{k:deck(A,k)==deck(B,k) for k in (2,3,4,5)})
for n,c in(('A',A),('B',B)):
    print(n,'visit all',min(sum(c(p[i],p[i+1]) for i in range(7)) for p in permutations(range(8))),'tour',min(sum(c(p[i],p[i+1]) for i in range(-1,7)) for p in permutations(range(8)) if p[0]==0),
     'spanning tree', end=' ')
    T={0};w=0
    while len(T)<8:
        x,y=min(((a,b) for a in T for b in range(8) if b not in T),key=lambda e:c(*e)); w+=c(x,y);T.add(y)
    print(w)
