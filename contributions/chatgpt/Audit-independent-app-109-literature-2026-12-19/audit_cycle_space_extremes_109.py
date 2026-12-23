#!/usr/bin/env python3
"""Exact common/sum cycle-space audit over all compatible edge matchings.

Input JSON: output of audit_fibres_k7_diam26_45.cpp.
All ranks and nullspaces are computed over QQ.

For each matching sigma, W_sigma = ker(M_sigma.T) <= Q^21.
The script computes:
  W_common = intersection_sigma W_sigma,
  W_sum    = sum_sigma W_sigma.
"""
import argparse
import itertools
import json
from collections import Counter, defaultdict

import sympy as sp
from sympy import Rational
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix


def insert_row_echelon(basis, vector):
    """Incrementally insert a rational row into a row-echelon basis."""
    row = [Rational(x) for x in vector]
    for pivot, old in basis:
        coefficient = row[pivot]
        if coefficient:
            row = [x - coefficient * y for x, y in zip(row, old)]
    for pivot, value in enumerate(row):
        if value:
            row = [x / value for x in row]
            basis.append((pivot, row))
            basis.sort(key=lambda item: item[0])
            return


def compatible_edge_classes(A, B):
    edges_a, edges_b = defaultdict(list), defaultdict(list)
    for i, j in itertools.combinations(range(7), 2):
        edges_a[A[j] - A[i]].append((i, j))
        edges_b[B[j] - B[i]].append((i, j))
    if set(edges_a) != set(edges_b):
        raise ValueError("The configurations have different distance supports.")
    classes = []
    for distance in sorted(edges_a):
        if len(edges_a[distance]) != len(edges_b[distance]):
            raise ValueError(f"Distance multiplicity mismatch at {distance}.")
        classes.append((edges_a[distance],
                        tuple(itertools.permutations(edges_b[distance]))))
    return classes


def matching_matrix_transpose_rows(classes, selected):
    """Return the 14 rows of M_sigma.T, each of length 21."""
    rows_m = []
    for (edges_a, _), edges_b in zip(classes, selected):
        for (i, j), (k, ell) in zip(edges_a, edges_b):
            row = [0] * 14
            row[i] -= 1
            row[j] += 1
            row[7 + k] += 1
            row[7 + ell] -= 1
            rows_m.append(row)
    return [[rows_m[e][v] for e in range(21)] for v in range(14)]


def audit_fibre(fibre):
    representatives = fibre["representatives"]
    if len(representatives) != 2:
        raise ValueError("Every ambiguous fibre must have two representatives.")
    A, B = [list(map(int, P)) for P in representatives]
    if any(len(P) != 7 or P != sorted(set(P)) for P in (A, B)):
        raise ValueError("Invalid normalized 7-point representative.")

    classes = compatible_edge_classes(A, B)
    common_constraints = []
    sum_generators = []
    matching_count = 0

    for selected in itertools.product(*(permutations for _, permutations in classes)):
        mt_rows = matching_matrix_transpose_rows(classes, selected)

        # W_common = intersection ker(M_sigma.T).
        for row in mt_rows:
            insert_row_echelon(common_constraints, row)

        # Compute a basis of ker(M_sigma.T) from exact RREF.
        dm = DomainMatrix.from_Matrix(sp.Matrix(mt_rows)).convert_to(QQ)
        rref, pivots = dm.rref()
        free_columns = [j for j in range(21) if j not in pivots]
        rref_matrix = rref.to_Matrix()
        for free in free_columns:
            vector = [Rational(0)] * 21
            vector[free] = Rational(1)
            for row_index, pivot in enumerate(pivots):
                vector[pivot] = -rref_matrix[row_index, free]
            insert_row_echelon(sum_generators, vector)

        matching_count += 1

    return {
        "matching_count": matching_count,
        "dim_W_common": 21 - len(common_constraints),
        "dim_W_sum": len(sum_generators),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fibres_json")
    parser.add_argument("--output", default="cycle_space_extremes_109.json")
    args = parser.parse_args()

    with open(args.fibres_json, encoding="utf-8") as handle:
        data = json.load(handle)

    results = []
    for index, fibre in enumerate(data["fibres"], 1):
        result = audit_fibre(fibre)
        results.append({"index": index, **result})
        if index % 10 == 0:
            print(f"processed {index}/{len(data['fibres'])}", flush=True)

    common_profile = Counter(r["dim_W_common"] for r in results)
    sum_profile = Counter(r["dim_W_sum"] for r in results)
    joint_profile = Counter((r["dim_W_common"], r["dim_W_sum"]) for r in results)
    output = {
        "fibres": len(results),
        "total_matchings": sum(r["matching_count"] for r in results),
        "max_matchings_in_one_fibre": max(r["matching_count"] for r in results),
        "common_dimension_profile": dict(sorted(common_profile.items())),
        "sum_dimension_profile": dict(sorted(sum_profile.items())),
        "joint_profile": {
            f"common={c},sum={s}": count
            for (c, s), count in sorted(joint_profile.items())
        },
        "results": results,
        "arithmetic": "exact rational linear algebra over QQ",
        "scope": "109 ambiguous k=7 fibres, diameters 26 through 45",
    }
    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(output, handle, ensure_ascii=False, indent=2)
    print(json.dumps({k: output[k] for k in (
        "fibres", "total_matchings", "max_matchings_in_one_fibre",
        "common_dimension_profile", "sum_dimension_profile", "joint_profile"
    )}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
