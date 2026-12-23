#!/usr/bin/env python3
"""Exact factorization audit for the ambiguous seven-point fibres JSON."""
import argparse, json
from collections import Counter
from itertools import combinations
import sympy as sp

x = sp.Symbol("x")

def reciprocal(poly):
    d = poly.degree()
    q = sp.Poly(sum(poly.nth(i)*x**(d-i) for i in range(d+1)), x, domain=sp.ZZ)
    return -q if q.LC() == -1 else q

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("json_file")
    args = parser.parse_args()
    data = json.load(open(args.json_file, encoding="utf-8"))
    nonrec, rec_profile = Counter(), Counter()

    for entry in data["fibres"]:
        reps = entry["representatives"]
        assert len(reps) == 2
        signatures = [sorted(b-a for a,b in combinations(A,2)) for A in reps]
        assert signatures[0] == signatures[1] == entry["distance_signature"]

        A, D = reps[0], entry["diameter"]
        P = sp.Poly(sum(x**a for a in A), x, domain=sp.ZZ)
        Psharp = sp.Poly(sum(x**(D-a) for a in A), x, domain=sp.ZZ)
        _, factors = sp.factor_list(P*Psharp)
        factor_map = {sp.Poly(f,x,domain=sp.ZZ): int(e) for f,e in factors}

        used, pairs, reciprocal_factors = set(), [], []
        for f,e in factor_map.items():
            fr = reciprocal(f)
            if fr == f:
                reciprocal_factors.append((f,e))
                used.add(f)
            else:
                assert fr in factor_map and factor_map[fr] == e
                if f not in used:
                    pairs.append((f,fr,e))
                    used.add(f); used.add(fr)

        assert len(pairs) == 2
        assert all(e == 1 for _,_,e in pairs)
        assert all(e == 2 for _,e in reciprocal_factors)
        nonrec[(len(pairs), tuple(e for _,_,e in pairs))] += 1
        rec_profile[tuple(sorted(e for _,e in reciprocal_factors))] += 1

    print("fibres_checked =", len(data["fibres"]))
    print("nonreciprocal_profile =", dict(nonrec))
    print("reciprocal_factor_profile =", dict(rec_profile))
    print("ALL_ASSERTIONS_PASSED")

if __name__ == "__main__":
    main()
