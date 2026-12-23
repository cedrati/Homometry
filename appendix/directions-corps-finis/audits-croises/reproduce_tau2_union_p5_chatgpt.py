#!/usr/bin/env python3
"""Independent reproduction of Claude's p=5, |A|=4, tau=2 sweep."""
from itertools import combinations
from collections import Counter

P = 5
INV = [0] + [pow(x, P - 2, P) for x in range(1, P)]
ACTIVE = [(w, a) for w in range(1, P) for a in range(P)]

def meet(L1, L2):
    (w1, a1), (w2, a2) = L1, L2
    if w1 == w2:
        return None
    return ((a2 - a1) * INV[(w1 - w2) % P]) % P

def witnesses(V, A):
    lines = [(("h", v), (0, v)) for v in V]
    lines += [(("a", i), L) for i, L in enumerate(A)]
    out = {}
    for (k1, L1), (k2, L2) in combinations(lines, 2):
        t = meet(L1, L2)
        if t is not None:
            out.setdefault(t, []).append((k1, k2))
    return out

def contacts(V, A, X):
    return ({meet((0, v), X) for v in V}
            | {meet(L, X) for L in A if meet(L, X) is not None})

def is_free(V, A, X):
    return contacts(V, A, X) <= set(witnesses(V, A))

def sweep():
    stats = Counter()
    equality_examples = []
    for n in range(1, P):
        for V in combinations(range(P), n):
            for A in combinations(ACTIVE, 4):
                if len(set(A)) != 4:
                    continue
                E = witnesses(V, A)
                T = set(E)
                for X in ACTIVE:
                    if X in A or not contacts(V, A, X) <= T:
                        continue
                    # RET-minimality: every one-element deletion destroys freedom.
                    ret_minimal = True
                    for i in range(4):
                        Aminus = A[:i] + A[i+1:]
                        if is_free(V, Aminus, X):
                            ret_minimal = False
                            break
                    if not ret_minimal:
                        continue

                    pin = {
                        t: {i for i in range(4)
                            if all(("a", i) in pair for pair in pairs)}
                        for t, pairs in E.items()
                    }
                    A1 = {next(iter(s)) for s in pin.values() if len(s) == 1}
                    A2 = set(range(4)) - A1
                    Q = [t for t, s in pin.items() if len(s) == 2]

                    parent = list(range(4))
                    def find(i):
                        while parent[i] != i:
                            parent[i] = parent[parent[i]]
                            i = parent[i]
                        return i
                    for t in Q:
                        i, j = tuple(pin[t])
                        parent[find(i)] = find(j)

                    comps = {}
                    for i in range(4):
                        comps.setdefault(find(i), []).append(i)
                    tau = 0
                    B = []
                    for comp in comps.values():
                        edge_count = sum(1 for t in Q if pin[t] <= set(comp))
                        if len(comp) >= 2 and set(comp) <= A2 and edge_count == len(comp) - 1:
                            tau += 1
                            B.extend(comp)
                    if tau != 2:
                        continue

                    stats["tau=2"] += 1
                    U = {t for t, s in pin.items() if not s}
                    ell = len(T) - n
                    delta = 4 - (ell + 1)
                    stats[f"r-(ell+1)={delta}"] += 1
                    stats[f"|U|-n={len(U)-n}"] += 1
                    if delta == 0:
                        stats[f"equality: |T|={len(T)}, n={n}"] += 1
                        equality_examples.append((V, A, X, T, U))

    return stats, equality_examples

if __name__ == "__main__":
    stats, examples = sweep()
    print(dict(stats))
    assert stats["tau=2"] == 11600
    assert stats["r-(ell+1)=0"] == 4800
    assert stats["equality: |T|=5, n=2"] == 4800
    assert len(examples) == 4800
    print("ASSERTIONS PASSED: all equality cases have T=F_5 and n=2.")
    print("Example:", examples[0])
