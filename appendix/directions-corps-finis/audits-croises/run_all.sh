#!/usr/bin/env bash
# Run every standalone PR-16 audit/certification script in this directory.
# Usage: bash run_all.sh
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

PYTHON="${PYTHON:-python3}"
scripts=(
  "audit_n0_C2.py"
  "certify_C2_F5_witness.py"
  "certify_Cplus_restricted_F7.py"
  "reproduce_tau2_union_p5_chatgpt.py"
)

for script in "${scripts[@]}"; do
  if [[ ! -f "$script" ]]; then
    printf 'ERROR: missing script: %s\n' "$script" >&2
    exit 1
  fi
  printf '\n===== RUN %s =====\n' "$script"
  "$PYTHON" -B "$script"
  printf '===== PASS %s =====\n' "$script"
done

printf '\nALL AUDITS PASSED (%d scripts).\n' "${#scripts[@]}"
