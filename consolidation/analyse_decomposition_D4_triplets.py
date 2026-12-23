#!/usr/bin/env python3
"""Post-process an archived exact-Q triplet quotient artifact into D4 data.

No polynomial expansion, ideal-membership test, or matrix-rank calculation is
performed here. The script only transforms already certified dimension data.
"""
import argparse
import json
from collections import Counter


def d4_vector(row):
    u1, u2, u3 = map(int, row["image_dimensions"])
    p12, p13, p23 = map(int, row["pairwise_intersection_dimensions"])
    t = int(row["triple_intersection_dimension"])
    q = int(row["source_quotient_dimension"])
    atri = u1 + u2 + u3 - p12 - p13 - p23 + t - q
    a123 = t
    a12, a13, a23 = p12 - t, p13 - t, p23 - t
    a1 = u1 - p12 - p13 + t - atri
    a2 = u2 - p12 - p23 + t - atri
    a3 = u3 - p13 - p23 + t - atri
    return (a1, a2, a3, a12, a13, a23, a123, atri)


def cyclic_defects(row):
    u1, u2, u3 = map(int, row["image_dimensions"])
    p12, p13, p23 = map(int, row["pairwise_intersection_dimensions"])
    t = int(row["triple_intersection_dimension"])
    q = int(row["source_quotient_dimension"])
    return (
        u1 + u2 + u3 - p23 - q - (p12 + p13 - t),
        u1 + u2 + u3 - p13 - q - (p12 + p23 - t),
        u1 + u2 + u3 - p12 - q - (p13 + p23 - t),
    )


