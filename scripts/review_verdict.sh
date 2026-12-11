#!/usr/bin/env bash
# Print PASS or FAIL for a research review report (fail closed).
# PASS only when the last OVERALL line is "OVERALL: PASS" and no check reports
# CANNOT_AUDIT or ITEM_INCOMPLETE. A missing report or OVERALL line is FAIL.
report="${1:-/tmp/research-review-report.txt}"
if [ ! -f "$report" ]; then echo FAIL; exit 0; fi
last="$(grep '^OVERALL:' "$report" | tail -n 1 | tr -d '\r' | sed 's/[[:space:]]*$//')"
if [ "$last" = "OVERALL: PASS" ] && ! grep -qE 'CANNOT_AUDIT|ITEM_INCOMPLETE' "$report"; then
  echo PASS
else
  echo FAIL
fi
