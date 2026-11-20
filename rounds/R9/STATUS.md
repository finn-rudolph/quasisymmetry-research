Last updated 2026-11-20 11:54 by the orchestrator (Claude Opus 5.5)

# STATUS (round 9): what is proved, claimed, open

Terse, for agents. Carried forward from round 8 (its record: `rounds/R8/RESULTS.md`). Evidence words and referee
grades as in `rules/COMMON.md`; glossary: `reports/guide.tex`, App. A. "mod p" = unit ideal at 65521 and 32003/32009
unless said otherwise (65519 for M48, M51, M52, M60). No proof here has been read by a human. Verdicts: lanes'
`REVIEW.md` ("M57 REVIEW, verdict 3" or "M57 v3"); rounds 3-7: `swarm/ORCH/referee_round3.md` ("referee_round3
<lane>"). Requests (`M52/IIA10`): `rounds/R*/JOBS.md`, outputs `rounds/R8/cluster_out/`. Format:
`rounds/template/STATUS.md`.

## Goal

`PROBLEM_STATEMENT.md`. Neither a solution nor a nonexistence proof is known.

## Main implications

Proved = refereed ACCEPTED or accepted in outline.

### Theorem 1 (vacuum, stellarator-symmetric, elliptic axis)

- Statement: nested tori, elliptic axis, (AX) -> no QS field (the witness is Killing).
- Status: proved in outline: Lemma F ACCEPTED, Theorem A ACCEPTED as an implication (referee_round3 M27); its input,
  M25's line ODEs, accepted in outline (referee_round3 M25).
- Finite input: (AX) at stage 10: (ii-b), second target of (ii-a) exact; (i), first target of (ii-a) open over Q.
- Source: M27 `theorem.md` Lemma F, Thm A; M26; `rounds/R8/RESULTS.md` Sec. 1.

### Theorem B (vacuum, stellarator-symmetric, degenerate axis)

- Statement: (P_G) + (U) + (S) + (S0) + (R*) -> no QS field.
- Status: ACCEPTED as an implication (referee_round3 M26).
- Finite input: (P_G), (U), (S), (S0), (R*): samples (subsection below).
- Source: M26 `stellarator_vacuum.tex`.

### Theorem A0 (vacuum, stellarator-symmetric, W has a zero on the line at the crossing)

- Statement: simple zero: (AX0) at stage 10 -> as Theorem B there (M34 states stage 9, where (AX0) fails; same
  proof). Order M <= 5 with h(x0) != 0: (AX0_M) -> the same (Theorem A0^(M)).
- Status: proved in outline: A0, A0^(M) ACCEPTED as implications (referee_round3 M34) on M27's footing (M25 in
  outline).
- Finite input: (AX0)(ii) exact, (AX0)(i) mod p; double zero: (AX0_2) exact for every h != 0, so Theorem A0^(2)
  needs no further finite input; M = 3..5: slices. Source: M34, M53, M55, M59 `theorem.md`.

### Theorem A_p (stellarator-symmetric MHS with pressure)

- Statement: C(p) != 0, elliptic axis (definite transverse Hessian of p), (AX_p) -> axisymmetric.
- Status: ACCEPTED as an implication (M35 REVIEW, verdict 6); Lemma F_p ACCEPTED (v5); in outline: the pressure line
  system, M35 Prop. 1 (v2), and M26's pressure section (referee_round3 M26).
- Finite input: (AX_p): mod p at points, planes, lines (subsection below). Source: M35 `theorem.md` Sec. 4-5.

### Theorem G (general vacuum)

- Statement: (AXG'_L) for some L; normalised C^2 witness; closed axis with W not identically 0 -> the axis is a round
  circle and Hess_perp psi is indefinite where W != 0; no closed elliptic axis.
- Status: ACCEPTED as an implication (referee_round3 M32).
- Finite input: (AXG'_L): false for L <= 9 ((AXG'_9)), open for L >= 10.
- Source: M32 `theorem.md` Sec. 3.

### Theorem G* (general vacuum, closed axes)

