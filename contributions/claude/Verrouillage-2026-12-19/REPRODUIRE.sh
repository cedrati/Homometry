#!/bin/sh
# Procédure de reproduction des certificats (verrouillage, 19/12/2026). Dépendances : Python 3 (>= 3.10), sympy, cypari2,
# mpmath. Toutes les entrées sont dans deps/ (noyau_theta.py de la PR #27 ; z7b_6_112.txt = concaténation des listes
# z7b_6_64.txt et z7b_65_112.txt de la PR #21). Aucune dépendance à l'environnement de travail de Claude.
set -e
cd "$(dirname "$0")"
python3 murs_symbolique.py                  # point 2 : 35 murs, énumération symbolique exacte        (~1 s)
python3 etape4_identite_v2.py > sortie_etape4_identite_v2.txt               # étape 4 du Théorème 3′, 5 216 appariements              (~10 s)
python3 contre_exemple_maximalite_v2.py > sortie_contre_exemple_maximalite_v2.txt     # point 1 : contre-exemple t = 7, assertion effective      (~5 s)
python3 necessite_instances.py              # point 1 : nécessité instance par instance, 22 rapports   (~20 s)
python3 ljunggren_verif_v2.py > sortie_ljunggren_verif_v2.txt               # Proposition L sur 2 070 + aléatoires                    (~15 s)
python3 murs_stabilisateur_v2.py > sortie_murs_stabilisateur_v2.txt            # contrôle par grille (indépendant du point 2)             (~25 s)
python3 phi7_multiplicite_v2.py > sortie_phi7_multiplicite_v2.txt             # Φ7 simple, 5 496 couples                                 (~4 min)
python3 rang_jacobien.py                    # point 3 : mineurs 10x10 en t                             (~3 min)
python3 rang_jacobien_complement.py         # point 3 : pgcd final des mineurs                         (~3 min)
sha256sum *.py deps/* sortie_*.txt > EMPREINTES_SHA256.txt
