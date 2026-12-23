#!/usr/bin/env python3
"""Independent exact audit of d_app on ambiguous seven-point fibres.

Input: JSON with a top-level 'fibres' array. Each entry must contain
'representatives' (two sorted 7-element lists) and 'distance_signature'.
Ranks are computed exactly over QQ; no floating-point arithmetic.
"""
import argparse
import itertools
import json
import math
from collections import Counter, defaultdict

import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix


def exact_rank(rows):
    if not rows:
        return 0
    return DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(QQ).rank()


def pairwise_signature(points):
    return sorted(b - a for a, b in itertools.combinations(points, 2))


def matching_classes(A, B):
    left, right = defaultdict(list), defaultdict(list)
    for i, j in itertools.combinations(range(7), 2):
        left[A[j] - A[i]].append((i, j))
        right[B[j] - B[i]].append((i, j))
    if set(left) != set(right):
        raise ValueError("Distance supports differ.")
    classes = []
    for distance in sorted(left):
        if len(left[distance]) != len(right[distance]):
            raise ValueError(f"Multiplicity mismatch at distance {distance}.")
        classes.append((left[distance], tuple(itertools.permutations(right[distance]))))
    return classes


def audit_fibre(A, B):
    classes = matching_classes(A, B)
    count = math.prod(len(perms) for _, perms in classes)
    best = -1
    distribution = Counter()

    for selected in itertools.product(*(perms for _, perms in classes)):
        rows = []
        for (edges_A, _), edges_B in zip(classes, selected):
            for (i, j), (k, ell) in zip(edges_A, edges_B):
                row = [0] * 14
                row[i] -= 1
                row[j] += 1
                row[7 + k] += 1
                row[7 + ell] -= 1
                rows.append(row)
        # 14 coordinates minus rank, then quotient the two independent
        # translations (one for A, one for B).
        dimension = 12 - exact_rank(rows)
        best = max(best, dimension)
        distribution[dimension] += 1

    return best, count, dict(sorted(distribution.items()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fibres_json")
    parser.add_argument("--output", default="d_app_independent.json")
    args = parser.parse_args()
    with open(args.fibres_json, encoding="utf-8") as handle:
        data = json.load(handle)

    results = []
    total_matchings = 0
    max_matchings = 0
    for index, fibre in enumerate(data["fibres"], 1):
        reps = fibre["representatives"]
        if len(reps) != 2:
            raise ValueError(f"Fibre {index}: expected two representatives.")
        A, B = [list(map(int, P)) for P in reps]
        if len(A) != 7 or len(B) != 7 or A != sorted(set(A)) or B != sorted(set(B)):
            raise ValueError(f"Fibre {index}: representatives must be sorted 7-sets.")
        sigA, sigB = pairwise_signature(A), pairwise_signature(B)
        if sigA != sigB or sigA != fibre["distance_signature"]:
            raise ValueError(f"Fibre {index}: signature verification failed.")

        dimension, count, distribution = audit_fibre(A, B)
        total_matchings += count
        max_matchings = max(max_matchings, count)
        results.append({
            "index": index, "A": A, "B": B,
            "d_app": dimension, "matchings": count,
            "matching_dimension_distribution": distribution,
        })
        if index % 20 == 0:
            print(f"processed {index}/{len(data['fibres'])}", flush=True)

    profile = Counter(r["d_app"] for r in results)
    output = {
        "fibres": len(results),
        "total_matchings": total_matchings,
        "max_matchings_in_one_fibre": max_matchings,
        "d_app_profile": dict(sorted(profile.items())),
        "dimension_one_indices": [r["index"] for r in results if r["d_app"] == 1],
        "results": results,
        "status": "exact finite calculation over QQ; not a universal theorem",
    }
    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(output, handle, ensure_ascii=False, indent=2)
    print(json.dumps({k: output[k] for k in (
        "fibres", "total_matchings", "max_matchings_in_one_fibre",
        "d_app_profile", "dimension_one_indices"
    )}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
