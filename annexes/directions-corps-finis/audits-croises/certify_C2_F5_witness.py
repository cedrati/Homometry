#!/usr/bin/env python3
"""Reproduce the explicit F_5 equality witness for PR-16 theorem C2.

No third-party dependencies. Lines are represented as x = a + w*t.
A witness pair at t consists of two distinct, non-parallel arrangement
lines with the same x-coordinate at t.
"""

from itertools import combinations

P = 5
V = {0, 1}
ACTIVE = [
    (0, 1),  # Y1: x=t
    (1, 1),  # Y2: x=1+t
    (0, 4),  # Y3: x=4t
    (1, 4),  # Y4: x=1+4t
]
X = (2, 1)  # x=2+t


def value(line, t):
    a, w = line
    return (a + w * t) % P


def witnesses(active):
    """Map each time to all witness pairs; labels are ('Y',i) or ('P',v)."""
    lines = [("Y", i, line) for i, line in enumerate(active, start=1)]
    lines += [("P", v, (v, 0)) for v in sorted(V)]
    result = {}
    for t in range(P):
        pairs = []
        for left, right in combinations(lines, 2):
            kind1, id1, line1 = left
            kind2, id2, line2 = right
            if line1[1] == line2[1]:
                continue
            if value(line1, t) == value(line2, t):
                pairs.append(((kind1, id1), (kind2, id2)))
        if pairs:
            result[t] = pairs
    return result


def test_contacts(active):
    """Times X visits a passive or intersects an active line in active."""
    contacts = {t for t in range(P) if value(X, t) in V}
    for line in active:
        if X[1] != line[1]:
            contacts.update(
                t for t in range(P) if value(X, t) == value(line, t)
            )
    return contacts


def pins(pair_list):
    active_sets = [
        {identifier for kind, identifier in pair if kind == "Y"}
        for pair in pair_list
    ]
    return set.intersection(*active_sets) if active_sets else set()


def audit(active):
    w = witnesses(active)
    T = set(w)
    Hx = test_contacts(active)
    pin_by_time = {t: pins(w[t]) for t in sorted(T)}
    return T, Hx, w, pin_by_time


def main():
    T, Hx, w, pin_by_time = audit(ACTIVE)

    assert [set(t for t in range(P) if value(line, t) in V)
            for line in ACTIVE] == [
                {0, 1}, {0, 4}, {0, 4}, {0, 1}
            ]
    assert T == set(range(P))
    assert Hx == {2, 3, 4}
    assert pin_by_time == {
        0: set(), 1: set(), 2: {2, 3}, 3: {1, 4}, 4: set()
    }

    Q = {t for t, pin in pin_by_time.items() if len(pin) == 2}
    P1 = {t for t, pin in pin_by_time.items() if len(pin) == 1}
    U = {t for t, pin in pin_by_time.items() if len(pin) == 0}
    assert Q == {2, 3}
    assert P1 == set()
    assert U == {0, 1, 4}

    print("Witness pairs by time:")
    for t in range(P):
        print(f"  t={t}: {w[t]}")
    print("Pins:", {t: sorted(s) for t, s in pin_by_time.items()})
    print("T =", sorted(T), "H_X(A) =", sorted(Hx))
    print("Q =", sorted(Q), "P1 =", sorted(P1), "U =", sorted(U))
    print("H edges = {(Y2,Y3), (Y1,Y4)}; tau = 2")

    expected = {
        1: ({0, 1, 2, 4}, {2, 3, 4}, 3),
        2: ({0, 1, 3, 4}, {2, 3, 4}, 2),
        3: ({0, 1, 3, 4}, {2, 3, 4}, 2),
        4: ({0, 1, 2, 4}, {3, 4}, 3),
    }
    for removed in range(1, 5):
        reduced = ACTIVE[:removed - 1] + ACTIVE[removed:]
        Tr, Hxr, _, _ = audit(reduced)
        expected_T, expected_H, missing = expected[removed]
        assert Tr == expected_T
        assert Hxr == expected_H
        assert Hxr - Tr == {missing}
        print(
            f"remove Y{removed}: T={sorted(Tr)}, "
            f"H_X={sorted(Hxr)}, missing={missing}"
        )

    # Certify MIN, not merely RET: inspect every one of the 16 subsets.
    free_subsets = []
    subset_rows = []
    for k in range(len(ACTIVE) + 1):
        for indices in combinations(range(len(ACTIVE)), k):
            subset = [ACTIVE[i] for i in indices]
            Ts, Hs, _, _ = audit(subset)
            is_free = Hs.issubset(Ts)
            subset_rows.append((indices, Ts, Hs, is_free))
            if is_free:
                free_subsets.append(indices)

    assert len(subset_rows) == 16
    assert free_subsets == [(0, 1, 2, 3)]
    print("All 16 subsets checked:")
    for indices, Ts, Hs, is_free in subset_rows:
        label = "A" if len(indices) == len(ACTIVE) else (
            "empty" if not indices else "{" + ",".join(str(i + 1) for i in indices) + "}"
        )
        print(
            f"  {label}: T={sorted(Ts)}, H_X={sorted(Hs)}, "
            f"free={is_free}"
        )
    print("MIN certified: exactly the full support is free.")

    r = len(ACTIVE)
    ell = len(T) - len(V)
    assert r == 4 and ell == 3 and r == ell + 1
    print(f"r={r}, ell={ell}, r=ell+1: certified")


if __name__ == "__main__":
    main()
