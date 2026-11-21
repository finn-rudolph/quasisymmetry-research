Last updated 2026-11-21 15:40 by the referee of X39 (Claude Opus 5.5)

# X39 REVIEW: the obstruction tower at the crossing (I1, I15)

Referee: fresh Opus agent, `rules/REFEREE.md` ("Referee (when a lane has ended)"). X39 is an exploration lane (Astra,
two turns, 14:08-15:10): its claims are refereed and its new observations named (section "What is new").

Read in full: `MISSION.md`, `PRIOR_ART.md` and `prior/`, `result.md`, `NOTES.md`, `structure.md`, `allstage_work.md`,
`finite_presentation.md`, `moving_audit.md`, `plane_audit.md`; the scripts `defect.py`, `check_admissible.py`,
`canonical.py`, `model_generators.py`, `allstage_symbolic.py`, `independent_admissible.py`, `moving_exact.py`,
`moving_triangular.py` (`moving_blocks.py`, `moving_tangent.py`, `moving_series.py` skimmed). Context: facts d23b8cb5,
584ee5f0, f306189d, c6e4bc52, 7a77245e, 322e3b60, 73f54d5f; M63 `REVIEW.md` verdicts 1-7 and
`review/ref_stages.py`; M25 `theorem.md` Prop. 5 and Sec. 6; M27 (E0); M31 `theorem.md` Sec. 5; M40 `theorem.md`
Sec. 0; K7, K28, K33, K45, K57, K71; `rounds/R9/IDEAS.md` (I1, I3, I15, U2, U7), `rounds/R10/IDEAS.md` I8;
`swarm/M64/result.md` (overlap only; not edited).

**Reruns.** A `git archive` copy of HEAD 4cbc9c8 in the session scratch directory, cores 4-7, `ulimit -v` 3 GB.
Commands: `review/rerun.sh`; timings and outcomes: `review/referee_log.txt`. Every X39 log I reran is reproduced
(identical after removing timestamps): `defect.py` (0.9 s), `allstage_symbolic.py` (9.4 s), `prior/p1_line_derivative.py
15` (6.9 s), `model_generators.py 30` (3.1 s), `check_admissible.py 17` (10.9 s), `independent_admissible.py 2 3 5 17`
(6.6 s), `canonical.py 19` (20.6 s), `moving_triangular.py` at (2,3,5) L = 9, 10, (4,3,-5) L = 10, (2,3,0) L = 10
(26-36 s each).

**Independent work.**
- `review/ref_pooled.py` (my engine; no code of X39, M63, M40 or the M63 referee; only the definitions are shared):
  at a random invariant crossing 4-jet it assembles the WHOLE linear block of levels L-3, L-2, L-1 in all invariant
  unknowns and its map to Phi_(L-4), and checks dim ker = (top symbol) + 5 and image = (all rows without z) + span(CF).
  It names no fibre direction, so it tests the canonical image and the fibre exhaustion together. Exact over Q at 90
  (stage, point) pairs, L = 9-31, nine parameter points including 5h+4s = 0, g-4h+4s = 0, h = s, 2h+s = 0 and two with
  s = 0; the control alpha + 1 is rejected (`review/ref_pooled.txt`).
- `review/ref_frozen.py`: (1) sympy check of X39's congruences (D) for all seven operators on all four columns,
  m = 2..12, h, g, s, alpha symbolic; (2) minimal generator counts in a dual-polynomial formulation (lift =
  multiplication) at six points and on h = s at two points, through stage 30 (`review/ref_frozen.txt`).
- By hand: (D) and the p_m argument; `finite_presentation.md` Sec. 2-6; the stabiliser theorem on h = s; the s = 0
  model (G0); the defect E10 from CF and (D); (G1)-(G4); the divided difference K_a and (12)-(14); the saturation
  argument of `moving_audit.md` 9a; Lambda S = Id in (28).

## Verdicts

