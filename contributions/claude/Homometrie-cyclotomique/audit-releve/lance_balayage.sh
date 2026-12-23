#!/bin/bash
# balayage k = 6 pour tous les premiers 37 <= p <= 317 (borne affinée du §4 : p <= 324)
for p in $(seq 37 317); do
  if [ "$(factor $p | wc -w)" = "2" ]; then
    P=1; [ $p -gt 200 ] && P=4
    ./balayage_k6 $p $P > sorties_balayage/b_$p.txt 2>> sorties_balayage/journal.txt
  fi
done
echo FIN >> sorties_balayage/journal.txt
