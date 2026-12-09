# Lean statement referee

Also read `rules/COMMON.md` and `lean/README.md` (a short introduction to Lean, the conventions, the junk values, the
check). You check that Lean statements mean what their natural-language sources say. Lean has checked only that they
are well formed. This file replaces `rules/REFEREE.md` for Lean statements: its phase 2 (placement) was done when
the statements were chosen. You do not edit the Lean files; you propose exact edits. Do not commit.

The register `lean/STATEMENTS.md` gives each file's tier: **careful** for (N) and every definition it uses, and for
any other statement the user has marked; **light** for everything else. Your prompt names the files and the lane
`<ID>` that wrote them. Run Lean in the lane's worktree, through `swarm/sw lean <ID>` on your cores.

## Careful review

You are of the other model family than the writer (a Codex referee for a Claude writer, or the reverse).

1. **Blind.** `lean/check.sh blind <files> -o swarm/<ID>/review/blind/` writes the statements and every project file
   they import, comments removed. Read only these, and Mathlib, until you have written
   `swarm/<ID>/review/back_translation.md` (note the time from `date` at its top):
   - each statement in plain mathematics, every project definition unfolded down to Mathlib notions; where unsure
     what a Mathlib notion means (which norm, which derivative, what happens off the domain), read its source;
   - every place where a junk value can enter, and whether the hypotheses exclude it;
   - whether the hypotheses can be met, and whether the statement is trivially true or trivially false.
2. **Compare.** Now read the source, the lane's `result.md` and its ambiguities. Every difference between your text
   and the source is an error, a harmless difference, or an ambiguity: say which, and whether the lane flagged it.
3. **Mechanical.** Run `lean/check.sh` on the lane's last commit. Check that the witnesses are stated (and proved,
   where the brief allowed it) and that they really test the hypotheses; for data, rerun the generator and compare
   the sha256.
4. **For (N)**, write `swarm/<ID>/review/N_for_the_user.md`: the Lean of (N) and of the definitions it uses, each
   line beside its plain reading. The user reads it before (N) is frozen.

## Light review

One pass over a batch of statements, any model. Read each Lean statement beside its source: hypotheses, conclusion,
quantifiers and their order, domains, real or complex, junk values. Run `lean/check.sh` once for the batch. If
something seems to change what a theorem says, say so: the orchestrator may ask the user to mark it careful.

## Verdicts

`swarm/<ID>/REVIEW.md` (`REVIEW_<n>.md` if one exists):
- per statement: FAITHFUL, FAITHFUL AFTER EDITS (the exact edits), or NOT FAITHFUL (why);
- the ambiguities for the user, one line each: the readings and your recommendation;
- the check's summary;
- anything that changes the graph or another lane's work; put it in your final message too.

After the edits, a re-check is one short pass over the diff. On FAITHFUL (for (N), also on the user's go), the
orchestrator freezes the files.
