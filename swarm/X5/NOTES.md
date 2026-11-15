# X5 notes

STATUS: FINISHED. Result in `result.md`; all runs ended and final result synced.
Exact: X4's field supplies regular analytic sfix chart zeros at every order, independently
checked through stage12 at70 digits. It has magnetic translation symmetry and no compact
pressure surfaces, so NOT FOUND. Exact reduced Hessian implemented/validated (0.18s warm).
Numerical: raw b1 improvement reverses after physical normalisation; two extra tangent
directions survive quadratic but fail cubic compatibility, including lift/family freedoms.
Pinned nonsymmetric approximate jet remains nonzero. See `exact_seed.md`, `cubic_audit.md`.
Next proof task belongs with X4: exact cubic cone exclusion; genuinely nonsymmetric/toroidal
existence and M15's original branches remain open. No X5 computation is still running.

Scope: class-(b) QS-MHS in M2's s-gauge chart, stage 10 imposed and stage-11 residual minimised; e_s(0)=1,
C0 and |u0| free unless stated. Only this directory is writable; Python runs via `swarm/sw run X5`.

Read protocol, SEARCH_INSTRUCTIONS, MISSION, M15/M9/M2 results, M15 notes and relevant round-3 referee entries.
Accepted starting point: stage 11 remains OPEN; 19 conditions on a locally eight-dimensional free base.
M15 nt_b1 endpoint is the first start (stage 11 layout, rho=.3, free=True); no zero/minimum established.

Plan / current round:
1. Derive reduced constrained Lagrangian Hessian using exact AD Hessian-vector products and the affine high fiber.
2. Validate gradient and Hessian against corrected finite differences, then follow b1 and other endpoints.
3. Track residual, constraint gaps, physical first derivatives/strain, scale invariants and finite-jet coefficient
   growth (a finite-degree proxy, NOT an actual certified radius of convergence).
4. If a zero appears, refine at 40+ digits and try stage 12. Otherwise report numerical limits honestly.

Implementation observation to audit: M15 correct_fresh corrects stage-10 constraints but does not explicitly
reoptimise the high fiber afterwards. Its projected gradient is an envelope derivative only at fiber-optimal
representatives. X5 will enforce this and compare before drawing conclusions.

R1 (19:24): exact reduced Lagrangian Hessian derived (`reduced_hessian.md`, complete calculus proof)
and implemented (`exact_hessian.py`). At M15 nt_b1: warm AD Hessian 0.18s, vs M15 ~4min
finite differences; eigenvalues min -1.278e-9, max 4.957e-7. Corrected projected FD at h=.002
agrees in Frobenius norm to 4.43e-5 relative; gradient agrees to 8.23e-4. At h=.0005:
Hessian 6.22e-5 relative (constraint correction/round-off floor), gradient 5.60e-5 relative.
The leading negative eigenvalue agrees to 3e-4 relative; the tiny second negative eigenvalue
is below the reliable FD resolution. Validation completed in 489s, exit 0.
Numerical, not interval-certified; all expected rank truncations retained.

R2: M15's saved nt_b1 representative needs a high-fiber move of norm .01146 to be optimal.
The objective is unchanged (3.92861598e-5), but the projected gradient changes by 81.4%.
This confirms the implementation observation above: feasible points must be fiber-optimised
before using the envelope derivative. Negative curvature persists after correction.

Files: `validate.py`, `runs/validate.txt`, `runs/validation_*.npz`; `continue.py` is the new
trust-region driver (not yet run). `diagnostics.md` defines scale-invariant quantities and
finite-degree growth proxies; no finite jet is called a certified convergence radius.
Running: `SW_TIMEOUT=3600 swarm/sw run X5 swarm/X5/continue.py swarm/M15/runs/nt_b1.npy b1 --its 80 --tr .06`
with stdout/stderr in `runs/b1.txt`. Checkpoints every 10 steps, JSONL metrics, endpoint `runs/b1.npy`.
Next: inspect invariant drift and curvature; continue, pivot branches, or investigate degeneration as indicated.

R3 preliminary (19:32, b1 through 5 Newton steps): raw objective 3.929e-5 -> 2.655e-5,
successful model ratios .94-1.04; ~25s per uncomplicated step, ~60s with a rejected candidate.
But |u0| decreases (.992 -> .926), e_s/u0^4 increases (1.033 -> 1.361), C0/u0 decreases
(.657 -> .578), and the physically normalised objective has begun rising, not falling.
Similarity-invariant coefficient growth rises. This motivates a change of objective, not a claim
of degeneration to zero. Stop the raw segment around step 10; run `check_scaling.py` to verify
row scaling against explicit field/coordinate rescaling, then use `continue.py --normalize`.
The state-dependent residual weights are differentiated by AD (not frozen). Formula remains
valid because the weights depend only on the low variables.

