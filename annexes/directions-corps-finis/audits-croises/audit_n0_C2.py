#!/usr/bin/env python3
r"""Exhaustive bounded audit of C2 for V=empty.

Enumerates all distinct active lines Y: x=a+w*t over F_p, all test
actives X outside A, and supports A of size 1..kmax. A is RET-minimal
iff X is free on A and is not free on A\{Y} for every Y in A.

This is a finite-domain check, not a proof for arbitrary p or support size.
"""
from collections import Counter, defaultdict
from itertools import combinations
import argparse


def is_prime(p: int) -> bool:
    """Return whether p is prime."""
    if p < 2:
        return False
    if p % 2 == 0:
        return p == 2
    d = 3
    while d * d <= p:
        if p % d == 0:
            return False
        d += 2
    return True


def run(p: int, kmax: int):
    if not is_prime(p):
        raise ValueError(f"p must be prime; received p={p}")
    lines = [(w, a) for w in range(1, p) for a in range(p)]

    def cross(i, j):
        w, a = lines[i]
        z, b = lines[j]
        if w == z:
            return None
        return ((b - a) * pow(w - z, -1, p)) % p

    total_ret = tau_le_2 = violations = 0
    by_k = {}
    tau_counts = Counter()
    tau_by_k = defaultdict(Counter)

    for k in range(1, min(kmax, len(lines)) + 1):
        row = [0, 0, 0]  # RET, tau<=2, violations
        for A in combinations(range(len(lines)), k):
            pairs = tuple(combinations(A, 2))
            T = {t for i, j in pairs if (t := cross(i, j)) is not None}

            for X in range(len(lines)):
                if X in A:
                    continue
                HX = {t for Y in A if (t := cross(X, Y)) is not None}
                if not HX.issubset(T):
                    continue

                # RET: every single deletion destroys freedom.
                ret = True
                for deleted in A:
                    B = tuple(Y for Y in A if Y != deleted)
                    TB = {
                        t for i, j in combinations(B, 2)
                        if (t := cross(i, j)) is not None
                    }
                    HXB = {
                        t for Y in B if (t := cross(X, Y)) is not None
                    }
                    if HXB.issubset(TB):
                        ret = False
                        break
                if not ret:
                    continue

                total_ret += 1
                row[0] += 1

                # Pin(t) is the intersection of the active sets of all
                # witness pairs at t. With V empty, all witnesses are
                # active-active pairs.
                pins = {}
                for t in T:
                    witnesses = [
                        {i, j} for i, j in pairs if cross(i, j) == t
                    ]
                    pin = set(witnesses[0])
                    for witness in witnesses[1:]:
                        pin.intersection_update(witness)
                    pins[t] = pin

                P1 = {t for t, pin in pins.items() if len(pin) == 1}
                A1 = set().union(*(pins[t] for t in P1)) if P1 else set()
                A2 = set(A) - A1

                adjacency = {Y: set() for Y in A}
                for pin in pins.values():
                    if len(pin) == 2:
                        u, v = tuple(pin)
                        adjacency[u].add(v)
                        adjacency[v].add(u)

                seen = set()
                tau = 0
                for start in A:
                    if start in seen:
                        continue
                    stack = [start]
                    seen.add(start)
                    component = []
                    while stack:
                        u = stack.pop()
                        component.append(u)
                        for v in adjacency[u]:
                            if v not in seen:
                                seen.add(v)
                                stack.append(v)
                    if len(component) >= 2 and all(v in A2 for v in component):
                        edge_count = sum(len(adjacency[v]) for v in component) // 2
                        if edge_count == len(component) - 1:
                            tau += 1

                tau_counts[tau] += 1
                tau_by_k[k][tau] += 1

                if tau <= 2:
                    tau_le_2 += 1
                    row[1] += 1
                    ell = len(T)  # n=0
                    if len(A) > ell + 1:
                        violations += 1
                        row[2] += 1

        by_k[k] = tuple(row)

    print(f"p={p}, V=empty, support sizes 1..{min(kmax, len(lines))}")
    print(f"RET cases: {total_ret}")
    print(f"RET cases with tau<=2: {tau_le_2}")
    print(f"violations of r<=ell'+1: {violations}")
    print("by support size k: (RET, tau<=2, violations)")
    for k, values in by_k.items():
        print(f"  k={k}: {values}")
    print("tau distribution over all RET cases:")
    for tau in sorted(tau_counts):
        print(f"  tau={tau}: {tau_counts[tau]}")
    print("tau distribution by support size:")
    for k in sorted(tau_by_k):
        values = ", ".join(
            f"tau={tau}: {count}" for tau, count in sorted(tau_by_k[k].items())
        )
        print(f"  k={k}: {values or 'none'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("p", type=int)
    parser.add_argument("kmax", type=int)
    args = parser.parse_args()
    if not is_prime(args.p):
        parser.error("p must be prime")
    if args.kmax < 1:
        parser.error("kmax must be at least 1")
    run(args.p, args.kmax)
