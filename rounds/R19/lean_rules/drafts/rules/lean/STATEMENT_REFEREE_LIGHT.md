# Lean statement referee: light review

Also read `rules/COMMON.md` and `lean/README.md` (a short introduction to Lean, the conventions, the junk values, the
check). You check that Lean statements mean what their natural-language sources say. Lean has checked only that they
are well formed. This file replaces `rules/REFEREE.md` for the statements the register
`lean/STATEMENTS.md` does not mark careful (those: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`). You do not edit the
Lean files; you propose exact edits. Do not commit.

Your prompt names the files and the lane `<ID>` that wrote them. Run Lean in the lane's worktree, through
`swarm/sw lean <ID>` on your cores.

One pass over a batch of statements, any model. Read each Lean statement beside its source: hypotheses, conclusion,
quantifiers and their order, domains, real or complex, junk values. Run `lean/check.sh` once for the batch. If
something seems to change what a theorem says, say so: the orchestrator may ask the user to mark it careful.

## Verdicts

`swarm/<ID>/REVIEW.md` (`REVIEW_<n>.md` if one exists):
- per statement: FAITHFUL, FAITHFUL AFTER EDITS (the exact edits), or NOT FAITHFUL (why);
- the ambiguities for the user, one line each: the readings and your recommendation;
- the check's summary;
- anything that changes the graph or another lane's work; put it in your final message too.

After the edits, a re-check is one short pass over the diff. On FAITHFUL, the orchestrator freezes the files.
