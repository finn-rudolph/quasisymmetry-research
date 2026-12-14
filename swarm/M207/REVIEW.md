# M207 proof review · Taylor series in the pressure proof

**ACCEPTED for the Taylor library and mixed-arc transfer.** The reduction to
one formal lemma is valid. That lemma remains open. Periodic moment rigidity
(10) and the pressure rows (19) both remain open in Lean.

## Check

I ran `SW_CORES=4-7 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M207 check.sh`
in the clean worktree at `38a9415d9894dd62cc3eff0c10c46bdfcf6339ba`.
**PASS**, exit 0, 4096 MiB scope, without comparator.

| Check | Result |
|---|---|
| Register and hashes | 104 rows, 70 frozen, 248 project files. All frozen hashes matched. |
| Forbidden constructs | 0 hits |
| Build including tests | Exit 0. Of 29 declarations using `sorry`, one is new in M207. |
| Axioms | 3,597 declarations outside tests. The allowed axioms were `propext`, `Classical.choice`, `Quot.sound`, plus the development allowance for `sorryAx` in proofs and library files. |

The check also noted 16 entries in review without files, covering binormal
moments and rank one. All predate M207. Relative to launch `4e313f6`, the
lane added five library modules, one proof module, one test module and its
notes and report. No existing file changed.

## M207 declarations

I checked 103 explicitly named public declarations with `#print axioms`
via `swarm/sw lean-pressure M207 lake env lean --stdin`. All 86 in
`QS.TaylorField` and 15 of 17 in `QS.PeriodicMoment` use only standard
axioms. The last two rows identify the entire new dependence on `sorryAx`.

