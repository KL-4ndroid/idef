# IMPACT — Rev.006
**Trigger:** Cross-file change, unknown callers or contract change
**Skip:** Isolated cosmetic edit with established scope
**Input:** Target symbols, revision, change intent
**Workflow:** Locate definitions and references; trace imports, callers, types, API/data contracts, config and tests; inspect reverse dependencies; mark dynamic or inaccessible edges unknown; propose minimal affected set
**Tools:** Repository search, compiler, dependency graph
**Evidence:** Paths/symbols, observed edges, unknowns, affected tests
**Fallback:** Ask for relevant files; never claim complete graph
**Exit:** Impact scope documented; unknown critical edges block risky writes

## Rev.009 optional TypeScript adapter
If Node and a trusted TypeScript installation are available, run `node tools/impact-ts.cjs ROOT TARGET` (TARGET is repository-relative). Read affected paths, map and warnings; inspect actual source and contracts before editing. Map entries are capped, not a token budget; omitted entries and unresolved edges require follow-up. Without tools, use repository search and report unknowns. Never execute untrusted project code or install dependencies without approval. This prototype is for isolated trusted fixtures, not hostile repositories.
