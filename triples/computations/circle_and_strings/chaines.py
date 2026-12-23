# Chaines binaires de memes compositions de morceaux : combien de paires de morceaux voisins different ?
from collections import defaultdict,Counter
from itertools import product
def pre(s):
    o=[(0,0)]
    for c in s:o.append((o[-1][0]+(c=='0'),o[-1][1]+(c=='1')))
    return o
def comp(P):return tuple(sorted((P[j][0]-P[i][0],P[j][1]-P[i][1]) for i in range(len(P)) for j in range(i+1,len(P))))
def vois(P):
    c=Counter();n=len(P);d=lambda i,j:(P[j][0]-P[i][0],P[j][1]-P[i][1])
    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):c[tuple(sorted((d(i,j),d(j,k))))]+=1
    return c
for L in range(2,15):
    H=defaultdict(list)
    for t in product('01',repeat=L):
        s=''.join(t)
        if s<=s[::-1]:H[comp(pre(s))].append(s)
    h=Counter();ex={}
    for l in H.values():
        for i in range(len(l)):
            for j in range(i):
                m=sum((vois(pre(l[i]))-vois(pre(l[j]))).values());h[m]+=1;ex.setdefault(m,(l[j],l[i]))
    if h:m=min(h);print("longueur",L,"(points",L+1,"): paires confondues",sum(h.values()),"| minimum",m,ex[m],"| histogramme",sorted(h.items())[:5],flush=True)
    else:print("longueur",L,": aucune confusion")
