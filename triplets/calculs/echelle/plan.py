from itertools import combinations
from collections import defaultdict,Counter
def d2(p,q):return (p[0]-q[0])**2+(p[1]-q[1])**2
def canon(S):
    # forme a isometrie pres : signature exacte = distances classees par point (test suffisant de non-congruence si different)
    return tuple(sorted(tuple(sorted(d2(p,q) for q in S if q!=p)) for p in S))
def tri(S):return Counter(tuple(sorted((d2(a,b),d2(b,c),d2(a,c)))) for a,b,c in combinations(S,3))
for G,k in((5,4),(4,5),(4,6)):
    P=[(i,j) for i in range(G) for j in range(G)];H=defaultdict(list)
    for S in combinations(P,k):H[tuple(sorted(d2(a,b) for a,b in combinations(S,2)))].append(S)
    best=Counter();ex={}
    for l in H.values():
        seen={}
        for S in l:seen.setdefault(canon(S),S)
        for A,B in combinations(seen.values(),2):
            a,b=tri(A),tri(B);m=sum((a-b).values());best[m]+=1;ex.setdefault(m,(A,B))
    print("grille",G,"x",G,", n =",k,": paires non congruentes de memes longueurs, par m :",dict(sorted(best.items())))
    for m in sorted(ex)[:2]:print("   m =",m,":",ex[m])
