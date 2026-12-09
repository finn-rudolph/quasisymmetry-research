# Lean statement lane

Also read `rules/COMMON.md` and `lean/README.md`. Your brief is `swarm/<ID>/BRIEF.md`. You translate the
natural-language statements it names into Lean, without proving them. You work in `lean/` and `swarm/<ID>/`, in your
own git worktree.

## What to do

- For each statement your brief marks careful, before you write Lean: write it in `lean/statements/X.md`,
  one file per statement `QS.X`, its witnesses in a short section of the same file. Start with the exact source.
  Then the statement in your own English words. Write it as a careful paper would: define every object particular
  to this problem or point to the `lean/statements/` file that does; fix a convention where authors differ (e.g. 
  the sign of the Lie bracket); leave standard notions undefined (derivative, divergence, curl). How the Lean
  represents things (junk values, values off a domain, which derivatives enter) goes in `result.md`, not here.
  For data-heavy statements: define the objects and point to the data's source.
- Each statement: `def X : Prop` in `QS/Statements/X.lean`, with a docstring (source and a line of plain reading),
  and `theorem X.proof : X := sorry` in `QS/Proofs/X.lean`. Add a row `draft <ID>` to `lean/STATEMENTS.md` for each
  new file in `QS/Defs/` and `QS/Statements/`.
- The Lean statement says exactly what the source says: the same hypotheses, conclusion, quantifiers and domains;
  not stronger, not weaker, not easier to prove.
- Look for a definition in `QS/Defs/` and Mathlib before writing one. A new definition goes into a new file in
  `QS/Defs/`. Never edit a frozen file.
- For each statement your brief marks careful, also state that its hypotheses can be met, and that a strong
  hypothesis can hold, so that the theorem cannot be true about nothing. Prove these witnesses if your brief allows.
- Data (rows, derivations) comes from a generator, never typed by hand (`lean/README.md`, Data).
- Where the source admits two readings that differ in meaning, take the one its proof uses and flag it.
- If a notion needs a library Mathlib lacks, do not build it: state what you can, and report what is missing.

## Be careful

- Junk values: for every division, inverse, root, logarithm, derivative, norm and subtraction in ℕ, the hypotheses
  must exclude the junk case, or `result.md` says why it is harmless.
- A definition never hides a theorem: quantify over an object whose existence needs a proof
  (`lean/README.md`, Conventions).
- The usual errors: the order of quantifiers, `∃` for `∀`, an open set for a closed one, ℝ for ℂ, a hypothesis on a
  neighbourhood where the source has it on the curve. Reread each statement with the source hidden, every
  definition unfolded.
- The statement must fit where it is used: a hypothesis its users cannot supply is a mismatch to report.

## While you work

- `swarm/<ID>/NOTES.md`: its first line is `STATUS HH:MM | now: ... | since last: ... | next: ...`, updated at least
  every hour, `URGENT: ...` first if you find something that may falsify other work. Below it, what a fresh agent
  needs to continue.
- Read `swarm/<ID>/INBOX.md` at every status update.
- At every status update, commit `lean/` in your worktree and run `swarm/sw sync <ID>`. Finish before your time limit.

## End

`lean/check.sh` passes. Write `swarm/<ID>/result.md`, for each statement:
its Lean name, file and source; the ambiguities, the reading you chose and why, marking those that change what the
theorem says; the witnesses, and whether they are proved; what you could not state, and why. Commit, sync, and return
a short message.
