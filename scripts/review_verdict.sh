#!/usr/bin/env bash
# Print PASS, FAIL or UNAUDITED for a research review report (fail closed).
# UNAUDITED: no report, no OVERALL line, or any check reporting CANNOT_AUDIT or
#            ITEM_INCOMPLETE. The item was not reviewed; the pass must not
#            count toward the review cap.
# PASS:      the last OVERALL line is exactly "OVERALL: PASS".
# FAIL:      anything else.
report="${1:-/tmp/research-review-report.txt}"
if [ ! -f "$report" ] || ! grep -q '^OVERALL:' "$report" \
   || grep -qE 'CANNOT_AUDIT|ITEM_INCOMPLETE' "$report"; then
  echo UNAUDITED; exit 0
fi
last="$(grep '^OVERALL:' "$report" | tail -n 1 | tr -d '\r' | sed 's/[[:space:]]*$//')"
if [ "$last" = "OVERALL: PASS" ]; then echo PASS; else echo FAIL; fi
