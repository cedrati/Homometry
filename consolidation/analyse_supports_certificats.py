#!/usr/bin/env python3
"""Analyse les dépendances interclasses des certificats quadratiques exacts.

Entrée : certificats_quadratiques.json.gz produit par certificats.py.
Sortie : JSON synthétique et rapport Markdown facultatifs.
Aucune dépendance externe ; les certificats ne sont jamais recalculés ni modifiés.
"""
from __future__ import annotations

import argparse
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path


def strongly_connected_components(graph: dict[str, set[str]]) -> list[list[str]]:
    """Tarjan, déterministe grâce au tri des sommets et voisins."""
    index = 0
    stack: list[str] = []
    on_stack: set[str] = set()
    indices: dict[str, int] = {}
    low: dict[str, int] = {}
    result: list[list[str]] = []

    def visit(v: str) -> None:
        nonlocal index
        indices[v] = low[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)
        for w in sorted(graph.get(v, set())):
            if w not in indices:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on_stack:
                low[v] = min(low[v], indices[w])
        if low[v] == indices[v]:
            component = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                component.append(w)
                if w == v:
                    break
            result.append(sorted(component))

    vertices = set(graph)
    for neighbours in graph.values():
        vertices.update(neighbours)
    for v in sorted(vertices):
        if v not in indices:
            visit(v)
    return sorted(result, key=lambda c: (len(c), c))


def analyse(payload: dict) -> dict:
    cases = payload["cas"]
    totals = Counter()
    support_sizes = Counter()
    cross_by_case = Counter()
    edge_weights: Counter[tuple[str, str]] = Counter()
    graph: dict[str, set[str]] = defaultdict(set)
    per_case = []
    per_certificate = []

    for case in cases:
        quad_classes = [str(q["classe"]) for q in case["quadriques"]]
        local = Counter()
        for cert in case["certificats"]:
            target = str(cert["classe"])
            support_indices = sorted({int(term[0]) for term in cert["termes"]})
            if not support_indices:
                raise ValueError(f"certificat sans support : {case['cas']} / {target} / q={cert['q']}")
            if any(j < 0 or j >= len(quad_classes) for j in support_indices):
                raise ValueError(f"indice de quadrique hors limites : {case['cas']} / {support_indices}")
            support = sorted({quad_classes[j] for j in support_indices})
            is_cross = any(source != target for source in support)
            external = [source for source in support if source != target]
            per_certificate.append({
                "case": case["cas"],
                "target_class": target,
                "degree": int(cert["q"]),
                "support_quadric_indices": support_indices,
                "support_classes": support,
                "external_support_classes": external,
                "support_class_count": len(support),
                "term_count": len(cert["termes"]),
                "cross_class": is_cross,
            })
            totals["certificates"] += 1
            totals["terms"] += len(cert["termes"])
            totals["cross_class_certificates" if is_cross else "within_class_only_certificates"] += 1
            support_sizes[str(len(support))] += 1
            local["certificates"] += 1
            local["cross_class_certificates" if is_cross else "within_class_only_certificates"] += 1
            for source in support:
                edge_weights[(target, source)] += 1
                graph[target].add(source)
        if local["cross_class_certificates"]:
            cross_by_case[case["cas"]] = local["cross_class_certificates"]
        per_case.append({
            "case": case["cas"],
            "certificates": local["certificates"],
            "within_class_only": local["within_class_only_certificates"],
            "cross_class": local["cross_class_certificates"],
        })

    edges = [
        {"target_class": target, "quadric_class": source, "certificate_count": count}
        for (target, source), count in sorted(edge_weights.items())
    ]
    components = strongly_connected_components(graph)
    nontrivial_scc = [c for c in components if len(c) > 1]
    return {
        "scope": "bounded corpus; exact rational certificates as stored",
        "cases": len(cases),
        "totals": dict(totals),
        "support_size_distribution": dict(sorted(support_sizes.items(), key=lambda x: int(x[0]))),
        "dependency_edges": edges,
        "dependency_graph": {v: sorted(ns) for v, ns in sorted(graph.items())},
        "strongly_connected_components": components,
        "nontrivial_strongly_connected_components": nontrivial_scc,
        "cases_with_cross_class_certificates": dict(sorted(cross_by_case.items())),
        "per_case": per_case,
        "per_certificate": per_certificate,
    }


