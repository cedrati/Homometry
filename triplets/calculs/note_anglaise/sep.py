import itertools,random
from collections import Counter
from ctrl import orient,t
def un(A):
    c=Counter()
    for (p,q),v in orient(A).items(): c[(min(p,q),max(p,q))]+=v
    return c
def m(A,B):
    a,b=un(A),un(B);return sum((a-b).values())
random.seed(3);ok=n=0;mn={}
while n<1500:
    P=sorted({0}|set(random.sample(range(1,10),random.randint(2,5))));Q=sorted({0}|set(random.sample(range(1,8),random.randint(2,4))))
    M=2*max(P)+1;A=[p+M*q for p in P for q in Q];B=[p-M*q for p in P for q in Q];n+=1
    v=m(A,B);ok+=v==6*t(P)*t(Q)
    if v: mn[len(A)]=min(mn.get(len(A),10**9),v)
print("m=6 t(P) t(Q) :",ok,"/",n,"minima",dict(sorted(mn.items())))
print("t=1 a plus de 3 points, longueur<=13:",sum(t(P)==1 for D in range(3,14) for r in range(2,D) for S in itertools.combinations(range(1,D),r) for P in [[0,*S,D]]))
print("E_N forme exacte:",all(sorted((k,v-orient(E)[k[::-1]]) for k,v in orient(E).items() if v>orient(E)[k[::-1]])==sorted([((1,N-1),1),((1,N-4),1),((2,N-3),1)]) for N in range(6,40) for E in [{0,1,*range(3,N-2),N}]))
