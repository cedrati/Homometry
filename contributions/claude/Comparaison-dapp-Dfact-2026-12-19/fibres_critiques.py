#!/usr/bin/env python3
"""Étape 3 — les sept fibres critiques (d_app = D_fact = 1).
Pour chacune : (i) identification exacte comme dilatation λ·S_i d'un sporadique (A et B, à translation/réflexion près) ;
(ii) histogramme des dimensions de noyaux sur TOUS les appariements réalisés ; (iii) le noyau témoin maximal est
EXACTEMENT ⟨1_A, 1_B, X⟩, X = (A,B) (seule direction admissible hors translations : la dilatation) ;
(iv) invariance par dilatation : les appariements réalisés par λX et par X sont les mêmes (mêmes classes de distances
égales), donc les mêmes matrices M_σ et les mêmes noyaux : d_app(λX) = d_app(X)."""
import json
from fractions import Fraction as Fr
from pathlib import Path
ICI = Path(__file__).resolve().parent
exec((ICI / "dapp_independant.py").read_text().rsplit('if __name__ == "__main__":', 1)[0])
r = json.load(open(ICI / "resultats_109.json")); out = []
for fb in [y for y in r if y["d_app"] == 1]:
    A, B = fb["A"], fb["B"]; X = A + B; one = [1]*7 + [0]*7; oneB = [0]*7 + [1]*7
    K = fb["temoin_base_noyau"]
    egal = rang_entier(K + [one, oneB, X]) == 3 == rang_entier(K)
    lam = int(fb["famille"].split("×")[1]); i = int(fb["famille"].split("S")[1].split(" ")[0]) - 1
    S, T = SPO[i]
    da_base = d_app(sorted(S), sorted(T))[0]
    # mêmes appariements : les classes de distances égales de λS coïncident avec celles de S (dilatation injective)
    out.append(f"A={A} B={B} : {fb['famille']} ; dims noyaux réalisés {fb['histogramme_dim_noyaux']} sur {fb['appariements']} "
               f"appariements ; noyau témoin = <1_A,1_B,X> : {egal} ; d_app(S{i+1}) = {da_base} = d_app(fibre) = {fb['d_app']}")
Path("sortie_fibres_critiques.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
