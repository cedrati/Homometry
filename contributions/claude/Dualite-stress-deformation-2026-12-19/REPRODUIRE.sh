#!/usr/bin/env bash
# Reproduction non destructive : copie du dossier dans un répertoire temporaire, recalcul, comparaison aux références.
# Codes : 0 = tout identique ; 1 = au moins une sortie différente ; 2 = un script a échoué ; 3 = dossier incomplet / empreintes invalides.
# Option : PARTIES="empreintes dualite complements f1 sporadiques contre lissite controle verif bilan" (défaut : toutes ; ≈ 45 min).
set -u
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PARTIES="${PARTIES:-empreintes dualite complements f1 sporadiques contre lissite controle verif bilan}"
for f in dapp_independant.py deps/noyau_theta.py deps/z7b_6_112.txt fibres_ambigues_k7_D26_45.json resultats_109.json comparer_json.py EMPREINTES_SHA256.txt; do
  [ -f "$ICI/$f" ] || { echo "MANQUANT : $f"; exit 3; }; done
T="$(mktemp -d)"; cp -r "$ICI"/. "$T"/; cd "$T" || exit 3
python3 --version
code=0
lance() { python3 "$@" > "$SORTIE" 2>&1 || { echo "ÉCHEC : $*"; exit 2; }; }
cj() { python3 comparer_json.py "$ICI/$1" "$T/$1" || code=1; }
ct() { diff -q "$ICI/$1" "$T/$1" > /dev/null && echo "IDENTIQUE  $T/$1" || { echo "DIFFÉRENT  $T/$1"; code=1; }; }
for p in $PARTIES; do case "$p" in
  empreintes)  sha256sum -c --quiet EMPREINTES_SHA256.txt && echo "EMPREINTES OK" || { echo "EMPREINTES INVALIDES"; exit 3; } ;;
  dualite)     SORTIE=journal_dualite_109.txt lance dualite.py 109; cj resultats_dualite_109.json
               SORTIE=journal_dualite_z7b_46_60.txt lance dualite.py z7b_46_60; cj resultats_dualite_z7b_46_60.json ;;
  complements) SORTIE=journal_complements_109.txt lance complements.py 109; cj resultats_complements_109.json
               SORTIE=journal_complements_z7b.txt lance complements.py z7b_46_60; cj resultats_complements_z7b_46_60.json ;;
  f1)          SORTIE=journal_f1_chambres.txt lance f1_chambres.py; cj resultats_f1_chambres.json ;;
  sporadiques) SORTIE=sortie_sporadiques_base.txt lance sporadiques_base.py; cj resultats_sporadiques_base.json; ct sortie_sporadiques_base.txt ;;
  contre)      for a in "4 30" "5 26" "6 28" "8 20"; do set -- $a; SORTIE=journal_ce_k$1.txt lance contre_exemples_k.py $1 $2; cj resultats_contre_exemples_k$1_D$2.json; done ;;
  lissite)     for a in "5 40" "6 40" "8 24" "9 22" "10 20"; do set -- $a; SORTIE=journal_lissite_k$1_D$2.txt lance lissite_rapide.py $1 $2; cj resultats_lissite_k$1_D$2.json; done ;;
  controle)    SORTIE=sortie_controle_rapide_vs_lent.txt lance controle_rapide_vs_lent.py; ct sortie_controle_rapide_vs_lent.txt ;;
  verif)       SORTIE=sortie_verif_contre_exemples.txt lance verif_contre_exemples.py; cj resultats_verif_contre_exemples.json; ct sortie_verif_contre_exemples.txt ;;
  bilan)       SORTIE=sortie_bilan_dualite.txt lance bilan_dualite.py; ct sortie_bilan_dualite.txt ;;
  *) echo "partie inconnue : $p"; exit 3 ;;
esac; done
echo "Dossier temporaire conservé : $T"; echo "Code de sortie : $code"; exit $code
