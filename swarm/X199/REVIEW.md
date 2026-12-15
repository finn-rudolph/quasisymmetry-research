# X199 proof review · Statement 20

Reviewed `9d7bbd3908067bec0f7580841edec6dfaa664511` in `lean-pressure/`.

**Check passed. Statement 20 remains incomplete.** I accept X199's
reduction of `QS.ParticularAlgebraicity.proof` to four named lemmas.
They are `signed_limits`, `fast_branch`, `fast_early` and `fast_pair`
in `QS.ParticularAlg`. The first two require substantial work on
boundary limits and the geometry of the orbit closure. The last two
require finite coefficient calculations. No other `sorry` enters
the target. Its separate witness is unchanged and still open.

## Pressure check

I ran the following from the worktree root on cores 2–3 under the
4096 MB cap. The command took 38 min 22 s including the shared queue.
I used the existing Lake cache and ran no comparator.

```sh
SW_MEM_GB=4 SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 \
  flock -w 7200 swarm/.state/pressure-slot-2.lock swarm/sw lean-pressure X199 check.sh
```

The register and hash checks passed for 174 rows, 136 frozen, and
998 project files. The forbidden-construct scan had zero hits. The
build including tests exited 0. The axiom audit checked 19,998
declarations outside tests. It allowed `Classical.choice`, `Quot.sound`
and `propext`, plus `sorryAx` in `QS/Proofs/` and `QS/Lib/` during
development. The build reported 51 declarations using `sorry`.
Of 88 frozen proof targets, 17 statements and 25 witnesses are proved.
The [status table](#package-status-table) records every dependency
on unfinished lemmas at this commit.

The graph evidence line records the development check only.
Statement 20 still depends on `sorryAx`.

Lean: QS.ParticularAlgebraicity, commit 9d7bbd3908067bec0f7580841edec6dfaa664511, check passed

## Scope of the reduction

[Statement 20](../../lean-pressure/QS/Statements/ParticularAlgebraicity.lean)
retains the particular degrees one and two, P4, and a real finite
Fourier sum for the particular $C_{43}$ with degree three deleted.
The frequency unit is any nonzero real number, with no required
relation to $n$. Constant and zero residuals are included.
[The proof](../../lean-pressure/QS/Proofs/ParticularAlgebraicity.lean)
selects a moving open subinterval for smooth data. It handles $G=0$
separately and obtains analyticity before using the positive chart.
For analytic data it propagates algebraicity of all eight germs across
the original interval, including turns.

The four holes enter through
[`regular_algebraic`](../../lean-pressure/QS/Proofs/ParticularAlgPositive.lean#L44).
Write $p=D\log k+X$, $T=Y_c$ and $G=p^2+T^2$. Let $N$ be the actual
particular residual. The chart gives real profiles, $n\ne 0$, $k>0$,
$Dk\ne 0$, $G>0$, analyticity and the lower identities.
[`Spectrum.poleBound`](../../lean-pressure/QS/Lib/ParticularAlgOrbit.lean#L198)
supplies $v(DN)\le\max(1,v(N))$ in multiplicative notation after
specializing the differential algebra of $N$, for valuations trivial on
the complex scalars. This suffices for the boundary transport in
[X158 §§2–3](../X158/algebraicity.md). Where $v(c)<1$ and both
$1/L_0$ and $N/L_0$ are bounded by one, $v(c(DN)/L_0)<1$ follows
directly. Thus the scaled derivative has zero residue without assuming
$N=0$. The final exclusion of a `FastPlace` uses the Fourier spectrum
again.

## Verdicts on the four new named lemmas

All names below are in `QS.ParticularAlg`. I checked the statements,
their defining predicates and their uses. Each is an exact, plausible,
strictly smaller obligation with available inputs. Each remains open.

### [`signed_limits`](../../lean-pressure/QS/Proofs/ParticularAlgRadial.lean#L91)

**Accept as a reduction.** In the case of algebraic $G$, assuming $p$
transcendental over $\mathbb C(k)$, `Chart.conic` supplies `Conic`.
[`Signed.limit`](../../lean-pressure/QS/Proofs/ParticularAlgNorm.lean#L24)
asks for one valuation on the germ field above infinity, trivial on
$\mathbb C$. With
$E=k\,d/dk$, $g=G/k^2$ and $B=8g+4Eg+2$, it requires $g\to-1/4$,
$w\to a$ with $\operatorname{Re}a\ge0$, stable under Euler
differentiation, and the identity $EB=wB$.

The [Lean derivation](../../lean-pressure/QS/Lib/ParticularAlgReverse.lean)
is $-E$. At zero residue of $X/p$, equation (1) of
[X153 G](../X153/G_algebraic.md) gives $EB=-w_{\rm src}B$.
The transported table in [X158 §2](../X158/algebraicity.md#2-principal-directions-and-the-algebraic-norm-case)
leaves limits $0,-1,-2$ for $w_{\rm src}$. If $B\ne0$, the
choice $w=EB/B$ lies in the algebraic base, so one can extend the
place to the germ field. Euler derivatives of positive-order Puiseux
terms still have positive order. If $B=0$, one can take $w=0$.
This explains why the target need not lift an arbitrary residue-field
element. The two successive place calculations, including the signed
quartic row and exceptional directions, remain substantial. The norm
identity and elimination of the tilt poles are separate deductions.

### [`fast_branch`](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean#L22)

**Accept as a large geometric reduction.** When $G$ is transcendental,
the chart and pole bound are already in scope. The conclusion
provides a [`Frame`](../../lean-pressure/QS/Proofs/ParticularAlgFrame.lean)
over a field $F$ of transcendence degree at most one. It maps the
differential state algebra into $F((z))$, with $k=\kappa/z$,
$\kappa^2=-4$, and $zD=-V(z\partial_z+L)$. The local nilpotence
requirement is coefficient by coefficient. This matches the grading in
[X153 F](../X153/fast.md#grading-at-the-fast-point).

Write $t=U_1, Z=V_2, R=U_3, H=U_4$.
[`Angular`](../../lean-pressure/QS/Lib/ParticularAlgCurve.lean#L22)
only asks for a subalgebra $O$ containing $z,z^2Z$ with
$zt,z^3R$ not both in $zO$. [The lane report](result.md#what-is-open)
describes the intended graded model. The predicate does not separately
require $zt,z^3R\in O$ or that $O$ be graded. This weaker form
suffices for `Angular.excludes`. A surviving projection on the
invariant curve in $z=0$ gives exactly the needed nondivisibility.
The principal directions, last surface, curve and completion from
[X153 P and S](../X153/theorem.md#proof-and-reading-order) with
[X158's modified boundary equation](../X158/algebraicity.md#3-the-last-surface)
remain to be formalized. This is the largest hole. It ends before the
local coefficient comparisons and Fourier contradiction.

### [`fast_early`](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean#L43)

**Accept as a finite coefficient problem.** For any such frame,
`Expansion.regular` supplies vanishing of the negative powers of $N$
from the pole bound. With $A=X_1$ in the normalized frame and
$P=LZ$, `Early` asks for $V_1=0$, $P=n^2+2A^2$ and
$L^2R=0$. When $P=0$ it additionally requires
$LR=n^2t/4+b$ for a complex scalar $b$, and scalar $Z$ if
$t$ is scalar. These are the comparisons through order three of
[X153 F](../X153/fast.md#jet-comparison). For $P=0$,
$A^2=-n^2/2$, so the pivot $32A/3$ in the third residual
coefficient is nonzero. The real-profile comparisons matter here.
`fast_tests` uses the degree bound on $F$ separately to obtain a
scalar $t$. The lemma itself must work without that bound.

### [`fast_pair`](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean#L48)

**Accept as a finite coefficient problem.** In the $P=0$ branch,
[`fast_tests`](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean#L65)
constructs `Initial` from `Early`, the first coefficients and the
degree bound. The two [`FastEquations`](../../lean-pressure/QS/Lib/ParticularAlgFast.lean#L94)
have quadratic parts $36eR^2-12RH$ in $M_8=0$ and
$544eR^2-192RH$ in $5N_7$, up to complex affine terms.
One can use $e=A\ne0$. Here $N_7=[z^0]N$ may be nonzero,
as required by [X158 §4](../X158/algebraicity.md#4-the-fast-point-and-the-two-fourier-extremes).
The later rational descent and degree contradiction are outside this
lemma. The [short calculation](fast.md) also uses $X_2=-n^2-A^2$
and $U_2=0$. These follow from the order-two comparisons but are
absent from `Early` and `Initial`. A shared order-two lemma would
avoid repeating them.

## Coefficient checks outside Lean

I reproduced [fast.txt](fast.txt) exactly with
`SW_THREADS=1 SW_MEM_GB=1 SW_TIMEOUT=120 swarm/sw run X199 swarm/X199/fast.py`
in 3.2 seconds. In a separate 11.8-second check I reran
[the X153 referee's full recurrence](../X153/review/fast_check.py)
without X199's truncation. The unrestricted
[X162 Cartesian rows](../X162/cartesian.py) agree exactly with the
X153 input after differential reductions, with 46, 260, 813 and 2241
terms in $Q,C,M,N$ respectively. After the real-profile substitutions
for $P=0$, the $N_3$ equation is independent of $R,H$ and the log
variable, with the stated pivot in $Z$. Both quadratic parts agree
even leaving $Z$ free. These checks support plausibility. Connecting
the unrestricted reduced $N$ to the frozen residual in Lean and proving
the coefficient identities there remain part of the work.

<details>
<summary>Reproduce the cross-check from the worktree root</summary>

```sh
time SW_THREADS=1 SW_MEM_GB=1 SW_TIMEOUT=120 swarm/sw run X199 - <<'PY'
import runpy, sys
sys.path[:0] = ["swarm/X153", "swarm/X162"]
import cartesian as disk
g = runpy.run_path("swarm/X153/review/fast_check.py",run_name="__main__")
n3 = g["coefficients"](*(g[j][:4] for j in "XVU"), "N")["N"]
assert all(not n3.derivative(j) for j in ["R","H","w"])
assert n3.derivative("Z") == 32*g["S"]*g["n"]/3
print("N3 independent of R,H,w, pivot in Z =",n3.derivative("Z"))
r = g["r"]
rows = disk.reduced(disk.raw(top=4,plateau=False),width=4)
for key,f in rows.items():
    assert all(i<=0 or name in r.g for name,i in zip(disk.names,f.degrees()))
    assert f.compose(*(r.g.get(name,r.zero) for name in disk.names)) == g["F"][key]
    print(key,len(f),"exact agreement")
print("X162 full profile reduction vs X153, PASS")
PY
```

</details>

## GAPs and frozen statements

The lane reported no mathematical GAP, and I found none in the four
reductions. The unfinished proofs above are formalization work.
No frozen change was proposed. Relative to
`ffca1b8`, the only pre-existing Lean file changed is the assigned
proof stub. The witness remains separate. The review leaves the
existing mathematical evidence for [40380b5f](../../knowledge/graph/40380b5f.md)
unchanged.

## Package status table

The table omits the `QS` namespace. Each row gives the audit of the named
statement and its `_witness` companion. Both columns refer to `.proof`.
**Self** means the only hole is the named target itself, including the
suffix for a witness. A dash means there is no entry. Letters refer to
the groups of named holes below, with + denoting union.

| Statement | Proof | Witness |
|---|---|---|
| `ActiveClockField` | Self | Self |
| `AngularDefect` | Proved | Proved |
| `AngularRigidity` | D + M + S + T + J + Z + C + `DefiniteCircle` | Proved (`witness_resonant`, `witness_varying`) |
| `AxialStrength` | Proved | Proved |
| `BinormalKernelRotation` | Self | Proved |
| `BinormalMixedRigidity` | D + M | Self |
| `BinormalSliceRigidity` | D + S | Self |
| `BinormalTraceRotation` | Proved | Proved |
| `CircleRotation` | J + C | Proved |
| `ClockCurveExclusion` | Self | Self |
| `ClosedFrenetCircle` | Proved | Proved |
| `CoreActionExtension` | Proved | Proved |
| `CubicFirstExclusion` | Self | Self |
| `DefiniteBoozerDisk` | `DefiniteDisk.exists_local_disk` | Self |
| `DefiniteCircle` | Self | Self |
| `ForceFreeProfile` | D + M + S + T + J + Z + C + `DefiniteCircle` | Proved |
| `FormalRotation` | Proved | Proved |
| `IndependentClockDimension` | Self | Self |
| `IndependentClockExclusion` | Self | Self |
| `JointBoozerAtlas` | Proved | Proved |
| `MagneticTimeAnalytic` | Proved | Proved |
| `NonzeroPairingJoin` | J | Proved |
| `ParticularAlgebraicity` | P | Self |
| `ParticularConics` | Self | Self |
| `ParticularPlaces` | Self | Self |
| `PeriodicMomentRigidity` | Proved | Proved |
| `PreferredHelicity` | Proved | — |
| `PressureP6Rigidity` | Self | Self |
| `PressureRigidity` | D + M + S + T + J + Z + C + `DefiniteCircle` | — |
| `PressureRows` | Self | Self |
| `PrimitiveRanks` | Proved | Proved |
| `PropagateRotation` | J + Z | Proved |
| `QuarticRigidity` | Self | Self |
| `RadialTransport` | Proved | Self |
| `RankOneCircle` | D + M + S + T | Self |
| `RankOneDisk` | D | Self |
| `RegularAngularAction` | Proved | Proved |
| `ResonantAzimuthal` | Proved | Proved |
| `SingularDefectBounds` | Proved | Proved |
| `TransverseKernelRigidity` | T | Self |
| `ZeroHessianCircle` | Proved | Proved |
| `ZeroHessianMoments` | Proved | Proved |
| `ZeroHessianRotation` | Self | Proved (`witness`, `witness_quartic`) |
| `ZeroPairingJoin` | Z | Proved |

| Group | Named holes |
|---|---|
| D | `RankDisk.exists_gauged_disk`, `RankDisk.jet_velocity`, `RankDisk.rows` |
| M | `RankMixed.formal_moving_arc`, `RankMixed.row31_reduced`, `RankMixed.row4_reduced` |
| S | `RankSlice.drift_arc_S_const`, `RankSlice.row_jets`, `RankSlice.slice_vanishes` |
| T | `RankTransverse.constantInvariants`, `RankTransverse.movingInvariants` |
| J | `NonzeroJoin.carleman_unique_continuation` |
| Z | `zeroJoin_fixed_mode`, `zeroJoin_high_modes` |
| C | `BinormalKernelRotation`, `ZeroHessianRotation` |
| P | `ParticularAlg.fast_branch`, `ParticularAlg.fast_early`, `ParticularAlg.fast_pair`, `ParticularAlg.signed_limits` |
