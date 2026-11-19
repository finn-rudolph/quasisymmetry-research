Last updated 2026-11-19 02:48 by the referee of M44 (Claude Opus 5.5)

# M44 review: the symmetric corner of the closed-line (W) branch

Read: `MISSION.md`, `PRIOR_ART.md`, `result.md`, `theorem.md`, `NOTES.md`, `corner/` scripts, L2 `closed_line_near_axis.md`
Sec. 1-3, STATUS R8, KNOWLEDGE K12, K23, K24. All reruns were done on cores 12-15, under 3 GB, in a scratch copy
(`/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/ref_M44/`, with the referee's own
scripts in `mine/`; it is not in the repository). Everything here concerns (W), not the Boozer form.

## Verdicts

**R1. The gate (M7's planar S4 "floor" 1.9e-6 is unconverged).** Numerical, float64. The claim reproduces:
`spec.py 4 12 1 runs/b_N4_M12_p1_fix.npz` (38 s) gives |r| = 1.78e-6 at the M = 12 endpoint, smallest singular value
3.5e-9 (cond about 1e11), 28 singular values below 1e-4, and Gauss-Newton steps of size 0.2-2 in X4_0c_1, X4_2c_1, lam4,
X3_1c_1. Grade: accepted as a numerical statement. It says that M7's number is not evidence for or against the branch;
it decides nothing. One correction, under Errors (item 6).

**R2. The linear problem (L)** (`theorem.md` Sec. 1). Hypotheses: an axisymmetric B_phi = 0 closed-line MHS base,
an m = 1 first-order deformation into MHS + (W) with closed lines, and psi as the flux label at eps = 0. Grade:
**ACCEPTED.** I read the reduction from L2's closed-line system (a)-(e) line by line:
- the variations of E, lam and p are z-means, so they vanish in the m = 1 sector;
- (b) and the pointwise radial balance give delta g_thz = G1(rho) sin z and delta g_rho,th = g1(rho) cos z;
- the relabelling z -> z + eps a(rho) sin z removes J1 and changes nothing else, because g_thz = 0 at a base with
  B_phi = 0;
- the regularity form of A and C is the general one for an analytic m = 1 covector.

The cos/sin split is complete: the sin type is the cos type rotated by 90 degrees. I re-derived (ir), (iz), (iphi),
(ii) from the cylindrical strain tensor myself. Note: the lane's Eulerian checks show only sufficiency (solutions of
(L) satisfy the linearised MHS equations and the triple product). Necessity rests on L2 Sec. 1, which I also read.

**R3. Normal form (Prop. 1).** Grade: **ACCEPTED** (exact computer algebra, re-derived independently).
- Orders r and r^3: my own sympy derivation (`mine/ord3_sym.py`, `ord3_elim.py`) gives w1 = -2a0/f + tau,
  v0' = 4a0/f - tau and c0 = -2a0. (iphi)_2 is exactly (I). (iz)_3 reduced by (I) is exactly -(II)/g^4, with the
  lane's kappa and mu.
- Order r^5: my own equations and my own elimination along the flow (`mine/ord5_symbolic.py`, 24 s) give the
  consistency condition = -Rt / (96 g^7 g''^2) as an identity of rational functions.
- A third route, exact Taylor-coefficient linear algebra (`mine/ord5_check.py`), gives at 8 rational points (5
  generic, 3 at normalised extrema): the span of my solvability conditions through z-order n equals
  span{Rt_0..Rt_(n-2)}, ranks 1-4. Rank 4 is reached at every generic point, which confirms R6's "no solution at
  generic points".
- Reproduction from the tracked files: `elim5.py` + `gy.py` (40 s) regenerate Rt, identical to `Rt.txt`.
  `check_euler5.py 3` reproduces (21 s).

**R4. Obstruction at the extrema (Prop. 2).** Statement: B0 non-constant with a critical point on the segment; then no
bending (m = 1, A0 != 0) through order r^5. Grade: **ACCEPTED** (computer-assisted, exact over Q). Evidence:
- The four certificates regenerate (6 s, 6 s, 61 s, 59 s; at most 0.3 GB) and are byte-identical to the lane's. The
  flint verification and `check_cert_sing.py` (Singular) give 0 for all four.
- Fault injection makes the Singular check non-zero in all three cases tried: one cofactor numerator +1; the min
  certificate checked against the max system; one minor's cofactor dropped.
- The certified systems: both checkers take their polynomials from the same flint code, so the derivation of the
  polynomials was a single engine. I closed this. My own recomputation of E_k = (4g^2 X)^k Rt with sympy's sparse ring,
  then restricted to (1, 0, +-1), with Y = y^2 and the odd E_k divided by y, gives polynomials identical to the
  Singular input files (min and max, cases A and B; `mine/ek_split_check.py`, 21 s).
- The logic holds: the minors argument (a zero puts (1, a2, c2, P2) in the kernel), the parity split, and the
  normalisation. The normalisation is legitimate because Rt is quasi-homogeneous: weights (z, g) are (-8, 10) for Rt0,
  (-4, 4) for a2 and c2, (-4, 0) for P2.
