#!/bin/sh
# REPRODUIRE_v5.sh — correctif de REPRODUIRE_v4.sh (v2, v3, v4 conservés tels quels, avec leurs traces).
# Exécutable depuis SON emplacement : contributions/claude/Verrouillage-2-2026-12-19/REPRODUIRE_v5.sh
# Changements par rapport à v4 :
#   (1) la partie B travaille TOUJOURS sur une COPIE TEMPORAIRE de la PR #31 (mktemp -d) : aucun fichier du dossier
#       DOSSIER_PR31 fourni n'est créé, modifié ni écrasé (v4 copiait REPRODUIRE_v2.sh dans ce dossier) ;
#   (2) code de sortie non nul si une comparaison échoue : 1 = échec partie A, 2 = échec partie B, 3 = les deux ;
#   (3) commentaires et dossier de sortie à jour (reproduction_v5/), comparaisons d'empreintes après tri (comme v4).
# Usage : PY=/chemin/python ./REPRODUIRE_v5.sh                         (défaut PY=python3)
#         DOSSIER_PR31=/chemin/Verrouillage-2026-12-19 ./REPRODUIRE_v5.sh   (sinon : extraction git de la PR #31)
#         PARTIES="A" ./REPRODUIRE_v5.sh                                (test rapide de la partie A seule ; défaut "A B")
# Partie A (PR #33) : les 3 certificats (murs_temoins, capelli_certificat, rang_jacobien_exact) sont exécutés dans
#   reproduction_v5/A/ ; sorties comparées (diff) et empreintes comparées (après tri) au manifeste
#   EMPREINTES_SHA256_VERROUILLAGE2.txt, qui n'est jamais modifié.
# Partie B (PR #31) : copie temporaire de la PR #31, exécution de REPRODUIRE_v2.sh dans cette copie (qui conserve le
#   manifeste de référence et écrit EMPREINTES_RECALCULEES.txt) ; résultats rapatriés dans reproduction_v5/.
set -e
ICI="$(cd "$(dirname "$0")" && pwd)"
cd "$ICI"
PY="${PY:-python3}"; PARTIES="${PARTIES:-A B}"
OUT="$ICI/reproduction_v5"; mkdir -p "$OUT"
$PY -c "import sys, sympy, mpmath, cypari2; from importlib.metadata import version; p = cypari2.Pari(); print('Python', sys.version.split()[0]); print('sympy', sympy.__version__); print('mpmath', mpmath.__version__); print('cypari2', version('cypari2')); print('PARI', p.version())" > "$OUT/VERSIONS_ENVIRONNEMENT.txt"
echA=0; echB=0; resA="non exécutée"; resB="non exécutée"
case " $PARTIES " in *" A "*)
  mkdir -p "$OUT/A"
  for s in murs_temoins capelli_certificat rang_jacobien_exact; do
    ( cd "$OUT/A" && $PY "$ICI/$s.py" > "journal_$s.txt" )
  done
  : > "$OUT/A/COMPARAISON_A.txt"
  for f in sortie_murs_temoins.txt sortie_capelli_certificat.txt sortie_rang_jacobien_exact.txt; do
    if diff "$ICI/$f" "$OUT/A/$f" > "$OUT/A/diff_$f"; then echo "IDENTIQUE  $f" >> "$OUT/A/COMPARAISON_A.txt"
    else echo "DIFFÉRENT  $f (voir diff_$f)" >> "$OUT/A/COMPARAISON_A.txt"; echA=1; fi
  done
  ( cd "$OUT/A" && sha256sum sortie_murs_temoins.txt sortie_capelli_certificat.txt sortie_rang_jacobien_exact.txt ) | sort > "$OUT/A/EMPREINTES_A_RECALCULEES.txt"
  grep -E "sortie_(murs_temoins|capelli_certificat|rang_jacobien_exact)\.txt" "$ICI/EMPREINTES_SHA256_VERROUILLAGE2.txt" | sort > "$OUT/A/EMPREINTES_A_REFERENCE.txt"
  if diff "$OUT/A/EMPREINTES_A_REFERENCE.txt" "$OUT/A/EMPREINTES_A_RECALCULEES.txt" > "$OUT/A/DIFF_EMPREINTES_A.txt"; then
    echo "EMPREINTES A IDENTIQUES" >> "$OUT/A/COMPARAISON_A.txt"; else echo "EMPREINTES A DIFFÉRENTES" >> "$OUT/A/COMPARAISON_A.txt"; echA=1; fi
  cat "$OUT/A/COMPARAISON_A.txt"
  resA=$( [ $echA = 0 ] && echo OK || echo ÉCHEC ) ;;
esac
case " $PARTIES " in *" B "*)
  TMP="$(mktemp -d)"
  if [ -z "$DOSSIER_PR31" ]; then
    RACINE="$(git -C "$ICI" rev-parse --show-toplevel)"
    git -C "$RACINE" fetch -q origin claude/verrouillage-2026-12-19
    git -C "$RACINE" archive FETCH_HEAD contributions/claude/Verrouillage-2026-12-19 | tar -x -C "$TMP"
    echo "partie B : PR #31 extraite du commit $(git -C "$RACINE" rev-parse FETCH_HEAD) dans une copie temporaire" > "$OUT/ORIGINE_B.txt"
    COPIE="$TMP/contributions/claude/Verrouillage-2026-12-19"
  else
    cp -r "$DOSSIER_PR31" "$TMP/pr31"            # copie : le dossier fourni n'est jamais modifié
    echo "partie B : copie temporaire de $DOSSIER_PR31 (dossier source non modifié)" > "$OUT/ORIGINE_B.txt"
    COPIE="$TMP/pr31"
  fi
  cp "$ICI/REPRODUIRE_v2.sh" "$COPIE/REPRODUIRE_v2.sh"   # uniquement dans la COPIE temporaire
  PY="$PY" sh "$COPIE/REPRODUIRE_v2.sh" || echB=1
  for f in RESULTAT_COMPARAISON.txt DIFF_EMPREINTES.txt EMPREINTES_RECALCULEES.txt EMPREINTES_REFERENCE.txt VERSIONS_ENVIRONNEMENT.txt; do
    [ -f "$COPIE/$f" ] && cp "$COPIE/$f" "$OUT/B_$f"
  done
  grep -q "EMPREINTES IDENTIQUES" "$OUT/B_RESULTAT_COMPARAISON.txt" 2>/dev/null || echB=1
  resB=$( [ $echB = 0 ] && echo OK || echo ÉCHEC )
  rm -rf "$TMP" ;;                                 # suppression de la seule copie temporaire créée par ce script
esac
echo "BILAN v5 : partie A $resA ; partie B $resB" | tee "$OUT/BILAN.txt"
code=$(( echA + 2*echB )); echo "code de sortie : $code" >> "$OUT/BILAN.txt"
exit $code
