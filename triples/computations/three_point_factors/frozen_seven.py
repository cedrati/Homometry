"""Note 20, section 2: F = -W (<N> + <N°>), with W a sum of six monomials. Counts the unmatched triples for each size n."""
from collections import Counter
W = [(2, 1), (1, 2), (-1, 1), (1, -1), (-1, -2), (-2, -1)]

def P3(p):  # <p> with z = 1/(xy)
    r = Counter()
    for a, u in p.items():
        for b, v in p.items():
            for c, w in p.items(): r[a - c, b - c] += u * v * w
    return r

def mul(f, g):
    r = Counter()
    for (a, b), u in f.items():
        for (c, d), v in g.items(): r[a + c, b + d] += u * v
    return Counter({k: v for k, v in r.items() if v})

def sym(f, s):  # f + s f°
    r = Counter(f)
    for (a, b), v in f.items(): r[-a, -b] += s * v
    return Counter({k: v for k, v in r.items() if v})

# identity <P> - <P°> = -W (1-x)(1-y)(1-z)
U = sym(P3({0: 1, 2: -1, 3: 1}), -1)
D = Counter({k: v for k, v in P3({0: 1, 1: -1}).items() if v})
assert U == mul(Counter({w: -1 for w in W}), D)

def m(n):
    F = mul(Counter({w: -1 for w in W}), sym(P3({0: 1, n - 3: -1, n: 1, n + 3: -1}), 1))
    return sum(map(abs, F.values())) / 24

# the same F, from the sets themselves
def direct(n):
    C = {0, n - 1, n, n + 5} | set(range(3, n - 3))
    A, B = ({a: 1 for a in C | e} for e in ({1, n + 1}, {n - 2, n + 4}))
    F = sym(P3(A), 1)
    for k, v in sym(P3(B), 1).items(): F[k] -= v
    return sum(map(abs, F.values())) / 24

print({n: (m(n), direct(n)) for n in range(10, 21)})
print({n: m(n) for n in (50, 1000, 10**9)})
