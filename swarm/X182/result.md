# X182 · Rotation on regular angular bands

**Drafted for careful review.** Companions 32 and 33 are closed propositions.
Both main proofs are the assigned stubs. The two witness proofs use existing
checked examples and elementary specializations. No part of either requested
statement had to be left out. All project paths below start in
[`lean-pressure/`](../../lean-pressure/README.md).

## Common domain and conventions

Both statements quantify universally over $V,B,p,s,I$, then take the exact
premises `IsRegularBand V B p s I` and `HasAngularLeaves V B s I` of 02.
They quantify over **every** given $\Phi,K,\Psi,A,a$ satisfying
`IsRegularAngularAction`, as in the first part of 03. The regular
band suffices. Neither statement assumes a filled core, a prescribed common
chart, pressure variation, spatial analyticity or a parallel current profile.
Both apply at constant pressure, as checked
in [X164 §§1, 4](../X164/audit.md) and [the review](../X164/REVIEW.md).
The global $P'\not\equiv0$ in the older S6 setup would change the scope.

Here $B$ is smooth and nowhere zero, $p$ is smooth, and the equilibrium
satisfies $\operatorname{div}B=0$ and $(\operatorname{curl}B)\times B=\nabla p$.
The label $s$ is a smooth submersion from the open region onto a nonempty
open real interval. Its full levels are compact, connected, magnetic and
of constant pressure. Each admits a joint chart with nonconstant strength
in a primitive integral phase. The chart, waveform and integer pair can
depend on the level. The action has the primitive angular description
with consistent sign and exact stabilizer $2\pi\mathbb Z$. Its conservation
laws, smooth profiles and radial primitive are part of 02's data.
These hypotheses persist on any smaller open interval. Both results take
such an interval $D$ directly, so callers can keep their original $V,I$
and the very same action. Taking $D=I$ requires just the label's interval
conditions and reflexive inclusion.

[`QS/Defs/RotationMatch.lean`](../../lean-pressure/QS/Defs/RotationMatch.lean)
uses $R_{o,e}(x)=e\times(x-o)$, the derivative in angle at zero of
`rotatePoint o e` in [the public definition](../../lean-pressure/QS/Defs/Rotation.lean).
`MatchesRotationOn V s D K o e` is equality on **each entire**
`leaf V s t` for $t\in D$. Its callers impose $\|e\|=1$ separately.
This fixes angular speed one, with linear speed equal to distance to
the line. The period is $2\pi$ off the line. In 08 the normal selected by
the orbit is $e$ or $-e$ in the given circle description. Use that selected
normal in $R$. Moving $o$ along the line leaves the field unchanged.

## 32 · `QS.ResonantAzimuthal`

