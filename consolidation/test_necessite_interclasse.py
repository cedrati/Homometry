#!/usr/bin/env python3
"""Exact rational tests of interclass necessity on the bounded corpus.

For each generator P_{ell,q}, q>=3, a supplied rational certificate identifies
candidate source classes. If a class is absent from that certificate, the
certificate itself proves membership without that class. If it is present,
remove all quadrics of that class and decide membership over Q by exact matrix
rank using python-flint.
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
    return [poly.get(m, Fraction(0)) for m in columns]


def rank_exact(rows: list[list[Fraction]], ncols: int) -> int:
    if not rows:
        return 0
    flat = [fmpq(x.numerator, x.denominator) for row in rows for x in row]
    return int(fmpq_mat(len(rows), ncols, flat).rank())


def ideal_rows(quadrics, variables, degree, columns, excluded_class=None):
    rows = []
    for source_class, quad in quadrics:
        if source_class == excluded_class:
            continue
        for mu in monomials(variables, degree - 2):
            rows.append(degree_vector(multiply_monomial(quad, mu), columns))
    return rows


def membership_after_deletion(quadrics, variables, degree, target, removed_class):
    columns = list(monomials(variables, degree))
    rows = ideal_rows(quadrics, variables, degree, columns, excluded_class=removed_class)
    base_rank = rank_exact(rows, len(columns))
    augmented_rank = rank_exact(rows + [degree_vector(target, columns)], len(columns))
    return augmented_rank == base_rank


def analyse_case(case, cert_case):
    r = int(case["r"])
    variables = tuple(range(2, r + 1))
    parsed = [(int(g["classe"]), int(g["q"]), parse_poly(g["poly"])) for g in case["I"]]
    quadrics = [(cl, poly) for cl, q, poly in parsed if q == 2 and poly]
    targets = {(cl, q): poly for cl, q, poly in parsed if q >= 3 and poly}
    quad_classes = [int(q["classe"]) for q in cert_case["quadriques"]]
    results = []
    for cert in cert_case["certificats"]:
        target_class, degree = int(cert["classe"]), int(cert["q"])
        target = targets[(target_class, degree)]
        support_classes = {quad_classes[int(term[0])] for term in cert["termes"]}
        candidate_sources = sorted(c for c in support_classes if c != target_class)
        all_sources = sorted({c for c, _ in quadrics if c != target_class})
        for source in all_sources:
            if source not in candidate_sources:
                results.append({
                    "target_class": target_class,
                    "degree": degree,
                    "removed_source_class": source,
                    "status": "membership_witness_avoids_source",
                })
                continue
            survives = membership_after_deletion(quadrics, variables, degree, target, source)
            results.append({
                "target_class": target_class,
                "degree": degree,
                "removed_source_class": source,
                "status": "not_necessary_exact_Q" if survives else "necessary_exact_Q",
            })
    return results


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
    all_results = []
    for cert_case in certificate_cases:
        case = cases[cert_case["cas"]]
        all_results.extend({"case": cert_case["cas"], **row} for row in analyse_case(case, cert_case))
    counts = Counter(x["status"] for x in all_results)
    report = {
        "scope": "90-case bounded corpus; exact rational homogeneous ideal membership",
        "cases": len(cases),
        "deletion_tests": len(all_results),
        "status_counts": dict(sorted(counts.items())),
        "necessary_source_class_deletions": sum(x["status"] == "necessary_exact_Q" for x in all_results),
        "membership_witness_avoids_source": sum(x["status"] == "membership_witness_avoids_source" for x in all_results),
        "not_necessary_exact_Q": sum(x["status"] == "not_necessary_exact_Q" for x in all_results),
        "results": all_results,
    }
    encoded = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(encoded, encoding="utf-8")
    if args.markdown_out:
        args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            "# Test exact de nécessité interclasse",
            "",
            f"- Corpus : {len(cases)} cas",
            f"- Tests de suppression : {len(all_results)}",
            "",
            "| Résultat | Nombre |",
            "|---|---:|",
            f"| Classe nécessaire (non-appartenance exacte sur Q) | {report['necessary_source_class_deletions']} |",
            f"| Témoin existant évitant déjà la classe | {report['membership_witness_avoids_source']} |",
            f"| Classe non nécessaire (appartenance exacte sur Q) | {report['not_necessary_exact_Q']} |",
            "",
            "## Interprétation",
            "",
            "Chaque test retire toutes les quadriques d'une classe source et décide exactement l'appartenance du générateur cible à l'idéal restant, au degré homogène du générateur.",
            "Une non-appartenance prouve la nécessité de la classe retirée relativement aux autres quadriques ; une appartenance prouve qu'elle n'est pas individuellement nécessaire.",
            "Les résultats restent bornés au corpus analysé et ne démontrent aucune généralisation.",
            "",
        ]
        args.markdown_out.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "results"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
