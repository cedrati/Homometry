#!/usr/bin/env python3
"""Corrected v2 exact autocorrelation pilot for F1(1,13).

Pure Python standard library. No floating point, CAS, PARI, Sage or SymPy.
The original v1 is intentionally retained as historical record; v2 corrects
a transcription error in the coefficient list of G and in one reflected set.
"""
from collections import Counter
from itertools import product

def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:
        a.pop()
    return tuple(a)

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return trim(c)

def reciprocal(a):
    return trim(tuple(reversed(a)))

def from_support(S):
    a=[0]*(max(S)+1)
    for i in S:
        a[i]+=1
    return trim(a)

def support(a):
    return tuple(i for i,c in enumerate(a) if c)

def autocorrelation(a):
    S=support(a)
    out=Counter()
    for i in S:
        for j in S:
            out[i-j]+=1
    return out

# GF(2) polynomials are encoded as integers; bit i is coefficient of x^i.
def degree(a):
    return a.bit_length()-1

def rem_mod(a,f):
    df=degree(f)
    while a and degree(a)>=df:
        a ^= f << (degree(a)-df)
    return a

def mul_mod(a,b,f):
    out=0
    while b:
        if b&1:
            out ^= a
        b >>= 1
        a=rem_mod(a<<1,f)
    return rem_mod(out,f)

def rem_poly(a,b):
    while a and degree(a)>=degree(b):
        a ^= b << (degree(a)-degree(b))
    return a

def gcd_poly(a,b):
    while b:
        a,b=b,rem_poly(a,b)
    return a

def prime_divisors(n):
    out=[]
    d=2
    while d*d<=n:
        if n%d==0:
            out.append(d)
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        out.append(n)
    return out

def frobenius_x(k,f):
    x=rem_mod(0b10,f)
    for _ in range(k):
        x=mul_mod(x,x,f)
    return x

def irreducible_over_f2(poly):
    f=sum((int(c)&1)<<i for i,c in enumerate(poly))
    n=degree(f)
    if n<=0 or (f&1)==0:
        return False
    if frobenius_x(n,f)!=rem_mod(0b10,f):
        return False
    for q in prime_divisors(n):
        test=frobenius_x(n//q,f)^rem_mod(0b10,f)
        if gcd_poly(test,f)!=1:
            return False
    return True

def reflection_class(S):
    S=tuple(sorted(S))
    R=tuple(sorted(max(S)-x for x in S))
    return min(S,R)

def main():
    A=(0,1,3,6,13,14,18)
    B=(0,3,5,6,13,17,18)
    PA,PB=from_support(A),from_support(B)
    assert autocorrelation(PA)==autocorrelation(PB)

    FA=(1,0,-1,1)  # x^3 - x^2 + 1
    FB=(1,-1,0,1)  # x^3 - x + 1
    # Correct coefficients: degrees 0,1,2,3,13,14,15.
    G=(1,1,1,1,0,0,0,0,0,0,0,0,0,1,1,1)
    GR=reciprocal(G)

    assert reciprocal(FA)==FB
    assert mul(FA,G)==PA
    assert mul(FB,G)==PB
    h=mul(mul(FA,FB),mul(G,GR))
    assert h==mul(PA,reciprocal(PA))
    assert h==mul(PB,reciprocal(PB))

    for name,f in (("F_A",FA),("F_B",FB),("G",G),("G#",GR)):
        assert irreducible_over_f2(f), name+" irreducibility mod 2 failed"

    candidates=[]
    for cubic,long_factor in product((FA,FB),(G,GR)):
        p=mul(cubic,long_factor)
        S=support(p)
        assert all(c in (0,1) for c in p)
        assert len(S)==7 and S[0]==0 and S[-1]==18
        assert autocorrelation(p)==autocorrelation(PA)
        candidates.append(S)

    expected={
        A,
        B,
        (0,1,5,12,13,15,18),
        (0,4,5,12,15,17,18),
    }
    assert set(candidates)==expected
    assert len(candidates)==4
    classes={reflection_class(S) for S in candidates}
    assert len(classes)==2

    print("A and B exact autocorrelations: OK")
    print("h = F_A F_B G G#: OK")
    print("Irreducibility over F_2: 4/4 OK")
    print("Admissible allocations: 4")
    for S in sorted(candidates):
        print(S)
    print("Reflection classes:",len(classes))
    print("Scope: exhaustive for this h and normalized 0/1-polynomials only.")

if __name__=="__main__":
    main()
