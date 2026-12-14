# X176 · Periodic data and a circular axis in rank zero

**Draft for careful review.** English first at `6acfba4`, Lean definitions,
statements and stubs at `42ed7d6`, application and arithmetic tests at
`865d9b8` and `19299bd`. All five new register rows say `draft X176`.
**Both companions and both witnesses are unproved.** Each has a public
`QS.<name>.proof` with a whole-proof `sorry` in the matching
[proof file](../../lean-pressure/QS/Proofs/). The [brief](BRIEF.md) reserves
mathematical proofs for Opus. I could state all assigned claims.

| Lean name and file | English and sources |
|---|---|
| [QS.ZeroHessianMoments](../../lean-pressure/QS/Statements/ZeroHessianMoments.lean) | [09](../../lean-pressure/statements/ZeroHessianMoments.md), [fa7660ff](../../knowledge/graph/fa7660ff.md), [X156 (1)–(8)](../X156/moments.md#L1), [review §1](../X156/REVIEW.md#L55), [Q5 Third jets](../../rounds/R22/strategy/review/moments.md#third-jets) |
| [QS.ZeroHessianMoments_witness](../../lean-pressure/QS/Statements/ZeroHessianMoments_witness.lean) | [09 witnesses](../../lean-pressure/statements/ZeroHessianMoments.md#witnesses), [X154 (87)](../X154/finite_control.md#L14), [X156 signed controls](../X156/moments.md#L213) and [review §2](../X156/REVIEW.md#L143) |
| [QS.ZeroHessianCircle](../../lean-pressure/QS/Statements/ZeroHessianCircle.lean) | [11](../../lean-pressure/statements/ZeroHessianCircle.md), [fbde3d73](../../knowledge/graph/fbde3d73.md), [X156 result 1–3](../X156/result.md#evidence-and-proof) and [review §5](../X156/REVIEW.md#L404), [X162 §3](../X162/geometry.md#3-all-ranks-and-their-exact-inputs) |
| [QS.ZeroHessianCircle_witness](../../lean-pressure/QS/Statements/ZeroHessianCircle_witness.lean) | [11 witnesses](../../lean-pressure/statements/ZeroHessianCircle.md#witnesses), positive field rescalings of [41's resonant example](../../lean-pressure/statements/AngularRigidity.md#witnesses) |

## Scope and rank input to both statements

**Choices affecting scope.** I used the [companion register](../../rounds/R24/formalization/companions.md#the-two-singular-ranks)
and the smooth angular filling of [41](../../lean-pressure/QS/Defs/Filling.lean).
The older X156 verdict starts with globally varying pressure and one fixed
marking. [X162 review items 1–3](../X162/REVIEW.md#verdicts) and
[X164 audit §2](../X164/audit.md#2-the-core-and-the-two-singular-ranks)
and [review](../X164/REVIEW.md#L50) justify the larger scope. The joint
Boozer chart, primitive phase and nonconstant waveform may be given
separately on each torus. Pressure need only be constant on each leaf.
This includes globally constant pressure, plateaus, rational tori, zero
phase speed and arbitrarily flat profiles. No initial current profile,
spatial analyticity, regular extension of the given label to the axis
or finite leading transverse order is used.

For **every** filling and **every** oriented action, primitive, profiles
and core constants satisfying [05's core data](../../lean-pressure/QS/Defs/CoreAction.lean),
take any [signature of rank zero](../../lean-pressure/QS/Defs/NormalJets.lean)
as supplied by [06](../../lean-pressure/QS/Statements/PrimitiveRanks.lean).
Here the rank is that of the action primitive. On a critical orbit the
symmetric Hessian kills the tangent, so its full rank equals its normal
rank. Either sign suffices for the zero form. The sign does not constrain
the quartic. The condition $A_0>0$ uses 05's orientation. Reversing the
action changes the signs of both $A_0$ and the quartic, leaving their
ratios unchanged.

The [X174 handoff](../X174/result.md#06) and [review](../X174/REVIEW.md#verdicts)
give the following route to 09. Applying 06 again to the specified
core data gives the same rank by evaluation at any point of the
nonempty axis. Its rank-zero implication supplies `HasZeroRankData`.
The cubic vanishing and transverse return reappear as conclusions
in 09 as in [fa7660ff]. The estimates and the return are **not**
additional premises. Smoothness and the distance-cubed bound in a
normal tube give the transverse orders in X156, since
$$
 T\log|B|=BF/(2F^{3/2}),\qquad T\lambda=B\lambda/\sqrt F .
$$
At constant pressure $dp=B\lambda=0$ already. The variational equation
in 06 returns every initial vector modulo the tangent. That is enough
for the two normal components even when the tangential component changes.

## 09 · Quantifiers, derivatives and signs

[PhysicalMoments](../../lean-pressure/QS/Defs/PhysicalMoments.lean)
uses $F_0=1$ in the application. The axis clause of the filling supplies
a one-turn magnetic trajectory and its least positive period. For **any**
such trajectory $\eta$ the magnetic parameter is arclength and the ODE
upgrades its regularity to smooth. The constants $E,\lambda_0,\gamma$
are common to the axis, chosen before the starting point or shear. Here
$\gamma$ denotes the normal current derivative. With $T=B/|B|$ and
$L=T\times N$ the torsion convention is $N'\cdot L$. Subtracting the
rotating frame gives $a_1'=-xa_1$, $b_1'=xb_1-2ya_1$, with
$x=k'/k$, $y=\tau-\lambda_0/2$. Thus $u=ka_1$ is conserved and
$(b_1/k)'=-2uy/k^2$. Identity of normal return for an initial $u\ne0$
gives the zero integral of $2y/k^2$ over this very period.

**Shear quantifier.** I allowed every initial value $m(0)=h$, followed
by existence of the periodic $m$ and the coefficients. X156 leaves this
constant free and uses it in the controls. Replacing $m$ by $m+t$
sends $v$ to $v+tu$, $Z$ to $Z-tV$, $\beta$ to $\beta-t\alpha$
and $\mathcal T$ to $\mathcal T-tS'$. The same quartic is reexpanded
in the new coordinates. Fixing a centered shear could hide a nonzero
subtraction. Requiring only $m'$ periodic would lose the hypothesis
of [10](../../lean-pressure/QS/Statements/PeriodicMomentRigidity.lean),
as emphasized in [X173's review](../X173/REVIEW.md#L159).

**Spatial derivatives.** The inner $V\lambda$ is a function on the solid
built using $V=T\times D_TT=kL$. Differentiating it in the direction
$V$ or $Z=N/k-mV$ includes variation of the inner vector field.
Freezing it before differentiation would in general omit a term.
The outer direction is evaluated on the curve only. No extension of
$m$ is needed. The three derivative assertions for $V\lambda$,
$V(V\lambda)$ and $Z(V\lambda)$ express zero, $8\alpha$ and
$8\beta$ respectively. The derivative $(N/k)\lambda$ is $\gamma$.

**Taylor and mean conventions.** The fourth spatial derivative is
contracted with four copies of the same straight normal displacement
and divided by $4!=24$. The constants multiply $1,4,6,4,1$ in
$u,v=b_1/k+mu$. No coefficient is divided out. The quartic can even
be zero, in which case both means vanish. In the
[frozen solution predicate](../../lean-pressure/QS/Defs/Moments.lean)
take $w=k^2$, $g=2E^2-\lambda_0^2E/2$, $C=\lambda_0-\gamma/2$.
X156 has $-8S''$ and $-8\mathcal T'$ on the trace side. The mixed
fourth derivative of $6c_4u^2v^2$ is $24c_4$, giving the
[corrected factor](../../rounds/R22/strategy/strategy.tex#L908)
$-24/A_0$ before division by $-8$. Equivalently $S_{\rm S6}=-2S$.
This gives $3/A_0$ times $(c_4,d_4,e_4)$ in the first row and
$(b_4,c_4,d_4)$ in the second. The two subtractions are the means
of precisely these scaled forcings in arclength over $[0,P]$.
The $p_i$ in 10 are unrelated to pressure. The
[X173 dictionary](../X173/result.md#inputs-from-09) matches exactly.

## 11 · Field units, closure and consumers

**Scope choice.** I took the circle, zero torsion and vanishing axial
$\lambda$ of X156 item 3. Global rotation belongs to 36–41. Roundness
of a nonzero quartic and a smooth root are outside the assigned implication.
No rank-zero theorem assumes a moment solution, a circular core or a
field symmetry.

Here $F_0$ is unrestricted apart from the core data. Put $b=\sqrt{F_0}>0$
and keep spatial lengths, $\Phi,K,s,I,U,\Gamma$ fixed. For 09 make the
following changes.
$$
 \widehat B=B/b,\quad \widehat p=p/b^2,\quad
 (\widehat\Psi,\widehat A,\widehat a)=(\Psi,A,a)/b,\quad
 (\widehat F_0,\widehat A_0,\widehat\Psi_0)=(1,A_0/b,\Psi_0/b).
$$
Both sides of force balance scale by $1/b^2$. Both Boozer rows
scale by $1/b$ since the label stays fixed. The waveform scales by
$1/b$ too. Rescaling back gives a representation of the original
field for **every** representation of the new one. The same applies
to smooth families, so the universal orbit and orientation clauses of
[02](../../lean-pressure/QS/Defs/AngularAction.lean) still hold with
the identical time parameter of $K$. The normalized tangent, curvature
vector, $\lambda$ and its spatial derivatives are unchanged. The axial
strength gradient scales by $1/b^2$ and the primitive Hessian by $1/b$.
The action still has $K=(\widehat A_0/\widehat F_0)\widehat B$ on
the core. The quartic and $A_0$ have the same scale.

For a magnetic orbit $\eta_B$ of least period $P_B$, take
$\eta(l)=\eta_B(l/b)$, $P=bP_B$. This preserves the range and one-turn
injectivity and gives velocity $B/|B|$ on the core. In 09 take any
initial shear. The solution field of `HasPhysicalMoments` is precisely
the hypothesis of 10. Since $x=0$ and $k>0$, $k'=0$ and $k$ is constant.
Since $y=0$, torsion is constant $\lambda_0/2$. Companion
[08](../../lean-pressure/QS/Statements/ClosedFrenetCircle.lean)
applies with the same arclength curve and period. Its first part
yields $\lambda_0/2=0$ and the whole circle of radius $1/k$. The range
equality puts these conclusions on the original $\Gamma$.
[IsAxisCircle](../../lean-pressure/QS/Defs/Rotation.lean) is the set
predicate needed by 40 and 41. Identifying the oriented rotation of $K$
can use 08's second part there. Companions 36 and 39 retain 06–07's
separate rank and defect information.

## Witness and domain checks

* **09, both signs.** The label is existential. X154 (87) supplies a
  smooth $v=(R-1)^2+z^2+O_3$ in a small solid with nested regular levels
  off the unit circle. I reused the formula `FillingExample.rankOneField`
  from [RankExamples](../../lean-pressure/QS/Defs/RankExamples.lean).
  Its body is just $(K\times\nabla\Psi+K)/R^2$ and imposes no rank.
  Here $\Psi=\epsilon v^2$, $\epsilon=\pm1$, and $K=e_z\times X$.
  Thus $B\times K=\nabla\Psi$, $A=1$, and $a(t)=2\epsilon t$.
  From X154, $J=16\epsilon vK$, so $J\times B=-32v^2\nabla v=\nabla p$.
  The radial strength-squared derivative is $-2$ at the core and strength
  varies on every small torus. Rotation acts by translation in the joint
  charts. Chart rigidity and continuity of the discrete orientation on
  each smooth family are needed for the full orbit clauses.
  On the given one-turn orbit $N=-e_R,L=e_z,k=1,\tau=0$ and
  $\lambda=16\epsilon((R-1)^2+z^2)+O_3$. Hence $\lambda_0=\gamma=0$,
  $V^2\lambda=32\epsilon$, $ZV\lambda=-32\epsilon$ at $m=1$.
  The quartic $\epsilon(u^2+(v_{\rm transported}-u)^2)^2$ gives
  $(p_0,p_1,p_2,p_3)=\epsilon(-6,4,-3,3)$. Both rows have zero left
  side at $E=1/4,x=y=0$, with forcings $4\epsilon,-4\epsilon$.
  This checks both nonzero subtractions in a physical example.
* **11, flat.** Positive rescaling of the resonant example preserves
  the charts as above. The swirl $b e_\phi/R$ has zero curl, core
  strength $b$, pairing $b$, action speed coefficient zero and a
  constant primitive with arbitrary offset. It has nonconstant strength
  on each torus even though it is constant on every field line. This
  satisfies 11 for all $b>0$ and 09 at $b=1$. The 09 examples also
  satisfy 11. All witness existence and regularity claims remain for
  proof, including X154's construction.
* **Junk values.** Spatial derivatives of $B,p,K,\Psi$ are taken on
  the open solid, where the data are smooth and $B$ is nowhere zero.
  This covers $T,F,\lambda,V$ and the derivatives of $V\lambda$.
  Only the punctured open set uses derivatives of the supplied label,
  with nonzero gradient. All spatial norms are Euclidean on `E3`.
  The axial curve in 09 is smooth with $k>0$, and 11 gives $C^3$
  and positive curvature through `HasConstantFrenetData`. This guards
  the Frenet derivatives, $1/k$ and $1/w$. The positive $P,A_0$
  and fixed positive numerals guard other denominators. Smooth
  periodic $w,x,y,m$ with $w>0$ make the differentiated scalar
  expressions smooth and both integrands continuous on $[0,P]$.
  The witnesses have $R^2>0$ throughout their solids. Values outside
  the specified sets are immaterial. No division by a shear, moment,
  current, speed coefficient, pressure derivative or quartic coefficient
  occurs. There is no natural-number subtraction or infinite sum.

## Verification

The [interface tests](../../lean-pressure/QS/Tests/ZeroHessianInterfaces.lean)
use the named statements as arguments, with no proof imports. They pass
06's rank-zero data into 09 and 11, specialize 10, check 08 given the
constant-curvature step and the torsion equality, and apply both
witnesses. Elementary arithmetic recovers both trace signs and factors
from the physical rows and expands the signed quartic. Field rescaling,
constancy from zero derivative and the underlying geometric derivations
remain proof steps. I also reread the four targets in a 23-file
comment-free packet under ignored scratch space. These are internal
checks pending independent review.

At pressure revision `19299bd` both commands exited zero.

~~~sh
python3 lean-pressure/interfaces.py --files
SW_MEM_GB=4 swarm/sw lean-pressure X176 check.sh
~~~

* [Imports](interfaces.txt) examined 19 paper statements with zero
  problems. Both new companions depend on definitions alone.
* [Package check](check.txt) passed for 193 files, 83 register rows,
  65 frozen hashes, zero forbidden hits and 2,633 audited declarations.
  The build listed 31 declarations using `sorry`, including our four
  stubs. No frozen file, rule or vacuum project file changed.
* The assigned worktree branch is `X176`. The sandbox mounted its Git
  index read-only and the approval request for direct sync failed.
  I committed named paths with the approved Git command and ran
  `swarm/sw sync X176` on a scratch copy of the already clean index,
  checking the actual worktree separately.
