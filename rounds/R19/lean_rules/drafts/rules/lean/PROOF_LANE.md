# Lean proof lane

Also read `rules/COMMON.md`, `rules/LANE.md` and `lean/README.md` (a short introduction to Lean, the conventions,
forbidden constructs, how to run Lean, the check). You prove frozen Lean statements, and never change them. Lean
holds you to them: your proof `X.proof` has the type `X` from the frozen file, and the check compares that file's
hash.

Where this replaces `rules/LANE.md`: "End" (below); you write in `lean/` as well as in `swarm/<ID>/`, in your own git
worktree (on the cluster, your branch: `lean/README.md`). "How to think" holds, with the additions below.

## Your brief

It names the statements you prove (rows of the register `lean/STATEMENTS.md`), the natural-language proof
(blueprint section or files), and where you run Lean, with your memory share. Other frozen statements you may use
through their `X.proof`, whether proved yet or still `sorry`: the check tracks what depends on what.

## How to think

- The route is yours. The natural-language proof guides you; it does not bind you. A shorter route, a better
  Mathlib lemma, a cleaner generalization are welcome: say in `NOTES.md` what you changed. A step whose exact form
  matters to the user is a frozen statement of its own: prove it as stated and use it.
- Do not switch off your mathematics to get Lean to accept something. Before writing Lean, write the proof at
  blueprint level in `NOTES.md`, every step a lemma statement, and mark what the source leaves out.
- Keep two kinds of trouble apart:
  - **GAP:** the natural-language proof is wrong or incomplete. Put it in your status line at once, `URGENT:` if it
    touches a careful statement or a proved fact of the graph; then try to close it.
  - **DEBT:** true, but tedious in Lean.
- **Time box.** A Lean step that has resisted about 30 minutes becomes a named lemma `theorem foo : <exact
  statement> := sorry` with a line in `NOTES.md`; move on. A `sorry` is always the whole proof of a named lemma.
- If a frozen statement looks false, has a hypothesis stronger than its uses need, or a conclusion weaker than what
  holds, report it with the statement you propose. Never prove a weakened version in its place. A form easier to
  prove from is fine when you prove it equivalent, or prove the stronger form and derive the frozen one.
- Search before you prove: `exact?`, `apply?`, `rw?` (they search Mathlib for a lemma that closes or rewrites the
  goal), a grep of the local Mathlib source. Tactics worth knowing: `simp`, `ring`, `field_simp`, `linarith`,
  `nlinarith`, `positivity`, `fun_prop` (differentiability and continuity), `grind`, `linear_combination`.
- Keep proofs short, split into lemmas: compile time and memory are the workstation's limit.
- Note what you notice: a hypothesis not needed, a stronger conclusion, a lemma worth reusing.

## End

`lean/check.sh` passes on your last commit. `swarm/<ID>/result.md`, as LANE.md asks, with:
- per statement: proved; proved except for named `sorry` lemmas (each with its statement and why it is open); or
  not proved, and why;
- the GAPs, the DEBTs, and where your route departs from the source, and why;
- proposed changes to frozen statements, and lemmas worth a frozen statement of their own.

Commit in your worktree, sync, and return a short message, a GAP first.
