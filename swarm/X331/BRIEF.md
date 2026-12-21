# Lean proof lane X331 · the assembly of X313's ending (A)

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X331/`.

**Task:** the assembly A of the [plan](../../rounds/R25/X313_ending/plan.md) (§3, row A):
- `PressureP5Rigidity.of_companions`: 29′ (`QS.PressureP5Rigidity`, frozen) from the frozen companions of the
  ending, namely 19π, 23F, 23H, 26C, 25E, 25F, 25C, 26′, the constant-curvature step 23K by import, and E;
- the lemma P6 ⇒ Π, by uniqueness of the representation;
- `DefiniteCircle.of_companions`, which gives 30's conclusion from 29′. 30's statement stays untouched.

Switching the `.proof` wrappers of 29 and 30 waits for the retirement step R, so don't do it.

**Natural-language proof and sources:**
- X313's [DefiniteReduction](../X313/statements/DefiniteReduction.md) (23K, E, 29′, 30) and
  [ClockAndCubicP5](../X313/statements/ClockAndCubicP5.md), with [route](../X313/route.md) and
  [REVIEW](../X313/REVIEW.md).
- X324's [NL1a](../X324/NL1a.md) §4: 29′ exactly, and the rule that every use of 23F or 23H with Π also calls 19π
  for existence at the same data.
- M329's [NL2a](../M329/NL2a.md) (how 25E, 25F, 25C and 26′ fit together) and [NL2b](../M329/NL2b.md) §5.2 step 6 and
  §5.3 (the invariants).
- The careful review of the statements, [X325 REVIEW](../X325/REVIEW.md), lists 19 differences from the sources,
  each with its consequence for the assembly (rows 12–14 in particular).

**Frozen statements you may use:** every row of the [register](../../lean-pressure/STATEMENTS.md). The companions'
own proofs are open or in progress in other lanes (X328: 26C, X329: 23F, X330: 23H, and the 25 side). Use their
statements only, never their proof modules.

**Decisions already taken** (the user, 21 Dec):
- X313's shorter ending is formalized. 23, 25, 26 and 29 will be retired, and the 101 modules of
  `rounds/R25/X313_ending/static.txt` §1 deleted. The import closure of the assembly must contain none of the 101
  (NL2b §5.3).
- 19π keeps P5. 25E and 25F are split as in NL2a (decision 1, A).
- Readability counts as a goal in its own right. No local clean build: if the local cache lacks a module you
  need, write `URGENT: REQ <name>` in your status line, with a row in your worktree's `rounds/R25/JOBS.md`.

**Small proofs:** as the assembly needs.

**Setup:** cores 0-1, memory 4 GB, worktree `~/Code/mhd_wt/X331`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
