#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then echo "usage: report.sh LOG_FILE" >&2; exit 2; fi
input="$1"
if [[ ! -f "$input" ]]; then echo "input file not found: $input" >&2; exit 1; fi
if grep -i 'ERROR' "$input" | sort > errors.txt; then
  :
else
  status=$?
  if [[ $status -ne 1 ]]; then exit "$status"; fi
fi
count=$(wc -l < errors.txt)
printf 'Wrote %s error line(s) to errors.txt\n' "$count"
