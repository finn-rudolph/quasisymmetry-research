# M204 proof review · Periodic moment rigidity (10)

**ACCEPTED for the witness and the reduction. The full rigidity theorem remains open in Lean.**
The constant-polynomial case is proved for arbitrary $p_0$. The nonconstant case
depends on exactly two named lemmas about an interval where $x$ and $y$ are
both nonzero. Both are suitable formalization tasks.

## Check

I ran `SW_CORES=4-7 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M204 check.sh`
in the clean worktree at `25551e8292d2910f6368dc52a2720704a969e08a`.
**PASS**, exit 0, under the 4096 MiB cap, without comparator.

| Step | Result |
|---|---|
| Register and hashes | 88 rows, 70 frozen, 235 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. Of 28 declarations using `sorry`, two belong to M204. |
| Axiom audit | 3,321 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in proofs and library files. |

Since launch commit `c300550`, M204 added five helper modules, replaced both
proof stubs and added its notes and result. I rechecked each of the seven
Lean files with `swarm/sw lean-pressure M204 lake env lean <file>`. All exited
0. The only warnings were the two declarations below.

I also ran `#print axioms` through `swarm/sw lean-pressure M204 lake env lean --stdin`.
The witness, `QS.IsPeriodicMomentSolution.rigid_of_const`,
`QS.IsPeriodicMomentSolution.rigid_of_stationary_S` and
`QS.PeriodicMoment.stationary_S_moving` each use just the three standard
axioms. In particular, the constant case allows $r=0$ and keeps both mean
parameters free in the hypotheses. The chain from `mixed_arc_S_const` through
`no_mixed_arc` and `rigid_of_nonconst` to the full theorem also uses `sorryAx`.

## Status table

The check reported 37 frozen statements, 10 proved and 27 open. M204's two
statements come first. The table uses the dependency names printed by the check.

| Proof | Status or named `sorry` dependencies |
|---|---|
| `QS.PeriodicMomentRigidity.proof` | `QS.PeriodicMoment.mixed_arc_S_const_of_dependent`, `QS.PeriodicMoment.mixed_arc_dependent` |
| `QS.PeriodicMomentRigidity_witness.proof` | **proved** |
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | `QS.AngularDefect_witness` |
| `QS.AngularRigidity.proof` | `QS.AngularRigidity` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | `QS.AxialStrength` |
| `QS.AxialStrength_witness.proof` | `QS.AxialStrength_witness` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | `QS.CoreActionExtension` |
| `QS.CoreActionExtension_witness.proof` | `QS.CoreActionExtension_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteBoozerDisk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | `QS.MagneticTimeAnalytic` |
| `QS.MagneticTimeAnalytic_witness.proof` | `QS.MagneticTimeAnalytic_witness` |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | `QS.PrimitiveRanks` |
| `QS.PrimitiveRanks_witness.proof` | `QS.PrimitiveRanks_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | `QS.RegularAngularAction_witness` |
| `QS.SingularDefectBounds.proof` | `QS.SingularDefectBounds` |
| `QS.SingularDefectBounds_witness.proof` | `QS.SingularDefectBounds_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.ZeroHessianCircle` |
| `QS.ZeroHessianCircle_witness.proof` | `QS.ZeroHessianCircle_witness` |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroHessianMoments` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness` |

## The two new open lemmas

Each `sorry` is the entire body of a named theorem in
[PeriodicMomentMixedArc.lean](../../lean-pressure/QS/Proofs/PeriodicMomentMixedArc.lean).
They assume smooth functions on $\mathbb R$, $E>0$, $a<b$ and a nonconstant
forcing polynomial, meaning $(p_1,p_2,p_3)\ne(0,0,0)$. On $(a,b)$ they require
$xy\ne0$, $w>0$, the two drift equations, the energy identity and both
moment rows with the exact coefficients and subtractions of
[the frozen system](../../lean-pressure/QS/Defs/Moments.lean).
[The caller](../../lean-pressure/QS/Proofs/PeriodicMomentMixedArc.lean#L156)
supplies these by restricting the periodic solution to the putative mixed arc.
Neither lemma assumes periodicity or analyticity.

1. [`QS.PeriodicMoment.mixed_arc_dependent`](../../lean-pressure/QS/Proofs/PeriodicMomentMixedArc.lean#L54)
   — **ACCEPTED as an open lemma.** It asks for one nonzero real bivariate
   polynomial $q$ with $q(m(s),w(s))=0$ throughout the interval.
   [X156 §§2–3](../X156/rigidity.md#2-bounding-the-algebraic-dimension)
   bound the transcendence degree of the state and exclude independence of
   $m,w$. Here $r>0$ and $w>0$, so the analytic ODE for the state applies on
   the whole arc. A complex germ relation gives a nonzero real relation by
   taking a nonzero real or imaginary coefficient polynomial. Analyticity
   extends that same relation across the connected interval. This leaves
   constancy of $S$ and exclusion of motion to later steps.
2. [`QS.PeriodicMoment.mixed_arc_S_const_of_dependent`](../../lean-pressure/QS/Proofs/PeriodicMomentMixedArc.lean#L79)
   — **ACCEPTED as an open lemma.** Its one extra hypothesis is exactly the
   first lemma's conclusion, supplied in [the composition](../../lean-pressure/QS/Proofs/PeriodicMomentMixedArc.lean#L109).
   It asks for $S'=0$ on the arc. Since $w'=2wx\ne0$, a nonzero polynomial
   in $w$ alone cannot vanish there. The relation thus makes $m$ algebraic
   over $\mathbb C(\nu)$ with $\nu=1/w$. The energy identity gives
   $(\nu')^2=(4E\nu^2-\nu)/(1+m_\nu^2)$ with positive denominator on the real
   arc. These are the inputs to [X156 §4](../X156/rigidity.md#4-no-pole-of-the-scalar-moment),
   where the two rows exclude poles of $S$ on the compact curve. M204
   formalizes the subsequent polynomial contradiction and the treatment
   of the other directions separately.

These are separate, exact steps of the accepted argument
([68049543](../../knowledge/graph/68049543.md), [X156 review, verdict 5](../X156/REVIEW.md#verdicts)).
Each has a narrower task than periodic rigidity. Neither takes the rigidity
conclusion or the absence of mixed arcs as an input.

## GAPs and frozen statements

No mathematical GAP was reported or found. The two outstanding Lean proofs
concern the differential algebra and pole analysis above. The stop argument
and period closure for constant forcing are complete. The rank-zero
[interface test](../../lean-pressure/QS/Tests/ZeroHessianInterfaces.lean#L19)
uses the full periodic statement including periodic $m$, so that application
still needs the nonconstant case. No frozen change was proposed or made.

## Graph evidence

Lean: QS.PeriodicMomentRigidity_witness, commit 25551e8292d2910f6368dc52a2720704a969e08a, check passed
