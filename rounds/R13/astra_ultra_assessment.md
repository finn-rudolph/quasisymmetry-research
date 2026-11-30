Last updated 2026-11-29 23:40 by an assessment agent for the user (Claude Opus 5.5)

# astra-ultra-AX and (AX)(i): what its ideas are worth for further progress

For the user and the orchestrator. Not refereed. The object is the user's experiment `~/Code/astra-ultra-AX/` (28 Nov;
byte-identical to the collected copy `swarm/M119/lane/`, which has an extra `SHA256SUMS.txt`). As asked, I did not
check its code or results for correctness. I rely on the M119 referee (`swarm/M119/REVIEW.md`: sound, two engines on
every decisive point). The experiment's `STATEMENT.md` states (AX)(i) only, i.e. [f785685f], and its (h, g, s) are the
graph's (h0, g0, s0). Where I say "probe" or "test" below, I mean a proposal. The only runs made for this note are in
Sec. 9.

## 0. Short answer

- **As a route to (AX)(i), astra-ultra-AX is a strong re-derivation, not a breakthrough.** Its generic theorem is the
  graph's [fc3ae9bc]. Its exceptional set is a determinantal locus that nobody can compute (degree <= 39,259). Like
  M112's, its method stops where every route has stopped so far: at the real exceptional set.
- **Its most useful product is a presentation, not a theorem.** The harmonic Cauchy-data recurrence gives the whole
  stage-10 system, all equations, at the first stage that can obstruct. It is derived from the statement alone. After
  the top modes, whose pivots are multiples of 1/g, it has 22 equations in about 18 unknowns. After the parameter
  pivots, it has 10 residuals in 5 unknowns with weights (4,3,2,2,1). Its only guards are h g s. An exact point
  certificate costs about 10 s. M120 worked instead in M112's presentation, which keeps only selected equations and
  so needs stage 15-17 and degree 18-21. **The single most promising next step is to feed M119's raw stage-10/11
  Cauchy system into M120's kappa-homogeneous certificate machinery** (Sec. 4, D1). If that works, it gives explicit
  exceptional sets, possibly empty ones, which is what the stratification plan in `STRATEGY.md` lacks.
- **Its one new idea is the upper rank bound from the scheme at infinity.** It is mathematically the most interesting
  part, and it explains *why* the generic Macaulay matrices are rank-deficient. It says nothing about where the rank
  drops: it bounds only the upper side. Its main use is as theory: it may predict the degree drops and the "gap of 3"
  that cost M120 its universal certificate (Sec. 4, D5). It is not a direct route.
- **The h0 = 0 template (`ZERO_H_SAMPLE.md`) is complete for one parameter and does not scale to the plane.** It works
  by making an unknown a coefficient, intersecting two minors by interpolation and deciding the exceptional fibres. It
  is the right tool for single leftover fibres, not for the plane.
- **The geometric results do not bear on (i).** These are the Hamiltonian picture, the explicit helical s0 = 0
  family, the homogeneous potentials and the axis sheet. The exception is one logical remark: finite stages are
  equivalent to formal solutions over real closed fields. It legitimises formal-level arguments (Sec. 4, D6).
- **Exploratory runs (Sec. 9).** M119's stage-10 point certificate succeeds at six further rational points. Five of
  them lie on the planes where its points at infinity collide (g0 = 2h0 - 2s0, g0 = 2h0). So the infinity geometry does
  *not* locate the exceptional set: the exceptional set of the degree-18 certificate is not where the naive picture
  puts it, and may be small.

## 1. The approach of astra-ultra-AX, in detail

### 1.1 Reduction to Cauchy data (`AX_COMPUTATION.md`, first section; M119 verdict 1)

- With u chi = 1 and u F = u G = 0: [u,B] chi = [u,B] F = 0 and [u,B] G = T/W. So [u,B] = c Z for one scalar c, with
  Z = (grad chi x grad F)/(.)_z. Also v = div u = -D/W^2, and the divergence of the bracket gives
  B.grad v = -div(c Z). Hence T and D vanish to order L - 4 iff c and the trace v|_{y=0} do. These are M64's
  identities [d3987f71] in another form.
