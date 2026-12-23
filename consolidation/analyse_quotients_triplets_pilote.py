#!/usr/bin/env python3
"""Exact Q-linear quotient profile for ten positive interclass triples.

Run from this directory (or pass --cases):
    python analyse_quotients_triplets_pilote.py

Uses only the Python standard library. All row reductions are over Fraction;
there are no floating-point or modular rank computations.
"""
from __future__ import annotations

import argparse
import itertools
import json
import re
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

TERM = re.compile(r"\(([^()]*)\)((?:\*a\(\d+\))*)")

SAMPLES = [
    ("k9_0_1_2_3_4_6_7_8_11", 1, 3, (2, 3, 8)),
    ("k9_0_1_2_3_4_6_7_8_11", 2, 3, (1, 4, 7)),
    ("k9_0_2_4_6_8_12_14_16_22", 2, 3, (4, 6, 16)),
    ("k9_0_2_4_6_8_12_14_16_22", 4, 3, (2, 8, 14)),
    ("k10_0_1_2_3_5_7_8_9_11_14", 1, 3, (2, 3, 5)),
    ("k10_0_1_2_3_5_7_8_9_11_14", 2, 3, (1, 3, 5)),
    ("k10_0_1_2_3_5_7_8_9_11_14", 3, 3, (1, 2, 4)),
    ("k10_0_1_2_3_5_7_8_9_11_14", 5, 3, (1, 2, 3)),
    ("k10_0_1_2_3_5_7_8_9_11_14", 9, 3, (1, 2, 3)),
    ("k10_0_1_3_4_5_6_9_10_11_15", 1, 3, (2, 6, 10)),
]

EXPECTED = [
    (6, (4, 4, 4), (2, 2, 2), 2),
    (5, (3, 3, 3), (1, 1, 1), 1),
    (6, (4, 4, 4), (2, 2, 2), 2),
    (5, (3, 3, 3), (1, 1, 1), 1),
    (11, (5, 7, 7), (3, 3, 5), 3),
    (11, (5, 7, 7), (3, 3, 5), 3),
    (11, (7, 7, 7), (5, 5, 5), 5),
    (11, (7, 7, 7), (5, 5, 5), 5),
    (11, (7, 7, 7), (5, 5, 5), 5),
    (3, (3, 3, 3), (3, 3, 3), 3),
]


def parse_poly(source: str) -> dict[tuple[int, ...], Fraction]:
    out: dict[tuple[int, ...], Fraction] = defaultdict(Fraction)
    pos = 0
    for match in TERM.finditer(source):
        gap = source[pos:match.start()].strip()
        if gap not in ("", "+"):
            raise ValueError(f"unparsed polynomial fragment {gap!r}")
        coefficient = Fraction(match.group(1))
        variables = tuple(sorted(
            int(x) for x in re.findall(r"a\((\d+)\)", match.group(2))
        ))
        out[variables] += coefficient
        pos = match.end()
    if source[pos:].strip():
        raise ValueError(f"unparsed polynomial suffix {source[pos:]!r}")
    return {m: c for m, c in out.items() if c}


def monomials(variables: tuple[int, ...], degree: int):
    return list(itertools.combinations_with_replacement(variables, degree))


def vector(poly, columns):
    return [poly.get(m, Fraction(0)) for m in columns]


def rref(rows, ncols):
    matrix = [list(row) for row in rows]
    pivots = []
    pivot_row = 0
    for col in range(ncols):
        pivot = next(
            (i for i in range(pivot_row, len(matrix)) if matrix[i][col]),
            None,
        )
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        scale = matrix[pivot_row][col]
        matrix[pivot_row] = [x / scale for x in matrix[pivot_row]]
        for i in range(len(matrix)):
            if i == pivot_row or not matrix[i][col]:
                continue
            factor = matrix[i][col]
            matrix[i] = [
                x - factor * y
                for x, y in zip(matrix[i], matrix[pivot_row])
            ]
        pivots.append(col)
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return matrix[:pivot_row], pivots


def nullspace(rows, ncols):
    basis, pivots = rref(rows, ncols)
    free = [j for j in range(ncols) if j not in set(pivots)]
    result = []
    for col in free:
        v = [Fraction(0)] * ncols
        v[col] = Fraction(1)
        for i, pivot in enumerate(pivots):
            v[pivot] = -basis[i][col]
        result.append(v)
    return result


