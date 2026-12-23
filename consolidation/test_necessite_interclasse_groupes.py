#!/usr/bin/env python3
"""Exact rational pair-deletion tests for joint interclass necessity.

The single-source test found no individually necessary source class. This
second stage tests pairs of external source classes appearing together in an
an existing exact certificate uses at least one member of the pair. If deleting
both makes a target leave the remaining quadratic ideal, the pair is jointly
necessary. Since all singleton
deletions passed, such a pair is inclusion-minimal.
"""
from __future__ import annotations

import argparse
import gzip
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mat

TERM = __import__("re").compile(r"\(([^()]*)\)((?:\*a\(\d+\))*)")


def parse_poly(source: str) -> dict[tuple[int, ...], Fraction]:
    out: dict[tuple[int, ...], Fraction] = defaultdict(Fraction)
    pos = 0
    for match in TERM.finditer(source):
        gap = source[pos:match.start()].strip()
        if gap not in ("", "+"):
            raise ValueError(f"unparsed polynomial fragment {gap!r}")
        coefficient = Fraction(match.group(1))
        variables = tuple(sorted(int(x) for x in __import__("re").findall(r"a\((\d+)\)", match.group(2))))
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
    return [poly.get(m, Fraction(0)) for m in columns]


def rank_exact(rows: list[list[Fraction]], ncols: int) -> int:
    if not rows:
        return 0
    flat = [fmpq(x.numerator, x.denominator) for row in rows for x in row]
    return int(fmpq_mat(len(rows), ncols, flat).rank())


def membership_after_deletion(quadrics, variables, degree, target, removed_classes):
    columns = list(monomials(variables, degree))
    rows = []
    for source_class, quad in quadrics:
        if source_class in removed_classes:
            continue
        for mu in monomials(variables, degree - 2):
            rows.append(degree_vector(multiply_monomial(quad, mu), columns))
    base_rank = rank_exact(rows, len(columns))
    augmented_rank = rank_exact(rows + [degree_vector(target, columns)], len(columns))
    return augmented_rank == base_rank


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("cas_90.json"))
    parser.add_argument("--certificates", type=Path, default=Path(__file__).with_name("certificats_quadratiques.json.gz"))
    parser.add_argument("--json-out", type=Path)
    parser.add_argument("--markdown-out", type=Path)
    args = parser.parse_args()

    cases = {c["nom"]: c for c in json.loads(args.cases.read_text(encoding="utf-8"))}
    with gzip.open(args.certificates, "rt", encoding="utf-8") as stream:
        certificate_cases = json.load(stream)["cas"]
    if set(cases) != {c["cas"] for c in certificate_cases}:
        raise ValueError("case/certificate corpus mismatch")

    results = []
    for cert_case in certificate_cases:
        case = cases[cert_case["cas"]]
        r = int(case["r"])
        variables = tuple(range(2, r + 1))
        parsed = [(int(g["classe"]), int(g["q"]), parse_poly(g["poly"])) for g in case["I"]]
        quadrics = [(cl, poly) for cl, q, poly in parsed if q == 2 and poly]
        targets = {(cl, q): poly for cl, q, poly in parsed if q >= 3 and poly}
        quad_classes = [int(q["classe"]) for q in cert_case["quadriques"]]

        for cert in cert_case["certificats"]:
            target_class, degree = int(cert["classe"]), int(cert["q"])
            target = targets[(target_class, degree)]
            support = {quad_classes[int(term[0])] for term in cert["termes"]}
            # A pair can be necessary even when only one member appears
            # in this certificate's support: the other class may be absent
            # from this witness but still be needed jointly after deletion.
            external_classes = sorted({cl for cl, _ in quadrics if cl != target_class})
            for pair in itertools.combinations(external_classes, 2):
                if not (set(pair) & support):
                    continue
                survives = membership_after_deletion(quadrics, variables, degree, target, set(pair))
                results.append({
                    "case": cert_case["cas"],
                    "target_class": target_class,
                    "degree": degree,
                    "removed_source_classes": list(pair),
                    "status": "not_jointly_necessary_exact_Q" if survives else "jointly_necessary_exact_Q",
                })

    counts = Counter(x["status"] for x in results)
    report = {
        "scope": "90-case bounded corpus; exact rational homogeneous ideal membership; pairs of external classes with at least one member in the existing certificate support",
        "cases": len(cases),
        "pair_deletion_tests": len(results),
        "status_counts": dict(sorted(counts.items())),
        "jointly_necessary_pairs": sum(x["status"] == "jointly_necessary_exact_Q" for x in results),
        "results": results,
    }
    encoded = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(encoded, encoding="utf-8")
    if args.markdown_out:
        args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            "# Test exact de nécessité interclasse par paires",
            "",
            f"- Corpus : {len(cases)} cas",
            f"- Suppressions par paires : {len(results)}",
            "",
            "| Résultat | Nombre |",
            "|---|---:|",
            f"| Paires conjointement nécessaires sur Q | {report['jointly_necessary_pairs']} |",
            f"| Paires non conjointement nécessaires sur Q | {counts.get('not_jointly_necessary_exact_Q', 0)} |",
            "",
            "Une paire conjointement nécessaire signifie que retirer simultanément ses deux classes fait sortir le générateur cible de l'idéal quadratique restant. Le test est exact sur Q et limité aux paires de classes externes présentes dans le certificat existant.",
            "Le test de suppression individuelle ayant trouvé zéro classe nécessaire, toute paire signalée est inclusion-minimale relativement à ces deux suppressions.",
            "",
        ]
        args.markdown_out.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "results"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
