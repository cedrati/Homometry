#!/usr/bin/env python3
"""[Calc] Les 7-paires homométriques de Z de diamètre <= 40 sont-elles toutes (i) dans la famille F1(u,c), ou
(ii) des dilatées u·S de l'une des 5 formes rigides trouvées modulo 101 ?"""
import itertools
def cz(S):
    best=None
    for s in (1,-1):
        T=sorted(s*x for x in S); C=tuple(x-T[0] for x in T)
        if best is None or C<best: best=C
    return best
X,Y,X2,Y2=(0,1,3,6),(0,1,5),(0,3,5,6),(0,4,5)
F1=set()
for u in range(1,65):
    for c in range(-200,201):
        A={u*x for x in X}|{c+u*y for y in Y}; B={u*x for x in X2}|{c+u*y for y in Y2}
        if len(A)==7 and len(B)==7 and cz(A)!=cz(B) and max(A)-min(A)<=64: F1.add(frozenset((cz(A),cz(B))))
RIG=[([0,4,5,8,10,15,17],[0,2,4,7,11,12,17]),([0,1,7,9,11,12,15],[0,1,3,4,9,11,15]),([0,3,5,7,10,11,12],[0,2,4,5,7,11,12]),
     ([0,2,7,8,9,12,15],[0,5,6,8,12,13,15]),([0,3,4,6,11,15,16],[0,1,4,5,11,13,16])]
R=set()
for A,B in RIG:
    for u in range(1,6): R.add(frozenset((cz([u*x for x in A]),cz([u*x for x in B]))))
L=[[tuple(map(int,s.split())) for s in l.split(";")] for l in open("paires_Z7_64.txt")]
nF=nR=0; autres=[]
for S in L:
    k=frozenset((cz(S[0]),cz(S[1])))
    if k in F1: nF+=1
    elif k in R: nR+=1
    else: autres.append(S)
print(f"paires de Z (diam <= 64) : {len(L)} ; famille F1 : {nF} ; dilatées des 5 formes rigides : {nR} ; autres : {len(autres)}")
for a in autres[:10]: print("   autre :",a)
