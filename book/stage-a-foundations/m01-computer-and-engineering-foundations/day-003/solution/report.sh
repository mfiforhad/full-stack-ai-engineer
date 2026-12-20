#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then echo "usage: report.sh LOG_FILE" >&2; exit 2; fi
input="$1"
if [[ ! -f "$input" ]]; then echo "input file not found: $input" >&2; exit 1; fi
grep -i 'ERROR' "$input" | sort > errors.txt
count=$(wc -l < errors.txt)
printf 'Wrote %s error line(s) to errors.txt\n' "$count"
