#!/bin/sh
# REPRODUIRE_v2.sh — version qui NE remplace PAS le manifeste de référence (point 4 de l'audit ChatGPT, PR #31).
# Usage : PY=/chemin/vers/python ./REPRODUIRE_v2.sh   (défaut : python3). À lancer dans le dossier de la PR #31.
# 1. Conserve EMPREINTES_SHA256.txt (manifeste de référence) ; s'il n'existe pas de copie, crée EMPREINTES_REFERENCE.txt.
# 2. Relance tous les certificats (mêmes commandes que REPRODUIRE.sh).
# 3. Écrit les empreintes recalculées dans EMPREINTES_RECALCULEES.txt et les COMPARE au manifeste de référence.
# 4. Écrit les versions logicielles dans VERSIONS_ENVIRONNEMENT.txt.
set -e
cd "$(dirname "$0")"
PY="${PY:-python3}"
[ -f EMPREINTES_REFERENCE.txt ] || cp EMPREINTES_SHA256.txt EMPREINTES_REFERENCE.txt
$PY -c "import sys, sympy, mpmath, cypari2; from importlib.metadata import version; p = cypari2.Pari(); print('Python', sys.version.split()[0]); print('sympy', sympy.__version__); print('mpmath', mpmath.__version__); print('cypari2', version('cypari2')); print('PARI', p.version())" > VERSIONS_ENVIRONNEMENT.txt
$PY murs_symbolique.py > /dev/null
$PY etape4_identite_v2.py > sortie_etape4_identite_v2.txt
$PY contre_exemple_maximalite_v2.py > sortie_contre_exemple_maximalite_v2.txt
$PY necessite_instances.py > /dev/null
$PY ljunggren_verif_v2.py > sortie_ljunggren_verif_v2.txt
$PY murs_stabilisateur_v2.py > sortie_murs_stabilisateur_v2.txt
$PY phi7_multiplicite_v2.py > sortie_phi7_multiplicite_v2.txt
$PY rang_jacobien.py > /dev/null
$PY rang_jacobien_complement.py > /dev/null
sha256sum *.py deps/* sortie_*.txt > EMPREINTES_RECALCULEES.txt
if diff EMPREINTES_REFERENCE.txt EMPREINTES_RECALCULEES.txt > DIFF_EMPREINTES.txt; then
  echo "EMPREINTES IDENTIQUES au manifeste de référence" | tee RESULTAT_COMPARAISON.txt
else
  echo "DIFFÉRENCES d'empreintes : voir DIFF_EMPREINTES.txt" | tee RESULTAT_COMPARAISON.txt
fi
