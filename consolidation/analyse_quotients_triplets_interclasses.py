#!/usr/bin/env python3
"""Exact quotient geometry for all inclusion-minimal interclass triples.

For a target f of degree d and a positive removed triple T=(a,b,c), let W_T
be the span of all degree-d multiples of quadrics in every class outside T
(including the target class). The measured source quotient is
(W_T + U_a + U_b + U_c) / W_T, as a subspace of V_d/W_T.
All computations use exact rational arithmetic through python-flint.
"""
from __future__ import annotations

import argparse
import gzip
import itertools
import json
import re
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mat

TERM = re.compile(r"\(([^()]*)\)((?:\*a\(\d+\))*)")


def parse_poly(source: str) -> dict[tuple[int, ...], Fraction]:
    out: dict[tuple[int, ...], Fraction] = defaultdict(Fraction)
    pos = 0
    for match in TERM.finditer(source):
        gap = source[pos:match.start()].strip()
        if gap not in ("", "+"):
            raise ValueError(f"unparsed polynomial fragment {gap!r}")
        coefficient = Fraction(match.group(1))
        variables = tuple(sorted(int(x) for x in re.findall(r"a\((\d+)\)", match.group(2))))
        out[variables] += coefficient
        pos = match.end()
    if source[pos:].strip():
        raise ValueError(f"unparsed polynomial suffix {source[pos:]!r}")
    return {m: c for m, c in out.items() if c}


def monomials(variables: tuple[int, ...], degree: int):
    return itertools.combinations_with_replacement(variables, degree)


def multiply_monomial(poly, monomial):
    return {tuple(sorted(m + monomial)): c for m, c in poly.items()}


def degree_vector(poly, columns):
    return [fmpq(x.numerator, x.denominator)
            for x in (poly.get(m, Fraction(0)) for m in columns)]


def rref_rows(rows, ncols: int):
    if not rows:
        return [], []
    matrix = fmpq_mat(len(rows), ncols, [x for row in rows for x in row])
    reduced, rank = matrix.rref()
    basis = reduced.tolist()[:rank]
    pivots = []
    for row in basis:
        pivot = next((j for j, value in enumerate(row) if value != 0), None)
        if pivot is None:
            raise AssertionError("zero row inside RREF basis")
        pivots.append(pivot)
    return basis, pivots


def rank_rows(rows, ncols: int) -> int:
    return len(rref_rows(rows, ncols)[0])


def quotient_coordinates(rows, w_basis, w_pivots, free_columns):
    result = []
    for source in rows:
        row = list(source)
        for basis_row, pivot in zip(w_basis, w_pivots):
            coefficient = row[pivot]
            if coefficient != 0:
                row = [x - coefficient * y for x, y in zip(row, basis_row)]
        result.append([row[j] for j in free_columns])
    return result


def nullspace_basis_rows(matrix_rows, ncols: int):
    basis, pivots = rref_rows(matrix_rows, ncols)
    pivot_set = set(pivots)
    free = [j for j in range(ncols) if j not in pivot_set]
    null_rows = []
    for free_col in free:
        vector = [fmpq(0) for _ in range(ncols)]
        vector[free_col] = fmpq(1)
        for i, pivot in enumerate(pivots):
            vector[pivot] = -basis[i][free_col]
        null_rows.append(vector)
    return null_rows


