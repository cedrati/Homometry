#!/usr/bin/env python3
"""Exact rational ideal-membership tests for candidate interclass triples.

A positive triple is inclusion-minimal when deleting its three source classes
makes the target leave the remaining quadratic ideal, while every singleton
and pair deletion preserves membership. Pair-positive triples are excluded by
the preflight; all computations are exact over Q and bounded to the 90 cases.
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


def save_report(path: Path, report: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("cas_90.json"))
    parser.add_argument("--certificates", type=Path, default=Path(__file__).with_name("certificats_quadratiques.json.gz"))
    parser.add_argument("--pairs", type=Path, required=True)
    parser.add_argument("--singletons", type=Path, required=True)
    parser.add_argument("--preflight", type=Path, required=True)
    parser.add_argument("--json-out", type=Path, required=True)
    parser.add_argument("--markdown-out", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=250)
    args = parser.parse_args()

    cases = {c["nom"]: c for c in json.loads(args.cases.read_text(encoding="utf-8"))}
    with gzip.open(args.certificates, "rt", encoding="utf-8") as stream:
        certificate_cases = json.load(stream)["cas"]
    pair_report = json.loads(args.pairs.read_text(encoding="utf-8"))
    singleton_report = json.loads(args.singletons.read_text(encoding="utf-8"))
    preflight = json.loads(args.preflight.read_text(encoding="utf-8"))

    if set(cases) != {c["cas"] for c in certificate_cases}:
        raise ValueError("case/certificate corpus mismatch")
    if singleton_report["necessary_source_class_deletions"] != 0:
        raise ValueError("triplet minimality requires zero individually necessary source classes")
    positive_pairs = set()
    for row in pair_report["results"]:
        if row["status"] == "jointly_necessary_exact_Q":
            positive_pairs.add((row["case"], int(row["target_class"]), int(row["degree"]),
                                tuple(sorted(map(int, row["removed_source_classes"])))))

    results = []
    candidate_count = 0
    target_count = 0
    completed = False
    report = {
        "scope": "90-case bounded corpus; exact rational homogeneous ideal membership",
        "complete": False,
        "expected_candidates_from_preflight": int(preflight["candidate_triples"]),
        "candidates_reconstructed": 0,
        "triplet_deletion_tests_completed": 0,
        "status_counts": {},
        "triply_necessary_inclusion_minimal_triples": 0,
        "results": results,
    }
    save_report(args.json_out, report)

    for cert_case in certificate_cases:
        case_id = cert_case["cas"]
        case = cases[case_id]
        variables = tuple(range(2, int(case["r"]) + 1))
        parsed = [(int(g["classe"]), int(g["q"]), parse_poly(g["poly"]))
                  for g in case["I"] if g.get("poly")]
        quadrics = [(cl, poly) for cl, q, poly in parsed if q == 2]
        targets = {(cl, q): poly for cl, q, poly in parsed if q >= 3}
        quad_classes = [int(q["classe"]) for q in cert_case["quadriques"]]

        for cert in cert_case["certificats"]:
            target_class, degree = int(cert["classe"]), int(cert["q"])
            target = targets[(target_class, degree)]
            support_indices = {int(term[0]) for term in cert["termes"]}
            support_classes = {quad_classes[i] for i in support_indices}
            external_support = support_classes - {target_class}
            external_classes = sorted({cl for cl, _ in quadrics if cl != target_class})
            if len(external_classes) < 3 or not external_support:
                continue

            columns = list(monomials(variables, degree))
            target_vector = degree_vector(target, columns)
            rows_by_class = defaultdict(list)
            for source_class, quad in quadrics:
                for mu in monomials(variables, degree - 2):
                    rows_by_class[source_class].append(
                        degree_vector(multiply_monomial(quad, mu), columns)
                    )

            local_candidates = 0
            for triple in itertools.combinations(external_classes, 3):
                triple_set = set(triple)
                if not (triple_set & external_support):
                    continue
                pairs = [tuple(sorted(pair)) for pair in itertools.combinations(triple, 2)]
                if any((case_id, target_class, degree, pair) in positive_pairs for pair in pairs):
                    continue
                local_candidates += 1
                candidate_count += 1

                rows = [row for source_class, class_rows in rows_by_class.items()
                        if source_class not in triple_set for row in class_rows]
                base_rank = rank_exact(rows, len(columns))
                augmented_rank = rank_exact(rows + [target_vector], len(columns))
                survives = augmented_rank == base_rank
                results.append({
                    "case": case_id,
                    "target_class": target_class,
                    "degree": degree,
                    "removed_source_classes": list(triple),
                    "status": "not_triply_necessary_exact_Q" if survives
                              else "triply_necessary_inclusion_minimal_exact_Q",
                })

                if len(results) % args.checkpoint_every == 0:
                    counts = Counter(x["status"] for x in results)
                    report.update({
                        "candidates_reconstructed": candidate_count,
                        "triplet_deletion_tests_completed": len(results),
                        "status_counts": dict(sorted(counts.items())),
                        "triply_necessary_inclusion_minimal_triples": counts[
                            "triply_necessary_inclusion_minimal_exact_Q"],
                        "results": results,
                    })
                    save_report(args.json_out, report)
                    print(f"progress: {len(results)}/{preflight['candidate_triples']}", flush=True)

            if local_candidates:
                target_count += 1

    if candidate_count != int(preflight["candidate_triples"]):
        raise ValueError(f"candidate mismatch: reconstructed {candidate_count}, "
                         f"preflight {preflight['candidate_triples']}")
    counts = Counter(x["status"] for x in results)
    completed = True
    report.update({
        "complete": completed,
        "candidates_reconstructed": candidate_count,
        "targets_with_candidates": target_count,
        "triplet_deletion_tests_completed": len(results),
        "status_counts": dict(sorted(counts.items())),
        "triply_necessary_inclusion_minimal_triples": counts[
            "triply_necessary_inclusion_minimal_exact_Q"],
        "results": results,
    })
    save_report(args.json_out, report)

    lines = [
        "# Test exact de nécessité interclasse par triplets", "",
        f"- Préflight : {preflight['candidate_triples']} candidats",
        f"- Tests exacts terminés : {len(results)}",
        f"- Triplets conjointement nécessaires et inclusion-minimaux : "
        f"{report['triply_necessary_inclusion_minimal_triples']}",
        "", "| Résultat | Nombre |", "|---|---:|",
    ]
    lines.extend(f"| {k} | {v} |" for k, v in sorted(counts.items()))
    lines += ["", "Chaque résultat positif signifie que la suppression simultanée des trois classes "
              "fait sortir le générateur cible de l'idéal quadratique restant sur Q, tandis que "
              "les suppressions simples et doubles correspondantes préservent l'appartenance. "
              "Le résultat est exact sur le corpus borné de 90 cas ; il ne constitue pas un "
              "théorème général.", ""]
    args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
    args.markdown_out.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "results"},
                     ensure_ascii=False, indent=2), flush=True)


if __name__ == "__main__":
    main()
