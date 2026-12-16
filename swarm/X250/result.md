# X250 · Shorter arguments for smooth pressure rigidity

**No mathematical GAP identified.** Review of launch `4903012a57035a0dc394dce8a95f2a10c62c49e4`.
I also used the pending X226 argument for 13 at `344b293d130d3859bc6ae5a64c8e30bb3a0b3883`
and checked the scope of the X232, X233 and X249 witness reports there.
Later coordination with X239 and X251 is identified below. Both Lean projects
are unchanged. No new Lean proofs, admissions, witness claims or proposed
changes to frozen statements. The mathematical proposals are **CLAIM**,
with internal checks where specified. This is the [requested review](BRIEF.md)
in place of a proof build.

[PressureRigidity_of](../../lean-pressure/QS/Proofs/PressureRigidity.lean)
uses 41, 42 on that same circle and rotation, and 43. Most of the openings
below affect circularity in [41](../../lean-pressure/QS/Proofs/AngularAssembly.lean),
which uses 11, 16 and 30 according to rank. They leave intact the inference
from circularity to actual rotation via 40 and propagation via 35.
The geometric shortcut affects 42 directly.

| Rank | Companions | What can go | Evidence |
|---|---|---|---|
| 1 | 13, 20, 27 | Double cover, degree count, place and Jacobian lift for directions | Eight-point proof with a smaller finite rank input, two modular checks |
| 2 | 20 | At the fast point, the coefficient-field dimension bound and the final Fourier descent | [Written proof](fast.md) and [rational identities](fast.py) |
| 3 | 42 | The planar meridian theorem, using 01 on the punctured filling | Topological proof below |
| 4 | 28 | The special nonzero-spin full-speed endpoint cases split by dimension | [Exact additional minors](columns.py) on X165's rows |
| 5 | 23 | Complete Laurent reconstruction of the last half-speed equation | [Three degrees per entry](band.py) suffice in the recurrence, [projected targets agree](half.py) |

All five work within the frozen interfaces. Some **internal** lemmas would be
replaced outright, including the two coefficient tests in `ParticularAlgSurface`
and the full table equalities in the last item. The ranking weighs the reach of
a common argument and how much mathematics remains to justify it.

## 1. A single weight on an eight-point section

