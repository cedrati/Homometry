#!/usr/bin/env python3
"""Independent exact check of matching-count factorial signatures (k=7)."""
from collections import Counter
from itertools import combinations
from math import factorial, prod

FAMILIES = {
    "F1 (u,c)=(1,13)": (
        [0, 1, 3, 6, 13, 14, 18],
        [0, 3, 5, 6, 13, 17, 18],
        32,
    ),
    "sporadique 1": (
        [0, 4, 5, 8, 10, 15, 17],
        [0, 2, 4, 7, 11, 12, 17],
        96,
    ),
    "sporadique 2": (
        [0, 1, 7, 9, 11, 12, 15],
        [0, 1, 3, 4, 9, 11, 15],
        128,
    ),
    "sporadique 3": (
        [0, 3, 5, 7, 10, 11, 12],
        [0, 2, 4, 5, 7, 11, 12],
        1728,
    ),
    "sporadique 4": (
        [0, 2, 7, 8, 9, 12, 15],
        [0, 5, 6, 8, 12, 13, 15],
        384,
    ),
    "sporadique 5": (
        [0, 3, 4, 6, 11, 15, 16],
        [0, 1, 4, 5, 11, 13, 16],
        64,
    ),
}

def profile(points):
    return Counter(points[j] - points[i] for i, j in combinations(range(len(points)), 2))

for name, (A, B, expected) in FAMILIES.items():
    pa, pb = profile(A), profile(B)
    assert pa == pb, f"distance profiles differ: {name}"
    histogram = Counter(pa.values())
    count = prod(factorial(m) for m in pa.values())
    assert count == expected, (name, count, expected)
    print(f"{name}: multiplicity histogram={dict(sorted(histogram.items()))}; "
          f"product={count}; expected={expected}; OK")
print("All six exact checks passed.")