- A harmonic sigma-odd q_k is determined by its Cauchy data a_kj (coefficients of x^p y^j z^(n-j), p = k mod 2). A
  variation of q_k first enters u at degree k - 3, as delta u = (0, 0, 2 d_y^3 q_k / g). It enters the conditions at
  degree k - 4 linearly: delta c = -(2/g) d_y^4 q_k and delta v = (2/g) d_y^3 d_z q_k. So the coefficients a_kj with
  j >= 3 are eliminated at their own stage with pivots in (1/g) Q. **Three coordinates a_k0, a_k1, a_k2 stay free
  per stage.** Stages 5-6 are fully pivoted. After the top modes, stages 7-10 leave 3, 3, 8, 8 rows: 22 equations.
- Generic elimination: singleton pivots (h/g)(96, 192, 64, 960, 320), and three 2 x 2 systems of adjacent stages with
  determinants proportional to h s. This pairing removes the apparent 2h + s singularity. What is left is ten
  residuals P_1..P_10 in w = (a40, a41, a42, a30, a31), Laurent in (h, g, s). Their weighted degrees in (4,3,2,2,1) are
  7, 6, 9, 8, 10 at stage 9 and 9, 8, 11, 10, 12 at stage 10. The numerators have total degree <= 28 in jets and
  parameters together and 489 to 44,017 terms each (2.9 MB; Sec. 9).
- Compared with the graph's engines:
  - **Minimal stage, all equations.** qexp/CORE10 also works at stage 10. M112 and M120 use *selected* coefficients
    of Delta P, which is why they need stage 15 (M112) and 17 (M120) for the same conclusions.
  - **Minimal guards.** Only h g s (and g, a hypothesis). CORE10 has guards that need separate runs: h0 = 0, and
    formerly s0 = -2h0, g0 = 8h0, 16h0 + g0 = 0.
  - **Independent.** It shares nothing with qexp, CORE10 or M112's exporter. The M119 referee's direct T/D engine
    (`swarm/M119/review/direct_engine.py`) agrees with it at stage 9 (same residual span at four points) and at
    stage 10 (three exact points). The stage-9 point count is 536 by both engines, which is CORE10's degree
    [13abce5a].
- Limitation: the generic residuals divide by h and h s. The plane h0 = 0 needs its own elimination, and there the
  stage-7/8 pivots depend on the unknown a31 (Sec. 1.3).

### 1.2 The rank sandwich with an upper bound from infinity (`AX_GENERIC_DUALS.md`; M119 verdict 4)

- The Macaulay matrix M collects all monomial multiples of weighted degree <= 18. It is 1560 x 1461, with columns
  ordered by weight.
- **Lower bound:** rank_K M >= 1402 over K = Q(h, g, s), from a nonzero 1402-minor at (1,1,1).
- **Upper bound:** rank_K [M; e_0] <= 1402, where e_0 is the constant monomial. This is proved by 59 independent
  K-linear functionals that kill every row and e_0.
  - They live on the four top weight layers. Restricted to the weight-15..18 columns, the rows are the degree-18 part
    of the ideal (P_i^*) in S = K[w, t]/(t^4), where P_i^* is the weighted homogenisation and t the homogenising
    variable.
  - So a functional on S_18 that kills this ideal kills M, and kills e_0, which lies in a low weight.
  - Concretely:
    - 41 point evaluations on the zero set of the leading forms: four rational families I-IV, and two points V, VI
      on the curve b = c = r^2, d = (r^2 - r)/3, a = 2r^4/3 - r^3, at r = 4h/(2h - g) and r = 2h/s;
    - 1 functional from the first-order dual at a fat point p = (0, 0, 3d0, d0, 0), d0 = -4/(3s);
    - 17 more from the local dual at the origin of the chart E = 1, which has length 35.
  - Independence over K follows from specialisation at (2, 5, 3) mod 32003, where the local lengths are unchanged.
- **Conclusion:** e_0 is in the row span over K, so 1 lies in the ideal over Q[h, g, s]_P. The upper bound holds at
  *every* specialisation with h g s != 0, because all 1403-minors vanish identically. The exceptional set is
  therefore only the lower-bound locus Z(Delta) for a 1402-minor Delta. Two consequences:
  - an explicit degree bound, deg(h g s Delta) <= 39,259;
  - a membership test: one rank mod p at a rational point.
