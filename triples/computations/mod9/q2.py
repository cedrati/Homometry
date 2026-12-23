from itertools import combinations,product
from collections import Counter,defaultdict
exec(open('q.py').read().split('# 2. cercle')[0].split('# G(A)')[1].join(['','']) if False else '')
def trip(S):
    c=Counter()
    for t in combinations(sorted(S),3):g=(t[1]-t[0],t[2]-t[1]);c[min(g,g[::-1])]+=1
    return c
def quads(S):
    c=Counter()
    for t in combinations(sorted(S),4):g=(t[1]-t[0],t[2]-t[1],t[3]-t[2]);c[min(g,g[::-1])]+=1
    return c
def G(S):
    c=Counter()
    for a,b,cc,d in product(S,repeat=4):v=a+b+cc-3*d;c[v]+=1;c[-v]+=1
    return c
def diff(c1,c2):d=Counter(c1);d.subtract(c2);return {k:v for k,v in d.items() if v}
def sub3(g):  # 4 sous-triplets d'un quadruplet de gaps (p,q,r)
    p,q,r=g;out=[(p,q),(q,r),(p+q,r),(p,q+r)]
    return [min(t,t[::-1]) for t in out]
stat=defaultdict(set);ok9=okS=0;tot=0
for l in open('pairs.txt'):
    _,N,a,b,m=l.split();N=int(N);m=int(m)
    A=[i for i in range(N+1) if int(a)>>i&1];B=[i for i in range(N+1) if int(b)>>i&1];n=len(A)
    T=diff(trip(A),trip(B));Q=diff(quads(A),quads(B));m4=sum(v for v in Q.values() if v>0)
    g=diff(G(A),G(B));ok9+=all(v%9==0 for v in g.values())
    S=Counter()
    for q,v in Q.items():
        for t in sub3(q):S[t]+=v
    S={k:v for k,v in S.items() if v};okS+=(S=={k:(n-3)*v for k,v in T.items()});tot+=1
    stat[(n,m)].add(m4)
print("paires",tot,"| mod 9 verifie",ok9,"| sous-triplets = (n-3) x triplets",okS)
for k in sorted(stat):print(" n=%d m=%d : quadruplets differents"%k,sorted(stat[k]))
