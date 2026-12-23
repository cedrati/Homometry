#!/usr/bin/env bash
set -Eeuo pipefail
HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"
CXX="${CXX:-g++}"
"$CXX" -O3 -std=c++17 explore_C0_n0.cpp -o explore_C0_n0
./explore_C0_n0 3 5
./explore_C0_n0 5 19
./explore_C0_n0 7 6
