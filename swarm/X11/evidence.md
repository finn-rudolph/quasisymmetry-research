# X11 evidence ledger (completed numerical search)

## Proven statement

**LEMMA:** On regular finite class-(b) chart jets with b0=1, |u0|>0 and
e_s0>0, positive physical similarity exchanges e_s0=1/free |u0| with
|u0|=1/free e_s0. X5's normalized affine-fiber residual equals the ordinary
residual on the latter slice. Complete proof: unit_gauge.md. The same file
proves E=|beta beta_p|/|u0|^2 on feasible charts and the exact fixed-E constraint.

The reflection lemma in the same file exchanges positive/negative e_s0 with
C,D sign reversal and preserves finite-stage residual norms. The separate
numerical sanity check runs/reflection_check.json gives zero residual-sign
and involution errors and identical rank/Killing invariants. This check is
supporting evidence; the explicit transformation proof establishes the lemma.

## Numerical precision audits (CLAIM)

All projected residuals below still use a FLOAT fiber basis. The independent
mpmath evaluator uses60 decimal digits; constraints are evaluated at that
precision after scaled iterative refinement. This is not interval validation,
a40-digit stage11 zero, or a proof of a positive minimum.

| Endpoint | refined stage10 norm | stage11 float-projected norm | file prefix |
|---|---:|---:|---|
| initial unit-pin endpoint |1.36e-46|2.4026851e-12|runs/pin_refined|
| B, E=.004, first magnetic guard |4.41e-49|1.2284012e-8|runs/face_B_refined|
| B, E=.004, lower magnetic guard |1.22e-42|3.2867491e-9|runs/face_B_finer_refined|
| polished near-seed rank guard |7.60e-47|6.1878568e-13|runs/pin_curve_refined|
| new E branch, magnetic guard |5.11e-46|5.5817386e-10|runs/newE_refined|
| new D branch, original magnetic-ratio guard |3.01e-46|1.0959402e-7|runs/newD_refined|
| X5 fixed-E first checkpoint (including face equation) |1.98e-49|7.9728720e-10|runs/face_x5_refined|
| X5 fixed-E final endpoint (including face equation) |2.87e-48|7.9261508e-10|runs/face_x5_final_refined|

Full residuals can increase upon refining constraints because the saved high
representative is no longer optimal; the projected residual is the comparable
quantity. Decimal files and exact shift norms are retained in the *_mp.json
and *_mp_coefficients.txt files. The near-seed value is stable to roughly
six relative digits under the high-precision constraint audit, far from a
40-digit zero.

## Derivative and coordinate controls (CLAIM)

At the B endpoint before unit-chart continuation, normalized objective agrees
between the two gauges to relative1.7e-12; physical metrics agree to rounding.
At the same unit-chart point the exact-AD Hessian has most negative eigenvalue
-1.92028e-13. Central retracted gradient differences give -1.91672e-13 and
-1.91769e-13 for h=.002,.0005. Full HVP errors are .285% and .682%; positive
extreme-direction checks give .144% and .309%. File runs/unit_B_fd.txt.
This supports the important negative curvature there; it does not certify
the signs of extremely weak eigenvalues at later ill-conditioned points.

## Interpretation limits

No saved point is a verified stage11 zero on U. No endpoint has been verified
as an inactive-guard stationary positive-definite minimum. Numerical smallness
of an absolute gradient is insufficient because the minimized objective is
half the squared residual. Relative gradient, finite-difference sensitivity,
rank gaps, and actual accepted descent matter.

Two B magnetic-guard encounters and a near-seed rank-guard encounter are
finite trajectory evidence. They do not prove that all descent approaches
a geometric boundary. Other sampled branches descend while all imposed
physical guards are well inside their thresholds. Finite coefficient growth
does not establish a convergence radius or analytic continuation.

## New-seed limitations

