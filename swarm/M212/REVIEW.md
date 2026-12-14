# M212 proof review · Periodic moment rigidity (10)

**ACCEPTED for the reduction and the proved intermediate results. Statement 10
remains open in Lean.** Its witness and the constant-forcing case are proved.
The nonconstant case depends on exactly four named lemmas. Three concern
valuations and derivations. The fourth contains the main argument of
[X156 §3](../X156/rigidity.md#L172) ruling out independence of $m,w$.

## Check

I ran `SW_CORES=4-7 SW_MEM_GB=4 SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 swarm/sw lean-pressure M212 check.sh`
in the clean worktree at `80abc56a460535ba2b2a5becc870e2ce674a2488`.
**PASS**, exit 0, 4096 MiB scope, without comparator.

| Check | Result |
|---|---|
| Register and hashes | 115 rows, 86 frozen, 303 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. 36 declarations use `sorry`, four new in M212. |
| Axiom audit | 4,454 declarations outside tests. Only `propext`, `Classical.choice`, `Quot.sound` and the development allowance for `sorryAx` in proofs and library modules. |

The 11 notes about review entries without files predate this lane. Relative
to launch `67a52e4`, the only project changes are six new library modules,
ten new proof modules and edits to two proofs.

## What the reduction proves

I compared both theorem signatures with the launch revision.
[`mixed_arc_S_const`](../../lean-pressure/QS/Proofs/PeriodicMomentMixedArc.lean#L45)
and [`formal_mixed_arc_S_const`](../../lean-pressure/QS/Proofs/TaylorFieldMixedArc.lean#L153)
retain their types. The `Formal` section moved verbatim to
[MomentFieldSystem](../../lean-pressure/QS/Proofs/MomentFieldSystem.lean#L26).
M204's two retired lemmas have no remaining callers.

The smooth result uses M207's Taylor argument at every interior point.
The formal result takes arbitrary real power series satisfying both rows,
the drift and energy equations, $E>0$, $w(0)>0$, $x(0)y(0)\ne0$ and
nonconstant forcing. The constant term of $w$ allows inversion, and
the center conditions on $x,y$ give nonzero
$x,y,x^2+y^2$ after embedding in the complex Laurent field. This supplies
the [field theorem](../../lean-pressure/QS/Proofs/MomentFieldChain.lean#L31)
without any convergence hypothesis.

I also ran the checker's `qsCheckSorries` and Lean's `collectAxioms` on the
intermediate declarations via `swarm/sw lean-pressure M212 lake env lean --stdin`.
The table lists dependencies with the hypotheses of each lemma left explicit.

| Declaration | Status or named `sorry` dependencies |
|---|---|
| `isAlgebraic_h`, `false_of_mixedOrder` | Proved. The elimination and the order contradiction are separate from existence of suitable coordinates and an order. |
| `not_algebraicIndependent_wpm` | `exists_puiseux_order` |
| `not_algebraicIndependent_mw` given the two §2 conclusions | `exists_order_pole`, `false_of_place_mw` |
| `deriv_mem_stateField`, `isAlgebraic_stateField` | Proved. Algebraicity over $\mathbb C(w)$ assumes dependence of $m,w$. |
| `ordGe_S_of_powerRule` | Proved for a supplied place satisfying `PoleData`, including the local power rule. |
| `ordGe_S_of_dependent` | `exists_power_rule` |
| `dS_eq_zero_of_dependent` | `exists_order_pole`, `exists_power_rule` |
| `field_mixed_arc_S_const`, `formal_mixed_arc_S_const`, `mixed_arc_S_const`, `PeriodicMomentRigidity.proof` | All four |
| `rigid_of_const` | Proved |

## The four new open lemmas

All four are **ACCEPTED as open lemmas**. Each has a precise statement,
a credible argument and a caller supplying its hypotheses. Each `sorry`
occupies the entire body of a named theorem. Write $v$ for `ord` on
nonzero elements. [`OrdGe`](../../lean-pressure/QS/Lib/MomentFieldOrder.lean#L38)
allows zero at every lower bound. In the differential lemmas, $K$ is
a field over $\mathbb R$, $i^2=-1$ and $D$ is a derivation killing
$\mathbb C=\mathbb R(i)$.

### [`QS.MomentField.exists_order_pole`](../../lean-pressure/QS/Lib/MomentFieldPlace.lean#L38)

For $z$ transcendental over $k$, this asks for a rational-valued order
on $K$, trivial on $k$, with $v(z)=-1$. Extend $\{z\}$ to a transcendence
basis and put the other basis elements in the coefficient field. Extend
the degree valuation at infinity to the remaining algebraic extension.
For any nonzero algebraic element, two terms of its minimal polynomial
must tie for least order. Thus some positive multiple of its order is
integral, which gives the required rational normalization.

This supplies only the place. [§3](../../lean-pressure/QS/Proofs/MomentFieldDependence.lean#L55)
takes $k=\mathbb R(w)$ and $z=m$ under independence.
[§4](../../lean-pressure/QS/Lib/MomentFieldPlace.lean#L97) takes
$k=\mathbb R(i)$ and $z=S$ in the transcendental case.

I checked three useful building blocks in the pinned Mathlib with `#check`.
`RatFunc.inftyValuation` gives the base valuation,
`IsLocalRing.exists_factor_valuationRing` gives a dominating valuation ring,
and `Valuation.exists_map_pow_eq_map_algebraMap_of_isAlgebraic` gives the
power relation. Constructing the normalized `IsOrder` still takes work.

### [`QS.MomentField.exists_puiseux_order`](../../lean-pressure/QS/Lib/MomentFieldPuiseux.lean#L59)

For independent $s,t,z$ over $\mathbb R$ and $h$ algebraic over $k(z)$,
$k=\mathbb R(i,s,t)$, the order on $K$ must be trivial on $k$ with
$v(z)=-1$. The coordinate derivations, their bounds and the chain rule
$Df=(Ds)\partial_s f+(Dt)\partial_t f+(Dz)\partial_z f$
are required only on $F=k(z,h)$. Independence persists
after adjoining $i$. In a Puiseux embedding over $\bar k$ at infinity,
the two coefficient derivatives preserve lower order bounds and
$\partial_z$ raises them by at least one. Separability gives restriction
to $F$ by implicit differentiation and uniqueness of the chain rule even
for velocities in $K$. The order extends as above, allowing rational
orders already on $F$.

[The caller](../../lean-pressure/QS/Proofs/MomentFieldDegree.lean#L216)
takes $(s,t,z)=(w,x+iy,m)$ under the contrary independence assumption
and supplies [algebraicity of $h$](../../lean-pressure/QS/Proofs/MomentFieldDimension.lean#L262).
The forcing degrees and the contradiction in the equal-order case remain
the work of the proved §2 lemmas.

### [`QS.MomentField.exists_power_rule`](../../lean-pressure/QS/Lib/MomentFieldLocal.lean#L54)

Here $L$ contains $i,z$, is finitely generated over $\mathbb R$, is
algebraic over $\mathbb C(z)$ and is closed under $D$, with $Dz\ne0$.
The order is trivial on $\mathbb C=\mathbb R(i)$ and nontrivial on $L$.
Thus $L$ is a finite extension of a one-variable rational function field.
The restricted valuation is discrete with residue field $\mathbb C$.
For a uniformizer $\tau$ set $\sigma=v(\tau)>0$,
$u=D\tau/(\sigma\tau)$ and $\theta=-v(u)$. Since $L$ is separable
algebraic over $\mathbb C(\tau)$, $D\tau\ne0$ and $D$ agrees on $L$
with $D\tau\,d/d\tau$ in the completion. Cancelling the leading term
gives $v(Df-v(f)uf)\ge v(f)-\theta+\sigma$ for nonzero $f$,
allowing zero remainder.

[The use](../../lean-pressure/QS/Proofs/MomentFieldPoles.lean#L294)
supplies the six generators $i,w,m,x,y,h$, $z=w$, $Dw=2wx\ne0$,
closure and algebraicity under dependence. It handles a trivial
restriction separately. The lemma supplies local differentiation alone.
All pole cases for $S$ are proved given these data.

### [`QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`](../../lean-pressure/QS/Proofs/MomentFieldDependence.lean#L42)

This is the substantial remaining [§3 argument](../X156/REVIEW.md#L253).
It takes the full mixed state, complex constants, $E>0$, $x,y,r\ne0$,
nonconstant $P$, the two §2 conclusions and a place trivial on
$\mathbb R(w)$ with $v(m)=-1$. It asks for a contradiction at that
place. [The caller](../../lean-pressure/QS/Proofs/MomentFieldDependence.lean#L62)
obtains the place from independence. The statement isolates the local
obstruction after the dimension bound. It leaves existence of the place,
the dependent case and the passage back to smooth data outside the lemma.

In particular the statement need not assume independence again.
$Dw=2wx\ne0$ makes $w$ transcendental over the constants, and
$Dm=2y/w\ne0$ ensures $m\ne0$, so the unconstrained value of `ord 0`
cannot give a spurious pole. The order is trivial on the algebraic
extension $\mathbb C(w)$, hence $m$ is transcendental over it.
The triple dependence now makes $p=x+iy$ algebraic over $\mathbb C(w,m)$.
Since $p(x-iy)=r\ne0$, both $x,y$ are algebraic there, and the other
§2 input gives $h$. These are the field hypotheses for the expansion
over $\overline{\mathbb C(r)}$ with $r=E-w/4$. The sign of the chart's
square root of $-1$ can still be chosen after forming the state field.
The leading forcing coefficient retains its nonzero slope even in
degree one. The affine and square-root alternatives in
[X156 (9)–(15)](../X156/rigidity.md#L240) thus apply to these formal
data. All those comparisons still need Lean proofs.

## GAPs and qualifications

No GAP in X156 was reported or found. No change to a frozen statement was
proposed or made. The status of [68049543](../../knowledge/graph/68049543.md)
as a reviewed written proof is unchanged.

* The earlier omission of finite generation was a real defect in the
  proposed power rule. In the union of $\mathbb C(z^{1/n})$ at zero with
  $D=d/dz$ and $v(z)=1$, testing $f=z$ forces $\theta=1$ by leading
  order. For $f=1+z^{1/n}$ the leading correction vanishes since
  $v(f)=0$, but $v(Df)=-1+1/n$. No uniform $\sigma>0$ works, for
  **any** choice of $u$. Commit `6ca5af5` fixes the statement and its
  application. The corrected existence proof is still open.
* In [result.md, lines 37–40](result.md#L37), only $\sigma$ must be
  positive. The field element $u$ is nonzero and $\theta$ can have
  either sign or be zero. The Lean definition is correct.
* In [lines 50–53](result.md#L50), the first two coefficient claims
  require $c\ne0$. For $F F''=c/r$ the square-root solutions are
  $F=d\sqrt r$ with $d^2=-4c$. For $c=0$ affine functions solve the
  first equation and constants solve the second. X156 handles this split.

### A shortcut for the open coefficient calculation

For $F$ algebraic over $\mathbb C(r)$, with primes denoting $d/dr$,
set $q=F^2/r$ and $H=r(F')^2-FF'$.
From $FF''=c/r$ one gets $qH'=cq'$. I checked this identity using
`IsRealDeriv` via Lean stdin with only the three standard axioms.
For $c\ne0$, if $q$ were nonconstant, $H/c$ would be algebraic over
$\mathbb C(q)$ with derivative $1/q$ in that coordinate. This is
impossible since an exact differential has zero residue whereas $dq/q$
has nonzero residue at a zero of $q$. Thus $q$ is constant. This
reduces the first coefficient claim to the second. Only the displayed
identity was checked in Lean during review.

## Frozen statement status

The check reported 47 proofs, 14 proved and 33 open. Each open row
lists the named `sorry` dependencies printed by the check.

| Proof | Status or named `sorry` dependencies |
|---|---|
| `QS.AngularDefect.proof` | proved |
| `QS.AngularDefect_witness.proof` | proved |
| `QS.AngularRigidity.proof` | `QS.AngularRigidity` |
| `QS.AngularRigidity_witness_resonant.proof` | proved |
| `QS.AngularRigidity_witness_varying.proof` | proved |
| `QS.AxialStrength.proof` | proved |
| `QS.AxialStrength_witness.proof` | proved |
| `QS.BinormalMixedRigidity.proof` | `QS.BinormalMixedRigidity` |
| `QS.BinormalMixedRigidity_witness.proof` | `QS.BinormalMixedRigidity_witness` |
| `QS.BinormalSliceRigidity.proof` | `QS.BinormalSliceRigidity` |
| `QS.BinormalSliceRigidity_witness.proof` | `QS.BinormalSliceRigidity_witness` |
| `QS.ClosedFrenetCircle.proof` | proved |
| `QS.ClosedFrenetCircle_witness.proof` | proved |
| `QS.CoreActionExtension.proof` | `QS.CoreActionExtension` |
| `QS.CoreActionExtension_witness.proof` | `QS.CoreActionExtension_witness` |
| `QS.DefiniteBoozerDisk.proof` | `QS.DefiniteBoozerDisk` |
| `QS.DefiniteBoozerDisk_witness.proof` | `QS.DefiniteBoozerDisk_witness` |
| `QS.ForceFreeProfile.proof` | `QS.ForceFreeProfile` |
| `QS.ForceFreeProfile_witness.proof` | proved |
| `QS.JointBoozerAtlas.proof` | proved |
| `QS.JointBoozerAtlas_witness.proof` | proved |
| `QS.MagneticTimeAnalytic.proof` | `QS.MagneticTimeAnalytic` |
| `QS.MagneticTimeAnalytic_witness.proof` | `QS.MagneticTimeAnalytic_witness` |
| `QS.PeriodicMomentRigidity.proof` | `QS.MomentField.exists_order_pole`, `QS.MomentField.exists_power_rule`, `QS.MomentField.exists_puiseux_order`, `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw` |
| `QS.PeriodicMomentRigidity_witness.proof` | proved |
| `QS.PreferredHelicity.proof` | `QS.PreferredHelicity` |
| `QS.PressureRigidity.proof` | `QS.PressureRigidity` |
| `QS.PressureRows.proof` | `QS.PressureRows` |
| `QS.PressureRows_witness.proof` | `QS.PressureRows_witness` |
| `QS.PrimitiveRanks.proof` | `QS.PrimitiveRanks` |
| `QS.PrimitiveRanks_witness.proof` | `QS.PrimitiveRanks_witness` |
| `QS.RadialTransport.proof` | `QS.RadialTransport` |
| `QS.RadialTransport_witness.proof` | `QS.RadialTransport_witness` |
| `QS.RankOneCircle.proof` | `QS.RankOneCircle` |
| `QS.RankOneCircle_witness.proof` | `QS.RankOneCircle_witness` |
| `QS.RankOneDisk.proof` | `QS.RankOneDisk` |
| `QS.RankOneDisk_witness.proof` | `QS.RankOneDisk_witness` |
| `QS.RegularAngularAction.proof` | proved |
| `QS.RegularAngularAction_witness.proof` | proved |
| `QS.SingularDefectBounds.proof` | `QS.SingularDefectBounds` |
| `QS.SingularDefectBounds_witness.proof` | `QS.SingularDefectBounds_witness` |
| `QS.TransverseKernelRigidity.proof` | `QS.TransverseKernelRigidity` |
| `QS.TransverseKernelRigidity_witness.proof` | `QS.TransverseKernelRigidity_witness` |
| `QS.ZeroHessianCircle.proof` | `QS.ZeroHessianCircle` |
| `QS.ZeroHessianCircle_witness.proof` | `QS.ZeroHessianCircle_witness` |
| `QS.ZeroHessianMoments.proof` | `QS.ZeroHessianMoments` |
| `QS.ZeroHessianMoments_witness.proof` | `QS.ZeroHessianMoments_witness` |

## Graph evidence

These lines cover algebraicity of $h$ and the local no-pole result
with `PoleData`. The full periodic theorem remains open in Lean.

Lean: QS.PeriodicMoment.IsMixedArcState.isAlgebraic_h, commit 80abc56a460535ba2b2a5becc870e2ce674a2488, check passed

Lean: QS.PeriodicMoment.IsMixedArcState.ordGe_S_of_powerRule, commit 80abc56a460535ba2b2a5becc870e2ce674a2488, check passed
