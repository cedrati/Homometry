#!/usr/bin/env bash
# Reproduction non destructive (copie temporaire). Codes : 0 identique ; 1 différent ; 2 échec ; 3 incomplet / empreintes invalides.
# Dépendances : Python ≥ 3.11, sympy (1.14.0 testé), python-flint (0.9.0 testé). PARTIES par défaut : toutes.
set -u
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PARTIES="${PARTIES:-empreintes reduction obstructions radical ordres exemple tests}"
for f in branches.py reduction.py radical.py EMPREINTES_SHA256.txt copies_pr43/resultats_branches_k9.json; do [ -f "$ICI/$f" ] || { echo "MANQUANT : $f"; exit 3; }; done
T="$(mktemp -d)"; cp -r "$ICI"/. "$T"/; cd "$T" || exit 3
python3 --version; python3 -c "import sympy, flint; print('sympy', sympy.__version__, '; python-flint', flint.__version__)" || exit 3
code=0
cj() { python3 comparer_json.py "$ICI/$1" "$T/$1" || code=1; }
ct() { diff -q "$ICI/$1" "$T/$1" > /dev/null && echo "IDENTIQUE  $T/$1" || { echo "DIFFÉRENT  $T/$1"; code=1; }; }
for p in $PARTIES; do case "$p" in
  empreintes)  sha256sum -c --quiet EMPREINTES_SHA256.txt && echo "EMPREINTES OK" || { echo "EMPREINTES INVALIDES"; exit 3; } ;;
  reduction)   python3 campagne_reduction.py > journal_reduction.txt 2>&1 || exit 2; cj resultats_reduction.json ;;
  obstructions) python3 obstructions.py > journal_obstructions.txt 2>&1 || exit 2; cj resultats_obstructions.json ;;
  radical)     python3 radical.py > journal_radical.txt 2>&1 || exit 2; cj resultats_radical.json ;;
  ordres)      python3 ordres_superieurs.py > journal_ordres_superieurs.txt 2>&1 || exit 2; cj resultats_ordres_superieurs.json ;;
  exemple)     python3 exemple_abstrait.py > sortie_exemple_abstrait.txt 2>&1 || exit 2; ct sortie_exemple_abstrait.txt ;;
  tests)       python3 test_automatiques.py > sortie_tests.txt; t=$?; tail -1 sortie_tests.txt; [ $t -eq 0 ] || code=1 ;;
  *) echo "partie inconnue : $p"; exit 3 ;;
esac; done
echo "Dossier temporaire conservé : $T"; echo "Code de sortie : $code"; exit $code
