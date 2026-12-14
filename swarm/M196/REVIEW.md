# M196 proof review · Smooth joint Boozer charts (01)

**ACCEPTED for the witness. The atlas remains open on one named lemma.**
At `5fe147da1dbfe1c091ecab3935cd7ed621f6d9bb`, Lean proves the resonant witness,
both chart transition laws and the fixed primitive line in every given smooth
family. Existence of a local smooth family still depends on
`QS.JointBoozer.flow_smooth`. I accept that reduction. Only the witness earns
a graph entry for a completed statement.

## Check

I ran `SW_CORES=4-7 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M196 check.sh`
in the clean M196 worktree at the revision above, under the 4096 MiB cap.
**PASS**, exit 0, without comparator.

| Step | Result |
|---|---|
| Register and hashes | 59 rows, 33 frozen, 123 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. Of 14 declarations using `sorry`, only `JointBoozerFlow.lean:29` belongs to M196. |
| Axiom audit | 1,768 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in proofs and library files. |

The check also noted 15 absent files marked `review` in the register, all
outside 01. Against the launch commit `8a21c99`, M196 added 11 Lean modules
and replaced the two existing proof stubs. No frozen file or register changed.
I also ran `swarm/sw lean-pressure M196 lake env lean <file>` separately on
all 13 sources using their built imports. All exited 0. The only warning
was the named `sorry` below.

## Status table

All 19 statements reported by the check are frozen. The first two are M196's.

| Proof | Status or named `sorry` dependency |
|---|---|
| `QS.JointBoozerAtlas.proof` | `QS.JointBoozer.flow_smooth` |
| `QS.JointBoozerAtlas_witness.proof` | **proved** |
| `QS.AngularDefect.proof` | `QS.AngularDefect` |
| `QS.AngularDefect_witness.proof` | `QS.AngularDefect_witness` |
| `QS.AngularRigidity.proof` | `QS.AngularRigidity` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile` |
| `QS.ForceFreeProfile_witness.proof` | `QS.ForceFreeProfile_witness` |
| `QS.MagneticTimeAnalytic.proof` | `QS.MagneticTimeAnalytic` |
| `QS.MagneticTimeAnalytic_witness.proof` | `QS.MagneticTimeAnalytic_witness` |
| `QS.PeriodicMomentRigidity.proof` | `QS.PeriodicMomentRigidity` |
| `QS.PeriodicMomentRigidity_witness.proof` | `QS.PeriodicMomentRigidity_witness` |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.RegularAngularAction.proof` | `QS.RegularAngularAction` |
| `QS.RegularAngularAction_witness.proof` | `QS.RegularAngularAction_witness` |

I checked the axiom closures directly with `#print axioms` via
`swarm/sw lean-pressure M196 lake env lean --stdin`. The witness and
`QS.JointBoozer.{leaf_change,family_change,fixedPhaseLine}` each use just
the three standard axioms. The same holds for `actionVector_change`,
`angular_description_transfer`, `sign_const_of_family` and `contDiffOn_orbit`,
which are available to 02. The atlas, `local_family`, `contDiffAt_transport`
and `exists_base_curve` additionally use `sorryAx`.

## The one new open lemma

**ACCEPTED as an exact, plausible and strictly smaller obligation.**
[`QS.JointBoozer.flow_smooth`](../../lean-pressure/QS/Proofs/JointBoozerFlow.lean#L29)
concerns a smooth autonomous field on an open subset of a finite-dimensional
real normed space. Given a solution in that set on $[0,T]$ with $T\ge 0$,
it asks for one neighbourhood of the initial point and one $\delta>0$ on
which the flow exists for $-\delta<t<T+\delta$, stays in the set, solves
the ODE, starts at each prescribed point and is jointly smooth.

The within-interval derivative gives continuity up to both endpoints.
Local smooth flows along the compact trajectory give a finite subdivision
into short steps. Uniqueness identifies the successive solutions on overlaps.
Continuity of the finitely many endpoint maps lets one shrink the initial
neighbourhood so the same steps work for all nearby starts. Short backward
and forward steps at the endpoints give the common margin. For $T=0$ local
existence at the initial point alone suffices. No completeness of the field
or global bound is needed.

Both uses in [`JointBoozerLocal.lean`](../../lean-pressure/QS/Proofs/JointBoozerLocal.lean)
supply the inputs without assuming smooth dependence of charts on the label.

- [Line 157](../../lean-pressure/QS/Proofs/JointBoozerLocal.lean#L157) takes
  $T=1$ and the smooth field $(a,x)\mapsto(0,W_a(x))$ on $\mathbb R^2\times V$.
  A single leaf chart gives the trajectory by a straight line in its angles.
  `hasDerivAt_chartFlow`, `FrameHyp.contDiffOn_frameVec` and the uniqueness
  lemma `eq_of_ode` all passed the separate axiom check without `sorryAx`.
- [Line 242](../../lean-pressure/QS/Proofs/JointBoozerLocal.lean#L242) takes
  $T=0$ for $\nabla s/|\nabla s|^2$, smooth by regularity. The derivative
  within a singleton imposes no constraint on the velocity. The resulting
  local flow gives a transverse base curve since the label grows at unit speed.

The open lemma supplies only smooth ODE dependence and existence near a
trajectory. Continuing a period basis and proving that it still generates
the full lattice remain separate geometric steps in M196. In particular,
`eventually_lattice` and `isJointChart_of_periods` also passed the direct
axiom check without `sorryAx`. M198 is assigned the ODE lemma.

## GAPs and frozen statements

No mathematical GAP reported or found. The flow construction expands the
local family argument of [X162 §1](../X162/geometry.md#1-the-regular-interval).
The fixed line is relative to each given smooth family, as required by the
[frozen target](../../lean-pressure/QS/Statements/JointBoozerAtlas.lean).
No change to a frozen statement was proposed.

## Graph evidence

Lean: QS.JointBoozerAtlas_witness, commit 5fe147da1dbfe1c091ecab3935cd7ed621f6d9bb, check passed
