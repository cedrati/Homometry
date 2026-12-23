#!/usr/bin/env python3
"""Exact common cycle-space audit over all compatible edge matchings.

For each ambiguous fibre (A,B), enumerate every distance-class-preserving
edge bijection sigma. Let W_sigma = ker(M_sigma^T) in Q^21. Then
intersection_sigma W_sigma is the nullspace of the vertically stacked
matrices M_sigma^T. All ranks are exact over QQ.

The script also computes d_app = max_sigma (12-rank(M_sigma)) to cross-check
the known finite profile. Input JSON is the PR #34 fibres JSON.
"""
import argparse
import itertools
import json
import math
from collections import Counter, defaultdict

import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix


def rank_qq(rows, ncols):
    if not rows:
        return 0
    return DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(QQ).rank()


def signature(A):
    return sorted(b-a for a, b in itertools.combinations(A, 2))


def matching_classes(A, B):
    ea, eb = defaultdict(list), defaultdict(list)
    for i, j in itertools.combinations(range(7), 2):
        ea[A[j]-A[i]].append((i, j))
        eb[B[j]-B[i]].append((i, j))
    if set(ea) != set(eb):
        raise ValueError("Distance supports differ.")
    out = []
    for d in sorted(ea):
        if len(ea[d]) != len(eb[d]):
            raise ValueError(f"Multiplicity mismatch at distance {d}.")
        out.append((ea[d], tuple(itertools.permutations(eb[d]))))
    return out


def matching_matrices(A, B, classes, selected):
    # Return M_sigma (21 x 14) as rows, and M_sigma^T (14 x 21)
    # as rows. The latter impose W_sigma = ker(M_sigma^T).
    M = []
    for (edges_A, _), edges_B in zip(classes, selected):
        for (i, j), (k, ell) in zip(edges_A, edges_B):
            row = [0] * 14
            row[i] -= 1
            row[j] += 1
            row[7+k] += 1
            row[7+ell] -= 1
            M.append(row)
    MT_rows = [[M[e][v] for e in range(21)] for v in range(14)]
    return M, MT_rows


def audit_fibre(A, B):
    classes = matching_classes(A, B)
    total = math.prod(len(perms) for _, perms in classes)
    stacked_MT = []
    d_app = -1
    d_app_distribution = Counter()

    for selected in itertools.product(*(perms for _, perms in classes)):
        M, MT_rows = matching_matrices(A, B, classes, selected)
        rank_M = rank_qq(M, 14)
        d = 12 - rank_M
        d_app = max(d_app, d)
        d_app_distribution[d] += 1
        stacked_MT.extend(MT_rows)

    rank_stacked = rank_qq(stacked_MT, 21)
    common_dim = 21 - rank_stacked
    return {
        "d_app": d_app,
        "d_app_by_matching": dict(sorted(d_app_distribution.items())),
        "matching_count": total,
        "common_cycle_dim": common_dim,
        "stacked_constraint_rank": rank_stacked,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fibres_json")
    parser.add_argument("--output", default="common_cycle_spaces_109.json")
    args = parser.parse_args()
    with open(args.fibres_json, encoding="utf-8") as handle:
        data = json.load(handle)

    rows = []
    total_matchings = 0
    max_matchings = 0
    for index, fibre in enumerate(data["fibres"], 1):
        reps = fibre["representatives"]
        if len(reps) != 2:
            raise ValueError(f"Fibre {index}: expected two representatives.")
        A, B = [list(map(int, P)) for P in reps]
        if len(A) != 7 or len(B) != 7 or A != sorted(set(A)) or B != sorted(set(B)):
            raise ValueError(f"Fibre {index}: invalid representatives.")
        if signature(A) != signature(B) or signature(A) != fibre["distance_signature"]:
            raise ValueError(f"Fibre {index}: signature mismatch.")

        result = audit_fibre(A, B)
        total_matchings += result["matching_count"]
        max_matchings = max(max_matchings, result["matching_count"])
        rows.append({"index": index, "A": A, "B": B, **result})
        if index % 20 == 0:
            print(f"processed {index}/{len(data['fibres'])}", flush=True)

    common_profile = Counter(r["common_cycle_dim"] for r in rows)
    dapp_profile = Counter(r["d_app"] for r in rows)
    joint = Counter((r["d_app"], r["common_cycle_dim"]) for r in rows)
    output = {
        "fibres": len(rows),
        "total_matchings": total_matchings,
        "max_matchings_in_one_fibre": max_matchings,
        "d_app_profile": dict(sorted(dapp_profile.items())),
        "common_cycle_dimension_profile": dict(sorted(common_profile.items())),
        "joint_profile": {
            f"d_app={d},common_dim={c}": n
            for (d, c), n in sorted(joint.items())
        },
        "results": rows,
        "status": "exact finite calculation over QQ; not a universal theorem",
    }
    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(output, handle, ensure_ascii=False, indent=2)
    print(json.dumps({k: output[k] for k in (
        "fibres", "total_matchings", "max_matchings_in_one_fibre",
        "d_app_profile", "common_cycle_dimension_profile", "joint_profile"
    )}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