R4 incoming (19:34): X4 `chart_seed.md` and `force_balance.md` provide a proved all-orders
regular chart seed: B=A e_phi+A alpha r(phi+k log r+ell)e_z, u=-curl B, C=A² alpha k,
D=0. B is translation-invariant but p_z=A² alpha!=0; thus the earlier local inference
"regular (p,b,e) chart implies B has no Killing symmetry" is false when pressure shifts
under a translation. The exact seed can settle stage-11 consistency while NOT satisfying
the main toroidal/no-B-symmetry goal. Need independently reproduce in the precise sfix
layout, e_s=1, b0=1, assess rank drops and verify stage 12 at high precision.

Construction planned: A=4/5, v0=-3/4, k=1, h=(104/125)^(1/4), r0=h, alpha=1/h gives
b0=1 and e_s=1. v(b)=-sqrt(b/A²-1); r=r_base(p,b)-A alpha s; phi=v/(alpha r)-v0/(alpha r0)
-log(r/r0); z=[p/A²+log(r/r0)+(v²-v0²)/2]/alpha. Choose r_base by the fixed plane
u0 dot (X-X0)=0 at s=0, then rotate u0 to z and X_b into yz. This gives residual gauge
X_z(p,b,0)=0 directly. Taylor operations will be independent NumPy/mpmath series.
`runs/b1.stop` requests graceful stop; do not start another heavy job until it has exited.

R5 (19:38): `chart_seed.py --N 11` independently constructs the exact X4 germ in our sfix gauge.
Full residual 1.92e-15 (NumPy series), 1.97e-15 (original JAX chart); their difference 5.99e-16.
Stage-11 projected objective 1.03e-17. All stage-10 ranks remain regular: M10=572 with 9.43-decade
gap; condition rank46, smallest 1.17e-7. Fiber rank233, gap8.62. But stage-11 differential on
the eight-dimensional base has singular values 5.28e-5,1.81e-5,2.47e-6, then 9.03e-14 and below:
rank3, kernel5 (numerical). Thus there is a coincidence locus, not loss of Z10 regularity.
Data: `runs/seed_float11.txt`, `runs/seed_s-1_N11_d0_coefficients.txt` (and .npy).
The all-orders formula, not a numerical Newton convergence, supplies the exact existence argument.

b1 run stopped cleanly after 8 steps in 419.5s: raw 3.9286e-5 -> 2.0028e-5,
constraints 2.3e-12. Its endpoint/trace remain `runs/b1.npy`, `runs/b1.jsonl`, `runs/b1.txt`.
Running: `SW_TIMEOUT=1800 swarm/sw run X5 swarm/X5/chart_seed.py --N 12 --dps 70`
to `runs/seed_mp12.txt`. Next: stage12 tangent count, positive-v variant, exact proof note,
and final scale/Hessian validation at this new zero. The earlier raw-valley search is superseded
for the binary question "is the chart consistent at stage 11?"; genuinely non-symmetric B remains open.

R6 (19:41): stage12 at70 digits finished in14.6s, full norm1.885e-70, max5.434e-71.
`exact_seed.md` is a complete written construction/proof using X4's field, including the
analytic implicit-function gauge fixing. Therefore the whole chart class does NOT end at
stage11 (or any finite stage). Translation symmetry of B and noncompact pressure surfaces
remain explicit exclusions from FOUND. Exact seed family has 3 independent parameters
after our normalisations (v0, alpha*r0, k); float parameter tangents have rank3 and lie in
the stage11 tangent kernel to numerical accuracy.
Running `seed_tangent.py` (stages11/12); then `check_scaling.py` and positive-v high-precision
control. Finish with result.md after these finite audits; X4 owns genuine symmetry breaking.

R7 (19:45): stage12 tangent audit complete: high rank805 (gap8.36), compatibility rank49
(gap8.08) leaves5 base directions. Top fiber rank272 (gap8.45); new differential singular
values all <=1.04e-13. Thus the stage11 kernel5 survives linearly to12; analytic family
accounts for3. Preparing a float AD quadratic-obstruction test of the two extra directions,
with analytic-family and mixed-direction controls. No claim of actual extra branches.

R8: scaling audit complete (`runs/check_scaling.txt`). Explicit physical rescaling agrees
with weighted fiber objective to1.9e-11 relative (k=.99186), 2.6e-9 (k=1.4). The normalised
AD Hessian-vector agrees with FD to1.3e-5 /4.4e-5 at h=.002/.0005; gradient errors2.3e-4/1.3e-5.
On b1's 8-step raw run, raw residual3.9286e-5 ->2.0028e-5 but normalised4.2235e-5 ->6.2389e-5;
normalised coefficient-growth proxy4.476 ->5.975, e_s/u^4 1.033 ->1.567. No zero or positive
minimum on that branch, and no asymptotic degeneration conclusion from8 steps.
Normalised continuation code is ready but no longer necessary for existence of a chart zero.

