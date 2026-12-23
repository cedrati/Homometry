#!/usr/bin/env python3
"""[Calc] Contre-vérification INDÉPENDANTE du classificateur de Smith (k = 7), sans génération de familles :
chaque paire (A, B) est reconnue directement.
 (F1) via Rosenblatt–Seymour : on cherche u, ε, translation tels que A(x) (après réflexion éventuelle de A et/ou B)
      = T_u(x)·S(x) et B(x) = T_u^*(x)·S(x) avec T_u = 1 - x^{2u} + x^{3u}, T_u^* = 1 - x^u + x^{3u}
      et S = 1 + x^u + x^{2u} + x^{3u} + x^c (1 + x^u + x^{2u}) : on teste en divisant exactement A(x) par T_u
      dans Z[x] (division euclidienne entière) et en vérifiant la forme de S et l'égalité B = T_u^* S.
 (SP) dilatation : g = pgcd des différences ; A/g et B/g (à réflexion/translation près) comparés aux 5 formes.
usage : python3 reconnaissance_independante.py fichier"""
import sys, itertools
from math import gcd
from functools import reduce
def poly(S): m=min(S); P=[0]*(max(S)-m+1)
def topoly(S):
    m=min(S); P=[0]*(max(S)-m+1)
    for s in S: P[s-m]+=1
    return P
def mul(P,Q):
    R=[0]*(len(P)+len(Q)-1)
    for i,a in enumerate(P):
        if a:
            for j,b in enumerate(Q):
                if b: R[i+j]+=a*b
    return R
def divexact(P,D):
    """division euclidienne entière P / D (D unitaire) ; renvoie Q si reste nul, sinon None"""
    P=P[:]; dq=len(D)-1
    if len(P)<len(D): return None
    Q=[0]*(len(P)-dq)
    for k in range(len(P)-1,dq-1,-1):
        co=P[k]
        if co:
            Q[k-dq]=co
            for i,d in enumerate(D): P[k-dq+i]-=co*d
    return Q if not any(P) else None
def strip(P):
    while P and P[-1]==0: P=P[:-1]
    return P
def refl(S): return [-x for x in S]
def reconnait_F1(A,B):
    D=max(A)-min(A)
    for u in range(1,D//6+1):
        T=[0]*(3*u+1); T[0]=1; T[2*u]-=1; T[3*u]+=1
        Ts=[0]*(3*u+1); Ts[0]=1; Ts[u]-=1; Ts[3*u]+=1
        for AA in (A,refl(A)):
            for BB in (B,refl(B)):
                for X,Yb in ((AA,BB),(BB,AA)):
                    S=divexact(topoly(X),T)
                    if S is None: continue
                    S=strip(S)
                    # forme de S : 1+x^u+x^{2u}+x^{3u} + x^c(1+x^u+x^{2u})  (coefficients 0/1, 7 termes, supports disjoints)
                    supp=[i for i,v in enumerate(S) if v]
                    if any(v not in (0,1) for v in S) or len(supp)!=7: continue
                    base={0,u,2*u,3*u}; rest=set(supp)
                    ok=False
                    for cc in rest:
                        if base|{cc,cc+u,cc+2*u}==rest and len(base|{cc,cc+u,cc+2*u})==7: ok=True
                    # (variante : le bloc de 4 n'est pas en tête)
                    if not ok:
                        for b0 in rest:
                            if {b0,b0+u,b0+2*u,b0+3*u}<=rest:
                                r2=rest-{b0,b0+u,b0+2*u,b0+3*u}
                                if len(r2)==3:
                                    c0=min(r2)
                                    if r2=={c0,c0+u,c0+2*u}: ok=True
                    if not ok: continue
                    if strip(mul(Ts,S))==strip(topoly(Yb)): return True
    return False
RIG=[[0,4,5,8,10,15,17],[0,1,7,9,11,12,15],[0,3,5,7,10,11,12],[0,2,7,8,9,12,15],[0,3,4,6,11,15,16]]
RIGB=[[0,2,4,7,11,12,17],[0,1,3,4,9,11,15],[0,2,4,5,7,11,12],[0,5,6,8,12,13,15],[0,1,4,5,11,13,16]]
def norm(S):
    best=None
    for s in (1,-1):
        T=sorted(s*x for x in S); C=tuple(x-T[0] for x in T)
        if best is None or C<best: best=C
    return best
SP=set()
for a,b in zip(RIG,RIGB): SP.add(frozenset((norm(a),norm(b))))
def reconnait_SP(A,B):
    g=reduce(gcd,[x-A[0] for x in A]+[x-B[0] for x in B])
    a=[(x-A[0])//g for x in A]; b=[(x-B[0])//g for x in B]
    return frozenset((norm(a),norm(b))) in SP
nF=nS=nAut=0; nb=0; autres=[]
for line in open(sys.argv[1]):
    forms=[list(map(int,s.split())) for s in line.split(";")]
    for A,B in itertools.combinations(forms,2):
        nb+=1
        f=reconnait_F1(A,B); s=reconnait_SP(A,B)
        if f: nF+=1
        elif s: nS+=1
        else: nAut+=1; autres.append((A,B))
print(f"{sys.argv[1]} : paires = {nb} ; reconnues F1 (factorisation de Rosenblatt–Seymour) = {nF} ; sporadiques (pgcd + forme) = {nS} ; non reconnues = {nAut}")
for a in autres[:5]: print("   non reconnue :",a)
