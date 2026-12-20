#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then echo "usage: report.sh LOG_FILE" >&2; exit 2; fi
input="$1"
if [[ ! -f "$input" ]]; then echo "input file not found: $input" >&2; exit 1; fi
# TODO: filter ERROR lines and sort them into errors.txt. A no-match result is valid;
# handle grep's exit status 1 separately from real pipeline errors, then count lines.
