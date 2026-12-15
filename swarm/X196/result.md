# X196 · Rotation near a zero-Hessian core

**39 is proved except for two named local `sorry` lemmas and the unfinished
dependencies in 32 and 33.** No mathematical GAP identified in the sources.
No proposed change to a frozen statement.

[ZeroHessianRotation.proof](../../lean-pressure/QS/Proofs/ZeroHessianRotation.lean)
has exactly the type of [39](../../lean-pressure/QS/Statements/ZeroHessianRotation.lean).
Its last step uses `CoreZero.Background.reduce` with 33, 32, 06, 07,
08 and an exclusion of the case without a rotational shell using 31.
[CoreZeroOpen](../../lean-pressure/QS/Proofs/CoreZeroOpen.lean) contains
the assembly and both local holes. The proof is independent of 40.
The only `CircleTube` imports in the transitive closure are the auxiliary
modules `Geometry`, `Orbit` and `Resonant`. No statement, witness,
other rotation proof or vacuum file was changed.

## Open lemmas

Both have namespace `QS.CoreZero.Background`. A background is the data of
39. [Ready](../../lean-pressure/QS/Proofs/CoreZeroBackground.lean) is
proved on an open neighborhood of the circle. It supplies the positive
pairing region, the explicit fit, [M247's](../M247/result.md) equations
for each frozen rotation, and the estimates of 06–08. Write $s$ for
$\|D\Psi\|+\|D^2\Psi\|$ in this report. `SmallFit` gives $O(s^2)$
control of $K-R_z$ through five spatial derivatives along the orbit
after shrinking. It is proved.

### 1. critical_gain

Prove [HighModes](../../lean-pressure/QS/Proofs/CoreZeroHighModes.lean).
Let $z_i$ be any sequence in the fit domain with $M_{16}(z_i)>0$
whose full orbits satisfy [Critical](../../lean-pressure/QS/Proofs/CoreZeroOrbit.lean)
for every choice of one phase per orbit. These are nonzero speed,
critical for total pressure along the field, approaching the core,
with the explicit tangencies, $\|D\Psi\|=o(s)$, steep normal current
and slope bound. Write $a$ for the maximum modulus of the physical
complex shear $\lambda=(N+iL)\cdot\nabla_{N+iL}B$ on the orbit.
The required estimates, eventually with one constant, are
$$
 M_{16}\le C\|\chi\|_2,\qquad
 M_j\le C M_{j+1} a^2\quad (j=14,15,16).
$$
The norms use Lebesgue measure in action time over one period.
$M_j$ is the norm of M247's full Cartesian jet sum through order $j$
for $U,V$. [CoreZeroChooser](../../lean-pressure/QS/Proofs/CoreZeroChooser.lean)
defines $\chi=\Pi_{16}(V\cdot N)$ exactly with the $(6,7)$ functional
of X168. Its inner slots are fixed at the evaluation point. The normal
in the scalar field $V\cdot N$ varies.

**Why open.** This is (O6) including the last-index argument immediately
after it. The required relative lower-order control, the transverse
reduction (49)–(59), and the elimination of both real streams in (O7)
are substantial remaining proofs. The quadratic absolute estimate alone
does not compare two potentially much smaller $M_j$. In particular
one cannot discard the term with $h k E_{j+1}$ solely because $h k$
is small. The estimates must cover arbitrarily small $k$ and shear.
The full Cartesian and transverse norms must be compared in that proof.

**Use.** `HighModes.modal` obtains $a>0$ from the last index and
$M_{14}=O(a^4 M_{16})$ from the other two. Recovery, compact bounds and
`Frame.JetCost.spinBound` control the oscillation of shear by $O(a^2)$,
so its modulus is at least $a/2$ at every phase eventually.
[CoreZeroModal](../../lean-pressure/QS/Proofs/CoreZeroModal.lean)
gives the fitted error through 13 in units of $a^4 M_{16}$ and the other
parts of `Gain`. The integral comparison `Gain.pick` then chooses one
phase satisfying all four pointwise comparisons in (R3).

### 2. pressure_elimination

After shrinking the fit neighborhood, construct a single set of
coefficients as in [Elimination](../../lean-pressure/QS/Proofs/CoreZeroResponse.lean).
This is a pointwise problem, independent of the selected sequences.
For all fit points $z$ and spatial points $x$ in that neighborhood require

* the smooth identity $\lambda^2 d\chi_z=\Omega\chi_z+S_z$ on a
  neighborhood of $x$ with the parameters at $z$ frozen,
* smooth $A_*,P,Q$ with $\Omega(K)-A_*\lambda=P N\Psi+Q L\Psi$,
  $A_*$ and $\Omega(N)$ nonzero on the core, and
  $\Omega(L)-i\Omega(N)=D_0\lambda$ for a scalar multiplier $D_0$
  continuous at the core,
* the bound `Response` for the Lie derivative of $\Omega$ along $K$
  and one $L$ derivative, with a fixed unit-ball argument, by a constant
  times a bound on the fitted error through order 13,
* the seven bounds `Remainder` in **unscaled** pointwise Cartesian jet
  sums $J_{14},J_{15},J_{16}$. The value costs $J_{14}$. The fixed-slot
  $L$ derivative and transverse exterior derivative cost $J_{15}$.
  The $K$ slot costs $sJ_{14}$. Its $L$ derivative and $dS_z(u,K)$
  cost $sJ_{15}+J_{14}$. One $L$ derivative of the latter costs
  $sJ_{16}+J_{15}$.

**Why open.** One needs the explicit three-degree pressure elimination
[X168/amplitude](../X168/amplitude.md) with natural coefficients,
the limiting diagonal checked for a general zero-Hessian circle, and
(O2) on the lower rows. The order-only conclusions of M247 (6) and
(7) do not themselves provide the diagonal or rigid covariance.
The particular coefficient expressions must be tracked through the
prolongations and the moving plane. No division by $\lambda$ is available
in this calculation.

**Use.** `Elimination.estimates` proves the normalized bounds, the
Cartan identities with fixed test slots and the differentiated angular
drift estimates. `Estimates.no_gain` in
[CoreZeroReduction](../../lean-pressure/QS/Proofs/CoreZeroReduction.lean)
applies the cleared differential identities and the current contradiction
at the phase from the first lemma.

[Continuation notes](continuation.md) give a possible shorter proof of
the relative lower estimate, and a dual divisibility calculation for
the pressure rows. Both are mathematical suggestions awaiting verification.

## Proved reductions and departures from the sources

* **Shell and zero speed.** [CoreZeroShell](../../lean-pressure/QS/Proofs/CoreZeroShell.lean)
  uses 33 below a cutoff with positive pairing. Any rotational shell
  there suffices. Continuity and order zero of the core agreement
  identify its affine field, including the orientation. By 32 any open
  interval of zero speed supplies a shell. Otherwise nonzero speed
  levels are dense. This covers locally constant primitives and allows
  zeros accumulating at the axis. There is no assumption of a nonzero
  quartic, any first visible degree, or a varying pressure.
* **Fit and recovery.** At a base point $z$ normalize
  $K\times(DK\,K)$ to obtain $e_z$ and put $o_z=z+e_z\times K(z)$.
  Near the core these are smooth, agree with the given axis on the
  core and kill the departure in value and the vertical component of
  its first angular derivative at $z$. This replaces fitting four
  Fourier coefficients. Use $R_z$ with both parameters fixed in every
  spatial row, including the pressure variations. For the supremum
  part of (O3), [CoreZeroKernel](../../lean-pressure/QS/Proofs/CoreZeroKernel.lean)
  integrates by parts against a vector rotating with the fit.
  The denominator is a smooth integral positive on core pairs. This
  avoids a lifted longitude and gives a bound by one more Cartesian
  derivative, valid also at zero mass.
* **First descent before selection.** [CoreZeroChart](../../lean-pressure/QS/Proofs/CoreZeroChart.lean)
  uses cylindrical strain and divergence, the spatial current defect
  estimates of 08, and the period. Normalize a bad sequence by the
  largest jet with weight two per meridional derivative and one per
  angular derivative. [CoreZeroStair](../../lean-pressure/QS/Proofs/CoreZeroStair.lean)
  kills the resulting table by induction from the low periodic equations.
  The possible third meridional derivatives of the inclination ratios
  enter with a real coefficient, handled by periodic integration of
  a skew expression. No agreement with the vacuum field in degree
  three is presumed. A height primitive handles every pure radial
  mean and a separate scalar primitive handles the clock. A first pass
  at higher weight supplies the extra derivatives for the quadratic
  pass at weight eleven. The detailed identities are in [NOTES](NOTES.md).
* **Selection.** One-sided estimates for the two support faces of the
  shrinking solids allow corners in the maximizers. A touching quadratic
  gives the Hessian minorant and the trace estimate controls its slope.
  Two scalar maximizations and the secant estimate of 06 give strict
  derivative ratios on nearby earlier supports, permitting the use of
  density. [CoreZeroGraph](../../lean-pressure/QS/Proofs/CoreZeroGraph.lean)
  takes a local magnetic extremum of least finite positive order in a
  strip. The implicit graph of the preceding derivative contains all
  nearby extrema. Persistence supplies the arc. Magnetic analyticity
  rules out infinite order at nonzero speed.
* **Inactivity.** On an entirely inactive arc the recovery bound gives
  equality with the fitted field through second order at the base
  points. The axis and affine intercept are then constant along the
  arc. On the lifted sheet use spatial jet induction from the transports
  of $U,V$ and transversality. Only one derivative along the sheet
  is needed. [CoreZeroPropagate](../../lean-pressure/QS/Proofs/CoreZeroPropagate.lean)
  propagates equality using 31 on the magnetic trajectories themselves.
  This produces a shell. Hence in the remaining case there are active
  orbits to which `critical_gain` applies.
* **Stationary contradiction.** Normalize at the chosen point by a
  constant, cross the amplitude equation before division, and use a
  transverse and two angular equations. The moving-frame trace proof
  commutes the derivatives of $N\Psi,L\Psi$ directly. It gives the
  contracted versions of (R8) with multiplier $i|B|$. Write
  $y=(N-iL)\lambda$, $z=L\lambda$, $m=D^2\lambda(L,N-iL)$,
  $d=N\Psi$, and $c=2\Omega(K)-A_*\lambda$. The crossed equations give
  $y+2iz=O(s)$, $cy=O(\lambda s)$ and $cm+A_*zy=O(sy)$.
  The trace and contact estimates give $s=o(y)$ and $dm=O(sy)$,
  using both mixed and binormal entries of the affine current law.
  Since $c-A_*\lambda=O(d)$, the first angular estimate gives
  $c=o(\lambda)$ and $c=O(d)$. The second gives $z=O(s)$, a
  contradiction. [CoreZeroContact](../../lean-pressure/QS/Proofs/CoreZeroContact.lean)
  proves this even when the current slope is zero. The proof needs
  neither a lower bound on the pressure derivative nor a separate
  isotropy test on the Hessian of the current.

## Reusable points

The recovery kernel, the transfer of spatial vanishing from a transverse
sheet, the minimum-order extremum argument, and the cleared stationary
obstruction can be used separately. The explicit fit can also be tested
directly on the four rigid modes by `fit_kills_rigid`. In particular the
more general recovery and contact lemmas do not require a specific order
of vanishing for the primitive. These observations give no reason to
alter the hypotheses of 39.

## Verification

The last Lean commit is `0553636`. The target build passed with 6,517
jobs. The full check passed at 01:35 EST with the following command
from the worktree root.

```sh
SW_TIMEOUT=2400 SW_MEM_GB=4 flock swarm/.state/pressure-slot-1.lock swarm/sw lean-pressure X196 check.sh
```

The register and frozen hashes passed. There were zero forbidden hits.
The full build passed with 9,268 jobs. Both frozen witnesses for 39 are
marked proved. The closure reported for `QS.ZeroHessianRotation.proof`
contains precisely these unfinished declarations.

| Statement | Unfinished declaration |
|---|---|
| 39 | `QS.CoreZero.Background.critical_gain` |
| 39 | `QS.CoreZero.Background.pressure_elimination` |
| 33 | `QS.NonzeroJoin.carleman_unique_continuation` |
| 32 | `QS.ResonantBand.jet_energy` |
| 32 | `QS.ResonantBand.jet_moment` |

In the audit of the `CoreZero` modules, only the two open declarations
and their caller `Background.exclude` use `sorryAx`. The two open steps
exceeded the lane's per-step time allowance. The pressure check allows
named unfinished proofs, so 39 remains incomplete.

The worktree index is read-only inside the sandbox. I committed named
files with the approved Git commands and ran `swarm/sw sync X196`.
Its redundant Git add reported the read-only index lock. The lane
commits are on branch `X196`.
