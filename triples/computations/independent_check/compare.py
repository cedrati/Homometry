"""Are the two lists of families the same? Each family of one list must be covered by the families of the other,
up to the order of the triples, the order of the two gaps and the exchange of A and B. Random points, exact arithmetic."""
import random
from fractions import Fraction as F
from math import isqrt
random.seed(3)

def first(m):       # six_triples/families*.txt: the gaps of B are given as sides of A
    R = []
    for l in open(f'../six_triples/families{m}.txt'):
        v = list(map(int, l.split())); n = v[2]
        r = [v[3+2*m*i:3+2*m*(i+1)] for i in range(n)]; bs = v[3+2*m*n:]
        s = lambda x, t: x[t//3*2] + x[t//3*2+1] if t % 3 == 2 else x[t//3*2+t % 3]
        R.append([x + [s(x, t) for t in bs] for x in r])
    return R

def second(m):      # families/out*.txt
    R = []
    for l in open(f'families/out{m}.txt'):
        v = list(map(int, l.split())); R.append([v[3+4*m*i:3+4*m*(i+1)] for i in range(v[2])])
    return R

def key(x, m):
    t = [tuple(sorted(x[2*i:2*i+2])) for i in range(2*m)]
    a, b = sorted(t[:m]), sorted(t[m:]); return min((a, b), (b, a))

def point(f):
    c = [random.randint(1, 40) for _ in f]; return [sum(a*r[i] for a, r in zip(c, f)) for i in range(len(f[0]))]

dot = lambda x, y: sum(a*b for a, b in zip(x, y))

def inside(x, f, m):   # 1 or 2 rays: the coefficients follow from the sum and the sum of squares of the gaps
    S, Q = sum(x), dot(x, x)
    if len(f) == 1:
        C = [(F(S, sum(f[0])),)]
    else:
        r, s = f; sr, ss = sum(r), sum(s); a, b, c = dot(r, r), dot(r, s), dot(s, s)
        A = a*ss*ss - 2*b*sr*ss + c*sr*sr; B = 2*b*S*ss - 2*c*S*sr; D = c*S*S - Q*ss*ss
        U = []
        if A == 0:
            if B: U = [F(-D, B)]
        else:
            d = B*B - 4*A*D
            if d >= 0 and isqrt(d)**2 == d: U = [F(-B + e*isqrt(d), 2*A) for e in (1, -1)]
        C = [(u, (S - u*sr)/ss) for u in U]
    return any(min(c) >= 0 and key([dot(c, col) for col in zip(*f)], m) == key(x, m) for c in C)

for m in (4, 5):
    X, Y = first(m), second(m); print(f'{m} triples: {len(X)} families in the first list, {len(Y)} in the second')
    for name, U, W in (('first in second', X, Y), ('second in first', Y, X)):
        out = sum(not any(inside(x, g, m) for g in W) for f in U for x in (point(f) for _ in range(400)))
        print(f'  {name}: {400*len(U)} points, {out} not covered')
