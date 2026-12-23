#!/bin/bash
# post-traitement de tous les fichiers de balayage, dans l'ordre des premiers (attend la fin du balayage de chaque p)
for p in 13 17 19 23 29 31 $(seq 37 317); do
  [ "$(factor $p | wc -w)" = "2" ] || continue
  if [ $p -gt 31 ]; then while ! grep -q "^p=$p :" sorties_balayage/journal.txt; do sleep 20; done; fi
  python3 post_balayage.py $p sorties_balayage/b_$p.txt 2>&1 | grep -v stack >> sortie_post_balayage.txt
done
echo FIN >> sortie_post_balayage.txt
