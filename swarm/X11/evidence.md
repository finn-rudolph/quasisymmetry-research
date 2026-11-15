# X11 evidence ledger (in progress)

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
