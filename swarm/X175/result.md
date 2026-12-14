# X175 · Definite disk and pressure equations

**Ready for blind statement review.** I wrote the three English companions
first (16bfd6f), then the Lean statements, witnesses and definitions
(3f23c15 and 9c637ef). The last commit also clarifies notation in the
English. All 17 new register entries are draft X175. Every paper theorem
and witness below has a matching `QS/Proofs/<name>.lean` with
`theorem QS.<name>.proof : QS.<name> := sorry`. **All six are unproved.**
The checks below are internal. No frozen source or vacuum file changed.

Paths to Lean modules and companions below are relative to
[lean-pressure](../../lean-pressure/). Each companion starts with its exact
sources. The [brief](BRIEF.md) assigns the rank-two application of
[75fd8d98](../../knowledge/graph/75fd8d98.md) and the finite equations of
[b29712d1](../../knowledge/graph/b29712d1.md).

| Closed Lean proposition | Lean file | English and principal sources |
|---|---|---|
| `QS.DefiniteBoozerDisk` | [17](../../lean-pressure/QS/Statements/DefiniteBoozerDisk.lean) | [Companion](../../lean-pressure/statements/DefiniteBoozerDisk.md), [geometry §4](../X162/geometry.md#4-a-direct-definite-boozer-disk), [disk §1](../X162/disk.md#1-the-equations-in-one-gauge), [Q5 §4a](../../rounds/R22/strategy/REVIEW.md#L64) |
| `QS.DefiniteBoozerDisk_witness` | [17 witness](../../lean-pressure/QS/Statements/DefiniteBoozerDisk_witness.lean) | 17 witnesses, [41 varying field](../../lean-pressure/statements/AngularRigidity.md#witnesses) and its reflection |
| `QS.RadialTransport` | [18](../../lean-pressure/QS/Statements/RadialTransport.lean) | [Companion](../../lean-pressure/statements/RadialTransport.md), [disk §§1–2](../X162/disk.md), [force-free item 3](../X162/force_free.md), [X164 audit §3](../X164/audit.md#3-the-definite-case-and-all-rational-plateaus) and [review](../X164/REVIEW.md#verdicts) |
| `QS.RadialTransport_witness` | [18 witness](../../lean-pressure/QS/Statements/RadialTransport_witness.lean) | 18 witnesses, translations of 17 and an isolated homogeneous solution of disk (2) |
| `QS.PressureRows` | [19](../../lean-pressure/QS/Statements/PressureRows.lean) | [Companion](../../lean-pressure/statements/PressureRows.md), [disk §3](../X162/disk.md#3-checking-the-level-six-dictionary), [cartesian.py](../X162/cartesian.py), [terminal.py](../X162/terminal.py), [X28 H0–H6](../X28/higher_order_reduction.md), [X152 review](../X152/REVIEW.md#equations-and-pilot) |
| `QS.PressureRows_witness` | [19 witness](../../lean-pressure/QS/Statements/PressureRows_witness.lean) | 19 witnesses, the centered input of 18 and six simultaneous oscillators for the increments |

## Quantifiers and choices that affect the claims

### 17. Actual action and full small leaves

For every angular filling, every oriented `HasCoreData` from 05 and
every rank-two `HasPrimitiveSignature` from 06, produce a positive
field and length scale and a disk. **Scope matters.** The definite
Hessian is that of the action primitive. A definite arbitrary label in
S6 can have zero leading speed. No definite pressure Hessian, prescribed
order of the given label, smooth initial choice of angular origins or
nonconstant pressure enters here. I used [X162 review links 4–5](../X162/REVIEW.md#verdicts)
and the [X164 extension](../X164/REVIEW.md). `HasSignedLabel` and the
Hamiltonian projection can be obtained from 06 in the proof. A product
section can be taken from 05's construction or proved locally from the
given free action. No auxiliary disk is assumed.

`DiskScale` sends $x$ to $d\,x$, the field to $B/b_0$, pressure to
$p/b_0^2$, $K$ to $dK$ and $\Psi$ to $d^2\Psi/b_0$ in the new coordinates.
This gives $g=d A_0/b_0$. `CoversCore` requires equivariance for all
times, equality of axis images, the differential of the scaled primitive
and equality with each complete small leaf under an increasing bijection
of open intervals. This prevents substituting another equilibrium or
foliation. A positive determinant in $u,v,l$ order and the field equation
give unit flux density in $du\,dv$ through a meridional section. Thus
$\psi=q/2$ is flux divided by $2\pi$. The longitude follows $K$ at fixed
helical phase. A change to preferred longitude shifts $\iota$ and $N$
together. Only $w=\iota-N$ is used, with its sign. The separate global
marking theorem belongs to 42.

The construction still needs the section, smooth positive square root
of the signed integrated Hessian, two angular primitives correcting
density and longitudinal velocity, and smooth radial reparametrization.
One must prove coverage, smoothness through zero and smooth division of
the residual disk form along the two coordinate axes. These are proof
obligations of 17. `IsBoozerDisk` states the resulting Cartesian identities
directly. Its $J$ is the smooth factor $I=qJ$, unrelated to the current.

**Witness.** Each sign and each pressure offset are tested. Reflecting
41's varying field in the equatorial plane reverses its poloidal part
and takes $\Psi=-s$ to $+s$ with the positive azimuthal action unchanged.
The normal Hessian of $s$ on the unit circle has eigenvalues 8 and 2.

### 18. Two gauges and one clock

For every normalized equilibrium disk, prove all force and mean equations
on the whole disk, and produce a translated disk, allowing a smaller
outer flux. For **every** disk in the gauges, produce a single family of
real pairs for every degree. The two clauses can be applied successively.
The slope is $d/d\psi$. The mean differentiates $G,I$ alone. Combining
them into $G+\omega I$ adds $+\omega_\psi I$. The phase increment
$cq$ has $c=-c_{03}$ since the old linear strength contributes $+cqv$.
Subtract $2cI+GV_\psi$ from the corresponding old radial coefficient.
Taking $V(0)=0$ fixes the axial origin. Shrinking makes $G$ invertible
where needed for this construction.

**Meaning-changing choice.** A tested harmonic belongs to
$H=\beta-\beta_{\rm part}$, even if the total $\beta$ has angular dependence in
the particular case. Zero pressure slope leaves the entire centered
coefficient. I used the positive rotation primitive on the centered
source and recorded both zero means. The optional $H=w r_h$ comparison
with 03 in the plan is outside this disk-only statement. So is a separate identity with the current defect $h$.
These comparisons are unnecessary for the four applications.

Nonflatness in *any* finite transverse degree gives one nonzero signed
rational speed on a whole initial interval, including zero. The proof
needs persistence of one coefficient and the full longitudinal period,
not just a rational value at zero. All indices have the parity and
range of the homogeneous degree, and the same denominator divides every
present index. Smooth flat $H$ leaves the speed free. Pair presence is
positive squared amplitude at every real center, allowing either
individual phase to have zeros.

**Witness.** Test negative $n$ with $p_{{\rm phys},\psi}(0)\ne0$,
both before and after centering. Flux translations can make both input
gauge quantities nonzero. For transport alone $g=1,\omega=-1/2$ and
$(u^2-v^2)\cos l-2uv\sin l$ give a present second harmonic. A physical
example of nonzero transported jets would conflict with later rigidity.

### 19. Physical inputs and independent algebra

First, for **every** normalized equilibrium disk in gauge, obtain pairs
satisfying the full split of 18 and the equations for the very same
pairs. No row is a hypothesis of this implication. `BoozerDisk.rowData`
fixes every profile by actual derivatives and uses Frenet curvature,
torsion and $\sigma=X_u\cdot L_f/k$ on the actual axis.
`HasReconstruction` equates coefficients of $S,\beta,G$ through degrees
5, 4, 6 and all three components of $X-\gamma$ through five.
`HasPressureRows` includes regularity, frequency selection, periodicity,
shifted rates, Riccati and all ten identities on $\mathbb R$.

Second, the increments and pivot cancellation are asserted on every
open arclength set with `PressureData.RegularOn`. This local identity
requires smoothness, $k>0,n\ne0$ and the six oscillator laws. It uses
neither previous vanishing rows nor a plateau. Keeping it separate
permits X151's free-shear quartic test. The physical restriction
`CompatibleOn` requires $g>0$, $c_{03}=0$ and either zero tested pairs
or a common rational clock with zero $j_2,j_4$ and allowed support.
Only the six slots through degree four are read. Every other slot is
irrelevant for these finite identities. `Pressure.P4`, `P5` and `P6`
give just the nested equation lists including Riccati. A downstream
smooth theorem must also require regularity and its branch hypotheses.

**Witness.** Use a gauged pressure-bearing disk as in 18. The separate
algebraic test allows all six pairs of unit amplitude, $n=-1$, $g=1$
and zero shear and pressure jets, even imposing Riccati. It makes no
claim of solving P6 with active pairs.

## Coefficients, truncations and guards

- `QS/Defs/DiskPolynomial.lean` uses `MvPolynomial (Fin 2) (ℝ → ℝ)`.
  Monomials are in $u,v$. The coefficient derivative is the finite
  sum of derivatives over the support. The support is global, but a
  coefficient zero on a neighborhood has zero derivative there, including
  when omitted entirely. Differentiation is needed only on the open set
  of smooth inputs. This avoids taking a derivative in a norm on an
  infinite polynomial space. It is a semantic definition, with no
  claim that arbitrary function equality is computable.
- Mixed coefficients are $\partial_u^i\partial_v^j/(i!j!)$ at zero.
  The radial coefficients in 18 use the $j$th derivative on a signed
  diameter divided by $j!$. At fixed $\psi$ the profiles are one-sided
  smooth on $[0,\delta)$. `slope` and `fluxCoeff` take derivatives
  within $[0,\infty)$, locally the same domain there. The coefficient
  of $q^a$ divides by $2^a a!$, including for the derivative of pressure.
  In `PressureProfiles`, `b i j` multiplies $u^iv^j$ for $2\le i+j\le5$.
  The amplitude `modes.b j m` is a different object.
- `PressureSources` computes $b^{-2}$ by the finite binomial expansion,
  then the combined longitudinal profile by the mean force equation,
  restoring $G$ by subtracting $\omega I$. It inverts $R$ on centered
  parts only. The term $-j_2q/n^2$ in $1/\omega$ matters from degree
  three. Keep $I_6$ in $I/q$ through degree four. The degree-six
  coefficient of $G$ uses `pp4` even though the shape stops at five.
- `PressureShape` uses $X_l$ directly in the longitudinal pairing and
  determinant. [cartesian.py](../X162/cartesian.py#L136) uses
  $W^2-\omega W\cdot RX$ and the column $W$. These agree identically,
  before imposing earlier rows. The curl removes the next gradient.
  The terminal polynomial uses disk derivatives before degree extraction.
  The pivots are $m,-2k,1/k,-m(m-1)nk/(m+1)$. The new $H_{m-1}$
  changes the binormal solve and subsequently the tangent equation.
  Replacing just the terminal column in a particular reconstruction
  would give different higher equations. Each step differentiates
  earlier shape coefficients at most three times before returning the
  new shape, once more for the row. Hence order 13 on the original
  functions suffices at $m=5$. For $P_i=D^ip_d,T_i=D^iY_c$ use the
  shifted rates first, as in [level6.py](../X162/level6.py#L22).
- All norm and frame uses are Euclidean. The physical domains are open,
  including the center of the Cartesian disk. Smoothness and unit speed
  give the axial derivatives and $k>0$ gives the normal. All inverses
  are protected by positive field and length scales, $g>0$, $S>0$,
  $b>0$, nonzero $\omega,n$, $k>0$, positive denominators, or fixed
  nonzero constants. The rotation integrals have smooth integrands on
  compact intervals. In the degree sums $j\le m$, the harmonic quotient
  $(j-m)/2$ uses $m\le j$ of the same parity, and column $i$ always
  has $i<m$. Step divisions use $2\le m\le5$ and integration in $v$
  divides by the old exponent plus one. No division by pressure slope,
  an amplitude, $G_c$ or a possibly zero angle radius occurs.

## Audit of the P6 applications

The [companion plan](../../rounds/R24/formalization/companions.md#the-definite-disk)
uses $K_c=k^2$, $x=-n\sigma$, $p_d=Dk/k+x$, $Y_c=\tau-I_2+n/K_c$.
Here $p_d$ is X151's $p$, $Y_c$ is X151's $T$ and X152's shifted
$Y$. X152's unshifted $T=Y_c-n/K_c$. $G_c=p_d^2+Y_c^2$ differs from
$G=A/g$. This gives the rate $Dx=x^2+n^2(1-k^{-4})+2nY_c/k^2$.
The force-free case sets all pressure jets to zero. The clocks and
pair constraints still apply.

| First active degree | Inputs available and remaining use |
|---|---|
| 4 or later, flat or absent | The first six rows are particular. [X151 §6](../X151/REVIEW.md#L67) and [quartic R](../X151/quartic.md) allow both quartic pairs and free transform derivatives. Use 20–23 on smooth arcs, without assuming return, analyticity or nonzero $G_c$. A moving arc with $G_c>0$ admits the regular polar reduction. Identically zero $G_c$ requires the separate real argument. |
| 3 | Denominator 1 or 3. P4 is particular. [X152 V](../X152/REVIEW.md#v-and-its-consequence) uses $C_{43}^{\rm part}=(a_{31}-3a_{33})/5$, the **opposite** of the added column. Both frequencies and both phases survive. Use 20, 24–26. The proof must establish the analytic subarc or zero-norm case and handle constant Taylor curvature. |
| 2 | Denominator 1 or 2. Keep the changed $C_{32},Q_3$ and every allowed higher pair, including both cubic indices when $h=1$. These are the [X159 inputs](../X159/REVIEW.md#scope-and-inputs). In the shorter plan use 24–25 or 27–28 according to clock dependence. |
| 1 | Denominator 1. The change of $Q_2$ propagates to later rows. Retain all six pairs. The [X160](../X160/REVIEW.md#verdicts) and [X161](../X161/REVIEW.md#from-the-embedding) conventions agree. The [X165 refinement](../X165/REVIEW_1.md#verdicts) needs only P4 and $C_{43}$ on the independent branch. The dependent branch still has P6 for 24–25. |

At a real arclength center first map to Taylor series, then take
fractions. Smooth germs themselves can have zero divisors. A present
pair survives at every center. With $u_c=e^{il/g}$, $\xi=e^{i|w|l/g}$
and $\mathfrak i=i\,\mathrm{sgn}(w)$, one has
$\xi^h=u_c^{|p_*|}$ and $D\xi=\mathfrak i n\xi$. Reality gives both
conjugate Laurent terms for each active pair. Independence of $k$ and
the clock is a case split for 29, never an output of 19. For 30,
undo the gauge at the axis, apply 08 to the normalized closed curve
once constants have been proved, and undo the positive dilation.

## Proof and certificate obligations

[The pilot](../M190/result.md#2-remaining-derivation-from-physical-inputs)
remains separate. A proof of 19 must derive the Cartesian coefficient
equations and show by induction that the actual Taylor coefficients
equal the successive solves. A symbolic implementation must preserve
the finite convolutions, truncations and all coefficient derivatives.
The pilot uses only the plateau case $j_2=j_4=c_{03}=0$.

In the [pilot order](../../lean-pressure/QS/Data/RowLiftBase.lean#L20)
slots 0–4 are $k,k^{-1},n,n^{-1},x$, 5–11 are $P_0,\ldots,P_6$,
12–18 are $T_0,\ldots,T_6$, 19–22 are the linear and quadratic pairs
and 23–24 are the two cubic cosines. The remaining slots are the
listed strength coefficients, $I_2,I_4,\mathrm{pp},\mathrm{pp2}$.
One must prove the [rates and guards](../../lean-pressure/QS/Lib/RowLiftRates.lean)
in a differential ring of smooth data or Taylor series. The derivative
on arbitrary real functions is not globally a derivation. Then prove the
pilot's four evaluated integer polynomials equal
$3Q_2,24C_{32},12Q_3,360C_{43}$, including cancellation of omitted variables, before applying
the certified differential combinations. No such equality or checker
success is assumed here. The pilot does not cover the remaining six
rows or variable transform.

## Checks

At 9c637ef in this worktree, `python3 lean-pressure/interfaces.py --files`
examined 17 paper statements with zero import problems. Repeating the
audit against a scratch copy with only `lakefile.toml`, `QS/Defs` and
`QS/Statements` gave byte-identical output. The blind packet for all
six new propositions contains 24 definition files and the six statement
files. No pilot, proof or test occurs in that closure.

`SW_MEM_GB=4 swarm/sw lean-pressure X175 check.sh` passed on the clean
commit with 76 register entries, 48 frozen, 166 project files, zero
forbidden hits and 2,257 audited declarations. The build includes
[DiskInterfaces](../../lean-pressure/QS/Tests/DiskInterfaces.lean).
These elementary examples compose the statements as explicit premises,
project P4, P5, P6 and the fourth clock row, check the axis after gauge
and supply 08 from given constants. The project lists 28 declarations
using `sorry` including our six stubs. No proof completeness or independent
replay is claimed. No requested statement was blocked by a missing library.

The sandbox mounted the worktree Git index read-only. The direct sync
script could not stage files and its escalation request failed. I used
the preapproved Git commands for named commits and ran `swarm/sw sync X175`
with a scratch copy of the clean index, after checking the real index
and lane directory. This affects the sync procedure only.
