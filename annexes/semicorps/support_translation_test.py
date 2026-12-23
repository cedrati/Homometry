#!/usr/bin/env python3
"""Exhaustive colored-support translation test for the n=7 Nagy–Zhou support.

This checks only translations in (Z/7Z)^2 that preserve the two coefficient
colors. It is NOT an isotopy test and does not replace the monomiality argument
in Nagy–Zhou, Theorem 5.4.
"""
from itertools import product

P = 7
BASE = (
    ((1, 2), (1, -1), (-2, -1)),   # coefficient 1
    ((2, 1), (-1, 1), (-1, -2)),   # coefficient w
)

def mod_pair(pair, scalar=1, shift=(0, 0)):
    a, b = pair
    u, v = shift
    return ((scalar * a + u) % P, (scalar * b + v) % P)

def colored_support(s, shift=(0, 0)):
    return tuple(
        tuple(sorted(mod_pair(pair, scalar=s, shift=shift) for pair in color))
        for color in BASE
    )

def main():
    matches = []
    for s, t in product(range(1, P), repeat=2):
        shifts = [
            (u, v)
            for u, v in product(range(P), repeat=2)
            if colored_support(s, (u, v)) == colored_support(t)
        ]
        if shifts:
            matches.append((s, t, shifts))
    expected = [(s, s, [(0, 0)]) for s in range(1, P)]
    assert matches == expected, (matches, expected)
    print("parameter pairs tested:", (P - 1) ** 2)
    print("translations per pair:", P ** 2)
    print("matches:", matches)
    print("Conclusion: only s=t with zero translation.")

if __name__ == "__main__":
    main()
