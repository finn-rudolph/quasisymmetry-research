# Round 23 · Shorter proofs of angular rigidity and the limits of shell rigidity

The [aim](aim.md) was to simplify and conceptualize [X161's proof](../../swarm/X161/theorem.md) and put it in a broader
context. QS is quasisymmetry in joint covariant and contravariant Boozer angles, QA is QS with helicity $(1,0)$, and
statements concern smooth fields and are ACCEPTED in their reviews unless marked otherwise. On an independent clock,
one projection now excludes X161's early transported pairs. The R22 theorem has a short zero-Hessian step and holds
with isolated tori of constant strength. QS on an interior shell forces rotation of real-analytic fields, and a smooth
example loses rotation outside its QA interval. Near-axis error bounds are proved. Design gains are numerical, and
independent held-out tests found no aggregate advantage, with some individual wins. No equilibrium meeting the
[four conditions](../../PROBLEM_STATEMENT.md#goal) was found.

## X161

Let $K$ be the primitive angular translation, $A=B\cdot K$ and $d\Psi=(B\times K)^\flat$. At a core with definite
transverse Hessian of $\Psi$, the compatibility conditions P4, P5 and P6 see the field strength through cubic, quartic
and quintic order in the distance from the axis. [X165](../../swarm/X165/REVIEW_1.md#verdicts) proves that the three
P4 rows and one P5 row, $Q_2=C_{32}=Q_3=C_{43}=0$, exclude both early transported pairs (degree-one and degree-two
radial modes carried along field lines) on every real Taylor germ whose curvature $k$ and clock $\xi=e^{i|w|\varphi_B}$
are algebraically independent, without dimension, return or pressure-slope assumptions. The last obstruction is linear
in the opposite real amplitude, $2nT_*A_-$, and replaces X161's quadratic with coefficient $31/30$. Given X152's
dimension inputs, this removes the clock-pole cases of X152, X159 and X160. An active early pair thus lies on an
algebraic clock curve, where [X164's tests](../../swarm/X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests)
still apply. There some P4 germs with an active first pair pass all four rows, and closed embedded P4 axes with early
transport exist for every large number of cells ([examples](../../swarm/X165/REVIEW_1.md#4-examples-and-return)).
Closure at P5 with nonzero pressure slope remains open ([M185](../../swarm/M185/REVIEW.md)).

## The smooth theorem

When the transverse Hessian of $\Psi$ vanishes on the axis, [X154's frequency argument](../../swarm/X154/zero_hessian.md)
uses derivatives through order 10,003. For smooth data, [X168's shorter proof](../../swarm/X168/short.md) isolates
one complex amplitude. Compatibility of its gradient equations rules out a departure from rotation, even one flat
at the axis. The [referee checked this version at $C^{16}$](../../swarm/X168/REVIEW.md#separate-proofs-and-limitations).
The [$C^6$ proof](../../swarm/X168/REVIEW.md#main-proof-and-consequences) corrects the transverse trace at orders
four and five and separates the two conjugate amplitudes of a cubic harmonic by integration around an orbit.
At small shear a critical curve would reach $\nabla\Psi=0$ with Hessian of rank two, where at most one is possible.
The magnetic axis is a circle. In a neighborhood of that circle, $K$ generates unit-speed angular rotation
about the normal line through its center.

[M181](../../swarm/M181/REVIEW.md#important) and [M186](../../swarm/M186/REVIEW.md#relation-to-the-graph) continue the
rotation through an isolated torus of constant strength at any transverse order, also with different primitive lines
on the two sides. The R22 conclusion therefore holds with isolated isodynamic tori. If strength varies on every torus,
QS on a smooth filling is equivalent to a tangential solenoidal $C^1$ field $u$ commuting with $B$, with $u|B|^2=0$,
not identically zero on any torus and $B^\flat(u)$ leafwise constant ([X165](../../swarm/X165/fields.md#6-a-witness-formulation-on-the-given-regular-interval)).
Under the same strength assumption, [six derivatives](../../swarm/X168/REVIEW.md#important) of $B$ and the regular
label suffice for local rotation at a definite or zero-Hessian core, and 64 suffice in every rank. This rotation
extends through the adjoining component where $A\ne0$. For the whole filling 520 suffice. The $C^1$ case is open.

## QA shells

* **Analytic** ([M180](../../swarm/M180/REVIEW.md#verdicts)). In a real-analytic filling, QS with one primitive
  helicity on an interior interval gives a rotation $R$ with $[R,B]=0$ throughout and $K=\pm R$ on the shell, at any
  pressure and current. M180's two global cylinder examples were rejected because their axes are not smooth.
* **Smooth** ([X167](../../swarm/X167/REVIEW.md#L23)). X167 constructs a smooth nonvanishing filling about a circular
  axis, with a vacuum core and no continuous Euclidean symmetry, that is QA on an interior interval with $dp\ne0$ and
  $\iota'\ne0$. It loses rotation farther out, with infinite-order contact, in a band of constant rational transform.
  Hence [2.a](../../OPEN_QUESTIONS.md#2a-can-quasisymmetry-hold-on-an-interval-of-flux-values) is yes and 2.c no
  for smooth fields. [Families of every finite rank](../../swarm/X167/REVIEW.md#L31) preserve the outer boundary
  and the QA interval. The exterior fails QS, so the example is consistent with R22.
* **Pairs** ([M183](../../swarm/M183/REVIEW.md#relation-to-the-graph)). Let $B=\nabla\,\mathrm{Im}\,F(\zeta)$ be vacuum
  in one single-valued simple root chart, with two nested invariant tori bounding solids in it. As QS levels of
  one filling of a nonazimuthal field they are transverse, with $M_1M_2\ne0$ and a common infinite frequency support
  of $|B|^{-2}$. Hence $B=b\nabla\phi$ if both $|B|^2$ profiles are rational in their phase exponentials or the field
  data are rational in $e^{2\pi F/T_0}$. The referee's extension to all holomorphic data is a CLAIM.

Open are an isolated pair, a nonsymmetric QS interval in a smooth filling ([Problem S](../../swarm/M180/smooth.md#3-the-open-seed-problem)),
accumulating isodynamic tori and continuation where local shear changes sign ([X167](../../swarm/X167/REVIEW.md#next-steps)).

## The practical verdict

[X166](../../swarm/X166/REVIEW.md#proposed-graph-text) proves the following within its hypotheses. For a primitive
target $(M,N)$ let $b=|B|$, $K=M\partial_\phi+N\partial_\theta$, $E=\|Kb^{-1}\|_2/\|b^{-1}\|_2$ and $w=M\iota-N$.

* In a regular Boozer disk about a closed axis with $M=1$, $E=o(r^d)$ forces a circular axis and $N=0$, with
  $d\in\{3,4,5\}$ by case. In vacuum with $w\ne0$ on the axis, $E$ is not $o(r^4)$. On three close tori at radius
  $\sim a$, $\max_iE\ge ca^4$ with $c$ uniform over a compact vacuum class.
* On a regular scalar-pressure torus with joint Boozer data and $w\ne0$, the [lowest-order mirror model](../../swarm/X166/drift.md)
  bounds the root-mean-square bounce-averaged radial drift in units of $mu^2/e$ by $\sqrt{7/15}\,E/|w|$.
  Average over an isotropic, uniformly sampled thin shell. Only simple trapped states contribute, with no division by
  the trapped fraction.
* No threshold on $E$ at fixed transform and depth guarantees single wells. The [four HSX tables](../../swarm/X166/REVIEW.md#L75)
  at $s=25/126,9/14$ and truncations $(40,24),(56,32)$ each have at least four certified simple crossings.

Numerical CLAIM. X166's uncapped 32-bounce step lowers the root-mean-square displacement of all mirror points to .663
and .768 of a joint symmetry-and-drift step in a quasi-axisymmetric and a quasi-helical field, and raises it to 1.565
and 1.464 after one bounce. Its capped step stays below the joint step at 16 held settings that reuse one training
width and both durations. M182's simple-well test admits 16 of 38 fresh surfaces (7 QHb5, 7 LS54 and 2 HSX
after bypassing a guard). On the refined grid X166's radial response agrees with direct drift within 0.4%.
Both preregistered held-out tests fail in aggregate. Selections give 1 win, 5 ties and 2 losses.
Constrained steps win 2 of 4, both on LS54, and all four lose on the
excluded pitch edges. No score is validated on re-solved equilibria ([M182](../../swarm/M182/REVIEW.md#what-it-answers)).

## Across lanes

1. **Shear and continuation.** A Killing field commuting with $B$ on one side continues across a leaf where
   $\Omega(N,B,[N,B])$, $N=\nabla s/|\nabla s|^2$, has no zero ([X167 item 9](../../swarm/X167/REVIEW.md#L35)). Within
   an angular interval ([X155](../../swarm/X155/REVIEW.md)) and across isolated isodynamic tori no shear hypothesis is
   needed. Departures from rotation sit where shear-type conditions fail, in X167's rational band, in flat first
   variations at resonances of order at least two (M180, X167) and in X166's vacuum fields at zero transform. Neither
   X167 nor [M186](../../swarm/M186/REVIEW.md#open-questions) shows that average or integrated shear suffices.
2. **Order four.** P5 is quartic, X166's vacuum bound is $ca^4$, and the empirical floor of optimized vacuum QA
   (numerical CLAIM) has $m=0,2,4$ content scaling as $\rho^{3.8\ldots4.2}$ and the $(1,-2)$ harmonic as $\rho^3$
   ([358b7994](../../knowledge/graph/358b7994.md)). X166's referee calls this a partial explanation.

## Against the aim

Shorter proofs now cover X161's endpoint, the independent-clock branch, the zero-Hessian core and infinite-order
isodynamic tori. Active early transport lies on an algebraic clock curve, QS is a commuting witness, and P5 and P6
test the QS error at quartic and quintic order. The aim still needs one shortened proof of the R22 theorem. Its
longest unchanged parts are X164's curve tests, the row $C_{43}$, rank one and continuation through zeros of $A$.

Pending referee CLAIMs are [M183's extension](../../swarm/M183/review/fibres.md), [X165's P4 calculation](../../swarm/X165/review/p4.md),
[M185's](../../swarm/M185/REVIEW.md) meetings and local finiteness, [M180's](../../swarm/M180/REVIEW.md#open-questions-and-next-steps)
accumulation extension, M186's three-point check and M184's propagation at $C^4$. Other proposals are in
[LANES](LANES.md#next-lanes). The Lean [comparator job](JOBS.md) 32790516 was last confirmed running at 13:34, without verdict.
