"""Meet the twins: two different sets with exactly the same distances.

Run:  python3 demo.py      (standard library only)
"""
from collections import Counter
from itertools import combinations

A = (0, 1, 2, 3, 4, 6, 7, 8, 11)
B = (0, 1, 4, 5, 6, 7, 8, 9, 11)


def distances(points):
    """All pairwise distances, with repetitions."""
    return Counter(b - a for a, b in combinations(sorted(points), 2))


def triples(points):
    """All three-point patterns, written as their two gaps, order ignored."""
    return Counter(tuple(sorted((b - a, c - b))) for a, b, c in combinations(sorted(points), 3))


def draw(points):
    return " ".join("●" if x in points else "·" for x in range(max(points) + 1))


def mirror(points):
    return tuple(sorted(max(points) - x for x in points))


if __name__ == "__main__":
    print("A ", draw(A))
    print("B ", draw(B))
    print()
    print("Same shape, even after a flip? ", B in (A, mirror(A)))
    print("Same distances?                ", distances(A) == distances(B))
    only_a, only_b = triples(A) - triples(B), triples(B) - triples(A)
    print(f"Triples that differ:            {sum(only_a.values())} out of {sum(triples(A).values())}")
    print("   only in A:", *sorted(only_a.elements()))
    print("   only in B:", *sorted(only_b.elements()))
