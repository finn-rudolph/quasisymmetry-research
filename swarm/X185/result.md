# X185 · From a circular core to a local rotation

Both careful statements are drafted for blind review in `lean-pressure/`.
The two main proofs are whole-proof `sorry` stubs as assigned. The
resonant example for 39 and both examples for 40 are proved. The signed
quartic test for 39 reduces to the open witness of 09.

## Statements and sources

| Lean name and file | English | Source and scope |
|---|---|---|
| [`QS.ZeroHessianRotation`](../../lean-pressure/QS/Statements/ZeroHessianRotation.lean) | [39](../../lean-pressure/statements/ZeroHessianRotation.md) | [809fb40f](../../knowledge/graph/809fb40f.md), [X154, zero Hessian](../X154/zero_hessian.md#conclusion), [review and verdict 7](../X154/REVIEW.md#verdicts), [audit §6](../X154/review/flat_audit.md#6-finite-order-changes). Use the smooth specialization of the [alternative evidence for b8cd0d0d](../../knowledge/graph/b8cd0d0d.md), [X168 review](../X168/REVIEW.md#separate-proofs-and-limitations) and [variants](../X168/review/variants.md). |
| [`QS.CircleRotation`](../../lean-pressure/QS/Statements/CircleRotation.lean) | [40](../../lean-pressure/statements/CircleRotation.md) | [809fb40f](../../knowledge/graph/809fb40f.md), [X162, geometry §5](../X162/geometry.md#5-from-one-circle-to-the-whole-solid), [review item 12](../X162/REVIEW.md#verdicts), [X154 review, items 1–2](../X154/REVIEW.md#L515). The local implication stops at a saturated open tube. |

The [companion register](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests)
separates the local result from regular propagation. Each proof file has
the corresponding name under [QS/Proofs](../../lean-pressure/QS/Proofs/).
The statements need no new definition. All their project imports are
frozen definitions.

### Quantifiers and choices that affect meaning

* **Scope for both.** Fix any `IsAngularFilling`, then **any**
  `HasCoreData` for the same $U,\Gamma,B,p,s,I$. These are exactly the
  physical data of 41 and the oriented data output by 05. There is one
  smooth action, generator and spatial primitive on the solid. Profiles
  $A,a$ are specified on the open interval $I$ alone. Additive constants
  of the primitive are unrestricted. The action has least period $2\pi$,
  the pairing on the core is positive, and the core is a whole orbit.
  The hypotheses retain a joint chart, primitive pair and nonconstant
  strength waveform **per torus**, with no supplied family or common marking.
  01–02 and the orbit clauses justify the older fixed-marking convention.
* **Pressure.** X154's original round and the main part of X162 require
  globally nonconstant pressure. This would exclude the resonant witness.
  I used the larger scope explicitly checked in [X162's supplement](../X162/force_free.md),
  [X164 §§1,4](../X164/audit.md) and [its review](../X164/REVIEW.md#verdicts).
  Pressure is constant on each level and may be constant on the entire solid.
  Neither a current profile nor a restriction on field-line closure is supplied.
* **39 takes formal agreement.** X168 starts with a circle and obtains
  finite agreement internally. For the smooth implication I took the cut
  in X154, [its audit](../X154/review/flat_audit.md) and companions 37–38.
  For each given circle $o,e,r$, all derivatives of $K-R_{o,e}$ vanish
  at every point of $\Gamma$, including the value. This hypothesis matters
  to the local statement. It selects the sign of the given $e$ and is
  supplied by 36 on the dense branch. The conclusion keeps $o,e$ fixed on
  **one** open neighborhood of the entire core. There is no density or
  defect premise. The separate proof of circularity, finite
  differentiability thresholds and continuation up to a pairing zero are
  outside this cut.
* **39 uses the canonical primitive.** The rank is zero at every point
  of the core. The symmetric $D(\nabla\Psi)$ kills the tangent because
  $\nabla\Psi=0$ on the curve. Thus `primitiveRank`, the dimension of
  the range in real Euclidean three-space, is the transverse rank. Zero
  rank is equivalent to a zero Hessian. Neither the arbitrary label nor
  the pressure replaces $\Psi$. A nonzero quartic, later first term,
  flatness or local constancy is allowed.
* **40 takes only a geometric circle beyond the common data.** Quantify
  over every $o,e,r$ presenting that circle. Choose one $n=e$ or $-e$,
  then one inner cutoff $t_0\in I$. Requiring $n=e$ for both presentations
  would be false. `Set.EqOn` on $\Gamma$ fixes the sign uniquely since
  $|n\times(x-o)|=r>0$ there. `MatchesRotationOn` uses that same field
  on each full leaf of $D=I\cap(-\infty,t_0)$. The companion spells out
  `IsBandInterval I D` and openness of $\Gamma\cup\{x\in U\setminus
  \Gamma:s(x)<t_0\}$. No core value of $s$ is read. No claim is made
  about a prescribed width or the whole solid.

### Why 39 needs no further hypotheses

This is an input audit for the proof lane. I used [X168, orbit](../X168/orbit.md),
[amplitude](../X168/amplitude.md) and [rotation](../X168/rotation.md),
with $m=16$ in the reviewed 28-derivative argument. It applies at smooth
regularity. The following are internal steps, never assumptions of 39.

1. **Core normalization and the low orders.** The pairing is positive
   near the core by continuity. On the core $|K|=A_0/\sqrt{F_0}=r$.
   In coordinates $(x-o)/r$ use $B/\sqrt{F_0}$, $K/r$, $p/F_0$ and
   $(\Psi-\Psi_0)/(r^2\sqrt{F_0})$. This preserves the cross-product
   and force equations in the new units. Companion 06 supplies the
   vanishing cubic and $|dp|+|dA|\le C|d\Psi|$, including speed zeros.
   Thus $d\Psi,dp,dA$ are of order at least three in core distance.
   In $B=(AK+K\times\nabla\Psi)/|K|^2$, agreement of $K$ gives the
   azimuthal vacuum model through order two. The cubic field terms may
   survive. Commutation and invariance give rotational core jets to
   every order. [X154 §3](../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model)
   checks exactly which leading coefficients still agree.
2. **Strain and variations.** Apply 03 on the extension in `HasCoreData`.
   For any fixed rigid rotation $R_*$, the strain contracted with $B$
   is $\mathcal L_K B^\flat=-h\,d\Psi$, annihilates $B$ and is transported
   by $B$. Companion 07 applies at a critical orbit of rank zero. It
   supplies a local product and bounds each required derivative of $h$
   by any chosen power of $|d\Psi|$. No `HasCoreProducts` premise is
   needed. The total pressure $H=p+F/2$ has nonzero normal derivative
   on the core by the axial data. Hence the Frenet frame and
   $U_*=(B\cdot R_*/A)K-R_*$, $V_*=[R_*,B]=DB\,R_*-DR_*\,B$
   are regular on a small tube. Use [X154 (2)–(7)](../X154/continuation.md#1-the-two-variations)
   and [(48)–(59)](../X154/flat_frame.md). These equations precede
   the nonzero binormal trace test of 37, which does not apply here.
3. **Fitted orbits.** The two translations and two tilts of the line
   remove the first radial and vertical harmonics by the [four real
   equations](../X154/cylindrical.md#L61). Hold this fit fixed under
   spatial differentiation. Write $d=|\nabla\Psi|$ and
   $S=d+|\nabla^2\Psi|$ to distinguish X168's size from the label.
   The winding and differentiated period identities control the
   parallel part and means. In particular differentiating along $B$
   first uses $D\Phi_t\,B=B\circ\Phi_t$. The transported strain removes
   the limiting nonzero modes, allowing real cubic direction ratios.
   For the orbit jet norms of X168, (O5) gives $M_6\le C S^2 M_8$.
   This gives the fitted error through five derivatives and suffices
   with 07 for the differentiated [(73)–(75)](../X154/flat.md#transverse-derivative-facts).
   The stronger induction [(39)](../X154/flat_orbit.md) is unnecessary.
4. **Support points.** In the absence of a rotational shell in the
   small positive-pairing tube, 32 excludes a zero-speed interval.
   With $J$ the angular mean of the parallel current coefficient and
   $x=(1/F-1)/2$, 03 gives $J=-A_\Psi-Ap_\Psi/F$ at nonzero speed.
   Two sections with different strengths exist locally by the regular
   label and nonconstant waveform. They define smooth coefficients of
   $J=J_0(s)+J_1(s)x$ across speed zeros by density. For constant
   pressure $J_1=0$ is allowed. In [X154 (43)–(47a)](../X154/flat_record.md)
   the sign in (44) is $A(J-h)$ with $h$ the defect of 03.
   The fitted bound on $K\cdot\operatorname{curl}K$ and 07 give (45)
   with error $O(d+S^2)$, sufficient for the two support estimates.
   At nonisolated speed zeros $a=a'=0$ gives $S=0$ since $d\Psi=a\,ds$.
   Then (45) gives $J=0$. Isolated zeros do not affect the integration.
   Use [the changed selection](../X154/zero_hessian.md#2-selection-of-critical-points).
   Agreement through two gives quadratic decay of $J$ in distance,
   hence of $j(w)=\max_{\rm leaf}|J|$ in width $w$ by the opposite
   secant. The fourth-power bound on a ray suffices for zero initial
   slope. Maximizing $j(w)/w$ on shrinking intervals gives (R1),
   including $BH=0$, $0<d=o(S)$, $|\nabla J|/S\to\infty$ and the
   weaker but sufficient $|J_1|=O(|\nabla J|)$.
5. **Critical arcs.** Smooth equilibrium supplies the scalar equations
   of 31 for magnetic trajectories and first variations. Strength
   squared along a trajectory is analytic in time as the squared speed.
   When $a\ne0$ the trajectory winds around the action quotient and
   samples a nonconstant waveform, even for closed lines. Thus critical
   points have finite order. The implicit graph and Baire argument
   of [X154](../X154/flat_record.md#the-maximizing-sequence) gives a critical arc.
   If $M_{16}=0$ on every lifted orbit of an arc, recovery through
   second order fixes the same affine rotation along a connected
   transverse sheet. The [two variations](../X154/flat.md#selecting-the-circles) vanish there. Their equations
   and magnetic-time analyticity then give a rotational shell
   ([X165 §5](../X165/singular.md#5-critical-arcs-and-the-transverse-sheet)).
   This justifies selecting an orbit with $M_{16}>0$.
6. **Actual shear.** In (O6)–(O8) retain both real trace coefficients
   from [X154 (65), (67)](../X154/flat_modes.md) and estimate the product
   involving $k$ without requiring $k\ne0$. The gain per degree is the
   square of $a_*=\max|\lambda|$, where
   $\lambda=(N+iL)\cdot\nabla_{N+iL} B$. This differs in definition from the
   label speed $a$. The gain at degree 16 using one further degree
   gives $a_*>0$. X168's (A1) uses the [fixed-plane reduction](../X154/flat_dispersion.md)
   on degrees 15–17 with an error of order at most 14 in the variation
   jets. Include $M_{16}^2$ in the point selection (R3). Differentiate
   the complex identity only where $\lambda\chi\ne0$ for amplitude
   $\chi$. Closedness in (R4) gives $dG=\mathcal L_K f+\iota_K dT_*$.
   The bound $|\nabla^2G|\le CS/a_*^2$ permits arbitrarily small shear.
   The differentiated trace identities give (R8). For $E=|\nabla\lambda|$
   one has $E/S\to\infty$, and (R9) forces
   $|\nabla^2J(L,L)|\gtrsim E^3/(dS)$ against $O(E+ES/d)$ by the
   affine law. This is the contradiction in X168 §3. No high frequency
   selection or power lower bound for the shear enters the hypotheses.

### 40, the speed alternatives and the application in 41

1. **Inputs.** Apply 02 to `fill.band` and `fill.angular`, then 05.
   Keep its chosen orientation throughout, including the profiles
   $\epsilon A,\epsilon a$. In the application in 41, each of 11, 16
   and 30 supplies `IsAxisCircle Γ o e κ⁻¹`. The extra current
   conclusion of 11 and the Frenet parametrizations are unnecessary.
   The local implication in 40 uses none of those three theorems.
2. **Positive pairing.** On the core the orbit $v\mapsto\Phi_v(x)$
   has full range, least period $2\pi$ and constant speed
   $A_0/\sqrt{F_0}$. Thus the second part of 08 identifies that
   speed with $r$ and selects a unique signed normal. By continuity
   of the spatial pairing and `fill.shrinking`, choose an inner interval
   $I_*=I\cap(-\infty,t_*)$ with $A>0$ throughout.
3. **Zero-speed intervals.** If some nonempty open interval inside
   $I_*$ has $a\equiv0$, 32 gives a single unit rotation on that shell.
   The same argument starts with any rotational shell in 39.
   At any internal endpoint of the maximal interval of equality in
   $I_*$, shrink an open interval around the endpoint so that one side
   already has equality. Companion 33 extends it across the endpoint
   since $A\ne0$ there, with either speed. Thus equality holds on
   every level in $I_*$. It extends to $\Gamma$ by continuity since
   the inner tube is open and the circle has empty interior. Two
   affine rotation fields equal on a circle coincide everywhere.
   Their skew linear difference kills two independent chords and
   thus vanishes. This identifies the rotation with the one from 08,
   or with the fixed one of 39. The argument needs neither 34 nor 35.
4. **Density.** If no such interval exists in $I_*$, every nonempty
   open subinterval meets $a\ne0$. This gives `DenseNonzeroSpeedNearCore`
   with cutoff $t_*$. Its negation gives an open zero interval below
   **every** proposed cutoff. Isolated or accumulating zeros alone
   do not give the interval premise of 32. A band of closed magnetic
   lines can have nonzero speed. By 36 take the signed normal $n$
   with formal equality. By 06 the rank and sign are common. A
   nonzero entry $\langle n,H_x n\rangle$ at any core point for
   $H_x=D(\nabla\Psi)(x)$ gives 37. If all these entries vanish,
   rank two is impossible by definiteness since $n\perp K(x)$.
   In rank one semidefiniteness implies $H_x n=0$ by testing
   $n+tv$ for both signs of $t$, giving 38. In rank zero use 39.
5. **Saturation.** For the neighborhood from 37, 38 or 39 apply
   `fill.shrinking` to put `inside U Γ s t₀` in it. For either branch
   the strict lower interval at the chosen cutoff is open, order
   connected and nonempty as $I$ is an open interval. The corresponding
   tube is open off the core by continuity there. At the core it
   contains `inside` at a smaller label, whose interior contains
   $\Gamma$ by `fill.enclosed`. The level union agrees with the strict
   sublevel off the core by `fill.label.image_eq`.
6. **Output.** Use `fill.band`, `fill.angular`, `core.extended.regular`,
   $|n|=1$, the interval and the shell from 40 in 35. This yields
   equality on every regular level and `IsRotationSymmetry (U \ Γ) ∅ B s I o n`.
   Companion 40 gives the missing equality on $\Gamma$. Rotation
   preserves that circle and carries its tangent field
   $B=(F_0/A_0)K$ equivariantly. Taking the union gives exactly the
   domain, field and level assertions of 41 for $o,n,r$.

### Witnesses and domain audit

* [`QS.ZeroHessianRotation_witness`](../../lean-pressure/QS/Statements/ZeroHessianRotation_witness.lean)
  is proved from the resonant family of 11 with arbitrary $b>0$,
  pressure and additive constant. This realizes all assumptions of 39
  at zero speed with identically zero Hessian.
* [`QS.ZeroHessianRotation_witness_quartic`](../../lean-pressure/QS/Statements/ZeroHessianRotation_witness_quartic.lean)
  takes both signs of the quartic in X154 (87) as in 09. Each has
  nonzero speed $2\epsilon t$ tending to zero. For each core point,
  choose $a_1=0,b_1=\kappa$ in the quartic of 09, giving $u=0,v=1$
  and fourth derivative $24\epsilon$ in that direction. Curvature is
  positive by `data.curvature_pos`. The [reduction](../../lean-pressure/QS/Proofs/ZeroHessianRotation_witness_quartic.lean)
  typechecks. The construction remains open in `QS.ZeroHessianMoments_witness.proof`,
  the only unfinished dependency of this reduction.
* [`QS.CircleRotation_witness`](../../lean-pressure/QS/Statements/CircleRotation_witness.lean)
  is proved for every pressure offset for both examples of 41, speeds
  $0$ and $-1$. Both have generator about `north` and present the
  circle with normal `-north` to exercise the sign choice.

All functions are total. Conditions use field and action data on
the open solid, regular label on the open punctured solid, and profiles
on the open label interval. Their smoothness there justifies `gradient`,
`fderiv` and every order of `iteratedFDeriv`, including at the core
for the generator and primitive. Order zero recovers the value.
The curve and individual lifted joint charts are $C^1$, sufficient
for their stated derivatives. All norms are genuine norms on the
specified spaces and the Hessian range is finite dimensional.
The joint chart lies in the regular region with $|\nabla s|^2>0$.
The field never vanishes, $F_0,A_0>0$, and angular time has period
$2\pi>0$. Means used via 03 integrate continuous functions over that
compact interval. No inverse of $a$ occurs. In the two explicit
fillings $s<1/4$ forces $1/2<q<3/2$ for $q=R_c^2$. The quartic
witness assumes $q>0$ and smooth $v$ on its whole open solid.
Numerical denominators are nonzero. Off-domain field values,
derivatives there and off-domain chart extension values have no
effect. The statements use no root, logarithm or natural subtraction.

### Checks and handoff

* English first in `41416a7`, encoding in `2e0cc18` and wording
  clarification in `e9fe79f`. Five draft rows. No change to a frozen
  file or to `lean/`. Both requested implications fit with existing
  definitions. Nothing had to be left unstated.
* `python3 lean-pressure/interfaces.py --files` found zero import
  problems across 44 paper statements. Companions 39 and 40 reach
  14 and 11 frozen definition modules respectively. Neither reaches
  proof code, data, or a circularity statement.
* `swarm/sw lean-pressure X185 check.sh` passed with 173 rows,
  131 frozen, zero forbidden hits and a successful full build and
  axiom audit under the project allowance for unfinished proofs.
  [CircleRotationInterfaces](../../lean-pressure/QS/Tests/CircleRotationInterfaces.lean)
  checks 03 and 07 on the input of 39, the orientation from 36 plus
  the rank field from 06 into 39, both witnesses for 39, and 40 into
  35 with the same signed circle and both examples. These are conditional
  applications. See also the adjacent tests `CoreRotationInterfaces`,
  `RotationMatchInterfaces` and `PropagationInterfaces` for the
  speed split, collars and adjoining the core.
* The sandbox mounts the worktree index read-only. I used approved
  Git commands for the commits and `swarm/sw sync X185` with a copy
  of the clean index to check the lane. The direct sync attempt
  could not create the index lock and its escalation was unavailable.
