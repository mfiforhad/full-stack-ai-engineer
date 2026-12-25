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
# TODO: validate the CSV header, keep the header row, filter status=paid,
# sort the remaining rows by numeric amount, and write report.csv.
