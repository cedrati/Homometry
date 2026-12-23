#!/usr/bin/env python3
"""Independent third certificate for the F1 isolation calculation.

No PARI, SymPy, Sage, or floating point is used.
The rank certificate combines exact integer kernel inclusion, an explicit
unit maximal minor of the proposed basis, and modular Gaussian elimination
over F_1000003. If E has s independent rows in ker(M), and rank(M mod p)=14-s,
then rank_Q(M)=14-s and ker(M) intersect Z^14 is exactly the lattice Z E.
"""
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd

P = 1_000_003
LA = [(0,0),(1,0),(3,0),(6,0),(0,1),(1,1),(5,1)]
LB = [(0,0),(3,0),(5,0),(6,0),(0,1),(4,1),(5,1)]

def pair_differences(L):
    return [(i,j,(L[j][0]-L[i][0], L[j][1]-L[i][1]))
            for i,j in combinations(range(7),2)]

DA, DB = pair_differences(LA), pair_differences(LB)

def canonical_form(f):
    return min(f, (-f[0],-f[1]))

def exceptional_ratios():
    forms = sorted({canonical_form(f) for _,_,f in DA})
    assert {canonical_form(f) for _,_,f in DB} == set(forms)
    out = set()
    for (a,b),(c,d) in combinations(forms+[(0,0)],2):
        for sign in (1,-1):
            den = b-sign*d
            if den:
                out.add(Fraction(sign*c-a,den))
    return sorted(out)

def canonical_set(S):
    return min(tuple(sorted(sign*x-min(sign*y for y in S) for x in S))
               for sign in (1,-1))

ONE_A = [1]*7+[0]*7
ONE_B = [0]*7+[1]*7
U = [p[0] for p in LA]+[p[0] for p in LB]
C = [p[1] for p in LA]+[p[1] for p in LB]
E_F1 = [ONE_A,ONE_B,U,C]

def evaluate_form(f,u,c):
    return f[0]*u+f[1]*c

def matching_matrices(u,c):
    ga,gb=defaultdict(list),defaultdict(list)
    for i,j,f in DA:
        v=evaluate_form(f,u,c)
        ga[abs(v)].append((i,j,1 if v>0 else -1))
    for i,j,f in DB:
        v=evaluate_form(f,u,c)
        gb[abs(v)].append((i,j,1 if v>0 else -1))
    assert sorted(ga)==sorted(gb)
    assert all(len(ga[k])==len(gb[k]) for k in ga)
    groups=[(ga[k],gb[k]) for k in sorted(ga)]
    for choices in product(*[list(permutations(b)) for a,b in groups]):
        rows=[]
        for (ag,bg),choice in zip(groups,choices):
            for (i,j,sa),(k,l,sb) in zip(ag,choice):
                e=sa*sb
                row=[0]*14
                row[j]+=1
                row[i]-=1
                row[7+l]-=e
                row[7+k]+=e
                rows.append(row)
        assert len(rows)==21
        yield rows

def annihilates(M,E):
    return all(sum(a*b for a,b in zip(row,v))==0
               for row in M for v in E)

def rank_mod(M,p=P):
    A=[[x%p for x in row] for row in M]
    m,n=len(A),len(A[0])
    r=0
    for j in range(n):
        pivot=next((i for i in range(r,m) if A[i][j]),None)
        if pivot is None:
            continue
        A[r],A[pivot]=A[pivot],A[r]
        inv=pow(A[r][j],-1,p)
        A[r]=[(x*inv)%p for x in A[r]]
        for i in range(m):
            if i!=r and A[i][j]:
                q=A[i][j]
                A[i]=[(x-q*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==m:
            break
    return r

def det_bareiss(A):
    A=[list(row) for row in A]
    n=len(A)
    if n==0:
        return 1
    sign,previous=1,1
    for k in range(n-1):
        if A[k][k]==0:
            pivot=next((i for i in range(k+1,n) if A[i][k]),None)
            if pivot is None:
                return 0
            A[k],A[pivot]=A[pivot],A[k]
            sign=-sign
        pivot=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator=A[i][j]*pivot-A[i][k]*A[k][j]
                assert numerator%previous==0
                A[i][j]=numerator//previous
        for i in range(k+1,n):
            A[i][k]=0
        previous=pivot
    return sign*A[n-1][n-1]

def unit_minor(E):
    s=len(E)
    for cols in combinations(range(14),s):
        minor=[[E[i][j] for i in range(s)] for j in cols]
        d=det_bareiss(minor)
        if abs(d)==1:
            return tuple(j+1 for j in cols),d
    raise AssertionError("no unit maximal minor: expected lattice not primitive")

def check_family(u,c,expected):
    total=Counter()
    for M in matching_matrices(u,c):
        if annihilates(M,E_F1):
            family="F1"
            E=E_F1
            rank_target=10
        else:
            family="special"
            E=expected
            rank_target=11
        assert annihilates(M,E), (u,c,family,"kernel inclusion failed")
        rm=rank_mod(M)
        assert rm==rank_target, (u,c,family,"modular rank",rm,rank_target)
        total[(family,rm)]+=1
    return total

def is_prime_trial(n):
    if n < 2:
        return False
    d=2
    while d*d <= n:
        if n%d==0:
            return False
        d+=1
    return True

def main():
    assert is_prime_trial(P), "P must be prime for modular rank"
    rp=exceptional_ratios()
    assert len(rp)==35
    print("R' candidate ratios:",len(rp))
    generic=Fraction(20)
    assert generic not in set(rp)
    cols,det=unit_minor(E_F1)
    print("F1 basis unit minor (1-based columns):",cols,"det=",det)
    generic_counts=check_family(1,20,E_F1)
    assert generic_counts==Counter({("F1",10):32})
    print("Generic matchings:",dict(generic_counts))
    special=[]
    for t in rp:
        u,c=t.denominator,t.numerator
        A=[evaluate_form(p,u,c) for p in LA]
        B=[evaluate_form(p,u,c) for p in LB]
        if len(set(A))<7 or len(set(B))<7 or canonical_set(A)==canonical_set(B):
            continue
        X=A+B
        g=0
        for x in X:
            g=gcd(g,x)
        assert g>0
        X=[x//g for x in X]
        E=[ONE_A,ONE_B,X]
        unit_cols,unit_det=unit_minor(E)
        counts=check_family(u,c,E)
        assert counts.get(("F1",10),0)==32
        assert all(fam in ("F1","special") for fam,_ in counts)
        special.append((t,counts,unit_cols,unit_det))
        print(f"t={str(t):>5}: {dict(counts)}; unit minor cols={unit_cols}, det={unit_det}")
    assert len(special)==22
    total=sum(sum(counts.values()) for _,counts,_,_ in special)
    assert total==13440
    print("Admissible nontrivial special ratios:",len(special))
    print("Total special matchings checked:",total)
    print("All checks passed; no matching outside F1 / its special dilation.")

if __name__=="__main__":
    main()
