#!/usr/bin/env python3
"""Post-traitement de homo_Zn : quotient par ±/translation, puis test d'équivalence affine (GL_n(Z) ⋉ Z^n, et
dilatation de réseau) d'une paire avec F1 = {(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)} plongé dans Z^n.
Une paire non équivalente à F1 (sous-réseau de rang 2) = candidat NOUVELLE FAMILLE."""
import sys, itertools
from fractions import Fraction as Fr
def norm(S):
    m=[min(p[j] for p in S) for j in range(3)]; return tuple(sorted(tuple(p[j]-m[j] for j in range(3)) for p in S))
def canon(S): return min(norm(S), norm([tuple(-x for x in p) for p in S]))
F1=[(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]
def affine_rank_basis(S):
    v=[tuple(p[j]-S[0][j] for j in range(3)) for p in S[1:]]
    return v
def is_F1(S):
    """S (7 points de Z^3) = image affine de F1 par x -> o + a*e1 + b*e2 (a,b vecteurs de Z^3) ? (au signe près)"""
    for T in (S, [tuple(-x for x in p) for p in S]):
        Ts=set(T)
        for o in T:
            for pa in T:   # image de (1,0)
                a=tuple(pa[j]-o[j] for j in range(3))
                if a==(0,0,0): continue
                for pb in T:  # image de (0,1)
                    b=tuple(pb[j]-o[j] for j in range(3))
                    img={tuple(o[j]+x*a[j]+y*b[j] for j in range(3)) for x,y in F1}
                    if img==Ts: return True
    return False
nf=0; new=0; ftot=0
for line in open(sys.argv[1]):
    parts=[q for q in line.strip().split("|") if q.strip()]
    sets=[tuple(tuple(map(int,t.split(","))) for t in q.split()) for q in parts]
    dif=lambda S: sorted(tuple(p[j]-q[j] for j in range(3)) for p in S for q in S if p!=q)
    assert all(dif(S)==dif(sets[0]) for S in sets), "cle non exacte"
    cl=sorted({canon(S) for S in sets})
    if len(cl)<2: continue
    nf+=1; ftot+=len(cl)
    if len(cl)>2 or not all(is_F1(S) for S in cl):
        new+=1; print("CANDIDAT :", " || ".join(" ".join(f"{a},{b},{c}" for a,b,c in S) for S in cl))
print(f"{sys.argv[1]} : fibres non triviales = {nf} (classes {ftot}) ; non-F1 ou >=3 classes = {new}")
