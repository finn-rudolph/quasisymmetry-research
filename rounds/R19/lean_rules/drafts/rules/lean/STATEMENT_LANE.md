# Lean statement lane

Also read `rules/COMMON.md`, `rules/LANE.md` and `lean/README.md`. You translate natural-language statements into Lean
statements, without proving them; a different lane proves them. You write in `lean/` and `swarm/<ID>/`, in your own
git worktree.

## How to think

- Be literal. The Lean statement has exactly the source's hypotheses, conclusion, quantifiers and domains: not
  stronger, not weaker, not easier to prove. A faithful statement that is awkward to prove from is right; a proof
  lane may later prove a convenient equivalent.
- Read how the statement is used: the proof that cites it, and the statements it has to fit with. A hypothesis that
  its users cannot supply is a mismatch to report, not to fix silently.
- Where the source admits two readings that differ in meaning, take the one its proof uses, flag it, and go on.

## Writing

- Search before you define: `QS/Defs/` first, then Mathlib. A notion is defined once. New definitions go into new
  files in `QS/Defs/`; a frozen file is never edited.
- A definition never needs a proof and never hides a theorem: quantify over an object that exists by a theorem
  (`lean/README.md`, Conventions).
- One statement per file: `def X : Prop` in `QS/Statements/X.lean`, closed, with its docstring (source and a line of
  plain reading); and the placeholder `theorem X.proof : X := sorry` in `QS/Proofs/X.lean`.
- Junk values (`lean/README.md`): for every division, inverse, root, logarithm, derivative, norm and subtraction in
  ℕ, the hypotheses exclude the junk case, or your notes say why it is harmless.
- **Witnesses.** For each careful statement, state separately that its hypotheses can be met and, where a hypothesis
  is a strong condition, that it can hold, unless this is evident (then say why). A hypothesis nothing satisfies
  makes a theorem true about nothing; for a non-existence theorem like (N) this is the main risk. Prove the witnesses
  when your brief allows small proofs.
- Data (rows, derivations) comes from a generator, never typed by hand (`lean/README.md`, Data).
- If a notion needs a library Mathlib lacks (places of function fields, Puiseux series, tube coordinates), do not
  build it: state what you can, and say what is missing and how large it looks.

## Checking your work

- Every file builds, and `lean/check.sh` passes, apart from the hashes of your new files, which are not frozen yet.
- Reread each statement as a stranger would: hide the source, unfold every definition, and ask what it says. The
  usual errors: a junk value, the order of quantifiers, `∃` for `∀`, an open set for a closed one, ℝ for ℂ, a
  hypothesis on the whole neighbourhood where the source has it on the curve.

## End

`swarm/<ID>/result.md`, as LANE.md asks, with for each statement:
- its Lean name, file and source;
- **ambiguities:** the readings, the one you chose and why, and who decides: the user if the choice changes what
  the theorem says, you if it does not;
- junk-value notes; the witnesses, and whether they are proved;
- what you could not state, and why;
- proposed register rows for your new files. The tier is the user's call; say where a statement matters beyond
  its use here.

Commit in your worktree, sync, and return a short message.
