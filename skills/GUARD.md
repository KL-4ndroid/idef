# GUARD — Rev.006
**Trigger:** Auth, data, security, production or irreversible action
**Skip:** Never skip global safety rules
**Input:** Operation, target, policy, current authorization
**Workflow:** Identify assets and invariants; check least privilege and environment; require scoped authorization for risky writes; verify backup/restore and rollback where relevant; stop on unknowns
**Tools:** Read-only policy and permission checks
**Evidence:** Policy revision, authorization scope, external controls, rollback evidence
**Fallback:** Read-only analysis; request missing approval or evidence
**Exit:** No unauthorized action; critical unknowns block writes
