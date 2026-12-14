# X184 · Formal rotation and the binormal tests

Drafted [36–38](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests)
in the pressure project. All three main proofs are whole-theorem `sorry`
stubs as assigned. No part of these statements was omitted. This is
an internal check of the translation. Independent review is pending.

## Common scope and quantifiers

For **every** [angular filling](../../lean-pressure/statements/AngularRigidity.md#angular-fillings)
and **every** [oriented core data set](../../lean-pressure/statements/CoreActionExtension.md#core-data)
on it, take **any** description of the given axis by a circle of center
$o$, unit normal $e$ and radius $r>0$. The axis is the entire circle.
These implications apply independently of whether 11, 16, 30 or a
separate hypothesis supplied that circle.

* **Scope change from X154's brief.** I allow globally constant pressure.
  [X162, force-free supplement item 4](../X162/force_free.md#L18),
  [X164, audit §§1 and 4](../X164/audit.md#4-equality-with-the-actual-rotation)
  and [review](../X164/REVIEW.md#L62) check this extension. Pressure
  remains smooth and constant on each prescribed leaf. The joint charts
  and nonconstant strength are required on every regular torus. As in
  [X162 §1](../X162/geometry.md#1-the-regular-interval), a phase supplied
  separately on each leaf has a fixed primitive line in a transported
  marking. The given action already has the orbit and orientation
  conditions of 02, including on closed-line tori.
* Use the outputs of 05 **after** its simultaneous sign choice on the
  action, generator, primitive and both profiles. The spatial pairing
  $B\cdot K$ equals $A_0>0$ on $\Gamma$ and $A(s)$ off it. Positivity
  in a small tube follows by continuity. It may vanish elsewhere.
  `HasCoreData` includes the free action, preservation laws and critical
  primitive. As in 06, no separately chosen section is imposed.
  [The free-action slice lemma](../../lean-pressure/QS/Proofs/CoreActionSlice.lean#L260)
  supplies a product through any core point in a neighborhood of the
  whole orbit. This also follows directly from the second output of 05.
  Companion 06 works for every such product.
* The convention of [32–35](../../lean-pressure/QS/Defs/RotationMatch.lean)
  is $R_{o,e}(x)=e\times(x-o)$ with unit **angular** speed. Its period
  off the fixed line is $2\pi$. Its linear speed on the circle is $r$.
  At a core point $x$, $\eta(v)=\Phi_v x$ covers $\Gamma$ by 05.
  The action law and freeness give period $2\pi$ and injectivity on
  the half-open turn. Its nonzero speed is $A_0/\sqrt{F_0}$. Thus the
  second clause of [08](../../lean-pressure/QS/Statements/ClosedFrenetCircle.lean)
  supplies equality in value with exactly one of the two orientations.
  The waveform may have smaller period.

## 36 · QS.FormalRotation

[English](../../lean-pressure/statements/FormalRotation.md) ·
[statement](../../lean-pressure/QS/Statements/FormalRotation.lean) ·
[stub](../../lean-pressure/QS/Proofs/FormalRotation.lean).
Sources [809fb40f](../../knowledge/graph/809fb40f.md),
[X154, circle (80)–(83)](../X154/circle.md) and
[review §1](../X154/REVIEW.md#1-angular-input-and-the-first-possible-departure).

* **Meaning-changing branch choice.** X154 handles an open zero-speed
  band separately. I used the specific dense case requested in 36 for
  both conclusions. [DenseNonzeroSpeedNearCore](../../lean-pressure/QS/Defs/CoreRotation.lean)
  asks for some $t_0\in I$ such that every nonempty open interval in
  $I\cap(-\infty,t_0)$ meets $\{a\ne0\}$. The initial interval is
  nonempty since $I$ is open. This permits zeros and rational plateaus.
  Accumulation of nonzero speeds at the inner end alone would be
  insufficient. There is no density condition outside that interval.
  Because $\nabla\Psi=a(s)\nabla s$ and the regular label is a submersion
  onto $I$, this is equivalent to density of the noncritical locus on
  some punctured inner tube. Local sections lift arbitrarily close
  labels and inverse images of nonempty open intervals are nonempty
  and open.
* **Meaning-changing orientation and jets.** The supplied geometric
  normal may have either sign. The conclusion chooses one $n=\pm e$
  before quantifying over points and orders. The frozen
  [MatchesRotationToAllOrders](../../lean-pressure/QS/Defs/RotationJets.lean)
  uses real ambient derivatives of $K-R_{o,n}$ for all natural orders,
  including zero. X154's transverse coefficients vanish as functions of
  longitude, so their longitudinal derivatives vanish too. A smooth
  change of frame or local coordinates preserves this statement. No
  value or derivative of $K-R$ is assumed. The jets by themselves
  do not imply equality off the core for smooth functions.
* X154's $n$ in (80) is the **scalar** `currentDefect B Φ`
  of [03](../../lean-pressure/QS/Defs/ActionAverage.lean), written $h$
  here to distinguish it from the unit normal. Its full jet vanishes
  separately. Using $a h$, the fluctuating covector or the weighted
  primitive would change the assertion. Apply 03 on the extended action
  for smoothness, $Bh=0$, zero mean and
  $\mathcal L_K B^\flat=-h\,d\Psi$. Commutation and the Killing property
  of $R$ give (80). There is no initial current profile or irrationality
  hypothesis. At critical points of rank at most one, 07 also gives each
  jet by taking power one in the relative bound.
* [QS.FormalRotation_witness](../../lean-pressure/QS/Statements/FormalRotation_witness.lean)
  uses the [05 witness](../../lean-pressure/QS/Proofs/CoreActionExtension_witness.lean)
  at all $p_0,C$. The squared label has speed $-1/(2\sqrt t)$,
  unbounded below, and the normal is supplied opposite to the rotation.
  [The elementary proof](../../lean-pressure/QS/Proofs/FormalRotation_witness.lean)
  checks density and the reversal of the bound.

## 37 · QS.BinormalTraceRotation

[English](../../lean-pressure/statements/BinormalTraceRotation.md) ·
[statement](../../lean-pressure/QS/Statements/BinormalTraceRotation.lean) ·
[stub](../../lean-pressure/QS/Proofs/BinormalTraceRotation.lean).
Sources [809fb40f](../../knowledge/graph/809fb40f.md),
[X154, continuation §§1–4](../X154/continuation.md) and
[review §2](../X154/REVIEW.md#2-independent-derivation-of-the-trace-test).

* **Meaning-changing input to 37 and 38.** Both take the agreement of
  $K$ with a **specified** rotation to all orders along $\Gamma$, as
  in [X154's verdicts](../X154/REVIEW.md#verdicts). Companion 36 is one
  way of producing that agreement. Neither the speed hypothesis nor the
  second conclusion about $h$ is needed again. This preserves the
  independent smooth continuation implication.
* Order zero and positive axial pairing give
  $T=B/|B|=e\times(x-o)/r$. Then $N=(o-x)/r$ and $L=T\times N=e$.
  Consequently the test uses $e$ directly. The operator
  $H_x=D(\nabla\Psi)(x)$ is [primitiveHessian](../../lean-pressure/QS/Defs/NormalJets.lean).
  **Point quantifier.** Display (1) of X154 says “on $\Gamma$”.
  The following paragraph and the review explicitly allow **one**
  point with $e\cdot H_x e\ne0$. The first jet of $B$ is carried by
  rotations because $[R,B]=[R-K,B]$ is flat and $R$ flows along
  the circle. Differentiating $B\times K$ transports the test. No
  definiteness guard is imposed.
* [QS.BinormalTraceRotation_witness](../../lean-pressure/QS/Statements/BinormalTraceRotation_witness.lean)
  and [its proof](../../lean-pressure/QS/Proofs/BinormalTraceRotation_witness.lean)
  use both the definite varying-pressure example of 41 and the vertical
  rank-one example of 06. Their entries are $-2$ and $1$ everywhere.
  The definite case and vertical entry are separated from the chart
  construction in the proof file.

## 38 · QS.BinormalKernelRotation

[English](../../lean-pressure/statements/BinormalKernelRotation.md) ·
[statement](../../lean-pressure/QS/Statements/BinormalKernelRotation.lean) ·
[stub](../../lean-pressure/QS/Proofs/BinormalKernelRotation.lean).
Sources [809fb40f](../../knowledge/graph/809fb40f.md),
[X154, rank one (13)–(17)](../X154/rank_one.md),
[brief](../X154/BRIEF.md#local-question) and
[review §3](../X154/REVIEW.md#3-the-remaining-rank-one-case).

* **Meaning-changing kernel test.** Require rank one and $H_x e=0$
  at **every** point of $\Gamma$. The Hessian is symmetric and kills
  the tangent since $\nabla\Psi$ vanishes all along the circle. Its
  ambient rank is therefore the transverse rank and the normal kernel
  is exactly $\mathbb R e$. Merely testing a zero diagonal entry would
  admit rank zero. The sign of the remaining eigenvalue is unrestricted.
  Companion 06 gives the signed regular primitive on the punctured
  inner tube needed for X154's compact sublevels. The $h$ in that
  sublevel argument denotes $\pm(\Psi-\Psi_0)$, distinct from the
  current defect of 36. There is no finite-order requirement in the
  null direction.
* [14](../../lean-pressure/statements/BinormalMixedRigidity.md) and
  [15](../../lean-pressure/statements/BinormalSliceRigidity.md) address
  the earlier inference of constant curvature and torsion in case L,
  splitting on the mixed cubic of the normalized disk. Here a physical
  circle is already given. The kernel is that of the physical action
  primitive on its normal plane. No mixed cubic or normalized disk is
  required. The conclusion concerns the actual generator.
* [QS.BinormalKernelRotation_witness](../../lean-pressure/QS/Statements/BinormalKernelRotation_witness.lean)
  uses the radial rank-one example of 06. [Its proof](../../lean-pressure/QS/Proofs/BinormalKernelRotation_witness.lean)
  isolates the kernel check, using the projection onto the radial line
  and $x\cdot e_z=0$ on the horizontal unit circle.

## Handoff to 39 and 40

The [plan](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests)
and [X162 §5](../X162/geometry.md#5-from-one-circle-to-the-whole-solid)
give two possible starts for 40.

1. Shrink to labels below some $t_*$ with $A>0$. If the density condition
   fails, there is a nonempty open interval of $a=0$ below **any** such
   cutoff. Apply 32 to the regular data of 05 there. Companion 33 at
   endpoints propagates that same rotation in the connected inner band
   of positive pairing. Continuity gives the core values, where three
   noncollinear points identify the affine field with the rotation of
   08. This uses neither 34 nor 35.
2. In the dense case, 36 gives the normal $n$ and flat agreement. Changing
   $e$ to $n$ preserves the geometric circle. Apply 37 if any binormal
   entry is nonzero. Otherwise 06 rules out rank two, since $n$ is a
   nonzero normal vector. For rank one, semidefiniteness makes a zero
   diagonal entry a kernel direction. Indeed the signed quadratic form
   on $n+t v$ has a minimum at $t=0$ for every $v$, so $v\cdot H_x n=0$.
   Thus 38 applies. Only rank zero remains for 39, whose inputs can
   include the same circle and `MatchesRotationToAllOrders`. The
   common rank comes from 06 and the relative defect bounds from 07.
   Neither a nonzero quartic nor flatness of the primitive is required
   for this last branch.

**Locality.** [MatchesRotationNearCore](../../lean-pressure/QS/Defs/CoreRotation.lean)
means equality with the *input* rotation on one open $W$ between
$\Gamma$ and $U$. There is no prescribed width or global conclusion.
Both 37 and 38 give this same output, also suitable for 39. By shrinking,
some `inside U Γ s t₀` lies in $W$. Keeping the core and all levels
strictly below $t_0$ gives a saturated open tube. Away from $\Gamma$
this follows from continuity of $s$ on the open complement. At $\Gamma$
use the interior of the enclosed set at any lower label in $I$. This
is enough for 40 and gives an open band for 35 in the later assembly.

**Shared proof material.** For [39's fitted orbit](../X168/orbit.md#notation-and-inputs)
as well as 37–38, keep [X154 (2)–(7)](../X154/continuation.md#1-the-two-variations)
in a proof module for an arbitrary fixed unit rotation $R_*$. Use
$H=p+F/2$, $D=B\cdot\nabla$, $U_*=(B\cdot R_*/A)K-R_*$,
$V_*=[R_*,B]=DB\,R_*-DR_*\,B$, $u=U_*H$ and $d=Du$.
Here $A$ is the spatial pairing and $dH=dF/2\ne0$ on the core
even at constant pressure. The identities need only local $A\ne0$,
independently of how $R_*$ was selected. In 39 the fit varies between
orbits but is held fixed during spatial differentiation. In 37–38 use
the original rotation. The fifth derivative trace estimate of 37
requires its nonzero binormal test. It cannot be reused as an input
to 38 or 39. The [implementation plan](../../rounds/R24/formalization/implementation.md#definitions-and-dependency-audit)
keeps the variations, estimates and continuation arguments internal.

[CoreRotationInterfaces](../../lean-pressure/QS/Tests/CoreRotationInterfaces.lean)
checks the failed-density interval, choice of normal, order-zero
consequences, applications of 37 and 38, shrinking to an initial band,
and the witnesses. The paper results are explicit inputs. The tests
leave the rank split, propagation and proof of 39 to the proof lanes.

## Domain and junk-value audit

* All spatial norms and derivatives are Euclidean over the reals.
  The fields and primitive are smooth on open $U$ containing $\Gamma$.
  The rotation is affine. The origin of the transverse disk introduces
  no singular coordinates in the tests. Order zero of `iteratedFDeriv`
  evaluates on the empty tuple. Rank is the dimension of the image of
  a linear map on a finite-dimensional real space.
* The current coefficient divides by $F>0$. Action paths remain in
  $U$, so the scalar period integral has smooth integrand over a
  compact interval and nonzero period. Smoothness of the actual mean
  is supplied by 03. The axial divisions in 05 use $F_0>0$ and
  $B\ne0$. The coframe divides by $|\nabla s|^2>0$ only on the regular
  band. No value of the label on $\Gamma$ or of a profile outside its
  interval enters these tests.
  Neither $A$ nor $a$ is inverted by the new statements.
* In 36's witness the square root and reciprocal are used for
  $0<t<1/16$. In both varying-field tests $1/2<q<3/2$ follows from
  $(q-1)^2\le s<1/4$ in the original label. In the rank-one fillings
  $q>0$ on their open domains by `HasRankOneFilling`, including where
  the logarithm and derivatives of the radial primitive are evaluated.
  Other divisors are nonzero numerals. There is no natural subtraction.

## Verification and remaining dependencies

* English first in `26e3329`, precise quotation link in `5402f7d`.
  Lean files and seven draft register rows in `8faf92f`, interface
  tests in `a2a1196`. No change to `lean/` or any frozen file.
* `python3 lean-pressure/interfaces.py --files` examined 42 statements,
  zero import problems. The blind packet for the six new statements
  contained those six and 17 definitions. It had no tests, proofs or
  certificate inputs.
* The initial two-thread check hit the 4 GiB cap in existing modules
  `PressureQuarticStagePvL` and `PressureQuarticStagePuL`.
  `LEAN_NUM_THREADS=1 PYTHONUNBUFFERED=1 SW_TIMEOUT=3200 SW_MEM_GB=4 swarm/sw lean-pressure X184 check.sh`
  then **passed** with the same Lean sources. It checked 168 register
  rows, 124 frozen files, 540 project files, zero forbidden hits and
  8,619 declarations. There were 58 direct `sorry` declarations
  project-wide, including the three new main stubs.
* All new definitions and statement propositions use only the standard
  axioms. The same holds for the [elementary rotation checks](../../lean-pressure/QS/Proofs/CoreRotationBasics.lean)
  and the complete **36 witness**. In **37**, `definite` and
  `vertical_entry` are proved. In **38**, `radial_kernel` is
  proved. The full witnesses of 37 and 38 still depend respectively
  on `QS.CoreExample.meridian_vertical` and `rotChart_vertical`,
  and `QS.CoreExample.meridian_radial` and `rotChart_radial`.
  These are [the existing chart obligations](../../lean-pressure/QS/Proofs/CoreExampleControlsGeo.lean#L294)
  assigned to [M228](../M228/BRIEF.md). No new witness holes were added.
* The sandbox mounted the worktree Git index read-only for the sync
  wrapper. Its escalation request failed. I committed the named files
  with approved Git commands on the assigned X184 branch, checked the
  real index and ran `swarm/sw sync X184` on a scratch copy of the
  clean index.
