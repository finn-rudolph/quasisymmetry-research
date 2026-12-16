# X226 proof review · Algebraicity for the transverse kernel (13)

Reviewed `007201bacc060860c69b9c82b7862783e8a2621e` in `lean-pressure/`.

**ACCEPTED for the tilt theorem and the partial norm reduction.**
The incremental check passed. `Path.tilt_algebraic` is proved given
algebraicity of the norm. `Path.norm_algebraic` still depends on six
named lemmas. [Statement 13](../../lean-pressure/QS/Proofs/TransverseKernelRigidity.lean)
remains open on those six and five earlier tests.

## Incremental package check

**PASS, exit 0** on 15 December 2026. I ran this once from the clean
worktree root on cores 0–1 in the 5120 MiB scope, with the existing
cache. No clean build or comparator was run.

```sh
SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X226 check.sh
```

| Check | Result |
|---|---|
| Register and hashes | 174 rows, 2,559 project files, all 136 frozen hashes matched |
| Forbidden constructs | 0 hits |
| Build including tests | 12,544 jobs, exit 0. The log confirms fresh builds of `TransverseAlgTerms`, `TransverseAlgWeights`, `TransverseAlgCompact` and `TransverseInvPath`. Across the package 58 declarations use `sorry` directly. |
| Axiom audit | 77,252 declarations outside tests. Allowed axioms are `propext`, `Classical.choice` and `Quot.sound`, plus the development allowance for `sorryAx` in `QS/Proofs` and `QS/Lib`. |

Of 4,361 audited declarations in the 114 affected modules, **4,347
are free of `sorryAx`**. The other 14 are the six admissions and
eight dependent declarations shown below. Names are relative to
`QS.RankTransverse.V`. Numbers refer to the six reviews below.

| Declaration | Open dependencies |
|---|---|
| `Path.tilt_algebraic`, `Path.signed_limits`, `Path.signed_sizes`, `Path.joint_contact`, `Path.forced_tilt` | None |
| `Fast.Projective.radialLow`, `Fast.Projective.compact`, `Fast.Projective.listed` | None under their stated hypotheses |
| `Fast.limits`, `Fast.surface`, `Path.conic_limit`, `Fast.principal`, `Fast.axis` | None under their stated hypotheses |
| `Fast.transport`, `Fast.Projection.restrict`, `Fast.pair`, `Fast.exclude` | None under their stated hypotheses |
| `Path.compact` | 1 |
| `Fast.Projective.Compact.list` | 2 |
| `Path.projective` | 1–2 |
| `Path.principal_direction` | 1–4 |
| `Path.norm_algebraic`, `Path.algebraic`, `Path.place`, `Path.at_end` | 1–6 |

`QS.RankTransverse.constantInvariants` remains proved.
`QS.RankTransverse.movingInvariants` and `QS.TransverseKernelRigidity.proof`
also need `Path.zero_bounds`, `Path.bounded_decay`, `Path.fast_test`,
`Path.linear_test` and `Path.lift_test` from
[X204](../../lean-pressure/QS/Proofs/TransverseInvTests.lean).
The witness is a separate unchanged admission. The same eleven moving
dependencies reach `RankOneCircle`, `AngularRigidity`, `ForceFreeProfile`
and `PressureRigidity` in the package table below.

## Scope and dependency order

