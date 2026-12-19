# Lean statement lane M274: QS.Rigidity

**Rules:** `rules/lean/STATEMENT_LANE.md`, with the paths of [the pressure guide](../../lean-pressure/README.md)
(this lane writes in `lean-pressure/`, not `lean/`).

**Statements:** `QS.Rigidity` and its witnesses, careful.
- Files: `lean-pressure/statements/Rigidity.md`, `lean-pressure/QS/Statements/Rigidity.lean`,
  `lean-pressure/QS/Proofs/Rigidity.lean` (the `sorry` proof); new definitions in new files of `QS/Defs/`.
- Source: graph fact `fc0f10e6` (`swarm/sw facts show fc0f10e6`), [X186's result](../X186/result.md) with its
  suggested paper wording, [proof](../X186/proof.md) and [review](../X186/REVIEW.md), ACCEPTED in R24.
- Neighbour: the frozen [`QS.PressureRigidity`](../../lean-pressure/statements/PressureRigidity.md) (companion 44,
  source `9bf982ee`) and the frozen definitions it uses, such as the angular filling of
  [AngularRigidity](../../lean-pressure/statements/AngularRigidity.md). Reuse them where the meaning is the same.

**Decisions already taken:** the user, 19 Dec 2026 ([R25 aim](../../rounds/R25/aim.md)):
- The name is `QS.Rigidity`: the most general rigidity theorem of the project.
- It sits beside `QS.PressureRigidity`, which stays frozen with its witness. Its proof need not go through
  `QS.PressureRigidity`. The other companion statements may later be replaced, so `QS.Rigidity` must not depend on
  them.
- State all conclusions of the source, including the force-free multiplier as a flux profile. Where the source's
  conclusions on constant-strength tori differ from those of `QS.PressureRigidity` (helicity, the line), flag each
  difference in `result.md`.

**Small proofs:** witnesses, proved if feasible. The examples of companions 41-44 may serve. Say whether a witness
has a torus of constant strength next to tori where strength varies.

**Setup:** Fable 5.2 xhigh, cores 4-7, memory 3 GB, worktree `~/Code/mhd_wt/M274`, time limit 4 h from 2026-12-19 09:48.
A careful review by a fresh Astra xhigh referee follows (`rules/lean/STATEMENT_REFEREE_CAREFUL.md`).
