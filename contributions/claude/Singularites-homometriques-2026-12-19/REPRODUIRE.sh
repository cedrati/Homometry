#!/usr/bin/env bash
# Reproduction non destructive (copie temporaire). Codes : 0 identique ; 1 différent ; 2 échec d'un script ; 3 incomplet / empreintes invalides.
# PARTIES par défaut : "empreintes compil enum audit branches classification tests" (≈ 10 min) ; ajouter "enum_long" pour le cas mixte k = 9 (≈ 25 min).
set -u
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PARTIES="${PARTIES:-empreintes compil enum audit branches classification tests}"
for f in branches.py enum_appariements.c audit_k8_sympy.py deps/z7b_6_112.txt EMPREINTES_SHA256.txt; do [ -f "$ICI/$f" ] || { echo "MANQUANT : $f"; exit 3; }; done
T="$(mktemp -d)"; cp -r "$ICI"/. "$T"/; cd "$T" || exit 3
python3 --version; python3 -c "import sympy; print('sympy', sympy.__version__)"; gcc --version | head -1
code=0
cj() { python3 comparer_json.py "$ICI/$1" "$T/$1" || code=1; }
ct() { diff -q "$ICI/$1" "$T/$1" > /dev/null && echo "IDENTIQUE  $T/$1" || { echo "DIFFÉRENT  $T/$1"; code=1; }; }
for p in $PARTIES; do case "$p" in
  empreintes) sha256sum -c --quiet EMPREINTES_SHA256.txt && echo "EMPREINTES OK" || { echo "EMPREINTES INVALIDES"; exit 3; } ;;
  compil)     gcc -O3 -o enum_appariements enum_appariements.c || exit 2 ;;
  enum)       ./enum_appariements 8 0 1 3 4 7 8 9 13 0 1 5 6 7 9 10 13 > enum_k8_a.json && ./enum_appariements 8 0 1 3 4 7 9 10 14 0 1 5 7 8 10 11 14 > enum_k8_b.json \
              && ./enum_appariements 9 0 1 3 6 7 8 14 16 20 0 1 7 9 13 14 15 17 20 > enum_k9_collision.json \
              && ./enum_appariements 9 0 1 3 4 7 15 16 18 21 0 1 3 6 14 15 17 18 21 > enum_k9_degenerescence.json || exit 2
              for f in enum_k8_a.json enum_k8_b.json enum_k9_collision.json enum_k9_degenerescence.json; do cj $f; done ;;
  enum_long)  ./enum_appariements 9 0 1 3 4 7 11 12 14 17 0 1 3 6 10 11 13 14 17 > enum_k9_mixte.json || exit 2; cj enum_k9_mixte.json ;;
  audit)      python3 -c "import json; exec(open('branches.py').read().rsplit('if __name__', 1)[0]); open('certificats_k8.json','w').write(json.dumps([analyse(A,B,True) for A,B in [([0,1,3,4,7,8,9,13],[0,1,5,6,7,9,10,13]),([0,1,3,4,7,9,10,14],[0,1,5,7,8,10,11,14])]], ensure_ascii=False, indent=1))" || exit 2
              cj certificats_k8.json
              python3 audit_k8_sympy.py > sortie_audit_k8_sympy.txt || exit 2; cj resultats_audit_k8_sympy.json; ct sortie_audit_k8_sympy.txt
              python3 audit_exemples_sympy.py > sortie_audit_exemples_sympy.txt || exit 2; cj resultats_audit_exemples_sympy.json; ct sortie_audit_exemples_sympy.txt ;;
  branches)   for n in k6 k7 k8 k9 k10; do python3 campagne_branches.py $n > journal_branches_$n.txt || exit 2; cj resultats_branches_$n.json; done ;;
  classification) python3 classification.py > sortie_classification.txt || exit 2; cj resultats_classification.json; ct sortie_classification.txt ;;
  tests)      python3 test_automatiques.py > sortie_tests.txt; t=$?; cat sortie_tests.txt | tail -1; [ $t -eq 0 ] || code=1 ;;
  *) echo "partie inconnue : $p"; exit 3 ;;
esac; done
echo "Dossier temporaire conservé : $T"; echo "Code de sortie : $code"; exit $code