R9 (19:47): stage11 quadratic obstruction of two extra low tangents is rank ONE and indefinite
(float exact-AD, not proof): Q3 singular values1.42e-6,1.20e-13,2.80e-14; leading form matrix
eigenvalues-.06962,.97583. Thus two real null combinations survive this quadratic test.
Analytic-family and mixed controls are <=1.02e-13. Data/code `seed_quadratic.py`, runs/seed_quadratic*.
Do not infer actual branches: inherited and new stage12 quadratic conditions must both be included.
Running `seed_quadratic_full.py --N 12` with the FULL Jacobian cokernel, not a smooth-Z11 assumption.

Positive-v independent control completed: v0=+3/4, h=(296/125)^1/4, C/u=16/45,
e_s/u^4=1480/6561, beta0>0, stage12 full residual2.28e-70 at70 digits.
This is another regular branch/invariant point, still translation-symmetric.

R10 (19:48): FULL stage12 cokernel test also gives one indefinite quadratic condition:
rank1 (sv2.79e-6,6.50e-14,8.97e-15), form eigenvalues-.86305,+.06158. Both real null
slopes (-5.62574,-1.19219 in saved basis) annihilate all43 cokernel components to1e-14/4e-14.
Family/mixed controls<=1e-13, full left-null defect3.2e-12. Thus no second-order exclusion
at either stage11 or12. Files `seed_quadratic_full.py`, `runs/seed_quadratic_full12.txt`,
`runs/seed_full_directions_N12.txt`, `runs/seed_full_quadratic_N12.txt`.
New promising finite test: pin 3 analytic-family coordinates and a nonzero amplitude along
one of the two real null directions, then minimise stage11 over the remaining4 base variables.
This prevents the optimiser from merely returning to the known exact family. No branch claim yet.

R11 ongoing (19:57): pinned amplitude .05 along first quadratic-null direction, three family
coordinates fixed. First9 Newton steps: objective1.38e-8 ->6.11e-10, still descending;
no zero or stationary minimum. `pinned.py`, `runs/pin_a05.*`. Current process uses the
original3e-12 constraint tolerance; source default subsequently tightened to1e-14 for
followups. Some trial/accepted constraint errors approach2e-12, so a tiny final residual
would require a tighter correction and high-precision validation before any existence claim.
Prepared `killing.py` (B-only Euclidean symmetry diagnostic) and `seed_cubic.py` (full
stage12 third-order compatibility, quotienting second-order tangent correction freedom).
After pinned job exits, run these audits, then final result with exact chart conclusion and
clearly labelled open magnetic-symmetry-breaking question (X4's formal lane).

R12 (20:02, preliminary cubic audit): pinned run ended12 steps, obj2.919e-10 and c1.98e-12
(not a zero). B-only Killing test: exact seed min/max<=4.1e-16, pinned endpoint1.36e-2
through degree4. Approximate endpoint does break magnetic symmetry but fails exact stage11.

For the two PURE extra quadratic-null directions, stage11 cubic remainder after all
second-order tangent corrections is1.17e-5 /7.91e-8; stage12 initially2.00e-5 /1.72e-7.
Controls: analytic-family cubic~1e-13; all40 stage11 high-fiber correction directions enter
only at~2.5e-12 (numerical null), versus1.11e-6 genuine correction singular value. Thus pure
directions appear obstructed at cubic order. This is not yet a claim about ALL first-order
mixtures with family drift; updated `seed_cubic.py` is testing those mixed cubic terms and
all42 high-fiber freedoms at stage12. No exact/certified exclusion claimed.

R13 (20:03): full stage12 cubic audit confirms remainders2.001e-5 and1.716e-7 AFTER
all42 high-fiber freedoms and all5 low second-order freedoms. Only1 correction direction
has a resolved singular value1.929e-6; others<=8.4e-13. Tested cubic polarizations with
all3 first-order family drifts: odd, even and cross terms after quotient are<=3.3e-12,
so they do not remove the obstruction at numerical resolution. Analytic-family control
1.08e-13, second-order linear solve residual<=4.3e-13. Pure-extra cubic obstruction already
appears at stage11 (1.17e-5 and7.91e-8). Strong FLOAT64 CLAIM, not a theorem.
Running a rho=.4 repetition (`runs/seed_cubic_r04.txt`) to check scale robustness; then finish.
This gives a concrete next exact task for X4/referee: cubic epsilon-extension at the two
quadratic cone roots, with all lift/first-order family freedom included.

R14 final: rho=.4 check passes the same cubic-obstruction interpretation: remainders1.878e-4
and8.688e-7, all family/high controls<=7.4e-12. No exact exclusion theorem claimed.
All jobs completed normally, including the raw b1 job stopped through its own checkpoint flag.
`result.md` records evidence levels, reproduction, failures and open questions. Lane's chart
consistency question is answered by an attained regular zero, with the magnetic-symmetry
caveat made explicit; further exact drift work is handed to X4/referee.
