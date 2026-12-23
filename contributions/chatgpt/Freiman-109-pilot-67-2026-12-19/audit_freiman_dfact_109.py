#!/usr/bin/env python3
"""Exact Freiman / intrinsic factor-deformation comparison on ambiguous k=7 fibres.

Input is the JSON emitted by audit_fibres_k7_diam26_45.cpp in PR #34.
All ranks are exact over QQ. No matching matrices are used.
"""
import argparse
import itertools
import json
from collections import Counter, defaultdict

import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

x = sp.Symbol("x")


def exact_rank(matrix):
    if matrix.rows == 0 or matrix.cols == 0:
        return 0
    return DomainMatrix.from_Matrix(matrix).convert_to(QQ).rank()


def is_reciprocal(poly):
    rev = sp.Poly(x**poly.degree() * poly.as_expr().subs(x, 1/x),
                  x, domain=sp.ZZ)
    return rev == poly or rev == -poly


def freiman_dimension(exponents):
    E = sorted(set(exponents))
    n = len(E)
    if n <= 1:
        return 0
    pair_sums = defaultdict(list)
    for i in range(n):
        for j in range(i, n):
            v = [0] * (n - 1)
            if i:
                v[i - 1] += 1
            if j:
                v[j - 1] += 1
            pair_sums[E[i] + E[j]].append(v)
    rows = []
    for vectors in pair_sums.values():
        anchor = vectors[0]
        rows.extend([[a - b for a, b in zip(v, anchor)]
                     for v in vectors[1:]])
    return n - 1 - exact_rank(sp.Matrix(rows)) if rows else n - 1


def intrinsic_d_fact(F, G, expected_points=7):
    """Compute dim(Im Theta + <1_A,1_B>) - 2 exactly.

    E is the solution space of all equal-exponent group constraints in FG
    and F^#G, including groups whose total coefficient is zero.
    Theta has one coordinate for each coefficient-1 group in each product.
    """
    SF = [m[0] for m, c in F.terms()]
    SG = [m[0] for m, c in G.terms()]
    nF, n = len(SF), len(SF) + len(SG)
    constraints = []
    output_A, output_B = [], []

    for reflected, outputs in ((False, output_A), (True, output_B)):
        groups = defaultdict(list)
        coefficients = defaultdict(int)
        for i, s in enumerate(SF):
            exponent_s = max(SF) + min(SF) - s if reflected else s
            for j, t in enumerate(SG):
                exponent = exponent_s + t
                groups[exponent].append((i, j))
                coefficients[exponent] += int(F.nth(s)) * int(G.nth(t))

        def linear_form(i, j):
            row = [0] * n
            if reflected:
                row[SF.index(max(SF))] += 1
                row[SF.index(min(SF))] += 1
                row[i] -= 1
            else:
                row[i] += 1
            row[nF + j] += 1
            return row

        for exponent, members in groups.items():
            anchor = linear_form(*members[0])
            for member in members[1:]:
                other = linear_form(*member)
                constraints.append([a - b for a, b in zip(other, anchor)])
            if coefficients[exponent] == 1:
                outputs.append(anchor)

    if len(output_A) != expected_points or len(output_B) != expected_points:
        raise ValueError("A factor allocation did not produce two 0/1 sets "
                         "of the expected cardinality.")

    M = sp.Matrix(constraints) if constraints else sp.zeros(0, n)
    C = sp.Matrix(output_A + output_B)
    null_basis = (M.nullspace() if M.rows else
                  [sp.eye(n)[:, i] for i in range(n)])
    N = sp.Matrix.hstack(*null_basis) if null_basis else sp.zeros(n, 0)
    image = C * N

    # The two separate translation vectors, not merely their sum.
    tA, tB = sp.zeros(2 * expected_points, 1), sp.zeros(2 * expected_points, 1)
    for i in range(expected_points):
        tA[i, 0] = 1
        tB[expected_points + i, 0] = 1
    augmented_image = image.row_join(tA).row_join(tB)
    return exact_rank(augmented_image) - 2, len(null_basis)


def audit_representative(A):
    P = sp.Poly(sum(x**a for a in A), x, domain=sp.ZZ)
    factors = []
    nonreciprocal = []
    reciprocal = []
    for factor, multiplicity in sp.factor_list(P)[1]:
        f = sp.Poly(factor, x, domain=sp.ZZ)
        support = [m[0] for m, c in f.terms()]
        dF = freiman_dimension(support)
        factors.append({
            "factor": str(f.as_expr()),
            "multiplicity": int(multiplicity),
            "support_size": len(support),
            "freiman_dimension": dF,
            "reciprocal": is_reciprocal(f),
        })
        (reciprocal if is_reciprocal(f) else nonreciprocal).append(
            (f, int(multiplicity))
        )

    admissible = []
    # F = one non-reciprocal irreducible factor times any allowed
    # multiplicity allocation of reciprocal factors.
    for f, _ in nonreciprocal:
        ranges = [range(e + 1) for _, e in reciprocal]
        for exponents in itertools.product(*ranges):
            R = sp.Poly(1, x, domain=sp.ZZ)
            for (rf, _), power in zip(reciprocal, exponents):
                R *= rf ** power
            F = f * R
            G, remainder = sp.div(P, F)
            if not remainder.is_zero:
                continue
            Fsharp = sp.Poly(
                x**F.degree() * F.as_expr().subs(x, 1/x),
                x, domain=sp.ZZ
            )
            PB = Fsharp * G
            if any(c not in (0, 1) for c in PB.all_coeffs()):
                continue
            d_fact, dim_E = intrinsic_d_fact(F, G)
            admissible.append({
                "F": str(F.as_expr()),
                "d_fact": d_fact,
                "dim_E": dim_E,
                "reciprocal_powers": list(exponents),
            })

    if not admissible:
        raise ValueError(f"No admissible factor allocation for A={A}")
    return {
        "A": list(A),
        "rho_F": min(f["freiman_dimension"] for f in factors),
        "D_fact": max(c["d_fact"] for c in admissible),
        "factors": factors,
        "admissible_choices": admissible,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fibres_json")
    parser.add_argument("--output", default="freiman_dfact_109.json")
    args = parser.parse_args()
    source = json.load(open(args.fibres_json, encoding="utf-8"))
    results = []
    for index, fibre in enumerate(source["fibres"], 1):
        reps = fibre["representatives"]
        if len(reps) != 2:
            raise ValueError("Expected each ambiguous fibre to have two members.")
        # Verify the exact distance signature before factorization.
        from itertools import combinations
        sigs = [sorted(b-a for a, b in combinations(A, 2)) for A in reps]
        if sigs[0] != sigs[1] or sigs[0] != fibre["distance_signature"]:
            raise ValueError(f"Signature mismatch in fibre {index}.")
        results.append({"fibre_index": index,
                        **audit_representative(reps[0])})
        if index % 10 == 0:
            print(f"processed {index}/{len(source['fibres'])}", flush=True)

    joint = Counter((r["rho_F"], r["D_fact"]) for r in results)
    output = {
        "fibres": len(results),
        "joint_profile": {f"rhoF={a},Dfact={b}": n
                          for (a, b), n in sorted(joint.items())},
        "results": results,
        "status": "exact finite calculation over QQ; not a universal theorem",
    }
    json.dump(output, open(args.output, "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(json.dumps(output["joint_profile"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
