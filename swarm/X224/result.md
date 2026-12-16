# X224 · Angular exclusion for statement 20

**The fast-frame contradiction is proved in Lean at `7dd09f0`.**
[Statement 20](../../lean-pressure/QS/Statements/ParticularAlgebraicity.lean)
still requires the 17 inherited lemmas that produce the frame.
X224 added no admissions, found no mathematical GAP and proposes no
change to a frozen statement. The separate witness proof remains
admitted and is outside this lane.

## What changed

[`Fast.Rows.exclusion`](../../lean-pressure/QS/Proofs/AlgFastRowsFinish.lean)
rules out an angular frame on the moving positive-norm chart once its
residual is regular. It uses only Laurent orders −6, −5 and −3 of
$C_{43}$ on `d.without 3`. Its constant coefficient is free. The argument
needs no transcendence-degree bound on the coefficient field.

The [proof map](fast.md) gives the comparisons and their Lean lemmas.
X218's unrestricted residual identity and fast degree bound justify
using the pilot polynomial. The fourth-order product identity and
$C_3-18U_1Q_2$ force scalar $U_1$. Combining $2M_4-3Q_3$ in packed
scales then gives scalar $V_2$, dispensing with X250's use of $N_3$.
The highest parts of M at orders 8 and 14 force scalar $U_3$ even
when $U_3$ and $U_4$ are algebraically dependent. Applying
`Angular.excludes` with slope zero gives the contradiction.

The only use of `fast_early` and `fast_pair` was through `fast_tests`,
`Tests.force` and `fast_of_transcendental_norm` in the positive-norm
proof. The new `norm_algebraic` discharges that use directly. Neither
old auxiliary statement is needed or claimed. The Fourier condition
still supplies the pole bound. The second spectral test drops out.

## Targeted verification

ORCH job **33276119** passed on
`7dd09f0f3b2110209eeb96b9462502b932c9d205` with Lean 4.36.0, using
the cache from job 33272138. The build completed successfully with
8,193 Lake jobs including cache hits. The full job took 1 h 27 min 41 s
and exited 0. No Lean source changed after this check.

```sh
lake build QS.Proofs.AlgFastRowsFirst QS.Proofs.AlgFastRowsScalarChecks \
  QS.Proofs.AlgFastRowsFinish QS.Proofs.ParticularAlgSurface \
  QS.Proofs.ParticularAlgPositive QS.Proofs.ParticularAlgebraicity
```

I compared the delivered [consumer log](../../rounds/R24/cluster_out/X224_consumers/consumers_33276119.txt)
and [nine axiom reports](../../rounds/R24/cluster_out/X224_consumers/axioms_33276119.txt)
byte for byte with their copies at integration commit `4383a2a`.
All nine names match the request. Below, “standard” means exactly
`propext`, `Classical.choice` and `Quot.sound`.

| Declaration under `QS.ParticularAlg` unless fully qualified | Axioms | Role |
|---|---|---|
| `Fast.Rows.Code.Low.residual_checks` | `propext` | Four residual identities in one direct check |
| `Fast.Rows.Code.Low.scalarChecks` | `propext` | Five scalar support conditions in one direct check |
| `Fast.Rows.Bridge.projections` | Standard | Transfer from the actual regular residual |
| `Fast.Rows.third` | Standard | High orders force scalar third spin coefficient from the initial data |
| `Fast.Rows.exclusion` | Standard | Full contradiction on the angular frame, with both checks applied |
| `fast_branch` | Standard and `sorryAx` | Unchanged application of `Fast.Branch.construct` |
| `norm_algebraic` | Standard and `sorryAx` | Uses `fast_branch`, frame regularity and the proved exclusion |
| `regular_algebraic` | Standard and `sorryAx` | Uses `norm_algebraic` in the positive-norm case |
| `QS.ParticularAlgebraicity.proof` | Standard and `sorryAx` | Calls `regular_algebraic` on the positive subarc |

Both direct checks exceeded the 5 GB workstation allocation. The initial
cluster runs passed individually for the residual at `2af57c8` (33272138)
and the scalar tests at `1743ccd` (33272477). The combined build checked
the final organization with `scalarTests` defined in `AlgFastRowsScalarInputs`.
I used those results without repeating the large checks locally.
The [local checks](verification.txt) include the internal exact
[recurrence replay](check.py) at `90a5b16` and the earlier axiom reports
at `45aad3c`. The package audit and comparator remain with integration.