Random freshD and freshE construction reached stage9, but the original
unstructured stage10 attempts failed/interrupted. The first structured runs
failed on JSON serialization of a NumPy boolean; that code bug was fixed.
FreshD's unrestricted structured target homotopy reached tau=.9999705474.
The saved point still has stage10 error3.44667e-4 and is NOT feasible. Its
e_s0=1.29736e-4, K4=1.46017e-5, nonflux strain1.07313e-4, E=.320018,
G=.788183. The tau=1 trial had error2.50e-9 and a lost compatibility rank gap.
This is a negative seeding result, not a stage11 obstruction or candidate.
Held-e_s retries are recorded separately.

The freshE held-e_s retry SUCCEEDED at stage10: constraint6.94e-13,
E1.34172,G .923982,e_s=.4822530864,C/u=-.192631, compatibility gap8.913
decades. It provides a new numerical seed, not a stage11 solution.
File runs/freshE_fixed_unitN10_coefficients.txt; logs structured_E_fixed*.txt.

The freshD held-e_s/top-projected retry also SUCCEEDED at stage10:
constraint4.24e-13,E .318619,G .470771,e_s=.2603082049,C/u=.100544,
compatibility gap9.005 decades. File runs/freshD_fixed_unitN10_coefficients.txt;
logs structured_D_fixed*.txt. This replaces the failed unrestricted D path
with a distinct valid seed; subsequent stage11 tests are separate.

## Guard sensitivity and alternative norm (CLAIM)

New E falls from 1.03785e-5 to 5.58174e-10 in 31 accepted steps, ending at
K4=.001000194 with E=1.3786, G=.8706 and s46/s1=1.245e-11. Ten trials
flag the magnetic-ratio guard and one flags conditioning (counts can overlap).
This is a finite guarded trajectory, not a limiting nonexistence result.

New D first reaches the original K4 floor at residual1.09594e-7, but its
absolute smallest physical Killing singular value is still .197. Lowering
the ratio floor to .0003, adding an absolute floor .05, and then removing
the extra |C0|/|u0|>=.02 guard allows residual8.47950e-9. The final E=.17143,
G=.44363, K4=.00081969, sigma_min=.15000, e_s/u4=.15016 and
pressure_curvature=.41218 are nonzero. Some intermediate accepted steps
increase both K4 and e_s while decreasing the residual. Thus the first ratio
guard encounter cannot support an unavoidable symmetry-boundary claim.
The final stop is a trust-radius floor near the numerical fiber-gap guard
(4.05165 decades vs threshold4); no stationary minimum is obtained.

The old x5/M2/C paths remain interior and nonstationary in the later rounds
documented below. They must not be presented as physical-boundary endpoints.

The independent Cartesian rank audit is in runs/cart_D_rank.json. Equilibrated
versions recover the expected 676/17 ranks, direct stage10 error about4e-14,
and mutually agreeing nonzero Phi minima. An automatic cutoff without
equilibration loses a nonzero singular direction. The new differentiable
physical tensor objective and numerical controls are in phi_chart.py and
phi_method.md. Its values are not the original chart residual norm.

The Phi-norm descent from D's final chart checkpoint accepts7 steps,
.01787672148 -> .01334389726, ending at E=.170084,K4=.000819373,
e_s/u4=.154298 and stage10 error7.40e-13. It is stopped at a requested
checkpoint near its fiber-gap guard (4.0635 decades), with gradient/value
41.33 and indefinite Hessian. This is not a stationary minimum or an
exhaustive failure of that new norm. Column scaling controls agree on the
original D low-jet value to3.1e-6 relative and improve the M10 gap, while
the compatibility fiber gap does not improve. Exact numbers and derivative
limits are retained in phi_method.md and the associated logs.

All searches use b0=1 and the positive e_s sector with a positive floor.
Reflection covers negative e_s with reversed C,D signs; e_s0=0 is outside
this numerical search. Generic chart-to-Cartesian rank equivalence is used
only at C0!=0. Removing a positive C floor in D is not a proof about the
C0=0 chart stratum. These are explicit coverage limits.

## M2 continuation and precision limit (CLAIM)

Two column-scaled rounds add42 accepted steps, reducing the M2 checkpoint
from1.1637750e-7 to1.1006263e-8. Final E=.0170395,G=.186220,K4=.0603232,
e_s/u4=.612606,C/u=.630073, low/high growth1.776/6.000. Physical guards
remain inactive. Gradient divided by half the squared residual is6.33,
so absolute smallness of the gradient does not imply stationarity.

