#!/usr/bin/env python3
"""Certify the p=7 restricted C+ counterexample under RET and classify all subsets."""
from itertools import combinations

P = 7
V = {0}
A = [(0, 1), (1, 1), (0, 2), (2, 2)]  # (a,w): x=a+w*t
X = (0, 4)

def value(line, t):
    a, w = line
    return (a + w*t) % P

def meet(L1, L2):
    a1, w1 = L1
    a2, w2 = L2
    if w1 == w2:
        return None
    return ((a2-a1) * pow((w1-w2) % P, -1, P)) % P

def witnesses(active):
    lines = [(("Y", i), L) for i, L in enumerate(active, 1)]
    lines += [(("P", v), (v, 0)) for v in sorted(V)]
    E = {}
    for (id1, L1), (id2, L2) in combinations(lines, 2):
        t = meet(L1, L2)
        if t is not None:
            E.setdefault(t, []).append((id1, id2))
    return E

def contacts(active):
    H = {t for t in range(P) if value(X, t) in V}
    for Y in active:
        t = meet(X, Y)
        if t is not None:
            H.add(t)
    return H

def pins(pairs):
    active_sets = [
        {i for kind, i in pair if kind == "Y"}
        for pair in pairs
    ]
    return set.intersection(*active_sets) if active_sets else set()

def audit(active):
    E = witnesses(active)
    T = set(E)
    Hx = contacts(active)
    pin = {t: pins(E[t]) for t in sorted(T)}
    return T, Hx, E, pin

def graph_tau(active, q, p1, pin_by_time):
    """Count nontrivial tree components of H wholly contained in A2."""
    a1 = set().union(*(set(pin) for pin in p1.values())) if p1 else set()
    a2 = set(range(1, len(active) + 1)) - a1
    adjacency = {i: set() for i in range(1, len(active) + 1)}
    for t in q:
        u, v = tuple(pin_by_time[t])
        adjacency[u].add(v)
        adjacency[v].add(u)
    seen = set()
    tau = 0
    for start in adjacency:
        if start in seen:
            continue
        stack = [start]
        component = set()
        edge_twice = 0
        while stack:
            u = stack.pop()
            if u in seen:
                continue
            seen.add(u)
            component.add(u)
            edge_twice += len(adjacency[u])
            stack.extend(adjacency[u] - seen)
        edges_count = edge_twice // 2
        if len(component) >= 2 and component <= a2 and edges_count == len(component) - 1:
            tau += 1
    return tau

def main():
    T, Hx, E, pin = audit(A)
    assert T == {0, 1, 5, 6}
    assert Hx == {0, 1, 5}
    assert Hx <= T
    assert pin == {0: set(), 1: {2, 3}, 5: {1, 4}, 6: set()}

    D = [{t for t in range(P) if value(Y, t) in V} for Y in A]
    assert D == [{0}, {6}, {0}, {6}]

    Q = {t for t, s in pin.items() if len(s) == 2}
    P1 = {t: s for t, s in pin.items() if len(s) == 1}
    U = {t for t, s in pin.items() if len(s) == 0}
    assert Q == {1, 5}
    assert P1 == {}
    assert U == {0, 6}

    edges = {tuple(sorted(pin[t])) for t in Q}
    assert edges == {(2, 3), (1, 4)}
    tau = graph_tau(A, Q, P1, pin)
    assert tau == 2

    expected = {
        1: ({0, 1, 6}, {0, 1, 5}, {5}),
        2: ({0, 5, 6}, {0, 1}, {1}),
        3: ({0, 5, 6}, {0, 1, 5}, {1}),
        4: ({0, 1, 6}, {0, 5}, {5}),
    }
    for i in range(4):
        reduced = A[:i] + A[i+1:]
        Tr = set(witnesses(reduced))
        Hr = contacts(reduced)
        assert (Tr, Hr, Hr-Tr) == expected[i+1]

    # Exhaustively classify all 2^4 subsets; freedom is not monotone.
    free_subsets = []
    subset_results = []
    for mask in range(1 << len(A)):
        subset = [A[i] for i in range(len(A)) if mask & (1 << i)]
        Ts, Hs, _, _ = audit(subset)
        is_free = Hs <= Ts
        indices = tuple(i + 1 for i in range(len(A)) if mask & (1 << i))
        subset_results.append((indices, is_free))
        if is_free:
            free_subsets.append(indices)
    expected_free = {(1,), (3,), (1, 3), (1, 2, 3, 4)}
    assert set(free_subsets) == expected_free

    support_size = len(A)
    ell = len(T) - len(V)
    assert (support_size, ell, tau, len(T), P-2) == (4, 3, 2, 4, 5)
    assert support_size == ell + 1
    assert len(T) <= P-2

    print("T =", sorted(T), "H_X(A) =", sorted(Hx))
    print("Pins =", {t: sorted(s) for t, s in pin.items()})
    print("D_Y =", [sorted(d) for d in D])
    print("Q =", sorted(Q), "P1 =", sorted(P1), "U =", sorted(U))
    print("edges =", sorted(edges), "tau =", tau)
    print("|A| =", support_size, "ell =", ell, "rank r(X,A) = 1")
    for i, (Tr, Hr, missing) in expected.items():
        print(f"remove Y{i}: T={sorted(Tr)}, H_X={sorted(Hr)}, missing={sorted(missing)}")
    print("Free subsets:")
    for indices, is_free in subset_results:
        if is_free:
            print("  ", indices)
    print("RET: true; INC: false; MIN: false.")
    print("CERTIFIED: tau=2, |A|=ell+1, |T|<=p-2 under RET only.")

if __name__ == "__main__":
    main()
