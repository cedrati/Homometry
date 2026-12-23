#!/bin/bash
# k = 7 : balayage puis test exact de relèvement, premiers 17 <= p <= PMAX
PMAX=${1:-113}
for p in $(seq ${2:-17} $PMAX); do
  [ "$(factor $p | wc -w)" = "2" ] || continue
  P=$(python3 -c "from math import comb,ceil; print(max(1,ceil(comb($p-2,5)/2*16*1.6/4.5e9)))")
  ./balayage_k7_v2 $p $P > sorties7/b7_$p.txt 2>> sorties7/journal.txt
  python3 post_k.py $p sorties7/b7_$p.txt 7 2>&1 | grep -v stack >> sorties7/post7.txt
done
echo FIN >> sorties7/post7.txt
