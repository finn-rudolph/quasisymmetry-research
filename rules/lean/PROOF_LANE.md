# Lean proof lane

Also read `rules/COMMON.md` and `lean/README.md`. Your brief is `swarm/<ID>/BRIEF.md`. You prove the frozen Lean
statements it names. You may use other frozen statements through their `X.proof`, proved or still `sorry`. You work
in `lean/` and `swarm/<ID>/`, in your own git worktree.

## What to do

- The natural-language proof guides you; it does not bind you. Take a shorter or better route if you see one, and
  say so. Where a step is a frozen statement of its own, use it as stated.
- If the natural-language proof is wrong or incomplete (a GAP), put it in your status line at once, `URGENT:` if it
  touches a careful statement or a proved fact of the graph, then try to close it.
- If a frozen statement looks false, or its hypotheses stronger or its conclusion weaker than needed, report it with
  the statement you propose.
- A step that has resisted about 1h becomes a named lemma `theorem foo : <exact statement> := sorry`; move on.
  When the rest is done, return to your named lemmas and work on them until about 20 minutes before your time
  limit. End early only if every remaining lemma clearly needs more than the time left, and say why in `result.md`.

## Be careful

- Never change a frozen statement, and never prove a weaker version in its place. Proving an equivalent or stronger
  form and deriving the frozen one is fine.
- Never write `sorry` inside a proof. A missing step becomes a named lemma with an exact statement, whose whole
  proof is `sorry`.
- Nothing from the forbidden list of `lean/README.md`.
- Split long proofs into lemmas: memory and compile time are limited.

## While you work

- `swarm/<ID>/NOTES.md`: its first line is `STATUS HH:MM | now: ... | since last: ... | next: ...`, updated at least
  every hour. Below it, what a fresh agent needs to continue.
- Read `swarm/<ID>/INBOX.md` at every status update.
- At every status update, commit `lean/` in your worktree and run `swarm/sw sync <ID>`. Finish before your time limit.

## End

`lean/check.sh` passes on your last commit. Write `swarm/<ID>/result.md`: per statement, proved, proved except for
named `sorry` lemmas (each with why it is open), or not proved and why; the GAPs; where your route departs from the
source; proposed changes to frozen statements; what you noticed (a hypothesis not needed, a stronger conclusion, a
lemma worth reusing). Commit, sync, and return a short message, a GAP first.