- **What is new against M112.** M112 (`swarm/M112/astra/PROOF.md` Sec. 4-5) uses the same sandwich, but proves the
  upper bound by symbolic row reduction of A_O. M119 proves it structurally and explains its value: the rank deficiency
  is the length of the (t^4-thickened) scheme at infinity in degree 18. The precise form, which makes it a reusable
  lemma (Sec. 6, T1):
  - (R^h/J)_D is the cokernel of M_D, where J is generated by the P_i^*.
  - If 1 is in I_D, this cokernel is t-torsion: it lives at infinity.
  - If the torsion has exponent <= 4 in degree D, its dimension equals dim (R^h/(J + t^4))_D, a number computed on
    the top weights alone.
- **What it does not do:** it says nothing about where the *lower* bound fails, and that is the whole difficulty.
  `STRATEGY.md` 2.1 already said this.

### 1.3 One-parameter closures (`PARAMETER_LINE.md`, `ZERO_H_SAMPLE.md`; M119 verdicts 5, 6)

- **Line (1, g0, 1).** The same sandwich over Q(g0). The upper bound comes from 59 kernel vectors of the high-weight
  block M_H (1208 x 874, entries of degree <= 7 in g0), checked by interpolation at 21 integers. Conclusion: all but
  finitely many g0. The exceptional polynomial was not computed, so the line is not closed.
- **The point (0, 1, 1) on h0 = 0.** Keep q = a31 as a coefficient. The linear pivots then contain 32q + 1, 28q - 5
  and 24q + 1.
  - The system: 10 polynomials in (A, C, D) = (a40, a42, a30), weights (3,1,1), weighted degree 10. The matrix
    M(q) is 140 x 120, tiny.
  - The bounds: M_H on the 66 columns with U-exponent < 3 has rank 59 over Q(q), and so at most 59 at every q. Two
    113-minors give the lower bound.
  - The two minors were found by a weighted-column degree bound (761, 801) and exact interpolation (actual degrees
    714 and 750). Their gcd is (2q-3)^2 (8q+1)^2 (24q+1)^59 (28q-5)^105 (32q+1)^275, so the gcd consists of the pivots
    and two small factors.
  - The five exceptional q are decided by unit-ideal computations over Q. 80 s in all.
- **This is the only complete closure of a one-parameter family in the (i) record.** It works because the matrix is
  tiny. At the generic size (1402-minors) the same recipe gives degrees in the tens of thousands.

### 1.4 Geometry and side results (`GEOMETRY.md`, `HOMOGENEOUS.md`, `AXIS_SHEET.md`; verdicts 8-12)

- **Coordinates.** In the coordinates (t, f, j) = (chi, F, G): u = d_t and B = f d_t + j d_f + H d_j. T = D = 0 means
  d_t H = d_t W = 0. The transverse field is Hamiltonian for the area form df dj / W, and [u,B] = -2 S_u B. Known:
  Theorem 1's flux function psi (M27) and M112 verdict 1.
- **A closed-form helical vacuum field** realises every (h0, g0, 0) at all stages (u = K Killing). Known as the
  symmetric jets; only the closed form is new.
- **J_L for all L is equivalent to a formal solution over a real closed extension** (Los, then Tarski). Standard and
  new to the repository. Its use: Sec. 4, D6.
- **J_8 is nonempty for every real g0 s0 != 0** (three triangular regimes). So stage 9 is the first possible
  obstruction anywhere. The first empty stage is exactly 10 on a neighbourhood of (1,1,1), shown by a certified real
  stage-9 root and the implicit function theorem.
- **Side results under extra hypotheses** (homogeneous potentials, a surface of axis-type points): not about (i).

## 2. Comparison with the existing methods for (i)

