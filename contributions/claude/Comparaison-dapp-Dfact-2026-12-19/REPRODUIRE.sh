#!/bin/sh
# Reproduction non destructive : tout est recalculé dans une COPIE temporaire ; les références ne sont jamais écrites.
# Usage : PY=python3 ./REPRODUIRE.sh ; code de sortie 0 si toutes les sorties concordent (temps exclus), 1 sinon.
set -e
ICI="$(cd "$(dirname "$0")" && pwd)"; PY="${PY:-python3}"; T="$(mktemp -d)"; ech=0
cp -r "$ICI"/*.py "$ICI/deps" "$ICI/src34" "$T/"
cd "$T"
g++ -O3 -std=c++17 src34/audit_fibres_k7_diam26_45.cpp -o audit_fibres
./audit_fibres 26 45 > fibres_ambigues_k7_D26_45.json
cmp -s fibres_ambigues_k7_D26_45.json "$ICI/fibres_ambigues_k7_D26_45.json" && echo "IDENTIQUE  fibres (PR #34 régénérées)" || { echo "DIFFÉRENT  fibres"; ech=1; }
$PY dapp_independant.py fibres_ambigues_k7_D26_45.json resultats_109.json > journal_109.txt
$PY fibres_critiques.py > /dev/null; $PY connexite_detail.py > /dev/null; $PY extension.py > journal_extension.txt
for f in resultats_109.json resultats_z7b_46_60.json resultats_sondage_61_112.json resultats_non_ambigus.json; do
  $PY comparer_json.py "$ICI/$f" "$f" || ech=1
done
for f in sortie_fibres_critiques.txt sortie_connexite_detail.txt; do
  cmp -s "$f" "$ICI/$f" && echo "IDENTIQUE  $f" || { echo "DIFFÉRENT  $f"; ech=1; }
done
rm -rf "$T"; echo "BILAN : $( [ $ech = 0 ] && echo OK || echo ÉCARTS )"; exit $ech
