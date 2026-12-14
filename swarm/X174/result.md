# X174 · Action on the axis and transverse Hessian ranks

**Ready for careful review.** All four companions, their four witnesses and
seven definition files are drafts. I wrote the English in `63c3609` before
the Lean in `85f309e`. The final interface tests are in `27ff557`.
The package check passes. **All eight new mathematical proofs are whole
`sorry` stubs**, including the witnesses. No mathematical result or
nonvacuity assertion has been proved in Lean by this lane.

## Statements and sources

Each name links to its statement in `lean-pressure/QS/Statements/`.
The matching theorem `QS.X.proof` is in `lean-pressure/QS/Proofs/X.lean`.
The English files start with the source and include the witnesses.

| Name | English | Main sources |
|---|---|---|
| [QS.AxialStrength](../../lean-pressure/QS/Statements/AxialStrength.lean) | [04](../../lean-pressure/statements/AxialStrength.md) | [5a3f3149](../../knowledge/graph/5a3f3149.md), [X162 §2](../X162/geometry.md#2-crossing-the-core), [Q5 §2a](../../rounds/R22/strategy/REVIEW.md#L30), [S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L732) |
| [QS.CoreActionExtension](../../lean-pressure/QS/Statements/CoreActionExtension.lean) | [05](../../lean-pressure/statements/CoreActionExtension.md) | [5a3f3149](../../knowledge/graph/5a3f3149.md), X162 §2 and [review item 2](../X162/REVIEW.md#verdicts), S6 Appendix C |
| [QS.PrimitiveRanks](../../lean-pressure/QS/Statements/PrimitiveRanks.lean) | [06](../../lean-pressure/statements/PrimitiveRanks.md) | [X162 §3](../X162/geometry.md#3-all-ranks-and-their-exact-inputs), [X164 audit](../X164/audit.md#2-the-core-and-the-two-singular-ranks), [5a3f3149](../../knowledge/graph/5a3f3149.md), [75fd8d98](../../knowledge/graph/75fd8d98.md), [fbde3d73](../../knowledge/graph/fbde3d73.md), [59416ee3](../../knowledge/graph/59416ee3.md) |
| [QS.SingularDefectBounds](../../lean-pressure/QS/Statements/SingularDefectBounds.lean) | [07](../../lean-pressure/statements/SingularDefectBounds.md) | [a2d18233](../../knowledge/graph/a2d18233.md), [X162 relative flatness](../X162/geometry.md#relative-flatness-at-a-singular-hessian) and [review](../X162/REVIEW.md#the-action-the-singular-set-and-the-disk), [X165 fields](../X165/fields.md) |

## Quantifiers, readings and interfaces

**Scope choices that affect the statements.** In all four results the outer
universal quantifiers take exactly the data and premise `IsAngularFilling`
of [41](../../lean-pressure/QS/Statements/AngularRigidity.lean). This includes
the entire punctured solid, an arbitrary nonempty open interval increasing
outward, and the leaf-by-leaf choices of charts, phase and waveform.
Constancy of pressure on each leaf suffices even at globally constant
pressure, as in [X164's review](../X164/REVIEW.md#verdicts). The older
nonconstant-pressure and fixed-input-marking readings would restrict this
scope. X165's lower-regularity variants are outside the smooth contract.

[CoreInterfaces](../../lean-pressure/QS/Tests/CoreInterfaces.lean) checks
the applications by typechecking examples with the paper propositions as
arguments. It uses no proof stubs. The earlier
[AngularInterfaces](../../lean-pressure/QS/Tests/AngularInterfaces.lean)
checks the atlas of 01, family phases and orientation against 02. In
particular, extracting a chart from each representation of 41 gives
`HasJointCharts`, and `h.angular` itself is `HasAngularLeaves`. Restricting
the equilibrium to the open punctured solid and taking `h.label` gives
`IsRegularBand`. This is all 02 needs. The tests follow the actual data
produced by 02 through the next steps.

### 04

Universally quantify over any given `IsRegularAngularAction` on
$V=U\setminus\Gamma$. There are no axial values of the generator or
speed in the conclusions. [AxialData](../../lean-pressure/QS/Defs/AxialData.lean)
uses $T=B/|B|$ and $DT\,T$. This is the arclength curvature vector of a
field line, independent of an arclength chart. The formula for $\nabla F$
also holds at zero curvature by force balance, $dp=0$ and constant axial
strength. The closed orbit supplies at least one curved point. The
quantifier on $A$ is one inner threshold for every leaf below it. An
arbitrary sign of $A$ is allowed.

### 05

The input is again any regular action on $V$. The proof can invoke 04
on it. **The extension quantifier matters.** One sign works on all of
$V$ for the flow at all real times, generator, given primitive and both
profiles. An unrelated free action would lose the angular description.
Matching the additive constant as in X162 allows exact agreement of the
signed primitives, including any initial constant. Nothing is required
of the total input functions on $\Gamma$. Only the spatial pairing,
action, generator and primitive extend. No extension of $s$, its gradient,
or the speed profile in that label is asserted.

[CoreAction](../../lean-pressure/QS/Defs/CoreAction.lean) returns
`HasCoreData`, including X172's `IsExtendedAngularAction`, the spatial
conservation laws, positive constant pairing and the axial relation
$K=(A_0/F_0)B$. The oriented data feed both halves of 03 directly,
including its zero-speed case via the nonconstant waveform on every
leaf. The X172 [referee notes](../X172/REVIEW.md#for-the-proof-lanes)
apply to either orientation.

The local product has a genuine section, exact angle fibers, invertible
differential and open image. This expresses one longitudinal winding
without choosing a preferred Boozer chart before circularity. Contracting
$z$ to zero in $X(v,z)$ exhibits a homotopy of every product orbit to
the single positive traversal of $\Gamma$. Every sufficiently small
full leaf fits inside by shrinking. In a transported longitude marking
this gives $|M|=1$. Arbitrary supplied charts need not have $|M|=1$.
The global linking convention is handled in 42. The local primitive
$\rho$ is fixed to zero on $\Gamma$ and $d\Psi=A\,d\rho$ holds across
it. The normalized trajectory is explicitly parametrized and its least
positive return time is $2\pi A$, smooth on this product. The swept-set
argument and finite-order return map of the proof are internal steps.

### 06

Quantify over any core data as returned by 05. No hypothesis on pressure
derivatives, return times, the shape of sections or the rank of the given
label enters. The projection clause works for every product based at
every core point. The product part of 05 supplies such charts.
[OrbitDisk](../../lean-pressure/QS/Defs/OrbitDisk.lean) quantifies over
the longitudinal speed $q$, projected velocity $Z$ and signed density $j$
through the statements that use them. The density has ordered slots
$F\Omega(K,X_1,X_2)$. Inserting $Y=B/F$ next gives
$\Omega(K,B,\cdot)=-d\Psi$, fixing the sign. At the center $Y=K/A_0$,
so $q(0)=1/A_0$ even without normalizing strength.

[NormalJets](../../lean-pressure/QS/Defs/NormalJets.lean) uses the
derivative of the Euclidean gradient and the real dimension of its
range. At a critical point, differentiating $d\Psi(K)=0$ makes $K$ a
kernel vector. Symmetry makes the image perpendicular to $K$, and
discarding that kernel direction leaves the rank unchanged. The
signature predicate records symmetry, the kernel condition, **one**
rank and sign for the whole core, semidefiniteness and strict normal
definiteness in rank two. This avoids choosing a frame. A pointwise
choice of sign or rank could lose the transported signature.

[RankEstimates](../../lean-pressure/QS/Defs/RankEstimates.lean) uses
a common constant after shrinking for the two differential bounds of
[Q5 §2c](../../rounds/R22/strategy/REVIEW.md#L42) and the secant estimate.
The latter compares any two points on the same small nonzero-speed
leaf. Indeed the slope obtained on opposite rays is $-A p_\Psi$,
constant on that leaf by the averaged identity of 03. The undivided
inequality includes equal strengths. Only the two differential bounds
are required at zero speed.

The [branch applications](../../rounds/R24/formalization/companions.md#the-two-singular-ranks)
are as follows. CoreInterfaces verifies the split and availability of the
data. The later companions themselves are outside this checkout's test.

* **Rank zero, 09–11.** The cubic vanishes in all spatial slots.
  Differentiating the vanishing Hessian along the core kills tangent
  slots and the ray test handles the transverse ones. The bound uses
  distance to the compact embedded orbit. In a normal tube this is
  transverse radius, so smoothness and Taylor expansion give vanishing
  through degree two for the six bounded quantities. For
  [X156's inputs](../X156/moments.md#L10) use
  $T\log |B|=BF/(2F^{3/2})$ and $T\lambda=B\lambda/\sqrt F$.
  **Return means the normal quotient.** For every primitive magnetic
  parametrization and every initial vector there exists a global
  solution of the variational equation returning modulo $B$. Linear
  ODE uniqueness identifies it with the linearized trajectory. Requiring
  the full fixed-time differential to be identity would constrain the
  longitudinal component as well. The original `IsMagneticAxis` supplies
  a parametrization, checked in the tests.
* **Ranks one and two, 12 and 17.** The sign is the same as for the
  Hessian. Strict increase on an initial interval and nonzero differential
  give the original small tori as full levels there. The profiles in
  $u=\sigma(\Psi-\Psi_0)$ have one-sided smoothness on $[0,\delta)$.
  This is the endpoint reading in X162's even-function argument.
  Use within-derivatives at zero. No values on the other side are fixed.
  For [X157](../X157/disk.md#L12) change variables by
  $u=\sigma A_0 H$. At rank one, 03 and 07 give invariant jets
  and the actual bounds below. At rank two, the definite signed label,
  the area equation and $q(0)>0$ are the starting data of
  [X162 §4](../X162/geometry.md#4-a-direct-definite-boozer-disk).
  Strength normalization in any branch can rescale $B$ by
  $F_0^{-1/2}$, $p$ by $F_0^{-1}$ and $A,a,\Psi$ by $F_0^{-1/2}$.
  Neither normalization nor a polar chart is a premise.

### 07

Assume just an extended action in the filling, in either orientation.
This supplies 03's spatial identities and both transports. At an
arbitrary critical point the same kernel argument as in 06 applies.
In particular every $a=0$ point off the axis qualifies by the separate
rank clause, including isolated and accumulating zeros.

[SingularOrbit](../../lean-pressure/QS/Defs/SingularOrbit.lean)
includes existence of a product with $q$ nonzero throughout its disk
and $D(Z/q)(0)^2=0$. The bound on $h$ and $r_h$ is independent of a
choice of product. **The order of quantifiers matters.** For each
orbit and each pair of derivative order and exponent choose an open
neighborhood containing the whole orbit and a positive constant.
Both depend on both orders. The inequality holds at every point
there, even on other critical orbits. It is relative to the actual
$d\Psi$, which can be much smaller than distance to the critical set.
Flat jets alone would lose this information.

For 12 and 15, on the rank-one core the orbit in 07 equals $\Gamma$ by
05. Compactness permits restriction to a smaller product. Bounded
derivatives of coordinate changes on a compact subdisk and one period
transfer any fixed finite family of estimates to disk and longitudinal
derivatives. For [X157's slice](../X157/constant.md#L176),
$\rho=A_0 r_h$ there denotes the fluctuation multiplier, distinct from
05's normalized primitive. Since $d\Psi=A_0 dH$, its norm along the
slice is bounded by a constant times $|H_x|+|H_y|$. This supplies the
bounds in (6), including any fixed finite number of longitudinal
derivatives. For 36 and 39 the rank-zero case supplies the analogous
bounds even at a flat primitive.

## Witnesses and internal checks

All four witness propositions are **stated and unproved**. As in the
[X172 review](../X172/REVIEW.md#for-the-proof-lanes), even an explicit
rotation has an orbit clause over every primitive representation.
This needs chart rigidity in addition to checking one adapted chart.

| Witness | Source and test |
|---|---|
| [QS.AxialStrength_witness](../../lean-pressure/QS/Statements/AxialStrength_witness.lean) | The two [41 examples](../../lean-pressure/statements/AngularRigidity.md#witnesses) with 03's actions restricted to the punctured solid. Zero speed everywhere versus nowhere-zero pressure differential. |
| [QS.CoreActionExtension_witness](../../lean-pressure/QS/Statements/CoreActionExtension_witness.lean) | The second 41 example with squared label and reversed action, following the singular relabeling test of [Q5](../../rounds/R22/strategy/REVIEW.md#L46). The new label interval is $(0,1/16)$. The input pairing is $-1$ and speed $1/(2\sqrt t)$ is unbounded. Every input constant $C$ gives oriented core value $-C$. |
| [QS.PrimitiveRanks_witness](../../lean-pressure/QS/Statements/PrimitiveRanks_witness.lean) | 41's two examples plus both [S6 rank-one examples](../../rounds/R22/strategy/strategy.tex#L972) from [X157](../X157/disk.md#physical-controls). [RankExamples](../../lean-pressure/QS/Defs/RankExamples.lean) asks for a small solid for each rank-one field and specifies the full axial Hessian as a projection. |
| [QS.SingularDefectBounds_witness](../../lean-pressure/QS/Statements/SingularDefectBounds_witness.lean) | The resonant example on the whole solid and the S6 radial example with binormal kernel and regular punctured neighborhood. These test the singular hypotheses. In the rotational examples $h=r_h=0$, as expected from 41 and the identification of the action. |

The [internal check](check_examples.py) passed [131 exact scalar identities](examples.txt)
for the cylindrical formulas. It checks force, divergence, sign of
$B\times K$, axial strength and its gradient, the Hessians and the
reversed relabeling formulas. It does not check the topology, charts,
action quantifiers or Lean elaboration of those identities.
Reproduce with `SW_CORES=0-3 SW_MEM_GB=4 swarm/sw run X174 swarm/X174/check_examples.py`.

## Domain and junk-value audit

* Spatial functions are total, with constraints on the specified open
  sets. $B,p$ are smooth throughout $U$, $B$ nowhere zero there.
  This covers curl, the force equation, $T,F,Y,\lambda$, and all
  derivatives of these fields. The same holds for $K,\Psi$ on $V$
  in 04 and the premise of 05, and on $U$ for the extended data.
  Label derivatives occur only on $V$, where $ds\ne0$. Every spatial
  differential used on a smaller closed subsolid is taken in the
  ambient open domain.
* $F_0,A_0$ are positive where inverted. $A$ is positive throughout
  each product in 05 and on the estimate neighborhood at rank zero.
  The secant bound divides only by $F$. There is no division by phase
  speed or gradient size. In 07 the product is chosen before dividing
  by its nowhere-zero $q$. All product derivatives are on the open
  cover of the unit disk. Its squared-coordinate inequality specifies
  the round disk independently of the pair type's norm.
* The Hessian has finite-dimensional real range. All spatial norms
  use `E3` or the induced operator norms. `Metric.infDist` is to the
  nonempty compact range of the closed core curve. The order-zero
  multilinear derivative has norm equal to absolute value. The
  zeroth power of zero is intentionally one. The integrals for the
  defect use smooth periodic data on compact time intervals with
  denominator $2\pi>0$. There is no subtraction in the naturals.
* For the examples of 41, $1/2<R^2<3/2$ on $U$. The square root in
  05 uses a strictly positive argument on the relabeled interval.
  In the rank-one witnesses $R^2>0$ throughout the chosen open solid,
  guarding the logarithm and inverse. All constant denominators are
  nonzero. The witnesses prescribe no derivatives of a singular label
  at a collapsed endpoint.

## Verification and limits

* `python3 lean-pressure/interfaces.py --files` examined 11 statements
  with [zero import problems](interfaces.txt). I also generated a
  comment-free packet in ignored scratch space and reread the eight
  targets with their definitions. The packet has 25 project files,
  comprising the eight statements and definitions only.
* `SW_MEM_GB=4 swarm/sw lean-pressure X174 check.sh` on the clean tree at
  `27ff557` returned [PASS](check.txt), 59 register rows, 24 frozen,
  99 files, zero forbidden hits, 1,038 declarations audited and 21
  stubs including our eight. The nine notes about absent X173 files
  concern review rows already present at `daf4229`. None is imported
  by this lane. No frozen row or file, vacuum project file, or rule changed.
* No required statement was blocked by a missing library. The proof
  arguments such as the volume estimate, return-map linearization,
  smooth endpoint construction and transport induction remain for the
  proof lanes. Period characterizations and final circle or rotation
  conclusions of the broader graph entries are outside 04–07.
* The sandbox mounted the worktree index read-only. Escalation for
  `swarm/sw sync X174` failed. I used approved Git commands on the
  real index for the named commits, then ran the sync helper with a
  scratch copy of the clean index to verify no outstanding lane changes.
