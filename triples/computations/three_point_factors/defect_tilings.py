from collections import Counter,defaultdict
from itertools import combinations
t=lambda X:Counter(tuple(sorted((y-x,z-y))) for x,y,z in combinations(sorted(X),3))
def m(P,Q):
    A={p+q for p in P for q in Q};B={p-q for p in P for q in Q}
    if len(A)<len(P)*len(Q) or len(B)<len(P)*len(Q): return None
    a,b=t(A),t(B);return sum((a-b).values())
P={0,1,5}
for k in range(3,9): print('n',3*(k+1),m(P,{3*i for i in range(k)}|{3*(k+1)}))
best=defaultdict(list)
for a in range(1,14):
  for b in range(a+1,15):
    if b==2*a: continue
    for d in range(1,8):
      for L in range(4,8):
        full=[d*i for i in range(L+1)]
        for miss in range(1,L):
          Q=set(full)-{full[miss]}
          x=m({0,a,b},Q)
          if x: best[x].append((a,b,d,L,miss,3*L))
for x in sorted(best)[:8]: print(x,len(best[x]),best[x][:8])
print('seven:',sorted(best[7]))
print('one from each end only:',all(x[4] in(1,x[3]-1) for x in best[7]))