## Why the four downstream reports are inherited

I matched every warning for an admitted declaration in the combined log
to the theorem at the same file and line in the launch revision `d058df9`.
All 17 are in X223's unchanged `AlgFastBranch` modules. The body of
[`fast_branch`](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean)
is unchanged as well. Before the caller switch, `Fast.Branch.construct`
already reported `sorryAx`. The [local reports](verification.txt) show
only standard axioms for the spectral pole estimate, `signed_limits`,
`radial_of_norm`, `tilt_of_components`, `lower_of_three`, `zero_algebraic`
and `propagate`. The new exclusion is clean in the combined build.
The four reports thus trace one dependence on the construction through
[Surface](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean),
[Positive](../../lean-pressure/QS/Proofs/ParticularAlgPositive.lean) and
[the frozen theorem's proof](../../lean-pressure/QS/Proofs/ParticularAlgebraicity.lean).

## What remains on 20

[`Fast.Branch.construct`](../../lean-pressure/QS/Proofs/AlgFastBranchFinish.lean)
first obtains a principal direction at a generic pole of the norm,
then selects the signed curve leading to an angular frame. All remaining
obligations in this proof occur **before** the new contradiction.
[X223's open-lemma list](../X223/result.md#open-lemmas) gives the
individual inputs. The following map uses names relative to `Fast.Branch`.

### Principal directions · 11 lemmas

[`principal`](../../lean-pressure/QS/Proofs/AlgFastBranchPrincipal.lean)
assembles the following [pole tests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).

| Open lemma | Missing argument and use |
|---|---|
| `principal_faces` | Prove the projective cover through weight 16 and the stationary classification for the initial case split. |
| `Angle.moving` | Apply the conic rank test to exclude nonzero angular velocity away from isotropic norm. |
| `Angle.axis` | Exclude the two zero-velocity points after the proved reduction to $v^2=1$. |
| `Isotropic.tilt` | Rule out nonzero tilt on the finite isotropic face so the principal direction follows. |
| `Isolated.exclude` | Eliminate the isolated spin direction by the two successive leading systems. |
| `LargeTilt.exclude` | Complete the large tilt comparison at the generic norm pole, including the exceptional lifts. |
| `Vertical.line` | Establish the rank-four exclusion on the moving vertical line away from $\beta/\alpha=-j$. |
| `Vertical.axis` | At equality, isolate the axis and construct its stable local ring so `Vertical.fixed` can apply the opposite-rate obstruction. |
| `Vertical.beta` | Prove the order filtration and cyclic leading equations excluding the pure beta direction. |
| `Station.first` | Evaluate the weight-seven residual and principal derivative at $(x,a,v^2)=(0,2/3,-145/117)$ for the stationary contradiction. |
| `Station.second` | Obtain the same two evaluations at $(1,1,0)$ with leading coefficient $-384$. |

### Signed boundary · 6 lemmas

[`Signed.select`](../../lean-pressure/QS/Proofs/AlgFastBranchSelection.lean)
uses the residual lift to obtain a path. [The first path](../../lean-pressure/QS/Proofs/AlgFastBranchStar.lean)
either lands in the required chart or gives a secondary point.

| Open lemma under `Signed` | Missing argument and use |
|---|---|
| `signed_lift` | Put $(1+t_0)^m\ell y_0 c_0^5 N$ in the horizon algebra for some $m$ to obtain the section equation. X218 supplies the arclength identity. The signed substitution and the two stationary specializations above remain open. |
| [`Path.mixed_products`](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean) | Show $x^8y^7=0$ when $v=0$ and $x^{14}y^2=0$ in the complementary mixed case. This forces $x=0$ or $y=0$ at the star. |
| `Path.axis_products` | Establish the five homogeneous implications on the axes for `Slots.choose`. |
| `TiltCurve.quadratic` | At $x=1$ prove the linear and projected quadratic inclusions in the normal ideal to apply the cubic and transverse exclusions. |
| [`Path.middle_series`](../../lean-pressure/QS/Proofs/AlgFastBranchSecondary.lean) | For $b=2$ prove the first tilt coefficient is nonzero and derive the order-three and order-four conditions used by `incompatible`. |
| `Path.right_coefficients` | For $b=3$ show the second tilt and spin coefficients vanish so `right_series` yields the landing. |
