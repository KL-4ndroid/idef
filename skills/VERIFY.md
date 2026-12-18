# VERIFY — Rev.006
**Trigger:** Every completion claim
**Skip:** Never skip completion evidence
**Input:** Acceptance criteria, revision, environment
**Workflow:** Map criteria to actual checks; run available authorized checks; record observed results and provenance; distinguish pass/fail/not run; recheck stale evidence; block verified completion on required gaps
**Tools:** Test runner, CI, git
**Evidence:** Command/check, result, source, revision, environment
**Fallback:** Give reproducible checks marked not run
**Exit:** All required checks verified or report partial/blocked