def analyze_one(case_id, target_class, degree, triple, case, rows_by_class, target_poly):
    variables = tuple(range(2, int(case["r"]) + 1))
    columns = list(monomials(variables, degree))
    ncols = len(columns)
    target_vector = degree_vector(target_poly, columns)

    w_rows = [row for source_class, class_rows in rows_by_class.items()
              if source_class not in triple for row in class_rows]
    w_basis, w_pivots = rref_rows(w_rows, ncols)
    pivot_set = set(w_pivots)
    free_columns = [j for j in range(ncols) if j not in pivot_set]

    image_rows = {
        source_class: quotient_coordinates(rows_by_class[source_class],
                                            w_basis, w_pivots, free_columns)
        for source_class in triple
    }
    target_quotient = quotient_coordinates([target_vector], w_basis,
                                           w_pivots, free_columns)[0]
    all_image_rows = [row for source_class in triple
                      for row in image_rows[source_class]]
    q_basis, q_pivots = rref_rows(all_image_rows, len(free_columns))
    qdim = len(q_basis)
    if rank_rows(all_image_rows + [target_quotient], len(free_columns)) != qdim:
        raise AssertionError(f"target is outside the sum of removed images: {case_id}/{target_class}/{triple}")
    if qdim == 0:
        raise AssertionError("positive triple has zero source quotient")

    # Pivot-coordinate restriction is injective on the span of the three images.
    subspaces = {
        source_class: [[row[j] for j in q_pivots]
                       for row in image_rows[source_class]]
        for source_class in triple
    }
    target_coords = [target_quotient[j] for j in q_pivots]
    if not any(value != 0 for value in target_quotient):
        raise AssertionError(f"target image vanishes: {case_id}/{target_class}/{triple}")

    dims = {cl: rank_rows(subspaces[cl], qdim) for cl in triple}
    pair_intersections = {}
    for a, b in itertools.combinations(triple, 2):
        sum_rank = rank_rows(subspaces[a] + subspaces[b], qdim)
        pair_intersections[f"{a},{b}"] = dims[a] + dims[b] - sum_rank

    annihilators = {
        cl: nullspace_basis_rows(subspaces[cl], qdim)
        for cl in triple
    }
    annihilator_sum_rank = rank_rows(
        [row for cl in triple for row in annihilators[cl]], qdim)
    triple_intersection = qdim - annihilator_sum_rank

    target_membership = {
        str(cl): rank_rows(subspaces[cl] + [target_coords], qdim) == dims[cl]
        for cl in triple
    }
    if not all(target_membership.values()):
        raise AssertionError(
            f"target not in all three images: {case_id}/{target_class}/{triple}: "
            f"{target_membership}"
        )

    return {
        "case": case_id,
        "target_class": target_class,
        "degree": degree,
        "removed_source_classes": list(triple),
        "ambient_degree_monomials": ncols,
        "rank_W": len(w_basis),
        "ambient_quotient_dimension": len(free_columns),
        "source_quotient_dimension": qdim,
        "image_dimensions": [dims[cl] for cl in triple],
        "pairwise_intersection_dimensions": [
            pair_intersections[f"{a},{b}"] for a, b in itertools.combinations(triple, 2)
        ],
        "triple_intersection_dimension": triple_intersection,
        "target_nonzero_in_quotient": True,
        "target_in_each_image": target_membership,
    }


