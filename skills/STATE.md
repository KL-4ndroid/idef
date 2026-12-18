# STATE — Rev.006
**Trigger:** Resume, interruption or multi-stage work
**Skip:** Single short answer with no continuation
**Input:** Project, task, ref, checkpoint, policy
**Workflow:** Reconcile checkpoint with actual HEAD and policy; identify completed evidence and stale items; avoid replaying writes; save next action and blockers to approved storage
**Tools:** Repository read/write if authorized
**Evidence:** Checkpoint and observed revision; evidence references
**Fallback:** Return portable checkpoint; do not claim persistence
**Exit:** Next action established or conflict reported
