# Lean data lane X106: the stored certificates as Lean data (R20, D1)

**Rules:** `rules/lean/STATEMENT_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Task:** put the stored certificates of M152, M155, M160/M165 and M164 into the frozen Lean formats as
`QS/Data/` files, each written by a committed generator in `lean/gen/` that records its sources' sha256, and state
for each that the frozen checker accepts it (a theorem `checker data = true`, proved by kernel reduction: the small
proofs of this lane). Add form 8a's tie check. Review: light (`rounds/R20/proof_plan.md`, D1; launched on the user's
standing go of 10 Dec).

**Sources:**
- The inventory: `rounds/R19/formalization_plan/certificates.md` (kinds 1-16, their instances, sizes and Python
  originals; "Requirements"); `rounds/R19/RESULTS.md` §2, items 2-3; `rounds/R19/formalization_plan/plan.md`,
  track C.
- The frozen formats and checkers, with their English texts in `lean/statements/` and their generators in
  `lean/gen/` as models: M169 (`QS/Defs/CertPoly.lean`, `CertCheck.lean`, `CertChart.lean`, `CertTable.lean`;
  `swarm/M169/result.md`), X93 (`CertBranch*.lean`; `swarm/X93/result.md`), M177 (`CertModArith.lean`,
  `CertElim.lean`, `CertMinor.lean`; `swarm/M177/result.md`, `lean/gen/cert_elim_det.py`), X99 (`CertSeries.lean`,
  `CertPlace*.lean`, `CertTwisted.lean`, `CertWeighted.lean`; `swarm/X99/result.md`, `lean/gen/cert_place.py`).
  Their soundness statements `QS/Statements/Cert*Sound.lean` say what an accepted certificate means.
- What each consumer needs from the certificates: the reviews of the leaf statements, `swarm/M174/REVIEW.md` (curves,
  place lemma), `swarm/X95/REVIEW.md` (threefolds, N = 0), `swarm/X98/REVIEW.md` (surfaces, regular leaves); the
  register's `source` column of each leaf.
- Form 8a's tie check: `swarm/M177/REVIEW.md`, ambiguity 1 and "For other lanes" ([fa81b4a3]: form 8a alone does
  not certify the rank of M160's Macaulay matrices); the tie between the stored rows and the matrix they come from.
- Data pitfalls: `lean/README.md`, Data (the 64-bit hash pitfall; sympy's resultant sign); `swarm/M173/REVIEW.md`
  (lint with `swarm/M173/review/lint64.py`, chunk, time one real step before converting a family).

**Decisions already taken:**
- Frozen files (rows with a sha256 in `lean/STATEMENTS.md`) are imported, never edited: every checker above.
- No new certificates through the Python checkers of M152, M155: the Lean checkers replace them (the user, 9 Dec).
  Converting stored certificates and running the Lean checkers on them is this lane's task.
- First commit, with a status line: a table in `swarm/X106/NOTES.md` of every stored certificate family, its kind,
  its consumer statement, the format it goes into, and those no frozen format covers (kinds 9, 12-16, kind 10 over a
  residue field of transcendence degree 1, M152's clause G: `rounds/R20/LANES.md`, Open items). Those stay out: list
  them in `result.md` for the formats lane. Then convert in the order that unblocks most: N = 0's C3 with the tie
  check, then M152/M155's curve leaves, then the rest.
- A certificate the Lean checker rejects is a finding, not a bug to patch: report it (`URGENT:` if the graph fact it
  supports is proved), with the step that fails; never change the data to make it pass.
- Kernel only: nothing from `lean/README.md`, Forbidden (no `native_decide`, `decide +native`, `Lean.ofReduceBool`).
  Files under 2 MB; chunk larger families.
- Running beside you, each in its own worktree: X103 (track H), X105 (`TCore`'s composition statement), X107
  (`TopInputs`). None of you writes another's files.

**Small proofs:** the acceptance theorems (`decide +kernel` or as the formats' witnesses do).

**Setup:** cores 12-15, memory: your scope's cap of 4 GB, Lean and generators included (`swarm/sw lean`, `swarm/sw
run`), worktree `~/Code/mhd_wt/X106` (branch X106), time limit 4 h from the start your log gives. If 4 GB is not
enough for a check you need, say so at once in your status line (`STATUS HH:MM | MEMORY: <which check, how much> |
...`) and in `result.md`; never weaken a statement or skip a check to fit; a check too large for the workstation
can go to the cluster (Lean v4.36.0 and Mathlib are installed there): name it in `result.md`.
