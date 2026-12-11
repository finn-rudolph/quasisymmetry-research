# Lean proof lane X125: the threefolds' lemmas, continued (R20, K3 continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements:** the frozen `ThreefoldDimension`, `ThreefoldDominance`, `CollisionFirstLayer`,
`CollisionBoundaryOrders` (light, `swarm/X95/REVIEW.md`). X112 (merged) proved `RadialDepths` and `VelocityBoundary` and
reduced these four to seven named `sorry` lemmas. What each says and needs: `swarm/X112/result.md`; the proof
referee's verdicts: `swarm/X112/REVIEW.md`. Your task, in this order:
1. Move X112's ten generated files from `QS/Lib/` to `QS/Data/`, their generators from `swarm/X112/` to `lean/gen/`,
   with register rows in `lean/STATEMENTS.md` and source sha256s, as `lean/README.md` asks (REVIEW, "For the merge").
2. `fourfold_has_transcendental_boundary_slope` (X88 §5's boundary point).
3. `collisionFormalPivot` (M162 REVIEW A1: the leading pivot matrix, det 8230118400).
4. `collision_axis_equations` and `collision_centered_coefficients`: the referee found they restate conjuncts 5 and
   6 of `CollisionFirstLayer`; split them into smaller steps along their sources (M162 `q.md` §6, REVIEW A1-A3,
   `q/axis_k.txt`, `review/q1_indep.txt`) and prove them (REVIEW suggests how).
Not yours: `no_threefold_over_position_surface`, `lineFactor_coefficients`, `lineFactor_axis` (they use X118's
stored certificates, not merged yet; a later lane).

**The natural-language proof:** the sources each lemma names in X112's result and REVIEW. You may use every frozen
statement through its `X.proof`, and every merged lemma.

**Decisions already taken:**
- The named lemmas are not frozen: you may restate one (smaller, exact) or split it, and say so in result.md. Never
  edit a frozen file; if a statement is false as frozen, report it (`URGENT:`). A step you cannot close stays a named
  `sorry` lemma with its exact statement and source, for a proof referee.
- Kernel only: nothing from `lean/README.md`, Forbidden. Data comes from a generator in `lean/gen/` recording the
  source sha256; lint it for the hash pitfall. A checked identity must not hold for any data.
- `VelocityTorusW12Second` and `VelocityTorusW21Second` need more than 3 GB to build; the worktree's build has them:
  do not rebuild them unless you change them. A check that needs more than about 8 GB runs on the cluster: write
  `MEMORY: CLUSTER CHECK <commit>` with the module names in your status line. Memory is not a design constraint.
- Running beside you, each in its own worktree: X121 (the surfaces' five lemmas), X123 (the hierarchy's two lemmas),
  X124 (the regular leaves' twelve lemmas), X126 (the curves without certificates). None of you writes another's files.

**Small proofs:** the proof is the task.

**Setup:** cores 4-7, memory: your scope's cap of 3 GB, Lean included (the worktree has the built modules;
`swarm/sw lean` sets Lean's threads from your share), worktree `~/Code/mhd_wt/X125` (branch X125), time limit 4 h
from the start your log gives.
