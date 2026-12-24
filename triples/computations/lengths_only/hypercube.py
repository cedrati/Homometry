# Graphs P_{2k} and C_{k+1} + P_{k-1}, each vertex -> its incident edges, padded to exactly 2 ones: vertices of a hypercube,
# squared distance 2 if adjacent, 4 otherwise. Compare the shapes of all j-point subsets.
from itertools import combinations, permutations
from collections import Counter
def embed(n,E):
    v=[[int(i in e) for e in E] for i in range(n)]
    for i in range(n):
        while sum(v[i])<2:
            for j in range(n): v[j].append(int(j==i))
    return [tuple(x) for x in v]
def d(a,b): return sum(x!=y for x,y in zip(a,b))
def deck(P,j):
    c=Counter()
    for q in combinations(P,j): c[min(tuple(d(r[a],r[b]) for a in range(j) for b in range(a+1,j)) for r in permutations(q))]+=1
    return c
for k in (3,4,5):
    n=2*k
    A=embed(n,[(i,i+1) for i in range(n-1)])
    B=embed(n,[(i,(i+1)%(k+1)) for i in range(k+1)]+[(i,i+1) for i in range(k+1,n-1)])
    print(f"k={k}: {n} points, hypercube of dimension {len(A[0])},{len(B[0])}; distances {sorted({d(a,b) for a,b in combinations(A,2)})}")
    for j in range(2,min(k+2,7)): 
        x,y=deck(A,j),deck(B,j); print(f"   shapes of {j} points: {'same' if x==y else 'DIFFERENT ('+str(sum((x-y).values()))+')'}")
    if k==4: print('   A',[''.join(map(str,v)) for v in A]);print('   B',[''.join(map(str,v)) for v in B])
