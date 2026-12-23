# Outils independants : evenements, epinglage, A1/A2, graphe Q, tau, pour un support minimal.
import itertools
def inv(x, p): return pow(x % p, p - 2, p)
def lines(V, M): return [("h", v, 0, v) for v in sorted(V)] + [("Y", i, w, a) for i, (w, a) in enumerate(M)]
def events(V, M, p):
    """dict instant -> liste de paires (noms) de droites qui se rencontrent a cet instant."""
    ev = {}
    L = lines(V, M)
    for (k1, i1, w1, a1), (k2, i2, w2, a2) in itertools.combinations(L, 2):
        if w1 == w2: continue
        t = ((a2 - a1) * inv(w1 - w2, p)) % p
        ev.setdefault(t, []).append(frozenset({(k1, i1), (k2, i2)}))
    return ev
def T_of(V, M, p): return set(events(V, M, p))
def free(V, M, X, p): return T_of(V, list(M) + [X], p) == T_of(V, M, p)
def minimal_support(V, M, X, p):
    for s in range(0, len(M) + 1):
        for S in itertools.combinations(M, s):
            if free(V, list(S), X, p): return list(S)
def pin_structure(V, A, p):
    """A : support minimal. Renvoie pins[t] = ensemble des actifs (indices) qui epinglent t, et les objets du theoreme C."""
    ev = events(V, A, p); k = len(A)
    pins = {}
    for t, pairs in ev.items():
        who = {i for i in range(k) if all(("Y", i) in pr for pr in pairs)}
        if who: pins[t] = who
    P1 = {t for t, w in pins.items() if len(w) == 1}; Q = {t for t, w in pins.items() if len(w) == 2}
    A1 = {i for i in range(k) if any(i in pins[t] for t in P1)}; A2 = set(range(k)) - A1
    edges = [tuple(sorted(pins[t])) for t in Q]
    # composantes du graphe H (sommets 0..k-1, aretes Q)
    parent = list(range(k))
    def f(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for a, b in edges: parent[f(a)] = f(b)
    comps = {}
    for i in range(k): comps.setdefault(f(i), set()).add(i)
    tau = 0
    for c in comps.values():
        e = sum(1 for a, b in edges if a in c)
        if len(c) >= 2 and c <= A2 and e == len(c) - 1: tau += 1
    D = {i: {((v - A[i][1]) * inv(A[i][0], p)) % p for v in V} for i in range(k)}
    return pins, P1, Q, A1, A2, edges, tau, D, ev
