# Round close: the graph merge

You bring the results of round R<n> of the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`) into the knowledge
graph. Read `rules/COMMON.md` and `knowledge/graph/README.md`. Cores <a-b>. The last merge was commit
<last merge commit>.

Input: every review that changed since then, addenda included:
`git diff --name-only <last merge commit> -- 'swarm/*/REVIEW.md'`.

For each review, from its sections Verdicts, Relation to the graph and Open questions:
- a new result becomes a new fact, or new evidence on an existing fact. Use the review's proposed text, changed only
  to fit the graph's form; quote the verdict (file and number);
- a result that settles an open fact changes that fact's status;
- a result that contradicts a fact: change nothing, list it for the orchestrator;
- the review's open questions become open facts, where they are precise.

Then tidy what you touched: merge duplicates, mark restatements with `supersedes`, fix `depends_on` links. Run
`swarm/sw facts check` until it passes.

Do not commit. End with a table: fact -> new / evidence added / status changed / opened / contradiction, with the
reason.
