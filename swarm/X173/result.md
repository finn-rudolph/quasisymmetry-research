# X173 · Closed curves, periodic moments and magnetic time

**Draft for careful review.** I wrote the [English statements](../../lean-pressure/statements/)
at `7e8930c`, the Lean interfaces at `e0c31ba`, `6358cf5` and `263d0b8`,
and the application checks at `89a5610`. All three companions and their
three witnesses have named whole-proof `sorry` stubs in the corresponding
[QS/Proofs](../../lean-pressure/QS/Proofs/) files. The brief reserves the
mathematical proofs for Opus. The checks below use the paper claims as
explicit arguments. I could state all requested objects.

The scope is the [smooth proof plan](../../rounds/R24/formalization/README.md),
including the [constant-pressure case](../X164/audit.md) accepted in
[X164 review, filling items 1–6](../X164/REVIEW.md#verdicts) and
[X162 review](../X162/REVIEW.md#pressure-current-and-the-physical-tests).
None of these three results requires spatial analyticity, pressure variation
or the existence of an angular filling.

## 08 · [QS.ClosedFrenetCircle](../../lean-pressure/QS/Statements/ClosedFrenetCircle.lean)

[English](../../lean-pressure/statements/ClosedFrenetCircle.md) ·
[definitions](../../lean-pressure/QS/Defs/Frenet.lean) ·
[9bf982ee](../../knowledge/graph/9bf982ee.md),
[X162, geometry §§3 and 5](../X162/geometry.md#3-all-ranks-and-their-exact-inputs),
[overview p. 5](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex#L340),
[X162 review](../X162/REVIEW.md#from-the-circle-to-the-given-solid).

**Scope choices.** I used classical $C^3$ arclength curves so the Frenet
torsion is defined pointwise. All physical uses have smooth curves.
“Closed” in the first conjunct means any positive period of the whole
parametrization. Requiring injectivity here would restrict the claim.
The supplied $P$ can count several turns. The additional one-turn
conclusion uses injectivity on $[0,P)$ exactly as in the embedded case
of the [companion register](../../rounds/R24/formalization/companions.md#L28).
It gives $P=2\pi/\kappa$ and bijectivity on that interval.

For every such curve and every pair of constants $\kappa,\tau$ the
claim uses $T=\gamma'$, $k=|T'|$, $N=T'/k$, $L=T\times N$ and
$\tau_f=N'\cdot L$. The ambient norm and inner product are Euclidean on
`E3`. Unit speed guarantees regularity. $k\equiv\kappa>0$ guards both
inverses and the period formula. The $C^3$ hypothesis and positivity
make $N$ differentiable everywhere. The conclusion gives $\tau=0$,
one center and one binormal for all parameters, and the exact range
equality of the frozen [IsAxisCircle](../../lean-pressure/QS/Defs/Rotation.lean).
Pairing $\tau T+\kappa L$ with total displacement is a proof step.

The internal corollary is a separate universally quantified conjunct
so a caller can start with any already identified circle. Its $C^1$
orbit has the frozen [IsClosedCurve](../../lean-pressure/QS/Defs/Curves.lean)
conditions with period $2\pi$. Its speed $c$ is constant and necessarily
positive. The field is evaluated only on the orbit, which covers the
given circle. The sign of the normal is selected once for the entire
circle. The order $n\times(x-o)$ agrees with the derivative of Rodrigues
rotation in the frozen convention. The conclusion $c=r$ concerns linear
speed. The angular speed has magnitude one. Periodicity alone would
allow a larger integer speed. Equality of derivatives of the two fields
on the core is outside this corollary.

### Applications

The [Frenet checks](../../lean-pressure/QS/Tests/FrenetInterfaces.lean)
extract the circle in the physical set convention and apply the corollary
to an orbit of a free action. They take the geometric inputs as given.

* In 11, 16 and 30 the magnetic orbit of 41 is an embedded periodic
  trajectory. Smoothness upgrades the $C^1$ curve by its ODE. With
  constant speed $b_0>0$ from 04, the arclength curve is
  $\gamma(s)=\gamma_B(s/b_0)$ with period $b_0 P_B$ and the same range.
  Companion 05 supplies positive curvature. For 11 the outputs of
  09–10 give $k'=0$, $\tau=\lambda/2$ with $\lambda$ constant
  ([X156, step 3](../X156/result.md#L65)). Thus closure also gives
  $\lambda=0$ there.
* For 16, [X157](../X157/REVIEW.md#L19) treats the transverse kernel
  and both binormal cases. Constant $k,\tau$ feed 08. The zero mixed
  cubic needs the actual slice argument before concluding circularity.
  For 30, [X162, proof §§3–4](../X162/proof.md#L29) excludes early
  transport and supplies constant $k,\tau$ in the surviving branch.
  Reflection may reverse torsion and changing length units rescales
  both invariants. These preserve constancy and positive curvature.
  Closure is applied to the actual periodic spatial curve, never to
  formal Taylor data.
* In 32, [S6 Appendix B](../../rounds/R22/strategy/strategy.tex#L648)
  supplies closed lines, positive curvature, and constant $k,\tau$
  on each arclength line. A common axis for the family still needs
  the subsequent frame identities. In 36 and 40, $K=A_0 B/F$ on the
  circular core with $A_0$ and $F=|B|^2$ constant and nonzero.
  Hence a $K$ orbit covers it at constant speed $|A_0|/b_0$.
  Freeness gives exactly the required half-open injectivity and
  period. This is the value agreement in [X154, setup](../X154/circle.md#setup).

**[QS.ClosedFrenetCircle_witness](../../lean-pressure/QS/Statements/ClosedFrenetCircle_witness.lean),
unproved.** Internally checked by differentiating the radius-two
parametrization. Its tangent is $(-\sin(s/2),\cos(s/2),0)$, its normal
points inward and the binormal is vertical. The periods $4\pi$ and
$8\pi$ test one and two turns. The clockwise orbit uses speed two
and selects the negative vertical normal.

## 10 · [QS.PeriodicMomentRigidity](../../lean-pressure/QS/Statements/PeriodicMomentRigidity.lean)

[English](../../lean-pressure/statements/PeriodicMomentRigidity.md) ·
[definitions](../../lean-pressure/QS/Defs/Moments.lean) ·
[68049543](../../knowledge/graph/68049543.md),
[X156, rigidity §1 and §5](../X156/rigidity.md#1-statement),
[X156 review, verdict 5](../X156/REVIEW.md#verdicts).

**Scope choices.** [Companion 10](../../rounds/R24/formalization/companions.md#L34)
selects the periodic assertion of the graph entry. All four smooth real
functions are on $\mathbb R$ with one common positive period $L$,
including $m$ itself. Allowing secular drift of $m$ would invalidate
the last integral in [§5](../X156/rigidity.md#constant-polynomial-and-period-closure).
The stronger local result for nonconstant forcing belongs to the
proof. The expressions `Moments.r`, `S`, `G` and `T` can be used
separately from the periodic system. In particular 15 has
$m'=1+2y/w$ and needs the [changed algebra](../X157/constant.md#L65)
and the slice argument. It cannot invoke 10 directly.

Every $E>0$ and every real $g,\lambda,C,\alpha,\beta,p_0,\ldots,p_3$
are quantified before the implication. The two constants subtracted
are independent inputs. Periodicity forces them to be the respective
means. Neither the physical expression for $g$ nor a degree, sign,
pole or noncancellation condition is assumed. Stops $r=0$ and vanishing
forcing are allowed. With $w>0$ everywhere, division by $w$ and
$(w^{-1})^2$ are safe. The other denominators are fixed positive
numerals. The expressions differentiated are smooth, including $S'$
inside $\mathcal T$. The rows use $S''$ and $\mathcal T'$ with
ordinary real derivatives. This costs up to three derivatives of
$x,y$. There is no division by $r$, $x$, $y$ or a derivative.

### Inputs from 09

I checked [X156, moments (1)–(8)](../X156/moments.md),
[the review derivation](../X156/REVIEW.md#L53) and
[the corrected trace](../../rounds/R22/strategy/review/moments.md#third-jets).
After unit-strength normalization take $w=k^2$, $x=k'/k$,
$y=\tau-\lambda/2$, $m=-s_c$. Smooth positive curvature and the
periodic Frenet frame give smooth periodic $w,x,y$ in axial arclength.
The transverse variation has conserved $u=ka_1$, $v=b_1/k+mu$.
Identity of the transverse linear return gives zero increment of
$m$ over that very period, so $2y/w$ has a smooth periodic primitive $m$.
Also $w'=2wx$. The constant $E=x^2+y^2+w/4$ is positive.

In the notation of that paper, $V=kL_f$, $W=N_f/k$, $Z=W-mV$,
and $\lambda,\gamma=W\lambda,V^2\lambda,ZV\lambda$ are constant
on the core. The required specialization is
$$
 g=2E^2-\lambda^2E/2,\quad C=\lambda-\gamma/2,\quad
 (\alpha,\beta)=(V^2\lambda,ZV\lambda)/8,\quad
 (p_0,p_1,p_2,p_3)=\tfrac3{A_0}(b_4,c_4,d_4,e_4).
$$
Here $A_0\ne0$. The binomial quartic coefficients in (7) give
$-24/A_0$ before division by $-8$ in the two identities from (6).
The $S''$ row uses indices $1,2,3$ and the $\mathcal T'$ row uses
$0,1,2$. These hold also for flat primitive or constant pressure by
[X164, audit §2](../X164/audit.md#2-the-core-and-the-two-singular-ranks).
The [Lean checks](../../lean-pressure/QS/Tests/MomentInterfaces.lean)
specialize the interface with this dictionary, assuming 09's output.
They leave the derivation of those equations to 09.

**[QS.PeriodicMomentRigidity_witness](../../lean-pressure/QS/Statements/PeriodicMomentRigidity_witness.lean),
unproved.** The stationary family has $w=4E>0$, $x=y=0$, $m=h$
constant. Thus $S=0$ and $\mathcal T$ is constant. The witness
assigns both means for all real forcing coefficients. The second Lean
check specializes this statement at unit curvature and $h=1$, with
$(p_0,p_1,p_2,p_3)=(-6,4,-3,3)$ and $(\alpha,\beta)=(4,-4)$.
This checks the signs and tests simultaneous nonzero subtractions
as in [X156 review §2](../X156/REVIEW.md#2-controls-and-the-pilot).
Realizing arbitrary stationary data as an equilibrium is outside 10.

## 31 · [QS.MagneticTimeAnalytic](../../lean-pressure/QS/Statements/MagneticTimeAnalytic.lean)

[English](../../lean-pressure/statements/MagneticTimeAnalytic.md) ·
[definitions](../../lean-pressure/QS/Defs/MagneticTime.lean) ·
[6102a54e](../../knowledge/graph/6102a54e.md),
[S6 lines 622–646](../../rounds/R22/strategy/strategy.tex#L622),
[Q5 §5d](../../rounds/R22/strategy/REVIEW.md#L129).

**Scope choices.** S6's global target imposes a nonvanishing field in
a solid torus. [Companion 31](../../rounds/R24/formalization/companions.md#L108)
and Q5's separate time assertion apply to any smooth Euclidean scalar
MHD equilibrium. I included field zeros. Neither incompressibility nor
the gradient acceleration used by the proof divides by strength.
The frozen `IsEquilibrium` would exclude zeros, so `IsScalarMHD` records
the open domain, both smoothness conditions, divergence and force
equation alone. Pressure can be constant. Real spatial derivatives in
curl, divergence and gradient are taken on this open set.

* For **every** trajectory in $U$ on a nonempty open real interval,
  the first conclusion gives real analyticity there directly.
  Mathlib's `IsIntegralCurveOn` uses a derivative within the interval,
  equivalent to the ordinary derivative at every point by openness.
  The velocity is $B$ itself. No flow hypothesis is needed here.
* For **every** smooth local flow, **every** initial point with a
  nonempty time fiber and **every** time in that fiber, the second
  conclusion is `AnalyticAt ℝ` of the operator-valued curve
  $t\mapsto D_x\Phi_t(x)$. The input $x$ is fixed. The derivative
  acts on all spatial directions. Analyticity just of the velocity
  along a field line would lose this information.
* The domain $D$ of time and initial point is open. Every nonempty
  fiber is an open interval containing zero with initial value $x$.
  The whole trajectory lies in $U$, so in particular $x\in U$.
  The local law compares compositions only where defined. Neither
  a uniform lifetime across $U$ nor completeness is assumed.
  The smooth joint map on $D$ has a differentiable spatial slice
  around each $(t,x)\in D$, guarding `fderiv ℝ (Φ t) x`. Values of
  the total Lean functions outside their indicated open domains
  cannot affect these claims. The witness profiles are smooth on
  the real line and its flow is defined everywhere.

### Applications

The [Lean check](../../lean-pressure/QS/Tests/MagneticTimeInterfaces.lean)
builds `IsScalarMHD` from a regular band and applies 31 to a given
magnetic flow. For 33, commutation gives
$K(\Phi_t x)=D_x\Phi_t(x)K(x)$. Evaluation on the fixed vector $K(x)$
is continuous linear, so the check obtains analyticity of the transported
generator on the same open interval. The candidate rotation is affine,
hence analytic along the trajectory too. This is the time continuation
input of [X162 §5](../X162/geometry.md#5-from-one-circle-to-the-whole-solid).
For 34, [X155, geometry §1](../X155/geometry.md#1-the-analytic-data-needed-on-a-single-meridian)
uses the joining trajectory and its velocity. Positive speed there
comes separately from the regular problem and permits analytic
reparametrization by arclength. The higher transverse coefficient
identities in that argument are separate from 31.

Flow existence, smooth dependence and transport are mathematical tasks
of the [flow work](../../rounds/R24/formalization/implementation.md#flows-and-action).
One can restrict a local flow to open domains around finite interior
segments. Compact invariant tori give continuation in the applications.
No analyticity in the initial point, boundary regularity, or higher
spatial variations are asserted.

**[QS.MagneticTimeAnalytic_witness](../../lean-pressure/QS/Statements/MagneticTimeAnalytic_witness.lean),
unproved.** For $B=(f(y),0,g(y))$ the curl is $(g',0,-f')$ and
the force is $(0,-ff'-gg',0)$, the gradient of the stated pressure.
The flow fixes $y$ and translates the other coordinates at constant
rates along each line. Its derivative in the middle direction is
$(tf',1,tg')$. This tests nontrivial variation both for $(y,1)$
and for $(\cos y,\sin y)$ with constant pressure.

## Checks and handoff

At pressure revision `89a5610` both requested checks passed.

~~~sh
python3 lean-pressure/interfaces.py --files
SW_MEM_GB=4 swarm/sw lean-pressure X173 check.sh
~~~

* [Import audit](interfaces.txt) examined ten paper statements with zero
  import problems. The branches remain independent. The frozen rotation
  definition brings in filling definitions in 08, with no filling premise.
* [Package check](check.txt) passed for 65 project files, 33 rows, 24
  frozen hashes, zero forbidden hits and 430 audited declarations.
  Nineteen named stubs remain, thirteen inherited and six new.
  I reread the 15-file comment-free closure produced by `check.sh blind`
  for the six statements. Independent review, freezing and proof
  verification remain separate. No files under `lean/` changed.
* The assigned branch is `X173` in its own worktree. The sandbox mounts
  the real worktree index read-only. The direct sync helper could not
  lock it and escalation for that helper failed. I used approved Git
  commands on the real index for the named commits and ran
  `swarm/sw sync X173` with a scratch copy of the clean index, then
  checked the real worktree separately.