The endpoint's weakest AD curvature is about-3.6e-16 while the largest is
6.8e-12. The original column-scaled HVP check has full-vector errors30.8x
and53.6x in that weak direction. Internal row scaling improves these to.495
and1.289, but they remain too large for a controlled weak Hessian. Scalar
directional curvatures remain negative at both step sizes; the strong HVP
check is accurate to.082%/.049% after row scaling. The residual itself is
stable to1.5e-7 relative under these checks. Files M2_endpoint_fd.txt and
M2_rowcol_fd.txt. Neither a positive stationary minimum nor a universal
boundary obstruction is established; the interior path remains unresolved.

## C continuation, false minimum signal, and component caveat (CLAIM)

The original C normalized residual9.35412e-4 falls to6.34951e-6 after
successive column-scaled and stiff-mode-polished continuations. Final
E=.188784,G=.632633,K4=.0195335,e_s/u4=.482229,C/u=-.519268,
growth low/high6.909/7.667, stage10 error9.13e-11. The final constraint error
is near the1e-10 acceptance threshold; fiber stationarity is also limited
by floating point. The path stalls numerically while physical guards remain
inactive. It is not a verified positive minimum.

Several earlier C checkpoints have positive AD Hessians, but their
unconstrained Newton norms are13.6--15.9 and their gradients are nonzero.
Increasing stiff-mode corrections from two to six permits further real
descent. The final Hessian is indefinite again. A positive Hessian at a
nonstationary checkpoint cannot decide mission outcome(b).

The signed rank diagnostic changes from+.354832 at the original C endpoint
to-.0394035 at unit_C_equil step20; see runs/C_rank_signs.txt. Every accepted
endpoint passes the absolute E guard, but these endpoints cannot all be
joined by that computed continuation while assuming the signed rank stays
nonzero. No continuous path inside one component of U has been certified.
The plotted lines connect saved endpoints only. This caveat applies to any
interpretation of pointwise guards as a path certificate.

The weighted high-representative reset fails: coefficient norm increases
9931->27962, constraint error reaches1.77e-10, and weak-Hessian checks are
uncontrolled. It is not used for accepted search. Exact affine invariance
and a distinct minimum-high-norm projection are proved in canonical_fiber.md;
these algebraic facts do not validate their floating point implementations.

The orthogonal minimum-high-norm cleanup reduces9930->779 but initially
leaves constraint6.37e-9. Three fixed-low high repairs restore7.31e-11 and
quotient agreement1.12e-7 relative, with high norm779.37. Nevertheless the
weak full-HVP comparison still has relative error1.9e4 at h=.002; it does
not provide a controlled Hessian. This is useful coefficient compression,
not a validated continuation method or a minimum certificate. The raw and
repaired controls are runs/C_min_high_fd.txt and C_min_high_repair_fd.txt.

## X5 followup (CLAIM; historical stages, now completed)

The original X5 branch falls6.23890e-5->1.37470e-5 in20 accepted steps.
Seven column-scaled, stiff-mode-polished steps then reach7.22479e-6,
with c1.53e-12,E3.38186,G1.78752,K4=.0352515,e_s=.671741,
growth low/high9.91/6.99. The Hessian is indefinite and relative gradient
3.51, so this is an interior nonstationary checkpoint. The last several
steps increase K4 while reducing the objective; there is no monotone
approach to the symmetry diagnostic's floor in that segment.

Larger trust steps fail stage10 correction, e.g. c4.8e-6 at radius.2 versus
4.0e-12 at radius.1. The run is checkpointed to test twelve fresh correction
iterations instead of six, with identical acceptance and physical guards.
New X5 runs retain signs of beta and beta*beta_p at accepted endpoints.

