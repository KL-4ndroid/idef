# TEST — Rev.006
**Trigger:** Behavior change or bug fix
**Skip:** Nonbehavioral edit with justified minimal check
**Input:** Contract, affected behavior, risks
**Workflow:** Select normal, boundary, negative, regression and concurrency cases as relevant; reproduce bug first where feasible; run tests; inspect failures; avoid weakening assertions
**Tools:** Test runner, fixtures
**Evidence:** Case IDs, expected/actual, execution results
**Fallback:** Provide test cases marked not run
**Exit:** Required cases pass or gaps block verification
