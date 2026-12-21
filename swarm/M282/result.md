# M282 · result: the assembly of QS.Rigidity (45) and the bridge B5

No GAP. No frozen file changed. No `sorry` and no named open lemma of this lane. Earlier session's draft:
[result_1.md](result_1.md).

## Per statement (branch M282 after merging origin/swarm, `a479b60`; Lean of this lane unchanged since `c6a979c`)

| Statement | Status | Where |
|---|---|---|
| `QS.Rigidity` (45) | **proved from 41 and B1–B5** by `QS.Rigidity_of` (standard axioms). `QS.Rigidity.proof` applies it to the six proof terms. On the merged revision its only remaining obligation, by a source scan of its import closure, is `QS.FiniteOrderFrontier.proof` (B4.4, `:= sorry` here; M318 and X323 have proved it, not yet merged). Inherited, not this lane's. | `lean-pressure/QS/Proofs/RigidityAssembly.lean`, `QS/Proofs/Rigidity.lean` |
| B6 (internal, conclusion 6) | **proved**: `QS.ProfileForceFree.of_charts` (standard axioms) | `QS/Proofs/ProfileForceFreeAssembly.lean` |
| `QS.QuasisymmetricMarking` (B5) | **proved**: `QS.QuasisymmetricMarking_of : FillingBand → QuasisymmetricMarking`; with B1 now merged, `QS.QuasisymmetricMarking.proof` has only the standard axioms | `QS/Proofs/QuasisymmetricMarking.lean` |

## Checks

**Cluster, request M282/build, job 33835181: PASSED** ("M282 build c6a979c… passed."; the orchestrator, 20:26).
Cached Lake build from the verified `run-33707756-0` at `c6a979c` (before the merge, with B1–B4 still stubs). No
module of 41's tree was rebuilt. 41, 42, 43, 44, the B5 witness, `Rigidity_of`, `QuasisymmetricMarking_of`,
`of_charts` and `of_rotation` have exactly `propext`, `Classical.choice`, `Quot.sound`; `QS.Rigidity.proof` and
`QS.QuasisymmetricMarking.proof` had in addition only the `sorryAx` inherited from the stubs of B1–B4. Stripped
log: `rounds/R25/cluster_out/M282_build/build_33835181.txt` on origin/swarm; OUT row in `rounds/R25/JOBS.md`.
The first submission, 33831330, failed at start on a scratch quota (JOBS.md).

**Merge of origin/swarm** (`a479b60`): one conflict, `rounds/R25/JOBS.md`, resolved by origin/swarm's version
(it already holds this lane's REQ, SUB and OUT rows). None of this lane's Lean files conflicted.

**Local, after the merge** (cores 12–13, 4 GB, cached Lake, `swarm/sw lean-pressure M282 lake build …`): built
`QS.Proofs.PreferredHelicity`, `ProfileForceFreeAssembly`, `RigidityAssembly`, `QuasisymmetricMarking`,
`QuasisymmetricMarking_witness`, and the merged `FillingBand` (B1), `InnerVariation` (B2), `InnerFilling` (B3).
`#print axioms`, all `[propext, Classical.choice, Quot.sound]`: `QS.Rigidity_of`, `QS.ProfileForceFree.of_charts`,
`QS.ProfileForceFree.of_rotation`, `QS.QuasisymmetricMarking_of`, `QS.QuasisymmetricMarking.proof`,
`QS.QuasisymmetricMarking_witness.proof`, `QS.PreferredHelicity.proof`, `QS.FillingBand.proof`,
`QS.InnerVariation.proof`, `QS.InnerFilling.proof`.

**Not built locally after the merge:** `QS.Proofs.Rigidity`, `ForceFreeProfile`, `PressureRigidity` (they import
41's proof) and `IsodynamicContinuation` (B4: 544 modules in its closure, among them B4.4's `ZeroJoinHighQuartic`).
They are left to the orchestrator's cluster check of the combined revision, as instructed. No new request.

## Route and departures from the source

- **Assembly** (plan §1, steps 1–8): as X316's fit.lean, each step a named lemma. `Rigidity_start`: 41's rotation
  of the inner solid `W` preserves `W \ Γ = {x ∈ V | s x ∈ D}` and its leaves. `Rigidity_union`: `U = W ∪ V`, and
  the rotations of `W` (41) and `V` (B4) give conclusion 2 with B4's leaves. The same `(o, e, r)` from 41 feeds B4,
  B5 and B6.
- **B6**: `of_rotation`'s argument reads only the equilibrium on `U`, the regular label on `U \ Γ`, one joint chart
  per level and the rotation. It is now `of_charts` with exactly these hypotheses, and `of_rotation` (43) is its
  corollary. Same proof.
- **B5**: 42's per-leaf argument reads only a `PreferredSetting` (`U` open, `B ≠ 0` on `U`, a magnetic axis, a
  regular label on `U \ Γ`, the joint atlas of 01 there). 42's proof now runs on it (`PreferredSetting.of_angular`).
  For a quasisymmetric filling B1 gives the band and charts on all of `J`, and `JointBoozerAtlas.proof` the atlas.
  - Varying leaf: the quasisymmetric data are a primitive representation (a constant profile would make `|B|`
    constant), and 42's parts 1 and 2 apply as they are.
  - Constant leaf: **no phase is needed.** Lifting the rotation orbit through any joint chart gives `(P, Q)` with
    `P k₁ + Q k₂ = 0` and `P n₁ + Q n₂ = 1`. With the coprime core windings from the transported meridian this
    makes the winding matrix unimodular (`PreferredInt_det`), so an integral change of angles gives a preferred
    joint chart (`PreferredChart_exists`), on which the strength is the constant function of the first angle.
  This follows M274 REVIEW items 5 and 8, with 01's atlas over all of `J` as plan B5 proposes.

## Changes outside the new files (proof files only, none frozen)

- `PreferredAtlas.lean`: `move_of` (atlas and label, any band), with `move` derived from it; `atlas` public.
- `PreferredHelicity.lean`: `PreferredSetting` in place of `IsAngularFilling` in the per-leaf lemmas;
  `PreferredRep_main` split into `PreferredChart_main` (no phase) and the phase step; new `PreferredInt_det`,
  `PreferredChart_marked`, `PreferredChart_exists`; the lemmas B5 uses are public. 42's statement and axioms are
  unchanged.
- `ProfileForceFreeAssembly.lean`: `of_charts`, with `of_rotation` derived.

## Proposed changes to frozen statements

None.

## Noticed

- **A B5 hypothesis is not used:** B5 never reads the first clause of `IsRotationSymmetry` (`T_v(U) = U`), only the
  field equivariance on `U` and the preservation of each leaf. The solid torus, force balance and the smoothness
  of the profile enter B5 only through B1.
- **42 is stronger than stated:** on any `PreferredSetting` with such a rotation, every joint chart becomes
  preferred by an integral change of angles. The primitive phase is needed only for the helicity `±(1,0)`.
  `PreferredChart_exists` is the reusable lemma; `of_charts` and `PreferredSetting` serve other non-angular bands.
- **Workflow:** `swarm/sw ask` from a worktree writes the REQ row into the worktree's `JOBS.md`, which the watcher
  of the main checkout does not read; the request was seen only after the pause. A `Bash` call with a
  `timeout`/`SW_TIMEOUT=` prefix was refused in session 1, while the plain `swarm/sw lean-pressure <ID> lake build …`
  form works. The first `Write` of this file in session 2 was refused; it went through in session 3.