The twelve-correction test adds9 accepted steps, reaching2.98996924e-6,
c3.43e-12,E3.48537,G1.95284,K4=.0487167,absolute sigma_min6.18088,
C/u=.481332,e_s/u4=.495400,growth low/high8.120/7.885,
s46/s1=1.86105e-9 and fiber gap6.315 decades. Its relative gradient is.2863,
with AD Hessian extremes-4.03e-15 and8.32e-8. The checkpoint is interior
and nonstationary. More correction iterations sometimes restore feasibility
without restoring objective decrease, so failed larger trials remain in
the record. The very weak curvature is being audited before further use.

The endpoint audit completes with objective agreement2.2e-9 relative under
tighter correction. Weak directional curvature is+1.91e-14/-3.85e-13 for
h=.002/.0005 versus AD-4.06e-15; full HVP errors40.1/414. Strong adaptive
HVP errors are1.69e-5/1.27e-4. Thus the weak Hessian is not controlled, but
the weak directional gradient agrees to.014% and measured descent remains
well resolved. The audit rules out a minimum claim, not every possible
further descending step. A monitored continuation follows, with the same
actual feasibility, objective-decrease and endpoint guard checks.

## Scaled Phi continuation (CLAIM; basis controls completed)

Column scaling permits13 additional accepted steps after the original
seven-step Phi run: .01334390 -> .01134902 -> .00110485717. Final stage10
error1.37e-12,E=.165579,G=.427086,K4=.000686161,absolute sigma_min=.130658,
C/u=.00915942,e_s/u4=.141708,growth low/high6.253/9.893. The relative
gradient is15.98 and the Hessian is indefinite. The fiber gap is4.0603
decades and high-fiber stationarity error3.13e-7. Several larger trials fail
feasibility or conditioning; every accepted endpoint still passes the
original Phi run's guards. The final round ends at an outer checkpoint,
not an exhaustive no-descent result. A QR high-nullspace control tests
whether this numerical conditioning limit depends strongly on the basis.

The trace has7 explicit fiber-gap rejections. The last accepted step uses
radius1.25e-4 after7 trials. QR orthonormalization is rejected: gap1.837<4,
weak HVP errors304/28.2 and strong errors6.6%/22%. This does not improve
the bottleneck. The valid Phi endpoint remains the column-scaled point;
the QR audit is excluded from accepted trajectories. This is a numerical
conditioning limit, not a theorem that the underlying germ degenerates.

Reoptimizing the original chart fiber at the final Phi low jet gives
chart norm3.98550393e-9, versus8.47950e-9 at the earlier D endpoint,
with stage10 error1.48e-12. Thus the Phi decrease also improves the old
norm, by a different factor. Its chart fiber gap is4.02183, near the same
guard4, with indefinite Hessian and relativegradient about37.4. This is
not a minimum or a demonstrated escape from the conditioning bottleneck.
File runs/phi_to_chart_check.json. The original-chart restart accepts two
tiny steps to3.97694395e-9, with c1.06e-12,fiber gap4.05746 and relative
gradient37.42. Block-RMS scaling then leaves the fixed-source gap at4.0216;
weak HVP errors.991/1.284 and strong errors.135/.616 do not establish a
precision improvement. The scalar energy-curvature signs agree with AD,
but magnitudes differ8--18%. No accepted search uses this variant.

## Extended X5 continuation (CLAIM; completed)

The next18-step round lowers2.98997e-6 to6.35767e-8. Positive Hessians
recur, but relative gradients and Newton norms remain nonzero, and
negative eigenvalues later reappear. Fourteen further steps reach
3.23986e-8. A tight-correction control agrees with that value to2.23e-7
relative and accepts four steps to1.00707e-8,E=.0928755,K4=.0145537.
The tighter requested tolerance3e-14 is not the achieved post-fiber error,
which remains around1e-12. Subsequent monitored descent uses target3e-12,
unchanged1e-10 acceptance, a smaller trust cap and the same physical/sign
guards. This last free-E run accepts8 steps, reaching4.485834535e-9,
c1.82e-12,E=.003071768,G=.531024,K4=.0206512,absolute magnetic
sigma_min=.277869,C/u=.293796,e_s=.170781,growth2.398/8.314,
s46/s1=3.9007e-9 and fiber gap6.176 decades. There are80 accepted steps
across the X5 free-E lineage. The final run records10 rank-cross,11 signed-
rank and3 rank-angle rejection flags (overlapping, not distinct-trial counts).
Its last accepted step follows five explicitly rejected lower-E proposals.
Thus this finite segment approaches the chosen rank guard, with the magnetic
guard inactive. The final AD Hessian is positive, but relative gradient3.764
and Newton norm30.288 exclude a stationary-minimum interpretation.

