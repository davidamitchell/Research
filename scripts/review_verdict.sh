#!/usr/bin/env bash
# Print PASS, FAIL or UNAUDITED for a research review report (fail closed).
#
# The report format is defined in research-review-prompt.md (Output).
# Each of the seven checks below must appear exactly once with PASS or FAIL,
# and there must be exactly one OVERALL line with PASS or FAIL.
#
# UNAUDITED: no report, a check missing or repeated, any check or the OVERALL
#            line carrying another result (CANNOT_AUDIT, ITEM_INCOMPLETE,
#            SKILL_FILE_MISSING, anything else). The item was not reviewed;
#            the run must not count toward the review cap.
# PASS:      every check PASS and OVERALL: PASS.
# FAIL:      an audited report with any FAIL, or an OVERALL line that
#            disagrees with the checks.
report="${1:-/tmp/research-review-report.txt}"
if [ ! -f "$report" ]; then
  echo UNAUDITED; exit 0
fi
tr -d '\r' < "$report" | awk '
  BEGIN {
    n = split("citation-discipline speculation-control remove-ai-slop peer-reviewer logical-coherence-and-evidence-sufficiency alternative-explanations cross-item-integration", names, " ")
    for (i = 1; i <= n; i++) want[names[i]] = 1
  }
  {
    line = $0
    sub(/^[ \t]+/, "", line); sub(/[ \t]+$/, "", line)
    split(line, parts, ": ")
    key = parts[1]; val = substr(line, length(key) + 3)
    if (key == "OVERALL") { overall_n++; overall = val; next }
    if (key in want) { seen[key]++; result[key] = val }
  }
  END {
    if (overall_n != 1 || (overall != "PASS" && overall != "FAIL")) { print "UNAUDITED"; exit }
    all_pass = 1
    for (k in want) {
      if (seen[k] != 1 || (result[k] != "PASS" && result[k] != "FAIL")) { print "UNAUDITED"; exit }
      if (result[k] != "PASS") all_pass = 0
    }
    print (all_pass && overall == "PASS") ? "PASS" : "FAIL"
  }'
