#!/usr/bin/env python3
"""Construit RESULTATS_BALAYAGE.md à partir de sortie_post_balayage.txt et sorties_balayage/journal.txt."""
import re
J = {}
for l in open("sorties_balayage/journal.txt"):
    m = re.match(r"p=(\d+) : ensembles normalisés = (\d+) ; groupes non triviaux = (\d+)", l)
    if m: J[int(m[1])] = (int(m[2]), int(m[3]))
rows = []; nonrel = {}
for l in open("sortie_post_balayage.txt"):
    m = re.match(r"p=(\d+) : classes .* = (\d+) ; relevables = (\d+) ; NON relevables \(tous σ\) = (\d+) ; désaccords K/S = (\d+) ; relevables malgré une chute de rang pour un σ = (\d+)", l)
    if m: rows.append(tuple(int(x) for x in m.groups()))
out = ["# Balayage exhaustif k = 6, p premier ≤ 317 — résultats bruts [Calc]", "",
       "- Généré par `tableau_balayage.py` à partir de `sortie_post_balayage.txt` et de `sorties_balayage/journal.txt`.",
       "- « classes » : classes de paires homométriques non triviales modulo translations, réflexions et multiplicateurs communs.",
       "- « NON relevables » : niveau N2, c'est-à-dire aucun relèvement pour aucun appariement admissible, test exact.", "",
       "| p | ensembles normalisés | groupes de clé | classes | relevables | **NON relevables** | désaccords K/S | relevables malgré une chute de rang |",
       "|---|---|---|---|---|---|---|---|"]
for (p, c, r, n, d, ch) in rows:
    e = J.get(p, ("—", "—"))
    out.append(f"| {p} | {e[0]} | {e[1]} | {c} | {r} | {'**'+str(n)+'**' if n else 0} | {d} | {ch} |")
tot = sum(r[3] for r in rows); ps = [r[0] for r in rows if r[3]]
fin = "FIN" in open("sortie_post_balayage.txt").read()
out += ["", f"**Premiers balayés : {len(rows)}. Balayage complet jusqu'à 317 : {'oui' if fin else 'NON'}.**",
        "", f"**Premiers ayant au moins une classe non relevable : {ps}** ({tot} classes au total).",
        "", f"Collisions de hachage signalées : {sum('collision' in l for l in open('sorties_balayage/journal.txt'))}."]
open("RESULTATS_BALAYAGE.md", "w").write("\n".join(out) + "\n")
print("\n".join(out[-5:]))
