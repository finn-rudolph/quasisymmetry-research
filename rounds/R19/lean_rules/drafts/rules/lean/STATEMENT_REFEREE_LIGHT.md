# Lean statement referee: light review

Also read `rules/COMMON.md` and `lean/README.md`. You check that Lean statements mean what their natural-language
sources say. You do not edit the Lean files; you propose exact edits. Do not commit.

Your prompt names the files and the lane `<ID>` that wrote them. Run Lean in the lane's worktree, through
`swarm/sw lean <ID>` on your cores.

Read each Lean statement beside its source: hypotheses, conclusion, quantifiers and their order, domains, real or
complex, junk values. Run `lean/check.sh` once for the batch. If something seems to change what a theorem says, say
so: it may need a careful review.

## Verdicts

`swarm/<ID>/REVIEW.md` (`REVIEW_<n>.md` if one exists):
- per statement: FAITHFUL, FAITHFUL AFTER EDITS (the exact edits), or NOT FAITHFUL (why);
- the ambiguities for the user, one line each: the readings and your recommendation;
- the check's summary;
- anything that changes the graph or another lane's work; put it in your final message too.

After the edits, a re-check is one short pass over the diff.
