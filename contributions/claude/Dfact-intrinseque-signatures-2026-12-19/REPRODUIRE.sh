#!/usr/bin/env bash
# Reproduction non destructive : copie du dossier dans un répertoire temporaire, recalcul, comparaison aux références.
# Codes : 0 = tout identique ; 1 = au moins une sortie différente ; 2 = un script a échoué ; 3 = dossier incomplet.
# Option : PARTIES="dfact cycles reflexion echange graphes strates" (défaut : toutes ; durée totale ≈ 30 min sur 1 cœur).
set -u
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PARTIES="${PARTIES:-dfact cycles reflexion echange graphes strates}"
for f in dapp_independant.py deps/noyau_theta.py deps/z7b_6_112.txt fibres_ambigues_k7_D26_45.json resultats_109.json comparer_json.py; do
  [ -f "$ICI/$f" ] || { echo "MANQUANT : $f"; exit 3; }; done
T="$(mktemp -d)"; cp -r "$ICI"/. "$T"/; cd "$T" || exit 3
python3 --version; python3 -c "import sympy; print('sympy', sympy.__version__)" 2>/dev/null
code=0
lance() { python3 "$1" > "$2" 2>&1 || { echo "ÉCHEC : $1"; exit 2; }; }
compare() { python3 comparer_json.py "$ICI/$1" "$T/$1" || code=1; }
for p in $PARTIES; do case "$p" in
  dfact)     lance dfact_intrinseque_v2.py sortie_dfact_intrinseque_v2.txt; compare resultats_dfact_intrinseque_v2.json
             diff -q "$ICI/sortie_dfact_intrinseque_v2.txt" sortie_dfact_intrinseque_v2.txt > /dev/null || { echo "DIFFÉRENT  sortie_dfact_intrinseque_v2.txt"; code=1; } ;;
  cycles)    lance cycles_communs.py journal_cycles.txt; compare resultats_cycles_communs_109.json ;;
  reflexion) lance test_reflexion_partielle.py journal_reflexion_partielle.txt; compare resultats_reflexion_partielle_109.json ;;
  echange)   lance test_echange.py journal_echange.txt; compare resultats_echange_109.json ;;
  graphes)   lance graphes_transport.py journal_graphes.txt; compare resultats_graphes_transport_109.json ;;
  strates)   lance strates_vs_signatures.py sortie_strates_vs_signatures.txt; lance synthese_signatures.py sortie_synthese_signatures.txt
             diff -q "$ICI/sortie_synthese_signatures.txt" sortie_synthese_signatures.txt > /dev/null || { echo "DIFFÉRENT  sortie_synthese_signatures.txt"; code=1; }
             diff -q "$ICI/sortie_strates_vs_signatures.txt" sortie_strates_vs_signatures.txt > /dev/null || { echo "DIFFÉRENT  sortie_strates_vs_signatures.txt"; code=1; } ;;
  *) echo "partie inconnue : $p"; exit 3 ;;
esac; done
echo "Dossier temporaire conservé : $T"; echo "Code de sortie : $code"; exit $code