- g'' != 0 at a critical point: by uniqueness for X, g' = g'' = 0 at one point forces g constant. Degenerate critical
  points are therefore excluded once order r^3 holds.
- Controls rerun (msolve): K = 13 is [1] (min at 65521, max at 32003); K = 11 is not unit (142 points, y in the ideal).

The step "every periodic profile has a critical point" closes the argument for every periodic B0 **except constant
B0**. That case is not covered: Rt vanishes identically there (each term carries g' or g''), and the true order-5
condition was not derived.

**R4b. Inflection points of g = B0^(-1/2), g'' not identically 0.** Grade: **CLAIM** (mod p).
- Reran: the branch P1 = 0 (guard 2mu - 1) is [1] at 32003 and at 1073741789 (new prime). The guard P1 is [1] at 65521
  (140 s) and at 1073741789 (145 s, new). So three primes for each branch.
- The hand step holds: with P1 = 0 and 2mu = g'^2, g'' = 0 is invariant, so the trajectory is the monopole one.
- Missing for exact: certificates. The system is affine in (a2, c2, P2), so `cert_minors.py` should apply.

**R5. Generic failure and slices.** Exact ranks at random points: confirmed by my engine (see R3). The slices are a
CLAIM mod p; slice 3/7 rerun at 65521 is [1] (37 s). `quartic.py` and `power_scan.py` were not rerun. Profiles with
g'g'' != 0 on the whole segment are **open**.

**R6. The monopole profile passes r^5** (g'' = 0, P1 = 0, mu = g'^2/2). Exact; `conical.py` reproduces. My own engine
at two points, through z-order 8, gives exactly P2 = 0 and 20 a2 + 2 c2 = 9 g'^4 - 16 g'^2 kappa. Grade: ACCEPTED.
That it is the *only* profile that passes is not shown (see Errors, item 3).

**R7. Consequence (scope).** Statement: an analytic family X(eps) of L2's branch, with X(0) an axisymmetric
B_phi = 0 base and a bending as the leading non-axisymmetric term, does not exist. Grade: **accepted in outline.**
- The leading non-axisymmetric term solves the homogeneous linearised problem about X(0). It splits by m and by
  cos/sin, so its m = 1 part obeys (L).
- Not covered: constant B0; a leading m = 1 term with A0 = 0; m >= 2 first; B_phi != 0 bases; non-axisymmetric
  straight-axis limits.

What it means for (W)-only equilibria with nested tori: the corner is one corner of the *cylinder* version of the
branch. A closed axis has total curvature >= 2 pi, so c_a cannot tend to 0 at a fixed number of periods N. The result
therefore says nothing about any torus at finite N. It removes one perturbative route to an example: bifurcation from
a mirror field (bumpy cylinder).

## Errors and overstatements

1. `theorem.md` l. 130 says the case-A certificates are "(1.6 MB, in git)". This is false. `swarm/.gitignore` ignores
   `*.pkl`. So neither these files nor `gy.pkl`, `ord3.pkl`, `ord5*.pkl`, `eqs.pkl` are in git, and the certificate
   scripts read `gy.pkl`. From a clean checkout, run `elim5.py` and `gy.py` first (`theorem.md` Sec. 6 does).
2. `result.md` l. 16, l. 49 and `theorem.md` l. 32-33, 42 say "if B0 has a critical point". The statement needs "B0
   non-constant with a critical point". Constant B0 is not covered (R4).
3. `result.md` l. 42 says "The one profile that passes order r^5: g'' = 0". Correct statement: it passes (exact).
   Profiles with a critical point fail (exact). Profiles with an inflection point fail (mod p). Profiles with g'g'' != 0
   throughout are open; `theorem.md` Sec. 4 already says so.
4. `result.md` l. 24-25 and `theorem.md` l. 45 say the result "covers tori with many field periods tending to such a
   cylinder". It covers only tori lying on one analytic family through the cylinder whose leading term is the bending.
   It says nothing about sequences of N-period tori with N -> infinity, nor about any torus at finite N. Also, at first
   order the slope v0' = 4/f is periodic, so the bending gives no net turning per period.
5. `theorem.md` l. 46-48: the cases "not covered" must also list a leading m = 1 term with A0 = 0 (axis not displaced
   at first order).
6. `result.md` l. 13 says "With M7's constants fixed or freed the value keeps falling (... 60 trust-region steps)". The
   trust-region runs (M = 12 and 16) have j1 and s1 fixed. With the constants freed only LM was run, and it stopped at
   the start point (`runs/drive_a.txt`).
7. `result.md` l. 16 says the certificates were "verified ... independently by Singular". The check of the identity
   is independent; the certified polynomials were not (common code). The referee's recomputation closes this (R4).
8. `theorem.md` l. 12-13: c_a alone is not scale-invariant. The radial label scale rescales it; M7 normalises c_a = 1,
   and the corner is j1 -> infinity there. "The corner" means a small axis curvature relative to the length over which
   B0 varies, with a round cross-section.

## STATUS changes

Add after "Main implications" in `rounds/R8/STATUS.md`:

    ## (W) on closed-line surfaces (side question, user 18 Nov; not the Boozer form)

    | Statement | Hypotheses -> conclusion | Status | Source |
    |---|---|---|---|
    | Corner of L2's closed-line (W) branch | straight-axis axisymmetric MHS base with B_phi = 0 and closed lines, B0 non-constant with a critical point on the axis segment; first-order deformation into MHS + (W) with closed lines, flux label psi at eps = 0, bending type (m = 1, A0 != 0) -> none through order r^5 | ACCEPTED (computer-assisted: normal form re-derived symbolically by the referee; Nullstellensatz certificates over Q, flint + Singular, fault-injected) | M44 `theorem.md` Props. 1-2, `REVIEW.md` |
    | Same at an inflection point of B0^(-1/2) | g'' not identically 0 | CLAIM: [1] at 65521, 32003, 1073741789 | M44 `theorem.md` Sec. 4 |
    | Open | profiles with g'g'' != 0 throughout (10 slices mod p); constant B0; B_phi != 0 bases; leading m = 1 term with A0 = 0 or m >= 2; branch at finite c_a (M7 planar S4: undecided in float64, not a floor) | open | M44 `result.md` Sec. 2, `REVIEW.md` |

KNOWLEDGE K12, Scope: add "M44: the B_phi = 0 symmetric corner is obstructed at r^5; M7's planar S4 number is not a
floor".

## KNOWLEDGE entries

    ### K50. The symmetric corner of the closed-line (W) branch is obstructed at r^5
    - Lesson: L2's (W) branch (B0 varying, closed lines) does not bifurcate by a first-order bending from an
      axisymmetric B_phi = 0 bumpy cylinder whose B0 is non-constant with a critical point (every periodic B0): the
      r^5 conditions have no common zero at any extremum. Perturbing mirror fields this way gives no (W)-only example.
    - Scope: bending leading term (m = 1, A0 != 0), through r^5. Exact at extrema, mod p at inflection points.
      Monopole profile B0 ~ (z - z0)^-2 passes r^5. NOT shown: g'g'' != 0 throughout, constant B0, B_phi != 0 bases,
      A0 = 0 or m >= 2 leading terms, finite c_a, any torus at finite N (c_a -> 0 is impossible for a closed axis at
      fixed N).
    - Evidence: proved, computer-assisted (referee ACCEPTED). Source: M44 `theorem.md`, `REVIEW.md`; added 2026-11-19
    - Reopen if: a straight-axis symmetric base with B_phi != 0 (shear-free integer rotation per period), or a
      non-axisymmetric straight-axis (W) limit.

    ### K51. Certificates through minors when the system is affine in some unknowns
    - Lesson: if E = M0(p) + M(p) o, a common zero puts (1, o) in ker M, so all maximal minors vanish. A Macaulay
      certificate sum c_S D_S^h = h^D in the few variables p (pivots mod a 62-bit prime, exact fmpz solve) took
      6-60 s where Singular std / modStd over Q gave nothing in 20 min. Two checkers that share the code producing
      the certified polynomials are one engine for that step: recompute the polynomials with another library.
    - Evidence: exact (refereed). Source: M44 `corner/cert_minors.py`, `check_cert_sing.py`, `REVIEW.md`; adds to K23

    ### K52. Before quoting a least-squares floor, look at the Jacobian spectrum at the endpoint
    - Lesson: M7's planar S4 "floor" 1.9e-6 on L2's branch was not converged: cond(J) about 1e11, 28 singular values
      below 1e-4, Gauss-Newton steps O(1) in them; a trust-region solver keeps lowering it (1.82e-6 -> 1.78e-6 in
      60 steps at M = 12, 9.0e-7 at M = 16). Planar S4 at finite c_a is undecided, leaning neither way.
    - Evidence: numerical (float64), reproduced by the referee. Source: M44 `result.md` item 1, `spec.py`; adds to K24

## Open ends

Nothing is running, and there is no cluster request. Smallest next steps, all cheap with M44's pipeline:
- (a) bases with B_phi != 0 (coupled cos/sin sectors);
- (b) constant B0, and a leading m = 1 term with A0 = 0 (both need their own order-5 derivation, as in `conical.py`);
- (c) exact certificates for the inflection rows via `cert_minors.py`;
- (d) profiles with g'g'' != 0, with g g''/g'^2 symbolic or by properness.

Expensive and uncertain: the finite-c_a branch, which needs a periodic formulation without the flat directions.

Follow-up lane: not worth a Fable-max lane. The (W) example is a side question, the generic branch is overdetermined
by count, and the one symmetric corner is now closed. If the orchestrator wants the corner statement complete for all
straight-axis axisymmetric bases, a short Opus task for (a) + (b) (a few hours) is the cheapest. Do not rerun M7-type
float64 solvers.