[Statement](../../lean-pressure/QS/Statements/ResonantAzimuthal.lean) ·
[English](../../lean-pressure/statements/ResonantAzimuthal.md) ·
[proof stub](../../lean-pressure/QS/Proofs/ResonantAzimuthal.lean).
Sources are [b018fce0](../../knowledge/graph/b018fce0.md),
[S6 648–730](../../rounds/R22/strategy/strategy.tex#L648),
[Q5 §§3a–b](../../rounds/R22/strategy/REVIEW.md#L48),
[the moment calculation](../../rounds/R22/strategy/review/moments.md)
and [X164 §1](../X164/audit.md#1-action-current-and-resonance).

* **The interval matters.** Require $a=0$ on every leaf of a nonempty
  connected open $D\subseteq I$. In the given regular label this means
  $B\times K=0$. In toroidal flux coordinates it is $M\iota=N$, up to
  the harmless sign of the generator in the coefficient. The coframe
  version works even when a slope ratio is unavailable. Closed magnetic
  lines with nonzero speed are a different case. At a lone zero, 03 gives
  $dp=dA=0$. However, the identity return including the transverse
  differential used in S6 656 and Q5's moment argument needs the interval.
  Nonzero $A$ follows from `no_common_zero`. Neither vacuum nor a
  constancy assumption on the initial force-free multiplier was added.
* **The sign matters.** The existential point, unit direction and nonzero
  scalar come after choosing $D$ and before quantifying over its leaves.
  Orient the line by $K$ throughout. The field formula
  $B=(c/\|R\|^2)R$ now fixes $B\cdot K=c$, so the pairing clause makes
  explicit the same constant as in S6 656 in this orientation. Reversing
  the action reverses both $e$ and $c$. Requiring $c>0$ with this choice
  would exclude the witness. The statement retains the full level image
  equality for every angle, zero curl and the full spatial differential
  $dp=0$ throughout the band.
* [`QS.ResonantAzimuthal_witness`](../../lean-pressure/QS/Statements/ResonantAzimuthal_witness.lean)
  is [proved](../../lean-pressure/QS/Proofs/ResonantAzimuthal_witness.lean).
  On the punctured resonant example of 41 use the entire label interval
  and arbitrary constant pressure. Reversal of the known vertical action
  at additive constant zero gives $K=-e_z\times x$, $\Psi=0$, $A=-1$,
  $a=0$. The zero-speed premise is reflexive for that function.

## 33 · `QS.NonzeroPairingJoin`

[Statement](../../lean-pressure/QS/Statements/NonzeroPairingJoin.lean) ·
[English](../../lean-pressure/statements/NonzeroPairingJoin.md) ·
[proof stub](../../lean-pressure/QS/Proofs/NonzeroPairingJoin.lean).
Sources are the nonzero-pairing step of
[22ddbfcd](../../knowledge/graph/22ddbfcd.md),
[S6 553–620](../../rounds/R22/strategy/strategy.tex#L553),
[Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122),
[X162 §5](../X162/geometry.md#5-from-one-circle-to-the-whole-solid)
and [X164 §4](../X164/audit.md#4-equality-with-the-actual-rotation).

* **Local scope.** Fix arbitrary $o,e$ with $\|e\|=1$,
  $D$ as above and $t_0\in D$. The pairing guard is $A(t_0)\ne0$.
  Continuity gives a smaller interval of nonzero pairing. Speed may
  vanish anywhere, including throughout $D$. No isolation, transversality
  or finite order of its zeros is assumed.
* **The known side matters.** The disjunction is outside the
  quantifiers over leaves and points. All labels below $t_0$ in $D$
  or all those above it in $D$ must give equality on their full tori.
  Both sides are nonempty by openness. A caller may shrink $D$ to the
  neighborhood of a frontier. A single torus, a patch or flat jets alone
  would change the hypothesis. The result is an open interval $E$
  containing $t_0$ inside $D$, with equality of generators on all its
  full tori for the same $o,e$. It makes no assertion beyond $E$.
* [`QS.NonzeroPairingJoin_witness`](../../lean-pressure/QS/Statements/NonzeroPairingJoin_witness.lean)
  is [proved](../../lean-pressure/QS/Proofs/NonzeroPairingJoin_witness.lean).
  At each interior label use the reversed resonant action from below
  with $e=-e_z$, and the varying-pressure example from above with
  $e=e_z$, $\Psi=-s$, $A=1$, $a=-1$ and $dp\ne0$. The centers are zero.
  These two cases check the actual oriented equalities and exercise
  both signs of the pairing. Neither needs a departure on the other side.

## Inputs and uses

* **03, 08 and 31.** Write $F=\|B\|^2$, $\lambda=(\operatorname{curl}B)\cdot B/F$ and
  $\bar\lambda$ for its mean under the action. The regular inputs match
  [03](../../lean-pressure/QS/Statements/AngularDefect.lean). In 32 use
  `zero_speed` for $dA$ and $dp$, then common $B/F$ return on the open
  band. Once the Frenet identities give constant curvature and torsion on
  each closed line, [08](../../lean-pressure/QS/Statements/ClosedFrenetCircle.lean)
  takes the arclength data, and its orbit clause takes the constant-speed
  primitive $K$ orbit. Establishing the common line across orbits belongs
  to 32's proof. In 33 the transported coefficient is
  $h_s=a(s)(\bar\lambda-\lambda)$ in $\mathcal L_K B^\flat=-h_s\,ds$.
  It remains smooth at speed zero. Strength variation and $A(t_0)\ne0$
  supply the transverse binormal on a whole $K$ circle as in Q5 §5c.
  The local estimate there first gives proportionality. Equality uses
  divergence, both least periods and continuity of sign on the patch.
  Use the flow of $B$ for magnetic time and $\Phi$ for the action of $K$.
  Flow existence and transport of $K$ by commutation are proof obligations.
  The equilibrium supplies the scalar MHD input of
  [31](../../lean-pressure/QS/Statements/MagneticTimeAnalytic.lean)
  for trajectories and the first variation in magnetic time. At nonzero
  speed, straightness in joint angles makes every magnetic trajectory meet
  the open patch of whole $K$ circles. The first variation transports $K$
  and the affine rotation is analytic along the trajectory, so equality
  extends from an open segment. On an open interval of zero speed, 32
  gives one affine generator agreeing with the given rotation on the patch.
  The remaining zero leaves use continuity. No extra hypotheses about the
  patch or the solution of the estimates enter 33.
* **35.** At an interior endpoint of a maximal open interval of equality
  choose $D$ small enough that the known half lies inside that interval.
  For $A(t_0)\ne0$ apply 33, extending the same rotation in either direction.
  At $A(t_0)=0$ the complementary proof uses 34 with flat agreement by
  smoothness from the known side. See [X155 §5](../X155/continuation.md#L169)
  and [review §6](../X155/REVIEW.md#L103). The same endpoint argument with 33 alone
  applies on any connected open interval with $A\ne0$.
* **39 and 40.** The punctured filling supplies the regular band and
  angular leaves. `HasCoreData.extended.regular` supplies exactly the
  chosen action. Smooth positive axial pairing and shrinking give a
  small interval with nonzero pairing. In [39](../X168/rotation.md#L11)
  the fitted rotation must first give equality on a true open shell.
  The transverse sheet argument uses magnetic time before 33 can apply.
  See also [X154](../X154/flat.md#L215). In [40](../X162/geometry.md#L144)
  an open interval of zero speed already gives the shell by 32. In
  either application, iterating the endpoint argument with 33 on the
  nonzero-pairing interval reaches all sufficiently small tori. Continuity
  then gives equality on the core. Two affine rotations agreeing on a
  circle agree everywhere since a nonzero difference of their skew linear
  parts could have only a one-dimensional kernel. Thus the rotation has
  the orientation selected in 08. Without a zero-speed interval, nonzero
  speeds are dense and 40 uses the other branches of the plan.
* **41–44.** From equality of generators the complete action and uniqueness
  of trajectories identify the flow with `rotatePoint`. Its spatial
  derivative is `rotateVector`. The action's label and field identities
  therefore give invariance of the specified leaves and vector equivariance.
  A reversed normal only reverses the angle parametrization. No preferred
  marking is required here. For 43, on any open resonant interval 32 gives
  zero curl and nonvanishing $B$ forces the multiplier to vanish there.
  At an isolated zero of $a$, 32 alone makes no current assertion.

## Domain and junk-value check

$R\ne0$ guards the only new division. Its squared Euclidean norm is the
squared distance to the line for unit $e$. No global angle function is
assumed. All curl and pressure derivatives are spatial derivatives in the
open domain of smoothness. In the shared definitions the regular label
has nonzero gradient everywhere in $V$, joint charts are $C^1$ on
$\mathbb R^2$, and the action is smooth on $\mathbb R\times V$. The
coframe denominator is therefore positive and all orbit and profile
derivatives have the required domains. The examples divide by
$q=x_0^2+x_1^2$, with $1/2<q<3/2$ on their solid since $(q-1)^2\le s<1/4$.
No assertion tests values of the data outside their stated domains.

## Verification and handoff

* English first at `fb30090`, propositions and witnesses at `8bd343e`,
  interface tests and wording clarification at `1b08c25`. The five
  definition and statement rows are `draft X182`. No frozen file or
  file in `lean/` changed.
* [RotationMatchInterfaces](../../lean-pressure/QS/Tests/RotationMatchInterfaces.lean)
  built. It checks 08's choice of normal, the application of 32 followed
  by 33 at a frontier in a punctured filling, the signed field formula
  and both example joins. These are type checks with the paper results
  and witnesses as arguments. They supply no proof of 32 or 33.
* `python3 lean-pressure/interfaces.py --files` examined 37 statements
  and found zero import problems. The local `check.sh blind` packet for
  the four propositions contained ten project definition files and
  those four statements only. Independent blind review remains pending.
* `SW_TIMEOUT=2400 PYTHONUNBUFFERED=1 SW_MEM_GB=4 swarm/sw lean-pressure X182 check.sh`
  passed at `1b08c25`. The check found 149 rows, 114 frozen files,
  457 project files and zero forbidden hits. It audited 7,149 declarations.
  Of the project's 57 declarations using `sorry`, the two new ones are
  `QS.ResonantAzimuthal.proof` and `QS.NonzeroPairingJoin.proof`.
  The definitions, propositions and both witness proofs use only
  `propext`, `Quot.sound` and `Classical.choice`.
* The sandbox mounted the worktree Git index read-only. The approval
  request for running the sync wrapper outside it failed. I used the
  approved Git commands for the named files on branch `X182`, checked
  the real index separately and used `swarm/sw sync X182` on a scratch
  copy of the clean index. No runs remain.