1. **The x-transfer defect of M63's fifth functional** (`structure.md` Sec. 5, `defect.py`, `runs/defect.txt`). The
   functional on the stage-9 rows whose d_x-lift is 2240 h s l5 takes the values 0, 0, 0, 0,
   4300800 h^2 s^2 (5h+4s)(g-4h+4s) on G, SH, SB, K, X0 (identity over Q in (h, g, s), 3-jet, 4-jet).
   **ACCEPTED (exact).**
   - Rerun identical (the M63 referee's engine through the prior script). Second engine: X39's sparse engine at
     (2,3,5) (`independent_admissible.py`, rerun). Third, by hand from CF and (D) (verdicts 2-3): with lambda the
     inverse lift, lambda(A_2) = lambda(B_2) = lambda(C_2) = 0, lambda(D_2) = -beta lambda(p_2)/3,
     lambda(p_2) = 560 h s l5(p_3), l5(p_3) = -8, so lambda(X0_9) = 960 h s (-beta/3)(560 h s)(-8)
     = 4300800 h^2 s^2 P v.
   - Reading: v = g - 4h + 4s = 2a'(0) by M27's (E0) at k = 1, a = 0. So off P v = 0 exactly four of the five
     stage-10 functionals are d_x-lifts of stage-9 ones, on P v = 0 all five (Errors 1).
2. **Canonical image at every stage and sliding-fibre exhaustion** (`structure.md` Sec. 2, `allstage_work.md`,
   `allstage_symbolic.py`; the statement of fact eaaacfba). For L >= 9 and h g != 0 the fibre of stage-(L-1) jets with
   fixed levels <= L-4 has five directions modulo the top symbol, and their z-type image is span(A_m, B_m, C_m, D_m)
   (s != 0) resp. (CF0) (s = 0, Omega_0 != 0). **ACCEPTED (exact, computer-assisted; the exhaustion by hand).**
   - The script, read line by line: finite-shift calculus in t^(N+a) w^b z^c over Q(i)(N)[h, g, s, 3-jet, 4-jet], N an
     indeterminate; Delta_2 = 4 d_t d_w with an explicit right inverse; every symbol bracket, dot, Laplace and
     divergence residual asserted zero; the z-free intermediate obstruction of X0 killed by a level-(N+1) stream; each
     column compared coefficient by coefficient (X0 = p_X D + c_C C + c_A A, K = p_K C + k_A A, G, SH -> A, SB -> B);
     denominators only at N = -1, 0, 1, 2; gauge coefficients real and half-turn parity checked, which is what the
     branch-plus-conjugate step needs (the background is real). Not interpolation in N. The background is the M63
     referee's invariant 4-jet (equations through level 4 checked). The coefficients reproduce 584ee5f0 at L = 9-11.
   - Exhaustion (`allstage_work.md`, "Generic sliding-fibre exhaustion"), read line by line: the fibre and
     Phi_(L-4) are affine for L >= 9 (level sums); first transfer at every level (M63 verdict 1); ker T_(n+1) has
     dimension 4 on the invariant level-n symbol; the z-type second-generation images of G, SH, SB, K have rank 3 when
     h g != 0; so 1 + 4 directions. Correct. h = 0 is not covered (the rank-3 step fails), as the lane says.
   - s = 0: specialising the polynomial identity of the raw X0 column gives Omega_0 z r R_m up to a non-zero factor,
     hence (CF0) when Omega_0 != 0.
   - Second engine (K57): `review/ref_pooled.py` (above) agrees at all 90 pairs, L up to 31. Further engines at finite
     stages: `canonical.py` (the M63 referee's engine, all parameters symbolic, L = 9-19) and
     `independent_admissible.py` (rational points, L = 9-17).
   - Scope: fibres over fixed levels <= L-4 (sliding), not over one fixed 6-jet at all later stages; one fixed low jet;
     no nonlinear statement.
3. **Derivative-transfer lemma (D) and the line/axis table** (`structure.md` Sec. 3). pi d_x D_m = m D_(m-1) +
   c_m A_(m-1) + beta p_(m-1); pi d_xx D_m = 2 m beta p_(m-2) and pi d_yy D_m = -6 m g P p_(m-2) modulo the image;
   the yz and zz identities exact; A, B, C map into the image; p_m is not in I_m (m >= 2). Hence d_x, d_xx lose exactly
   one functional iff P v != 0, d_yy iff P != 0, d_yz and d_zz none (fact 7ba570a5 (a)). **ACCEPTED (proved, given
   verdict 2).**
   - Re-derived by hand (yy via Delta_2 D_m = 24 m E p_(m-2) mod I, t = 12(H^2 - E)); `ref_frozen.py` part 1 confirms
     all seven operators on all four columns for m <= 12. The duality step is right because pi d is onto.
   - A statement about the frozen tower (one fixed low jet). The reading "d_x along the line, d_zz along the axis" is
     heuristic: the x motion leaves a = 0 unless v = 0, and d_z changes the parity sector (M63).
4. **The brief's six-generator count** (`structure.md` Sec. 1, 4; `check_admissible.py`, `independent_admissible.py`).
   (i) If h g s P v != 0, the sum of the individually admissible x, xx, yy, yz, zz lifts misses p_m at every L >= 11.
   **ACCEPTED (proved, given verdict 2).** (ii) Its exact codimension 2 at L = 11 and 1 at L = 12-17 at (2,3,5) and on
   s = -2h: exact at rational points, two engines, reruns identical: **CLAIM** (points). (iii) PRIOR_ART measured weak
   containment (K_L inside the span of all lifts, cancellation between inadmissible lifts allowed), not generation;
   its "six generators" and "formally integrable after stage 10" are withdrawn (Errors 1).
5. **Finite presentation over k[Q, R, Z] on h g s (h-s) != 0** (`structure.md` Sec. 4a, `finite_presentation.md`).
   Q = g d_xx + v d_yy, R = (d_xx + d_yy)^2 and Z = d_zz preserve the tower; K is generated in stages <= 14, with
   relations in stages <= 16; the generator bound also with d_yz added. **ACCEPTED (proved, given verdict 2).**
   - Checked step by step: preservation (g 2m beta - v 6 m g P = 0; Delta_2^2 D_m = 8 t z d_yy R_m); V free of rank 8
     over S with the listed basis; coefficient ideals and lcm syzygies (degree <= 10); Q: I_m -> I_(m-2) triangular with
     diagonal (g-v)(m+2)(m+1), g(m+2)(m+1), (g-v)m(m+1), (g-v)m(m-1) (C and D entries re-derived); N free over k[q] of
     rank 8; K intersect qV' = qK; the generator bound; the Koszul presentation (P) and the splitting of F_0.
   - Consequence: at (2,3,5, alpha = 7) the minimal counts 14 over k[Q,R,Z] (5, 5, 2, 2 at stages 9-12) and 12 with
     d_yz (5, 5, 1, 1) hold at every stage: **exact** (`model_generators.py`, rerun). The same counts at five more
     points, including P = 0 and v = 0 (`ref_frozen.py`): **CLAIM** for general parameters.
   - Finite generation over k[Q,R,Z] alone is immediate from Noetherianity once the operators are known to preserve K
     (`structure.md` Sec. 4a); the content is the choice of operators and the bounds.
6. **No finite constant-operator generation on h = s, h g != 0** (`allstage_work.md`, last section;
   `finite_presentation.md` Sec. 6). The stabiliser of K among parity-preserving constant-coefficient operators is
   {q : q(xi, eta, 0) in k + b k[xi, eta^2]}, b = xi^2 + eta^2; K is not finitely generated over it (its zeta^1
   projection is eta^2 b A, A = k[xi, eta^2], isomorphic to A over k + bA, and A/bA = k[xi]). **ACCEPTED (proved,
   given verdict 2).**
   - Checked line by line: the auxiliary model D^0 = D - beta p is stable (E = 0 on h = s); the defect
     beta d (m)_(d-1) P(1,i) p_(m-d) of a degree-d planar symbol (the Euler-identity step re-derived); operators with a
     zeta factor are stable; odd operators cannot preserve K; the zeta^1 image is exactly eta^2 b A (completion through
     the zeta^2, zeta^3 layers is triangular).
   - `ref_frozen.py`: on h = s, 3 (with d_yz: 2) new generators at every stage 11-30 at two points, as predicted.
   - Frozen statement: nothing about moving or degree-dependent operators or the nonlinear problem (the lane says so).
7. **The s = 0 model has three generators** (`structure.md` Sec. 4b). Over k[xi, eta^2, eta zeta, zeta^2] the
   annihilator of (CF0), continued below stage 9 by the lane's convention, is minimally generated by zeta^3,
   eta zeta^2 b, eta^2 zeta b^2 (stages 7, 9, 11). **ACCEPTED (proved) for the model.** At stages >= 9 the model is the
   frozen tower when h g Omega_0 != 0 (verdict 2); at stages 7, 8 the continuation is a convention (its dimensions
   K_7 = K_8 = 1 agree with PRIOR_ART's sampled points; identification with the PDE not proved).
8. **A finite invariant constraint ideal on M25's regular chart** (`structure.md` Sec. 7). On a s h k g (1 + a^2) != 0
   the ideal of all reduced higher constraints and their X-derivatives is finitely generated and X-stable, so finitely
   many constraints at one point of a regular integral curve imply all along it. **accepted in outline.** The
   argument is standard and right; it rests on M25's statement (`theorem.md` end of Sec. 5) that the higher
   constraints are rational on the 12-dimensional phase space with denominators from the listed pivots, which M25
   states without writing them out. Non-effective; nothing at a = 0; no bearing on (AX)(i) (the lane says so).
9. **A generator count bounds no deciding stage** (`structure.md` Sec. 8). For t' = 1 and the one constraint t^N, the
   derivatives of order < N vanish at t = 0 and the N-th is N!. **ACCEPTED (proved; elementary).** It refutes the
   inference "six generators, hence formally integrable after stage 10, hence an explanation of U2" (PRIOR_ART lines
   139-147): formal integrability also needs compatible affine equations and surjective prolongations, which frozen
   counts do not give.
10. **The two proposed forms of (AX)(i)** (`structure.md` Sec. 6; `moving_audit.md` Sec. 5, 7). (T): the x motion
    leaves a = 0 unless a'(0) = 0, so it is no vector field on the crossing cover; F1-F3, F4/3 are V_x of the stage-9
    functions at full stage-9 jets (translation covariance); with F5 they restate M63's five conditions. (F) for formal
    solutions is implied by finite (AX)(i); the converse needs an extension theorem. The real scope of (i) is stated
    correctly (h = 0 included, no sign conditions). **accepted in outline.** No form provable for all parameters was
    found: the honest negative answer to the brief's sub-question 3.
11. **Moving affine classes: linear algebra and a chart connection** (`moving_audit.md` Sec. 1-2, 5a-5b). The second
    fundamental map (1), the intrinsic first prolongation [Vb + (VA) t_*] (3)-(4), the Schur chart (17)-(19), the
    projector connection and curvature (20)-(21), the second-order condition (22), the lower-block conditions (6)-(8),
    (23)-(24), (26). **accepted in outline** (standard; I checked (1)-(4), (17)-(19), (22)). M63's chart connection
    (28)-(31): Lambda S = Id and Gamma = -2 dH E_54 checked; a chosen flat connection without intrinsic content, as the
    lane says. The structural point is right: frozen row lifts omit (V lambda) b and (VA) t_*, so frozen transfer
    cannot be the nonlinear bridge.
12. **Regular symbol frame through a = 0 and the first mixing** (`moving_audit.md` Sec. 3-4). K_a = (A_a - B_a)/(a n)
    tends to kk(Re zeta^(n-1)), and d_a(pi_z T K_a) at a = 0 equals pi_z Gen2 G_(n-1)
    = 8 s (n-1)(n-2)(n-3) z Re zeta^(n-4) (both re-derived, the second from (11) and 584ee5f0's G formula).
    **accepted in outline**: (11) is M18 Lemma 2's transfer of the tilted family, which I did not re-derive, and the
    z-freeness of A_a's transfer is argued in one line. "Pooling generations absorbs the singular direction" is
    heuristic.
13. **The obstruction image jumps at a = 0** (`moving_audit.md` Sec. 9; `moving_triangular.py`). On the printed
    rational families of compatible invariant line 4-jets (u0 = (0, a, 1); levels <= 4 exact over Q(a); analytic at
    a = 0) with crossing labels (2,3,5) at L = 9, 10 and (4,3,-5) at L = 10: the lower kernel drops from 12 (a = 0)
    to 10 (over Q(a)); the crossing image and the saturated limit of the off-crossing images both have rank 7 and
    together rank 8 (y^4 z, resp. x y^4 z, lies in the limit, not in CF); at (2,3,0) they agree (rank 7). In the
    generic L = 10 chart H(a) = H0 + u(a) ell, ell = (0,0,0,1,0,-8,2). **CLAIM** (exact over Q(a) on three families;
    reruns identical).
    - The saturation argument and the completeness of the symbol basis off a = 0 (9a) and the witness argument (9b)
      are right; "no continuous image subbundle with the crossing image over all compatible 4-jets" follows from one
      family and is correct.
    - Read off the logs (the lane states it only for H0, 9e): in the three s != 0 runs the limit's z-type part is the
      zero-strain image (CF0), so the limiting quotient is M63's s = 0 coordinate quotient, whatever s (IDEAS U11).
    - Not stage-9 solutions, not physical line motion (the lane says so). The earlier `moving_blocks`,
      `moving_tangent`, `moving_series` results (NOTES items 14, 19, 23) are sample CLAIMs superseded by these.
14. **The two planes** (`plane_audit.md`). (G1) Hess_perp psi = diag(-v/2, -g/2) at the invariant crossing, so h = s
    iff the flux Hessian is scalar (circular quadratic section); (G4) g d_xx + v d_yy = -2 cof(Hess_perp psi) :
    Hess_perp. **ACCEPTED (proved; hand algebra from M32's and M40's formulas, re-derived).** (G2)-(G3) zeta = -i g/2,
    zeta' = g s, R_d(zeta) = g(s - h) are right, but "5h + 4s = 0 iff 9 zeta' = 5 R_d" is no geometric meaning
    (Errors 2). "No earlier 5h + 4s plane": confirmed by my search (M31's drop plane is 4h0 + 5g0 = 0, another plane).
    The coincidence "h = s: M31's degree drop, M46's cusp escape, loss of finite generation" is not explained (the lane
    says so; IDEAS U10).
15. **(AX)(i)** (`result.md` Sec. 1, "Full real (AX)(i)"). X39 decides no part of (i), over R or C, and says so in every
    summary. **Correct.**

## What is new

New in the repository: the canonical image and fibre exhaustion at every stage (verdict 2; M63 had stages 9-11); the
exact defect E10 and the transfer planes 5h + 4s = 0 (nowhere before) and v = 2a'(0) = 0 (verdicts 1, 3); the
correction of the brief's six-generator and formal-integrability reading (verdicts 4, 9); finite generation with
bounds off h = s and its failure on h = s, with the operator g d_xx + v d_yy = -2 cof(Hess psi) : Hess (verdicts 5, 6,
14); the s = 0 three-generator model (7); the jump of the obstruction image at a = 0, whose limit is the zero-strain
quotient (13); the regular symbol frame and first mixing (12); h = s as the circular-flux-Hessian plane (14). Not new:
closure of the unknowns along the line (M25), the d_x reading of l1-l4 and K_6 = K_7 = K_8 = 0 (PRIOR_ART), a'(0)
(M27), the h = s drop and cusp (M31, M46), and the regular-chart closure (verdict 8; implicit in M25 Sec. 5).

## Errors and overstatements

1. `PRIOR_ART.md` lines 120, 139-147 and `MISSION.md` lines 48-57 (the brief writer, not X39): "through stage 15 the
   tower is generated by six functionals", "formally integrable after stage 10", "a candidate explanation of U2",
   "the line lift and d_yy lose exactly one dimension" at every step, and the l5 pull-back "fails on exactly one
   column". Correct: the count was weak containment, and admissible pure lifts never generate (verdict 4); over the
   preserving ring k[Q, R, Z] the tower has 14 minimal generators at stages 9-12 at the sample (verdict 5); the loss is
   one off P v = 0 (x, xx) resp. P = 0 (yy) and zero on those planes (verdicts 1, 3); a generator count bounds no
   deciding stage (verdict 9).
2. `plane_audit.md` lines 117-122, `result.md` lines 200-202, `structure.md` lines 148-149, `NOTES.md` item 16: (G3)
   "5h + 4s = 0 is exactly 9 zeta' = 5 R_d(zeta)" as a geometric characterization ("the conformal-shape velocity equals
   5/9 of the natural hyperbolic drift"). At the crossing zeta' = g s and R_d(zeta) = g(s - h) are two independent
   linear forms in (h, s) (g != 0), so every plane through the origin has such a form (h = s is R_d = 0, s = 0 is
   zeta' = 0, 2h + s = 0 is 3 zeta' = 2 R_d). Correct statement: 5h + 4s = 0 has no known meaning (IDEAS U9).

## Graph changes

New facts (group Q2, placed after c6e4bc52 in `layout.toml`; the tool in "External tools"):
- **eaaacfba "Fibre image at invariant crossing jets, every stage L >= 9 (X39)"** (lemma, proved): verdict 2 (exact,
  ACCEPTED); depends on d23b8cb5 (first transfer at every level), python-flint, sympy.
- **7ba570a5 "Line and axis lifts of the frozen obstruction tower (X39)"** (side result, proved): verdicts 1, 3, 4
  (exact, ACCEPTED; level exact because it rests on eaaacfba); depends on eaaacfba, f306189d, python-flint, sympy.
- **97381efd "Finite generation of the frozen obstruction tower, and its failure on h = s (X39)"** (side result,
  proved): verdicts 5, 6 (exact, ACCEPTED); depends on eaaacfba, 7ba570a5.
- **da8923c5 "sympy"** (tool, external, open): the exact evidence above rests on it.

Changed facts (notes only; no status changes):
- **584ee5f0**: pointer to eaaacfba (all stages; U7's factors at every stage).
- **f306189d**: l1-l4 are d_x-lifts of the stage-9 functionals, l5 is one iff (5h+4s)(g-4h+4s) = 0 (7ba570a5 (c)).
- **73f54d5f "(AX)(i)"**: the whole frozen tower is explicit and finitely generated off h = s; no decision route.

The jump of verdict 13 is not a fact (sample families; no bearing on an existing fact); it is ledger entry U11.
`swarm/sw facts check`: passes (0 errors, 0 warnings).

## Knowledge changes

- **K71** (`knowledge/mathematics.md` and its index line) rewritten: the whole tower is explicit at every stage and
  finitely generated off h = s, d_x transfers all but one functional off two planes, and none of this decides (i)
  (frozen lifts omit the affine source and the motion of the image, which jumps at a = 0; a generator count bounds no
  deciding stage); method pointers (symbolic-degree engine, pooled-kernel engine).
- **`knowledge/attempts.md`**, (AX)(i): an X39 line; "Leads": I1 tried, I20 and U9-U11 added.
- **`knowledge/review_log.md`**: a section for this review.

## Ideas and unexplained observations (in `rounds/R9/IDEAS.md`)

States set: I1 (tried by X39: partly), I15 (tried by X39: did not work as posed; the tower closes over mixed operators
off h = s, with no decision), U2 (X39: frozen generation explains no deciding stage; still unexplained), U7 (partly:
the factors hold at every stage, their meaning is unexplained); I3 stays open (X39's side question, not reached).
New: U9 (the transfer plane 5h + 4s = 0), U10 (h = s: degree drop, cusp escape and loss of finite generation),
U11 (the off-crossing limit is the zero-strain quotient), I20 (transport on the actual stage-9 cover).

## Open ends

- No cluster requests; nothing pending.
- Smallest next steps: (1) U11 for general parameters: `moving_triangular.py` at a few more (h, g, s) and at L = 11
  (seconds), or with symbolic parameters; (2) a hand derivation of the factors of CF (U7, the constant 8/3) from the
  symbolic-degree calculus of `allstage_symbolic.py`; (3) I20.
- For the orchestrator: M64's `result.md` (Sec. 1.4, lines 137-138, 411, 479) rests its all-stage statements on X39's
  CF "exact at L = 9..19"; eaaacfba now covers every L >= 9 (ACCEPTED). PRIOR_ART's over-reading (Errors 1) is a
  brief-writing slip (a weak-span count reported as generation); whether it is worth a process lesson is yours to
  decide.