def reconstruct(row, a):
    a1, a2, a3, a12, a13, a23, a123, atri = a
    u1, u2, u3 = map(int, row["image_dimensions"])
    p12, p13, p23 = map(int, row["pairwise_intersection_dimensions"])
    t = int(row["triple_intersection_dimension"])
    q = int(row["source_quotient_dimension"])
    return (
        (u1, u2, u3) ==
        (a1+a12+a13+a123+atri, a2+a12+a23+a123+atri,
         a3+a13+a23+a123+atri)
        and (p12, p13, p23) == (a12+a123, a13+a123, a23+a123)
        and t == a123
        and q == a1+a2+a3+a12+a13+a23+a123+2*atri
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--geometry-json", required=True)
    ap.add_argument("--detail-json", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    geometry = json.load(open(args.geometry_json, encoding="utf-8"))
    detail = json.load(open(args.detail_json, encoding="utf-8"))
    rows = geometry["results"]
    if len(rows) != int(geometry["positive_triplets_profiled"]):
        raise ValueError("geometry artifact count mismatch")

    metadata = {}
    for item in detail["per_certificate"]:
        key = (item["case"], str(item["target_class"]), int(item["degree"]))
        if key in metadata:
            raise ValueError(f"duplicate metadata key: {key}")
        metadata[key] = item

    output_rows = []
    source_triple_keys = {}
    for row in rows:
        key = (row["case"], str(row["target_class"]), int(row["degree"]))
        if key not in metadata:
            raise ValueError(f"missing metadata: {key}")
        a = d4_vector(row)
        defects = cyclic_defects(row)
        if len(set(defects)) != 1 or defects[0] != a[7]:
            raise AssertionError(f"cyclic D4 defect mismatch: {key}: {defects}")
        if min(a) < 0 or not reconstruct(row, a):
            raise AssertionError(f"invalid D4 decomposition: {key}: {a}")
        if not row.get("target_nonzero_in_quotient"):
            raise AssertionError(f"zero target in quotient: {key}")
        if not all(row.get("target_in_each_image", {}).values()):
            raise AssertionError(f"target missing from an image: {key}")

        meta = metadata[key]
        item = {
            "case": row["case"],
            "target_class": int(row["target_class"]),
            "degree": int(row["degree"]),
            "removed_source_classes": list(map(int, row["removed_source_classes"])),
            "d4_multiplicities": list(a),
            "m_eff": meta.get("m_eff"),
            "geometry_type": meta.get("geometry_type"),
            "T3_case": meta.get("T3_case"),
        }
        output_rows.append(item)
        source_key = (row["case"], int(row["degree"]), tuple(row["removed_source_classes"]))
        previous = source_triple_keys.get(source_key)
        if previous is not None and tuple(previous["d4_multiplicities"]) != tuple(a):
            raise AssertionError(f"D4 profile varies across repeated targets: {source_key}")
        source_triple_keys.setdefault(source_key, item)

    def balanced(row):
        return (len(set(row["image_dimensions"])) == 1
                and all(v == row["triple_intersection_dimension"]
                        for v in row["pairwise_intersection_dimensions"]))

    vectors = Counter(tuple(x["d4_multiplicities"]) for x in output_rows)
    arrangement_vectors = Counter(tuple(x["d4_multiplicities"])
                                  for x in source_triple_keys.values())
    tau = Counter(str(x["d4_multiplicities"][7]) for x in output_rows)
    tau_arr = Counter(str(x["d4_multiplicities"][7]) for x in source_triple_keys.values())

    main_family = []
    for x in output_rows:
        d = x["degree"]
        a1, a2, a3, a12, a13, a23, a123, atri = x["d4_multiplicities"]
        if (a1 == a2 == a3 == d-1 and a12 == a13 == a23 == atri == 0
                and a123 == 5*(d-2)):
            main_family.append(x)

    balanced_distributive_nonmain = Counter()
    asymmetric_distributive_paironly_support = Counter()
    private_equal_rows = 0
    private_binary_rows = 0
    t3_distributive_rows = 0
    t3_distributive_private_pattern = 0
    t3_nondistributive_pure_triangle = 0
    non_t3_pure_common = 0

    for row, item in zip(rows, output_rows):
        a = tuple(item["d4_multiplicities"])
        d = int(item["degree"])
        is_t3 = bool(item["T3_case"])
        is_balanced = balanced(row)
        a1, a2, a3, a12, a13, a23, a123, atri = a
        if a1 == a2 == a3:
            private_equal_rows += 1
        if a1 == a2 == a3 and a1 in (0, d-1):
            private_binary_rows += 1
        is_main = (
            a1 == a2 == a3 == d-1
            and a12 == a13 == a23 == atri == 0
            and a123 == 5*(d-2)
        )
        if is_t3 and atri == 0:
            t3_distributive_rows += 1
            if a1 == a2 == a3 == d-1:
                t3_distributive_private_pattern += 1
            if not is_balanced:
                asymmetric_distributive_paironly_support[
                    sum(v > 0 for v in (a12, a13, a23))
                ] += 1
            elif not is_main:
                balanced_distributive_nonmain[(d, a123)] += 1
        elif is_t3 and atri > 0 and a[:6] == (0, 0, 0, 0, 0, 0):
            t3_nondistributive_pure_triangle += 1
        elif not is_t3 and atri == 0 and a[:6] == (0, 0, 0, 0, 0, 0):
            non_t3_pure_common += 1
    result = {
        "scope": "exact post-processing only; no new ideal-membership or rank calculations",
        "positive_rows": len(output_rows),
        "unique_source_triple_keys_case_degree_triplet": len(source_triple_keys),
        "d4_isomorphism_classes": len(vectors),
        "all_d4_multiplicities_nonnegative": True,
        "all_dimension_reconstructions_pass": True,
        "all_cyclic_defects_equal": True,
        "all_targets_nonzero_and_in_all_three_images": True,
        "distributive_rows_tau_zero": int(tau.get("0", 0)),
        "nondistributive_rows_tau_positive": sum(n for k, n in tau.items() if int(k) > 0),
        "tau_row_counts": dict(sorted(tau.items(), key=lambda x: int(x[0]))),
        "tau_source_triple_key_counts": dict(sorted(tau_arr.items(), key=lambda x: int(x[0]))),
        "balanced_rows": sum(balanced(row) for row in rows),
        "asymmetric_rows": sum(not balanced(row) for row in rows),
        "main_family_rows": len(main_family),
        "private_multiplicities_equal_rows": private_equal_rows,
        "private_multiplicities_in_zero_or_d_minus_one_rows": private_binary_rows,
        "T3_distributive_rows": t3_distributive_rows,
        "T3_distributive_private_multiplicity_d_minus_1_rows": t3_distributive_private_pattern,
        "T3_nondistributive_pure_triangle_rows": t3_nondistributive_pure_triangle,
        "non_T3_pure_common_rows": non_t3_pure_common,
        "asymmetric_distributive_paironly_support_counts": dict(sorted(asymmetric_distributive_paironly_support.items())),
        "balanced_distributive_nonmain_vectors": {
            f"degree={d},a123={a123}": n
            for (d, a123), n in sorted(balanced_distributive_nonmain.items())
        },
        "main_family_m_eff_counts": dict(sorted(
            Counter(str(x["m_eff"]) for x in main_family).items(),
            key=lambda x: int(x[0])
        )),
        "classes": [
            {"multiplicities": list(v), "positive_row_count": n,
             "source_triple_key_count": arrangement_vectors.get(v, 0)}
            for v, n in sorted(vectors.items())
        ],
        "rows": output_rows,
    }
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({k: v for k, v in result.items()
                      if k not in ("rows", "classes")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
