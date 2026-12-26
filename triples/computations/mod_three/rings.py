"""Note 30, section 5. Random checks: the rings, the border, moving a symmetric factor, the identity J = -4 K(P) K(Q);
then J on all pairs of twins up to diameter 21."""
import random
from collections import Counter, defaultdict
from itertools import combinations
from axes_check import antisym, product, look
random.seed(5)

def mul(p, q):
    r = [0]*(len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i+j] += a*b
    return tuple(r)

def rnd():
    while True:
        p = (1,) + tuple(random.randint(-2, 2) for _ in range(random.randint(1, 5))) + (1,)
        if p != p[::-1]: return p

def K(p):
    M = [sum(c*i**r for i, c in enumerate(p)) for r in range(4)]
    return M[0]**2*M[3] - 3*M[0]*M[1]*M[2] + 2*M[1]**3

for _ in range(1500):
    p, q = rnd(), rnd(); L = len(p) + len(q) - 2
    f = product(antisym(p), antisym(q)); total = sum(map(abs, f.values()))
    e = sum(map(abs, mul([a-b for a, b in zip(p, p[::-1])], [a-b for a, b in zip(q, q[::-1])])))
    ring = lambda t: max(abs(t[0]), abs(t[1]), abs(t[0]-t[1]))
    assert total == abs(f.get((0, 0), 0)) + 6*sum(abs(v) for (i, j), v in f.items() if 0 <= j < i)
    assert e % 4 == 0 and e >= 4 and sum(abs(v) for k, v in f.items() if ring(k) == L) == 6*e
    h = random.choice([(1, 1), (1, 1, 1), (1, 0, 1), (1, -1, 1), (1, 3, 1)])
    assert product(antisym(mul(p, h)), antisym(q)) == product(antisym(p), antisym(mul(q, h)))
    # on the line (1, 1, -2): sum of v (i + j)^6 / 6! = 4 K(P) K(Q), with z = 1/(xy) and a monomial x^i y^j
    assert sum(v*(i + j)**6 for (i, j), v in f.items()) == 720*4*K(p)*K(q)
print('1500 random products: rings, border, moved factor and leading term checked')

p, q = (1, -1, 0, 1), (1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1)
print('P =', p, 'Q =', q, '-> m, axes not empty, weight:', *look(p, q))
p, q = (1, 0, 0, 1, 1, 1, 1, 0, 0, 1), None
for al, u, v in ((1, 3, 2), (1, 4, 3), (2, 5, 4)):
    p = [0]*(2*al + u + v)
    p[0] = p[-1] = 1
    for i in range(v): p[al + i] += 1
    q = (1, 1, 0, 1)
    e = sum(map(abs, mul([a-b for a, b in zip(p, p[::-1])], [a-b for a, b in zip(q, q[::-1])])))
    print('border', e, 'P =', p, 'Q =', q, '-> sum of absolute values', 24*look(p, q)[0])

n16 = n432 = tot = tot3 = 0
for D in range(5, 22):
    H = defaultdict(list)
    for b in range(1 << (D-1)):
        s = 1 | b << 1 | 1 << D
        if s <= int(bin(s)[2:][::-1], 2): H[tuple((s & s >> d).bit_count() for d in range(1, D+1))].append(s)
    for g in H.values():
        if len(g) < 2: continue
        I = []
        for s in g:
            x = [i for i in range(D+1) if s >> i & 1]
            I.append((len(x), sum(((b-a)*(c-b)*(c-a))**2 for a, b, c in combinations(x, 3))))
        for (n, a), (_, b) in combinations(I, 2):
            tot += 1; n16 += (a-b) % 16 != 0
            if n % 3: tot3 += 1; n432 += (a-b) % 432 != 0
print(f'twins up to diameter 21: {tot} pairs, J not a multiple of 16: {n16}; {tot3} pairs with n not a multiple of 3, J not a multiple of 432: {n432}')
