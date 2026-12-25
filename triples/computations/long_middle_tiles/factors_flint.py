"""Note 24, section 5: factor g with FLINT (independent of SymPy) and test every product of factors for invariance
under the six permutations of x, y, z = 1/(xy), up to sign and a monomial."""
import itertools, flint
ctx = flint.fmpz_mpoly_ctx.get(('x', 'y'), 'lex')
x, y = ctx.gens()
def g(s):
    r, b = s.split('|')
    P = lambda t: sum((x**int(u)*y**int(v) + x**int(v)*y**int(u) for u, v in (e.split('-') for e in t.split())), ctx.from_dict({}))
    return P(r) - P(b)
def terms(h):   # dict exponent -> coefficient
    return {tuple(e): int(c) for e, c in zip(h.monoms(), h.coeffs())}
def act(T, f):  # apply a linear map f on exponents, then normalize (shift to min 0, sign of first coefficient)
    U = {f(a, b): c for (a, b), c in T.items()}
    ma = min(a for a, b in U); mb = min(b for a, b in U)
    U = {(a - ma, b - mb): c for (a, b), c in U.items()}
    k = max(U); s = 1 if U[k] > 0 else -1
    return {e: s * c for e, c in U.items()}
maps = [lambda a, b: (b, a), lambda a, b: (a - b, -b)]   # x<->y ; y<->z (x^a y^b -> x^a z^b = x^(a-b) y^(-b))
inv = lambda a, b: (-a, -b)
S = {'family': "0-4 1-3 3-7 6-10 7-9|0-7 1-9 3-4 3-10 6-7",
     'l5s2 other': "0-13 1-12 3-16 4-15 7-9|0-7 1-15 3-4 9-16 12-13",
     'l6s1': "0-1 0-1 3-16 4-15 7-9 12-13|0-7 0-13 1-12 1-15 3-4 9-16"}
for k, s in S.items():
    G = g(s); c, fac = G.factor()
    P = ctx.from_dict({}) + c
    for f, m in fac: P = P * f**m
    assert P == G
    print(k, '| content', c, '| factors:', [(str(f), m) for f, m in fac])
    found = []
    for e in itertools.product(*[range(m + 1) for f, m in fac]):
        if not any(e): continue
        h = ctx.from_dict({(0, 0): 1})
        for (f, m), n in zip(fac, e): h = h * f**n
        T = terms(h); T0 = act(T, lambda a, b: (a, b))
        if all(act(T, f) == T0 for f in maps):
            found.append((str(h), 'invariant under inversion too' if act(T, inv) == T0 else 'not under inversion'))
    print('   invariant products of factors:', found if found else 'none')