- Statement: (A*_L) for some L -> conclusion of Theorem G for closed axes. (A*_L) follows from (AXG_L), not from
  (AXG'_L), and contains (AX)(i) at stage L.
- Status: ACCEPTED as an implication (referee_round3 M37; M37 `result.md` l. 22 overstates).
- Finite input: (A*_L): (A*_9) FALSE (referee_round3 M37); (A*_10) open (cf. (AXG_10)).
- Source: M37 `theorem.md` Sec. 4.

### Near-symmetry rigidity (vacuum, MHS)

- Statement: QS fields near regular symmetric points are symmetric; globally: Solov'ev c = 2 (all c > 0 in outline),
  generic tokamak-like equilibria. Source: X15, X18, X25, X26 `theorem.md`.
- Status: ACCEPTED: X15, X18 Theorem 1; X25 global corollary, Solov'ev c = 2; X26 for seeds outside E113 = 0. In
  outline: formal germs (X15), all Solov'ev c > 0 (X25), genericity of the seeds (X26) (referee_round3 X15-X26).

### Theorems Q, K2 (MHS, actual fields)

- Statement: orbits on parallel planes / concentric spheres, or of trigonometric degree <= 2 -> axisymmetric.
- Status: ACCEPTED (referee_round3 M28). Source: M28 `theorem.md`.

## Finite statements

### (AX)(ii-b) (stage 10; all complex (h0, g0), g0 != 0)

- Exact over Q, all of it. Off 16 h0 + g0 = 0, at stage 9: M31 Theorem 1, ACCEPTED (exact, relative to qexp and
  M25) (referee_round3 M31). On the line, h0 != 0: M54 (reduction SLP, two certificates over Q[h0], flint +
  Singular), ACCEPTED (exact, computer-assisted) (M54 REVIEW, verdicts 1-3).
- Exporter qexp: Fact E in outline (referee_round3 M31); e50 agrees on the line at 4 points mod 4 primes (CLAIM;
  M54 v4).
- mod p: all (h0, g0), two primes (CLAIM; referee_round3 M27). Missing: none (M31/LD not needed).

### (AX)(ii-a) (stage 10; (h0, g0), g0 != 0)

#### Second target: nr2 = 0 => ni2 = 0

- Exact over Q, all of it: M57 Theorem 2, ACCEPTED (exact, computer-assisted) (M57 REVIEW, verdict 4): three
  chart-B certificates over Z[h0, g0] and Lemma C (v1, v3); h0 = 0 by X37's certificate (ACCEPTED, X37 v2);
  16 h0 + g0 = 0 by the stage-5 row. Subsumes M53's g0 = 6 (M53 v2).
- Also exact: off an irreducible curve D'_1 = 0 of degree 161, one certificate (M57 Theorem 1; v2); g0 = -8 h0 != 0:
  nr2 = nr3 = 0 => ni2 = 0 at stage 9 (ACCEPTED as a conditional, X37 v3).
- Independent engine (M40): chart nr2 = 0, ni2 != 0 is non-empty at stage 9 on 6 lines (points of a curve E_q) and
  empty at stage 10 on all 8 lines tested, two primes (CLAIM; M40 v6 and its Errors 1). Missing: none.

#### First target: no jet with nr2 != 0

| Piece | Evidence | Grade |
|---|---|---|
| h0 g0 (8h0 + g0) != 0 | chart B `[1]` at 65521, 65519 (M52/IIA10) | unrefereed; job log |
| line h0 = 1 | holds: chart AN `[1]` at 65521, 65519, with chart B (M52/IIA10) | unrefereed; job log |
| h0 = 0 | over the closure: stage-9 eliminant appended, `[1]` at 65521, 32003 (M41/CEN3) | unrefereed; job log |
| 8h0 + g0 = 0 | `[1]` at 65521, 32009; M27's engine, guard h0 only (M27/AXP2b) | unrefereed; job log |
| F_p^2, g0 != 0 | census, every point: nr2, ni2 in the radical; 25 primes 37-157 | CLAIM (M41 v2) |
| h0 = 0, 16h0 + g0 = 0, g0 = h0, g0 = 3h0 | the same census; 32 primes 211-397 | CLAIM (M41 v3) |
| slices | 79 rational (65521, char 0; M31); 21 (M27) | CLAIM (referee_round3 M31, M27) |
| point (0, 6) | mod p (X37) | no verdict (X37 REVIEW lists it) |

- h0 = 0: the two engines of CEN3 share the eliminant. Stage 9 fails at finitely many g0 (hits at 8 of 15 primes),
  all unit at stage 10 (K7; M41 v5). Details: `swarm/M52/result.md`, `rounds/R8/RESULTS.md` Sec. 1,
  `rounds/R8/cluster_out/{M52_IIA10,M41_CEN3}/`.
- The pieces' second primes differ: plane 65519, h0 = 0 32003, 8h0 + g0 = 0 32009.
- Missing: plane chart AN at 65521 and 65519 (M52/IIA10); referees of M52, CEN3, AXP2b; over Q. No answer:
  X37/AX11R (stage 11, plane; X37 REVIEW addendum), AXP2h (h0 = 0).

### (AX)(i) (stage 10; no jet with s0 != 0; (h0, g0, s0))

- Exact over Q at one point (1, -2, 3/2): X29's model (ACCEPTED, referee_round3 X29) and M31's model (M43 Prop. 1;
  ACCEPTED (exact), M43 v1).
- Generic validity: (i) holds for all complex (h0, g0, s0) off a proper Zariski-closed Z in A^3 defined over Q
  (Z contains h0 g0 s0 = 0; not explicit); computer-assisted, relative to qexp and CORE10. ACCEPTED, given (c) (M49
  REVIEW, verdict 4); M50's referee drops "given (c)": (c) on two engines (M50 v3, v5).
- Chain, each ACCEPTED: M42 Lemma 1, M43 Lemma 2 (conditionals, (a) exact); M46 Lemma E, Theorems 1, 2; OCERT for (O)
  at O* (exact, two verifiers); L(O*(p0)) = 17 (M42 v1; M43 v2; M46 v2, v7, v9; M49 v1-2).
- (c), monomial pivots: exact for CORE10 (qexp + M43's elimination) and for M50's independent exporter e50 with its
  own Singular elimination (M50 v3). Raw systems and cores agree at sample points mod 4 primes (CLAIM; M50 v2, v5),
  so OCERT's input (CORE10) equals M50's core only as CLAIM. Shared: M25 Lemmas 1, 3; python-flint.

| mod p (stage 10): all points (h0 g0 s0 != 0 unless said) of | Evidence | Grade |
|---|---|---|
| (1, -2, t) | CORE10, M50's core `[1]` at 65521, 65519; controls | CLAIM (M51 v1) |
| (t,-7,2), (3,t,2), (3,-7,t), (3+5t,-7+2t,2+11t) | weighted; CORE10 at both primes; stage 11 | CLAIM (M60 v1-3, v5) |
| F_p^3 with g0 s0 != 0, primes 31-73 | census; h0 = 0, s0 = -2h0 included | CLAIM (M41 v4) |
| 34 slices | M25, M27 | CLAIM (referee_round3 M27) |

- Second cores: M60's and M50's on (t,-7,2) (both primes); on the generic line M60's (both) and M50's (65519). No K64
  control at the decided weights (out of reach) (M60 v2, v5).

- Missing: (i) for all parameters, which Theorem 1 needs (Z explicit); over Q. No plane is decided in 3 GB in any
  formulation (direct F4, charts, rescaling, weighted, stages 11-12; M51 v3, v8; M60 v4, v7 and STATUS changes); no
  cluster job (K18); M25/AX, M27/AXP1: no answer in 24 h.
- Guard locus h0 = 0 open (AXh0; M51's h0 = 0 core: degree-12 wall at 3 GB). s0 = -2h0, g0 = 8h0, 16h0 + g0 = 0
  are not guards of CORE10 and need no run once it is decided (AXm2h: no answer in 22 h in M25's form).

### (AX0)(ii) (simple zero; stage 10; every complex h)

- Exact over Q: ACCEPTED (exact, computer-assisted) (M55 REVIEW, verdict 6 with its addendum M55-REFCHECK): exact
  reduction over Q[h], four one-parameter certificates for h != 0, five point certificates for h = 0 (v1-5).
  System: X29's exporter with M34's driver.
- mod p: h symbolic, two primes (CLAIM; referee_round3 M34, addendum 3); stage 9 is NOT enough (1554 exceptional h;
  addendum 2). Second engine (M35 variables) agrees on two slices (CLAIM; M55 v7). Missing: none.

### (AX0)(i) (simple zero; stage 10; (h, s, g_1))

- Exact over Q: the slice (1, 1, 3) at stage 9 (ACCEPTED, relative to X29's exporter; referee_round3 M34).
- mod p: M48's core (g_1 a parameter, 17 equations in 3 unknowns, monomial pivots; ACCEPTED as a construction mod p,
  M48 REVIEW, verdict 1):

| Piece | Evidence | Grade |
|---|---|---|
| lines s = 1, s = 2, h = 1; guard locus h = 0 | 65521, 65519 | CLAIM (M48 v4-6) |
| all (h, s, g_1), chart Q = 0 | 65521 | CLAIM (M48 v9) |
| all (h, s, g_1), chart Q = 0 | 65519 (M48/C10SYM) | unrefereed; job log |
| census p = 101-113 (27,924 points) | no (h, s) in (F_p^*)^2 with a stage-10 jet | CLAIM (M48 v8) |

- Stage 9 is NOT enough (exceptional curve in (h, s), census; CLAIM, M48 v8 and Errors 2).
- Missing: chart Q != 0 at 65521, then 65519 (M48/C10SYM); over Q.

### (AX0_2) (double zero; stage 10; every complex h != 0)

- Exact over Q, both parts, for X29's exporter with M34's driver (export = M34's script mod 65521, 32003):
  (i) no jet with s != 0, all h s != 0: M59 Theorem 2, ACCEPTED (exact, computer-assisted) (M59 REVIEW, verdict 6;
  certificates over Z[h, s], a curve C7 closed by line certificates, Lemma C: v1-5); (ii) at s = 0 the eleven
  targets vanish: M53 Theorem 2, ACCEPTED (exact, computer-assisted) (M53 REVIEW, verdict 3).
- Second engine (M35 variables) agrees mod 65521 on one slice for (ii), four for (i) (CLAIM; M53 v3, M59 v1). (i) mod p
  (AX0M2i; CLAIM, referee_round3 cluster addendum to M34, 17 Nov 13:25): superseded. Missing: h = 0 (outside Theorem
  A0^(2)); a second symbolic engine.

### (AX0_M), M = 3..5

- Slices only (M34; CLAIM; referee_round3 M34 grades M = 3). Missing: parameters.

### (AX_p) (pressure; h0, g0, p0, l0, s0; M47: h^ = h0 + (p0 + l0)/2, c0 = p0 + l0)

- Exact: none. Engine: Cartesian residuals through level 10 (M35 REVIEW; M47 v1). Stage 9 is not enough (M35 v7,
  M47 v7).
- Stage 11, CLAIM (M35 REVIEW, verdict 7 and addendum; M47 v9; JOBS M35/S1): (i) on 5 slices, both primes (incl.
  h^ = 0, 16 h^ + g0 = 0), and one point on 16 h^ + g0 + 8 s0 = 0 (65521); (ii-a) on 3 slices, both primes
  (slice h^ = 0: no answer in 6 h).
- Stage 10 ("(ii-b)" = s1, nr3, ni3; "chart B" = second target of (ii-a); `rounds/R8/RESULTS.md` Sec. 2.2; G4's
  interpolated export passed its CHECK at both primes):

| Statement | Where | Grade |
|---|---|---|
| (ii-b), chart B | whole (c0, p0)-plane at (h^, g0) = (13/12, 6) | CLAIM, two primes (M47 v4) |
| (ii-b), chart B | six more (c0, p0)-planes at g0 = 6, h^ = 0, -3/8, -3/16, 2, 15/2, -3/2 | CLAIM, 65521 (M47 v5) |
| chart B | whole h^-line (g0, c0, p0) = (6, 1/6, 1/2) | CLAIM, 65521 (M47 v8) |
| chart B | lines h^ = t g0 (t = 5/4, 1/3, -1/4, 1) at (c0, p0) = (1/6, 1/2) | CLAIM, 65521 (M47 v6) |
| (ii-b) | (h^, g0)-plane at (c0, p0) = (1/6, 1/2) off h^ g0 (16 h^ + g0) and two pivot curves | CLAIM, 65521 (M47 v6) |
| (ii-b) s1, chart ni3 (trivial) | all four parameters, off g0 (16 h^ + g0) | unrefereed; job log, two primes (M47/G4) |
| (ii-b), chart B; (ii-b) | h^ = 0; 32 h^ + g0 = 0 off three untested guards | unrefereed; job log, two primes (M47/G4G) |

- No answer: four parameters, chart nr3 and chart B (M47/G4); s1 and chart B on 16 h^ + g0 = 0, chart B on
  32 h^ + g0 = 0 (M47/G4G); chart B on the (h^, g0)-plane (M47/PB); (i) on lines at stage 11 (M47/I11s, I11c).
- Missing: all four parameters (the h^ direction is the wall, K61); first target of (ii-a) (after M52/IIA10); over Q.

### (P_G), (U), (S), (S0), (R*) (inputs of Theorem B)

- Exact over Q: (S) one second jet for all values of its parameter (ACCEPTED, exact; referee_round3, cluster addendum
  to M22 / X34); (S0) 20 slices; (R*) 40 second jets. mod p: slices (guide Table 5; no verdict on the table; (S0)
  slices read in referee_round3 M26).
- Missing: free parameters; superseded by (AX0) where W has a zero of order <= 5 on the line.

### (AXG'_9)

- FALSE: real stage-9 axis-type jets with strain, W != 0, also with elliptic second jet (exact: arb certificate;
  ACCEPTED, referee_round3 M36). So (AXG'_L) is false for L <= 9.

### (AXG_10)

- Exact: none. mod p: M32 G9c, G9d (fixed rational second jets) `[1]` at stage 9, at 32003 only (unrefereed;
  job log); they miss M36's 3-fold Y'.
- Missing: 2-parameter slices meeting Y' (M37): TS10e (both primes), TS9e no answer in 22 h at 149-261 GB (plain
  msolve); TS10h, BS10 (same size class) no result; no lane on this branch. If revisited: M60's weighted F4, locally
  first.

## Side results

### (W) on closed-line surfaces (side question of the user, 18 Nov; not the Boozer form)

- Corner of L2's closed-line (W) branch: straight-axis axisymmetric MHS base (B_phi = 0, closed lines, B0
  non-constant with a critical point on the axis segment): no first-order deformation into MHS + (W) with closed
  lines (flux label psi at eps = 0) of bending type (m = 1, A0 != 0) through order r^5. ACCEPTED (computer-assisted,
  exact over Q) (M44 REVIEW, R4; normal form R3).
- At an inflection point of B0^(-1/2) (g'' not identically 0): CLAIM, three primes (M44 REVIEW, R4b).
- Open: g'g'' != 0 throughout (10 slices mod p, CLAIM; R5); constant B0; B_phi != 0; A0 = 0 or m >= 2; finite c_a
  (M7's planar S4 undecided in float64, not a floor; R1). Source: M44 `theorem.md`, `result.md` Sec. 2.

### One-torus test, linear (M28 G7; axisymmetric flux tori)

- At a torus with R > 0, grad psi != 0, mode k != 0, the linearised one-torus system is a regular 5-dim ODE along the
  poloidal circuit, kernel = ker(M_k - 1); up-down symmetry puts kernels in codimension one. Lemmas 1-4 ACCEPTED
  (M45 REVIEW, verdicts 1-3, 8).
- Solov'ev c = 2, 2 <= k <= 9: injective on generic tori, so no mode-k V(B) element on any shell, no axis needed
  (accepted in outline, numerical input; M45 v12).
- Exceptional tori with a non-Killing kernel: k = 2, s* = 0.04697407367... (numerical to 1e-31, three engines; v6);
  25 more (CLAIM, float64; v7); none extends to second order (CLAIM, float64; v8; Conjecture R2). Not a route to Q5
  (K48). Source: M45 `theorem.md`, `result.md`.

### Early constructions (rounds 1-3)

- Exact non-symmetric toroidal equilibria exist (Landreman; Issan et al.; López vacuum field); none tested is QS.
  Exact QS, not answers: a helical (symmetric) equilibrium, a sheared theta-pinch (isodynamic, open lines).
  `reports/quasisymmetry.tex`, `knowledge/` K13.

## Open questions (guide Sec. 7 numbering)

### Q2. Proof of (AX)

- State: the (AX) subsections. Mechanism (M40 Theorem 2; ACCEPTED, M40 REVIEW, verdict 2): at the crossing the odd
  second-jet velocity (q + 4hs, -q + (g - 4h)s), q = 2 nr2, lies in Pi(y) (defined in M40 `theorem.md` Sec. 0) at
  stage 10; this gives (i) and the nr2-half of (ii-a) where invariant stage-9 jets are transversally rigid (Theorem 3,
  v3).
- The stage-9 statement (R) holds on 20 slices but fails at exceptional parameters (E_q for (ii-a), two primes;
  (1, 3, 39) mod 53 for (i)), where stage 10 still holds (K7) (CLAIM; M40 v5, v6, v8): no all-parameter route.
- Over R transversal rigidity fails: det S = 0 at two real invariant stage-9 jets over (h, g) = (1, 6) (Krawczyk;
  ACCEPTED, M56 REVIEW, verdict 1); no sign statement for det S gives (i) (v4). There v is not in Pi (accepted in
  outline, v2), so stage 10 excludes them. Open over R: (R_A) (E_T(R); no proof route known).
- The h0 = s0 escape of the stage-9 core goes to the cusp z5 (M46 Prop. 5; ACCEPTED, M46 v10); stage 10 has no
  escaping branch at that order.
- E_10 of (i), (ii-a): no F_p-point at any tested prime (M41, CLAIM). Heuristic (M41 v7): no component defined over
  Q; one generic Galois orbit missed with probability ~4e-6 ((ii-a)), ~0.4 % ((i)); orbits with a rarely-fixing
  Galois action not excluded.

### Q3. Crossing with W = 0

- Done as Theorem A0 for zeros of order <= 5 with h(x0) != 0 (in outline). Open finite input: (AX0)(i) (mod p
  without chart Q != 0; not exact); (AX0_M), M = 3..5 (slices only). Open: order >= 6, h(x0) = 0 with M >= 2,
  g == 0 on the line.

### Q4. Pressure

- Reduced to (AX_p) (Theorem A_p). (AX_p): mod p at points and on planes and lines; for all four parameters only
  s1 = 0 (unrefereed). Not covered: W = 0 crossings, C(p_axis) = 0.

### Q5. General case far from symmetry

- Is there a real stage-10 jet with strain at a point of U? Open. Numerical only (referee_round3, cluster addendum to
  M38): M38 + MS10a (142k runs), MS10u (umbilic starts, 121k), MS10w (weaker walls, 110k): no zero; MS10a covers
  about 40 % of the basin mass; planted isolated zeros with small basins (5 of 20) were never hit, so isolated zeros
  are not excluded; MS10w's lowest values are unconverged near W0 = 0.

### Q6-Q9

- Q6 exceptional symmetric data (X22, X23, X26); Q7 finite trigonometric degree >= 3 (M28); Q8 near-axis closed
  non-planar curves at third order (M23, X28, X30, X31); Q9 cases outside every theorem (degenerate axis with
  u.B = 0, class (c) away from certified seeds, non-analytic fields, shells without axis).
