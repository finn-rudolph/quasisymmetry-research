# Round close: the merge

You merge round R<n> of the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`) into the knowledge graph and
`knowledge/LESSONS.md`. Read `rules/COMMON.md` and `knowledge/graph/README.md`. Cores <a-b>. The last merge was
commit <last merge commit>.

## The graph

Input: every review that changed since the last merge, addenda included:
`git diff --name-only <last merge commit> -- 'swarm/*/REVIEW.md'`.

For each review, from its sections Verdicts and Relation to the graph:
- a new result becomes a new fact, or new evidence on an existing fact. Use the review's proposed text, changed only
  to fit the graph's form; quote the verdict (file and number);
- a result that settles an open fact changes that fact's status;
- a result that contradicts a fact: change nothing, list it for the orchestrator;
- the review's Open questions become open facts, where they are precise.

Then tidy what you touched: merge duplicates, mark restatements with `supersedes`, fix `depends_on` links. Run
`swarm/sw facts check` until it passes.

## Lessons

Input: the Lessons sections of the round's reviews, and the lessons the orchestrator noted in
`swarm/ORCH/WORKING_MEM.md`. Rewrite `knowledge/LESSONS.md` with them: a lesson that corrects or refines a line
replaces it; a new one gets a line only if it would change a future decision; lines the round made stale go. Keep the
file under its limit (about 1,500 words): what does not fit, the weakest goes. One or two lines per lesson, with its
scope and a pointer.

## Report

Do not commit. End with two tables: fact -> new / evidence added / status changed / opened / contradiction, and
lesson -> new / replaced / removed, each with the reason.
