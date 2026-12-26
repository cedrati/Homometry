"""Independent check from the definition: U = P(x)P(y)P(z) - P(1/x)P(1/y)P(1/z) with z = 1/(xy),
F = U V by convolution in Z[x^+-1, y^+-1]. Reads lines with P=a,b,c Q=d,e,f; prints |F|_1, axes mass, weight, t(P), t(Q)."""
import sys, re
from collections import defaultdict

def bracket(p):
    U = defaultdict(int)
    t = [(i, c) for i, c in enumerate(p) if c]
    for i, a in t:
        for j, b in t:
            for k, c in t:
                U[(i - k, j - k)] += a * b * c      # x^i y^j z^k, z = 1/(xy)
                U[(k - i, k - j)] -= a * b * c      # mirror P(1/x)...
    return {e: v for e, v in U.items() if v}

def conv(U, V):
    F = defaultdict(int)
    for (a, b), u in U.items():
        for (c, d), v in V.items():
            F[(a + c, b + d)] += u * v
    return {e: v for e, v in F.items() if v}

def check(p, q):
    U, V = bracket(p), bracket(q)
    F = conv(U, V)
    N = sum(map(abs, F.values()))
    ax = sum(abs(v) for (a, b), v in F.items() if a == 0 or b == 0 or a == b)
    return N, ax, sum(p) * sum(q), sum(map(abs, U.values())) / 12, sum(map(abs, V.values())) / 12

if __name__ == '__main__':
    for line in sys.stdin:
        m = re.search(r'P=([-\d,]+) Q=([-\d,]+)', line)
        if not m: continue
        p = [int(x) for x in m.group(1).split(',')]; q = [int(x) for x in m.group(2).split(',')]
        assert p[0] == p[-1] == 1 and q[0] == q[-1] == 1 and p != p[::-1] and q != q[::-1]
        N, ax, w, tp, tq = check(p, q)
        print(f'|F|_1={N} m={N/24:g} axes={ax} weight={w} t(P)={tp:g} t(Q)={tq:g}  P={p} Q={q}')
