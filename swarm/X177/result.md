# X177 · Rank-one disk and the two kernel orientations

**Ready for careful review.** All five companions and all five witnesses
are stated in `lean-pressure/`. The [package check](check.txt) passed on
`abcf8a4` including the [interface tests](../../lean-pressure/QS/Tests/RankOneInterfaces.lean).
These are drafts. Each new statement and witness has only a named
`sorry` proof in the corresponding file in `QS/Proofs/`, as assigned.
No mathematical proof or certificate replay in Lean is claimed here.

## Statements

| Companion and Lean declaration | English | Principal sources |
|---|---|---|
| [QS.RankOneDisk](../../lean-pressure/QS/Statements/RankOneDisk.lean) | [12](../../lean-pressure/statements/RankOneDisk.md) | [f5853066](../../knowledge/graph/f5853066.md), [X157 disk](../X157/disk.md), [review §1](../X157/REVIEW.md#L31), [X162 §§2–3](../X162/geometry.md#L78), [Q5 §4d](../../rounds/R22/strategy/REVIEW.md#L97) |
| [QS.TransverseKernelRigidity](../../lean-pressure/QS/Statements/TransverseKernelRigidity.lean) | [13](../../lean-pressure/statements/TransverseKernelRigidity.md) | [59416ee3](../../knowledge/graph/59416ee3.md), [X157 transverse](../X157/transverse.md), [algebraic](../X157/algebraic.md), [poles](../X157/poles.md), [bounded](../X157/bounded.md), [fast](../X157/fast.md), [linear](../X157/linear.md), [review §2](../X157/REVIEW.md#L58) |
| [QS.BinormalMixedRigidity](../../lean-pressure/QS/Statements/BinormalMixedRigidity.lean) | [14](../../lean-pressure/statements/BinormalMixedRigidity.md) | [59416ee3](../../knowledge/graph/59416ee3.md), [projection](../X157/lproject.md), [surface](../X157/lsurface.md), [curve](../X157/lcurve.md), [review §4](../X157/REVIEW.md#L111) |
| [QS.BinormalSliceRigidity](../../lean-pressure/QS/Statements/BinormalSliceRigidity.lean) | [15](../../lean-pressure/statements/BinormalSliceRigidity.md) | [59416ee3](../../knowledge/graph/59416ee3.md), [X157 constant §§1–3](../X157/constant.md), [review §3](../X157/REVIEW.md#L87), [X162 relative bounds](../X162/geometry.md#L95) |
| [QS.RankOneCircle](../../lean-pressure/QS/Statements/RankOneCircle.lean) | [16](../../lean-pressure/statements/RankOneCircle.md) | [59416ee3](../../knowledge/graph/59416ee3.md), [X157 steps 1–4](../X157/result.md#proof-and-evidence-map), [review](../X157/REVIEW.md), [X164 §2](../X164/audit.md#L45) |

## Readings and applications

**Scope affecting 12, 15 and 16.** I followed the
[companion register](../../rounds/R24/formalization/companions.md#the-two-singular-ranks)
and [reviewed supplement](../X164/REVIEW.md#L52) to X157. Every
angular filling of 41 is allowed, including globally constant pressure,
plateaus and closed-line leaves. The angular quantifiers are those of
41, with the single extended action from 05. The earlier nonconstant
pressure and fixed input marking in X157's verdict would exclude users
of the current contract. Everything is universal in the given oriented
core data, including the additive constant of the primitive. The
rank-one signature is on that primitive. There is no condition on
the supplied label at the core. The choice of sign is the sign of
the nonzero eigenvalue, independent of the positive axial pairing.

### 12 · Geometry, normalizations and finite equations

* [RankOneDisk](../../lean-pressure/QS/Defs/RankOneDisk.lean)
  specifies the output chart. There is **one** pair of units and
  **one** actual position map on an entire period times a small disk,
  with all the identities there. This is a local tube. Its open image
  contains the compact core and hence all sufficiently small tori by
  enclosure. There is no identification of tori with coordinate circles.
  The free product and signed profiles needed to construct the chart
  follow from 06–07 and 05's core data. The angular identities of 03
  use the extended action already in those data.
* With $b_0^2=F_0$, $S(u)=\epsilon d u$, the normalized field at $Su$
  is $\epsilon B(u)/b_0$. The pressure is divided by $b_0^2$ and
  $K$ is pushed forward by $S$. Thus $\Psi_*=\epsilon d^2\Psi/b_0$,
  $g=dA_0/b_0$, and $H=\epsilon d(\Psi-\Psi_0)/A_0$.
  In particular 06's positive profile variable is $A_0H/d$.
  The two parity signs in force balance cancel. For $\epsilon=-1$
  central inversion is the orientation reversal. It differs from a
  plane reflection by a proper rotation. The area coordinate scales
  by $\epsilon d^2$, so the positive dilation can normalize either
  nonzero quadratic coefficient. The pullback of $B_*^\flat$ scales
  by $d/b_0$, giving the multiplier $\rho=\epsilon A_0r_h/b_0$
  of $dH$. In unit strength with unchanged orientation and length
  this is exactly $A_0 r_h$.
* The gauge is radial for the **mean** covector. Coordinates advance
  by translation under the action, so at fixed disk point the pullback
  mean is the ordinary longitudinal mean of the components. The
  fluctuation remains in both physical disk pairings. For each pair
  of derivative order and power of $|dH|$, 07 gives a bound on a
  neighborhood of the entire orbit. Bounded derivatives of the chart
  on a smaller closed disk and one period, and its invertible
  derivative, give the coordinate bounds. The quantifiers permit the
  neighborhood and constant to change with both orders.
* [PhysicalRankOneRows](../../lean-pressure/QS/Defs/PhysicalRankOneRows.lean)
  extracts all five degrees from this same $H$. The tilted variables
  are used only after recording $H_{xy}(0)=0$, the factorial cubic,
  and ordinary fourth and fifth coefficients. In V I chose the
  minimizing graph as in [bounded](../X157/bounded.md#L150).
  This gives $d_3=H_{31}=0$ and $D_4=H_{40}\ge0$.
  If $D_4=0$, the fifth pure coefficient must vanish. These conditions
  affect the bounded pole proof. In L the linear shear killing $d_3$
  is required only for $e\ne0$. When $e=0$ the second column and
  periodicity must supply $d_3=0$.
* [RankOneSources](../../lean-pressure/QS/Defs/RankOneSources.lean)
  and [RankOneRows](../../lean-pressure/QS/Defs/RankOneRows.lean)
  implement the recurrence on functions of real arclength. In the
  variables $x,z$ with $y=z-sx$, the velocity includes $q(Ds)x$
  in the $z$ component of the differential operator. The orthogonal
  basis $(N/k,kL,T)$ has determinant one and metric $(1/K,K,1)$
  on the diagonal. Tangent, normal and binormal additions are
  homogeneous at each step, so agreement of the cumulative shape
  through degree four includes every earlier solved displacement.
  In V the recurrence computes the free coefficient without reading
  the supplied function. Agreement with the physical coefficient
  is a separate conclusion. In L it uses that function, including at
  subsequent degrees, and imposes its derivative and periodicity.
* **Separate free assertion.** The change in the curl columns holds
  for every smooth trial coefficient on any open set, with the tilt
  law and smooth positive curvature. It is checked before requiring
  the vanishing rows. In the $b=0$ scalar identity even $h$ is free
  and $j=H_{yyy}(0)$ may be nonzero. An extremum premise here would
  remove the $(Ks^2+1/K)j$ term needed by 15.

### 13 · Transverse equations

**Scope choice.** The inputs are smooth real periodic scalar data in
the V gauge, with a common positive period for $k,\tau,s$. Requiring
a closed spatial realization would weaken this step. The conclusion
is constancy, with closure left for 08. I kept the six actual
post-solve differential rows. Reduction is internal to the proof of
13, as specified by the plan. In particular the first four rows
are $R_{20},R_{32},R_{30},R_{43}$. Dropping $R_{40},R_{42}$
would miss two of the bounded pole tests.

With $X=-s$, $p=Dk/k+X$, $T=\tau-I+1/K$, the tilt law gives
$DX=X^2+2T/K-1/K^2$. The [exact comparison](../X157/vcheck.py)
starts with $Q=R_{20}/3$ and $W=R_{32}/4=C_{32}-KX\,DQ/4+
(KX^2+1/K)Q/2$. Then $R_{30}/2+(2/K^2-4T/K)W$ gives
$Q_3+2X(DC_{32}-2pC_{32})$ modulo $Q,DQ,D^2Q$. Finally
$R_{43}/5$ gives the corrected $C_{43}$ modulo lower equations
and derivatives. These are identities on free jets. Division to
extract polynomial multipliers in that calculation gives no extra
nonvanishing conditions on physical data.

Use [the substitution table](../X157/vcheck.txt) with $P_1,A_1$
the **second** profile derivatives, $b_{20}=e/4,\ b_{11}=j/3$ and
$E_P=P(3-2b_{20})/4$. The corrections at the unreduced third and
fourth rows are $6KD_4+E_P$ and
$4K^2(X-2p)D_4/5-4KX E_P/15$. After reduction the additions to
$[M]_4,[N]_7$ are $6KD_4+2E_P$ and
$-12K^2XD_4/5-2K(X+2p)E_P/5$.
The [four reduced equations](../X157/disk.md#L201) are consequences
of the input. No hypothesis of deformability to a definite disk enters.

The real positive state norm $G=p^2+T^2>0$ is a local chart guard
for the rational ODE. Analyticity there follows from the ODE,
and algebraicity over $\mathbb C(k)$ concerns a varying germ.
On open $G=0$ arcs reality gives $p=T=0$ and $D^2k=k^{-3}$.
The affine or repeated-root cubic laws on the dense open alternatives
glue on a moving component by taking four derivatives in $K$.
A periodic nonconstant component would need two distinct simple end
roots. Constant $k$ still needs the separate constant-state argument
and continuity. There is no global $G$, tilt or velocity guard.

### 14 · Mixed cubic

**Scope choice.** This is local on any nonempty open connected real
interval, including the whole line. It takes the lower L rows and
$R_{42},R_{43}$, with $e\ne0$, $d_3=0$, $H_{04}\ge e^2/8$.
There is no periodicity premise. $R_{20}$ and $R_{30}$ supply the
prescribed derivatives of the retained coefficients. $R_{40}$ and
$R_{41}$ are unused. Smooth $f_4$ can be arbitrary since the
degree-four addition affects only column zero in L.

I checked the [undivided equations](../X157/lpole.py#L27) and
[reduction](../X157/lflow.py). In the notation of 14,
$Q=R_{21}=4DE+2ewm$, and the right side $\phi$ of the equation
for $Da$ satisfies
$$
 R_{32}+4(Da-\phi)+2I DQ+
 (2y DQ-(2xy-Dy)Q)/3=0 .
$$
Thus the constant-$w$ argument is available even at $G=0$. On
$x=Dk/k\ne0$, $G=x^2+y^2>0$. There $R_{31}$ fixes $f_2$ with
pivot $-6we$. The derivative of that solution still has to match the
prescription. This gives the row $B$ of lproject (2) and hence $DB$.
With $R_{43},R_{42}$ these give the four reduced tests, including
the leading $8/(3w^2eG)$ in $B$. First bound the six states over
$\mathbb C(w,G)$, then exclude independence and rule out a pole of
$w$ on the resulting curve. The local conclusion allows no moving
arc. The proof uses no positive gap in the quartic inequality.

### 15 · Vanishing mixed cubic

**Scope choice.** There are two implications. The first takes periodic
L data with $e=0$ and just the rows through degree three. The common
data type includes a smooth periodic fourth coefficient, which can be
set to zero here without changing any tested equation. The second
takes the actual filling and **any** disk with 12's conclusions in L
at $e=0$. Constancy is the conclusion only in the latter implication.

[BinormalMoments](../../lean-pressure/QS/Defs/BinormalMoments.lean)
uses the frozen scalar expressions of 10. With $m=-s$, $w=K$,
$y=\tau-I$, the drift is $Dm=1+2y/w$. The multiplier of $DS$ in
$\Xi$ stays $2y/w$, so the second moment derivative has an extra
$-DS$. Neither free mean subtraction of 10 is present.
The [moment comparison](../X157/momcheck.py) uses the stated real
constants and the coefficients
$(3H_{31}/4,H_{22}/2,3H_{13}/4,3H_{04})$.
The two identities are asserted on $r>0$ as in X157. No division
by $r$ is assumed globally. Only the modified nonperiodic algebra
behind 10 can be reused. Its periodic theorem itself has the wrong
drift. If $k$ varies, the wave constants are one pair for the whole
line, including the turns.

The physical step retains the chart on both sides of $x=0$, where
$\bar\beta_y=0$. The relative bounds imply the estimates of
[X157 (6)](../X157/constant.md#L194), uniformly with any fixed number
of longitudinal derivatives. In the radial gauge recentered at $(0,t)$
the cubic derivatives are $h_*',b_*'',u''$. Even though $j=0$ on
the original axis, $u''$ need not vanish on the slice. The scalar
identity in 12 therefore yields the required coefficient
$ws^2+w^{-1}$. The proof still needs the three weak tests and
the tangent energy comparison to propagate zero initial data.
Strictness excludes the resulting constant segment regardless of
the order of the minimum. There is no inference from flat jets
to actual invariance on a punctured neighborhood.

### 16 · Output and downstream use

**Scope choice.** This is the circle part of [59416ee3](../../knowledge/graph/59416ee3.md).
The later rotation and continuation results use this set equality.
The physical arclength curve is also returned, as in 11. With the
same units as 12 take $\eta(l)=S^{-1}\gamma(dl)$. It has period
$2\pi g/d$, tangent $B/|B|$, curvature $d k(dl)$ and torsion
$\epsilon d\tau(dl)$. Indeed tangent and normal pick up $\epsilon$
and their cross product is unchanged. Constancy transfers in both
orientations. Apply 08 to the actual closed curve, or first apply
it in normalized units and undo the similarity. The full circle
has physical radius $1/\kappa$. No statement about the axial
parallel current follows by copying the rank-zero argument.

[The Lean interface tests](../../lean-pressure/QS/Tests/RankOneInterfaces.lean)
consume 03 and 07 on 05's data and the rank-one signature, check both
tilt laws and the multiplier scaling, take all three branches from
12's rows into 13–15 and feed the resulting Frenet data to 08 on
the normalized curve. They also apply 16 on 06's rank-one alternative
in original units and on the reflected example. Every paper theorem
used in these tests is a parameter. No proof stub is imported.

## Representation and domain audit

* **Comparison with 17–19.** I reused the positive units of
  [DiskScaling](../../lean-pressure/QS/Defs/DiskScaling.lean), adding
  the sign externally. The rank-one disk uses a strength coordinate
  and quotient area, with Hamiltonian velocity and a nilpotent
  linearization. The definite chart requires a nonzero frequency.
  Its flux radius, angular equation, modes and terminal pivot do
  not enter 12–15. Shared ingredients are the ordinary mixed jet
  and polynomial comparison of 19, one-sided slope, polynomial
  operations, triple, component derivatives and determinant.
  The rank-one metric, norm solve, area solve and curl are separate.
  In particular the rank-one curl has **no** divisor $m+1$.
* **Orders.** The strength reciprocal through four, $H$ through five,
  $q$ through four and $\Lambda$ through three suffice. The latter
  multiplies a linear form. A profile cubic in $H$ starts at six,
  and the corresponding slope term starts at four. It cannot feed
  the retained $\Lambda$ or $q$. The fifth degree of $H$ matters
  because velocity differentiates it. Both disk derivatives in the
  curl precede degree extraction. The next unknown tangential
  displacement enters as a gradient and drops out. Ordered physical
  derivatives have factorial normalization. In particular the
  multipliers for $a_3,d_3,e,j$ are $6,2,2,6$.
* **Domains.** All spatial derivatives are ambient on open sets.
  Disk derivatives use an open round disk and the full longitude
  line. Jets after the moving substitution are local about zero
  at each longitude. Pairing and pressure profiles use right
  derivatives within $[0,\infty)$, locally valid on $[0,\delta)$.
  Arclength differentiations act on smooth coefficients on the
  specified open set. A globally omitted zero polynomial coefficient
  has zero derivative there. Values off these domains do not enter.
  The relative derivative bound uses the product norm on coordinate
  space. Equivalence of finite-dimensional norms changes only its
  constants. Spatial vectors have the Euclidean norm.
* **Guards.** Positive units, $A_0,F_0,k,1+x$ and the one-turn length
  protect all spatial and geometric divisions. Shape steps use
  $2\le m\le4$ and $i<m$, so $m-2,m-1-i$ in natural numbers are
  exact. The sums have disk exponent at most the total degree.
  Euler divisors, primitive divisors and factorials are positive.
  The algebraic pivot divides by $b$ only on the nonzero branch.
  The free and moment formulas divide only by positive $K$ and
  numerical constants. The witness square root has argument
  $1+l^2>0$. Cylindrical tests use $R^2>0$ so every logarithm,
  radial denominator and integration segment from 1 is regular.
  The mean integral is over a finite interval of a smooth function.

## Witnesses and verification

All five witness propositions are **unproved**. They use
[RankOneExamples](../../lean-pressure/QS/Defs/RankOneExamples.lean)
and the frozen controls of 06. No witness demands a varying closed
physical solution of a branch that rules one out.

| Witness declaration | What is tested |
|---|---|
| [QS.RankOneDisk_witness](../../lean-pressure/QS/Statements/RankOneDisk_witness.lean) | S6 vertical and radial equilibria at every pressure offset with their unit charts, plus $j=1,s=1,R_{21}=2$ on free data. |
| [QS.TransverseKernelRigidity_witness](../../lean-pressure/QS/Statements/TransverseKernelRigidity_witness.lean) | All six rows with $G=1/4$ on the physical vertical seed. A separate moving $G=0$ arc passes the tilt law and $R_{20},R_{32}$ but has $R_{30}=2/K$. |
| [QS.BinormalMixedRigidity_witness](../../lean-pressure/QS/Statements/BinormalMixedRigidity_witness.lean) | A new physical control at $e=-2$, $H_{04}=1/2=e^2/8$. |
| [QS.BinormalSliceRigidity_witness](../../lean-pressure/QS/Statements/BinormalSliceRigidity_witness.lean) | The radial equilibrium has $r>0$ and the drift cancels. A separate local $v=0,c=1,E=3/2$ wave with $P=-9$ passes through degree three before periodicity and strict nesting. |
| [QS.RankOneCircle_witness](../../lean-pressure/QS/Statements/RankOneCircle_witness.lean) | Both positive controls and both doubled, reflected controls with $F_0=A_0=4$, label speed $-8$ and negative signature. |

The mixed control is my addition to test a strong side condition.
For $t=R^2$ it satisfies $4t\Psi_{tt}+\Psi_{zz}=t$.
The minimum at $t=1-2z^2+O(z^4)$ has value $4z^6/3+O(z^8)$
and $\Psi_{tt}(1,0)=1/4$. Factoring about the minimizing curve
and taking a smooth sixth root of the positive residual factor
gives the same local nesting argument as for the controls of 06.
Rotation preserves both leaf forms and strength varies between
the two midplane intersections. The [English statement](../../lean-pressure/statements/BinormalMixedRigidity.md#witness)
gives the formulas. [Exact checks](witness.txt) cover the series,
force operator and the two local row tests. These are internal
checks of the proposed examples.

**Verification on this worktree.** The final [interface audit](interfaces.txt)
found no proof or certificate imports in 24 companions. The final
[pressure check](check.txt) passed all 70 frozen hashes, the build,
forbidden-construct check and axiom audit of 3,234 declarations.
The status table lists the ten new stubs. No frozen row or vacuum
project file changed.

Reproduce in a checkout with the project virtual environment, the
assigned cores and the independent pressure build.

```sh
python3 lean-pressure/interfaces.py --files
SW_MEM_GB=4 swarm/sw lean-pressure X177 check.sh
export SW_CORES=0-3 SW_THREADS=1 SW_MEM_GB=3
swarm/sw run X177 swarm/X177/check_witness.py
swarm/sw run X177 swarm/X177/compare.py
export PYTHONPATH="$PWD/swarm/X157"
for calc in controls geometry review/derive vcheck momcheck lpole; do
  swarm/sw run X177 "swarm/X157/$calc.py" > "/tmp/X177-${calc##*/}.txt" || exit 1
  cmp "/tmp/X177-${calc##*/}.txt" "swarm/X157/$calc.txt" || exit 1
done
swarm/sw run X177 -c 'import lflow; f=lflow.Flow(); print([(k,len(v)) for k,v in f.allrows()])'
```

The pressure checker ran in this worktree. For Python, the worktree
lacks a virtual environment, so I used the main checkout's
`swarm/sw run X177` with absolute paths to the two new scripts.
The relevant source trees matched. The first review/derive invocation
needed the X157 import path shown above. With it all six transcripts
matched byte for byte. The three lflow outputs had 154, 448 and
520 terms for B, C and D. [compare.py](compare.py) models the
cumulative recurrence and [compares](compare.txt) its source terms,
shapes, trial increments, pivots and each column against X157. It
also checks the full cubic and the first transverse equation.
It shares X157's coefficient arithmetic and differentiation rules.
These replays and [check_witness.py](check_witness.py) are internal
exact checks, outside Lean.

**Limits.** I found no unavailable definition blocking any assigned
statement. The differential multipliers, algebraic places, local
ODE arguments, recentered error estimates and Gronwall argument
are proof work for the later lanes. The pilot on azimuthal variations
and the global rotation theorem lie outside companions 12–16.
The worktree's Git index was mounted read-only for ordinary sandbox
commands. I committed the named files directly through approved Git,
then used `swarm/sw sync X177` with a writable copy of the current
index to check the already committed lane. The worktree branch is X177
based on the orchestrator's swarm launch commit `3109ef4`.