| Method (lane) | Stage, presentation | What it decides | Exceptional set | Cost | Status |
|---|---|---|---|---|---|
| Generic validity chain (M42, M43, M46, M49) [fc3ae9bc] | 10, qexp + CORE10 (5 core unknowns) | all complex points off Z | Z proper, not explicit | done | exact, ACCEPTED |
| Census (M41, M67) [73f54d5f] | 10, CORE10 | every F_p-point, 21+ primes, h0 = 0 included at 31-73 | none seen | cheap per prime | CLAIM |
| Universal mod p + lift (M88 W11ALL; M83, M85, M86, X45, X48, X50, X51, M93) [0ff527cf], [d8c90967] | 11, M60's core, weighted F4 | all of g0 s0 != 0 mod 65521, 65519 | the lift's open edges: g0-edge, h-corner, jet infinity | 161 GiB, 14-27 h per prime | CLAIM; lift partial |
| Structure (M63, X39, M64) [f306189d], [eaaacfba], [d3987f71] | 10 and all stages | stage 10 = five functionals on the 536-point stage-9 cover | (gives no decision) | - | proved |
| M112 (astra-AX) | 15, selected equations, line data | Zariski-open set, two exact points | rank-drop locus of a 2762 x 2079 matrix | seconds per point | exact, ACCEPTED |
| **M119 (astra-ultra-AX)** | **10, all equations, Cauchy data, 5 unknowns** | **Zariski-open set; exact points incl. (0,1,1); dense open parts of s0 = -2h0, v = 0 and of the line (1, g0, 1)** | **Z(h g s Delta), deg <= 39,259; membership by one rank mod p** | **~10 s per exact point** | **exact, ACCEPTED** |
| M120 | 15/17/19, M112's raw equations, kappa-homogeneous | three whole lines with no exceptional set: (0,2s,s), (0,2s,-s/2), (-s,2s,-s/2) | none on a line; universal out of reach (86 GB at degree 17, 267 GB at 18) | 25 min, 32 cores, 128 GB per line | exact, ACCEPTED |

