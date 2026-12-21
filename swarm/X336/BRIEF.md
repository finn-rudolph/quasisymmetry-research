# Lean statement lane X336 · Lean witness of 29′

**Rules:** `rules/lean/STATEMENT_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X336/`. This brief allows you to prove the witness.

**Task.** 29′ (`QS.PressureP5Rigidity`, [statement](../../lean-pressure/statements/PressureP5Rigidity.md)) is frozen
and proved, with an English witness only. It replaces 29 (`QS.PressureP6Rigidity`) in X313's shorter ending. The
user's decision (21 Dec): 29′ gets a Lean witness before the old route (23, 25, 26, 29) is retired. Write and prove it:
the statement `QS.PressureP5Rigidity_witness` in `QS/Statements/PressureP5Rigidity_witness.lean`, its proof in
`QS/Proofs/PressureP5Rigidity_witness.lean`, and a register row in `STATEMENTS.md` (state `draft X336`).

**What it must show** (the English witness, section "Witnesses"):
1. All hypotheses of 29′ can hold together: the X87 helix satisfies P6, hence P5, and Π (`QS.Pressure.P6.pi` in
   `QS/Proofs/PressureP6Pi.lean`).
2. Π cannot be dropped: the X164 matched moving P5 example satisfies every other hypothesis and moves, so it is not
   `ConstantOn`. If the English is vague, sharpen it and say so in your result.

**Model:** 29's witness (`QS/Statements/PressureP6Rigidity_witness.lean`, proof in `QS/Proofs/`) has the same two
examples. Its proof takes them from `QS.QuarticExample.helical` and `QS.ClockCurveExclusion_witness.proof`.

**Retirement constraint.** The old 23, 25, 26 and 29 will be retired with their witnesses, and 101 modules deleted
(`rounds/R25/X313_ending/static.py` lists them). The new witness must survive that: it must not import 23, 25, 26 or
29's statement, proof or witness modules (for example `QS.Proofs.ClockCurveExclusion_witness`), nor any of the 101.
Where it needs an example now built inside such a module, move the construction into a neutral module (for example
under `QS/Lib/` or `QS/Proofs/` by the example's name) and let the old witness import it from there. Keep frozen
statements unchanged; a change to one needs the user. Report the import closure of the new witness and check it
against the 101.

**Review.** A careful reviewer checks the witness statement against the English when you end; it is frozen on a
FAITHFUL verdict. Keep it short and readable, in the style of 29's.

**Cluster:** probably not needed. If the local cache lacks a module, write `URGENT: REQ <name>` in your status line
with a row in your worktree's `rounds/R25/JOBS.md`. Use pool, never scratch, and a private copy of
`~/orcd/pool/orch/out/ORCH/int-end/project` (copy, never change it). No local clean build.

**Setup:** Astra xhigh, cores 6-7, memory 4 GB, worktree `~/Code/mhd_wt/X336`, time limit 3 h from the start in
`rounds/R25/LANES.md`. Running beside you: M332 (cleanup of the conic proofs), X334's proof review and X335 (a
research lane). Don't edit their files.