PILOT_EXPECTED = {
    ("k9_0_1_2_3_4_6_7_8_11", 1, 3, (2, 3, 8)): (6, (4, 4, 4), (2, 2, 2), 2),
    ("k9_0_1_2_3_4_6_7_8_11", 2, 3, (1, 4, 7)): (5, (3, 3, 3), (1, 1, 1), 1),
    ("k9_0_2_4_6_8_12_14_16_22", 2, 3, (4, 6, 16)): (6, (4, 4, 4), (2, 2, 2), 2),
    ("k9_0_2_4_6_8_12_14_16_22", 4, 3, (2, 8, 14)): (5, (3, 3, 3), (1, 1, 1), 1),
    ("k10_0_1_2_3_5_7_8_9_11_14", 1, 3, (2, 3, 5)): (11, (5, 7, 7), (3, 3, 5), 3),
    ("k10_0_1_2_3_5_7_8_9_11_14", 2, 3, (1, 3, 5)): (11, (5, 7, 7), (3, 3, 5), 3),
    ("k10_0_1_2_3_5_7_8_9_11_14", 3, 3, (1, 2, 4)): (11, (7, 7, 7), (5, 5, 5), 5),
    ("k10_0_1_2_3_5_7_8_9_11_14", 5, 3, (1, 2, 3)): (11, (7, 7, 7), (5, 5, 5), 5),
    ("k10_0_1_2_3_5_7_8_9_11_14", 9, 3, (1, 2, 3)): (11, (7, 7, 7), (5, 5, 5), 5),
    ("k10_0_1_3_4_5_6_9_10_11_15", 1, 3, (2, 6, 10)): (3, (3, 3, 3), (3, 3, 3), 3),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("cas_90.json"))
    parser.add_argument("--certificates", type=Path, default=Path(__file__).with_name("certificats_quadratiques.json.gz"))
    parser.add_argument("--triplets", type=Path, required=True)
    parser.add_argument("--json-out", type=Path, required=True)
    parser.add_argument("--markdown-out", type=Path, required=True)
    parser.add_argument("--progress-every", type=int, default=100)
    args = parser.parse_args()

    cases = {c["nom"]: c for c in json.loads(args.cases.read_text(encoding="utf-8"))}
    with gzip.open(args.certificates, "rt", encoding="utf-8") as stream:
        certificate_cases = json.load(stream)["cas"]
    triplet_report = json.loads(args.triplets.read_text(encoding="utf-8"))
    if not triplet_report.get("complete"):
        raise ValueError("triplet necessity report is incomplete")
    if set(cases) != {c["cas"] for c in certificate_cases}:
        raise ValueError("case/certificate corpus mismatch")

    positive = [
        row for row in triplet_report["results"]
        if row["status"] == "triply_necessary_inclusion_minimal_exact_Q"
    ]
    expected_positive = int(triplet_report["triply_necessary_inclusion_minimal_triples"])
    if len(positive) != expected_positive:
        raise ValueError("positive triplet count mismatch in source artifact")

    prepared = {}
    results = []
    for index, row in enumerate(positive, start=1):
        case_id = row["case"]
        target_class = int(row["target_class"])
        degree = int(row["degree"])
        triple = tuple(sorted(map(int, row["removed_source_classes"])))
        case = cases[case_id]
        cache_key = (case_id, degree)
        if cache_key not in prepared:
            parsed = [
                (int(g["classe"]), int(g["q"]), parse_poly(g["poly"]))
                for g in case["I"] if g.get("poly")
            ]
            rows_by_class = defaultdict(list)
            variables = tuple(range(2, int(case["r"]) + 1))
            multipliers = list(monomials(variables, degree - 2))
            columns = list(monomials(variables, degree))
            for source_class, q, quad in parsed:
                if q != 2:
                    continue
                for multiplier in multipliers:
                    rows_by_class[source_class].append(
                        degree_vector(multiply_monomial(quad, multiplier), columns)
                    )
            targets = {(cl, q): poly for cl, q, poly in parsed if q >= 3}
            prepared[cache_key] = (rows_by_class, targets)

        rows_by_class, targets = prepared[cache_key]
        result = analyze_one(case_id, target_class, degree, triple,
                             case, rows_by_class, targets[(target_class, degree)])
        results.append(result)
        if index % args.progress_every == 0:
            print(f"quotient geometry: {index}/{len(positive)}", flush=True)

    # A (case, target, triple) may recur at several degrees. Include degree
    # in the regression key so a higher-degree row cannot overwrite the pilot.
    by_key = {
        (r["case"], r["target_class"], r["degree"],
         tuple(r["removed_source_classes"])): r
        for r in results
    }
    for key, expected in PILOT_EXPECTED.items():
        if key not in by_key:
            raise AssertionError(f"pilot regression case missing: {key}")
        row = by_key[key]
        observed = (
            row["source_quotient_dimension"],
            tuple(row["image_dimensions"]),
            tuple(row["pairwise_intersection_dimensions"]),
            row["triple_intersection_dimension"],
        )
        if observed != expected:
            raise AssertionError(f"pilot regression mismatch for {key}: {observed} != {expected}")

    degree_counts = Counter(str(r["degree"]) for r in results)
    quotient_counts = Counter(str(r["source_quotient_dimension"]) for r in results)
    triple_counts = Counter(str(r["triple_intersection_dimension"]) for r in results)
    profile_counts = Counter((
        r["degree"], r["source_quotient_dimension"],
        tuple(r["image_dimensions"]), tuple(r["pairwise_intersection_dimensions"]),
        r["triple_intersection_dimension"]
    ) for r in results)
    profiles = [
        {
            "degree": key[0],
            "source_quotient_dimension": key[1],
            "image_dimensions": list(key[2]),
            "pairwise_intersection_dimensions": list(key[3]),
            "triple_intersection_dimension": key[4],
            "count": count,
        }
        for key, count in sorted(profile_counts.items(), key=lambda item: (-item[1], item[0]))
    ]
    case_counts = Counter(r["case"] for r in results)

    report = {
        "scope": "all positive inclusion-minimal triples in the bounded 90-case corpus",
        "field": "Q",
        "method": "python-flint exact RREF; intersections via exact annihilator ranks",
        "ambient_quotient_notation": "V_d/W_T",
        "measured_source_quotient_notation": "(W_T + U_a + U_b + U_c)/W_T",
        "positive_triplets_profiled": len(results),
        "pilot_regression_examples_checked": len(PILOT_EXPECTED),
        "all_target_images_nonzero": all(r["target_nonzero_in_quotient"] for r in results),
        "all_targets_in_each_of_three_images": all(all(r["target_in_each_image"].values()) for r in results),
        "degree_counts": dict(sorted(degree_counts.items(), key=lambda x: int(x[0]))),
        "source_quotient_dimension_counts": dict(sorted(quotient_counts.items(), key=lambda x: int(x[0]))),
        "triple_intersection_dimension_counts": dict(sorted(triple_counts.items(), key=lambda x: int(x[0]))),
        "case_counts": dict(sorted(case_counts.items())),
        "distinct_dimension_profiles": len(profiles),
        "profiles": profiles,
        "results": results,
    }
    if len(results) != expected_positive:
        raise AssertionError("not all positive triples were profiled")
    if not report["all_target_images_nonzero"] or not report["all_targets_in_each_of_three_images"]:
        raise AssertionError("a positive triple failed quotient-geometry consistency checks")

    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Recensement exact de la géométrie des quotients des triplets interclasses",
        "",
        f"- Triplets positifs profilés : **{len(results)}**",
        f"- Exemples du pilote reproduits : **{len(PILOT_EXPECTED)}/10**",
        f"- Profils dimensionnels distincts : **{len(profiles)}**",
        "- Corps : Q, calcul exact par python-flint.",
        "- Quotient mesuré : (W_T + U_a + U_b + U_c)/W_T, sous-espace de V_d/W_T.",
        "",
        "## Répartition par degré", "",
        "| Degré | Triplets |", "|---:|---:|",
    ]
    lines.extend(f"| {d} | {n} |" for d, n in report["degree_counts"].items())
    lines += ["", "## Dimensions du quotient source", "", "| Dimension | Triplets |", "|---:|---:|"]
    lines.extend(f"| {d} | {n} |" for d, n in report["source_quotient_dimension_counts"].items())
    lines += ["", "## Dimensions des intersections triples", "", "| Dimension | Triplets |", "|---:|---:|"]
    lines.extend(f"| {d} | {n} |" for d, n in report["triple_intersection_dimension_counts"].items())
    lines += [
        "", "## Profils les plus fréquents", "",
        "| Degré | dim quotient source | dim images | intersections par paires | intersection triple | Nombre |",
        "|---:|---:|---|---|---:|---:|",
    ]
    lines.extend(
        f"| {p['degree']} | {p['source_quotient_dimension']} | "
        f"{tuple(p['image_dimensions'])} | {tuple(p['pairwise_intersection_dimensions'])} | "
        f"{p['triple_intersection_dimension']} | {p['count']} |"
        for p in profiles[:40]
    )
    lines += [
        "", "## Contrôles", "",
        "- Chaque cible positive est non nulle dans le quotient.",
        "- Chaque cible appartient aux trois images de classes.",
        "- Les dix exemples du pilote sont reproduits exactement.",
        "- Toutes les dimensions sont calculées sur Q, sans flottants.",
        "",
        "Résultats exacts sur le corpus fini de 90 configurations ; aucun théorème général n'en découle.",
        "",
    ]
    args.markdown_out.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("results", "profiles")},
                     ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    main()