Target [`QS.IndependentClock.Shell.ten_jets`](../../lean-pressure/QS/Lib/IndependentClockDimensionCurves.lean#L23).
See the [integer constraint](../../lean-pressure/QS/Lib/IndependentClockDimensionShellChecks.lean#L54),
[cones](../../lean-pressure/QS/Lib/IndependentClockDimensionProjective.lean),
[X153 P](../X153/directions.md#which-projective-directions-occur),
[X213's finite approach](../X213/result.md#a-finite-approach-to-ten_jets)
and the reviews of [27](../X213/REVIEW.md#L47) and [20](../X223/REVIEW.md#L83).
The current English proof puts $s=q^2$ after differentiation, cuts the
ordinary homogeneous equations, and accounts for all 16 degrees of the
known components on this cover. The proposed finite version uses rank
4829 at degree 16, interpolation, a place at a pole, and a Jacobian lift.

**Replacement.** In $(x,u,v,a,b,s)$ of weights $(1,1,1,1,1,2)$
take $H=b-x-v$. Use the integer quartic and nine successive Lie derivatives
**before** restriction. The integer vector field is twice X153's.
Use the following rank input in weight 15 after restriction, with $b=x+v$.
The multiples of the restricted jets have codimension at most eight.
There are 2160 monomials. The quartic has leading term $8s^2$ in
descending $s$ degree, leaving 1376 monomials and rank 1368 to supply.
[section.py](section.py) uses twice X151's Q3 and the doubled field,
and counts weighted monomials avoiding the computed leading terms.
At 65521 and 65519 it gives dimensions 136, 8, 8 at 14, 15, 16.
Only 15 matters. The rank lower bound transfers to characteristic zero
by a nonzero integer minor. No transfer of individual modular reductions
is needed.

Work over the algebraic numbers in an algebraic closure of the test field.
The jets vanish on the three families by [X153's tangency check](../X153/directions.md#L94).
Use the eight remainders below in blocks of sizes $2,2,4$ evaluated
successively on V, A and the two signs of I together.

$$
 a^{15},\ a^{13}s,\quad u^{15},\ u^{14}v,\quad
 x^{15},\ x^{14}u,\ x^{14}a,\ x^{13}u^2 .
$$

* On V use $a=1$, $x=u=v=b=0$, $s=\pm2i$.
* On A use $x=a=0$, $u=1$, $b=v$, $7v^2=2$, $s=-2v$.
* On I use $x=1$, $j^2=-1$, $v=-ju$, $b=j(a+2u)$, $a=-j-3u$,
  $12u^2+(2+4j)u+j=0$, with $s$ given by the cone. The discriminant
  $-12-32j$ is nonzero. Reduce $c_4+c_5u+c_6a+c_7u^2$ modulo this
  quadratic. Its linear coefficient vanishes for both signs, so $c_7=0$.
  The two constant coefficients now force $c_6=c_4=0$, and $c_5=0$.

Thus evaluation is invertible. Every weight-15 form vanishing on these
points is in the homogeneous ideal of the jets and $H$ in that weight.

The [initial descent](NOTES.md) propagated to higher weights. Use
**X239's refinement** from the follow-up to this review, which needs only
weight 15. At a normalized solution off all cones let $W$ be the space
of values of weight-14 forms vanishing on the cones. It is finite
dimensional and nonzero. Multiply one failed equation from each of V,
A, I$^+$ and I$^-$. This has weight at most $4+2+2+2=10$, so
pad to 14 with the coordinate equal to one.
For each weight-one coordinate $z$, and such a form $f$, write
$zf=H g$ modulo the jets, taking homogeneous components so $g$ has
weight 14. On the cones $H g=0$, so $g$ vanishes there too. Indeed
$H$ is nonzero on a dense open of both V components and each conic
cone, directly by the parametrizations or by irreducibility of the
two underlying ternary quadratics. Hence $zW\subseteq H W$. Taking
$z=1$ shows $H\ne0$. The powers of $z/H$ acting on a nonzero element
of $W$ are dependent. Thus $z/H$ is algebraic for each $z$, including
the chosen unit, and $s$ follows from the quartic. On I recover $j$ as
$-v/u$ or $b/a$ if $u=0$, $a\ne0$. When both vanish the normalized
point is algebraic. This proves the desired dichotomy given the rank.

**Reach and first test.** X239's subsequent `e507cf0` gives the exact
interface `QS.IndependentClock.Shell.Direction.cut_span` in
`QS/Lib/ShellDirectionCut.lean`. X239 owns the geometry and X251 the
rank. The most informative test is adjoining those eight unit rows
and checking full modular rank directly on the Lean polynomials.
X251's pilot reports this for 65521 and 31 by deleting those columns
(`git show cddfb51:swarm/X251/pilot.txt`). The geometric implication
`Direction.classify` is now proved conditional on this single input
at `0080f24`, reviewed in `git show 37c4dc4:swarm/X239/REVIEW.md`.
For an alternative certificate,
previous leading terms give all their multiples automatically. In the
weighted reverse lexicographic pilot the largest remaining set before
new pivots has 340 candidates. At 15 there are 182 candidates and 174
new pivots. It suffices to prove ideal membership for forms with these
leading terms, without certifying a Gröbner basis.

* In 27 the result feeds `Shell.quartic_curves` and the existing direction
  tests. It does not replace the normal calculations on V, A, I.
* In 13 use `QS.RankTransverse.V.Fast.Projective.curves`,
  `QS/Proofs/TransverseAlgFamilies.lean` at `344b293`. Follow
  `git show 344b293:swarm/X226/REVIEW.md` §2 of the six open lemmas.
  Apply the result in the Laurent field of the formal motion after
  dividing by a unit component to the appropriate powers. Algebraic
  normalized series have zero derivative, giving the weighted equilibrium
  on specialization. A test on constants alone would lose that conclusion.
* In 20 use it for the common classification in
  [`QS.ParticularAlg.Fast.Branch.principal_faces`](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean#L24).
  Retain stationarity and both leading residual tests, the local exclusions
  and the construction of the signed section. The three applications reach
  44 via 16 or 29–30. The 27 result by itself gives only the dimension input
  to the independent-clock analysis.


## 2. At F, only the low residual and two highest homogeneous parts

In [`QS.ParticularAlg.fast_tests`](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean)
and `fast_of_transcendental_norm` the intended proof uses the graded
coefficient field of transcendence degree at most one. This controls
logarithmic coefficients. Then [`Tests.force`](../../lean-pressure/QS/Lib/ParticularAlgCurve.lean)
and [the descent](../../lean-pressure/QS/Lib/ParticularAlgDescent.lean)
use $M_8,N_7$, an all-orders recurrence, a rational residue field
and a comparison of Fourier poles, as in [X158](../X158/algebraicity.md).
This matters because $N_7$ need not vanish.

**Replacement.** [fast.md](fast.md) proves a stronger obstruction in
the same frame. The log square at $N_4$ forces the speed log $P=0$.
The log term at $N_4$ then makes the leading spin $t$ scalar, and $N_3$
fixes the speed slot $Z$. Give the remaining free spin slots $R,H$
degree one each and retain weight $i-3\deg$ at $z^i$. Log derivatives
increase this weight by three. Only weights zero and one of the state
enter the following two weight-two comparisons for the scaled $M$.
$$
 M_8=36AR^2-12RH+\text{terms of degree at most one},\qquad
 M_{14}=-34AR^4+14R^3H+\text{terms of degree at most three}.
$$
Here $A^2=-n^2/2$. A transcendental $R$ would give $H=3AR+O(1)$
in $\mathbb C(R)$ at infinity, leaving $8AR^4$ at the top of the
second equation. Thus $R$ too is scalar. Apply `Fast.Angular.excludes`
with coefficient of $Z$ zero.

**Use.** Replace the internal `fast_early` and `fast_pair` targets and
conclude directly after `fast_branch` in
[`regular_algebraic`](../../lean-pressure/QS/Proofs/ParticularAlgPositive.lean).
Keep the pole estimate from the spectrum, the signed geometry P and S,
the graded frame with each state coefficient killed by a power of $L$,
and angular nondivisibility. The coefficient-field dimension need no longer
be supplied at F. Keep the surface dimension arguments needed to get
there. No inference here removes the Fourier hypothesis of 20. This
helps both 20→22→23 and 20→26 on the way to 29.
For 13 the rank-one specialization in [X157](../X157/fast.md)
has $A=0$, so this leading contradiction disappears.

**First test.** [fast.py](fast.py) verifies the low log equations and
the short high table from the X151 rows over the rationals. Compare
$N_1,N_2,[w^2]N_4$ using the actual Lean normalization first, including
the unrestricted shear and cubic coefficient. Then verify the two
weights by substitution. The proof needs no full order-14 expansion.

## 3. Transfer a small meridian using the atlas

The finished [`QS.PreferredLeaf_meridian`](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L826)
cuts by a half-plane, proves regularity and connectedness there and uses
[`PreferredPlane_meridian`](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L42).
[PlaneMeridian.lean](../../lean-pressure/QS/Proofs/PlaneMeridian.lean)
studies joined translates on the logarithmic cover and uses planar
separation and intersection arguments. The application in
`PreferredRep_main` only needs one loop of unit core winding on the
specified leaf.

**Replacement proof.** Let $V=U\setminus\Gamma$ and identify
$W=$ `coreProjection o e r` with its complex coordinate.
It is nonzero on $V$. Take a unit $d\perp e$ as in
`PreferredAxis_direction`. By openness at $o+rd$ choose $0<\epsilon<r$
so the loop
$$
 \gamma(v)=o+(r+\epsilon\cos v)d+\epsilon\sin v\,e
$$
is in $U$. Then $W(\gamma(v))=\epsilon e^{iv}$ by
`PreferredMeridian_core`, so it lies in $V$. The labels on this loop
and the requested label $t$ are contained in a compact interval
$J\subset I$ by continuity, periodicity and order connectedness.

Obtain [01](../../lean-pressure/QS/Proofs/JointBoozerAtlas.lean) from
the filling's regular band and the joint chart of each primitive
representation, as in [`regularAngularAction_of_atlas`](../../lean-pressure/QS/Proofs/RegularActionMain.lean#L163).
There exists a **continuous** family $Y(q,u)$ of joint charts on $J$.
Indeed declare two labels related if there is such a family on the
closed interval they span. This is reflexive and symmetric. For
transitivity restrict a family if either interval contains the outer
endpoints. Otherwise glue at their common endpoint by precomposing
one whole family with a single affine change of angles from
`HasJointAtlas.leaf_change` there. This preserves joint charts by
[`QS.JointBoozer.isJointChart_changeAngles`](../../lean-pressure/QS/Proofs/JointBoozerCompose.lean#L106)
and continuity follows by closed pasting. All classes are open in
$I$ by `HasJointAtlas.local_family`. Connectedness gives one class.
There is no smoothness condition at the seams.

Write $V_J=V\cap s^{-1}(J)$. The map
$J\times[0,2\pi]^2\to V_J$ given by $Y$ is a quotient map by
compactness, Hausdorffness and surjectivity. Its fibers have the same
label and differ by lattice translations of the angles. Consequently
$P(Y(q,u))=Y(t,u)$ defines a continuous retraction to the target leaf.
To keep track of the winding take a continuous complex logarithm of
$$
             W(Y(t,u))/W(Y(q,u))
$$
on the convex rectangle $J\times[0,2\pi]^2$. Use the exponential
covering as in `PreferredArgument_exists` and normalize the log
to zero at one point with $q=t$. It vanishes on that entire slice.
For two angles differing by a period lattice vector the log difference
is in $2\pi i\mathbb Z$, continuous in $q$, and zero at $t$.
It therefore descends to a continuous log $L$ of $W(P(x))/W(x)$
on $V_J$. Now $P\circ\gamma$ is the required loop. An argument is
$v+\operatorname{Im}L(\gamma(v))$ and the radius is
$\epsilon\exp(\operatorname{Re}L(\gamma(v)))$. Its winding is $+1$.

**Saving and first test.** Try the compact-interval gluing lemma with
`HasJointAtlas` alone. Then use the compact-square quotient argument
already seen in `PreferredChart_covering`, with one extra compact
factor. This replaces the planar theorem and its `PlaneMeridianLog`
and `PlaneMeridianLocal` inputs on the 42→44 path. Retain
`PreferredLeaf_offAxis` for azimuthal winding, the rotation loop,
and the primitive-pair and marking arguments. The new proof of
`PreferredLeaf_meridian` itself needs no leaf invariance under the
rotation. It uses the atlas, available under exactly the hypotheses of
42, already used elsewhere by 44. The more general stand-alone planar
lemma does not follow from this proof.


## 4. Use the fourth row earlier at the clock endpoint

[`QS.IndependentClockExclusion.proof`](../../lean-pressure/QS/Proofs/IndependentClockExclusion.lean)
is open at launch. The [statement](../../lean-pressure/QS/Statements/IndependentClockExclusion.lean)
already supplies the needed fourth row. Use the bounded-speed reduction in
[X165 §§3–4](../X165/projection.md#4-which-indicial-tests-survive-logarithms).
At full speed $R=1$ and nonzero limiting spin the growing amplitude
test in $Q,C,M$ leaves two exceptional spin squares for each of the two
possible earliest harmonics. The subsequent tests include a moving-tilt
calculation in dimension three, a resonant Riccati comparison at $Z^2t^2$
on the surface, and the [opposite amplitude](../X165/endpoint.md).
See also [the second pair §3](../X165/second.md#3-full-speed-with-nonzero-limiting-spin).

**Replacement.** Write $H=1/k=Zt$, $\partial=t\partial_t+\partial_l+
(X-U-1)Z\partial_Z$. Here $t$ is the oriented clock and $l$ the formal
log variable. Use $T$ for the limiting spin, $g=T^2\ne0$, so the
order-zero triple is $(1,0,T)$. Use the four scaled rows of
[X161 Lemma 3](../X161/matrix.md), in order $Q,C,M,N$.
Denote the tilt column by $x(S)$ and the speed and absolute spin
columns by the matrix $D(S)$ at rate $S$. To reconstruct these, the
variations of $\partial^i U,H\partial^i Y$ for variations $(\lambda,u,v)$
are $S^i u,v_i$ with $v_0=v$ and
$$
 v_{i+1}=(S-1)v_i+(u-\lambda)(-1)^i T .
$$
Use $S+\partial_l$ on polynomials in $l$.

By X165, positive corrections start at rate at least $3/5$. Thus order
one is linear and $[t]X=2ZT/n$. At $Z^{a+1}t$ for harmonic $a=1,2$ use
$D(1)$ and the source per unit of growing amplitude. This source is
the $H^{a+1}$ polarized term plus $2T/n$ times the tilt derivative
of the $H^a$ polarized term, all on the constant triple, with the
polarization normalized to $(jn^a,-n^a)$ where $j^2=-1$. At $Zt$
use the unforced $H$ term plus $2Tx(1)/n$. These are separated even
in $N$ by the free-jet divisibility by $X-1$ at leading polarized
order, the minimum $H^4$ for cubics, and $H^4 t^{-2}$ or higher
for the quadratic terms. A nonzero augmented minor first rules out
positive log degrees by the leading coefficient, then rules out the
constant equation with nonzero source amplitude.

[columns.py](columns.py) checks the following identities on X165's
normalized rows from X162. Let $m,h$ be the augmented $QCM,QCN$
minors, respectively.

* With only the second early pair present, at $Z^3t$ they are
  $-4T(2g-1)(3g+2)$ and $32T(4g^2+g-1)/15$. These have no common
  zero for $T\ne0$. This ends the second-pair case.
* For a first pair, $m=3g(g+1)(2g-1)$ at $Z^2t$ as before. At $Zt$
  use the **unforced** combination $-n(15h+4m)/(2T)$. Its values
  are $-1/2$ at $g=1/2$ and $3d-26-9B$ at $g=-1$, with
  $d=2-4b_{20}+2b_{02}-\mathrm{pp}$ and $B=j b_{11}$ a profile
  term. Hence $g=-1$, $d=26/3$ and $b_{11}=c_{21}=0$, using
  reality as in [X165 §5](../X165/projection.md#5-the-residue-tilt-cannot-move).

To finish the first pair, use $Z^i t^2$ for $i=0,1$ in that order.
The $QC$ determinant at fixed tilt is $(S-3)(S-2)(5S-3)/2$ here.
As in X165, below two all positive exponents are generated by
$1,3/5$ by the first exception argument, valid also on highest log
coefficients. Only $1+1$ can make two, and every order-one term costs
at least one power of $Z$. Thus Riccati gives $\partial_l\lambda=0$
at both positions, and no nonlinear or unforced explicit source enters
the four rows. At $i=1$ the growing amplitude needs the tilt variation
at $i=0$, already zero by the following calculation. The opposite
amplitude $A_-$ contributes $n A_- b$ there, where
$b=(0,0,2T,-4T/15)^t$. Both polarizations are present by reality.

Here $D(2)$ has kernel generated by $w=(2T/3,1)^t$. Let $D_U$ be its
speed column. The uniform check for both dimensions is
$$
             \det[x(2),D_U(2),D'(2)w,b]=-448T/45 .
$$
Indeed if the speed and spin have maximal log degree $p>0$ their
top vector must be a nonzero multiple of $w$. The next coefficient
equation has a nonzero multiple of $pD'(2)w$ in addition to terms in
the span of $x(2),D_U(2),b$, impossible. At constant degree this same
independence forces $\lambda=0$, and for $i=1$ forces $A_-=0$.
This also works with no logs, where just $Q,C,M$ suffice at order two.

**Scope and first test.** Check the $N$ loss and the $Z^3t$ second
harmonic minor on the actual normalized pressure expressions with free
profiles first. This avoids the two exceptional second-pair cases and
the separate moving-tilt and Riccati comparisons for the first pair.
It leaves intact the dimension input from 27, growing speeds, log
straightening, lower speeds and zero spin. It saves a portion of the
28→29→30 proof only. In particular the clock assumption in 25 differs.


## 5. Only three degrees per entry in the last half-speed calculation

See [X209](../X209/result.md), [X151](../X151/quartic.md) and
[`QS.Quartic.exclude_conic`](../../lean-pressure/QS/Proofs/QuarticRigidityMoving.lean#L83).
At launch the remaining internal Boolean comparisons under
`QS.Quartic.Ellipse.Half` are
[`pu23_check`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPU23.lean#L5751),
[`pv32_check`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPV32.lean#L5683)
and [`transferRemainder`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfBasisC52.lean#L16).
They reconstruct two whole Laurent polynomials, then identify the
unforced curl $3(Pv_{32}-Pu_{23})$ on the conic in the $K,\eta$ basis.
But [`QS.Quartic.half_test`](../../lean-pressure/QS/Proofs/QuarticRigidityTests.lean#L88),
`RawHalf.top` and `RawHalf.last_test` only use three coefficients.

**Sufficient statement.** Let $n=2\omega$, $s=-Dk/\omega$,
$K=k^2$, $\eta=ks$. Work directly in the algebra
$$
 \mathbb R[k,k^{-1},s]/(s^2-2A+k^2+k^{-2}),\qquad
 Dk=-\omega s,\quad Ds=\omega(k-k^{-3}).
$$
Give $k,s$ degree one and $k^{-1}$ degree minus one. Coefficients are
constant profiles. Reduce to the two terms $P(k)+sQ(k)$ with Laurent
polynomials $P,Q$. This representation is unique even on the moving
real interval. Indeed square a putative relation and clear negative
powers to obtain a polynomial identity using infinitely many $k$.
For all sufficiently large real $k$ the quantity $2A-k^2-k^{-2}$
is strictly negative, forcing both polynomials to vanish.
This also handles any lower exponents outside the $K^{10}$ shift.

For the unforced curl prove only that $[k^8]P=[k^7]Q=0$ and identify
$[k^4]P$. In the existing shift these are `p.coeff 14`, `q.coeff 13`,
`p.coeff 12`. By [`half_absent_four`](../../lean-pressure/QS/Proofs/QuarticRigidityTop.lean#L59)
the forcing is four times the transported sine component, whose
phases multiply the real and imaginary parts of
$((K-A)+i\eta)^4$. Those parts begin with $8K^4$ and $8K^3\eta$
respectively after reduction. Both phases vanish by the first two
coefficients. The third coefficient must then vanish and supplies
exactly the hypothesis of [`RawHalf.finish`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSummary.lean#L112)
after clearing the common denominator 2160.

**A bounded calculation of these three coefficients.** Start with
`y5`, `ar` and `wi` as in
[`raw_before_rep`](../../lean-pressure/QS/Proofs/QuarticRigidityHalfDirect.lean#L45).
Use the same formal operations but reduce on the conic immediately.
For each coefficient of $u^i v^j$ store the retained Laurent terms, an
upper bound $d$ on degree, and an upper bound $e$ on the omitted terms.
For addition take the larger error bound. For a product take
$\max(e_1+d_2,d_1+e_2)$. Differentiation in the clock preserves the
error bound by the two derivative formulas, and conic reduction never
increases degree. Transverse shifts and derivatives merely change
indices and scalar factors. Start with exact inputs, $e=-\infty$.
After each operation set $d$ to the larger of the resulting error bound
and the degrees of surviving terms, then increase $e$ to at least $d-6$
and discard all degrees $\le e$. Preserve an entry with empty retained
part if its tail may be nonzero. Each retained entry has a single parity
of degrees here, so this keeps at most three degrees. This propagation
is necessary since a product can bring low degrees back into range.

[band.py](band.py) replays the longitudinal correction, Jacobian, $W$
and two products with these rules, using the same read-only lower
producer as [X209's check](../../lean-pressure/gen/quartic_verify_half.py).
The final degree bound is **6** and the omitted part has degree at most
**2**. The narrower choice $d-4$ gives error bound 4 and does not settle
the last coefficient. [half.py](half.py) compares the projections of
the two literal entries, `jetC52` and $48$ times the recoded
`RawHalf.pC52` shifted down by 20. All agree with the recurrence
after scaling the curl by 17280. The degree-four even and odd parts
have 90 and 40 terms respectively, degree six has 6 and 3, and both
degree-eight parts are zero. No lower profile relations were required.

**Scope and first test.** This can replace the three comparisons
*as inputs to 23*. It does not prove the three full identities. Keep
the lower pivots, the conic from 22 and the separate full-speed and
constant cases. In Lean first test the bound through the Jacobian
correction for `rawBf5` and the absence of degree eight. One needs a
sound projection through the symbolic operations, including derivation
on the discarded part. Use Laurent independence as above to adapt
`half_test`, or retain the shift if a lower bound is also convenient.
The new algebra and proof of the error rule may outweigh the saving
if full comparisons are already close to completion. The calculation
is internal to X209's formulas and still needs Lean verification.


## Coverage and arguments I would keep

I surveyed the [dependency diagram](../../lean-pressure/DEPENDENCIES.md),
[English statements](../../lean-pressure/statements/), and
[proof outline](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex).
I traced the Lean assembly through 44, 41, 40, 35 and 29. The detailed
comparisons to the source calculations are those above, concentrated on
13, 20, 23, 27, 28 and 42. Other branches were skimmed for potential
overlap and logical dependencies. I did not audit every helper, generated
certificate, witness or pending proof.

* **01–08.** I would keep the transported markings, the extension to
  the core before the rank split, and the separate closed Frenet lemma.
  A single global smooth choice of phase or a regular flux coordinate
  right up to the core would need justification. The continuous gluing
  in §3 is enough for 42 alone.
* **09–16.** I compared the moment systems of
  [X156](../X156/rigidity.md) and [X157](../X157/constant.md).
  The extra drift in $m'=1+2y/w$ in 15 changes the periodicity
  argument from $m'=2y/w$ in 10. Keep the mixed case of 14 separate.
  [`QS.RankSlice.slice_vanishes`](../../lean-pressure/QS/Proofs/RankSlicePhysical.lean#L76)
  already uses the direct slice argument in the physical case of 15.
  Strictness also covers a flat minimum.
* **17–23.** The actual construction of disk data and derivation
  of the pressure rows in 17–19 remain necessary to use the algebraic
  exclusions on a filling. I inspected the angular mechanism in 20,
  skimmed `ParticularPlaces` and the conic assembly, and followed the
  moving branch in 23. I found no reduction of the normal tests in
  [X153](../X153/directions.md) from the new section. Retain the
  independent tests on a signed lift. In 23 the constant-curvature case
  has no infinite set of curvature values for the conic comparison.
* **24–30.** I compared the clock arguments with
  [X152](../X152/global.md) and skimmed `ClockCurveExclusionFilters`.
  The transported inputs change the pole tests relative to 21.
  [`CubicFirstExclusion.through_four`](../../lean-pressure/QS/Proofs/CubicFirstExclusion.lean#L21)
  already gives more mode absence than 26 asks for. That alone leaves
  constancy of the axis data unresolved. Keep the two tests at the same
  Taylor center in [`PressureP6Rigidity.of_companions`](../../lean-pressure/QS/Proofs/PressureP6Rigidity.lean#L40)
  followed by the interval conclusions of 26 and 23.
* **31–40.** I checked [propagation](../../lean-pressure/QS/Proofs/PropagateRotation.lean)
  and the [tube assembly](../../lean-pressure/QS/Proofs/CircleRotation.lean).
  Keep the zero-pairing join. Division by the pairing has no justification
  there. In 34 the proof of
  [`zeroJoin_high_modes`](../../lean-pressure/QS/Proofs/ZeroJoinHigh.lean#L41)
  already has the reduction [`Meridian.High.Rows.vanish`](../../lean-pressure/QS/Proofs/ZeroJoinHighReduction.lean#L141)
  in place of a full determinant expansion. Formal equality from 36
  leaves the actual open-tube step of 37–40 essential in the smooth class.
* **41–44.** The main implication is already short. The
  [force-free conclusion](../../lean-pressure/QS/Proofs/ForceFreeProfile.lean)
  needs smooth dependence on the prescribed label off axis, beyond
  rotation invariance. The meridian proof was the best opportunity here.

## Reproduction

From the checkout root, run sequentially. No generated data are needed
beyond the tracked inputs. The last command is the narrower control.

~~~sh
swarm/sw run X250 swarm/X250/section.py
swarm/sw run X250 swarm/X250/fast.py
swarm/sw run X250 swarm/X250/columns.py
swarm/sw run X250 swarm/X250/half.py
swarm/sw run X250 swarm/X250/band.py
swarm/sw run X250 swarm/X250/band.py 4
~~~
