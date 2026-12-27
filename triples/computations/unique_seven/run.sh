#!/bin/bash
# Runs the parts that are not done yet, on all cores. Stop with Ctrl-C at any time and start again later: only the parts in progress are lost.
# usage: ./run.sh [cores]        ./run.sh status
cd "$(dirname "$0")" || exit 1
M=${M:-7}
PARTS=${PARTS:-200}
mkdir -p parts
if [ "$1" = status ]; then echo "$(ls parts/*.done 2>/dev/null | wc -l) parts done out of $PARTS"; exit; fi
CORES=${1:-$(getconf _NPROCESSORS_ONLN)}
CXX=${CXX:-c++}
$CXX -O3 -march=native -std=c++17 list.cpp -o list 2>/dev/null || $CXX -O3 -std=c++17 list.cpp -o list || exit 1
one() {
  k=$1
  [ -f parts/$k.done ] && exit 0
  if ./list $M parts/$k.txt $k $PARTS 2> parts/$k.log && grep -q '^.*DONE' parts/$k.log; then mv parts/$k.log parts/$k.done; echo "part $k done"; else echo "part $k FAILED, see parts/$k.log"; fi
}
export -f one
export PARTS M
seq 0 $((PARTS-1)) | xargs -P "$CORES" -I{} bash -c 'one {}'
./run.sh status
