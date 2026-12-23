#!/usr/bin/env python3
"""Exact matching-network dimension on ambiguous homometric 7-point fibres.

Input: JSON emitted by audit_fibres_k7_diam26_45.cpp (PR #34).
For each fibre, enumerate every distance-class-preserving edge bijection.
All matrix ranks are exact over QQ. No floating-point arithmetic.
"""
import argparse
import itertools
import json
import math
from collections import Counter, defaultdict

import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix


def exact_rank(rows, ncols=14):
    if not rows:
        return 0
    matrix = sp.Matrix(rows)
    return DomainMatrix.from_Matrix(matrix).convert_to(QQ).rank()


def distance_classes(A, B):
    left, right = defaultdict(list), defaultdict(list)
    for i in range(7):
        for j in range(i + 1, 7):
            left[A[j] - A[i]].append((i, j))
            right[B[j] - B[i]].append((i, j))
    if set(left) != set(right):
        raise ValueError("The two representatives have different distance supports.")
    groups = []
    for distance in sorted(left):
        ea, eb = left[distance], right[distance]
        if len(ea) != len(eb):
            raise ValueError(f"Distance multiplicity mismatch at {distance}.")
        groups.append((ea, tuple(itertools.permutations(eb))))
    return groups


def audit_pair(A, B):
    if len(A) != 7 or len(B) != 7 or sorted(A) != list(A) or sorted(B) != list(B):
        raise ValueError("Representatives must be sorted 7-element lists.")
    groups = distance_classes(A, B)
    matching_count = math.prod(len(perms) for _, perms in groups)
    max_dimension = -1
    distribution = Counter()

    for selected in itertools.product(*(perms for _, perms in groups)):
        rows = []
        for (edges_a, _), edges_b in zip(groups, selected):
            for (i, j), (k, ell) in zip(edges_a, edges_b):
                # A[j]-A[i] = B[ell]-B[k], with both edges
                # oriented by increasing point index.
                row = [0] * 14
                row[i] -= 1
                row[j] += 1
                row[7 + k] += 1
                row[7 + ell] -= 1
                rows.append(row)
        dimension = 14 - exact_rank(rows) - 2
        distribution[dimension] += 1
        max_dimension = max(max_dimension, dimension)

    return {
        "d_app": max_dimension,
        "matching_count": matching_count,
        "dimension_distribution_over_matchings": {
            str(k): v for k, v in sorted(distribution.items())
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fibres_json")
    parser.add_argument("--output", default="d_app_109.json")
    args = parser.parse_args()

    with open(args.fibres_json, encoding="utf-8") as handle:
        source = json.load(handle)

    results = []
    total_matchings = 0
    for index, fibre in enumerate(source["fibres"], 1):
        reps = fibre["representatives"]
        if len(reps) != 2:
            raise ValueError(f"Fibre {index}: expected exactly two representatives.")
        A, B = [list(map(int, rep)) for rep in reps]
        signature_a = sorted(b - a for a, b in itertools.combinations(A, 2))
        signature_b = sorted(b - a for a, b in itertools.combinations(B, 2))
        if signature_a != signature_b or signature_a != fibre["distance_signature"]:
            raise ValueError(f"Fibre {index}: distance-signature verification failed.")

        result = audit_pair(A, B)
        total_matchings += result["matching_count"]
        results.append({
            "fibre_index": index,
            "A": A,
            "B": B,
            **result,
        })
        if index % 10 == 0:
            print(f"processed {index}/{len(source['fibres'])}", flush=True)

    profile = Counter(item["d_app"] for item in results)
    output = {
        "fibres": len(results),
        "total_matchings": total_matchings,
        "max_matchings_in_one_fibre": max(r["matching_count"] for r in results),
        "d_app_profile": {str(k): v for k, v in sorted(profile.items())},
        "results": results,
        "status": "exact finite calculation over QQ; not a universal theorem",
    }
    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(output, handle, ensure_ascii=False, indent=2)
    print(json.dumps({k: output[k] for k in (
        "fibres", "total_matchings", "max_matchings_in_one_fibre", "d_app_profile"
    )}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
