# X87 review

Referee: Claude Opus 5.5, 5 Dec 11:12-11:45, cores 8-11, 4 GB. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`,
`NOTES.md`, `level6.md`, `exporter.md`, `zeros.md`, `poles.md`, the scripts `boozer.py`, `matrix.py`,
`rank_check.py`, `controls.py`, `export_rows.py` (in full) and `zero_table.py`, `zero_face.py`, `euler_rows.py`
(in part); the inputs `swarm/X85/REVIEW.md`, `swarm/M23/engine.py`, `engine_p.py`, `engine_g0.py`,
`engine_g0_5.py`; graph facts [1c5c866f], [58f63063], [c398917b].

**Independent derivation.** X87's exporter extends the X85 referee's E1-E5 recurrence. For the second engine I used
M23's engine lineage, a separate derivation of the same hierarchy: `engine.py` and `engine_p.py` unchanged, plus the
level-6 sources that `engine_g0.py` and `engine_g0_5.py` add on the G0 class (beta3, beta4, bS3, bS4, IS5, IS6, B5).
Here I applied them on general charts. M23's general P,T-jet engine does not fit 4 GB at level 6 (killed,
`review/m23_variation_seed0.txt`). So I ran it in two other forms:
- on exact random Taylor germs: P(s), T(s) random rational polynomials, kappa the Taylor solution of M23's own (K)
  equation, truncated at s^30 and at s^38, with agreement checked (`review/m23_series_variation.py`);
- on exact differential Laurent charts (`review/m23_laurent_compare.py`).

The same engine also recomputed the leading faces at curvature zeros and poles (`review/m23_zero_face.py`,
`review/m23_order_spot.py`). All of the lane's key transcripts reproduce byte for byte. Times are in
`review/timings.txt`; every run takes 94 s or less.

## Verdicts

**1. The level-6 new-constant matrix** (`level6.md`, "Matrix"; result 1).

Setting: X28's particular beta branch (I0 = 0), B0 = eta = 1, arclength s, kappa nu != 0, no symmetry, real or
complex. The level-6 rows C52, C53, C54, Q5 are affine in the upper constants g50..g05 (B5), j4 and I6. The q^2
coefficient pp4 of p_psi does not enter them. Put x = -sigma, h = kappa^-2, y = x^2 + h^2, a dot for D_s/nu,
L = 4x^2 - y - 2x', B = xy - y'/2, j = j4/nu, i = I6/nu. With the coordinates a..f, i of `level6.md`, the parts
linear in the upper constants are:
- (h/nu) dC52 = a + 3xb + yc - 2hi;
- (3h/nu) dC53 = 3b + 4xc + 5yd;
- (6h/nu) dC54 = c + 5xd + ye - 6hi;
- -(3h/2nu^2) dQ5 = La + 3Bb + f + 6hi.

These hold identically modulo the Riccati equation only. The pointwise rank is 4: the (a, b, c, f) minor is 3.
**ACCEPTED** (exact).

Evidence:
- The lane's exact symbolic variation reproduces (`rank_check.py`, transcript identical to `rank.txt`).
- Second engine: with M23's engine on 13 random exact germs (random nu, random lower constants, random jets), the
  upper-constant parts of all four rows equal X87's formulas at s^0..s^3. That is 52 germ points per row
  (`review/m23_series_variation.txt`). This is a probabilistic identity test, not a symbolic proof. It is sensitive: a
  formula perturbed by h h' j fails at once.
- The full rows also agree exactly, offsets included, with all 25 profile constants symbolic. This holds on two
  varying-curvature charts that are not classes (verdict 2).
- The 4x4 minor is 3 (by hand).
- pp4: it is isotropic in E5 (pp4 q^2 S0), so it reaches only the degree-4 mean, G6. G6 first enters [GS]_6, which
  is level 7. M23's engine omits pp4 altogether and gives the same rows.

Missing: nothing.

**2. The exporter and its validation** (`exporter.md`; result 2). **ACCEPTED** (exact).

Statement: `boozer.py` solves E1-E5 directly on any differential ring carrying kappa, 1/kappa, sigma, tau, nu, 1/nu
that satisfies the Riccati identity: polynomial rings, Laurent rings, and finite extensions with a normal form. It
outputs Q2, C32, Q3, C42, C43, Q4, C52, C53, C54, Q5.

Reruns, all identical to the lane's transcripts:
- `controls.py g0` (94 s):
  - all 82 upper Laurent coefficients on M23's class agree with X31's saved rows `swarm/X31/runs/fifth_model.json`
    (27 nonzero);
  - the lower rows reduce to F4 and D4 times explicit factors;
  - X31's seven generators match, and Singular's lift gives the product 1.
- `controls.py double` (3 s): the lower rows reduce to X31's three point equations. The four profile-free coefficients
  match, and C54[k^4] lies in [8.509375280072112197767e-5 +/- 6.39e-27].
- `controls.py helix`: all ten rows vanish.

My addition is an independent full-row comparison with M23's engine lineage. All ten rows are identical as exact
polynomials, with every profile constant symbolic:
- on X87's Laurent chart (k = t, t' = t, nu = 1, sigma = 0), 11 s;
- on a second chart with k = t, t' = t + 2, sigma = t + 3/t, nu = 3/2, 75 s. Here P and sigma are nonconstant and
  nu != 1. Each level-6 row has 3300-5400 terms (`review/m23_skew_compare.txt`).

The two exporters therefore agree off the classes, offsets included. All X31 files that `controls.py` reads are in git.
Missing: nothing.

**3. Orbit ranks** (`level6.md`, table and "Here is the kernel calculation"). **ACCEPTED**.
- Fixed orbits: rank 4, and every fixed lower orbit has a level-6 completion with a 3-dimensional family of upper
  constants. By X85's (CC_p), this covers all constant-curvature germs of levels <= 5.
- Varying curvature: rank 7, except complex orbits on which one slope -sigma + i/kappa^2 or -sigma - i/kappa^2 is
  constant. There the rank is 6, with the kernel e(lambda^4, -2lambda^3/3, lambda^2, -2lambda/5, 1, -lambda^6, 0).
  This includes lambda = 0.
- Real varying-curvature orbits always have rank 7.

I checked every case by hand:
- 1, x, y independent;
- x constant;
- y = p + tx with 4p + t^2 != 0: the eliminant -5(4p + t^2)d/4;
- 4p + t^2 = 0: h = +-i(x - lambda), and the kernel, including the cancellation La + 3Bb = lambda^6 e.

The case split is exhaustive. The calculation uses only Riccati, so it holds on any lower orbit.
Missing: nothing. The rank-6 line is conditional: no varying-curvature lower orbit with a constant complex slope is
known.

**4. Rational recovery** (`level6.md`, "Rational recovery"). On a regular rational chart of the level-<=5 flow,
level 6 holds on a full-rank subarc iff r = 7, 6 or 4 Cramer quotients Phi_l are constant. They are built from the
rows and at most three derivatives. The explicit generic pivots (R2, DR2, D^2R2 for b, c, d; R1, DR1 for a, i; R3
for e; R4 for f) have the guards Dh != 0, W = x'y'' - y'x'' != 0 and y != 0. **ACCEPTED**.
- This is the D-stable row-space argument already accepted for X85.
- The explicit pivots are correct, by hand: the (c, d) determinant is 20W.
- The stationary-slope 6x6 determinant is -120J (`rank_check.py`).

**5. Zeros of the curvature on algebraic orbits** (`zeros.md`; result 3). Statement: on an algebraic lower orbit with
nonconstant kappa, at every zero of kappa on the compact normalization, levels <= 4 force the limits
A = lim -kappa^2 sigma and B = lim kappa kappa'/nu to be finite, with (A^2 + 1)((A + 2B)^2 + 1) = 0. The leading
faces of all ten rows through level 6 have this same zero set. **Accepted in outline** (exact).

Evidence:
- The lane's certificates rerun identically from a fresh `scratch/` on a copy, with all support sha256 hashes equal
  (`zero_table.py --build`, `zero_face.py`).
- With M23's engine, symbolically, I recomputed the decisive bounded face a = b = -2:
  - all 18 profile constants through level 5 (j4 included) and the subleading germ coefficients x0, x1, l0, l1 are
    symbolic;
  - the orders are -8 (Q2), -10 (C32), -14 (Q3);
  - the faces are free of every profile constant and of x0, x1, l0, l1;
  - the Q2 face is exactly nu^4 H (64B^2 + 24AB + A^2 + 1)/6;
  - the C32 cofactor is the lane's quartic;
  - the cofactors' basis contains (A^2 + 1)^3, so H = 0 (`review/m23_zero_face.txt`).
- The first table (exponent pairs (a, b)) agrees with M23's engine at integer exponents (`review/m23_order_spot.txt`):
  - b < a < -2 gives (2/3)a^2(a + b + 2)(2a + 3b + 2) X^2 Y^4 nu^4;
  - a < -2 < b gives X^6 nu^4/6;
  - a > -2 > b gives (8/3) b(3b - 2) Y^4 nu^4, with the extra factor X^2 + 1 at a = -2;
  - at a = b = -3 and -4, the gcd is T^2(T - a)^2 (T = X/Y). The cofactor resultant is 1152 Y^4 nu^2 times
    (a+1)^3(5a+2)^2(9a+8)(31a+26)^2, which is X87's resultant up to a constant scale.

Missing for ACCEPTED: an independent recomputation of the reduced-chart steps:
- the case a = b < -2 after X = aY: the spin order, the q-order faces, and the determinants 56a^3(a+1)^2(3a+2) and
  Ja^4(a+1)^2(a+2)(185a^3 + 378a^2 + 216a + 32)/2;
- the faster-logarithmic-speed chain at a = -2, b < -2.

**6. Poles of the curvature** (`poles.md`; result 4). The bounds x, l, z = O(kappa^2) at every pole, and the
three-type table:
- bounded tilt and speed: x -> +-i, z = O(kappa), plus a residue relation;
- bounded tilt, unbounded speed: kappa'^2/kappa^4 -> -1/4, bounded spin;
- unbounded tilt: x ~ X kappa^a, l ~ Y kappa^a, X = aY, 0 < a <= 2, with sub-cases.

**CLAIM** (exact, internally checked).
- `pole_table.py --build` reruns identically, hashes included.
- The first faces agree with M23's engine at a = b = 1 and 3, (a, b) = (3, 2), (2, 3) and (1, 2).
- The control residues agree with the bounded-tilt row: b02 - b20 = 1/2 - omega/nu.

Missing:
- independent recomputation of the reduced and converted rows (W_p, H, C_r, C_i) and of the a > 2 determinant;
- the a = 1 and 1 < a < 2 sectors.

The lane says itself that the table is partial.

**7. Finite place windows for the controls** (`exporter.md`, "Algebraic controls at individual places").
Statement:
- on M23's class and on X31's nu = 2 omega family, a row f = p(k) + w q(k) with exponents >= L at the zero places and
  <= H at the poles vanishes identically if its coefficients vanish from L through 2H - L at one zero, or from 2L - H
  through H at one pole;
- the windows are (-16..32 and -40..8) for M23 and (-20..32 and -46..6) for X31;
- hence each place of each control fails level 6 within a finite window, for every choice of upper constants.

**ACCEPTED**. The norm argument is correct, since the places over 0 and infinity are unramified for A > 1, omega != 0.
The bounds L and H are recomputed in the rerun. The "every choice" part rests on X31's Bezout identity and on the
profile-free C54[k^4].

**8. Helical positive control** (result 2). **ACCEPTED** (rerun identical).

## Errors and overstatements

No mathematical error found. Minor points:
- `result.md` item 2: "The exclusion therefore applies for every A > 1, real nu != 0, and real I2." This is X31's
  Theorem F (the graph fact [1c5c866f] states it for nu != 0 and every I2). X87 reproduced the Bezout product and the
  input rows; it did not re-derive the saturation. That is fine as stated, but it is a check of X31's certificate,
  not a new proof.
- `poles.md`, opening, and `result.md` item 4: "For both control families a norm bound gives a finite local
  obstruction at each zero and each pole". This is correct, but the obstruction needs the global fact that some row
  is nonzero (X31). The norm bound only localizes that fact. It is not a local proof of the failure.
- `level6.md` does not say that the stationary-slope locus is X85's rank-5 locus. X85's slopes u +- i nu h, with
  u = -nu sigma and h = kappa^-2, equal nu(-sigma +- i/kappa^2). So one question governs both levels (Open
  question 2).
- `result.md` "Interpretation": the zero table is not needed for an X75-style argument. In vacuum [c398917b], "zeros
  of k need no analysis": a nonconstant k has a pole on the compact curve. The zero result is correct but off the
  critical path (What it answers).

## Relation to the graph

X85's proposed facts (CC_p) and the level-5 structure are not merged yet (round 16). I cite `swarm/X85/REVIEW.md`.

**Level-6 matrix, ranks and recovery: new.** It is the level-6 pressure analogue of [d5aef20e] and continues X85's
level-5 fact. Proposed fact:
- Title: "Level 6 with pressure: the new-constant matrix, orbit rank 7 on real moving orbits, and level 6 as constancy
  of rational functions (X87)". Group it with the pressure near-axis facts, after X85's level-5 fact. Kind theorem;
  status proved.
- Statement: In X28's hierarchy with pressure and current (Theorem B, phi-independent particular beta branch, I0 = 0),
  with B0 = eta = 1, arclength s and kappa nu != 0, without symmetry, over R or C:
  - The level-6 rows C52, C53, C54, Q5 (X28 order 5) are affine in the level-6 constants: B5 = sum g_{5-j,j}
    u^{5-j} v^j, j4 and I6.
  - The q^2 coefficient of p_psi does not enter. It reaches only the E5 mean, G6 = ... - I2 j4/3 - nu I6 - pp4/6.
  - The direction B5 -> B5 + t v q^2 (the degree-5 flux-angle gauge) is invisible.
  - Put x = -sigma, h = kappa^-2, y = x^2 + h^2, dot = D_s/nu, L = 4x^2 - y - 2x', B = xy - y'/2, j = j4/nu,
    i = I6/nu.
  - With a = 10g50 - 2g32 + j, b = 2g41 - g23, c = 2g32 - 2g14 + j, d = g23 - 2g05, e = 6g14 + 5j, f = 30g50 - 5j and
    i, the new-constant parts are:
    - (h/nu) dC52 = a + 3xb + yc - 2hi;
    - (3h/nu) dC53 = 3b + 4xc + 5yd;
    - (6h/nu) dC54 = c + 5xd + ye - 6hi;
    - -(3h/2nu^2) dQ5 = La + 3Bb + f + 6hi.

    These are identities modulo Riccati.
  - The pointwise rank is 4.
  - The rank over the constants along a level-<=5 orbit:
    - 4 on fixed orbits (every fixed orbit completes to level 6). By (CC_p) this covers all constant-curvature germs.
    - 7 on every orbit with varying curvature, except complex orbits on which -sigma + i/kappa^2 or -sigma -
      i/kappa^2 is constant (= lambda). There it is 6, with the kernel e(lambda^4, -2lambda^3/3, lambda^2,
      -2lambda/5, 1, -lambda^6, 0). This is the same locus as X85's level-5 rank-5 stratum.
    - Real data with varying curvature always have rank 7.
  - On a regular rational chart of the level-<=5 flow, level 6 holds on a full-rank subarc iff r = 7 (6, 4)
    explicit rational functions of the lower state are constant: Cramer quotients of the rows and at most three
    derivatives, with explicit generic pivots.
- Evidence: [exact | ACCEPTED] (X87 REVIEW, verdicts 1, 3, 4).
  - The lane's exact symbolic variation came from its own E1-E5 exporter (extending the X85 referee's).
  - Second engine, M23's lineage: the upper-constant parts agree at 52 random exact germs, a probabilistic identity
    test. The full rows are identical on two non-class varying-curvature charts, with all constants symbolic.
  - The rank cases were checked by hand.
  - Files: `swarm/X87/level6.md`, `swarm/X87/matrix.py`, `swarm/X87/rank_check.py`, `swarm/X87/rank.txt`,
    `swarm/X87/review/m23_series_variation.py`, `swarm/X87/review/m23_series_variation.txt`.

**Level-6 exporter with pressure: new tool.** It is the pressure analogue of [195cd454]. Proposed fact:
- Title: "Level-6 near-axis rows with pressure: X87's direct exporter, agreeing with M23's engine lineage (X87)".
  Kind tool; status proved.
- Statement: `swarm/X87/boozer.py` (`export_rows.py` is its entry point) gives Q2, C32, Q3, C42, C43, Q4, C52, C53,
  C54, Q5 on X28's particular branch with B0 = eta = 1, I0 = 0. It works on any differential ring of axis data
  satisfying Riccati: polynomial, Laurent, or finite algebraic extensions.
- Validation:
  - On M23's G0 class: identical to X31's saved rows (82 coefficients).
  - On X31's nu = 2 omega family: identical in the four profile-free coefficients.
  - The helical germ passes.
  - Identical to M23's engine lineage in all ten rows, with all constants symbolic, on two non-class charts.
- Evidence: [exact | ACCEPTED] (X87 REVIEW, verdict 2). Files: `swarm/X87/exporter.md`, `swarm/X87/controls.py`,
  `swarm/X87/g0.txt`, `swarm/X87/double.txt`, `swarm/X87/helix.txt`, `swarm/X87/review/m23_laurent_compare.py`,
  `swarm/X87/review/m23_laurent_compare.txt`, `swarm/X87/review/m23_skew_compare.txt`.

**Note to [1c5c866f]** (evidence, no change of status). The level-5 and level-6 rows on M23's class, and the rows on
X31's nu = 2 omega family, are reproduced exactly by a second exporter (X87's, derived from E1-E5 independently of
M23's engine):
- with M23 Theorem 6's profiles and X31's level-5 pivots substituted, the level-5 rows reduce to F4 and D4 times
  explicit factors;
- all 82 level-6 coefficients agree;
- X31's Bezout product was recomputed (= 1);
- X31's four point coefficients agree, and C54[k^4] is certified in [8.509375280072112197767e-5 +/- 6.39e-27].

The fifth-order exclusions thus no longer rest on one engine lineage. The entry stays in outline for M23 Theorem 7's
"iff" and X31's H = 0 characterisation, which X87 did not re-derive. (X87 REVIEW, verdict 2.)

**Zeros of kappa with pressure: new.** It is the pressure analogue of the zero part of [58f63063]. Proposed fact:
- Title: "Pressure, levels <= 4: curvature zeros on an algebraic orbit have (A^2 + 1)((A + 2B)^2 + 1) = 0 (X87)".
  Status proved.
- Statement: on the branch above, for an algebraic lower orbit (levels <= 4) with nonconstant kappa, at every zero of
  kappa on the compact normalization:
  - A = lim -kappa^2 sigma and B = lim kappa kappa'/nu are finite, with (A^2 + 1)((A + 2B)^2 + 1) = 0;
  - kappa^2 (tau - I2)/nu -> -(2AB + A^2 + 1)/2;
  - one of kappa^2 (P +- iT)/nu tends to 0;
  - the leading faces through level 6 have the same zero set.

  In particular no curvature zero lies at a real place of a real algebraic orbit.
- Evidence: [exact | accepted in outline] (X87 REVIEW, verdict 5).
  - Valuation proof with polyhedral face certificates, rerun identically.
  - The bounded face and the first exponent table were recomputed in M23's engine.
  - Missing: the reduced-chart steps.
  - Files: `swarm/X87/zeros.md`, `swarm/X87/zero_table.py`, `swarm/X87/zero_table.txt`, `swarm/X87/zero_face.txt`,
    `swarm/X87/review/m23_zero_face.txt`, `swarm/X87/review/m23_order_spot.txt`.

**Poles of kappa with pressure: CLAIM.** I propose to record it as part of the open (R6_p)-algebraic question
(Open question 1), with the table of `poles.md` as [exact | CLAIM] (X87 REVIEW, verdict 6). It is the pressure
analogue of the pole part of [58f63063].

No fact is contradicted.

## Open questions

1. **(R6_p) for algebraic orbits**, the pressure analogue of [c398917b]. Is every germ of levels <= 6 (particular
   branch, eta nu != 0) whose lower orbit is algebraic Killing?
   - By (CC_p) the curvature is nonconstant, so it has a pole on the compact normalization.
   - Every pole is of one of X87's three types. Does each type fail at level 5 or 6?
   - The known level-5 algebraic orbits (M23's F4 = D4 = 0, X31's point) have their poles in the bounded-tilt,
     bounded-speed type, and fail only at level 6.
2. **The stationary-slope stratum, now for levels 5 and 6 at once** (X85 open question 2). Does a complex lower orbit
   with varying curvature exist on which -sigma + i/kappa^2 (or -sigma - i/kappa^2) is constant? If none exists,
   the rank statements at both levels hold for complex orbits too: 6 of 7 at level 5, 7 of 7 at level 6.
3. **The growth power at unbounded tilt.** Levels <= 4 leave a continuum 0 < a <= 2 for x ~ X kappa^a at a pole.
   In vacuum the corresponding power is fixed. Do levels 5 and 6 fix a, or is there a family?
4. **(T_p)**, the pressure analogue of (T) [a6f912ca]: transcendental level-<=5 orbits on which the seven level-6
   functions (and X85's six level-5 functions) are constant.

## What it answers

- **Item 1 (exporter): answered in full.** It is validated on both known failures and on the helical germ.
  - Which new constants enter: B5 (five observable combinations; the sixth direction is the flux-angle gauge), j4 and
    I6. pp4 does not enter at level 6.
  - The brief's prediction for pp4 (only in G6) holds, so X31's "all scalar profile freedoms included" stands.
  - The validation found no mismatch, so nothing URGENT.
- **Item 2 (matrix, ranks, recovery): answered in full.**
  - The level-6 rows have rank 7 on every real moving orbit with varying curvature.
  - Level 6 is X85's "rational recovery" one level up, now with seven functions.
  - None of the seven observable coordinates has a zero column (only pp4 has one). At level 5, by contrast, the j4
    column vanishes.
- **Item 3 (pole table): started.**
  - At zeros of kappa, the table is complete at levels <= 4.
  - At poles it is partial: three types with growth bounds, plus partial residue conditions.
  - The brief's control is met in the form available: the controls' residues fit the bounded-tilt row, and their
    level-6 failure is visible in a finite local window at every place.
  - The table does not yet reach levels 5-6, where the exclusions must happen.

**Premise check.** The brief asked for what the project needs. (R5_p) is false at level 5 [1c5c866f], so a pressure
rigidity chain runs at level 6, and its base is exactly this matrix and recovery.
- One misdirection: item 3 asked for zeros and poles. The X75 route needs only poles. The lane spent part of its
  hour on a complete zero table, which is correct but not on the critical path.
- The lane stopped at 57 minutes of 4 h, at a context limit, not a time limit. The pole table at levels 5-6 is the
  natural continuation.

**For the equilibrium problem.** These are the places where a non-Killing germ of level 6 with pressure on the
branch can still live:
- A real one must have varying curvature on every arc, by (CC_p).
- On every regular subarc it must lie on a level-<=5 orbit along which seven explicit rational functions of the lower
  state are constant (X85's six level-5 functions as well).
- Left open:
  - algebraic orbits whose poles of kappa pass the three-type table at levels 5-6;
  - transcendental orbits;
  - the complex stationary-slope stratum;
  - off the branch (nu = 0, eta = 0, resonant beta, tubes off X28's branch).

## Tools and techniques

1. **A second level-6 pressure engine on any chart.** M23's recurrence runs unchanged on a differential Laurent
   chart once a, d, b, sigma, tau, kappa and P0 are supplied. For the chart class, see
   `review/m23_laurent_compare.py`, `LaurentEngine`; it covers both levels 5 and 6, with B5, beta4 and IS6. It agrees
   with X87's exporter on full rows. For future level-6 pressure work, every decisive identity now has a cheap second
   engine.
2. **Exact truncated-germ test for jet identities.** When a general-jet engine does not fit memory (M23's at level 6:
   above 4 GB), an exact Taylor germ works instead:
   - take random rational P(s), T(s), and the Taylor solution of (K), truncated at s^N;
   - check that the low coefficients agree between N and N + 8;
   - this tests a polynomial identity in the jets at random exact points, in about 2 s instead of more than 4 GB.

   It is not a proof, but it is a strong second-engine check. Pair it with a negative control.
3. **Norm windows** (X87, `exporter.md`). On a degree-d extension of C(kappa) with unramified places, a function's
   expansion at one place over 0 (or infinity) decides whether it is identically zero, within a window of length
   d(H - L). Two uses:
   - it tells a pole-table lane how deep a local expansion must go before it can see a global failure;
   - it turns global non-vanishing into local certificates.
4. **The polyhedral face certificate** (`zero_table.py`, `Region`). It checks maximality of an affine-weight face at
   every vertex and along every ray of a region of rational exponents. It handles ties and identically zero
   amplitudes. It is reusable for the level-5/6 pole table.

## Important

- The level-6 matrix, the orbit ranks and the rational recovery are **ACCEPTED**, with a second engine (M23's
  lineage) independent from the equations on. They can enter the graph (proposed text above).
- [1c5c866f]: its level-5 and level-6 class rows are now reproduced exactly by an independent exporter. Add this as
  evidence; the status is unchanged.
- No fact is wrong or incomplete because of this lane. Nothing URGENT.
- For any continuation, the critical path of an X75-style (R6_p)-algebraic argument is the poles of kappa only.

## Next steps

1. **Lane: the pressure pole table at levels 5-6 and the exclusion of each pole type** (the X75 analogue; Open
   question 1).
   - Start with bounded tilt and bounded speed. Both controls live there, so they calibrate the lane: they must pass
     level 5 and fail at level 6, within the windows of verdict 7.
   - Then the type with kappa'^2/kappa^4 -> -1/4. Try the vacuum arclength lemma ([c398917b], alternative 2).
   - Then unbounded tilt (Open question 3).
   - Tools: X87's `euler_rows.py`, `reduced_faces.py` and the `Region` certificate, with M23's chart engine as the
     second engine.
   - The lane should also finish the reduced-chart re-derivations missing for verdicts 5-6.
   - Astra or Opus, about 4 h, workstation 4 GB. The level-6 faces fit: X87's level-6 Euler rows were built locally.
2. **Short lane or first test: the stationary-slope stratum** (Open question 2).
   - Substitute x = lambda -+ i h (h = kappa^-2, l free) into Riccati, Q2, C32, Q3, then C42, C43, Q4, and decide by
     differential elimination whether a varying-curvature solution exists.
   - Settling it makes the rank statements at levels 5 and 6 unconditional over C.
3. **My idea: a pressure analogue of X78's Phi_6 question** [051b4d93]. Take the level-<=4 orbit space, with X85's six
   level-5 functions and X87's seven level-6 functions; both are explicit rational on regular charts. Does their
   joint level set have dimension <= 1 at generic constants, with only Killing points? Such a statement would cover
   algebraic and transcendental orbits together, at generic constants. A dimension count of the level-<=4 state
   space against 13 functions is a cheap first test of whether this route is promising.
