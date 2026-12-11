# Lean proof lane X139: the curve fibre over a position surface, and the line factors (R20, K3 continued)

**Rules:** `rules/lean/PROOF_LANE.md` (with `rules/COMMON.md`, `lean/README.md`).

**Statements, in this order:**
1. `QS.no_threefold_over_position_surface` (`lean/QS/Proofs/ThreefoldDominance.lean`, a named `sorry` lemma left by
   X112). `ThreefoldDominance`, `TCore`, `TStar4` and `QS.N` rest on it, with `CurveNoPoleI`, `CurveNoPoleII` and
   `NineRowsGenericFibre`: the last gaps of `QS.N`. Its statement is fixed by its user `ThreefoldDominance.proof`:
   keep it, or replace it by smaller named lemmas from which you prove it.
2. `QS.TStar.Grading.lineFactor_coefficients` and `lineFactor_axis` (`lean/QS/Lib/CollisionLineFactors.lean`, X112's).
   `CollisionBoundaryOrders` rests on them (off `QS.N`'s path).

**The natural-language proofs:**
- Item 1: M148's theorem, graph [5d4db2d5] (`knowledge/graph/5d4db2d5.md`): `swarm/M148/lane/result.md` §§2-7 (the
  five boundary types, type (a), types (b)-(c), the normal form, the three line-bundle equations, the order-a⁰ part
  of D), its Singular scripts in `work/` (§8), `swarm/M148/REVIEW.md` (verdict 1, ACCEPTED, with R₀..R₇), and M160 §3
  (`swarm/M160/result.md`). X112's referee on this lemma: `swarm/X112/REVIEW.md` §4 (accepted; "it carries the whole
  of M148 Props. 1-6 ... splitting it along M148's propositions is the next step"). The D1 certificates for it:
  `M152StaticM148Prop2*` and `M152StaticM148Prop3Side{1,2}W{1,2,3}*` (`...Weights`, `...ReductionAccept`,
  `...Closings`), `CertBranch_witness_identity` (M148 Prop. 2's closing), and per X106's table possibly the `M164*`
  rows; `swarm/X118/REVIEW.md`: "[5d4db2d5] (M148 Prop 3): the frozen `Branch.check` soundness applies directly";
  X106's table: C4 irreducibility has no format. The surrounding proof (`trdeg_positionField_le_two_of_not_dominant`,
  `trdegMod_le_twice_position_of_nineRows`, `QS/Lib/PositionTangentBound.lean`) is X112's.
- Item 2: M165 Lemma 12(b) and (d) (`swarm/M165/n0.tex`; graph [80f59c90]); `swarm/X112/REVIEW.md` §4 (both
  accepted; `lineFactor_axis` restates a conjunct of `CollisionBoundaryOrders`: reduce it). Tools: X125's
  `CollisionFirstLayer` proof (sparse and Horner certificates checked in the kernel; `swarm/X125/result.md`,
  `QS/Lib/CollisionHorner*.lean`), `linePivot_unique` and `collisionFormalPivot` (proved), and D1's
  `NZeroVertex123Accept`, `NZeroVertex135Accept` (13 relations among generator-extracted layers at the two lines;
  `swarm/X118/REVIEW.md`: their extraction in Lean is still to do).

**Decisions already taken:**
- Frozen statements are never edited; if one is false as frozen, report it (`URGENT:`). A step you cannot close stays
  a named `sorry` lemma with its exact statement and its source, for a proof referee.
- `QS/Lib/CollisionLineFactors.lean` and `QS/Proofs/ThreefoldDominance.lean` are X112's lineage and yours to edit
  (they hold the lemmas). Never edit any other existing file under `QS/Lib/`, `QS/Data/` or `QS/Defs/`: lake would
  rebuild the cluster-built acceptance proofs. If lake starts rebuilding an `...Accept` proof, stop it and say so in
  your status line.
- The certificates are in Lean (D1: X106, X118, X134; merged 11 Dec); their acceptance statements are frozen and
  proved: use them through their `.proof`. What each says: its docstring and register row, `swarm/X118/result.md`,
  `swarm/X106/result.md`, `swarm/X106/NOTES.md` (the table at the top). What an accepted certificate means:
  `QS/Statements/Cert*Sound.lean` (all proved).
- Kernel only: nothing from `lean/README.md`, Forbidden. New data comes from a generator in `lean/gen/` that records
  its sources' sha256, into `QS/Data/` with register rows; lint it for the hash pitfall. A checked identity must not
  hold for any data.
- A check that needs more than your share runs on the cluster: write `MEMORY: CLUSTER CHECK <commit>` with the
  module names in your status line. Memory is not a design constraint (`lean/README.md`).
- Running beside you, each in its own worktree: X135 (`CurveNoPoleI`), X136 (`CurveNoPoleII`), X138
  (`NineRowsGenericFibre`). None of you writes another's files. Name your new files `QS/Proofs/ThreefoldFibre*.lean`,
  `QS/Lib/ThreefoldFibre*.lean` or `QS/Lib/CollisionLineFactors*.lean`, and put new declarations in the namespace
  `QS.ThreefoldFibreProof` (item 1) or `QS.TStar.Grading.LineFactorProof` (item 2).
- First, in `NOTES.md`: your plan for item 1 along M148's steps, naming the certificates each step uses and any step
  none covers. Then prove.

**Small proofs:** the proof is the task.

**Setup:** cores 8-11 (Lean's threads follow your share through `swarm/sw lean`), memory 3 GB, Lean included
(importing a whole certificate family takes about 2.5 GB), worktree `~/Code/mhd_wt/X139` (branch X139, from swarm),
time limit 4 h from the start your log gives.