Compared with launch `18ac5d3`, X226 added 113 `TransverseAlg*` proof modules
and changed [TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
Both assigned theorem signatures are unchanged. The last Lean change,
`e9335b1`, adds `Terms`, `Weights` and `Compact` and replaces the admission
of `Path.compact` by an application of `Fast.Projective.compact`. The
[writer's audit](verification.txt) at `8fc78a5` predates this change.

Names below are relative to `QS.RankTransverse.V`.
[`Germ.path`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L37)
supplies a real formal germ in $\mathbb C((t))$, positive constant terms
of $K=k^2$ and $G=p^2+T^2$, $DK=2K(p-X)\ne0$, all six disk rows, the
[corrected equations](../../lean-pressure/QS/Proofs/TransverseInvCorrect.lean#L19)
$Q=C=M=N=0$, and differential closure of the seven-generator orbit field.
For $J^2=-1$ the base is $B=\mathbb R(J,K)=\mathbb C(K)$.

* [`Path.tilt_algebraic`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L224)
  takes **algebraic $G$** as an explicit hypothesis and concludes that $X$
  is algebraic over $B$. Algebraic $p$ gives algebraic $T$ and the
  real-component test. Otherwise, under the contrary assumption on $X$,
  `signed_limits` forces $D(G+K/4)=0$ and `forced_tilt` finishes.
* [`Path.norm_algebraic`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L129)
  assumes $G$ transcendental for contradiction. A generic pole has order
  $-1$ on $G$ and zero on $B^\times$. The projective list and exclusion
  of smaller $p$ give bounded $1/p,X/p,DG/(2Gp)$ at every such pole.
  [`Fast.surface`](../../lean-pressure/QS/Proofs/TransverseAlgDimension.lean#L93)
  then puts the orbit inside the relative algebraic closure of $B(G)$.
  This is the hypothesis `hs` used below. The conic and isotropic tests
  give the principal direction, `Fast.axis` specializes twice, and the
  last two obligations supply the fast frame. `Fast.transport`,
  `Projection.restrict` and `Fast.exclude` finish the contradiction.
  The one-variable power rule of `Path.place` comes **after** algebraicity.

## Six open lemmas

**Accept all six as precise, plausible, strictly smaller obligations.**
Each has a single whole-proof `sorry`. The callers supply all hypotheses.
The [reviewed transfer to V](../X157/REVIEW.md#2-transverse-kernel)
supports the comparisons with X153.

For reuse I compared the sources of X213 at `9c42186`
(`QS/Lib/IndependentClockDimension*`) and X223 at `d2a1400`
(`QS/Proofs/AlgFastBranch*`). Those files are outside this revision of
X226. The related X237–X239 assignments are in the briefs at `6e19a28`.

### 1. [`Path.polar_rows`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L60)

Write $\alpha=DG/(2G)$, $\beta=(pDT-TDp)/G$, $s=D\beta$.
Weights of $X,p,T,\alpha,\beta,s$ are $1,1,1,1,1,2$ over real
coefficients and $K,K^{-1},G^{-1}$.
[`Lower n`](../../lean-pressure/QS/Proofs/TransverseAlgTerms.lean#L53)
means a term of weight at most $n$ plus $G^{-1}$ times one of weight
at most $n+1$. The two goals are `Lower 2` for $2Ds-\mathrm{rate}$
and `Lower 3` for the doubled quartic. `radialLow` supplies the third
input to the chart. No place or algebraicity is assumed here.

I checked the [polar calculation](ROUTE.md#the-compact-chart-and-the-polar-row-calculation)
in rational polynomial arithmetic directly from the `Jet.Q`, `Jet.C` and
`Jet.M` definitions. I generated the component jets by iterating the
product rule on $Dp=\alpha p-\beta T$, $DT=\beta p+\alpha T$, leaving
$D\alpha,D^2\alpha,Ds$ free. Dividing the weight 4 and 5 parts of $C$
by $p^2+T^2$ gives zero remainder and quotients of 21 and 17 terms.
The weight 5 and 6 parts of $M$ likewise give 42 and 54 terms.
The lower quotient in each pair is independent of
$D^2\alpha,Ds$. With $A=\mathrm{principalA}/2$, $L=D\alpha-A$,
$E=Ds-\mathrm{rate}/2$, $H=D^2\alpha-D_0 A$, I get

$$
 C_5/G=-E+(4T-2\beta)L,\qquad
 K M_6/G=\mathrm{quartic}/2+4\alpha H+4\beta E+4L^2+LP,
$$

with the same $P$ as [the transcript](polar_rows.txt). The remaining
ordinary weights at most 3 and 4 use at most second jets. This gives
the $E$ bound first. To bound $H$ before proving the quartic, differentiate
the explicit $2L=\mathrm{radialFirst}-G^{-1}\mathrm{radialSecond}$
in [`radialLow`](../../lean-pressure/QS/Proofs/TransverseAlgTerms.lean#L195).
After replacing $Dp$ by its polar expression, neither term needs $Ds$
upon differentiation, and $H=DL+DA-D_0 A$ is in `Lower 2`.
The existing `Lower.diff` takes the full `Polar` record, including the
quartic itself. The arithmetic supports the statement. Its Lean proof
remains open.

### 2. [`Fast.Projective.curves`](../../lean-pressure/QS/Proofs/TransverseAlgFamilies.lean#L43)

For a [formal motion](../../lean-pressure/QS/Proofs/TransverseAlgMotion.lean#L30)
satisfying the principal field and quartic as series, the constant point
must be on V, A or I, or solve the weighted equilibrium equations for
some rate $m$. `Compact.list` supplies the motion in both charts.
The stationary classification including the two weight-seven $N$ tests
is separate.

**Share the degree calculation with X213 and X223.** X213's open
`Shell.ten_jets` in `Curves` uses slots $(4,5,12,40,41,42)$ for
$(x,u,t,a,b,s)$. Its `quartic` in `ShellChecks` and three cones agree
with X226, and `Lie.field` is twice the principal field.
The [cut](../X153/directions.md#which-projective-directions-occur)
uses the quartic and nine derivatives, then $s=q^2$. The bound 16
is the degree on the double cover. X223's `principal_faces` also
needs this calculation. X239's brief targets the common lemma.

Here is the passage from that lemma to `curves`. If every weight-one
constant vanishes, $8s^2=0$ handles the origin. Otherwise divide each
series by $f^{w_i}$ for a weight-one component $f$ with nonzero constant.
Apply `ten_jets` over the Laurent series field. The homogeneous jets
vanish by differentiating the unscaled identity before normalization.
A cone identity specializes back by homogeneity, including the sign on I
since a square root of $-1$ has order zero. If all normalized coordinates
are algebraic over $\mathbb Q$, their derivatives vanish in characteristic
zero. Evaluating at the center gives precisely `Equilibrium` with
$m=f'(0)/f(0)$. Applying `ten_jets` only to the constant point would
miss this last step.

In the other direction, X223 can reuse X226's
[weighted equilibrium equations](../../lean-pressure/QS/Proofs/TransverseAlgQuartic.lean#L47)
and stationary calculations. The two $N$ values at
$(x,a,t^2)=(0,2/3,-145/117),(1,1,0)$ match its `Station.first` and
`Station.second`. Those targets also require the differentiated values
$7a$ times the respective entries and a reduction of X223's own residual.

### 3. [`Path.no_other`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L81)

For any generic pole under the transcendental $G$ assumption, exclude
[`Fast.Other`](../../lean-pressure/QS/Proofs/TransverseAlgProjective.lean#L58).
Take a nonzero pole $W$ among $X,T,\alpha,\beta$. Divide
$(X,p,T,\alpha,\beta,D\beta)$ by $W$ in the first five slots and
by $W^2$ in the last. Call their residues $(x,u,t,a,b,s)$. The
exceptional chart assumes bounded ratios and $u=0$.

* On A, $t=0$ would make every weight-one residue zero. Rescale to
  $t=1$. Then $b=-2\pm\sqrt2$ and
  $D_0u=-b\ne0$. Follow the flow to the moving conic in the $p$ chart
  and use [the five-column test](../X153/directions.md#angular-directions-a).
  This case also belongs in X223's `principal_faces` argument. It is
  distinct from its `Isolated.exclude` case, where $b=0$.
* At the isolated $T$ direction the other five ratios vanish. Both
  successive [weighted comparisons](../X153/directions.md#the-isolated-direction-v1-xuabs0)
  are required.
* For pure $X$, [H](../X153/horizon.md) gives the surface and the H1
  or H2 alternative in this chart. [L](../X153/lifts.md) must exclude
  the lifts, including the exceptional profiles. This overlaps X223's
  open `LargeTilt.exclude`.
* On V, $x=t=0$ and $s^2+4a^4=0$ in residue. With $a=1$, $s=2j$,
  distinguish $b\ne-j$ from the fixed $b=-j$. For $a=0$ use the pure
  $\beta$ test. These are X223's open `Vertical.line`, `Vertical.axis`
  and `Vertical.beta`. X213's `Vertical.exclude` treats a moving parameter.
  X223's proved `Opposite.impossible` can finish the fixed case with
  rates $-2,2$ on $1/G,1/\alpha$ once the stable local ring and
  $P^e\subseteq(1/G)$ are supplied.

**Order matters.** [`Fast.limits`](../../lean-pressure/QS/Proofs/TransverseAlgAngular.lean#L30)
needs `no_other` to get `hs`. Thus `Path.conic_limit` and `Path.iso_limit`,
which take `hs`, cannot be invoked here using that bound. The fixed
vertical point needs isolation on the image closure, including exclusion
of nearby isotropic directions. The [local arguments in P](../X153/directions.md#pure-vertical-directions-v)
and [their transfer](../X157/algebraic.md#transcendental-g) provide a
route. Split out the local tests without `hs` for reuse. The order on
the ambient field need not support a derivative rule on residues.

### 4. [`Path.iso_limit`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L99)

Here `Fast.principal` supplies the pole with `v.D = z.euler`, dominant
$p$, and one sign $j=\pm J$. In the $p$ chart, I gives
$t=-j$, $b=j(a+2)$, $4a+ax+x=0$ and
$2s=j(x(1+a)+4a-4a^2-8)$ in residue. The only conclusion needed is
$x=X/p\to0$. If $x\ne0$ in residue, switch to $u=p/X$. The
[H1 argument](../X153/directions.md#isotropic-directions-i-with-xune0)
has $\delta u=-u(1+2u)$ for $\delta=D/X$ on H1. Reach
$u=-1/2,\ell=1/K=0$, exclude the other invariant germs there, then
exclude H1 at $u=1$. The first step also handles a starting residue
$u=-1/2$. The fixed-section calculation alone does not reach H1.

**Share the H1 calculation** with the preceding task, X223's
`Isotropic.tilt` and `Signed.TiltCurve.quadratic`, and X213's
`Horizon.h1_section`. At $u=1$ the signed $(t,a,b,s)$ are
$(1,-1/5,9/5,-102/25)$. The first two
[projected quadratic numerators](../X153/verify_lifts.txt#L7) are
exactly the ones in X213's proved `Horizon.incompatible`.
`Section.cancel` there and X223's `Signed.transverse_normal` offer
proved ways to handle the transverse fibre. The velocity and ideal
identities for the actual rows still need proof. In particular project
off the linear columns for variable $\ell$ before setting $\ell=0$
in the quadratics. X237 and X238 have the related companion 27 briefs.

### 5. [`Path.fast_center`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L116)

Given `hs` and [`Fast.Axis`](../../lean-pressure/QS/Proofs/TransverseAlgAxis.lean#L90),
construct [`Fast.Center`](../../lean-pressure/QS/Proofs/TransverseAlgProjection.lean#L93).
`Fast.axis` supplies $p\ne0$ and polynomial specializations at generic
$\ell$ and at $\ell=0$ with the same sign. In the signed coordinates
$(jT/p,-j\beta/p,-jD\beta/p^2)$ the values are $(1,2,-4)$.
The extra vanishing coordinate is $K(X/p)^3p^{-1}(K/G)$ **before**
multiplication by $\Pi$. No inversion of $\Pi$ is justified or needed.

The task is to follow [the signed section](../X153/boundary.md) to F
and give a regular series map on a real subalgebra stable under
$\Delta=-D/(p-X)$, fixing $J$ and killing $1/p$. At F, $X/p,T/p,\beta/p,D\beta/p^2$
have zero constant, $\alpha/p$ has constant 1 and $K/G$ has constant
$-4$. The image of $T/p$ must have finite order $n>0$. The angular
linearization has rates $r=1,3$ for $\Delta$. Straightening the
parameter gives $n[\tau^i]\phi(\Delta y)=ri[\tau^i]\phi(y)$ for
every element of the subalgebra. Just specializing to the point
would lose the required nonzero coefficient.

X223's `Signed` section construction, `StarTests`, `Secondary` and
the passage via `ImageCurve` in `Model` address the same geometry.
Its selection still has open signed lift and finite comparisons.
The [V transfer](../X157/algebraic.md#compact-charts-and-the-scope-of-the-transfer)
uses the corrected $M,N$, the $p$-chart profile $h_p$ and the V
Riccati equation. Here $N=0$ is available directly. X223 uses a pole
bound and a differentiated residual. Its `Landing.arrive` goes to
`HasFrame`, so the normalized series map in `Center` needs a separate
construction.

### 6. [`Path.fast_grading`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L123)

Given `hs` and `Center`, supply
[`Fast.Visit`](../../lean-pressure/QS/Proofs/TransverseAlgBranch.lean#L61).
This includes a differential embedding of the orbit **field** into
$F((z))$ over $\mathbb R$, the [frame](../../lean-pressure/QS/Proofs/TransverseAlgFrame.lean#L23)
for $(zX,z(p-X),zT)$ with constant terms $(0,1,0)$, and a
[`Projection`](../../lean-pressure/QS/Proofs/TransverseAlgProjection.lean#L27).
No transcendence-degree bound on $F$ is required. On the completed
surface branch take $z^2=-4/K$ with $z/(1/p)$ a unit of value 1.
The [positive grading](../X153/fast.md#grading-at-the-fast-point)
has weights $1,1,1,1,2,3,4$ with weight one semisimple.
The coefficient derivation $L$ therefore kills the degree-one coefficients
and some iterate kills each individual coefficient. At exponent $i$,
$\Delta$ acts as $i+L$.

**X223's most direct reuse** is `Fixed` in `Weights`, `Jets`,
`Completion`, `Prime`, `Field` and `Series`. In particular
`Grading.first`, `nil`, `step` and `parameter` match the needed
properties. Keep a minimal prime under the section kernel, retain a
nonzero parameter, and check injectivity on the original domain
before extending to fractions. X223's `Model.complete` ends with
`Angular` on a state-algebra frame. X226 asks for the stronger
projection data on the field frame.

Take the image of the completed branch as the stable subalgebra $O$,
containing $z$ and all homogeneous pieces of $z(p-X)$ and $U=zT$.
Use coefficient $n$ on the normalized curve from `Center` as the
functional. It kills multiples of $z$ in the completed ring and
is nonzero on $U=zT$ since $U=(z/(1/p))(T/p)$. The coefficient law
gives eigenvalue $r$. Positive weights make only finitely many pieces
contribute modulo $\tau^{n+1}$. Extend the additive functional off
the image by linearity. This explains `Projection.finite` and
`angular`. The implication to `Angular` and the subsequent moment
comparisons are already separate Lean proofs.

## GAPs and frozen statements

X226 reports no mathematical GAP. I found none in the statements or
their uses. The pending audit in [the handoff](result.md) was a
verification issue. No frozen changes were made or proposed. The
constant-curvature proof, five moving end tests, witnesses and existing
generators are unchanged. The 21 generated module hashes in
[checks.txt](checks.txt) and the script hash in [polar_rows.txt](polar_rows.txt)
match this revision.

## Graph evidence

For [59416ee3](../../knowledge/graph/59416ee3.md), these lines cover
proved implications under their stated inputs. The periodic theorem
and the algebraicity of $G$ remain open in Lean.

Lean: QS.RankTransverse.V.Path.tilt_algebraic, commit 007201bacc060860c69b9c82b7862783e8a2621e, check passed

Lean: QS.RankTransverse.V.Fast.Projective.compact, commit 007201bacc060860c69b9c82b7862783e8a2621e, check passed

Lean: QS.RankTransverse.V.Path.conic_limit, commit 007201bacc060860c69b9c82b7862783e8a2621e, check passed

Lean: QS.RankTransverse.V.Fast.exclude, commit 007201bacc060860c69b9c82b7862783e8a2621e, check passed

## Full pressure status table

All 88 entries are frozen. **52 proved and 36 open**, comprising
27 proved statements and 25 proved witnesses. The table retains the
full declaration names from the fresh `PROOF` records, including
`.proof` for a direct admission.

<details>
<summary>Statements and witnesses at 007201b</summary>

| Frozen declaration | Status or all named `sorry` dependencies |
|---|---|
| `QS.ActiveClockField.proof` | Proved |
| `QS.ActiveClockField_witness.proof` | `QS.ActiveClockField_witness.proof` |
| `QS.AngularDefect.proof` | Proved |
| `QS.AngularDefect_witness.proof` | Proved |
| `QS.AngularRigidity.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle.proof`, `QS.RankTransverse.V.Fast.Projective.curves`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_center`, `QS.RankTransverse.V.Path.fast_grading`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.iso_limit`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.no_other`, `QS.RankTransverse.V.Path.polar_rows`, `QS.RankTransverse.V.Path.zero_bounds` |
| `QS.AngularRigidity_witness_resonant.proof` | Proved |
| `QS.AngularRigidity_witness_varying.proof` | Proved |
| `QS.AxialStrength.proof` | Proved |
| `QS.AxialStrength_witness.proof` | Proved |
| `QS.BinormalKernelRotation.proof` | Proved |
| `QS.BinormalKernelRotation_witness.proof` | Proved |
| `QS.BinormalMixedRigidity.proof` | Proved |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness.proof` |
| `QS.BinormalSliceRigidity.proof` | Proved |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness.proof` |
| `QS.BinormalTraceRotation.proof` | Proved |
| `QS.BinormalTraceRotation_witness.proof` | Proved |
| `QS.CircleRotation.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination` |
| `QS.CircleRotation_witness.proof` | Proved |
| `QS.ClockCurveExclusion.proof` | `QS.ClockCurveExclusion.proof` |
| `QS.ClockCurveExclusion_witness.proof` | `QS.ClockCurveExclusion_witness.proof` |
| `QS.ClosedFrenetCircle.proof` | Proved |
| `QS.ClosedFrenetCircle_witness.proof` | Proved |
| `QS.CoreActionExtension.proof` | Proved |
| `QS.CoreActionExtension_witness.proof` | Proved |
| `QS.CubicFirstExclusion.proof` | `QS.CubicFirstExclusion.proof` |
| `QS.CubicFirstExclusion_witness.proof` | `QS.CubicFirstExclusion_witness.proof` |
| `QS.DefiniteBoozerDisk.proof` | Proved |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness.proof` |
| `QS.DefiniteCircle.proof` | `QS.DefiniteCircle.proof` |
| `QS.DefiniteCircle_witness.proof` | `QS.DefiniteCircle_witness.proof` |
| `QS.ForceFreeProfile.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle.proof`, `QS.RankTransverse.V.Fast.Projective.curves`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_center`, `QS.RankTransverse.V.Path.fast_grading`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.iso_limit`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.no_other`, `QS.RankTransverse.V.Path.polar_rows`, `QS.RankTransverse.V.Path.zero_bounds` |
| `QS.ForceFreeProfile_witness.proof` | Proved |
| `QS.FormalRotation.proof` | Proved |
| `QS.FormalRotation_witness.proof` | Proved |
| `QS.IndependentClockDimension.proof` | `QS.IndependentClockDimension.proof` |
| `QS.IndependentClockDimension_witness.proof` | `QS.IndependentClockDimension_witness.proof` |
| `QS.IndependentClockExclusion.proof` | `QS.IndependentClockExclusion.proof` |
| `QS.IndependentClockExclusion_witness.proof` | `QS.IndependentClockExclusion_witness.proof` |
| `QS.JointBoozerAtlas.proof` | Proved |
| `QS.JointBoozerAtlas_witness.proof` | Proved |
| `QS.MagneticTimeAnalytic.proof` | Proved |
| `QS.MagneticTimeAnalytic_witness.proof` | Proved |
| `QS.NonzeroPairingJoin.proof` | Proved |
| `QS.NonzeroPairingJoin_witness.proof` | Proved |
| `QS.ParticularAlgebraicity.proof` | `QS.ParticularAlg.fast_branch`, `QS.ParticularAlg.fast_early`, `QS.ParticularAlg.fast_pair`, `QS.ParticularAlg.signed_limits` |
| `QS.ParticularAlgebraicity_witness.proof` | `QS.ParticularAlgebraicity_witness.proof` |
| `QS.ParticularConics.proof` | `QS.ParticularAlg.fast_branch`, `QS.ParticularAlg.fast_early`, `QS.ParticularAlg.fast_pair`, `QS.ParticularAlg.signed_limits`, `QS.PressurePlace.Orbit.double_test`, `QS.PressurePlace.Orbit.fast_coeff`, `QS.PressurePlace.Orbit.finite_mixture`, `QS.PressurePlace.Orbit.half_residual`, `QS.PressurePlace.Orbit.linear_coeff`, `QS.PressurePlace.Orbit.linear_test`, `QS.PressurePlace.Orbit.n_projection`, `QS.PressurePlace.Orbit.spin_fine`, `QS.PressurePlace.Orbit.spin_lift`, `QS.PressurePlace.Orbit.spin_test`, `QS.PressurePlace.Orbit.tilt_both`, `QS.PressurePlace.Orbit.zero_one_sided`, `QS.PressurePlace.Orbit.zero_slow` |
| `QS.ParticularConics_witness.proof` | `QS.ParticularConics_witness.proof` |
| `QS.ParticularPlaces.proof` | `QS.PressurePlace.Orbit.double_test`, `QS.PressurePlace.Orbit.fast_coeff`, `QS.PressurePlace.Orbit.finite_mixture`, `QS.PressurePlace.Orbit.half_residual`, `QS.PressurePlace.Orbit.linear_coeff`, `QS.PressurePlace.Orbit.linear_test`, `QS.PressurePlace.Orbit.n_projection`, `QS.PressurePlace.Orbit.spin_fine`, `QS.PressurePlace.Orbit.spin_lift`, `QS.PressurePlace.Orbit.spin_test`, `QS.PressurePlace.Orbit.tilt_both`, `QS.PressurePlace.Orbit.zero_one_sided`, `QS.PressurePlace.Orbit.zero_slow` |
| `QS.ParticularPlaces_witness.proof` | `QS.ParticularPlaces_witness.proof` |
| `QS.PeriodicMomentRigidity.proof` | Proved |
| `QS.PeriodicMomentRigidity_witness.proof` | Proved |
| `QS.PreferredHelicity.proof` | Proved |
| `QS.PressureP6Rigidity.proof` | `QS.PressureP6Rigidity.proof` |
| `QS.PressureP6Rigidity_witness.proof` | `QS.PressureP6Rigidity_witness.proof` |
| `QS.PressureRigidity.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination`, `QS.DefiniteCircle.proof`, `QS.RankTransverse.V.Fast.Projective.curves`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_center`, `QS.RankTransverse.V.Path.fast_grading`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.iso_limit`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.no_other`, `QS.RankTransverse.V.Path.polar_rows`, `QS.RankTransverse.V.Path.zero_bounds` |
| `QS.PressureRows.proof` | Proved |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness.proof` |
| `QS.PrimitiveRanks.proof` | Proved |
| `QS.PrimitiveRanks_witness.proof` | Proved |
| `QS.PropagateRotation.proof` | Proved |
| `QS.PropagateRotation_witness.proof` | Proved |
| `QS.QuarticRigidity.proof` | `QS.ParticularAlg.fast_branch`, `QS.ParticularAlg.fast_early`, `QS.ParticularAlg.fast_pair`, `QS.ParticularAlg.signed_limits`, `QS.PressurePlace.Orbit.double_test`, `QS.PressurePlace.Orbit.fast_coeff`, `QS.PressurePlace.Orbit.finite_mixture`, `QS.PressurePlace.Orbit.half_residual`, `QS.PressurePlace.Orbit.linear_coeff`, `QS.PressurePlace.Orbit.linear_test`, `QS.PressurePlace.Orbit.n_projection`, `QS.PressurePlace.Orbit.spin_fine`, `QS.PressurePlace.Orbit.spin_lift`, `QS.PressurePlace.Orbit.spin_test`, `QS.PressurePlace.Orbit.tilt_both`, `QS.PressurePlace.Orbit.zero_one_sided`, `QS.PressurePlace.Orbit.zero_slow`, `QS.Quartic.Ellipse.Half.pu23_check`, `QS.Quartic.Ellipse.Half.pv32_check`, `QS.Quartic.Ellipse.Half.transferRemainder` |
| `QS.QuarticRigidity_witness.proof` | `QS.QuarticRigidity_witness.proof` |
| `QS.RadialTransport.proof` | Proved |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness.proof` |
| `QS.RankOneCircle.proof` | `QS.RankTransverse.V.Fast.Projective.curves`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_center`, `QS.RankTransverse.V.Path.fast_grading`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.iso_limit`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.no_other`, `QS.RankTransverse.V.Path.polar_rows`, `QS.RankTransverse.V.Path.zero_bounds` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness.proof` |
| `QS.RankOneDisk.proof` | Proved |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness.proof` |
| `QS.RegularAngularAction.proof` | Proved |
| `QS.RegularAngularAction_witness.proof` | Proved |
| `QS.ResonantAzimuthal.proof` | Proved |
| `QS.ResonantAzimuthal_witness.proof` | Proved |
| `QS.SingularDefectBounds.proof` | Proved |
| `QS.SingularDefectBounds_witness.proof` | Proved |
| `QS.TransverseKernelRigidity.proof` | `QS.RankTransverse.V.Fast.Projective.curves`, `QS.RankTransverse.V.Path.bounded_decay`, `QS.RankTransverse.V.Path.fast_center`, `QS.RankTransverse.V.Path.fast_grading`, `QS.RankTransverse.V.Path.fast_test`, `QS.RankTransverse.V.Path.iso_limit`, `QS.RankTransverse.V.Path.lift_test`, `QS.RankTransverse.V.Path.linear_test`, `QS.RankTransverse.V.Path.no_other`, `QS.RankTransverse.V.Path.polar_rows`, `QS.RankTransverse.V.Path.zero_bounds` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness.proof` |
| `QS.ZeroHessianCircle.proof` | Proved |
| `QS.ZeroHessianCircle_witness.proof` | Proved |
| `QS.ZeroHessianMoments.proof` | Proved |
| `QS.ZeroHessianMoments_witness.proof` | Proved |
| `QS.ZeroHessianRotation.proof` | `QS.CoreZero.Background.critical_gain`, `QS.CoreZero.Background.pressure_elimination` |
| `QS.ZeroHessianRotation_witness.proof` | Proved |
| `QS.ZeroHessianRotation_witness_quartic.proof` | Proved |
| `QS.ZeroPairingJoin.proof` | Proved |
| `QS.ZeroPairingJoin_witness.proof` | Proved |

</details>
