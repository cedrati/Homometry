#!/usr/bin/env python3
"""Exact Freiman-support-dimension probe for the 34 autocorrelation cases.

Input: Claude's sortie_campagne.json from PR #27.
The calculation uses only supports of exact irreducible factors already listed
in that file. SymPy Matrix.rank() is over QQ, not a modular approximation.
"""
import argparse
import json
from collections import Counter, defaultdict
import sympy as sp

x = sp.Symbol("x")

def freiman_dimension(exponents):
    """Dimension of the universal rational Freiman-2 model of a finite set.

    Let e_0=0 and e_1,...,e_{n-1} be formal generators. For every equality
    a_i+a_j=a_k+a_l in the original exponent set, impose the corresponding
    relation e_i+e_j-e_k-e_l=0. The quotient rank is n-1-rank(relations).
    """
    E = sorted(set(exponents))
    n = len(E)
    if n <= 1:
        return 0
    pair_vectors = defaultdict(list)
    for i in range(n):
        for j in range(i, n):
            v = [0] * (n - 1)
            if i:
                v[i - 1] += 1
            if j:
                v[j - 1] += 1
            pair_vectors[E[i] + E[j]].append(v)
    relations = []
    for vectors in pair_vectors.values():
        anchor = vectors[0]
        for v in vectors[1:]:
            relations.append([v[k] - anchor[k] for k in range(n - 1)])
    relation_rank = sp.Matrix(relations).rank() if relations else 0
    return n - 1 - relation_rank

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("campaign_json")
    parser.add_argument("--output", default="freiman_support_results.json")
    args = parser.parse_args()
    campaign = json.load(open(args.campaign_json, encoding="utf-8"))

    results = []
    for item in campaign:
        factors = []
        dimensions = []
        for factor_text, multiplicity, certified, primes in item["facteurs"]:
            poly = sp.Poly(sp.sympify(factor_text), x, domain=sp.ZZ)
            support = [monom[0] for monom, coeff in poly.terms()]
            support.sort()
            d = freiman_dimension(support)
            factors.append({
                "polynomial": factor_text,
                "multiplicity": multiplicity,
                "degree": poly.degree(),
                "support": support,
                "support_size": len(support),
                "freiman_dimension": d,
                "irreducibility_certified_in_source": bool(certified),
            })
            dimensions.append(d)
        results.append({
            "name": item["nom"],
            "type": item["type"],
            "factor_dimensions": dimensions,
            "bottleneck_dimension": min(dimensions),
            "factors": factors,
        })

    profiles = defaultdict(Counter)
    for item in results:
        profiles[item["type"]][item["bottleneck_dimension"]] += 1
    output = {
        "definition": "min over irreducible factors f of dim_Q of the universal Freiman-2 model of supp(f)",
        "instances": len(results),
        "profiles": {k: dict(v) for k, v in profiles.items()},
        "results": results,
        "status": "exact finite calculation on the 34 source instances; not a theorem about all fibres",
    }
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(json.dumps({
        "instances": len(results),
        "profiles": output["profiles"],
        "output": args.output,
    }, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