The routes differ in what they pay:
- **Sandwich routes (M112, M119)** are cheap and generic. Their exceptional set is a determinantal locus, and so far
  nobody has been able to compute such a locus (X47's D, M112's minors, M119's Delta).
- **Pure-degree routes (M120)** produce an *explicit* exceptional set for free: the zero set of the forms
  phi(kappa, params) found in the ideal (M120's K_D). On a line through the origin of the graded parameter space that
  set is empty. Their price is size: the universal (i) problem in M112's raw presentation does not fit.
- **The mod-p + lift route** decides everything at one stage mod p. Its price is the lifting machinery, still open at
  several edges.

Where astra-ultra-AX sits: it improves the *input* that every route needs. It gives the smallest full system at the
first obstructing stage, independent of all other engines, and its only guards are h g s. It does not improve the
*output* side, the exceptional set. Note also that M112's and M119's sandwiches have the same structure; neither is
stronger.

**A connection to check.** M120's homogenisation gives kappa, a, b, g weight 1. Under it, M119's "points at infinity"
(w -> infinity at fixed parameters) correspond to limits with kappa -> 0 and parameters -> 0 at finite w. M120 found
two things in this region:
- "the hyperplane kappa = 0 carries a large part of the zero set";
- every line target carries s^3: "a component over b = g = 0 ... of order 3 along every line".

Both are statements about the fibre over the parameter origin, the region that M119's dual functionals measure. That
the two phenomena are the same is a *hypothesis*; Sec. 5, Q4 says how to test it. If it holds, M119's machinery can
predict degree drops before cluster time is spent.

## 3. How useful is each idea for (i)? Verdicts

| Idea | Use for (i) | Why |
|---|---|---|
| Cauchy presentation (stage 10, all equations, 1/g pivots, guards h g s) | **High** | smallest independent input; minimal stage; fits M120's tools after re-homogenisation (D1) |
| Exact point certificates (~10 s, `generic_residuals.py --fiber`) | **Medium-high** | closes any leftover rational point; checks other engines independently |
| ZERO_H template (unknown as coefficient, minors gcd, fibres) | **Medium** | complete for one parameter when the matrix is tiny; the right tool for single exceptional fibres on h0 = 0; does not scale to two parameters |
| Duals at infinity (upper bound) | **Medium as theory, low as a route** | explains the generic rank deficiency; may predict pure degrees and M120's gap (D5); touches no lower bound |
| Z inside a hypersurface of degree <= 39,259 | **Low** | not computable; the membership test is the useful half |
| Formal solutions over real closed fields | **Medium (logical tool)** | lets a formal-level argument prove finite stages without bounding L (D6) |
| Hamiltonian picture, helical family | **Low** | known; at most positive controls |
| Homogeneous potentials, axis sheet | **None for (i)** | extra hypotheses |

## 4. Research directions, in order

### D1. M120's kappa-homogeneous certificates on the raw stage-10/11 Cauchy system (first; 1-2 days to a decision)

- **Aim.** A pure-degree identity kappa^a phi(h, g, s) in the homogenised ideal of the *raw* Cauchy system. "Raw"
  means only the top-mode eliminations, whose pivots are in (1/g) Q, with no division by h or by h s. phi should
  vanish only on g s = 0, or at worst on an explicit curve or surface. Then (i) holds at stage 10 or 11 on the
  complement, for complex parameters too, with h0 = 0 included.
- **Why this is plausible.**
  - The census [73f54d5f] found no F_p-point of stage 10 on all of g0 s0 != 0 at primes 31-73, h0 = 0 included, and
    none on h0 g0 s0 != 0 at 21 primes. So the true failure set at stage 10 is very probably empty. A universal
    identity exists at *some* degree.
  - The question is the degree. M120's degrees (18 on lines, 21+ predicted universally) are for M112's selected
    equations at stage 17. The raw Cauchy system at stage 10 has 22 equations in about 18 unknowns: fewer of both,
    at a lower stage.
- **Steps.**
  1. Exporter (S1): `alg_jets.py` already works over Q(h, g, s). Export the stage-10 and stage-11 rows after the
     top-mode pivots and clear the powers of g. Write M120's `raw_*.json` format, so that `luprobe.py`,
     `lucert_auto.py`, `maccert.py` and `certcheck.py` run unchanged.
     - Cross-check: equal ideals mod p with M119's ten residuals at three points, and with the referee's
       `direct_engine.py`.
     - Choose the weights by computing the lattice of gradings with kappa (S2). The dilation weights are a_kj -> k - 1
       and kappa, h, g, s -> 1.
  2. Probe mod p on M120's three (i) lines and on one generic line through the origin: find the first D with
     kappa^a s^c in I_D, and the column count at that D. Compare with 18-19 at stage 17.
  3. If the line degree is clearly lower (say <= 15), do the plane h0 = 0 universal (b = 0; s, g free; forms
     phi(kappa, s, g)), then the full universal problem.
     - For h0 = 0 there is a second ready-made input: M60's plane core at stage 11 ([d8c90967]: 70 rows in 14
       unknowns, monomial pivots, guards g0 s0). The M120 referee already names it as a target of the certificate
       method. Running both gives two independent engines.
- **Decision.** If the Cauchy system's line degree is not lower than 18, it has no advantage for pure-degree work; go
  to D2. If the universal forms appear but carry factors beyond g s, those factors are the explicit surface list that
  `STRATEGY.md` wants. Each surface is then a one-parameter-lower problem of the same kind.
- **Payoff.** Best case: (i) at stage 10 or 11 for all complex (h0, g0, s0) with g0 s0 != 0, as one exact identity.
  Theorem 1's container form [30948700] would then need no (i) input beyond it.
- **Odds** (my judgement): line degree clearly below 18, 50%. Universal identity on h0 = 0 within workstation or
  cluster reach, 30-40%. Full universal identity, 15-25%.

### D2. The intrinsic exceptional polynomial of M119's degree-18 certificate, line by line (parallel; cheap to price)

- **Aim.** On a line l(t) in parameter space, compute the generator d_l(t) of
  {d in Q[t] : d e_0 is in the Q[t]-row span of M(l(t))}.
  - Its roots are exactly the points where *no* degree-18 certificate of this multiplier set works. That set does not
    depend on a choice of minor, unlike Z(Delta).
  - Its degree is the price of a family certificate. This is M120's next step 2, done on a 1560 x 1461 matrix instead
    of M120's line systems (20,000-38,000 unknowns) or M112's (i) matrix (2762 x 2079).
- **How.** Work mod p first. Use the Hermite form over F_p[t] with e_0 as the last column; its diagonal entry there is
  d_l. Or use a minimal kernel basis of [M(l(t))^T | e_0] (S3).
  - The entries have degree <= 28 in t, usually far less: <= 7 in g0 on M_H for the line (1, g0, 1).
  - A 1402-solve mod p takes about a second, so evaluation-based pricing over a few thousand values of t takes an
    hour or less.
  - Lines to start with:
    - (1, g0, 1): the strategy agent's T1 found the whole line [1] mod p, so every root of d_l there is an artefact
      of degree 18;
    - the line through M112's point, which also gives a comparison with ILINE7;
    - two random lines in D_ell.
- **Then.** If deg d_l is in the tens or low hundreds:
  - Lift the family certificate. Check it by evaluation at deg + 1 points, as `check_parameter_line.py` does.
  - Decide the real roots of d_l by point certificates: rational roots in 10 s; irrational roots over a number field,
    or by D1's line certificates, or at stage 11.
  - Then planes (bivariate). If the degree is in the thousands, stop: it is the minors problem again.

### D3. The plane h0 = 0

- First choice: D1 with b = 0 (two parameters, both graded).
- The ZERO_H template stays the tool for *single* fibres. Two uses:
  - points that D1 or D2 leave over, such as roots of phi on h0 = 0;
  - the q-pivot fibres 32 a31 + 1 = 0 etc. if D1's input still has pivots that depend on unknowns.
- Do not extend ZERO_H to (q, g0, s0) as three coefficients: its minors would be trivariate of degree in the
  hundreds per variable.

### D4. Leftover points and independent cross-checks (small, any time)

- Every rational leftover point of D1 or D2 is a 10-second exact certificate in M119's presentation (off h = 0), or a
  ZERO_H-type computation (on h = 0).
- An independent stage-10 check of M120's lines, which rest on M112's exporter alone:
  - rational points of (-s, 2s, -s/2) in M119's presentation, decided at stage 10;
  - rational points of the two h0 = 0 lines (0, 2s, s) and (0, 2s, -s/2) by the zero-h route.
  These are checks of the exporters, not proofs of the lines. A whole line needs D1 or D2.

### D5. Theory: the cokernel at infinity, degree drops and the gap of 3 (1-2 days of thinking and small computations)

- State the sandwich once as a lemma, with its specialisation conditions (Sec. 6, T1).
- Use it as a **predictor**. For a graded system, the rank deficiency of M_D is the Hilbert function, in degree D, of
  the t-torsion (in M120's setting: the kappa-torsion and the fibre over the parameter origin). The torsion is
  computed from the leading forms alone, a far smaller system.
  - Test: compute this for M120's model "all t_{k,1} = 0", where everything is known (lines 14, universal 17,
    certificate E4). Does the predicted first degree reproduce 14 and 17? Does the s^3 factor on lines appear as the
    order of the infinity scheme along a line?
  - If yes, the same computation sizes D1's jobs before they run. It is a cheap replacement for M120's lesson
    "measure the universal degree in a model first".
- **Explain families I-VI by hand.** Which degenerations of the jet are they? Likely candidates: degenerate crossings
  (kappa -> 0), W -> 0 (the (AX0) regime), and symmetric limits.
  - One consistency check is already in hand. Point VI (r = 2h/s) meets the stage-9 gcd root r = 2 exactly on
    h0 = s0, where the stage-9 count drops from 536 to 535: M46's escape [322e3b60], M119 referee's count.
  - A structural description would also serve the lift programme's open item "jet infinity over the parameter torus"
    ([0ff527cf], Missing), if it is ported to M60's weights.
- The exploratory runs in Sec. 9 show that this theory will *not* by itself locate the exceptional set. Its value is
  predicting degrees and explaining drops, not deciding points.

### D6. A formal-level route (long shot; only if someone wants a structural proof)

- M119 verdict 9: J_L(p) is nonempty for all L iff a formal solution with parameters p exists over some real closed
  field containing R.
- So *any* purely formal-algebraic proof that formal solutions with s0 != 0 do not exist (over every real closed
  field, or over every algebraically closed field of characteristic 0) proves (i) at finite stages, without ever
  bounding L.
- The natural input is X39's explicit all-stage obstruction tower [eaaacfba]. Its coefficients are rational in the
  stage, for example c_m with m = L - 7.
- **Question to answer first:** is there a quantity in finitely many low jets that the stage-L obstruction forces to
  satisfy a relation polynomial in L, for all large L? If so, infinitely many L give finitely many polynomial
  equations in finitely many unknowns: a finite problem.
- The graph's verdict so far is "neither gives a decision route" (K63, K71), because every stage adds unknowns. I give
  this under 10%, but it is the only route here that is not a certificate.

### Not recommended

- Computing Delta, any 1402-minor, or any determinantal locus of a matrix of this size: X47, M112 and M108 all stopped
  there.
- A three-level stratification by minors (surfaces, then curves, then points). Only if D1's forms or D2's polynomials
  are of low degree.
- More isolated exact points for their own sake: they do not add up to a region.
- The homogeneous-potential and axis-sheet lines of thought, for (i).
- Rewriting the lift programme in M119's coordinates. That would restart a programme that is deep in its own charts;
  port only the infinity analysis (D5).

## 5. Questions that should be answered

1. **Q1. Universal identity at stage 10?** Is kappa^a g^j s^k in the homogenised ideal of the raw stage-10 Cauchy
   system for some a, j, k? Mod p first, by D1's probes. If not at stage 10, at stage 11? The census predicts yes at
   stage 10. The referee's open question 1 asks the same for the 5-unknown residuals on h g s != 0.
2. **Q2. Line degree of the Cauchy system.** On M120's three (i) lines, at stage 10 and at stage 11: the first pure
   degree, and the Macaulay size there. Is it below M120's 18-19?
3. **Q3. Price of the family certificate.** What is deg d_l(t) (D2) on (1, g0, 1) and on two random lines in D_ell? Are
   its real roots artefacts? The strategy agent's T1 says yes on (1, g0, 1) mod p.
4. **Q4. Does the infinity scheme explain M120's gap?** Does the dual-functional length at the parameter origin
   predict the first degrees (lines 14 and universal 17 in the model t = 0; lines 18 and universal >= 19 in the real
   system), and the factor s^3 on lines?
5. **Q5. Is the length at infinity constant on g0 s0 != 0, h0 != 0?** If it is, every failure of the degree-18
   certificate is a regularity or "affine" failure, and the infinity theory is purely a degree predictor. If it jumps,
   the jump locus is an explicit part of the exceptional set. Test: the rank of M_H at random points of candidate
   planes, mod p, seconds each. My six points (Sec. 9) found no jump of the full rank.
6. **Q6. Does stage 10 already hold on all of h0 = 0?** The graph has stage 11 mod p [d8c90967]; stage 10 on h0 = 0 is
   CLAIM on ET0's charts only [344bb284]; ZERO_H has one exact point. M41's census suggests yes.
7. **Q7. What are families I-VI and the fat points, geometrically?** (D5.)
8. **Q8 (D6).** Can the all-stage tower be turned into finitely many conditions on low jets by its dependence on L?

## 6. Theory to build

- **T1. The sandwich lemma, stated once** (a tool fact for the graph). Setting:
  - a weighted polynomial system over a parameter domain A, entries in A[w];
  - a degree D, a multiplier set, and the weighted homogenisation in R^h = Frac(A)[w, t].
  
  Statement:
  - rank M_D = #columns - dim (R^h/J)_D.
  - If 1 is in I_D, the cokernel is t-torsion.
  - Upper bounds proved by functionals on (R^h/(J + t^c))_D hold at every specialisation where the entries are
    defined.
  - Hence: a lower bound at one point gives 1 in I on the complement of one minor; a lower bound on a curve gives
    the same on that curve.

  It covers M112 Sec. 4-5, M119 and the projection step of `PARAMETER_LINE.md`, and makes "rank mod p at a point"
  arguments uniform. It also states exactly what an exceptional point is: either the infinity part grows there, or
  the torsion exponent exceeds c.
- **T2. Degree prediction from the infinity scheme** (D5). A heuristic, then a lemma: the first pure degree of a
  homogeneous certificate is bounded below by the vanishing degree of the torsion's Hilbert function. Test it on
  M120's models.
- **T3. A geometric account of the infinity components** (Q7), with the h0 = s0 escape as a test case.
- **T4. Formal-level transfer** (D6): M119 verdict 9 written as a project lemma, together with the algebraically
  closed version, which is simpler and suffices when complex jets are excluded too.

## 7. Software to write

| | What | Built from | Size |
|---|---|---|---|
| S1 | Raw stage-L Cauchy exporter (L = 10, 11, 12): parameters symbolic or on a line or plane, kappa-homogenised, M120's JSON format, with cross-checks against M119's residuals and the referee's `direct_engine.py` | `swarm/M119/lane/alg_jets.py`, `swarm/M120/lane/sysgen7.py` (format) | 1 day |
| S2 | Grading finder: the lattice of weightings making a system homogeneous, with kappa, minimising the kappa spread | the 30-line probe of Sec. 9 | hours |
| S3 | Line annihilator d_l(t) mod p: Hermite form or minimal kernel basis over F_p[t] (PML/NTL or Sage), or evaluation plus rational reconstruction on a canonical solution; then an exact lift checked by evaluation | `alg_macaulay.write_matrix`, `check_parameter_line.py` | 2-3 days |
| S4 | Generic infinity-length tool: dual functionals and local lengths of the leading forms, over Frac(A) and at points, for any weighted system (for D5/T2) | `alg_generic_geometry.py`, `alg_local_length.py`, `alg_generic_witness.py` | 2 days |
| S5 | Batch point certifier: M119's `--fiber` route on a list of rational points, with logs suitable as evidence (sha256 of inputs, denominators) | `generic_residuals.py` | hours |

S1 comes first: D1 needs nothing else, because M120's tools do the rest.

## 8. What changes for the round's plan

- `STRATEGY.md` Sec. 0 plans (i) as a three-level stratification after (ii-a)'s curve step. D1 can be tried *now* and
  independently of (ii-a). If it works, it replaces most of that plan.
- The (i) development lane proposed by the orchestrator (WORKING_MEM, not agreed) would fit D1 + D2. Setup: Fable or
  Opus xhigh, in the repository, cluster by request (M120's line jobs needed 128 GB). Brief:
  - the raw stage-10/11 Cauchy system (S1);
  - M120's `lane/` tools;
  - the decision rules of D1 and D2;
  - M119's `ZERO_H_SAMPLE.md` for leftover fibres on h0 = 0.
- M119's presentation also serves the independence requirement (`rules/COMMON.md`): it is the only engine for (i)
  derived from the statement that shares nothing with qexp, CORE10 or M112.

## 9. Exploratory runs for this note (internally run; M119's own code; not evidence)

All in the scratchpad copy of `swarm/M119/lane/`; nothing in the repository changed apart from this file.

1. **Full residuals.** `python3 -B swarm/M119/review/gen_full.py` in the copy wrote `full_residuals.txt`.
   - Laurent shifts from (-3,-2,-1) to (-7,-5,-3).
   - Term counts 1655, 489, 5340, 2374, 13525, 7292, 3151, 21782, 11096, 44017.
   - Total degree <= 28.
2. **Gradings.** No weighting of (A, B, C, Y, Z, h, g, s) makes the ten numerators homogeneous: the difference
   lattice has full rank.
   - Under the dilation weights (3,3,3,2,2; 1,1,1), the numerators span weights 6-14 up to 10-28.
   - So the *eliminated* 5-unknown form would carry kappa-degrees of 8-18 after kappa-homogenisation. It is the wrong
     input for pure-degree certificates; D1 uses the raw form instead.
3. **Point certificates.** `generic_residuals.py --fiber H G S` (exact integer row-span certificate at weighted degree
   18; about 10 s each) succeeded at all six points:

   | Point (h0, g0, s0) | Plane | DEN bits |
   |---|---|---|
   | (2, 5, 3) | control | 15,790 |
   | (2, 2, 1) | g0 = 2h0 - 2s0 | 12,287 |
   | (3, 4, 1) | g0 = 2h0 - 2s0 | 13,542 |
   | (1, -2, 2) | g0 = 2h0 - 2s0 | 11,890 |
   | (1, 2, 3) | g0 = 2h0 | 12,704 |
   | (2, 4, 1) | g0 = 2h0 | 12,521 |

   - g0 = 2h0 - 2s0 is where points V and VI at infinity coincide. g0 = 2h0 is where V leaves the chart.
   - (1,1,1) on h0 = s0 was already certified by M119.
   - So none of the naive collision loci of the infinity points lies in the certificate's exceptional set (Q5).
   - These are exact for the points themselves, but unrefereed and internally run, so not graph evidence as they
     stand. If wanted, S5 makes them evidence.

## Pointers

- The experiment: `swarm/M119/lane/RESULTS.md`, `AX_COMPUTATION.md`, `AX_GENERIC_DUALS.md`, `PARAMETER_LINE.md`,
  `ZERO_H_SAMPLE.md`, `GEOMETRY.md`. Its review: `swarm/M119/REVIEW.md`.
- M120: `swarm/M120/result.md` (Sec. 0 method, E7-E8, P4, Sec. 5, 8, 9); `swarm/M120/REVIEW.md` (Tools and
  techniques; Next steps). M112's equations: `swarm/M112/astra/PROOF.md`.
- The round's strategy: `rounds/R13/STRATEGY.md` Sec. 0-1 (tests T1, T4(i) in `rounds/R13/strategy/`).
- Graph: [f785685f], [73f54d5f], [fc3ae9bc], [344bb284], [d8c90967], [0ff527cf], [13abce5a], [322e3b60], [f306189d],
  [eaaacfba], [d3987f71], [30948700], [6394de0d].
