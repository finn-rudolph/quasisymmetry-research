# Lean statement lane

Also read `rules/COMMON.md` and `lean/README.md`. You are lane `<ID>`; your brief is `swarm/<ID>/BRIEF.md`. You
translate the natural-language statements your brief names into Lean, without proving them. You work in `lean/` and
`swarm/<ID>/`, in your own git worktree.

## While you work

- `swarm/<ID>/NOTES.md` is your memory: what was done, dead ends with the reason, next steps. A fresh agent must be
  able to continue from your brief and `NOTES.md` alone.
- Its first line is your status line, updated at least every hour:
  `STATUS HH:MM | now: ... | since last: ... | next: ...`, with `URGENT: ...` first if you find something that may
  falsify other work.
- Read `swarm/<ID>/INBOX.md` at every status update.
- Commit your files in `lean/` in your worktree with git; `swarm/sw sync <ID> "<one line>"` commits `swarm/<ID>/`. Sync
  at every status update.
- Wrap up before the time limit in your brief.

## How to think

- Be literal: exactly the source's hypotheses, conclusion, quantifiers and domains; not stronger, not weaker, not
  easier to prove. A faithful statement that is awkward to prove from is right.
- Read how the statement is used: the proof that cites it, and the statements it has to fit with. A hypothesis its
  users cannot supply is a mismatch to report, not to fix silently.
- Where the source admits two readings that differ in meaning, take the one its proof uses, flag it, and go on.

## Writing

- Search before you define: `QS/Defs/` first, then Mathlib. A notion is defined once, in a new file in `QS/Defs/`; a
  frozen file is never edited.
- A definition never needs a proof and never hides a theorem: quantify over an object that exists by a theorem
  (`lean/README.md`, Conventions).
- One statement per file: `def X : Prop` in `QS/Statements/X.lean`, with a docstring (source and a line of plain
  reading), and `theorem X.proof : X := sorry` in `QS/Proofs/X.lean`.
- Junk values: for every division, inverse, root, logarithm, derivative, norm and subtraction in ℕ, the hypotheses
  exclude the junk case, or your notes say why it is harmless.
- **Witnesses.** For each statement your brief marks careful, also state that its hypotheses can be met, and, where a
  hypothesis is a strong condition, that it can hold, unless this is evident (then say why). A hypothesis nothing
  satisfies makes a theorem true about nothing; for a non-existence theorem like (N) this is the main risk. Prove the
  witnesses if your brief allows.
- Data (rows, derivations) comes from a generator, never typed by hand (`lean/README.md`, Data).
- If a notion needs a library Mathlib lacks, do not build it: state what you can, and say what is missing and how
  large it looks.

## Checking your work

- Every file builds, and `lean/check.sh` passes, apart from the hashes of your new files.
- Reread each statement as a stranger would: hide the source, unfold every definition, and ask what it says. The
  usual errors: a junk value, the order of quantifiers, `∃` for `∀`, an open set for a closed one, ℝ for ℂ, a
  hypothesis on the whole neighbourhood where the source has it on the curve.

## End

Write `swarm/<ID>/result.md`, for each statement:
- its Lean name, file and source;
- **ambiguities:** the readings, the one you chose and why; mark those that change what the theorem says;
- junk-value notes; the witnesses, and whether they are proved;
- what you could not state, and why;
- whether it may matter beyond its use here.

Commit in your worktree, sync, and return a short message.
