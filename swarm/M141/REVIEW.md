Last updated 2026-12-04 19:30 (EST) by the referee of M141 (Claude Opus 5.5). C17b (31661490) was still running; a
late referee reads it (Next steps 1).

# M141 review: the stellarator-symmetric pressure census at level 4, with a level-5 filter

Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, `INBOX.md`, `cluster/README.md`, `cluster/census.sh`; the
lane scripts `census.py`, `field.py`, `jac.py`, `level5.py`, `engine_hel.py`, `helical_p.py`, `helical_solve.py`,
`helical_exact.py`, `helical_level5.py`, `helical_vacuum.py`, `x31.py`, `shape.py`; M23 `engine.py`, `engine_p.py`,
`engine_g0.py`, `engine_g0_5.py`, `g0_direct.py`; X31 `pressure_new_family.md`, `fourth_complete_theorem.md`; the C11b,
C13b logs in `rounds/R16/cluster_out/`; the graph facts 1c5c866f, e9ddaa30, 4033d044, 42a45e8c, 828a3af9, 90f798f4,
5120c321.

All runs on cores 8-11 through `swarm/sw run M141` (at most 3 GB). Scripts and outputs in `review/` (`run_all.sh`
regenerates the outputs, about 15 min):

| script | what it does | output | time |
|---|---|---|---|
| `generic_rank.py` | Jacobian rank of (N_0, N_2, ..., N_40) at RANDOM points (not survivors), mod p^2 differences | `generic_rank_p7.txt`, `generic_rank_p13.txt` | 1-2 min |
| `pcurv.py` | is the p-curvature X^[p](y0) parallel to X(y0)? at survivors and at random points | `pcurv_p13.txt`, `pcurv_p11.txt` | 1 min |
| `pcurv_identity.py` | the identity N_(n+p) = lam N_(n+1) at random points where X^[p] is parallel to X, with controls | `pcurv_identity_p7.txt` | 3 min |
| `hel_direct.py` | **second exporter**: EngineHel's output substituted directly into the Boozer equations E1-E5 (assembled here); [E2]_(n+1) = q (level-(n+1) conditions), n = 2, 3, 4; the top x-coefficient of ODE_4 read off the direct residual | `hel_direct_out.txt` (3 seeds), `hel_direct_sym_out.txt` (k0, nu, T0, I2 symbolic) | 1 s; 45 s |
| `hel_resolve.py` | the helical family re-solved from EngineHel's own level-<=4 equations (the lane used the brief's reduced system) | `hel_resolve_out.txt` | 1 min |
| `hel_nonsym.py` | helical axes with b11, c21 free (c03 = 0 gauge) | `hel_nonsym_out.txt` | 1 min |
| `x31_l5_control.py` | **non-Killing positive control of `level5.py`**: F_41-points of X31's level-5 set (X31 Thm C), and family points off nu = 2 omega | `x31_l5_control_out.txt` | 3 min |
| `split_class.py` | C13b leftovers split into T-constant / T-varying, with their patterns | `split_c13b.txt`, `c13b_other_k*_T*.json` | 1 min |
| inline | nu^2 k0^2 and T0/(nu k0^2) mod p over the C11b, C13b leftovers and the families (the X31 file is the lane's regenerable `scratch/x31_p13.json`, from `lane/x31.py 13`) | `nuk0_pattern.txt` | 1 s |
| rerun | `lane/census.py --p 7 --K 30 --nslices 49 --slice 17` against the lane's `scratch/p7/s17.json` | `p7_s17_rerun.log` | 110 s |
| `hel_ratpts.py` | search for small rational points of the helical family (none of height <= 12/8; not used further) | - | 2 s |

## Important (also in the final message)

1. **The lane's main finding 1 (characteristic-p saturation) is right in its numbers and wrong in its mechanism and
   rule; the correct statement is a lemma, proved here.**
   - At RANDOM points the jet map is not saturated: mod 7 the Jacobian rank of (N_0, ..., N_40) reaches the full 12 by
     N_22 at all 20 random points (`generic_rank_p7.txt`). So "the conditions of order >= 2p add nothing" and "rank
     <= p" are false as general statements (result.md l. 13-18, `cluster/README.md` l. 17-22).
   - What is special is the survivors: at every non-Killing survivor tested the p-curvature X^[p] = X^p (a derivation
     in characteristic p) is parallel to X at y0: all 704 C13b leftovers, all 1,232 X31 and all 1,456 helical points
     at p = 13, all 1,008 C11b leftovers, and the p = 7 classes tested (68 points). At random points it is not
     (599 of 600).
   - **Lemma (p-curvature).** If X^[p](y0) = lam X(y0), then the Hurwitz jets satisfy N_(n+p) = lam N_(n+1) for all
     n >= 0. Proof below (verdict 3). So on L_p = {N_0 = N_2 = ... = N_(p-1) = 0} ∩ {X^[p](y0) parallel to X(y0)} every
     condition holds, and L_p ⊂ V mod p. Parallelism is 3 conditions (both vectors lie in the 4-dim odd space), so
     every component of L_p has dimension >= 12 - 3 - (p + 1)/2 = (17 - p)/2.
   - That is exactly the lane's data: tangent dimensions 5, 3, 2 at p = 7, 11, 13 (final ranks (p + 7)/2).
   - **Consequence for C17b:** at p = 17 the expected dimension of L_17 is 0, so isolated characteristic-17 points may
     survive. An OTHER point at p = 17 is a candidate only if X^[17](y0) is NOT parallel to X(y0), or if it recurs at
     another prime. The first prime where L_p is expected empty is p = 19.
   - General rule for every symmetric mod-p jet census (vacuum, pressure, level 5): with d even census coordinates and
     an m-dimensional odd space, artefacts of dimension d - (m - 1) - (p + 1)/2 are expected; decisive primes need
     p > 2(d - m) + 1. Here d = 12, m = 4: p >= 19. Not "p comfortably above d".
2. **The helical family and its level-5 failure: ACCEPTED (exact, second exporter), with a wider scope than stated.**
   - EngineHel's conditions are exactly the obstruction in the Boozer equation E2 at levels 3, 4, 5. This is checked by
     direct substitution into E1-E5, with k0, nu, T0, I2 and the seven level-5 constants symbolic.
   - The top coefficient of ODE_4 read from that direct residual is exactly the lane's formula, and contains no
     level-5 constant. It is the coefficient of **x^10, not x^6** (result.md l. 41, NOTES l. 97-98, `helical_level5.py` l. 141-148).
   - Re-solving the family from EngineHel's own equations gives the same family {R0 = R3 = 0}.
   - Wider scope: at levels <= 4 a helical-axis germ is forced to have stellarator-symmetric constants (b11 = 0,
     c21 = c03). T0 = 0 needs no guard, and C = 0 with a non-constant P is also covered. Only k0 nu != 0 and P
     non-constant are needed.
3. **A clean, unexplained subclass at p = 13.** All 312 T-constant leftovers have T0 = -nu k0^2 and nu^2 k0^2 = 3 mod 13.
   They are 13 points over each of 24 pairs (k0, +-nu), with I2 taking all 13 values.
   - This subclass lies on L_13, but its being T-constant costs 6 further conditions there ((p - 1)/2), so a
     2-dimensional T-constant set is not explained by the lemma's count.
   - The same residue dominates the whole leftover set: 608 of the 704 C13b leftovers (all 312 T-constant points and
     296 of the 392 T-varying ones) have nu^2 k0^2 = 3 mod 13 (`review/nuk0_pattern.txt`). The C11b leftovers spread
     over all squares, and so do X31's and the helical family's points.
   - The T-constant pattern is absent at p = 11 (where 3 is a square) and at p = 7. Most likely this is a
     characteristic-13 locus, where some integer combination vanishes mod 13. A family over a number field with nu k0
     fixed is not excluded. Note: 3 is not a square mod 17, so C17b cannot test the constant 3 as such (open
     question 1).

## Verdicts

1. **Helical-axis family of levels <= 4 (main finding 2, first half).** On kappa = k0, T = T0 constant, (K) gives
   P' = P^2 + C, C = nu^2 - nu^2/k0^4 + 2 T0 nu/k0^2. The level-<=4 germs form {R0 = R3 = 0}, pp free, with b20, b02,
   c30, c12, j2, I4 rational. Its vacuum slice is P* and its conjugates.
   - **Grade: ACCEPTED (exact over Q).**
   - Evidence, the lane's: `helical_p.py`, `helical_solve.py`, `helical_exact.py` on the brief's reduced system; the
     bordered minors lie in (R0, R3). Reproduced from their committed outputs, not rerun.
   - Evidence, mine: (a) `hel_resolve.py` re-solves the family from EngineHel's 9 x-coefficient equations. The 4 x 4
     lam-minor is -80621568 k0^86 nu^16, with no T0. Two bordered minors are monomials times R0; the third, on R0 = 0,
     is -5804752896 k0^90 nu^19 R3. So the family is exactly {R0 = R3 = 0}, also at T0 = 0.
     (b) `hel_direct.py` substitutes EngineHel's coordinate map and beta into E1-E5, written from the definitions.
     The Frenet derivative (X' - tau Y + kap Z, Y' + tau X, Z' - kap X + 1) was checked by hand in the frame (n, b, t).
     Results: E1, E3 vanish through degree 5, E4 through 4, E5 through 3; [E2]_k = 0 for k <= 2; and
     [E2]_(n+1) = q (ODE_n/((n-1) nu) u^(n-1) + sum_(k>=2) c_k u^(n-1-k) v^k) for n = 2, 3, 4.
     These are exact identities in x, u, v and the level-5 constants. Three seeds have random rational constants; seed
     4 has k0, nu, T0, I2 symbolic, for E2. This is the standard on which [e9ddaa30] was ACCEPTED (M23 `g0_direct.py`).
     (c) The vacuum slice equals P* (`runs/helical_vacuum_out.txt`: torsion -(51/14) nu/k0^2; the quartic's
     discriminant carries M132's D). That is a cross-chart check against M132's independently derived chart.
   - Scope: X28's particular phi-independent beta branch, eta = B0 = 1, k0 nu != 0, P non-constant.
     - Not needed: T0 != 0 (EngineHel never divides by T0), stellarator symmetry of the constants (forced, verdict 2),
       C != 0 (C = 0 with P = -1/(s - s0) is covered; at a symmetry point P = 0, C != 0 is what makes P non-constant).
   - Missing: nothing for this grade.
2. **Helical axes force symmetric constants (referee, new).** With b11, c21 free (c03 = 0 by the angle gauge, which
   shifts c21 and c03 together), the level-<=4 equations give the following (`hel_nonsym_out.txt`):
   - Q2[x^1] = 2 b11 (2 T0 k0^2 + k0^4 nu - 2 nu)/k0^2 and C3[x^3] = -b11 (2 T0 k0^2 + k0^4 nu - 20 nu)/(2 nu).
     Both vanish only if b11 = 0 (otherwise 18 nu = 0).
   - Then C3[x^1] = 3 c21 k0^2/2 gives c21 = 0.
   - **Grade: ACCEPTED (exact, one engine, EngineHel, whose conditions verdict 1(b) validates).**
   - Also: Q3[x^6] = 4 R0/(k0^2 nu). R0 is the top coefficient of Q3 at level 4.
3. **Characteristic-p lemma (referee, new; replaces main finding 1's mechanism).**
   - Statement. Let X be a vector field regular at y0 over F_p (here the reduced field, regular where k0 T0 != 0), f a
     function, and N_n = (X^n f)(y0), the Hurwitz jets of f along the orbit. If X^[p](y0) = lam X(y0), then
     N_(n+p) = lam N_(n+1) for all n >= 0.
   - Proof.
     - In characteristic p the operator X^p is a derivation X^[p], and it commutes with X. So Z = X^[p] - lam X
       commutes with X and Z(y0) = 0.
     - Along the Hurwitz orbit y(t), W(t) = Z(y(t)) satisfies DW = (DX)(y(t)) W, because [X, Z] = 0. Since W(0) = 0,
       the Hurwitz recursion W_(n+1) = sum_k C(n, k) A_k W_(n-k) gives W = 0.
     - Hence N_(n+p) = D^n[(X^[p] f)(y(t))]_0 = lam D^n[(X f)(y(t))]_0 = lam N_(n+1).
   - Corollary.
     - On L_p every N_n vanishes. On Fix the odd N vanish and N_p = lam N_1 = 0, so the even conditions of order < p
       suffice.
     - Rank [X(y0); X^[p](y0)] <= 1 for 2 x 4 matrices has codimension <= 3. So every component of L_p has dimension
       >= 12 - 3 - (p + 1)/2 = (17 - p)/2.
     - Orbits that are algebraic curves (X31's, the helical family's) lie on L_p: X^[p] is tangent to the invariant
       curve, hence a multiple of X, with an X-invariant factor.
   - Checks.
     - The identity holds at all 55 parallel points among 20,000 random points mod 7, for all n <= 33, and fails at
       200 of 200 non-parallel controls (`pcurv_identity_p7.txt`).
     - Parallelism holds at every survivor listed in Important 1, and fails at 599 of 600 random points.
     - Generic rank 12 at random points mod 7 (`generic_rank_p7.txt`) and mod 13 (`generic_rank_p13.txt`).
   - **Grade: ACCEPTED** (written proof plus checks; the parallelism at the survivors is a CLAIM per prime, exact mod p).
4. **Main finding 1 as written** (rank stalls at p; "p comfortably above d"; final rank (p + 7)/2 empirical).
   - **The numbers: ACCEPTED (exact mod p)**, and now explained: (p + 7)/2 = (p + 1)/2 + 3.
   - **The mechanism and the rule: rejected**, replaced by verdict 3.
   - "Predicts dimension 0 at p = 17": correct as an expected dimension. But dimension 0 means isolated artefacts can
     occur, so p = 17 does not decide by itself (Important 1).
5. **The leftovers at p = 7, 11, 13 are characteristic-p artefacts.**
   - T-varying classes: **accepted in outline.** They lie on L_p, their tangent dimension equals (17 - p)/2 at the
     sampled points, and their dimension shrinks with p as the lemma predicts.
     - Missing for ACCEPTED: membership in L_p for all of them (done at p = 11 and 13; at p = 7 for 68 points) is not
       a proof that no genuine family hides inside L_p. A genuine family would recur at p >= 19.
   - T-constant class at p = 13: **open** (Important 3).
6. **Census results: CLAIM per prime (exact mod p).**
   - Covered: p = 7 complete (`runs/p7_merge.txt`), p = 11 sub-slice, C11b, C13b complete (Results 2, 3, 6).
   - Checked: the census logic (`census.py`).
     - The P-coordinates P3, P5 are bijective with the 12 coordinates, since C_0 = T0 P3 + ... and C_2 = T0 P5 + ...
       with T0 != 0.
     - Every rank of the affine (lam, P5) system is enumerated, and N_4 is imposed on all F_p-points of the solution
       set.
     - The two code paths are asserted equal to order 8.
   - Checked: the Killing counts against a closed form, (#k0 with k0^4 != 1) (p - 1) p^5. This gives 403,368 at p = 7,
     12,884,080 at 11 and 35,644,128 at 13, equal to the census.
   - Reproduced: slice 17 of the p = 7 census, identical in every field and in all 248 survivors (110 s).
   - X31 and helical completeness: all F_p-points found (merge lines of C11b, C13b).
   - The jobs ran checkout 612cbf77 (C13b log), the resubmission's pinned worktree.
7. **Level-5 filter `level5.py` (Result 5): accepted in outline as a filter.**
   - The lane's controls: Killing points pass, X31 points fail.
   - My non-Killing positive control (`x31_l5_control_out.txt`). X31 Thm C's level-5 set (nu = 2 omega,
     f1 = f2 = f3 = 0, degree 58 over Q) has 2 F_41-roots, giving 32 census points. At the 2 tested, levels <= 4 hold
     to order 30 and `level5.py` says PASS (rank 6 = augmented). At X31 family points with the same (A, omega, k0) off
     nu = 2 omega it says FAIL.
   - So the filter can pass a non-Killing point, and it agrees with X31's (class-specific) level-5 computation.
   - Its FAIL verdicts at the 18 p = 7 and 10 p = 13 sampled leftovers: CLAIM (exact mod p). They concern artefacts
     anyway.
8. **The helical family fails level 5 (main finding 2, second half).** The identity
   (5/108) nu^3 [Q4]_(x^10) + 7 R0 = -320 nu holds, and [Q4]_(x^10) contains no level-5 constant (e31, e13 included).
   - **Grade: ACCEPTED (exact).** Verdict 1(b) reads the top coefficient off the direct E2 residual with k0, nu, T0, I2
     symbolic: identical to (10584 k0^2 T0 - 9828 k0^2 I2 - 6588 nu)/(5 nu^3).
   - The lane's msolve [1] at two primes is consistent. The lane's Killing control is the x^0 rows, which is right; its
     msolve version was killed at 3 GB and proves nothing.
   - Scope as in verdict 1.
9. **The p = 13, 11 census statements "every non-Killing F_13-point ... lies on X31, the helical family, or a 704-point
   set of tangent dimension 2"**: CLAIM (exact mod p), as stated. The reading "probably characteristic-p sets" is
   upgraded by verdict 5.
10. **Scope statements (Failures and scope).**
    - T(s0) = 0 needs its own census: accepted in outline. T2expr's numerator has a 1/T term, by reading
      `reduce_p.py`.
    - The chart-normalisation pitfall of M132 does not apply: accepted. All 12 coordinates are enumerated and no group
      orbit is fixed.
    - P*'s reductions are not F_p-rational in this chart at 7, 11, 13, 17: CLAIM, not rechecked.
11. **Cost and the user's question.**
    - Accepted as measured: grid sizes, times, rates. The rates are consistent with the logs (C13b 1 h 40 on 32 cores
      for 8.3e9 points).
    - Correction: "smallest prime that decides: 17 or more" (result.md l. 156) should read: **19** for an
      expected-empty artefact locus. At p = 17 the leftovers are expected 0-dimensional, so they can be nonzero.

## Errors and overstatements

- `result.md` l. 13-18, NOTES l. 26-28 and l. 117: "the rank grows ... to p at N_(2p-2) ... conditions of order >= 2p add
  nothing"; "a census in d coordinates decides only for p comfortably above d".
  - At random points the rank grows to 12.
  - The stall happens only on L_p, at rank (p + 1)/2 + 3 = (p + 7)/2. At p = 7 this equals p by coincidence.
  - Rule: p > 2(d - m) + 1 (verdict 3).
- `cluster/README.md` l. 17-22: "p = 13 is the first prime that can decide, p = 17 the first with margin". Correct:
  p = 13 leaves 2-dim artefacts, p = 17 possibly isolated ones, and p = 19 is the first with an expected-empty locus.
- `result.md` l. 41, NOTES l. 97-98, `helical_level5.py` l. 141-148: "x^6". The top coefficient of Q4 is that of x^10;
  Q4 has x-degree 10 (`lane/engine_hel.py` main: degrees [10, 9, 8, 7, 10]).
- `result.md` l. 220, "The helical result is restricted to C != 0", and the guards "k0 nu T0 != 0" for the helical
  result. Correct: P non-constant, k0 nu != 0, any T0, constants not assumed symmetric (verdicts 1, 2).
- NOTES l. 133: "So they are NOT the saturation artefact of p = 7". Superseded: the p = 13 leftovers are on L_13, the
  same mechanism at a different dimension.
- `result.md` l. 176: "If C17b shows nothing outside the two families ... p = 17 is the decisive prime". Fine as far
  as it goes. But if C17b shows OTHER points, they are not candidates before the parallelism test (Important 1).

## Relation to the graph

- **New (proposed fact, proved): Helical-axis germs with pressure: a 3-dimensional level-4 family, none at level 5
  (M141).**
  - Proposed text: In X28's hierarchy with pressure and current (particular phi-independent beta branch, eta = B0 = 1,
    arclength, M23's variables P = kappa'/kappa - nu sigma, T = tau - I2 + nu/kappa^2), every germ of levels <= 4 with
    a helical axis (kappa = k0, T = T0 constant) and non-constant P has the following properties. It has
    stellarator-symmetric constants (b11 = 0, c21 = c03, the common value a gauge). It lies on the 3-dimensional family
    R0 = 13 I2 k0^2 - 14 T0 k0^2 - 37 nu = 0, R3 = -36 I2^2 k0^4 - 30 I2 T0 k0^4 + 171 I2 k0^2 nu + 78 T0^2 k0^4
    + 52 T0 k0^2 nu + 7 k0^6 - 25 k0^4 nu^2 - 227 nu^2 = 0, with pp free and b20, b02, c30, c12, j2, I4 rational.
    Its vacuum slice I2 = pp = I4 = 0 is P* [42a45e8c] and its conjugates. No member satisfies level 5, for any
    level-5 constants (e31, e13 included): (5/108) nu^3 [Q4]_(x^10) + 7 R0 = -320 nu, x = P.
  - Hypotheses: k0 nu != 0; P non-constant.
  - Grade: exact | ACCEPTED (M141 REVIEW, verdicts 1, 2, 8).
  - Evidence: the lane's exact solve (reduced system) and the referee's re-solve from EngineHel; EngineHel's conditions
    = the direct E1-E5 obstruction (`swarm/M141/review/hel_direct.py`, as M23's `g0_direct.py` for [e9ddaa30]); the
    identity read off the direct residual with k0, nu, T0, I2 symbolic.
  - Files: `swarm/M141/result.md` (main finding 2), `swarm/M141/lane/helical_*.py`, `swarm/M141/review/hel_*.py`.
  - Relation: the pressure analogue of [828a3af9] (vacuum: four helical points, none at level 5). It adds a third
    explicit pressure family to [1c5c866f]'s list (dies at level 5, not 6). It does not cover constant curvature with
    varying torsion (the analogue of [90f798f4]: open question 3).
- **New (proposed fact, proved; a tool): the characteristic-p lemma for jet censuses (M141 referee).**
  - Proposed text: if X^[p](y0) = lam X(y0) over F_p, then N_(n+p) = lam N_(n+1) for the Hurwitz jets
    N_n = (X^n f)(y0). Hence a stellarator-symmetric mod-p census in d even coordinates with an m-dimensional odd space
    contains the locus L_p (N_0 = ... = N_(p-1) = 0 and X^[p] parallel to X). Every component of L_p has dimension
    >= d - (m - 1) - (p + 1)/2. Algebraic orbits lie on L_p.
  - Grade: proved | ACCEPTED (M141 REVIEW, verdict 3; checks in `swarm/M141/review/pcurv*.py`).
  - Use: a census is decisive only for p > 2(d - m) + 1; survivors off L_p are the interesting ones.
- **New evidence (proposed fact, CLAIM): the pressure census at level 4 (M141).**
  - Proposed text: on M23's chart (stellarator-symmetric, k0 nu T0 != 0 at the symmetry point, particular beta branch),
    all F_p-points of V(40) at all nine symmetric constants were enumerated at p = 7, 11, 13 (and p = 17 pending, C17b).
    The non-Killing ones are X31's family (all its F_p-points), the helical family (all), and leftovers on L_p of
    tangent dimension (17 - p)/2 = 5, 3, 2. These are characteristic-p artefacts, accepted in outline, except the
    T-constant class at p = 13 (open).
  - Grade: CLAIM per prime.
  - Files: `swarm/M141/result.md`, `rounds/R16/cluster_out/M141_C11b/`, `M141_C13b/`, `swarm/M141/REVIEW.md`.
  - No contradiction with any graph fact.
  - It bears on Q4 (pressure) [4b61b244] only through the near-axis hierarchy. It is not the crossing formulation of
    (AX_p) [5120c321]: no direct evidence for (AX_p).

## Open questions

1. **The T-constant class at p = 13** (312 points: T0 = -nu k0^2, nu^2 k0^2 = 3 mod 13, I2 free, 24 pairs (k0, +-nu)).
   Is it a genuine family with constant T and varying kappa (over a number field), or a characteristic-13 locus?
   - On L_13 it costs 6 more conditions than the lemma counts.
   - Why do 608 of the 704 leftovers sit on nu^2 k0^2 = 3 mod 13? A first step: look for an integer coefficient of the
     p-curvature, or of N_0..N_12 on Fix, that is divisible by 13 there.
   - Tests: an exact ansatz T = T0 = -nu kappa(s0)^2 in the reduced system; a census restricted to T0 = -nu k0^2 at
     p = 23 or 37 (3 a square mod p).
2. **C17b and p = 19.** Are there OTHER points at p = 17 off L_17 (X^[17] not parallel to X)? Does anything survive at
   p = 19, the first prime with an expected-empty artefact locus?
3. **Constant curvature with varying torsion, with pressure** (the analogue of X73's [90f798f4]). Is every level-5
   germ with kappa constant and T varying Killing? The p = 7 census has 24 such leftovers, all on L_7 (artefacts).
4. Is every survivor of a mod-p census either on L_p or the reduction of a genuine point (a converse to the lemma)?
   Genuine families with transcendental orbits would lie off L_p.
5. Does the lemma change any earlier census? M132's vacuum census (8 coordinates, p >= 13) is consistent with it.
   The bound should be checked for each census chart in use (M136's level-5 plan included).

## What it answers

- **The brief's question 1** (are the non-Killing F_p-points exactly the known families?): **not decidable at
  p = 7, 11, 13** in this chart, now for a proved reason (the lemma).
  - Outside X31 and the helical family, only L_p leftovers appear, of exactly the expected dimension. The exception
    is one T-constant subclass at p = 13.
  - X31's family appears completely at every prime.
  - The new helical family is a genuine discovery: P*'s pressure deformation, 3-dimensional.
- **Question 2** (level 5): the helical family dies at level 5 (ACCEPTED). X31's dies at level 5 apart from its
  0-dimensional set (known). Sampled leftovers fail. Level 6 was not built, and was not needed.
- **Question 3, the user's question** (is decisive evidence with pressure as easy as in vacuum?): **No**, and now with
  a rule.
  - The census in this chart needs p >= 19 to expect no artefacts, against p >= 13 in vacuum (M132).
  - Its grid has p^9 points, against p^8 in M132's chart: about 2.7e11 at p = 19, roughly 4-8 h on 32 cores by the
    measured rates.
  - Level 5 is needed for any decisive statement, because level 4 has positive-dimensional non-Killing families.
- **Premise check.** The brief asked what the project needs (first evidence with pressure at all constants). Its plan
  (p = 7 first, 11 and 13 on the cluster) could not decide, for the reason the lane found and the lemma explains. The
  P* control was correctly replaced by an exact cross-chart identity.

## Tools and techniques

- **The p-curvature lemma** (verdict 3).
  - It explains census leftovers at small primes and gives the decisive-prime rule.
  - It gives a one-line classifier: test X^[p](y0) parallel to X(y0) using the p-th jets.
  - It applies to every mod-p jet census in the project (pressure, vacuum, level 5).
- **Explicit-orbit families as identities in one orbit variable** (the lane's EngineHel), **checked by direct
  substitution into E1-E5** (`review/hel_direct.py`).
  - Both are reusable for any family whose orbit is a Riccati or trigonometric curve.
  - Next candidate: X31's family, cheap (lane's idea).
- **`level5.py`**, a pointwise level-5 filter along a census orbit, now with a non-Killing positive control
  (`review/x31_l5_control.py`).

## Next steps

1. **Late referee for C17b** (31661490):
   - the hash and checkout as usual;
   - the merge lines: Killing control, HEL 3,944, X31 3,088;
   - `review/pcurv.py 17 merged_other.json` on any OTHER points. Off L_17, a point is a real candidate: run
     `lane/jac.py 17 40` and `lane/level5.py 17 12`.
   - The T-constant pattern of open question 1 cannot show with the constant 3 at p = 17 (3 is not a square mod 17).
2. **A p = 19 census** (cluster, `cluster/census.sh 19 ...`, about 2.7e11 grid points, by the measured rates roughly
   4-8 h on 32 cores, memory as C17b). It is the first prime with an expected-empty artefact locus, and it is what
   "decisive" means in this chart.
3. **A short lane on the T-constant class**: the exact ansatz T constant in the reduced system (as EngineHel for the
   helix), and a census restricted to T0 = -nu k0^2 at p = 23. About 2 h.
4. **The pressure analogue of X73's constant-curvature theorem** (open question 3). With the helical case settled
   here, constant curvature with varying torsion is the next explicit class.
5. **Write the lemma into `qslib` or a census note.** Every census brief should state d, m and the decisive prime
   p > 2(d - m) + 1.
