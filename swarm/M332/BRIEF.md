# Lean proof lane M332 · cleanup of the conic tests (26C, 23F, 23H, 19π)

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/M332/`.

**Starting point:** `swarm` after the merge of the integration branch `int-end`, which joined X328 (26C), X329
(23F), X330 (23H) and X333 (19π). All four are proved with the standard axioms, and all four proof reviews are
ACCEPTED. Each review lists optional simplifications. Your task is to carry them out, check that they are sound, and
leave the four proofs shorter and easier to read. Readability counts as a goal in its own right, next to speed.

**Task**, in this order:
1. **One row interface.** Move 26C onto the shared `P5Rows` and `p5Rows` of `QS.Lib.ConicSlots`, replacing
   X328's private `Rows` and `rows` ([X328 REVIEW](../X328/REVIEW.md), "Share the row proof").
2. **Shorter eliminations.** Use seven solves in 23H and seven pivots in 26C, with the weights the reviewers derived:
   [X330 REVIEW](../X330/REVIEW.md) "Seven explicit solves suffice" and [X328 REVIEW](../X328/REVIEW.md) "Seven pivots
   suffice". Keep 23F's explicit solves ([X329 REVIEW](../X329/REVIEW.md), "Simplification options"). Check the
   reviewers' identities yourself before relying on them.
3. **One fourth shape at half speed.** Generalize `p5Rows` to take a fourth-shape witness `hY`, and let 23H use
   X333's half shape through `repT_eqv … HalfShape.check`, as in [X330 REVIEW](../X330/REVIEW.md) "Shared code and
   fourth shape". Full and third speed pass `four_ok h`. Regenerate the half-speed jets.
4. **Smaller items** from the same reviews: `ConicFifth` imports `CertLayout` instead of `CertStep`; one `eval_below`
   for the first five coordinates of `unitPoint` (used by 26C, 23H and 23F's `rawF`); one shared definition of the
   four late slot choices in the full- and half-speed generators.
5. **19π**, from [X333 REVIEW](../X333/REVIEW.md) "Integration and simplifications": once 23F and 23H are checked on
   the combined tree, retire the unused regular evaluators (`ConicFifthSlotsFull`, `ConicFifthSlotsHalf`,
   `ConicFifthSlotsEval`, `projected_eval.py`) with their register and replay entries; share repeated numerators in
   `fifth_projection.py`; drop `Recode.Chart.pos` and `Affine.Tag.A` if unused; narrow the M330 imports of
   `ConicFifth` and `FifthArithmetic`; join the two 19π sections of `CALCULATIONS.md` and remove the stale claim
   there.
6. **The Jacobian cutoff** ([X328's jac.patch](../X328/cluster/jac.patch), measured in X328/jac: 713 s and 62 GB
   against 1,124 s and 100 GB on the third-speed jets). `QS.Lib.PressureInputShape` has 2,138 importers, so this
   needs a coordinated rebuild. Prepare it as the **last, separate commit**: list the heavy modules it rebuilds and
   whether any of them belongs to the 101 being retired. ORCH decides when to build it. Don't request that rebuild
   yourself.

For every change: keep the frozen statements and the register untouched except the hashes of regenerated `QS/Data`
files and the generator rows. Update `CALCULATIONS.md` so its prose matches the new proofs. Every generator must
replay byte for byte.

**Cluster:** the regenerated jets need the cluster (80–100 GB a module). Use one private Lean build in pool
(`~/orcd/pool/orch/out/M332/…`, never scratch; mind the 1 M file limit in `rules/CLUSTER.md`), reused across your
requests. The cache to start from is ORCH's `int-end` project (`~/orcd/pool/orch/out/ORCH/int-end/project`). Leave
that project unchanged: copy its `.lake/build`, as X334's driver does. Report Lake's per-module times before and
after for every module you change.

**Decisions already taken** (the user, 21 Dec):
- X313's shorter ending is formalized. 23, 25, 26 and 29 will be retired, and the 101 modules of
  `rounds/R25/X313_ending/static.txt` §1 deleted. Nothing you add may import one of them.
- 19π keeps P5 and `CompatibleOn`. Statements stay frozen. A change to a frozen file needs the user.
- No local clean build: if the local cache lacks a module you need, write `URGENT: REQ <name>` in your status line,
  with a row in your worktree's `rounds/R25/JOBS.md`.

**Setup:** Opus xhigh, cores 8-9, memory 4 GB, worktree `~/Code/mhd_wt/M332`, time limit 5 h from the start in
`rounds/R25/LANES.md`. Running beside you: X334 (merge 1 of the 25 side, which rebuilds `Curve`). Don't edit its
modules.
