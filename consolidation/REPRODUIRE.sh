#!/usr/bin/env bash
# Reproduction non destructive de la consolidation (copie temporaire).
# Codes : 0 identique ; 1 différent ; 2 échec d'un script ; 3 incomplet / empreintes invalides / dépendance absente.
# Dépendances : Python ≥ 3.11, sympy (1.14.0), python-flint (0.9.0), Singular (passagemath-singular 10.8.17 → Singular 4.4.1).
# PARTIES par défaut : empreintes export singular immerges nilpotence certificats verificateur mecanisme bijection transition jouet tests (≈ 15 min)
# Parties optionnelles longues : singular_long (cas k10_0_1_2_3_5_7_8_9_11_14, ≈ 20–50 min), jouet_N4 (non borné en temps).
set -u
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PARTIES="${PARTIES:-empreintes export singular immerges nilpotence certificats verificateur mecanisme bijection transition jouet tests}"
export SINGULAR="${SINGULAR:-$(python3 -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')/sage_wheels/bin/Singular}"
[ -x "$SINGULAR" ] || { echo "Singular introuvable : $SINGULAR (pip install passagemath-singular)"; exit 3; }
for f in branches.py reduction.py radical.py singular_export.py EMPREINTES_SHA256.txt copies_pr43/resultats_branches_k9.json; do [ -f "$ICI/$f" ] || { echo "MANQUANT : $f"; exit 3; }; done
T="$(mktemp -d)"; cp -r "$ICI"/. "$T"/; cd "$T" || exit 3
python3 --version; python3 -c "import sympy, flint; print('sympy', sympy.__version__, '; python-flint', flint.__version__)" || exit 3
echo "Singular : $("$SINGULAR" -q <<< 'print(system("version")); quit;')"
code=0
cj() { python3 comparer_json.py "$ICI/$1" "$T/$1" || code=1; }
ct() { diff -q "$ICI/$1" "$T/$1" > /dev/null && echo "IDENTIQUE  $T/$1" || { echo "DIFFÉRENT  $T/$1"; code=1; }; }
for p in $PARTIES; do case "$p" in
  empreintes)  sha256sum -c --quiet EMPREINTES_SHA256.txt && echo "EMPREINTES OK" || { echo "EMPREINTES INVALIDES"; exit 3; } ;;
  export)      python3 singular_export.py > /dev/null || exit 2; cj cas_90.json
               for f in "$ICI"/singular/*.sing; do diff -q "$f" "singular/$(basename "$f")" > /dev/null || { echo "DIFFÉRENT singular/$(basename "$f")"; code=1; }; done; echo "scripts Singular comparés" ;;
  singular)    python3 singular_lancer.py > journal_singular.txt 2>&1 || exit 2
               python3 - "$ICI/resultats_singular.json" resultats_singular.json <<'P' || code=1
import json, sys
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
ok = a["cas"] == b["cas"]; print(("IDENTIQUE" if ok else "DIFFÉRENT") + "  resultats_singular.json (champ cas ; cas long non relancé)"); b["cas_long"] = a["cas_long"]
json.dump(b, open(sys.argv[2], "w"), ensure_ascii=False, indent=1); sys.exit(0 if ok else 1)
P
               ;;
  singular_long) (cd singular && timeout 3600 "$SINGULAR" -q k10_0_1_2_3_5_7_8_9_11_14.sing > ../sortie_singular_cas_long_reproduite.txt 2>&1); grep -v "^$" sortie_singular_cas_long_reproduite.txt | head -11 | diff -q - <(head -11 "$ICI/sortie_singular_cas_long.txt") > /dev/null && echo "IDENTIQUE  cas long (partie GTZ)" || { echo "DIFFÉRENT  cas long"; code=1; } ;;
  immerges)    python3 immerges_T3.py > journal_immerges.txt 2>&1 || exit 2
               python3 - "$ICI/resultats_immerges_T3.json" resultats_immerges_T3.json <<'P' || code=1
import json, sys
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
ok = [x for x in a if "source" not in x] == b; print(("IDENTIQUE" if ok else "DIFFÉRENT") + "  resultats_immerges_T3.json (24 cas ; cas long hors partie)")
json.dump(a, open(sys.argv[2], "w"), indent=1); sys.exit(0 if ok else 1)
P
               ;;
  nilpotence)  python3 nilpotence.py > journal_nilpotence.txt 2>&1 || exit 2; cj resultats_nilpotence.json ;;
  certificats) python3 certificats.py > journal_certificats.txt 2>&1 || exit 2
               python3 -c "import gzip,json,sys; a=json.load(gzip.open('$ICI/certificats_quadratiques.json.gz','rt')); b=json.load(gzip.open('certificats_quadratiques.json.gz','rt')); ok=a==b; print(('IDENTIQUE' if ok else 'DIFFÉRENT')+'  certificats_quadratiques.json.gz (contenu)'); sys.exit(0 if ok else 1)" || code=1 ;;
  verificateur) python3 verifier_certificats.py > sortie_verifier_certificats.txt || code=1; ct sortie_verifier_certificats.txt ;;
  mecanisme)   python3 mecanisme_quadratique.py > /dev/null || exit 2; cj resultats_mecanisme_quadratique.json ;;
  bijection)   python3 bijection_murs.py > /dev/null || exit 2; cj resultats_bijection_murs.json ;;
  transition)  python3 transition_k7_k8.py > /dev/null || exit 2; cj resultats_transition_k7_k8.json ;;
  jouet)       POINTS_JOUET="1,1,2" SORTIE_JOUET=resultats_jouet_1_1_2.json python3 jouet_theoreme_R.py > /dev/null || exit 2; cj resultats_jouet_1_1_2.json ;;
  jouet_N4)    POINTS_JOUET="1,1,1,2;1,1,2,2" DELAI_JOUET=7200 SORTIE_JOUET=resultats_jouet_N4.json python3 jouet_theoreme_R.py || code=1 ;;
  tests)       python3 test_automatiques.py > sortie_tests.txt; t=$?; tail -1 sortie_tests.txt; [ $t -eq 0 ] || code=1 ;;
  *) echo "partie inconnue : $p"; exit 3 ;;
esac; done
echo "Dossier temporaire conservé : $T"; echo "Code de sortie : $code"; exit $code
