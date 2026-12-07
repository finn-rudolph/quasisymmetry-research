# M154 table draft: pointers, grades, hypothesis uses, lines (fork of M154, 7 Dec; reading only)

Sources read: graph ids via `swarm/sw facts show`; the reviews X75, X78 (v3, v5, C8, addenda 4 Dec, 4 Dec second), X83 v1,
X84 v1 + REVIEW_3 add. 4, M137 v1-v2, M146 v1-v5, M152 v1, v5, M153 v1, X89 v6; the proof files named in each row.
"delta != 0" below is w_0 != 0, beta = i w_0/4 != 0 in the lanes' charts. Lines are `wc -l` of the markdown (words in
the last section; the X84, X78, X83 files have lines of 500-1500 characters).

## Table

| Entry | Dim | Closed by (file, section; graph id) | Grade (verdict) | delta != 0 used | h_F != 0 used | At h_F = 0 | Lines |
|---|---|---|---|---|---|---|---|
| **F** framework: shift, residue derivation, phi; clauses E, S, G, C, R | shared | M152 `lemma.md` §0-§5; M146 `result.md` §1 (Fact 1, Fact 2) | lemma ACCEPTED (M152 REVIEW v3; checker ACCEPTED, second addendum); Fact 1 inside M146 REVIEW v2 | no | no | same | 241 (lemma); §1 of M146: 50 |
| **T-0** every place over t = 0 of a curve is of type (i), (ii) or (iii) | curve (surface via T-s) | M137 `a_proof.md` (families U, U1, U2, B, B2; l. 28-98); X73 `curvature_ends.md`; [58f63063] | ACCEPTED (M137 REVIEW v1; X73 v7 was outline) | yes: beta = 1 by dilation, beta != 0 in the definition of z | no (both cases in the table) | same table; type (i) becomes x, l -> 0 | 121 (X73: 117) |
| **T-i**, h_F != 0: x, l bounded, X^2 = h_F; bounded spin R in {1,2}; wall R = 2 or R = 4/3, Y = 4 | curve | X75 `alt1.md` l. 1-186 ("Bounded spin", "Spin of order sqrt k"); part of [c398917b] | ACCEPTED (X75 REVIEW v5; referee engine mod 65521, 65519 only) | yes: b = beta/X^3 "free and nonzero" (l. 5; R = 2 uses bZ = 0, l. 23; odd unknowns divided by b, l. 164) | yes: X^2 = h_F != 0 sets X = 1 (l. 3-4) | does not apply; replaced by the next row | 186 |
| **T-i**, h_F = 0: x, l -> 0, decay r in {1/4 (q = 1/2), 1/2, 1} | curve | classification: M137 `b_proof.md` (X75 `alt1_zero.md`); exclusions: X75 `alt1_zero.md` (corner), `alt1_half.md` (r = 1/2: beta^2 = 0), `alt1_rone.md` (r = 1) | ACCEPTED (M137 REVIEW v2; X75 REVIEW v6 (a)-(c)) | yes: beta = 1; r = 1/2 closes by "beta^2 = 0"; corner guard `ib` | n/a | closed | 117 + 82 + 24 + 79 = 302 |
| **T-ii**: x, tau bounded, l^2/k -> -1 (nu(t) = 2, order 0) | curve | X75 `arclength.md` (normal form, Kovalevskaya exponents) + `alt2.md`; again M152 `cert/curve_ii_full.json` | ACCEPTED (X75 REVIEW v2, v3; M152 REVIEW v1, all constants with delta != 0) | yes (beta != 0 in `alt2.md` l. 9, 43; the certificate's only guard) | no | closed | 115 + 63 = 178; certificate 4 identities, 44 pivots |
| **T-iii**: x unbounded (x ~ X k^(1/2), l/x -> -2) | curve | X75 `alt3.md`; part of [c398917b] | ACCEPTED (X75 REVIEW v4; spinning residue: referee mod two primes only) | yes: beta = 1 by dilation (l. 61), beta != 0 in the mixed-cubic identity | no | closed | 100 |
| **T-s** a transversal divisor over t = 0 carries a curve germ of type (i)-(iii) | surface (all dim >= 2) | X75 `orbit_closure.md` l. 191-197; [b400eeac] | ACCEPTED (X75 REVIEW addendum 2026-12-05; all constants) | only through T-0 ... T-iii | no | closed | 7 (369 words) + `arclength.md` minus last paragraph |
| **G-tr** generic prime of the (t,x) projection, pole of Dt/t > pole of Dx | surface | X84 `slope_projection.md` l. 7 ("saturation is then transverse"), then T-s | ACCEPTED (X84 REVIEW v1 step 1; REVIEW_3 add. 4 for the input) | via T-s | no | closed | 1 paragraph |
| **G-loss** Dx carries the loss (pole order lambda > 0, >= that of Dt/t) | surface only | X84 `slope_projection.md` l. 9-58; [0e11e0c0] (i) | ACCEPTED (X84 REVIEW v1 step 1, own engine) | yes: -40 beta - 52 x P (0 < lambda <= 2), -160 beta B/3 (lambda > 2) | no ("uniform in profiles and h_F") | closed | 50 |
| **G-reg a** D-regular, x or l polar; spin order w > 2 | surface only (any residue dim) | X78 `logarithmic_unbounded.md` l. 7-9 (C3 top term -T^-6 x^6/4; t z bounded by level two); [0d12eb98] 5(b) | ACCEPTED (X78 REVIEW add. 4 Dec second, 5(b) and by-products) | beta = 1 by dilation | no | closed | 5 |
| **G-reg b** w = 2 | surface only | same file l. 11-37 | ACCEPTED (same) | yes | no ("at every h") | closed | 27 |
| **G-reg c** 1 < w < 2 | surface only | same file l. 11-31 (P_3 face, rational function of X) | ACCEPTED (same) | yes | only to exclude X = 0 | closed for X != 0, so closed at transcendental X; X = 0 open (X83 `tree.md`) | (in the 27) |
| **G-reg d** w = 1 (wall), varying X | surface only | X83 `wall.md` l. 1-57; [1acb4528] | ACCEPTED (X83 REVIEW v1; every ramification and residue dim) | yes (beta T columns in the transverse minor) | yes: lengths rescaled by sqrt(h_F), H = 1/X^2 transcendental with E H = -2H(H-1) | CLAIM: `swarm/M154/brief/` first test, one engine | 57 |
| **G-reg e** 0 < w < 1 | surface only | X78 `logarithmic_unbounded.md` l. 39-68, with `bounded_speed_divisor.md` (the speed-two Taylor proof, cubic -3 b_d^3) and X75 `regular_position_prime.md` | ACCEPTED (same addendum; one step "stated too briefly", Errors 1) | yes | yes, essentially: S_0 varying forces h = 0; continuation to X_* = +-sqrt h != 0; clause F (Taylor flow, logs) | **open** (X83 `tree.md` row "R, h_F = 0, 0 < w < 1"; first faces CLAIM, X83 REVIEW v5) | 30 + 76 + 138 |
| **G-reg f** bounded spin (c, d bounded), varying X | surface only | X78 `regular_center.md`; [a5f03b8f] | ACCEPTED (X78 REVIEW v3) | yes: beta h = 0 (h != 0), W30 = -32 beta^3 t^3 (h = 0) | no (both cases written) | closed | 40 (+138 input) |
| **G-reg g** constant residue X | not at the generic (t,x) prime (X transcendental there) | bounded c, d: X78 `bounded_speed_divisor.md`, 5(a); wall: `stationary_wall.md`, `wall_exceptional.md`, C8 | ACCEPTED (X78 add. 4 Dec, 4 Dec second) | yes | yes | X = 0 nodes open; do not arise (X84 REVIEW l. 331) | 76; 66 + 40 |
| **A** x algebraic over C(t) | surface only; prime over s = c + d = infinity at generic finite t, **not over t = 0** | X84 `algebraic_centre.md` l. 1-62; [0e11e0c0] (ii), (iii); input X73 `one_slope.md` (f = +-1) | ACCEPTED (X84 REVIEW v1 steps 2, 3; one-slope: X73 REVIEW addendum 2026-12-05) | yes: f = x_t/beta, contradiction b_C = beta C = 0 | no (h_F only inside g, G) | closed | 62 + 56 |
| **P** S over a position curve (dim B = 1) | surface only; pole of a on the generic fibre over K_B, **not over t = 0** | M146 `result.md` §3 (Theorem 1); inputs (K2), (K3) = X88 fibre scheme and velocity boundary [beca9ab9] | ACCEPTED (M146 REVIEW v1; all 14 constants, delta = 0 included) | no | no | closed | 55 |

## Exhaustiveness (what the table rests on)

- Curves: t nonconstant on the complete curve gives a place with nu(t) > 0; M137 (A) covers every such place (x unbounded:
  U; bounded: B). Every place is transversal (M146 Fact 1; M152 Lemma 0(c)).
- Surfaces: t, x independent -> the generic prime over t = 0 of the (t,x) projection, X transcendental; the split
  G-reg / G-tr / G-loss by the pole orders of Dt/t and Dx is exhaustive (X84 `slope_projection.md` l. 7-9). At a D-regular
  prime there, DX = h_F - X^2 != 0 for w < 2 (at w = 2: DX = h_F - X^2 + beta res(tz)), so the shift is exactly 0 and the prime is tangent. x algebraic over C(t) -> A.
- G-reg sub-rows at transcendental X: a (x, l polar; w > 2), b (w = 2), c (1 < w < 2), d (w = 1), e (0 < w < 1), f (w <= 0,
  z = 0 included). Rows a-c, f hold at every h_F; d, e carry all the dependence on h_F.

## Gaps and caveats

1. **A and P are not at nu(t) > 0.** A works at s = infinity over generic finite t, P at a pole of a on the fibre over
   K_B. "One chart at t = 0" covers T and G only. P is not needed for exhaustiveness: X84's referee shows that s
   algebraic over C(t,x) with x algebraic over C(t) gives dim S <= 1 (X84 REVIEW l. 83-86), so every surface is in G or
   A. P only adds: at the open node, c and d are not both algebraic over C(t).
2. **For surfaces, T reduces to type (ii) alone, at generic X** (my reading, not computed). In G-tr x is a unit with
   transcendental residue and l has a pole, so the leaf through a general point is of type (ii) (M137 (A) item 2) with
   X = x(p) generic. `alt2.md` l. 28-31: [t^-5] W12 = -60 v_1, [t^-3] W11 = 8(3 v_1 z_0 + z_1),
   [t^-4] W12 at v_1 = z_1 = 0 equals 12 (h_F - 2X^2). So h_F = 2X^2 at a general point of the divisor: three
   coefficients, profile-free, all h_F, against X transcendental. This needs the type-(ii) normal form on the leaf
   (X75 REVIEW addendum 2026-12-05, step 5: arclength lemma without its last paragraph). Types (i), (iii) and the
   long eliminations of `alt2.md` are then curve-only.
3. **T-s is analytic, outside the lemma.** [b400eeac] uses a holomorphic leaf disc and convergent Puiseux series. M152's
   clause C is for dim S = 1; no clause gives the full recursion at a transversal divisor of a surface. M146 Remark 2.3
   (surfaces) is accepted in outline only (M146 REVIEW v3: ramified extension not written).
4. **Clause F in the surface half.** M152 `lemma.md` §8 lists 5(b), C8 as "E, G, R"; M153 REVIEW (l. 195-198) corrects
   this: 5(b) (`logarithmic_unbounded.md` l. 43) and C8 use the Taylor flow. So G-reg e at h_F != 0 is the one tangent
   entry with logs and analytic continuation; it is the entry a first-order expansion in B would replace.
5. **C8 and 5(a) as statements are not needed at transcendental X** (M153 REVIEW v1, "the C8 pruning", accepted in
   outline; for 5(a): bounded spin with varying X is [a5f03b8f] alone). But the text of `bounded_speed_divisor.md` is
   used inside G-reg e. Pruning C8 saves 106 lines.
6. **Inputs graded only inside reviews:** X75 `regular_position_prime.md` (leading pair, mixed cubic; CLAIM in X75
   REVIEW v9, read line by line in X78 REVIEW add. 4 Dec second, re-derived in X78 v3); the one-slope theorem (evidence
   of [d5aef20e]); `rounds/R17/N_proof_map/proof_map.tex` Sec. 0 item 4.
7. **Second engines mod p only:** T-i h_F != 0 (X75 REVIEW v5), T-iii spinning residue (v4), T-i h_F = 0 r = 1/2 and
   r = 1 (v6 (b), (c)). Proof map Sec. 0 items 2, 3: unit-ideal certificates store no cofactors.
8. **Type (iii) "order 0, nu(t) = 2" is heuristic.** `alt3.md` allows arbitrary Puiseux ramification; M152 has a
   certificate for type (ii) only (types (i), (iii): "not done", M152 `result.md` l. 228-232; `static_M146_6.4_scaling.json`
   gives the first constraints of (iii)).
9. **Graph lags X89.** [866bc8b6] is still "open" and [30ee138c] "Missing" predates X89; X89 REVIEW v1 (N = 0, ACCEPTED,
   every complex profile) and v6 (ACCEPTED composition: an S of (T) is a surface, h_F = 0 included; uses only the
   dominance half of [5d4db2d5]). The note of [a5f03b8f] still calls 5(a) CLAIM.
10. **Shared leading faces (support for one table).** M137 `a_proof.md` l. 93-96 (family B, d = 0): bounded torsion
   (L - 2a_0)^2 (L - a_0) = 0; q = 1/2: (L - 2a_0)(3L - 4a_0) = 0 and (L - 2a_0)(Z^2 - 4) = 0. X78 5(b) / X83: spin-linear
   face (4X - 3L)(2X - L) (ACCEPTED, X78 REVIEW add. 4 Dec second, Summary), wall survivor B = 4, L = 4X/3. Same
   polynomials, with residue derivative 0 on the curve side.
11. **M137 decisions use rational exponents** (valid on curves and on leaves of transversal divisors; real exponents open,
   M137 REVIEW open question 1). No effect on the table.

## Status at h_F = 0

Closed at all constants (with delta != 0 where marked): T-0, T-i (h_F = 0 row), T-ii, T-iii, T-s, G-tr, G-loss, G-reg a, b,
c (X != 0), f, A, P. CLAIM: G-reg d (first test). Open: G-reg e. The X = 0 nodes of X83 `tree.md` (bounded spin,
1 < w < 2, w = 1, 0 < w < 1 at X = 0) stay open but do not arise at the generic (t,x) prime (X84 REVIEW l. 330-331; open
question 2). Reduction of (T) at h_F = 0 to surfaces: X89 REVIEW v6.

## Line counts for the page comparison

Proof map (`proof_map.tex`, "How long is the proof?"; lines of about 120 characters): algebraic orbits (c) 650 lines,
12k words; (T) surfaces 810 lines, 16k words; together about 1450 of 3650 lines (40%). Per node (its node table):
[c398917b] 525 needed for (N), 830 with the h_F = 0 branch; [58f63063] poles 120; [0e11e0c0] 128; [1acb4528] 57;
[0d12eb98] 250 + 160 of X75 inputs; [a5f03b8f] 40; [b400eeac] 7 + `arclength.md`.

`wc` of the files (lines / words):
- curves: `a_proof.md` 121 / 2013; `alt1.md` l. 1-186 / 1290 (whole file 247 / 1813); `arclength.md` 115 / 706;
  `alt2.md` 63 / 806; `alt3.md` 100 / 1466; h_F = 0: `b_proof.md` 117 / 1787, `alt1_zero.md` 82 / 1189,
  `alt1_half.md` 24 / 445, `alt1_rone.md` 79 / 416. Sum: 585 / 6281 at h_F != 0; 887 / 10118 with h_F = 0.
- surfaces: `slope_projection.md` 67 / 986; `algebraic_centre.md` 67 / 1337; `wall.md` 70 / 1125;
  `logarithmic_unbounded.md` 88 / 2426 (l. 1-38: 706 words; l. 39-70: 1129); `bounded_speed_divisor.md` 76 / 2157;
  `stationary_wall.md` 66 / 1839; `wall_exceptional.md` 40 / 906; `regular_center.md` 40 / 646;
  `regular_position_prime.md` 138 / 953; `one_slope.md` 56 / 742; `orbit_closure.md` l. 191-197: 7 / 369.
  Sum: 715 / 13486; without C8 (item 5): 609 / 10741.
- new, not in the proof map's count: M152 `lemma.md` 241 / 2815; M146 `result.md` §1-§3 (l. 30-184) 155 / 1569.
- at about 450 words a page: curves 14 pages (22 with h_F = 0), surfaces 30 pages (24 without C8), lemma 6, M146 3.5.