The run was checkpointed after this guard encounter; it did not exhaust all
possible descending directions. An E=.004 level-set continuation was then
tested before classifying the route's stopping reason. It is kept as
a separate lineage, just as the earlier B face test was.

The face test has already accepted10 steps,4.54105e-9->1.59069e-9,
while keeping E=.004. Thus the first free-E guard encounter does not force
the entire X5 route toward E=0: alternative descent at fixed positive E is
observed. At this checkpoint K4=.03182,G=.47665,e_s=.13851,stage10 error
2.64e-11 and growth2.29/10.1. This was an intermediate checkpoint; its final
stopping reason and controls are recorded below.

Its first round ends at14 accepted steps, f7.972803313e-10,c2.07e-12,
E=.004,G=.489562,K4=.0267497,absolute sigma_min=.235594,
C/u=.215902,e_s=.101292,growth3.926/9.240,s46/s1=1.45776e-9,
fiber gap7.063. Positive AD face-Hessian eigenvalues1.47e-17..6.94e-13
occur with relativegradient3.766 and Newtonnorm.01168. This is a time
checkpoint, not a minimum. The60-digit fixed-face audit above changes
the projected value by8.6e-6 relative, low coefficients by9.29e-8 and
the full vector by1.92e-6. The unprojected stage11 norm becomes4.25e-4;
the high representative has not been reoptimized in MP. The subsequent
constrained Hessian control and continuation are recorded below.

The face-Hessian control finishes with weak HVP errors1.579/8.415;
weak scalar gradient-difference curvature agrees6.5%/1.2% but the smaller
energy-curvature estimate is2.61 times AD. Weak directional gradients agree
1.07%/.104%. Strong HVP errors are.253%/.359%, though the smaller strong
perturbation has constraint error1.357e-10, above search acceptance.
Thus positive definiteness is not certified; measured descent is resumed
with a smaller initial trust radius. File runs/face_x5_fd.txt.

The restart accepts3 further steps to7.9261383604e-10, c2.65e-12,
E=.004,K4=.0288161, then fails all10 trials. First6 trials repeat the
unconstrained Newton step and increase f by2.25e-15; the last2 smaller
trials also fail feasibility. Final relativegradient.14253 and Newtonnorm
4.6865e-5 are numerical diagnostics, not stationarity certificates.
The row+column control does not cure this: value changes7.0ppm,
weak HVP errors2.395/7.078 with both perturbed points infeasible; strong
errors.330%/1.537% with the smaller perturbation also infeasible.

The full eight-dimensional normal-E audit is likewise unresolved. It gives
AD dV/dE4.3727e-19 and full Hessian minimum-1.308e-20. The larger +/-1e-5
probes violate feasibility; the smaller +/-2.5e-6 probes pass feasibility,
but their central derivative-3.7188e-19 has the opposite sign to AD and
both objective values exceed the source. Thus these probes do not establish
reliable descending motion toward E=0, a full positive minimum, or a zero.
Files runs/face_x5_2.jsonl, face_x5_row_fd.txt and face_x5_normal.json.
The optimized X5 route ends at an interior numerical precision limit, even
though its earlier free-E segment encountered the chosen rank guard.

The final60-digit audit preserves the face to3.81e-54 and has combined
constraint error2.87291e-48. Its FLOAT projected residual7.926150757e-10
differs from the retained float value by1.56ppm. Total low shift is1.37e-7
and full coefficient shift2.38e-6; the unreoptimized full stage11 residual
is6.31e-4. This confirms a stable positive numerical residual at the saved
finite jet, not a positive lower bound, analytic germ, or minimum.
