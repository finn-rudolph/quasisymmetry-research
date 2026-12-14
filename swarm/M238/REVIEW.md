# M238 proof review · Preferred helicity (42)

**ACCEPTED for the reduction. [Statement 42](../../lean-pressure/QS/Statements/PreferredHelicity.lean#L14)
remains open in Lean.** The only unfinished dependency of
[`QS.PreferredHelicity.proof`](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L1269)
is `QS.PreferredPlane_meridian`. It is precise, mathematically sound and
strictly smaller than the target. The caller supplies all seven hypotheses.

## Check

I ran the following in the clean worktree at
`f90418e6eb0aee53a61ccf6aa46bc29fb37d4a25`, on cores 2–3 in a
4096 MiB scope. **PASS**, exit 0. No comparator was requested or run.

```sh
SW_CORES=2-3 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M238 check.sh
```

| Check | Result |
|---|---|
| Register and hashes | 173 rows, 131 frozen, 609 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. The package has 56 declarations using `sorry` directly. |
| Axiom audit | 10,656 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in `QS/Lib` and `QS/Proofs`. |
| Frozen proof entries | 30 proved, 53 open. The full table follows below. |

The five notes concern absent files with register state `review` for
`CircleRotation` and its witness, and `ZeroHessianRotation` and its two
witnesses. All five predate M238. Since launch `a7fe156`, the only Lean file
changed is `QS/Proofs/PreferredHelicity.lean`. **No frozen changes proposed
or made.**

The audit shows that seven of this module's 74 declarations reach `sorryAx`.
They are `PreferredPlane_meridian`, `PreferredLeaf_meridian`, `PreferredRep_main`,
`PreferredRep_windings`, `PreferredLeaf_exists`, `PreferredRep_marked` and
`PreferredHelicity.proof` in `QS`. In particular all three parts of the target
still use the same open lemma. The exclusion of the rotation line, argument
and path lifting, phase argument, integer algebra and change of chart
pass with only the three standard axioms.

## The only new `sorry`

[`QS.PreferredPlane_meridian`](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L39)
is **accepted as an open lemma**. Its whole body is `sorry`. Write

$$
 L=\{w\in\Omega:\sigma(w)=t\},\qquad
 K=\{0\}\cup\{w\in\Omega:\sigma(w)\le t\}.
$$

Here $\Omega$ is open in the plane and excludes $0$, $\sigma$ is $C^1$ on
$\Omega$, $D\sigma$ is nonzero on $L$, $L$ is connected, and $K$ is a compact
neighbourhood of $0$. The conclusion asks for a continuous $h:\mathbb R\to L$
with $h(2\pi)=h(0)$ and [winding](../../lean-pressure/QS/Defs/Marking.lean#L14)
$1$ or $-1$ about $0$. No regularity of $\sigma$ at $0$ is assumed. This is a
strictly smaller problem. It mentions no filling, field, angular chart,
phase or preferred marking.

### Mathematical check

Compactness makes $K$ closed, so a boundary point belongs to $K$.
It cannot be $0$ or a strict sublevel point, since both are interior.
Conversely the nonzero differential gives points on both sides of the
level locally. Thus $\partial K=L$, with no extra boundary at the edge
of $\Omega$. In particular $L$ is compact and avoids $0$. Locally one partial
derivative keeps a strict sign. On a small rectangle, the values on
opposite faces straddle $t$, so strict monotonicity and the intermediate
value theorem give a unique continuous graph. Hence $L$ is locally path
connected and, by connectedness, path connected.

Here is a direct winding argument that also avoids the classification of
compact curves. Use the change of continuous argument along a path in the
punctured plane. Local arguments on balls avoiding zero can be matched
across a finite subdivision by adding multiples of $2\pi$. Any two lifts
differ by a constant multiple of $2\pi$, so changes add under concatenation
and negate under reversal.

1. Use a square grid of mesh $\delta$ with a cell centred at $0$. Keep the
   finitely many cells whose centres belong to $K$. Sum their counterclockwise
   boundary argument changes. Each side of the central square contributes
   $\pi/2$, giving $2\pi$ in total. Each other square lies in a half-plane
   admitting a continuous argument and contributes zero. Shared edges
   cancel. The remaining directed edges balance at every vertex.
2. Each remaining edge separates a kept cell from an omitted cell.
   The segment joining their centres meets $L$ within $\delta$ of both
   endpoints of the edge. Choose one such nearby $a_v\in L$ for each remaining vertex $v$.
   Put $d=\operatorname{dist}(0,L)>0$. For sufficiently small $\delta<d/10$,
   any two points of $L$ within $3\delta$ can be joined in $L$ by a path of
   diameter $<d/3$. This follows from a Lebesgue number for a cover by small
   path connected relative open sets.
3. Replace $v\to w$ by the segments $v\to a_v$, $a_w\to w$ with that short
   path in $L$ between them. The old and new paths lie in the ball of radius
   $d/2$ about $a_v$, so have the same argument change. The added segments
   cancel in the sum by vertex balance. For each $v$ choose a fixed path in
   $L$ from a common basepoint to $a_v$. Use these paths and their reverses
   to turn each short path into a based loop. The argument changes of the
   basepoint paths cancel by balance. Concatenating these loops gives a loop
   in $L$ with change $2\pi$. Parametrize it on $[0,2\pi]$ and extend
   constantly outside.
   Its radius is positive throughout, as required.

This argument is on paper. The Lean obligation remains.

### Application to the filling

[`PreferredLeaf_meridian`](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L822)
supplies every premise at the [sole call](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L1016).
For a unit $d\perp e$ it takes $\phi(w)=o+(r+w_1)d+w_2 e$,
$\Omega=\{r+w_1>0,\ \phi(w)\in U\setminus\Gamma\}$ and $\sigma=s\circ\phi$.

* Openness and smoothness follow from the regular label. The origin maps
  to the core. Invariance along the rotation orbit kills the derivative in
  the $e\times d$ direction, since $r+w_1>0$. The nonzero label differential
  must therefore be nonzero on the section.
* On the rotation line, a half-turn would force both $B$ and $\nabla s$
  to lie along the line, contradicting their nonvanishing and orthogonality
  on a regular leaf. The core also misses the line since $r>0$.
* The closed half-plane cut of `inside U Γ s t` is compact by `enclosed`.
  Its projection under $W_e$ is exactly $K$. The cut meets the core only at
  $\phi(0)$. Since $\phi(0)$ is interior to the enclosed region,
  continuity and $r>0$ give the neighbourhood at $0$.
* Every orbit on the leaf meets the open half-plane, so $L=W_e(S_t)$ is
  connected. On this section $W_e\circ\phi$ is the identity. Thus $\phi\circ h$
  supplies precisely the loop needed on the leaf.

## GAPs and scope

**No mathematical GAP found.** The lane reports none. The open formal step
above replaces the transport of a meridian in
[contract item 8](../../rounds/R24/formalization/README.md#L34).
The statement takes the circle and rotation as inputs. M238 does not
invoke the proof of 41.

For any primitive chart, write $k,n$ for the core and azimuth winding rows.
A lifted rotation with displacement $2\pi(P,Q)$ gives $k\cdot(P,Q)=0$ and
$n\cdot(P,Q)=1$. The phase displacement is $2\pi(MP-NQ)$. If this were
nonzero, continuity of the lifted phase would force it to traverse a full
period while the strength stays constant. This contradicts the frozen
nonconstant waveform assumption. Hence $MP=NQ$, even for a
waveform with smaller period. The meridian supplies $ak_1+ck_2=\pm1$,
so both $k$ and $(M,-N)$ are primitive annihilators of the same primitive
vector. They agree up to one sign and the two winding rows have determinant
$\pm1$.

Tangency and nonvanishing on the core allow us to choose $f=\pm e$ by
$B(o+rd)\cdot(f\times d)>0$. The circle and rotation hypotheses hold for
either normal. For the winding matrix $D$ of $W_f,Z_{f,d}$, the integral
basis change $D^{-1}\operatorname{diag}(-1,1)$ gives the required rows
$(-1,0)$ and $(0,1)$. Uniqueness of winding for this normal gives $M=\pm1$ and
$N=0$ in each preferred representation. This matches all three clauses of
[42](../../lean-pressure/QS/Defs/Marking.lean#L44), including existence.
No conclusion $N=0$ is imposed in an arbitrary chart.

## Graph evidence

For [9bf982ee](../../knowledge/graph/9bf982ee.md) these lines cover the
[exclusion of the rotation line](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L56)
and [unimodular change of primitive representation](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L531).
Both names are local to the module. The full helicity theorem still awaits
the planar lemma.

Lean: QS.PreferredLeaf_offAxis, commit f90418e6eb0aee53a61ccf6aa46bc29fb37d4a25, check passed

Lean: QS.PreferredChart_remark, commit f90418e6eb0aee53a61ccf6aa46bc29fb37d4a25, check passed

## Full status table

All 83 entries are frozen. Each open row lists the named `sorry` dependencies
reported by the check. Only `QS.PreferredHelicity.proof` reaches the new lemma.

| Proof | Status or named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | `QS.ActiveClockField` |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness` |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.AngularRigidity` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalKernelRotation.proof` | `QS.BinormalKernelRotation` |
| `QS.BinormalKernelRotation_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.BinormalMixedRigidity` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.BinormalSliceRigidity` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.BinormalTraceRotation.proof` | `QS.BinormalTraceRotation` |
| `QS.BinormalTraceRotation_witness.proof` | proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | proved |
| `QS.CoreActionExtension_witness.proof` | proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteBoozerDisk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness` |
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.FormalRotation.proof` | `QS.FormalRotation` |
| `QS.FormalRotation_witness.proof` | proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness` |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | proved |
| `QS.MagneticTimeAnalytic_witness.proof` | proved |
| `QS.NonzeroPairingJoin.proof` | `QS.NonzeroPairingJoin` |
| `QS.NonzeroPairingJoin_witness.proof` | proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlgebraicity` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness` |
| `QS.ParticularConics.proof` | `QS.ParticularConics` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness` |
| `QS.ParticularPlaces.proof` | `QS.ParticularPlaces` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness` |
| `QS.PeriodicMomentRigidity.proof` | `QS.MomentField.exists_puiseux_coef` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredPlane_meridian` |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | proved |
| `QS.PrimitiveRanks_witness.proof` | proved |
| `QS.PropagateRotation.proof` | `QS.PropagateRotation` |
| `QS.PropagateRotation_witness.proof` | proved |
| `QS.QuarticRigidity.proof` | `QS.QuarticRigidity` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.BinormalMixedRigidity`, `QS.BinormalSliceRigidity`, `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows`, `QS.TransverseKernelRigidity` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankDisk.exists_gauged_disk`, `QS.RankDisk.reconstructed`, `QS.RankDisk.row_one`, `QS.RankDisk.rows` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.ResonantAzimuthal.proof` | `QS.ResonantAzimuthal` |
| `QS.ResonantAzimuthal_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | proved |
| `QS.SingularDefectBounds_witness.proof` | proved |
| `QS.TransverseKernelRigidity.proof` | `QS.TransverseKernelRigidity` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.MomentField.exists_puiseux_coef`, `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroMoment.trace_core` |
| `QS.ZeroHessianCircle_witness.proof` | proved |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroMoment.first_moment`, `QS.ZeroMoment.second_moment`, `QS.ZeroMoment.trace_core` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroMomentExample.exists_meridianLabel` |
| `QS.ZeroPairingJoin.proof` | `QS.ZeroPairingJoin` |
| `QS.ZeroPairingJoin_witness.proof` | proved |
