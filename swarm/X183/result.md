# X183 · Continuation on regular angular bands

Companions 34 and 35 are drafted in `lean-pressure/`. Both witnesses have
elementary Lean proofs using earlier examples. The two main proofs are
whole-theorem `sorry` stubs as assigned. No part of either requested
statement was omitted. Independent blind review is pending.

## Common hypotheses and quantifiers

Both use exactly the prefix of [33](../../lean-pressure/QS/Statements/NonzeroPairingJoin.lean).
For **every** regular band $(V,B,p,s,I)$ with angular leaves, take
**any** action $(\Phi,K,\Psi,A,a)$ of [02](../../lean-pressure/QS/Defs/AngularAction.lean).
Thus these results apply to the action produced by 02 or the oriented
extension of 05, without invoking an existence theorem in a definition.
There is no axis in the hypotheses.

* $s(V)=I$ is a nonempty connected open real interval. Every full level
  is compact and connected. A local product about a level follows by
  flowing along $\nabla s/|\nabla s|^2$ for a common short time by
  compactness. Each transported compact torus is open in its new level
  by local inversion and closed by compactness, hence fills that level.
  This gives the local nesting and saturated collars used by the proofs.
* Each label has its own joint chart, primitive phase and nonconstant
  waveform. X155's fixed helicity is in a transported marking. [X162
  §1](../X162/geometry.md#1-the-regular-interval) and 01 give this from
  separate choices. The action already has a consistent orientation,
  all orbit descriptions and least period $2\pi$. No smooth chart
  family, irrational density or current profile is an extra hypothesis.
* **Scope change from older sources.** Global pressure nonconstancy in
  X155's round is dropped per [X164 §4](../X164/audit.md#4-equality-with-the-actual-rotation)
  and [review](../X164/REVIEW.md#verdicts). Pressure need only be smooth
  and constant on each leaf. Transverse sections give smooth local
  profiles. No proof here needs pressure as a coordinate.
* For every $o,e\in\mathbb R^3$ with $|e|=1$, the field is exactly
  $R(x)=e\times(x-o)$. This is unit angular speed with sign in $e$.
  In 35 equality on an open shell forces this normalization by the
  least period anyway. Translation of $o$ along the line gives the
  same field. No new point, direction or sign is chosen in the conclusion.

## 34 · QS.ZeroPairingJoin

[Statement](../../lean-pressure/QS/Statements/ZeroPairingJoin.lean),
[English](../../lean-pressure/statements/ZeroPairingJoin.md),
[stub](../../lean-pressure/QS/Proofs/ZeroPairingJoin.lean).
Sources [776ed0e6](../../knowledge/graph/776ed0e6.md),
[X155 §§1–5](../X155/continuation.md), [determinant](../X155/determinant.md),
[geometry](../X155/geometry.md) and [review §§1–5](../X155/REVIEW.md#independent-checks-of-the-proofs).

* **Meaning-changing choice.** X155 opens with a known side, then proves
  the flat version specified by 34. [MatchesRotationToAllOrders](../../lean-pressure/QS/Defs/RotationJets.lean)
  asks for the vanishing of the full real multilinear derivative of
  $K-R$ at every order at every point of the joining torus. Order zero
  gives the value. Tangential derivatives alone, jets of the restrictions,
  flatness of $A$, and agreement on just one orbit would not supply this.
  No side of known equality is required.
* For any nonempty open subinterval $D\subseteq I$ and any $t_0\in D$
  with $A(t_0)=0$, the conclusion gives one open interval $E$ with
  $t_0\in E\subseteq D$ and equality on all full levels there. Openness
  includes both sides. Taking $D=I$ recovers the unrestricted collar
  and intersection with $D$ gives the stated local version.
* The action gives $a(t_0)\ne0$, hence locally $\Psi$ regularly relabels
  $s$ and both $p$ and $A$ have smooth profiles in $\Psi$. Freeness and
  order zero keep the torus off the rotation line. Neither $A'$ nor
  any finite jet of $A$ has to be nonzero. Flat zeros, accumulation,
  intervals and $A\equiv0$ are included.
* [03](../../lean-pressure/QS/Statements/AngularDefect.lean) supplies
  $\mathcal L_K B^\flat=-h\,d\Psi$ and $Bh=0$ with
  $h=\bar\lambda-\lambda$. Commutation gives the strain identity in
  X155. The equilibrium supplies scalar MHD for [31](../../lean-pressure/QS/Statements/MagneticTimeAnalytic.lean).
  At the join magnetic time parametrizes meridians with nonvanishing
  speed. The reviewed finite-order argument concerns the **determinant
  coefficient** $a_{21}$, with flux order at most ten on a dense open
  set and some finite mixed derivative at each point. It is internal
  to the proof, as are the rotational reference and the mode estimates.
  No uniform bound of ten at exceptional points or optional sharpening
  to eight is assumed.
* [QS.ZeroPairingJoin_witness](../../lean-pressure/QS/Statements/ZeroPairingJoin_witness.lean)
  is [proved](../../lean-pressure/QS/Proofs/ZeroPairingJoin_witness.lean).
  The poloidal field of 02 on $U\setminus\Gamma$ has $dp\ne0$,
  $A\equiv0$, $a=-1$. For every $p_0$ and every joining level in
  $D=I=(0,1/4)$ the difference from the positive vertical rotation
  is the zero function. This field vanishes on the omitted circle.

## 35 · QS.PropagateRotation

[Statement](../../lean-pressure/QS/Statements/PropagateRotation.lean),
[English](../../lean-pressure/statements/PropagateRotation.md),
[stub](../../lean-pressure/QS/Proofs/PropagateRotation.lean).
Sources [22ddbfcd](../../knowledge/graph/22ddbfcd.md),
[X155 §5](../X155/continuation.md#5-consequence-for-question-1) and
[review §6](../X155/REVIEW.md#6-the-interval-and-the-axis),
[X162 §5](../X162/geometry.md#5-from-one-circle-to-the-whole-solid)
and [review item 13](../X162/REVIEW.md#verdicts).

* **Meaning-changing choices.** An open shell is the union of **full**
  levels over a nonempty open interval $D\subseteq I$. A patch, a single
  level or formal agreement at a core would give different premises.
  For each such $D$, equality of generators there implies equality for
  all $t\in I$ with the **input** $o,e$. This is equivalent to assuming
  some such $D$ for fixed $o,e$. A separate choice of axis or orientation
  on each torus would lose the conclusion. The result stops at the ends
  of the angular hypotheses.
* `IsRotationSymmetry V ∅ B s I o e` reuses the [public rotation
  predicate](../../lean-pressure/QS/Defs/Rotation.lean). No points are
  removed from $V$. For every real angle it gives set equality for $V$
  and each $S_t$, and $B(T_v x)=Q_v B(x)$ on $V$. This spells out the
  graph's preservation clause. Domain preservation also follows by union
  of the given tori. The free action exists for all times. Once $K=R$,
  uniqueness identifies its paths with $T_v$ and spatial differentiation
  on the open band gives $Q_v$. Leaf and field invariance then apply.
* At an interior endpoint of the maximal open interval of equality, a
  small $D$ has its lower or upper half in the known interval. Every
  point of the endpoint torus is approached from that side by a local
  section of $s$. All derivatives vanish on the open side and are
  continuous, giving the flatness required by 34. If $A(t_0)\ne0$,
  [33](../X182/REVIEW.md) uses the known half directly, including at
  $a(t_0)=0$. Either collar extends the same equality. No decomposition
  of either zero set is needed. [32](../../lean-pressure/statements/ResonantAzimuthal.md)
  supplies a starting shell on an open zero-speed interval. An isolated
  zero of $a$ alone supplies no such shell.
* [QS.PropagateRotation_witness](../../lean-pressure/QS/Statements/PropagateRotation_witness.lean)
  is [proved](../../lean-pressure/QS/Proofs/PropagateRotation_witness.lean).
  Take $D=(1/16,3/16)$ strictly inside $(0,1/4)$, with tori below and
  above it. Test the poloidal action of 02 and the reversed resonant
  action of 32 ($A=-1$, $a=0$, $p=p_0$) for arbitrary $p_0$. These
  exercise both orientations and both extreme zero sets. The examples
  agree globally, as 35 predicts.

## Public applications and independence

I checked the [plan](../../rounds/R24/formalization/companions.md#public-results)
against the public statements and their four proof files. At this revision
all four proofs are stubs. The following checks concern the planned
applications. No public statement imports 35.

* **39 and 40** can use 33 alone at the endpoints of a shell in the
  small nonzero-pairing interval, using 32 for a resonant shell. Keep
  the interval argument for this case available below 35. The frozen
  33 and its dependencies are untouched. Neither 34 nor 35 assumes a
  circle theorem or any rank test.
* **41** restricts the equilibrium to $V=U\setminus\Gamma$ and takes
  `fill.label`, `fill.angular` and `core.extended.regular` from the
  oriented data of 05. Use the unit normal selected by $K$ on the
  circle, reversing a geometric normal if necessary. The planned open
  tube of 40 contains an inner subsolid by shrinking, hence an open
  interval of full regular tori. Applying 35 and retaining the core
  equality gives $K=R$ on $U$. To finish 41, identify the extended flow
  on the core as well by uniqueness. The core orbit and the field identity
  of 05 give the remaining domain and vector identities. No value of
  the label on the core is used.
* **42** takes the resulting circle and full finite symmetry. Its
  universal marking conclusion still requires its own proof for any
  circle and normal satisfying 41. **43** needs the internal identification
  of $K$ with the same rotation. For a force-free multiplier, invariance
  of curl gives $K\lambda=0$ while divergence gives $B\lambda=0$.
  These directions span a leaf when $a\ne0$, even at $A=0$. On open
  zero-speed intervals 32 gives zero current. The other zero leaves
  use continuity, and transverse sections give smoothness in $s$.
  **44** uses 41–43 with one filling and the same circle, as checked in
  [PressureInterfaces](../../lean-pressure/QS/Tests/PressureInterfaces.lean).
* [PropagationInterfaces](../../lean-pressure/QS/Tests/PropagationInterfaces.lean)
  checks the zeroth jet, the common endpoint conclusion, 32 into 35,
  both witnesses, the tube application and combination with the core
  identities for 41–42. The endpoint jets, tube and finite core identities
  are explicit inputs where needed. These tests do not discharge those
  mathematical obligations.

## Domain and mechanical checks

All derivatives are ambient over $\mathbb R$. The action generator is
smooth on open $V$ and $R$ is affine, so all iterated derivatives of the
difference on a leaf are genuine. The predicate for flatness is used only
in this setting. The fields and label are smooth on $V$, charts are $C^1$
on the angle plane, and the action and radial primitive have the indicated
open domains. The norm is Euclidean. The coframe denominator
$|\nabla s|^2$ is positive. The examples divide by $q$ only where
$(q-1)^2\le s<1/4$, hence $1/2<q<3/2$, and by fixed nonzero numerals.
The field at a rotated point is used together with preservation of its
domain. No inverse of a vanishing profile, root, logarithm, infinite sum
or natural-number subtraction enters the new predicates.

* English first in `d137cb3`, Lean and five register rows in `a8ca96c`,
  interface tests in `caeaa5d`. No change to `lean/` or to frozen rows.
* `python3 lean-pressure/interfaces.py --files` examined 39 statements
  with zero import problems. A local `check.sh blind` for all four new
  propositions contained those four and eleven definition files only.
* `SW_TIMEOUT=2400 PYTHONUNBUFFERED=1 SW_MEM_GB=4 swarm/sw lean-pressure X183 check.sh`
  passed at `caeaa5d`. It checked 154 register rows, 119 frozen hashes,
  486 project files, zero forbidden hits and 7,570 declarations. Of 55
  project declarations using `sorry`, the new ones are the two requested
  main stubs. The definition, statements and both witness proofs use
  only `propext`, `Classical.choice` and `Quot.sound`.
* The sandbox mounted the worktree Git index read-only and the request
  to run the sync wrapper outside it failed. I committed the named files
  with approved Git commands on the assigned X183 branch, checked the
  real index separately and ran `swarm/sw sync X183` with a scratch copy
  of the clean index.
