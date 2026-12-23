#!/usr/bin/env python3
"""Exact pilot: homometric reconstruction from polynomial autocorrelation.

Pure Python standard library. No floating point, CAS, PARI, Sage or SymPy.
It certifies the factor allocation for the F1(1,13) example only.
"""
from collections import Counter
from itertools import product

# Coefficients are stored low degree first.
def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return tuple(a)

def add(a, b):
    c = [0] * max(len(a), len(b))
    for i, v in enumerate(a):
        c[i] += v
    for i, v in enumerate(b):
        c[i] += v
    return trim(c)

def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return trim(c)

def reciprocal(a):
    return trim(tuple(reversed(a)))

def from_support(S):
    a = [0] * (max(S) + 1)
    for i in S:
        a[i] += 1
    return trim(a)

def support(a):
    return tuple(i for i, c in enumerate(a) if c)

def autocorrelation(a):
    # Coefficient at lag d is the number of ordered pairs (i,j) with i-j=d.
    S = support(a)
    out = Counter()
    for i in S:
        for j in S:
            out[i-j] += 1
    return out

# Polynomial arithmetic over F_2, encoded as integers (bit i = coefficient x^i).
def f2_degree(a):
    return a.bit_length() - 1

def f2_mod(a, f):
    df = f2_degree(f)
    while a and f2_degree(a) >= df:
        a ^= f << (f2_degree(a) - df)
    return a

def f2_mulmod(a, b, f):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        a = f2_mod(a, f)
    return f2_mod(out, f)

def f2_gcd(a, b):
    while b:
        a, b = b, f2_mod(a, b)
    return a

def f2_pow_x_2k(k, f):
    x = f2_mod(0b10, f)
    for _ in range(k):
        x = f2_mulmod(x, x, f)
    return x

def prime_divisors(n):
    out, d = [], 2
    while d*d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out

def irreducible_over_f2(a):
    # Rabin criterion: x^(2^n)=x mod f and
    # gcd(x^(2^(n/q))-x,f)=1 for each prime q | n.
    f = sum((c & 1) << i for i, c in enumerate(a))
    n = f2_degree(f)
    if n <= 0:
        return False
    if f2_pow_x_2k(n, f) != f2_mod(0b10, f):
        return False
    for q in prime_divisors(n):
        v = f2_pow_x_2k(n // q, f) ^ f2_mod(0b10, f)
        if f2_gcd(v, f) != 1:
            return False
    return True

def normalized_reflection(S):
    reflected = tuple(sorted(max(S)-x for x in S))
    return min(tuple(sorted(S)), reflected)

def main():
    A = (0, 1, 3, 6, 13, 14, 18)
    B = (0, 3, 5, 6, 13, 17, 18)
    PA, PB = from_support(A), from_support(B)
    assert autocorrelation(PA) == autocorrelation(PB)

    # F_A, F_B are reciprocal cubics; G has degree 15.
    FA = (1, 0, -1, 1)       # x^3 - x^2 + 1
    FB = (1, -1, 0, 1)      # x^3 - x + 1
    G = (1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1)
    assert reciprocal(FA) == FB
    GR = reciprocal(G)

    assert mul(FA, G) == PA
    assert mul(FB, G) == PB
    h = mul(mul(FA, FB), mul(G, GR))
    assert h == mul(PA, reciprocal(PA))
    assert h == mul(PB, reciprocal(PB))

    # Mod-2 irreducibility implies irreducibility over Q for these
    # primitive monic integer polynomials (Gauss lemma).
    for name, f in (("F_A", FA), ("F_B", FB), ("G", G), ("G#", GR)):
        assert irreducible_over_f2(f), name + " is not certified irreducible mod 2"

    candidates = []
    for cubic, long_factor in product((FA, FB), (G, GR)):
        p = mul(cubic, long_factor)
        S = support(p)
        assert all(c in (0, 1) for c in p)
        assert len(S) == 7 and S[0] == 0 and S[-1] == 18
        assert autocorrelation(p) == autocorrelation(PA)
        candidates.append(S)

    expected = {
        A,
        B,
        (0, 1, 5, 12, 13, 15, 18),
        (0, 1, 4, 5, 12, 15, 17, 18),
    }
    assert set(candidates) == expected
    assert len(candidates) == 4

    classes = {normalized_reflection(S) for S in candidates}
    assert len(classes) == 2

    print("A and B have identical exact autocorrelations: OK")
    print("Factorization identity h = F_A F_B G G#: OK")
    print("Irreducibility certificates over F_2: 4/4 OK")
    print("Admissible factor allocations: 4")
    for S in sorted(candidates):
        print(" ", S)
    print("Reflection classes: 2")
    print("Scope: exhaustive for this h under normalized 0/1-polynomial convention only.")

if __name__ == "__main__":
    main()
