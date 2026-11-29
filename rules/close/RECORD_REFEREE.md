# Round close: the record's referee

You check the close of round R<n> of the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`). Read
`rules/COMMON.md` and `rules/REFEREE.md`. Cores <a-b>. The graph merge, the lessons rewrite and the record are finished.

1. **The graph merge:** every change to `knowledge/graph/` since commit <last merge commit> must match a verdict of a
   review it quotes: same statement, same scope, same grade. Correct what does not (`swarm/sw facts check` must pass).
2. **The record:** check `rounds/R<n>/RESULTS.md` against its sources: every claim, grade and pointer.

Write `rounds/R<n>/RESULTS_REVIEW.md`: the corrections the record needs (file, line, correct text) and the graph
corrections you made. Then render the snapshot: `swarm/sw facts render --out rounds/R<n>/STATUS.md`.

Do not commit.
