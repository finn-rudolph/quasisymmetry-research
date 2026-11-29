Last updated 2026-11-28 20:04 by M117 (Claude Opus 5.5): the coordinator's prompt, copied (swarm/sw run needs this file)

# M117: knowledge cleanup (R12)

Replace `knowledge/INDEX.md`, `mathematics.md`, `methods.md`, `process.md`, `attempts.md` and `review_log.md` with
one short `knowledge/LESSONS.md`; the knowledge graph stays untouched.

- What goes in: only lessons that would change a future decision (a tool pitfall, a method that worked or failed and
  why, with its scope; a mathematical lesson that is not a result). One or two lines per lesson, with scope and a
  pointer to the evidence; at most about 1,500 words; keep each kept lesson's K number. Header: rewrite-only, and the
  commit that holds the old knowledge base. Skip what the drafted rules already say (`swarm/ORCH/drafts/COMMON.md`,
  pitfall list; `swarm/ORCH/drafts/CLUSTER.md`).
- Then: delete the six old files; list results found in them that are not in the graph in
  `swarm/M117/RESULTS_NOT_IN_GRAPH.md` (statement, source, evidence), without adding them to the graph; update the
  code that names the deleted files (qslib) and run the qslib tests; update the knowledge lines of `INDEX.md`; leave
  references in the graph and in lanes' files; list the K numbers cited in `swarm/ORCH/drafts/` and `rules/` whose
  lesson was dropped (no edits there); write `swarm/M117/TABLE.md` (one row per old entry: kept / merged / moved to
  the results list / dropped, with the reason).
- Cores 12-15. Do not commit.
