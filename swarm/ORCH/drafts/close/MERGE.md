# Round close: the merge

You merge round R<n> of the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`) into the knowledge graph and the
knowledge base. Read `rules/COMMON.md` and `knowledge/graph/README.md`. Cores <a-b>.

## The graph

Input: the round's reviews (`swarm/<ID>/REVIEW.md` of the lanes in `rounds/R<n>/LANES.md`, with their addenda).

For each review, from its sections Verdicts and Relation to the graph:
- a new result becomes a new fact, or new evidence on an existing fact; quote the verdict (file and number) in the
  evidence entry, with its grade and scope;
- a result that settles an open fact changes that fact's status;
- a result that contradicts a fact: change nothing, list it for the orchestrator;
- the review's Open questions become open facts, where they are precise.

Then tidy what you touched: merge duplicates, mark restatements with `supersedes`, fix `depends_on` links. Run
`swarm/sw facts check` until it passes.

## The knowledge base

Input: `rounds/R<n>/KNOWLEDGE.md`, appended to during the round without cleanup. The knowledge base:
`knowledge/INDEX.md` (one line per entry), the topic files `mathematics.md`, `methods.md`, `process.md`, and
`knowledge/attempts.md` (attempts per open statement).

For each entry, decide:
- **merge** into an existing entry: rewrite it as one current statement (no "update" bullets);
- **new** entry, only if none fits, with its line in `INDEX.md`;
- **attempt:** a line in `attempts.md`, under its statement;
- **drop:** a result (those belong in the graph), a one-off, or already known.

Remove what the round made stale: superseded lessons, attempts a result has closed. Each removal gets a row in
`knowledge/review_log.md` (reason, the commit that holds the text). A pitfall that can silently falsify a result is
stated in full in `INDEX.md`.

## Report

Do not commit. End with two tables: fact -> new / evidence added / status changed / opened / contradiction, and
knowledge entry -> merged into / new / attempt / dropped / removed, each with the reason.