def render_markdown(report: dict) -> str:
    t = report["totals"]
    cross = t.get("cross_class_certificates", 0)
    within = t.get("within_class_only_certificates", 0)
    lines = [
        "# Analyse des supports des certificats quadratiques",
        "",
        f"**Périmètre :** {report['cases']} cas du corpus borné ; certificats rationnels exacts existants.",
        "",
        "## Résultat global",
        "",
        f"- Générateurs certifiés : {t.get('certificates', 0)}",
        f"- Termes de certificats : {t.get('terms', 0)}",
        f"- Certificats utilisant uniquement leur quadrique de classe : {within}",
        f"- Certificats utilisant au moins une quadrique d'une autre classe : {cross}",
        f"- Cas comportant au moins un certificat interclasse : {len(report['cases_with_cross_class_certificates'])}",
        "",
        "## Distribution du nombre de classes sources",
        "",
        "| Classes sources distinctes | Nombre de certificats |",
        "|---:|---:|",
    ]
    for size, count in report["support_size_distribution"].items():
        lines.append(f"| {size} | {count} |")
    lines += ["", "## Dépendances orientées", "",
              "Une arête cible → source signifie qu'un certificat du générateur de la classe cible utilise la quadrique de la classe source.", "",
              "| Classe cible | Classe source | Nombre de certificats |",
              "|---:|---:|---:|"]
    for edge in report["dependency_edges"]:
        lines.append(f"| {edge['target_class']} | {edge['quadric_class']} | {edge['certificate_count']} |")
    lines += ["", "## Composantes fortement connexes non triviales", ""]
    scc = report["nontrivial_strongly_connected_components"]
    if scc:
        lines.extend("- " + ", ".join(component) for component in scc)
    else:
        lines.append("Aucune.")
    lines += [
        "",
        "## Interprétation et limites",
        "",
        "- Un certificat est « interclasse » dès qu'au moins une quadrique d'une classe différente apparaît avec un coefficient non nul.",
        "- La présence d'une arête ne prouve pas que cette quadrique est indispensable : le certificat choisi par le solveur peut ne pas être minimal.",
        "- Les cycles du graphe décrivent les supports des certificats fournis, pas une dépendance algébrique minimale.",
        "- Ces résultats portent uniquement sur les certificats du corpus borné ; aucune généralisation n'est établie.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path(__file__).with_name("certificats_quadratiques.json.gz"))
    parser.add_argument("--json-out", type=Path)
    parser.add_argument("--markdown-out", type=Path)
    parser.add_argument("--detail-json-out", type=Path, help="export détaillé, une ligne par certificat")
    args = parser.parse_args()
    with gzip.open(args.input, "rt", encoding="utf-8") as stream:
        report = analyse(json.load(stream))
    encoded = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(encoded, encoding="utf-8")
    else:
        print(encoded)
    if args.markdown_out:
        args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
        args.markdown_out.write_text(render_markdown(report), encoding="utf-8")
    if args.detail_json_out:
        args.detail_json_out.parent.mkdir(parents=True, exist_ok=True)
        detail = {"scope": report["scope"], "cases": report["cases"], "per_certificate": report["per_certificate"]}
        sidecar = Path(__file__).parent
        case_rows = json.loads((sidecar / "cas_90.json").read_text(encoding="utf-8"))
        mechanism_rows = json.loads((sidecar / "resultats_mecanisme_quadratique.json").read_text(encoding="utf-8"))["cas"]
        reduction_rows = json.loads((sidecar / "copies_pr44" / "resultats_reduction.json").read_text(encoding="utf-8"))["paires"]
        t3_rows = json.loads((sidecar / "resultats_immerges_T3.json").read_text(encoding="utf-8"))
        mechanism = {row["cas"]: row for row in mechanism_rows}
        reduction = {f"k{row['k']}_{'_'.join(map(str, row['A']))}": row for row in reduction_rows}
        t3_cases = {row["cas"] for row in t3_rows}
        case_lookup = {row["nom"]: row for row in case_rows}
        enriched = []
        for cert in detail["per_certificate"]:
            case_id = cert["case"]
            case_row = case_lookup[case_id]
            mechanism_row = mechanism[case_id]
            reduction_row = reduction[case_id]
            target = str(cert["target_class"])
            q_max = max((int(poly["q"]) for poly in case_row["I"] if str(poly["classe"]) == target), default=2)
            cert["m_eff"] = int(mechanism_row["m_eff_classes_fautives"][target])
            cert["q_max_target_class"] = q_max
            cert["geometry_type"] = reduction_row["type_PR43"]
            cert["T3_case"] = case_id in t3_cases
            cert["k"] = int(reduction_row["k"])
            enriched.append(cert)
        class_occurrences = sum(len(row["m_eff_classes_fautives"]) for row in mechanism_rows)
        certificate_keys = [(row["case"], row["target_class"], row["degree"]) for row in enriched]
        if len(enriched) != report["totals"]["certificates"]:
            raise ValueError(f"jointure incomplète : {len(enriched)} certificats enrichis pour {report['totals']['certificates']} attendus")
        if len(set(certificate_keys)) != len(certificate_keys):
            raise ValueError("doublon de clé (cas, classe cible, degré) dans les certificats enrichis")
        if any(row["q_max_target_class"] < row["degree"] for row in enriched):
            raise ValueError("degré du certificat supérieur au q_max de sa classe cible")
        if class_occurrences != 589 or len(t3_cases) != 25 or len(case_lookup) != 90:
            raise ValueError(f"contrôle des métadonnées inattendu : classes={class_occurrences}, T3={len(t3_cases)}, cas={len(case_lookup)}")
        detail["per_certificate"] = enriched
        cross_tabs = Counter()
        target_summary = Counter()
        for row in enriched:
            cross_tabs[(row["degree"], row["m_eff"], row["geometry_type"], row["T3_case"], row["cross_class"])] += 1
            target_summary[(row["target_class"], row["m_eff"], row["geometry_type"], row["T3_case"], row["cross_class"])] += 1
        detail["cross_tabs"] = [
            {"degree": q, "m_eff": m, "geometry_type": geometry, "T3_case": t3, "cross_class": cross, "certificates": count}
            for (q, m, geometry, t3, cross), count in sorted(cross_tabs.items())
        ]
        detail["target_class_summary"] = [
            {"target_class": target, "m_eff": m, "geometry_type": geometry, "T3_case": t3, "cross_class": cross, "certificates": count}
            for (target, m, geometry, t3, cross), count in sorted(target_summary.items())
        ]
        detail["metadata_join"] = {
            "class_occurrences": class_occurrences,
            "T3_cases": len(t3_cases),
            "geometry_types": sorted({row["type_PR43"] for row in reduction_rows}),
            "case_count": len(case_lookup),
            "certificate_count": len(enriched),
            "unique_certificate_keys": len(set(certificate_keys)),
            "join_keys": ["case", "target_class", "degree"],
            "checks": "passed",
        }
        args.detail_json_out.write_text(json.dumps(detail, ensure_ascii=False, indent=2) + chr(10), encoding="utf-8")


if __name__ == "__main__":
    main()