| Declaration or group | Status |
|---|---|
| `TaylorFieldSeries`, `TaylorFieldLaurent` | Proved. Taylor coefficients, germ locality, arithmetic including inversion at a nonzero value, ordinary derivative and Leibniz rule, constants, injective real-to-complex Laurent map and conjugation. |
| `TaylorFieldAnalytic`, `TaylorFieldReal`, `TaylorFieldClock` | Proved. Analytic continuation of an identity, polynomial evaluation, real sums of squares, descent of a complex relation, and the nonzero clock with derivative $i\kappa U$ and conjugate $U^{-1}$. |
| `IsMixedArcSystem.map`, `IsMixedArcSystem.exists_h`, `isMixedArcSystem_taylor`, `mixedArc_laurent`, `mixedArc_laurent_exists_h` | Proved. Both rows transfer, $w,x,y,w',m'$ are nonzero in the Laurent field on a mixed arc, and the identities in [X156 (2)](../X156/rigidity.md#L56) hold. |
| `mixed_arc_relation_of_formal` | Proved assuming a relation at one center and real analyticity of $m,w$ on the arc. |
| `formal_mixed_arc_S_const` | Open, the sole new `sorry`. |
| `mixed_arc_S_const_of_formal` | Depends only on `QS.PeriodicMoment.formal_mixed_arc_S_const` among unfinished proofs. |

## The new open lemma

[`QS.PeriodicMoment.formal_mixed_arc_S_const`](../../lean-pressure/QS/Proofs/TaylorFieldMixedArc.lean#L279)
is **ACCEPTED as an open lemma**. For $w,x,y,m$ in $\mathbb R[[X]]$ with ordinary
formal derivative $D$, it assumes the [five system equations](../../lean-pressure/QS/Proofs/TaylorFieldMixedArc.lean#L51),
$E>0$, $w(0)>0$, $x(0)y(0)\ne 0$ and $(p_1,p_2,p_3)\ne (0,0,0)$. It asks for
$D S=0$. I compared $S,G,T$ and both differentiated rows with the
[frozen definitions](../../lean-pressure/QS/Defs/Moments.lean#L19).
The term $-m D S$, both independent mean subtractions, the inverse
squares and all free real parameters are retained.

**Use and scope.** At each interior point the smooth equations hold on a
neighborhood. `isMixedArcSystem_taylor` supplies the system there and the
constant coefficients supply all three center conditions. The constant
coefficient of $D S$ recovers the ordinary $S'$ at that point. The
[`type_of%` test](../../lean-pressure/QS/Tests/TaylorFieldTests.lean#L21)
checks the precise M204 interface. I also checked a separate implication
in Lean via stdin, taking `type_of% @formal_mixed_arc_S_const` as an explicit
hypothesis and deriving `type_of% @mixed_arc_S_const`. Its axiom list
contained only the three standard axioms.

The lemma isolates the algebra at one center. It requires no convergence,
interval, or continuation of a polynomial relation. It leaves the passage
between functions and series to proved lemmas, and the exclusion of motion,
other directions and period closure to [M204](../M204/REVIEW.md).
The formal proof still needs the transcendence degree bound, Puiseux
comparisons and pole analysis of [X156 §§2–4](../X156/rigidity.md#L56).
Neither of M204's open lemmas has been discharged.

**Plausibility.** The [accepted argument](../X156/REVIEW.md#L184) uses
field identities and expansions of algebraic extensions for the dimension
bound and dependence of $m,w$. The formal Laurent field has constants $\mathbb C$.
Here $r(0)=x(0)^2+y(0)^2>0$, and $w'=2wx$, $m'=2y/w$ have nonzero constant
coefficients. In the linear forcing case the leading coefficient
$3p_1 w-\alpha$ in X156 (3) is therefore nonzero as a series, even if
its constant term vanishes. For $\nu=1/w$, $\nu'=-2x/w$ is a unit and
$m_\nu=m'/\nu'=-y/x$. Thus $1+m_\nu^2=r/x^2$ has positive real constant
coefficient. Once dependence
is proved, the energy equation gives
$(\nu')^2=(4E\nu^2-\nu)/(1+m_\nu^2)$, the input for the
[one-variable pole argument](../X156/rigidity.md#L388). These checks
support applying that argument without assuming the original series converge.

One distinction matters for reuse. [`mixedArc_laurent`](../../lean-pressure/QS/Proofs/TaylorFieldMixedArc.lean#L347)
and `mixedArc_laurent_exists_h` take smooth functions. Inside the open
lemma the inputs are arbitrary formal series. I checked directly in Lean
that `IsMixedArcSystem.map` with `realToLaurent` and
`realToLaurent_inv` transfers those inputs and that
`realToLaurent_sq_add_sq_ne_zero` gives $r\ne 0$, using only standard axioms.
The generic `IsMixedArcSystem.exists_h` is the applicable form of (2).

## GAPs and proposed changes

No mathematical GAP was reported or found. A flat smooth function shows why
one center alone cannot propagate a general smooth identity. Analyticity is
sufficient for the lane's one-center continuation theorem. Deriving that
regularity from the ODE remains unformalized. The pointwise reduction above
avoids that step. The clock results supply library lemmas for 19. Oscillator
amplitudes and the finite extension argument remain outside this work.

No frozen change was proposed or made. The [proposal](result.md#proposed-changes)
to replace the proof of M204's `mixed_arc_S_const` would change only the
proof dependencies. It has not been applied. No proof of a frozen statement
currently depends on the new `sorry`.

## Frozen statement status

The check reported 37 statements, 10 proved and 27 open. Each row below
gives the status of `QS.<name>.proof`. The right column uses the names
printed by the check.

| Name | Status or named `sorry` dependencies |
|---|---|
| `PeriodicMomentRigidity` | `QS.PeriodicMoment.mixed_arc_S_const_of_dependent`, `QS.PeriodicMoment.mixed_arc_dependent` |
| `PeriodicMomentRigidity_witness` | proved |
| `PressureRows` | `QS.PressureRows` |
| `PressureRows_witness` | `QS.PressureRows_witness` |
| `AngularDefect` | proved |
| `AngularDefect_witness` | `QS.AngularDefect_witness` |
| `AngularRigidity` | `QS.AngularRigidity` |
| `AngularRigidity_witness_resonant` | proved |
| `AngularRigidity_witness_varying` | proved |
| `AxialStrength` | `QS.AxialStrength` |
| `AxialStrength_witness` | `QS.AxialStrength_witness` |
| `ClosedFrenetCircle` | proved |
| `ClosedFrenetCircle_witness` | proved |
| `CoreActionExtension` | `QS.CoreActionExtension` |
| `CoreActionExtension_witness` | `QS.CoreActionExtension_witness` |
| `DefiniteBoozerDisk` | `QS.DefiniteBoozerDisk` |
| `DefiniteBoozerDisk_witness` | `QS.DefiniteBoozerDisk_witness` |
| `ForceFreeProfile` | `QS.ForceFreeProfile` |
| `ForceFreeProfile_witness` | proved |
| `JointBoozerAtlas` | proved |
| `JointBoozerAtlas_witness` | proved |
| `MagneticTimeAnalytic` | `QS.MagneticTimeAnalytic` |
| `MagneticTimeAnalytic_witness` | `QS.MagneticTimeAnalytic_witness` |
| `PreferredHelicity` | `QS.PreferredHelicity` |
| `PressureRigidity` | `QS.PressureRigidity` |
| `PrimitiveRanks` | `QS.PrimitiveRanks` |
| `PrimitiveRanks_witness` | `QS.PrimitiveRanks_witness` |
| `RadialTransport` | `QS.RadialTransport` |
| `RadialTransport_witness` | `QS.RadialTransport_witness` |
| `RegularAngularAction` | proved |
| `RegularAngularAction_witness` | `QS.RegularAngularAction_witness` |
| `SingularDefectBounds` | `QS.SingularDefectBounds` |
| `SingularDefectBounds_witness` | `QS.SingularDefectBounds_witness` |
| `ZeroHessianCircle` | `QS.ZeroHessianCircle` |
| `ZeroHessianCircle_witness` | `QS.ZeroHessianCircle_witness` |
| `ZeroHessianMoments` | `QS.ZeroHessianMoments` |
| `ZeroHessianMoments_witness` | `QS.ZeroHessianMoments_witness` |

## Graph evidence

Lean: QS.PeriodicMoment.mixedArc_laurent, commit 38a9415d9894dd62cc3eff0c10c46bdfcf6339ba, check passed
