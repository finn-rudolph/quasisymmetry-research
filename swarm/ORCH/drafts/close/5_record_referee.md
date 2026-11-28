# Round close: the record's referee

You referee the record of round R<n> of the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`). Read
`rules/COMMON.md` and `rules/REFEREE.md`. Cores <a-b>. The record's drafter and the cleanup agents have finished.

1. Check `rounds/R<n>/RESULTS.md` against its sources: every claim, grade and pointer.
2. Check the grades of the facts the round added or changed against the `REVIEW.md` verdicts they quote. Correct
   them in the graph yourself (`swarm/sw facts check` must pass).

Write `rounds/R<n>/RESULTS_REVIEW.md`: the corrections the record needs (file, line, correct text) and the graph
changes you made. Then render the snapshot: `swarm/sw facts render --out rounds/R<n>/STATUS.md`.

Do not commit.
