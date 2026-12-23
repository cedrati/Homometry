import sympy as sp,sys
from collections import defaultdict
y,z=sp.symbols('y z')
def pol(f): # dict exposants -> Poly sans monome
    a=min(i for i,_ in f);b=min(j for _,j in f);return sp.Poly({(i-a,j-b):c for (i,j),c in f.items()},y,z)
def rho(f): return {(-j,i-j):c for (i,j),c in f.items()}
def build(l):
    A,B=l[1:].split(' deg')[0].split('|');f=defaultdict(int)
    n=len(A.split())
    for s,t in ((1,A),(-1,B)):
        for e in t.split():
            i,j=map(int,e.split(','));f[(i,j)]+=s;f[(j,i)]+=s
    return n,dict(f)
