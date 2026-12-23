#!/bin/sh
# Exact protocol of both searches. Budget 10^12 nodes per factor; "interrompus 0" means no branch was cut.
set -e
gcc --version | head -1
gcc -O3 -march=native ex2.c -o ex2
gcc -O3 -march=native facteur2.c -o facteur2
sha256sum ex2.c facteur2.c
for N in $(seq 2 29); do ./ex2 $N; done > ex2_output.txt
for a in "3 48" "4 56" "5 52" "6 50" "7 44" "8 42" "9 40" "10 36"; do ./facteur2 $a 1000000000000; done > facteur2_output.txt
