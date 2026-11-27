Last updated 2026-11-27 14:00 by the referee of X48 (Claude Opus 5.5)

# Review of X48: the strata I105 and I104 of the g0-edge at 65521

X48 (Astra/Codex, structural lane, 27 Nov 09:05 to 13:12) took X45's two residual strata of the g0-edge of M93's lift
of W11ALL (0ff527cf) at a place above p = 65521: I105 (kappa_6, W2 in m, bounded low jet, h, s units) and I104 (the
single e5_1 pole). Files read: `MISSION.md`, `PRIOR_ART.md`, `result.md`, `theorem.md`, `strata.md`, `rank.md`,
`a1.md`, `k0.md`, `NOTES.md`, `cluster/README.md`, every script behind a decisive log, the cluster logs
`rounds/R11/cluster_out/X48_*` with their `JOBS.md` rows, X45's `theorem.md`, `strata.md` R3 and `REVIEW.md`, facts
00066630, 1adf35ab, 0ff527cf, 319e2825, 029cccaf, 98b7cf3a, K84. Referee files: `review/` (`ref_reruns.txt` lists
every rerun with command, time and hash).

Summary. The mathematics is correct and the coverage of I105 has no gap. I reran every exact check and every local
test on a scratch copy built from X45's rational rows: all caches, all msolve inputs (among them the cluster inputs
of Z2PLANE, Z2LINE, Z2A1SQ/ALG and K0QF) and all answers reproduce byte for byte or with the same answer. Three
independent checks of my own: (1) at random points of F a directly solved order-two slice gives residuals
proportional to the lane's seven Z2PLANE polynomials; (2) at the 16 K0QF centres a Newton solve of the
twice-normalized chart in my own chart, without the lane's projection, polarization or series code, gives Jacobian
rank 6 at all four orbits; (3) the contracted msolve bases used by the A1 and K0 finite-algebra checkers are standard
bases (Singular recomputation). Every non-unit the lane relied on was read from an exact run. I104 is stronger than
the lane states: its plane unit, with only h s kappa_6 inverted, already excludes the zero-amplitude case, so WALLPK
is not needed. Grade: I105 and I104 are proved as implications from finite residue tests that are CLAIM at 65521
(one prime, the lift's prime).

## Verdicts

1. **The residue cover** (`theorem.md`, "I105. The residue cover"). With kappa_6 = W2 = 0 and h s != 0 the residue lies
   on the graph F (e3_3 = 0, e4_4 = h^3 s, U = V = T = P5 = 0; 26 eliminations with unit pivots over
   Z_(p)[h^+-1, s^+-1, e3_1, e5_1, e6_4]) or, for e3_3 != 0, on 4h^2 + 1 = 0 with e3_3 = 1/8 or 3/8, where both
   branches U = 0 and P5 = 0 give the same graph (four-dimensional). Rerun: `i105_exact.py --cover` (graph, every row
   and cut zero on it; caches identical), `i105_cover.py` in all ten cases (exact `-g 2 -l 2` bases with
   h^2 + 4d^2 - 2d + 7/16 and (d - 1/8)(d - 3/8)^2; U r a unit; the other targets vanish identically) and
   `i105_vertical_exact.py 1 P5, 3 P5` (exact graphs over Q[h]/(4h^2 + 1), pivots of p-unit norm). The exact graphs:
   ACCEPTED (exact, computer-assisted). The cover (h, s symbolic, mod 65521): CLAIM at 65521, argument ACCEPTED.

2. **The exact first-order lift on F** (`theorem.md`, "Exact first-order lift on F"). J n = Delta b with b = -S1(F) in
   all 34 rows over Q; Delta = A1 A2 R up to a Laurent unit; A1 and A2 divide every numerator exactly
   (`normalized_direction`), so J n* + R S1 = 0 with (n*, R) p-integral (Gauss's lemma: A1, A2 are primitive at p);
   R divides all 120 nonzero maximal minors of J' with p-integral quotients (`i105_k0_exact.py`). Rerun, identical.
   ACCEPTED (exact, computer-assisted). The divided minors generate the unit ideal with h s inverted at 65521 (rerun
   `rankextra --solve`, UNIT; the lane's log predates the script's last edit, other input hash): CLAIM. So the
   relative rank drops exactly on R = 0, and the augmented rank exactly on K0 (R and the three active n* entries zero).

3. **The order-two valuation argument** (`theorem.md` l. 47-55). At a point of O with g in m \ 0 and residue on F
   where [J | S1] has rank 26: fix the actual base coordinates, solve 26 rows with a unit minor (g or the unit
   component of (n*, R) as parameter), the constant term is the exact graph and the linear term vanishes by the exact
   identity of verdict 2, so a remaining row is tau^2 times a unit when the order-two coefficient is incompatible;
   Hensel uniqueness then forces tau = 0 and g = 0. I re-derived it (also the second-order correction, which is the
   Schur complement of the 26 solved rows); valid at ramified places and with drifting base. It is the pointwise
   Proposition F at k = 2 with (T2f) replaced by the exact graph and the exact first-order identity, a sufficient test
   of 029cccaf's condition. ACCEPTED (proved).

4. **The selected-minor open (Delta a unit): Z2PLANE.** The seven projected numerators N_i (rows 19, 21, 26, 28-31; row
   33's order-two coefficient is zero) with guards h s, A1, R and A2's two quadratic factors mod p: UNIT at 65521
   (job 30709669; Addendum A). The input regenerates byte for byte from the lane's chain (3375bbcf). My independent
   slice (`review/ref_slice_order2.py`, own Jacobian and Taylor coefficients by composition into F_p[t]) gives, at
   six random points of F (three logged), order-two residuals equal to N_i times one common factor per point: the
   plane polynomials are the obstruction. CLAIM at 65521 (one prime), argument ACCEPTED.

5. **The wall A2 = 0, R != 0** (`theorem.md` l. 68): the compatibility four-minors of two normal triples reduced
   modulo A2, the wall row and the h s R guard: UNIT (rerun, input e419fa7b); Singular unit at s = 7. Covers A1 = 0
   on the wall. CLAIM at 65521.

6. **The wall A1 = 0, A2 R != 0** (`a1.md`). The projection argument (a projected point off L = 0 is a genuine
   compatibility point; on L = 0 the alternate triples (0,1,5), (0,5,6) cover the curve) is correct; the sign descent
   to u = h^2, S = s/h, B, C is surjective on u S units; the g16 instance is finite etale of rank 16^2. Rerun:
   inputs 70928b8e and 785d1287 regenerate; `i105_a1_algebra.py` on Z2A1ALG's exact basis: length 317, source normal
   forms 0, support in A2 L = 0, with the 13 alternate minors length 0. The contracted basis is a standard basis
   (recomputed by Singular, `review/ref_sb_a1.txt`), so with the exact leading ideal's length 317 the contracted ideal
   is the input's. Argument ACCEPTED; the finite algebra CLAIM at 65521.

7. **The regular rank divisor** (`rank.md`, first three sections). Every four-minor of [C' | q] through q is
   B_I alpha_j, so off K0 (some alpha_j a unit) B_I = 0 for all I is full compatibility and any subset excluding
   everything suffices; on D != 0 the common factor G of the active tangent entries cuts out K0 and q is divisible by
   G^2. R2D (g16) UNIT; on D = 0 (s rational, 16h^2 + 1 and h^2 + 1 units there) branch 0 UNIT, branch 1's projected
   algebra (dimension 1, B free, section length 6) has all three normalized tangent entries nilpotent, so its support
   lies in K0. All rerun (inputs b6a83b5c, 60edc752, 037ff419). Argument ACCEPTED; the tests CLAIM at 65521.

8. **K0: the common linear row and the binary pencil** (`k0.md`). The linear part of each residual row after a unit
   2 x 2 relative pivot is lambda_i (R z - n*_ell g) with lambda_i = d_I / P, an exact identity with drifting base
   (Cramer and the divided minors); some lambda_i is a unit; subtracting one row kills every other linear part
   exactly; then a projective zero of the reduced quadratic pencil is necessary (g != 0 gives a nonzero direction,
   higher terms have valuation above 2 min v). The tangent-derivative formula for the pencil at alpha = 0 and the
   lambda column (d_c J') v0 / R_c modulo im J' re-derived. The augmented-pivot version at K1 is correct (with g
   solved, z = 0 forces g = 0). ACCEPTED (proved). K1 is four b-lines over 336h^4 + 73h^2 + 7 = 0 with an exact
   chart over Q (rerun `i105_k1_exact.py`): ACCEPTED (exact). The K1 pencil (`i105_k1_pencil.py`), K0Q0 on both D = 0
   charts (inputs 1979aa99, 24a7c578) and the eight exceptional lines (`i105_k0_curve.py --finite`,
   `i105_k0_finite_pencil.py`; (G_1)_c is a unit times (16h^2 + 1)^3, (G_0)_b's other factors are R_a's quadratics):
   rerun, same answers. CLAIM at 65521.

9. **K0 with D a unit: K0QF and the 16 directions** (`rank.md`, last four sections). The infinity direction is a unit
   (rerun, 8d302ed9). The finite direction: the projection argument and the exact division by the omitted relative
   entry are correct; the full compatibility test (all four-minors of [two relative columns, lambda, q(t)] for the
   three pairs) is complete because [J' | lambda] has rank 3 on the chart. Rerun: K0QF's input 7998e394 regenerates;
   the checker on the exact basis gives lifted length 196, source normal forms 0, pivot failure 180, full
   compatibility 16; the contracted basis is a standard basis (`review/ref_sb_K0Q.txt`); 16 points at h^2 = -1, four
   orbits of degree 4, A = 2S - 4S^2. The exact section P(S) = Q(S, t) = 0 over Q[H]/(H^2 + 1) (Singular over Q,
   length 8) lifts each centre with simple roots and S(S + 2) t a unit. The twice-normalized argument is correct: v(g)
   is minimal because the direction's g-component t R_c is a unit; Phi = S(F(x) + gV, g) / g; 26 rows solve 25 V's and
   c (the c-derivative of the common row is lambda (d_b n*)_ell / t, a unit); the other rows vanish identically at
   g = 0 on the solved graph (they are multiples of the common row there), so E = Phi_rest / g is a power series; the
   exact section point has E = 0 at g = 0; a unit 6 x 6 minor of dE makes it the only zero in its residue disc, so
   g = 0. The projection-and-polarization formula for dE is right (the second-order corrections lie in the solved
   block's image). Rerun `i105_k0_cubic.py`: ranks [6, 6, 6, 6]; control [6]. **Independent check**
   (`review/ref_k0_newton.py`): own chart (zeta = V_V, other solved rows), own monomial evaluator, curves through the
   boundary point solved to second order by Newton, dE read from the third-order coefficient: rank J = rank [J | S1]
   = 25, E = 0 at the boundary point, dE rank 6 at all four orbits. Arguments ACCEPTED (proved); the boundary section
   ACCEPTED (exact); the K0QF finite algebra and the rank-6 evaluations CLAIM at 65521 (exact arithmetic at the
   residue points, two engines; they rest on msolve's exact length 98).

10. **The vertical graphs** (`theorem.md`, "Transverse tests on the vertical graphs"). e3_3 = 1/8: h is a normal
    variable, [27 columns | S1] has rank 28 on the whole unit-s graph at both roots (252 minors, UNIT), so g has a unit
    linear residual. e3_3 = 3/8: theta = h - H is the parameter, the exact first-order vector has g-component 0 (all
    27 Cramer numerators divisible by the minor over Q(H), all 34 rows checked), the normal rank is 27 (210 minors)
    and the augmented order-two rank 28 (252 minors), both UNIT, so theta = 0 and g = g(0) = 0. All rerun with the
    lane's input hashes; Singular units at s = 7. Arguments ACCEPTED; the exact graphs and the 3/8 first-order vector
    ACCEPTED (exact); the rank tests CLAIM at 65521.

11. **I105 as a whole** (`result.md`, `strata.md`). Verdicts 1-10 cover the residue set without a gap: F with R != 0
    (Delta a unit, A2 = 0, A1 = 0 with A2 != 0), R = 0 off K0 (D != 0, D = 0 both branches), K0 at relative rank 25
    (D != 0: infinity, finite direction, the 16 centres; D = 0: both charts, the four rank-25 lines), K1, and both
    vertical graphs. The pivot loci of the earlier graph chart ((2h + s)(3h^4 + 9h^2 + 4)) do not occur in the final
    chart. **Proved as an implication** (new fact 00f9e6e1) from the finite tests (new fact d5eeb896), which are
    CLAIM at 65521. W3 is
    identically zero on F (rerun `i105_w3.py`): an observation, not used.

12. **I104, zero amplitude** (`theorem.md` l. 94): with Zbar = res(g e5_1) = 0 the residue is a point of WALLPK's
    system with e5_1 = 0 and P5 = 0, excluded by 1adf35ab (R2). ACCEPTED (proved, from 1adf35ab).

13. **I104, the residue system Sigma** (`theorem.md` "I104"; `i104_sigma.py`, `i104_solve.py`). U/z -> -kappa_6/30,
    T/z and Pi = P5/g integral; c1(0) = u P5(0) over Q by exact division (u = 0 except (9,(0,4,1)) and F4), so
    z c1 = u (g z) Pi + (g z) (c1 - u P5)/g and each row's residue is c0 + Z (c11 - u p1 + u Pi); the fifth row
    divided by z fixes Pi = -900 H_{1,0} / (beta kappa_6). I re-derived each step; it completes X45's R3 (X45 REVIEW
    verdict 9 accepted the slope-by-g step only in outline and the slope identities mod p). ACCEPTED (proved, with
    exact identities). The plane test (EC9 core rows, P5 = 0 solved for e3_1, F1..F4's residue forms, guards h s
    kappa_6 only): UNIT at 65521 (rerun, input 94606785, 18 s); Singular unit on the line (3 + 5t, 7 + 11t); F1
    excludes all 710 points of the EC9 line algebra. CLAIM at 65521. **Since Z is not guarded, the same unit excludes
    Zbar = 0 too**: I104 does not need WALLPK (Errors 1).

14. **What X48 adds to the g0-edge** (`result.md`). With 00066630 and 1adf35ab: at a place above 65521 no point of
    W11ALL has g0 in m, h and s units and an integral M40 low jet, given Z_0 (98b7cf3a) and the one-prime units of
    1adf35ab and d5eeb896; nor one whose only low pole is e5_1 with h s kappa_6 units (given d5eeb896 alone). See
    Open ends for what is left. Correct, with I104 independent of 1adf35ab (Errors 1).

## Errors and overstatements

1. `theorem.md` l. 9, l. 96 and `result.md` l. 5, l. 21 make I104's zero-amplitude case conditional on WALLPK
   (1adf35ab). The plane unit uses only the h s kappa_6 guard and Z enters as the polynomial res(N)/(-768 h^2 s^2); at
   Z = 0 its equations reduce to c0 = 0 (rows with u != 0 are multiplied by the unit beta kappa_6 first). So the unit
   excludes both amplitudes; WALLPK gives a second, independent exclusion of Z = 0. Correct statement: I104 is closed
   at 65521 by the Sigma unit alone (CLAIM).
2. `i105_rankextra.txt` records input fb8462b0; the current `i105_geometry.py rankextra --solve` writes aa1929a1 (the
   log is from 09:17, the script was edited at 09:44). The answer (UNIT) is the same. Minor: logs should be rewritten
   when their script changes.
3. `theorem.md` l. 96 says the I104 plane is solved "with the hs kappa_6 Z guard"; the run that closes it
   (`i104_f1234_plane_run.txt`, `--omit-pole-guard`) has only h s kappa_6 inverted, as the next sentences say.

No mathematical error found. Everything that rests on a mod-p unit or a mod-p finite algebra is CLAIM at 65521; the
graphs, the first-order identities, K1's chart and the boundary section are exact over Q (verdicts 1, 2, 8-10).

## Graph changes

New facts (`swarm/sw facts check` passes):
- d5eeb896 "X48's residue tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma)": finite
  statement, open, evidence CLAIM (verdicts 1, 2, 4-10, 13; Addendum A).
- 00f9e6e1 "The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48)": implication, proved
  (ACCEPTED, verdicts 3, 8, 9, 11, 13), assumes d5eeb896.

Notes added: 00066630 (what is left of the g0-edge now), 1adf35ab (the stratum it does not cover is now 00f9e6e1's;
I104 does not need R2), 0ff527cf (the lift's g0-edge after X48), 319e2825 (the p-adic counterpart now includes
kappa_6 -> 0 at one place).

## Knowledge changes

- K84 (`knowledge/methods.md`): the bullet on the pointwise route rewritten (a positive-dimensional residue family
  closes by an exact graph, an exact first-order identity and an order-two obstruction mod p; at a rank drop by an
  exact common linear row and a binary pencil; at the pencil's zeros by a twice-normalized chart with an exact
  boundary point and a unit Jacobian); Scope and Evidence extended; index line.
- `knowledge/attempts.md`, (AX)(i): new line for X48.
- `knowledge/review_log.md`: section for this review.

## Ideas and unexplained observations

- I104 and I105 (`rounds/R11/IDEAS.md`): tried by X48, worked (CLAIM at 65521); states set.
- New I108 (the lane's next step): carry X45's and X48's strata into M93's lift of W11ALL at 65521, and price what
  is left of the g0-edge (core poles, kappa_6 in m with a pole, the h-corner's exceptional loci, s in m, parameter
  infinity).
- Unexplained (the lane's observation, kept in I108): the 16 genuine order-two directions on K0 sit exactly at
  h^2 = -1 with a = h (2S - 4S^2) and a quartic P(S); no symmetry of S explaining them is known. W3 vanishes
  identically on F.

## Open ends

- The g0-edge of W11ALL's lift at 65521 is not closed: core poles (a pole among e3_1, e3_2, e3_3, e4_2, e4_4),
  kappa_6 in m with an e5_1 pole, the h-corner's exceptional loci (s kappa_6 (24 e3_3 - 1)(32 e3_3 - 1)
  (4 e3_3 s - 3 e3_0) in m), s in m, parameter infinity (h or s with a pole), and the M60-core/M40 chart bookkeeping
  of M93's other corners. Everything established is one prime and rests on Z_0 (98b7cf3a, CLAIM at two primes).
- None of the lane's cluster requests is pending.

## Addendum A (2026-11-27 13:59): cluster-result check of Z2LINE, Z2PLANE, Z2A1SQ, Z2A1ALG, K0QF

- Reading. Z2LINE g16 (30708312) and Z2PLANE g16 (30709669): UNIT with `-l 44` (sound for `[1]`). Z2A1SQ: the
  probabilistic BASIS (30713057) was not used as a non-unit; the exact `-l 2` run (30713663) gave 148 elements,
  weighted length 81152 = 317 x 16^2. Z2A1ALG (30718146, `-g 2 -l 2`): the reduced basis (answer 4298b19a) used by
  the A1 checker. K0QF: probabilistic BASIS (30722742) not used; exact g1 (30723016) and g2 (30723402, answer
  029f751d), 54 elements, weighted length 1568 = 98 x 16. Z2A1 (30711214) ran out of memory and is not used. Every
  non-unit was read from an exact run.
- Inputs. I regenerated from the generators: Z2PLANE 3375bbcf (via ddc96c26), Z2LINE 546acf94 (and 7e2c453a),
  Z2A1SQ/ALG 70928b8e (via 2e5a6f16), K0QF 7998e394 (via d45d624a), all byte-identical; every job checked its input
  hash in its generator step (logs). Code: Z2PLANE was preempted twice and restarted from scratch (last start at
  checkout a6aabc5d); its generator only reweights a hash-checked file and checks the result's hash, so the input
  solved is the submitted one; the other jobs had no restart. msolve master (spr, v3, znver4 builds), as admitted.
- Weights. Guards at zg^16 (Rabinowitsch variables substituted by their 16th powers): a `[1]` is the input's
  (7ec0b7a5); Z2PLANE's jet coordinates squared (x2): a `[1]` pulls back over the algebraic closure. For the two
  non-units the lane contracted the guard exponents; Singular confirms the contractions are standard bases of the
  unweighted ideals containing the inputs (`review/ref_sb_a1.txt`, `ref_sb_K0Q.txt`), so with the exact lengths
  (317, 98) they equal the inputs' ideals.
- Meaning: verdicts 4, 6, 9. Grade: CLAIM at 65521 (one prime, the lift's prime), checked. Facts: d5eeb896.
