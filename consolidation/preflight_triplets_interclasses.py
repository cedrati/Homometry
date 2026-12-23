#!/usr/bin/env python3
"""Count candidate inclusion-minimal triples after exact pair-deletion tests.

A triple is a candidate only if at least one member occurs in the supplied
certificate support and none of its three constituent pairs is jointly
necessary. Triples wholly absent from the certificate support are excluded:
the existing exact certificate already witnesses membership after their
deletion. This script counts candidates only; it performs no ideal-membership
rank computation.
"""
from __future__ import annotations

import argparse
import gzip
import itertools
import json
from collections import Counter
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("cas_90.json"))
    parser.add_argument("--certificates", type=Path, default=Path(__file__).with_name("certificats_quadratiques.json.gz"))
    parser.add_argument("--pairs", type=Path, required=True)
    parser.add_argument("--detail", type=Path, required=True)
    parser.add_argument("--json-out", type=Path, required=True)
    parser.add_argument("--markdown-out", type=Path, required=True)
    args = parser.parse_args()

    cases = {c["nom"]: c for c in json.loads(args.cases.read_text(encoding="utf-8"))}
    with gzip.open(args.certificates, "rt", encoding="utf-8") as stream:
        certificate_cases = json.load(stream)["cas"]
    pair_report = json.loads(args.pairs.read_text(encoding="utf-8"))
    detail_report = json.loads(args.detail.read_text(encoding="utf-8"))

    positive_pairs = set()
    for row in pair_report["results"]:
        if row["status"] == "jointly_necessary_exact_Q":
            pair = tuple(sorted(map(int, row["removed_source_classes"])))
            positive_pairs.add((row["case"], int(row["target_class"]), int(row["degree"]), pair))

    metadata = {
        (row["case"], int(row["target_class"]), int(row["degree"])): row
        for row in detail_report["per_certificate"]
    }

    totals = Counter()
    by_k = Counter()
    by_meff = Counter()
    by_geometry = Counter()
    by_t3 = Counter()
    per_target = []
    candidate_examples = []

    for cert_case in certificate_cases:
        case_id = cert_case["cas"]
        case = cases[case_id]
        quadrics = [g for g in case["I"] if int(g["q"]) == 2 and g["poly"]]
        for cert in cert_case["certificats"]:
            target_class, degree = int(cert["classe"]), int(cert["q"])
            key = (case_id, target_class, degree)
            quad_classes = [int(q["classe"]) for q in cert_case["quadriques"]]
            support_indices = {int(term[0]) for term in cert["termes"]}
            support_classes = {quad_classes[i] for i in support_indices}
            external_support = support_classes - {target_class}
            external_classes = sorted({int(g["classe"]) for g in quadrics if int(g["classe"]) != target_class})
            if len(external_classes) < 3 or not external_support:
                continue

            local = 0
            for triple in itertools.combinations(external_classes, 3):
                if not (set(triple) & external_support):
                    continue
                pairs = [tuple(sorted(pair)) for pair in itertools.combinations(triple, 2)]
                if any((case_id, target_class, degree, pair) in positive_pairs for pair in pairs):
                    continue
                local += 1
                totals["candidate_triples"] += 1
                row = metadata[key]
                by_k[row["k"]] += 1
                by_meff[row["m_eff"]] += 1
                by_geometry[row["geometry_type"]] += 1
                by_t3[row["T3_case"]] += 1
                if len(candidate_examples) < 100:
                    candidate_examples.append({
                        "case": case_id,
                        "target_class": target_class,
                        "degree": degree,
                        "triple": list(triple),
                        "m_eff": row["m_eff"],
                        "geometry_type": row["geometry_type"],
                        "T3_case": row["T3_case"],
                    })
            if local:
                per_target.append({
                    "case": case_id,
                    "target_class": target_class,
                    "degree": degree,
                    "candidate_triples": local,
                    "m_eff": metadata[key]["m_eff"],
                    "k": metadata[key]["k"],
                })

    report = {
        "scope": "90-case bounded corpus; candidate counting only; no triple-deletion membership tests performed",
        "pair_positive_count": len(positive_pairs),
        "candidate_triples": totals["candidate_triples"],
        "targets_with_candidates": len(per_target),
        "by_k": {str(k): v for k, v in sorted(by_k.items())},
        "by_m_eff": {str(k): v for k, v in sorted(by_meff.items())},
        "by_geometry": dict(sorted(by_geometry.items())),
        "by_T3_case": {str(k).lower(): v for k, v in sorted(by_t3.items())},
        "per_target": per_target,
        "first_100_candidates": candidate_examples,
        "interpretation": [
            "Triples with all three classes absent from the existing certificate support are excluded because that certificate already witnesses membership after deletion.",
            "Triples containing a pair already jointly necessary are excluded because they cannot be inclusion-minimal triples.",
            "Remaining triples require exact rational ideal-membership tests before any necessity claim can be made."
        ]
    }
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Préflight des triplets minimaux interclasses",
        "",
        f"- Paires conjointement nécessaires exclues : {len(positive_pairs)}",
        f"- Triplets candidats restant à tester exactement : {totals['candidate_triples']}",
        f"- Cibles (cas, classe, degré) concernées : {len(per_target)}",
        "",
        "## Par multiplicité effective",
        "",
        "| m_eff | Triplets candidats |",
        "|---:|---:|",
    ]
    lines.extend(f"| {k} | {v} |" for k, v in sorted(by_meff.items()))
    lines += ["", "## Par type géométrique", "", "| Géométrie | Triplets candidats |", "|---|---:|"]
    lines.extend(f"| {k} | {v} |" for k, v in sorted(by_geometry.items()))
    lines += [
        "",
        "Ce préflight ne décide aucune appartenance pour les triplets. Il réduit seulement les candidats minimaux : tout triplet contenant une paire déjà nécessaire n'est pas minimal, et tout triplet absent du support du certificat existant est déjà évité par un témoin exact.",
        ""
    ]
    args.markdown_out.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("per_target", "first_100_candidates")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
