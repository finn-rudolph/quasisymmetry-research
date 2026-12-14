# X181 · Level six and the definite axis

I drafted companions 29 and 30 in the pressure project. The English
is at 4b3b79f and the Lean files, tests and register at 799d1b4.
Both main proofs and both witness proofs are named stubs. The tests
use paper propositions as explicit arguments. I found no missing
mathematical interface in this assignment.

## 29 · QS.PressureP6Rigidity

[Statement](../../lean-pressure/QS/Statements/PressureP6Rigidity.lean) ·
[English](../../lean-pressure/statements/PressureP6Rigidity.md) ·
[proof stub](../../lean-pressure/QS/Proofs/PressureP6Rigidity.lean) ·
[tests](../../lean-pressure/QS/Tests/PressureP6Interfaces.lean)

The source is [companion 29](../../rounds/R24/formalization/companions.md#the-definite-disk),
[X162 steps 3–4](../X162/proof.md#L28), [disk §4](../X162/disk.md#4-which-result-applies)
and [review 5–11](../X162/REVIEW.md#verdicts). The component results are
[b2332274](../../knowledge/graph/b2332274.md),
[dca0c785](../../knowledge/graph/dca0c785.md),
[e775be49](../../knowledge/graph/e775be49.md) and
[497c0ed0](../../knowledge/graph/497c0ed0.md).
I used [f7336e11](../../knowledge/graph/f7336e11.md) and
[X165's first review](../X165/REVIEW_1.md#verdicts) for the common
independent case.

### Scope and quantifiers

* **Meaning-changing choice of domain.** Use all real smooth data on
  every nonempty connected open arclength interval, including ℝ.
  The conclusion gives one triple of constants valid throughout the
  interval. The rows hold as functions there. Vanishing at a phase
  would lose their differential consequences, and a single Taylor
  series would miss possible smooth changes away from its center.
  Spatial closure and periodicity of the geometry are unnecessary.
* **Meaning-changing choice of transport hypotheses.** I took the
  finite consequences of 18 as specified by 19's
  [RegularOn and CompatibleOn](../../lean-pressure/QS/Defs/PressureProfiles.lean).
  There is one set of real profile coefficients and one family of
  pairs for all rows. The six slots are exactly those of degrees one
  through four with positive frequency of the right parity. Each
  obeys the signed two-phase oscillator equation. Its squared norm
  is constant by differentiation on the interval. Values at other
  indices are irrelevant. The scale is positive and the cubic gauge
  is fixed. If any tested pair is active, both shear coefficients
  vanish and one reduced rational speed governs all six slots.
  Otherwise the shear is free. The disjunction allows overlap.
  The stronger physical conclusion of an actual initial plateau
  belongs to 18. It need not be postulated on abstract finite data.
* [P6](../../lean-pressure/QS/Defs/PressureRows.lean) already includes
  Riccati. Its ten rows use the recursively updated displacements,
  with $q=2\psi$, $I_2$ multiplying $q$ and the three pressure
  coefficients taken from $p_{{\rm phys},\psi}$. In particular the
  variable-speed mean includes $\omega_\psi I$. No separate assumption
  of shifted rates, increments, a moving arc, nonzero polar norm,
  algebraicity, independence, field dimension or absent modes enters.
  I kept the requested constant-data conclusion. The argument also
  eliminates the tested pairs. It makes no assertion about a flat
  remainder off the axis.

### Application on smooth data

The first test derives the Taylor rows from the open-set identities
by local equality to zero, enumerating all four $Q$ and six $C$
columns. The next checks the whole implication to 29 under 23, 25,
26 and 28, including this Taylor step. This connects the two checks
in [X179](../X179/result.md#26-smooth-arc-and-application-at-29) and
[X180](../X180/result.md#28-four-rows-and-the-application-to-29).

| First nonzero transported degree | Allowed denominator | Use of the equations |
|---|---|---|
| One | 1 | Retain every pair in all later solves. Apply 25 and 28 at the same center. |
| Two | 1 or 2 | Keep the forced second-degree changes, both quartics and both cubic indices when allowed. The same two implications apply. |
| Three | 1 or 3 | With the lower degrees absent, use 26 on the smooth interval. Both cubic modes may occur together at denominator one. |
| Four, later, flat or absent | No further restriction needed by 23 | Apply 23 with particular lower degrees. It allows both quartics and free shear, so this includes varying transform. |

For the first two rows, at any real center where a pair is active,
28 uses the Riccati series and the four full rows
$Q_2,C_{32},Q_3,C_{43}$. It returns algebraicity of the curvature
series over the clock $u=\exp(il/g)$. This uses the second conclusion
of 28, which incorporates the change from $\xi=\exp(i|n|l)$ by
$\xi^h=u^{|p_*|}$. The same pair is active through four, so 25
gives transcendence over that very field. Repeating pointwise
gives absence on the interval. This argument uses Taylor series
before fractions and requires no convergence of those series.
It works at either sign of $n$ and does not require a nonzero
cosine at the center. The zero-norm qualification in
[X180's review](../X180/REVIEW.md#the-zero-norm-clause) adds no premise.

For degree three, 19 gives the particular residual
$C_{43}^{\rm part}=(a_{31}-3a_{33})/5$ because the full row is zero.
The distinct nonzero frequencies prevent cancellation of a present
pair throughout an interval. The analytic subarc reduction, real
zero-norm alternative and constant Taylor curvature case belong to
the proof of 26. Its smooth conclusion feeds 23 on the original
interval, including turns and stationary subarcs. No inference from
formal constancy at one point to smooth constancy is needed.

### Witnesses and guards

[QS.PressureP6Rigidity_witness](../../lean-pressure/QS/Statements/PressureP6Rigidity_witness.lean)
has an [unproved stub](../../lean-pressure/QS/Proofs/PressureP6Rigidity_witness.lean).
The [X87 control](../X87/helix.txt) has $k=\tau=n=\mathrm{pp}=1$,
$I_2=2$, $\sigma=0$, $B_{03}=0$, $j_2=1/4$, $j_4=-4235/32$,
and no transported pairs. Set $g=1$, which plays no role in these
particular rows. This meets the full hypotheses and tests why
torsion need not vanish locally. The witness of 23 alone leaves
$g$ and the cubic gauge unspecified. Use its concrete helix with
those choices. For a moving example with real transport,
[X164's matched P5 conic](../X164/controls.md#the-two-tests-on-one-conic)
at $gn=1/2$ has the quadratic pair active, zero first pressure
derivative and nonzero next coefficient. Add both unit quartic
pairs. The test projects this part directly from the witness of 25.
These are finite equations only. I did not rerun the eliminations.

Open-set smoothness protects the ambient arclength derivatives of
all participating coefficients, including earlier solved shapes.
The bound from 19 is $3(m-1)+1$ derivatives for a returned row,
at most 13. Global polynomial support can contain terms zero on
the interval, whose derivatives there are also zero. The guards
$k>0$, $n\ne0$ protect Riccati, radial inversion and the binormal
pivot $m(m-1)nk$ for $2\le m\le5$. The remaining denominators are
positive integers, a positive exponent increment or the positive
reduced denominator. Strength inversion is truncated about one.
Column indices satisfy $i<m$, strength exponents split a degree
with $j\le m$, and $(j-m)/2$ in a harmonic is exact by the slot
condition. The Taylor test divides by nonzero factorials and uses
$g>0$. No pressure coefficient or pair component is inverted.

## 30 · QS.DefiniteCircle

[Statement](../../lean-pressure/QS/Statements/DefiniteCircle.lean) ·
[English](../../lean-pressure/statements/DefiniteCircle.md) ·
[proof stub](../../lean-pressure/QS/Proofs/DefiniteCircle.lean) ·
[tests](../../lean-pressure/QS/Tests/DefiniteCircleInterfaces.lean)

I used the circularity step of [9bf982ee](../../knowledge/graph/9bf982ee.md)
with [75fd8d98](../../knowledge/graph/75fd8d98.md),
[X162 steps 3–4](../X162/proof.md#L28),
[geometry §§3–4](../X162/geometry.md#3-all-ranks-and-their-exact-inputs),
[review](../X162/REVIEW.md#verdicts), [force-free item 3](../X162/force_free.md)
and [X164 audit §3](../X164/audit.md#3-the-definite-case-and-all-rational-plateaus)
and [review](../X164/REVIEW.md#verdicts).

### Scope and quantifiers

* **Meaning-changing hypotheses.** The input is any angular filling
  in 41's sense and any oriented core data from 05 with rank two
  in 06. Take the Hessian of the action primitive. Its tangent
  kernel and common sign make the ambient rank the transverse rank.
  Either sign is permitted with $A_0>0$. Requiring a definite
  pressure Hessian or imposing any core order on the supplied
  regular label would lose cases.
* I used the reviewed pressure scope, which removes the global
  pressure-nonconstancy assumption in the opening of X162/proof.
  One may give the joint angle chart, primitive phase and nonconstant
  strength waveform separately on each full regular leaf. The
  regular action data already include compatibility with all
  representations. There is no assumed smooth choice of chart
  origins at the core, no irrationality and no prescribed current
  profile. Constant pressure makes the particular radial term zero.
  The entire centered coefficient is then transported, so every
  permitted pair must still be tested.
* The output quantifies one physical center, unit normal, curvature
  and once-around arclength curve, as in 16 and the geometric
  conjunct of 11. The orientation of the parametrization follows
  $B$. The plane normal can have either sign. The equality of sets
  covers the whole circle. Identification of the signed rotation
  with the generator on the core can use the second clause of 08
  as in [X173](../X173/result.md#applications). Propagation to the
  solid is outside 30.

### From a filling to 29 and back

1. The same hypotheses feed 17, including the actual $s,I,\Phi,K,\Psi$
   and sign. It gives positive field and length scales $b_0,d$,
   a normalized equilibrium disk and coverage of the original core
   under dilation. No disk existence or finite approximation is
   assumed in 30.
2. Use 18 on this disk to choose a possibly smaller gauged disk.
   The phase shift fixes the zero vector and the longitudinal shift
   satisfies $V(0)=0$, so the axis parametrizations agree pointwise.
   Apply 19 to the gauged disk. Its first clause gives the radial
   split of 18 and the physical rows for **one and the same** family.
   There is no need to identify two separately chosen families.
   The split justifies the rational alternative by an actual initial
   plateau when a finite jet is present. Accumulating plateaus
   without an initial one allow a flat difference.
3. Project regularity, compatibility and P6 from
   [HasPressureRows](../../lean-pressure/QS/Defs/PhysicalPressureRows.lean).
   These are all the data 29 uses on the nonempty connected real
   line. Curvature and torsion are definitionally the Frenet
   quantities of that disk's axis. Apply 08 to the smooth closed
   unit-speed curve with positive curvature. It supplies zero
   torsion, the full circle and the once-around period. The tests
   check this chain, the physical circle under inverse dilation,
   the axial field equation at zero, and the common output from
   06 followed by 11, 16 or 30.
4. The proof lane still needs the arclength rescaling. At $z=0$,
   $S=1$ and $W=X_l$, so $\gamma'=B'(\gamma)$ for the normalized
   axis. The physical curve $\eta(l)=d^{-1}\gamma(dl)$ has period
   $2\pi g/d$, image $\Gamma$ and velocity $B(\eta(l))/b_0$.
   Here $b_0^2=F_0$ identifies this with the unit tangent. The
   half-open period maps bijectively under $l\mapsto dl$.
   The normal and binormal compose with that map, and both
   curvature and torsion acquire the factor $d$. No reflection
   enters this scaling. These identities give the requested
   physical curvature $dk$ and zero torsion.

The derivatives in the core data are taken on open sets of
smoothness. The lifted joint charts are only used to first order.
The label gradient in their density is nonzero on every regular
leaf. The arclength output has three derivatives and positive
curvature, so the normal and signed torsion are defined. All
spatial norms are Euclidean. Nonvanishing of $B$ and positivity of
$F_0,b_0,d,g,k$ protect the tangent, generator, changes of units,
period and radius. Profile derivatives in 19 use right jets at
zero. There is no division by a pressure derivative.

### Constant-pressure witness

[QS.DefiniteCircle_witness](../../lean-pressure/QS/Statements/DefiniteCircle_witness.lean)
uses [DefiniteExample](../../lean-pressure/QS/Defs/DefiniteExample.lean)
and has an [unproved stub](../../lean-pressure/QS/Proofs/DefiniteCircle_witness.lean).
I chose the analytic control of [X165](../X165/rough.md#construction),
[review §2](../X165/REVIEW.md#2-a-direct-check-of-the-rough-examples),
with both the perturbation and pressure slope zero and $C=1$.
The two signs are related by reflection. Doubling lengths and
quadrupling field strength gives $s(y)=16\psi_0(y/2)$, radius two,
$F_0=16$ and $A_0=8$. Here are internal checks for the proof lane.

* Put $t=R^2$. On $U$, $24-4t>0$ and $(t-4)^2<1/4$, so
  $7/2<t<9/2$ and $64-96s>40$. The test checks positivity for
  both division and square root. The unrestricted functions away
  from $U$ are immaterial. The meridian variables
  $(t-4,\sqrt{24-4t}\,z)$ map this tube to the open disk of radius
  $1/2$, with $s$ its squared radius. Thus the regular levels are
  nested and shrink to the given core. The two transverse Hessian
  entries of $s$ are $32,16$.
* The cylindrical operator $4t\partial_{tt}+\partial_{zz}$ applied
  to $s$ gives $8t+48-8t=48$. With $A A_s=-48$ and
  $\Psi=\epsilon s$ one gets $\operatorname{div}B=0$,
  $\operatorname{curl}B=(48\epsilon/A)B$ and $B\times K=\nabla\Psi$.
  On the axis $B=2K$ and $\partial_R|B|^2=-16$. At $s=h>0$ the
  two values on $z=0$ differ by the denominators $4\pm\sqrt h$
  in the English formula. Thus the strength varies on every torus.
* To check the joint angles, write the two leaf forms of 41 as
  $b=f(u)\,du+A\,d\phi$ and $c=j(u)\,du+\epsilon\,d\phi$ in meridian
  and azimuthal angles. Their determinant $\epsilon f-Aj$ has fixed
  nonzero sign. With bars denoting $u$-means, take
  $\theta'=(\epsilon f-Aj)/(\epsilon\bar f-A\bar j)$ and shift
  $\phi$ by a periodic function of derivative
  $(j-\bar j\theta')/\epsilon$. Both rows become constant and the
  strength depends on $\theta$ alone. In any joint representation
  the constant pairings make $K$ a constant translation. Freeness
  and nonconstant strength identify the primitive kernel direction
  up to sign, locally constant in a smooth family with fixed phase.
  The universal action clauses still require proof in Lean.

The final interface tests also apply 30 to 17's varying-pressure
witness at either sign.

## Checks and handoff

* `python3 lean-pressure/interfaces.py --files` examined 35 companions
  and found zero import problems. The scratch blind packet from
  `check.sh blind` contained the four propositions and 21 definition
  files only. No proof, data, library or test module enters these
  statements. The independent blind review remains for the referee.
* `SW_MEM_GB=4 swarm/sw lean-pressure X181 check.sh` passed at
  799d1b4 with 135 rows, 109 frozen files, 393 project files,
  zero forbidden hits and 5,748 declarations checked. The four
  new stubs are among 58 declarations using `sorry`. The new
  definition and statement files use only permitted standard
  axioms. Both test modules built. No frozen file or file under
  `lean/` changed. The full scope of both assigned propositions
  could be stated.
* The sandbox mounted the worktree index read-only. Direct sync
  could not stage the notes and the approval request to run the
  wrapper outside the sandbox failed. I used preapproved Git
  commands for named files, verified the real index separately
  and used `swarm/sw sync X181` on a scratch copy of the already
  clean index. All commits are on the X181 worktree branch.
