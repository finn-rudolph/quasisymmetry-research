# X91, continuation 1 (the orchestrator, 9 Dec)

The user added a rule to `rules/lean/STATEMENT_LANE.md` (your worktree still has the older copy):

> - For each statement your brief marks careful, before you write Lean: write it in `lean/statements/X.md`,
>   one file per statement `QS.X`, its witnesses in a short section of the same file. Start with the exact source.
>   Then the statement in your own English words. Define every object it uses or point to the `lean/statements/` file
>   that does. For data-heavy statements: define the objects and point to the data's source.

Your statements are reviewed (FAITHFUL, `swarm/X91/REVIEW_1.md`) and merged. This turn only catches up on the
rule. Your first result is now `swarm/X91/result_1.md`.

1. Write `lean/statements/TStar4.md` for `QS.TStar4`, with a short section for its two witnesses
   (`QS.TStar4Proper`, `QS.TStar4RowsOnly`). Write it from the sources your brief names (`statements/N_proof_nodes.md`
   §4-5, `swarm/M163/lane/result.md` Theorem A), not from your Lean: the user reads this file, and the referee
   compares it with the sources. It is data-heavy: define the objects (the 14 constants and the condition on them,
   the Laurent chart ring, the derivation D, the four rows, the ideal J and its radical) and point to the data's
   source (`swarm/M146/attach/rows/`, the generator `lean/gen/tstar4.py`); no polynomials written out. Markdown
   with LaTeX math (`$...$`), as in `statements/N_closed_axis.md`.
2. Then compare it with your Lean statements and their definitions. Report every difference in `result.md`; do not
   edit the Lean.
3. Change nothing outside `lean/statements/` and `swarm/X91/` (not `lean/QS/`, not `lean/STATEMENTS.md`). No Lean
   runs are needed.

Write a new `swarm/X91/result.md`: the file, and the comparison. Commit `lean/statements/` and `swarm/X91/` only
(`git add` these paths), sync, and return a short message.
