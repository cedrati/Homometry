#!/usr/bin/env python3
"""[Calc] Classification des 7-paires homométriques de Z (sortie de z7b) : chaque paire d'un groupe (toutes les paires,
y compris dans les fibres à 3 orbites ou plus) appartient-elle à F1(u,c) ou à une dilatée d'une des 5 formes sporadiques ?
usage : python3 classif_Z7_gen.py fichier DMAX"""
import sys, itertools
f, DMAX = sys.argv[1], int(sys.argv[2])
def cz(S):
    best=None
    for s in (1,-1):
        T=sorted(s*x for x in S); C=tuple(x-T[0] for x in T)
        if best is None or C<best: best=C
    return best
X,Y,X2,Y2=(0,1,3,6),(0,1,5),(0,3,5,6),(0,4,5)
F1=set()
for u in range(1,DMAX+1):
    for c in range(-2*DMAX,2*DMAX+1):
        A={u*x for x in X}|{c+u*y for y in Y}; B={u*x for x in X2}|{c+u*y for y in Y2}
        if len(A)==7 and len(B)==7 and max(A)-min(A)<=DMAX:
            a,b=cz(A),cz(B)
            if a!=b: F1.add(frozenset((a,b)))
RIG=[([0,4,5,8,10,15,17],[0,2,4,7,11,12,17]),([0,1,7,9,11,12,15],[0,1,3,4,9,11,15]),([0,3,5,7,10,11,12],[0,2,4,5,7,11,12]),
     ([0,2,7,8,9,12,15],[0,5,6,8,12,13,15]),([0,3,4,6,11,15,16],[0,1,4,5,11,13,16])]
R=set()
for A,B in RIG:
    for u in range(1,DMAX//12+2): R.add(frozenset((cz([u*x for x in A]),cz([u*x for x in B]))))
npairs=nF=nR=ngros=0; autres=[]
for line in open(f):
    forms=[tuple(map(int,s.split())) for s in line.split(";")]
    if len(forms)>2: ngros+=1
    for A,B in itertools.combinations(forms,2):
        npairs+=1; k=frozenset((cz(A),cz(B)))
        if k in F1: nF+=1
        elif k in R: nR+=1
        else: autres.append((A,B))
print(f"diamètre <= {DMAX} : paires = {npairs} (fibres à >= 3 orbites : {ngros}) ; F1 = {nF} ; sporadiques dilatées = {nR} ; AUTRES = {len(autres)}")
for a in autres[:10]: print("   autre :", a)
