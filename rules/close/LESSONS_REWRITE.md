# Round close: the lessons

You rewrite `knowledge/LESSONS.md` after round R<n> of the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`). Read
`rules/COMMON.md` and `knowledge/LESSONS.md`. Cores <a-b>. The last merge was commit <last merge commit>.

Input: the Lessons sections of every review that changed since then
(`git diff --name-only <last merge commit> -- 'swarm/*/REVIEW.md'`), and the lessons the orchestrator noted in
`swarm/ORCH/WORKING_MEM.md`.

Rewrite the file; do not append:
- a lesson that corrects or refines a line replaces it;
- a new lesson gets a line only if it would change a future decision, with the next free K number;
- lines the round made stale go;
- one or two lines per lesson, with its scope and a pointer to the evidence;
- at most about 1,500 words: what does not fit, the weakest goes.

Lessons only: results belong in the knowledge graph, and pitfalls already in `rules/COMMON.md` stay out.

Do not commit. End with a table: lesson -> new / replaced / removed, with the reason.