def reduce_mod_w(row, w_basis, w_pivots):
    out = list(row)
    for i, pivot in enumerate(w_pivots):
        factor = out[pivot]
        if factor:
            out = [x - factor * y for x, y in zip(out, w_basis[i])]
    return out


def analyse(case, target_class, degree, removed):
    variables = tuple(range(2, int(case["r"]) + 1))
    columns = monomials(variables, degree)
    parsed = [
        (int(g["classe"]), int(g["q"]), parse_poly(g["poly"]))
        for g in case["I"]
    ]
    quadrics = [(cl, poly) for cl, q, poly in parsed if q == 2]
    targets = {
        (cl, q): poly for cl, q, poly in parsed if q >= 3
    }
    target = vector(targets[(target_class, degree)], columns)

    rows_by_class = defaultdict(list)
    for source_class, quad in quadrics:
        for multiplier in monomials(variables, degree - 2):
            product = defaultdict(Fraction)
            for monomial, coefficient in quad.items():
                product[tuple(sorted(monomial + multiplier))] += coefficient
            rows_by_class[source_class].append(vector(product, columns))

    # W retains the target class and every source class except the removed triple.
    W = [
        row
        for source_class, rows in rows_by_class.items()
        if source_class not in removed
        for row in rows
    ]
    w_basis, w_pivots = rref(W, len(columns))
    free_columns = [j for j in range(len(columns)) if j not in set(w_pivots)]

    def quotient_rows(source_class):
        return [
            [reduced[j] for j in free_columns]
            for row in rows_by_class[source_class]
            for reduced in [reduce_mod_w(row, w_basis, w_pivots)]
        ]

    U = [quotient_rows(source_class) for source_class in removed]
    combined_basis, combined_pivots = rref(
        [row for rows in U for row in rows], len(free_columns)
    )
    quotient_dim = len(combined_pivots)

    # Coordinates in a basis of the span of the three quotient subspaces.
    U_coordinates = [
        rref(
            [[row[j] for j in combined_pivots] for row in rows],
            quotient_dim,
        )[0]
        for rows in U
    ]
    U_dims = tuple(len(rows) for rows in U_coordinates)
    annihilators = [
        nullspace(rows, quotient_dim) for rows in U_coordinates
    ]

    pair_intersections = tuple(
        quotient_dim - len(rref(
            annihilators[i] + annihilators[j], quotient_dim
        )[1])
        for i, j in ((0, 1), (0, 2), (1, 2))
    )
    triple_intersection = quotient_dim - len(rref(
        [row for ns in annihilators for row in ns], quotient_dim
    )[1])

    target_reduced = reduce_mod_w(target, w_basis, w_pivots)
    target_coordinates = [target_reduced[j] for j in combined_pivots]
    target_in_span = len(rref(
        [row for rows in U for row in rows] + [target_reduced],
        len(free_columns),
    )[1]) == quotient_dim
    target_in_each = tuple(
        len(rref(rows + [target_coordinates], quotient_dim)[1]) == len(rows)
        for rows in U_coordinates
    )
    target_nonzero = any(target_coordinates)

    result = {
        "quotient_dim": quotient_dim,
        "Ui_dims": U_dims,
        "pair_intersections": pair_intersections,
        "triple_intersection": triple_intersection,
        "target_nonzero": target_nonzero,
        "target_in_span_U_sum": target_in_span,
        "target_in_each_Ui": target_in_each,
    }
    if not target_nonzero or not target_in_span or not all(target_in_each):
        raise AssertionError(f"positive-triple witness check failed: {result}")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--cases",
        type=Path,
        default=Path(__file__).with_name("cas_90.json"),
    )
    args = parser.parse_args()
    cases = {
        case["nom"]: case
        for case in json.loads(args.cases.read_text(encoding="utf-8"))
    }

    output = []
    for sample, expected in zip(SAMPLES, EXPECTED):
        case_id, target_class, degree, removed = sample
        result = analyse(cases[case_id], target_class, degree, removed)
        observed = (
            result["quotient_dim"],
            result["Ui_dims"],
            result["pair_intersections"],
            result["triple_intersection"],
        )
        if observed != expected:
            raise AssertionError(
                f"{sample}: expected {expected}, observed {observed}"
            )
        output.append({
            "case": case_id,
            "target_class": target_class,
            "degree": degree,
            "removed_source_classes": removed,
            **result,
        })

    print(json.dumps({
        "scope": "10 selected positive triples; exact rational arithmetic over Q",
        "sample_count": len(output),
        "all_expected_profiles_match": True,
        "results": output,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
