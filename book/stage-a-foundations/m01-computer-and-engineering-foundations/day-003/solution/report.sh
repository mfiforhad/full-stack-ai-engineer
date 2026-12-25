#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then
  echo "usage: report.sh TRANSACTIONS.csv" >&2
  exit 2
fi
input="$1"
if [[ ! -f "$input" ]]; then
  echo "input file not found: $input" >&2
  exit 1
fi
header=$(head -n 1 "$input")
if [[ "$header" != "id,amount,status" ]]; then
  echo "unexpected CSV header; expected id,amount,status" >&2
  exit 1
fi
{
  printf '%s\n' "$header"
  tail -n +2 "$input" | awk -F, '$3 == "paid"' | sort -t, -k2,2n
} > report.csv
count=$(($(wc -l < report.csv) - 1))
printf 'Wrote %s paid row(s) to report.csv\n' "$count"
