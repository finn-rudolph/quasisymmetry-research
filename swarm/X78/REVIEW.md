# Review of X78: position projection and polar divisors of transcendental orbit closures

Referee, 3 Dec. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, every proof file named in `result.md`
(`proj6_surfaces.md`, `proj6_projective.md`, `regular_center.md`, `bounded_speed_divisor.md`,
`logarithmic_unbounded.md`, `irregular_position.md`, `irregular_ties.md`, `critical_faces.md`, `polar_geometry.md`),
and the scripts behind the decisive steps. On the X75 side: `result.md`, `orbit_closure.md`, `mixed_velocity.md`,
`velocity_ends.md`, `regular_position_prime.md`, `REVIEW.md`, `alt1_faces.py`. Graph: the index and the entry of
[4033d044]. Every file the lane cites as evidence is in git. Scripts and logs of this review are in `review/`.
Nothing was committed and the graph is unchanged.

**Summary.**

- **(T) remains open, as the lane says.** The lane proves restrictions on a hypothetical closure S, not its
  absence. It did not test level 6 beyond leading rows (Psi on V(G) is still unmeasured), and it did not attempt
  angle 1 (leaf convergence at alternatives 1 and 3).
- **No mathematical error was found.** Every lane command reproduces (33 commands, each under a minute). Four
  committed transcripts are stale in format or header lines only.
- **One result is ACCEPTED:** at a logarithmically regular polar prime with bounded quadrupoles the center residue
  is constant, at all profiles (`regular_center.md`). This kills X75's zero-sum family (X75 REVIEW, open question 2)
  at every profile. All its computations were re-derived in an own Frenet engine from the raw rows.
- **Accepted in outline**, as reductions to X75's CLAIM-graded velocity-boundary inputs:
  - every threefold dominates the positions (t, c, d);
  - its degree over C(t, c, d) is at most 17;
  - at every generic polar prime of a threefold, p >= 1, with the center maximal only at p = m = 1, omega_F = 4,
    l_FG = -2 omega_G;
  - the formal-separatrix, Reeb and tree-fibre statements of `polar_geometry.md`.
- **CLAIM:** the stationary center at h_F != 0 (`bounded_speed_divisor.md`), the square-root spin
  (`logarithmic_unbounded.md`) and the bounded-center classification at p = 1 with its explicit surviving g-family
  (`critical_faces.md`).

## Verdicts

Evidence terms used below:

- **Own engine** means review code written from the referee's own derivation of the moving frame and the jets. It
  shares only the raw row files with the lane: `swarm/X64/lane/polys/C3.txt` and `swarm/X73/brief/res_L45.json`,
  both independently confirmed by X73's referee.
  - Frenet section: K = Kb = sqrt(k), a = x + beta t, b = x - beta t, c = (S+Y)/2, d = (S-Y)/2,
    Q_{j+1} = (D + 2(beta t - Y)) Q_j, Qb_{j+1} = (D - 2(beta t - Y)) Qb_j.
  - Bishop section: K = 1, Kb = 1/t, a = c + d - delta t/2 - y/2, b = a + delta t.
- **Rerun** means the lane's command was run on the same checkout through `swarm/sw run X78`.
  - "Identical" means identical apart from timing and peak-memory lines.
  - All reruns: `review/rerun.sh`, outputs in `review/rerun/`, times in `review/rerun/TIMES.txt`.
  - Every rerun took 0-11 s, except `irregular_weight.py --all 13 23` at 55 s.

### 1. Every threefold dominates the positions (`proj6_surfaces.md`)

**Statement.** At every choice of the complex profiles and w0 != 0, a level-five D-invariant threefold S with
t c d != 0 and t nonconstant projects dominantly to (t, c, d). The proof excludes every two-dimensional position
image B in four cases:

- the product q = cd algebraic over C(t);
- the stationary position curve at omega_F = 4;
- moving isolated directions when neither c nor d is algebraic over C(t);
- a position algebraic over t.

Lower-dimensional images were excluded by X75.

**Grade.** Accepted in outline, as a reduction to X75's velocity-boundary classification. That input is CLAIM
(X75 REVIEW, verdict 9): the two conics at a = 0 and the two isolated directions at a = 1.

**Evidence.**

- **The whole argument was read.** It runs as follows:
  1. the induced derivation on a finite extension of the position-surface field;
  2. the residues of dc/c;
  3. the first-order estimate in the isolated chart;
  4. Du/u^2 -> c d_c P / P at the double point of the conics, which forces P to be free of c;
  5. the stationary curve, the active isolated directions, and the one-position case.
- **Reruns identical:** `proj6_cylinder`, `proj6_cylinder_faces` (both options), `proj6_stationary`, `proj6_active`,
  `proj6_one_position`, `proj6_one_certificate`.
- **X75's input rerun identical:** `swarm/X75/velocity_ends.py` and `velocity_ends_finite.py`, under a minute each
  (`review/rerun/X75_velocity_ends*.out`). This is part of the rerun that X75 REVIEW verdict 9 listed as missing.
- **The product case was re-derived in the own Bishop engine** (`review/product_case.py`, about 5 min; output in
  `review/product_case.txt` and `review/product_case_remaining.txt`). It reproduces exactly:
  - P = (2 omega_F - 5)/(32 delta t^2 q);
  - L4_W11 has y-degree 5, so the y^6 coefficient vanishes;
  - the y^5 coefficient is (2 omega_F - 5)^2 times the lane's c^2(-4 delta g t + 16 q t + 1) + q(4 delta g t + 16 q t + 1),
    up to a unit;
  - at g = 0, q = -1/(16t), the y^4 coefficient is the lane's
    16c^2 t(-8o^2 + 54o - 85) + c delta t^2 (8o - 22) - 8o^2 + 54o - 85, up to the unit factor (2o - 5);
  - so o = 11/4, where the remainder is 3.

**Missing for ACCEPTED:**

- X75 verdict 9 upgraded to at least accepted in outline;
- own recomputation of the coefficients -108 c d delta and -108 R delta (`proj6_active.py`) and of the unit ideal of
  the five one-position polynomials (`proj6_one_certificate.py`).

### 2. Degree at most 17 over the positions (`proj6_projective.md`)

**Statement.** At all fixed complex profiles and w0 != 0, a threefold dominating the positions has function-field
degree N <= 17 over C(t, c, d). The bound already holds at level five.

**Grade.** Accepted in outline, as a reduction to X75's normalized velocity-principal rows. The rows are exact; the
velocity-boundary classification they rest on is CLAIM.

**Evidence and checks.**

- **The upper bound 42.**
  - Each corrected generator h^{-1} sum A_i P_i is exact. The program checks the integer relation matrix times each
    nullspace column is zero, so J is contained in I:h.
  - The affine part of the corrected scheme equals that of the original one, since every new generator is
    h^{-1} times an element of I.
  - Macaulay ranks can only fall under the position scaling limit and under reduction mod p. The special
    projective model therefore bounds every generic graded quotient from above. This is a valid proof of an upper
    bound, not a sampled statement.
  - Reruns at 65537 and 65521 give the same numbers as the transcripts:
    - degree 6: Hilbert polynomials 4n + 72 and 4n + 30;
    - degree 7: lengths 46 and 28;
    - degree 8: length 42, of which 28 is in h = 0.
- **The lower bound 8 on the boundary.**
  - The length of the module generated by h modulo I + N^2 equals the minimal three-minor order minus the
    two-minor order e. This is Cramer's rule over a DVR, and is correct.
  - With profiles and positions symbolic, the rerun of `proj6_conormal.py --prec 6 --order 2` gives e = 2 with the
    constant leading two-minor coefficient -1536 and minimal three-minor order 4.
  - Because that coefficient is a nonzero constant, e = 2 at every profile, and three-minor orders can only rise
    under specialization. So the length is >= 2 at every profile directly, without the lane's separate
    specialization argument.
  - The exchange symmetry gives a second point and the free double cover doubles both, so the boundary has
    length >= 8 and 2N + 8 <= 42.

**Not done:** an independent recomputation of the corrected ideal and its length, for example in Singular from the
listed relations, and an own conormal computation.

**Missing for ACCEPTED:** both of those, and the grade of the X75 input.

**Note.** After this review the bound 17 is no longer needed by any other result of the lane; see result 4.

### 3. Logarithmically regular polar prime with bounded quadrupoles: constant center (`regular_center.md`)

**Statement.** Take a divisorial valuation of a level-five invariant variety above t = 1/k = 0. Suppose:

- c, d are in its valuation ring O;
- the arclength derivation D preserves O and its maximal ideal.

Then x = (a+b)/2 has constant residue. This holds at all profiles, ramification indices and residue dimensions.

**Grade. ACCEPTED.**

**Evidence:** every computational step was re-derived in the own Frenet engine from the raw rows.

- **X75's leading-position inputs** (`review/frenet_leading.py`):
  - the C3 leading form -S1 + (4 - o)x^2 - 2hgx - 3xS + 5h - f;
  - X75's mixed cubic, from W31 after the S1, S2 substitution (difference exactly 0);
  - the trace leading form;
  - the profile values:
    - at h != 0: l_FG = 0, h_FFF = 11h, m_GGG = m_FFG = 0; then l_GG = 0, l_FF = -4, m_FFF = 8, h_FFFF = 6h;
    - at h = 0: l_FF = -4, l_FG = -2g, l_GG = -g^2, m = (8, 6g, 4g^2, 2g^3), h_FFF = h_FFFF = 0.
  - The varying-S branch (S = 3x/4) leads to X75's contradiction 15 beta/4 (`review/frenet_svary.py`).
- **First transverse coefficients**, at both h != 0 and h = 0 (`review/frenet_regular.py`, `frenet_regular2.py`):
  - (H40 - 93 C3/2) - 13(H30 - 38 C3/3)/2 has first coefficient -8/3 x^2 Y^2;
  - W30 - 35/4 W11 has first coefficient 8x^2Y^3 - 8xY^2P + 8xY s + 2 beta h, plus -8 x beta Y^2 g in the parabolic
    case;
  - both equal the lane's formulas term by term.
- **The flat parabolic recursion**, own t-adic solve through n = 3 (`review/frenet_series.py`, output
  `review/frenet_series_N3.txt`):
  - the pivots are 4x/3 for s_n and -2 for z_n;
  - C3/t has t^0 coefficient 2 beta Y;
  - W30 at t^3 is -32 beta^3 + 1320 x^2 Y beta^2 - 426 x P beta^2, whose last two terms are O(t^5) once
    Y, P are in t^2 O;
  - this is the lane's -32 beta^3.
- **The logic was read line by line.** The points it relies on all hold:
  - t^j O is a differential ideal;
  - the cubic holds modulo t, nilpotents included;
  - the cubic's cofactor 8S^2 - 10xS - 8x^2 + 2h is a unit;
  - the recursion is solved as congruences, with no choice of coefficient field;
  - C3/t = 2 beta Y + ... gives v(Y) >= 2v(t), since v(DY) >= v(Y).
- **Reruns identical:** `regular_check`, `regular_series`.

**Scope.** The hypothesis is logarithmic regularity of D together with bounded c, d. Primes where D is irregular, or
where c, d have poles, are not covered.

### 4. The generic pole of a threefold: p >= 1 (`irregular_position.md`, `irregular_ties.md`)

**Statement.** Let a fixed-profile level-five threefold dominate the positions. At a prime over the generic point of
t = 0, with v(t) = 1, set p = max(0, -v(x), -v(Ds), -v(Dy)). Then:

- p >= 1, at all profiles. Every case with p < 1 is excluded:
  - p = 0 by X75;
  - x bounded with 0 < p < 1 by the mu-lambda expansion;
  - 0 < m < p < 1 by the slope table and the tie exclusions;
- if m = -v(x) > 0 and m = p, then m = p = 1, omega_F = 4 and l_FG = -2 omega_G;
- for p > 1, outside the tie p - m_+ = 1/2 with omega_F != 4, the residues obey X75's plane field on one of the two
  conics.

**Grade.** Accepted in outline. The inputs are:

- X75's degree bound 23, used for ramification denominators (CLAIM);
- X75's velocity-leading field, used for p > 1 (CLAIM);
- X75's regular-prime exclusion, used for p = 0. Its leading steps were re-derived in result 3.

**Evidence.**

- **The decisive case, x bounded and 0 < p < 1, was re-derived in an own mu-lambda expansion**
  (`review/mulam.py 4 4`, about 10 min, output `review/mulam_44.txt`). It confirms every lane value:
  - A, B to order 2; P_ij, M_ij = 0 for i < 2;
  - P21 = -4x - 8s, M22 = -176x - 640s; P30 is X75's cubic;
  - M30 is affine in y with y-derivative 8s(x - 3s);
  - [y^2] M^(1)(3s, s, y, r) = 96 r s, with no higher y power;
  - the s^2 coefficient of the first residue identity, -3(207o - 670)/5;
  - the s^4 coefficient of the second, 18(8919o^2 - 56310o + 88700)/25, which equals -46120/529 at o = 670/207.

  The lane's rows from `irregular_jets.py` equal the own engine's for C3, L4_W11, W30 and W31
  (`review/compare_jets.py`).
- **The valuation logic was read line by line** for p <= 1/2, 1/2 < p < 1 and p = 2/3. The bounds used are correct:
  - p <= 22/23 because the ramification index is at most the degree;
  - lambda^48/mu^3 is o(lambda^2/mu) because 46(1 - p) > 2p;
  - y-bar is transcendental over the E-bar-constants;
  - "affine growth, so the derivative is the linear coefficient" holds.
- **The case m = p, the tie table and the support checks** were read in outline.
  - Reruns identical: `irregular_cone` (both rectangles), `irregular_axial`, `irregular_fast_axial`,
    `irregular_wall_one`, `irregular_half_faces`, `irregular_corner`, and `irregular_weight --all 3 12` and
    `--all 13 23` (305 and 2088 identities).
  - `irregular_fast_plane` agrees in content; the transcript format is stale.
- **Tie check without the bound 17.**
  - The lane's last tie check ran through denominators e <= 17, using its own degree bound (result 2).
  - This review reran `irregular_tie_deriv.py --low-only --max-e 23`: all 42 primitive low-m triples through
    e = 23 are eliminated, exit 0 (`review/rerun/ties23.out`).
  - Result 4 therefore needs only X75's bound 23, and does not depend on result 2.

**Missing for ACCEPTED:**

- an own recomputation of the m = p axial expansion (`irregular_axial.py`) and of the tie table
  (`irregular_weight.py`);
- the X75 inputs upgraded.

### 5. Stationary center at h_F != 0 and the square-root spin (`bounded_speed_divisor.md`, `logarithmic_unbounded.md`)

**Statements.** At a logarithmically regular polar prime (D preserves O and m) of a level-five invariant variety:

- (a) if h_F != 0 and c, d are bounded, the residue X of x cannot be constant;
- (b) at every profile with h_F != 0, x and l = Dk/k are bounded, and z = 2(c - d) - beta t has exactly the pole
  order of sqrt(k); equivalently, c, d have opposite leading poles of order exactly 1/2.

Together with result 3: at h_F != 0 a logarithmically regular polar prime has unbounded quadrupoles of square-root
order. At h_F = 0 with bounded positions, the Riccati equation forces X = 0.

**Grade. CLAIM.**

**Evidence:**

- reruns identical: `speed_corner`, `bounded_logs` (three options), `logarithmic_faces`, `square_wall`;
- the arguments were read in outline: the Taylor family exp(vE) of the actual derivation, exponent bounds, the
  negative spin exponent at speed two, the polynomial-log jets, continuation of coefficients across the
  sub-square-root interval.

**Missing for accepted in outline:**

- a line-by-line check of the analytic continuation steps;
- an own recomputation of the jet certificates (`bounded_logs.py`) and of the square-root wall determinant
  -B(B - 4)(B - 1).

### 6. Bounded center at p = 1: four curves and the g-family (`critical_faces.md`)

**Statement.** At p = 1 with x bounded, write U = c', V = d', Z = c'' for the residue derivation of E = tD.

- The polarized highest rows through level five, with two prolongations, cut out four reduced curves over
  Q(c, d).
- The nine level-six rows and their prolongations leave the same reduced union.
- Transverse tests put every surviving prime on the curve c' = (c+g)/(8d), d' = (d - g)/(8c), g' = x' = 0. Its
  first integral is (c+g)(d - g)/(cd).
- An explicit point survives every tested highest row through level six, with two derivatives:
  - g = d - c and derivation (d_c + d_d)/8, so U = V = 1/8 and Z = 0;
  - any constant x-bar.

**Grade. CLAIM.**

**Evidence:**

- reruns identical: `critical_ideal`, `critical_ideal --six`, `critical_second`, `critical_double`;
- the four component ideals A1-A4 in `critical_ideal.py` are checked against the Groebner basis by
  reduction and radical-power tests;
- read in outline.

**Missing for accepted in outline:**

- an own derivation of the leading system in an independent engine;
- a check of the weighted normal determinants (`critical_faces.md` lines 53-70).

### 7. Formal separatrices, Reeb stability, tree fibres (`polar_geometry.md`)

**Statements and grades.**

- **(a) Formal separatrices: accepted in outline.** X73's three pole alternatives and X75's exclusions apply to
  every formal (possibly divergent) invariant curve that leaves the polar fibre with formal generic point in the
  guarded chart.
  - The classification and the exclusions are formal Puiseux algebra. The alternative-2 arclength primitive and the
    Bishop unit exist formally.
  - As a reduction, it inherits the grades of [58f63063] and of X75's verdicts 1-6.
- **(b) Reeb stability: accepted in outline.** A smooth compact polar leaf with finite holonomy, for example a
  nonsingular rational one, is excluded.
  - Holomorphic Reeb stability gives nearby compact leaves; they are algebraic by Chow's theorem.
  - A general one lies in the guarded chart, where k is nonconstant on every orbit. X75 excludes such algebraic
    orbits.
- **(c) Tree fibres: accepted in outline.** Suppose a polar fibre on a surface is SNC with reduced singularities and
  a tree dual graph, and no horizontal invariant boundary component meets it. Then every residue differential
  alpha_H is holomorphic, and all corners are nondegenerate with index -m_j/m_i.
  - The inequality propagation (leaf to root, then back) was checked step by step, with reciprocity at
    nondegenerate corners and zero strong index at saddle-nodes. It is correct.
  - It uses (a) to put all singularities at corners.
- **(d) The elliptic-curve proposition (alpha_H = dF or gamma dF/F): CLAIM.** It is superseded by result 5(a), as the
  file says.

**Scope.** This is a surface statement. Polar leaves with infinite holonomy, non-tree fibres and fibres met by a
horizontal boundary component remain.

## Errors and overstatements

No mathematical error was found. Documentation issues:

1. **`irregular_position.md` line 7 and `irregular_ties.md` lines 22 and 50.** The last tie check is stated
   through e <= 17, "using this lane's degree-17 bound". It holds through e <= 23 (42 primitive triples; this
   review's rerun, `review/rerun/ties23.out`).
   - Correct statement: "verifies all 42 primitive low-m triples through e = 23, so only X75's bound 23 is needed".
   - Correct command: `--max-e 23`.
2. **`proj6_projective.md` line 44.** The command behind `proj6_conormal_axis.txt` is not stated.
   - The default `proj6_conormal.py` (order 1, precision 7) prints a 16-row table. The 24-row table in the
     transcript needs `--prec 6 --order 2`; both give e = 2 and minimum 4.
   - The current script also prints "leading two-minor coefficient -1536", which is missing from the transcript.
   - That constant is what makes the bound uniform in the profiles; it should be stated in the text.
3. **`proj6_linear_65537.txt`, `proj6_linear_65521.txt`.** The transcripts contain nine `L6_*` selection lines that
   the current `proj6_linear_syz.py` does not print. Every length is identical in the rerun. The rerun therefore
   confirms "This bound already applies at level five"; the transcripts should be regenerated.
4. **`irregular_fast_plane.txt`.** The format is stale (tuples against space-separated output); the content is
   identical.
5. **`proj6_surfaces.md` lines 75-79 ("The real conclusion").** The section concludes only for a real threefold.
   The later sections (lines 81-140) give the complex statement of the proposition. The heading should say it is
   superseded, so the proposition is not read as real-only.

## Relation to the graph

- **[4033d044] (R5), partial.** Nothing contradicts it.
- **X75's proposals.** X75's review proposed a new fact "(R5) for algebraic orbits (X75)" and two notes of new
  evidence. If they are merged, note 2 there (transcendental closures) should be replaced by the text below.

**Proposed note for [4033d044] (new evidence, CLAIM overall):**

> **Transcendental closures (X75, X78).** A counterexample to (R5) on the guarded chart is a transcendental orbit
> whose Zariski closure S in E_6 has 2 <= dim S <= 3, with Phi constant and every divisor over k = infinity
> invariant (X75, CLAIM). Further restrictions (X78):
>
> - **Threefolds.**
>   - A threefold S dominates the positions (t, c, d) and has degree <= 17 over C(t, c, d). This holds at every
>     complex profile.
>   - At every prime over the generic point of t = 0 one of x, Dc, Dd has pole order >= that of k.
>   - A center of maximal order forces p = 1, omega_F = 4 and l_FG = -2 omega_G.
>   - Grade: accepted in outline, as a reduction to X75's velocity-boundary classification (CLAIM).
> - **Logarithmically regular polar primes with bounded quadrupoles have constant center residue**, at all
>   profiles. This excludes X75's zero-sum family. Grade: ACCEPTED (exact, re-derived in the referee's own Frenet
>   engine).
> - **At h_F != 0, a logarithmically regular polar prime has exact square-root poles of c, d** with opposite
>   leading coefficients, and bounded x and Dk/k. Grade: CLAIM.
> - **At p = 1 with bounded center**, every surviving prime lies on one explicit residue curve. An explicit leading
>   configuration survives all highest rows through level six: g = d - c, c' = d' = 1/8. Grade: CLAIM.
> - **Formal separatrices leaving a polar fibre lie in the chart boundary.** Compact polar leaves with finite
>   holonomy are excluded, and tree-shaped polar fibres have holomorphic residue differentials. Grade: accepted in
>   outline.
>
> Files: `swarm/X78/result.md`, `proj6_surfaces.md`, `proj6_projective.md`, `regular_center.md`,
> `irregular_position.md`, `irregular_ties.md`, `bounded_speed_divisor.md`, `logarithmic_unbounded.md`,
> `critical_faces.md`, `polar_geometry.md`. Verdicts: `swarm/X78/REVIEW.md`.

**Proposed open fact (if the graph merge of X75 has not added it).**

> **(T): no transcendental level-5 closure.** For all constants and w0 != 0, there is no irreducible X-invariant
> subvariety S of dimension >= 2 of the fixed-w0 chart with Phi constant on S. Status: open.
>
> (T) is equivalent to (R5) on the guarded chart, given X75's algebraic (R5) and [90f798f4]. Evidence so far: the
> two notes above.

Level 6 gives no new fact: Psi on V(G) is still unmeasured.

## Open questions

1. **The g-family.** Does it lift to a formal invariant prime, or to an orbit closure, at p = 1? The family is
   g = d - c, c' = d' = 1/8, Z = 0, any constant x-bar. The test is the weighted normal determinants on the level
   curves of (c+g)(d - g)/(cd), with the special branches g = -c, d, d - c treated separately (the lane's idea 1).
2. **The stationary square-root wall at h_F != 0.**
   - Off B = 1, 4 the mixed row factors into a linear and a quadratic condition. Is their invariant part empty?
   - The strata B = 1 and B = 4 remain separately.
3. **h_F = 0, X = 0, bounded positions, logarithmically regular.** This is the only bounded-position regular case
   left at h_F = 0. Can the flat recursion of `regular_center.md` be run at X = 0?
4. **Intermediate centers at p = 1.** Can 0 < -v(x) < 1 occur? The lane does not classify it.
5. **The supercritical tie p - m_+ = 1/2, omega_F != 4.** The forced branch is not excluded: C = +-1, B = 0 with
   one stationary position, or C = 0, B^2 = -A.
6. **Level 6.**
   - Does Psi, the first-order component (Dn)(A,A,B,B) of D Phi_6, vanish identically on V(G)?
   - What are dim V(G) and dim V(G, D Phi_6) at random constants?
   - What do Psi and the level-6 rows give on the configurations of questions 1-3 beyond their leading order?
7. **Surfaces.** Irregular polar primes, unbounded quadrupoles at h_F = 0, polar leaves with infinite holonomy, and
   non-tree fibres are all unconstrained beyond the leading equations.

## What it answers

**What the brief asked.** Primary: prove (T), or (T) at levels <= 6, uniformly in the constants. Partial results
were welcome if they leave an explicit remainder. Angles:

1. leaf convergence at alternatives 1 and 3;
2. the algebraic form via invariant divisorial valuations;
3. level 6 as a filter.

**What the lane did.**

- **It followed angle 2 and produced a uniform reduction of the threefold case.** A threefold is a dominant cover of
  degree <= 17 whose generic polar primes have p >= 1. At p = 1 a bounded center lies on one explicit curve.
- **For logarithmically regular primes,** the bounded-position case is closed at h_F != 0 and reduced to X = 0 at
  h_F = 0. The unbounded case is reduced to the square-root wall.
- **Angle 1 was not attempted.** `polar_geometry.md` treats the geometric side (formal separatrices, compact
  leaves, tree fibres), not convergence along rays.
- **Angle 3 was used only on leading rows,** where it adds nothing:
  - the level-6 rows vanish on all four leading curves at p = 1;
  - the old projective compactification keeps its Hilbert polynomial.

  The brief's explicit unmeasured item, Psi on V(G), is still unmeasured.
- The lane stopped after 56 of its 240 minutes.

**The critic's test.** `result.md` "Where a counterexample could still live" is accurate at the grades above. The
set is explicit for surfaces at regular primes and for threefolds at p = 1 with bounded center. For irregular
surface primes, intermediate centers and the forced supercritical tie it is not explicit, as the lane says.

**Premise check.** The brief asked the right question: after X75, (T) is exactly what is left of (R5) on the guarded
chart. A finite local-analysis program, however, cannot close the transcendental case by itself:

- every local exclusion here assumes regularity or a pole regime at a prime;
- the remaining global configurations (infinite holonomy, non-tree fibres) need a different argument, as the brief
  foresaw.

The cheapest potentially global tool was level 6 as a dimension count: eight first-derivative equations on a
sevenfold. It is still untested. A continuation should test it before deepening the local case tree; see Next
steps.

**For (N).** Nothing new follows yet. (R5) and (N) still hinge on (T).

## Tools and techniques

- **Two small parameters at an irregular prime** (`irregular_position.md`). Use mu = 1/Dy, lambda = t Dy, E = mu D,
  and solve A = Es, B = -E log mu by coefficient induction in (mu, lambda) rectangles.
  - The rows become series with bounded coefficients.
  - Each slope range p <= 1/2, 1/2 < p < 1, p = 2/3 is read off one finite rectangle.
  - The trick "y-bar is transcendental over the E-bar-constants, so affine-in-y-bar coefficients vanish separately"
    turns a residue equation into polynomial identities.
  - Reusable at any irregular invariant divisor.
- **Relation lifts with a conormal lower bound** (`proj6_projective.md`). Corrected generators h^{-1} sum A_i P_i
  remove a positive-dimensional velocity boundary while keeping a proper family, so finite-prime lengths transfer.
  The length a remaining boundary curve absorbs is bounded below by three-minor orders minus the two-minor order.
  This turns X75's 23 into 17 and applies to any degree count over a proper compactification.
- **Taylor flow of the actual derivation** (`bounded_speed_divisor.md`). The device exp(vE) handles residue
  functions with nonzero tangential derivatives, and corrects the earlier "tangential derivatives vanish" shortcut.
  It is worth developing for any invariant-divisor analysis.
- **Residue differential alpha_H with Camacho-Sad on polar fibres** (`polar_geometry.md`). It is built from the
  fixed parameter t, so it is canonical. On tree fibres it forces holomorphy. It is a clean global tool for surfaces
  and may combine with the genus of polar components.

## Important

1. **X75's zero-sum family is excluded at every profile, graded ACCEPTED.** X75 REVIEW's open question 2 and next
   step 2 are answered negatively. Any merge of X75's proposed notes for [4033d044] should carry this.
2. **Threefolds now have a uniform frame, accepted in outline on X75's CLAIM inputs:**
   - they dominate the positions;
   - their degree is <= 17;
   - at generic polar primes p >= 1.

   The bound 17 is not load-bearing elsewhere: this review's tie rerun through e = 23 removes the lane's only use
   of it.
3. **Level 6 has not been tested where it could decide (T).** Psi on V(G) is unmeasured, and so are the dimension
   of V(G) and of V(G) together with the level-6 first-derivative equations, even at random constants. This is the
   brief's angle 3 and the cheapest potentially global step.
4. **Nothing in the graph is contradicted. The graph needs no change now beyond the proposed notes.**

## Next steps

**For the continuation (about 3 h left of the lane's 4 h).**

**What it can build on:**

- **Without rechecking:** result 3 (ACCEPTED), and results 1, 2, 4 and 7(a)-(c) (accepted in outline, on X75's
  CLAIM inputs).
- **Recheck before relying on them:** results 5 and 6 (CLAIM). In particular the g-family is a leading-order
  survivor only.

**What to do first:**

1. **Documentation, 10 min.**
   - Rerun the tie check with `--max-e 23` and change the dependence to X75's 23 (Errors 1).
   - State the conormal command and its constant -1536 (Errors 2).
   - Regenerate the stale transcripts (Errors 3, 4).
2. **Level 6 as a count, the first mathematical step, cap 60 min.**
   - At random constants, mod two primes, measure dim V(G) and dim V(G, D Phi_6), on random linear slices of the
     sevenfold. Use the existing `scratch/res_L6.json`, after regenerating it and checking its sha256 c691f0f3, and
     X73's series evaluation.
   - Equivalently, test whether Psi vanishes at points of V(G).
   - If the D-invariant part drops to dimension <= 1, (R6) holds at generic constants (CLAIM). The task then becomes
     a uniform version via X73's constant-free scaling. That would change the route to (N).
   - If Psi vanishes on V(G), level 6 is only a local filter.
3. **The g-family, 1.5-2 h** (the lane's idea 1). Prolong it one transverse order on the level curves of
   (c+g)(d - g)/(cd), and test Psi and the level-6 rows there too. A nonzero compatibility condition removes the
   only explicit survivor. A lift would be the explicit object the brief asks for.
4. **If time remains: the stationary square-root wall** (the lane's idea 2, 1-2 h), with B = 1, 4 separate.

**Later lanes (my ideas):**

- **Angle 1 for alternatives 1 and 3,** extending X75 verdict 8. It is still the only route to the leaves that the
  local divisor program cannot see. About a day.
- **h_F = 0, X = 0 bounded-position regular primes.** The flat recursion of `regular_center.md` with x-bar = 0, in
  the referee's `review/frenet_series.py` setting. Short.
- **Upgrade X75 verdict 9** (velocity-boundary classification, degree 23, dim S <= 3). Results 1, 2 and 4 rest on it.
  Half a day.

## Reproduction (review)

All commands run from the repository root with `SW_MEM_GB=3 swarm/sw run X78 ...`. Outputs are in
`swarm/X78/review/`.

| Command | Output | Time | Purpose |
|---|---|---|---|
| `review/rerun.sh` | `rerun/*.out`, `rerun/TIMES.txt` | about 2 min total | all 33 lane commands |
| `X78/irregular_tie_deriv.py --low-only --max-e 23` | `rerun/ties23.out` | seconds | ties through e = 23 |
| `X78/proj6_conormal.py --prec 6 --order 2` | `rerun/conorm62.out` | 2 s | transcript arguments |
| `X75/velocity_ends.py`, `X75/velocity_ends_finite.py` | `rerun/X75_velocity_ends*.out` | under 1 min | X75 input |
| `review/frenet_leading.py`, `frenet_svary.py` | (stdout) | minutes | X75 leading position, profile values |
| `review/frenet_regular.py`, `frenet_regular2.py` | (stdout) | minutes | result 3, transverse coefficients |
| `review/frenet_series.py 3` | `frenet_series_N3.txt` | minutes | result 3, -32 beta^3 |
| `review/compare_jets.py` | (stdout; first lines of `mulam_44.txt`) | seconds | lane rows equal own rows |
| `review/mulam.py 4 4` | `mulam_44.txt` | about 10 min | result 4, mu-lambda rectangle and residue identities |
| `review/product_case.py` [`--remaining`] | `product_case.txt`, `product_case_remaining.txt` | about 5 and 3 min | result 1, product case |

## Addendum 2026-12-03: the continuation (result_2.md, result.md) and the cluster answers TP21, TP37, SL21, SL37

Referee of the continuation. Read: `result_2.md` (draft of 14:33), `result.md` (final, 15:43), `NOTES.md`, `INBOX.md`,
`cluster/README.md`; the level-six files they link (`torus_level6.md`, `line6_scalar.md`, `line_four.md`,
`fibre_four.md`, `proj6_modular.md`, `sample_dominance.md`, `invariant_bounds.md`) and their generators
(`line_ideal.py`, `torus_level6.py`, `torus_guard.py`, `line6_scalar.py`, `cluster/torus_job.py`,
`cluster/line_job.py`); the cluster logs `rounds/R15/cluster_out/X78_{TP21,TP37,SL21,SL37}/` and their rows in
`rounds/R15/JOBS.md`.

- **The two polar exclusions** were checked by two sub-agents of this review, each with its own brief and the code
  only. A workstation suspension and then an internet outage cut both off before they reported. C7 and C8 are my
  reading of their scripts and logs, in `review/cont/critical/` and `review/cont/wall/`.
- **Reruns** used a `git archive` copy of HEAD, leaving the lane's scratch untouched.
  - X78's code and its imports are unchanged between the TP checkout 89a18638 and HEAD.
  - `line_ideal.py` changed after the SL checkout 112dafd2, but the SL inputs regenerate identically.
- **Resources and files.** Cores 12-15, at most 2 GB per run. My scripts and logs are in `review/cont/`
  (`indep_engine6.py`, `logs/`, `runs/`, `scripts/`). Nothing is committed and the graph is unchanged.

**Summary.**

- **The cluster answers check out.**
  - TP21 and TP37: both inputs regenerate bit for bit from the code at HEAD; the jobs ran the pinned checkout; a `[1]`
    from `-g 1 -l 44` at a prime above 2^15 is sound.
  - SL21 and SL37: no answer (memory cap, time cap). The lane reports them as no result, correctly; their inputs also
    regenerate bit for bit.
- **The level-six rows are now confirmed from the equations on (new, this review).**
  - X73's referee's independent near-axis engine, raised to transverse degree 6 (`review/cont/indep_engine6.py`),
    agrees exactly with all nine rows of `res_L6.json` at nine random general axes.
  - Two negative controls fail as they should.
  - Every level-six statement of the lane, and the brief writer's first test, rests on these rows. Until now they
    had no independent check.
- **Level six is not what empties the invariant sections (new, this review).**
  - The lane's invariant tests on the fixed-(t, c) and fixed-(t, cd) sections used G, Psi, N_u, N_v and
    D^2 Xi, ..., D^8 Xi.
  - Without the three level-six rows, G and D^2 Xi, ..., D^8 Xi alone (level five) give the unit ideal on both
    sections at both primes. On the product section the Xi_4 tower alone (level four) suffices, as X64 found at
    another profile.
  - So these runs are sampled evidence for (T), hence (R5), at generic constants; they say nothing specific about
    level six.
  - The genuinely level-six measurements are:
    - TP21/TP37: the first-derivative locus V(G, D Phi_6), without Lie prolongations;
    - the 1226-point fibres (Psi != 0 on V(G));
    - the threefold sampling bound.
- **My own test at symmetric constants.** With omega_G = l_FG = 0 (the constants of the stellarator-symmetric P*)
  and the other five constants as in the lane's profile, the level-five invariant tests are again the unit ideal on both
  sections at both primes.
- **Grades.**
  - The level-six export: exact, confirmed by this review's own engine (no referee grade, as for the level-five
    export [c0286807]; trust-base fact proposed below).
  - Accepted in outline:
    - Psi != 0 on V(G) with the characteristic-zero lift (C4);
    - the component witnesses (C5);
    - the probability bound for dominant components of V(G, Psi) at one prime and profile (C6).
  - CLAIM, reproduced:
    - the full level-six first-derivative locus is empty on the product section (C1);
    - the invariant sections (C2), the four-dimensional sections (C3) and the initial-form bounds (C9).
  - CLAIM, with the decisive computations reproduced in independent engines: the two polar exclusions (C7, C8).
  - (T) and (R5) remain open, as the lane says.

### Cluster results (rules/REFEREE.md, Checking a cluster result)

| Job | Input the job solved | Code that ran | Answer | Reading |
|---|---|---|---|---|
| TP21 (31508777) | sha256 917fdbc5...; regenerated here from HEAD with `torus_level6.py 65521 full --guard --balanced-guard --seconds 0` (16 s, 0.56 GB), identical; lint clean | checkout 89a18638, no restart; the job regenerated `res_L6.json` with the expected sha256 c691f0f3... | UNIT (g1, 1 element), 141 s, 13.9 GB | sound; the guarded section is empty over the algebraic closure of F_65521 |
| TP37 (31508778) | 3a6e6fe7...; regenerated the same way, identical | same | UNIT, 156 s, 14.2 GB | the same at 65537 |
| SL21 (31497973) | 8608edea...; regenerated with `line_ideal.py --prime 65521 --kind pencil --seed 79231 --profile-seed 78361 --extra Psi,Nu,Nv --weight 4` (20 s), identical | checkout 112dafd2, restart 3 | NO ANSWER: msolve killed at its 112 GB cap after 1849 s | no result, as reported |
| SL37 (31497974) | f036b2c0...; regenerated, identical | 112dafd2, restart 2 | NO ANSWER: 2100 s cap at 47.5 GB | no result, as reported |

- **The guard.**
  - The Rabinowitsch variable z inverts g_a g_b = (Da)(Db), the physical chart guard.
  - The other chart factors are units on the section: K = 1, Kb = 1/t, Q = tc, Qb = d/t, cd = S != 0.
  - The cubic recovery determinant is g_a g_b times a unit, and the H22 and H23 pivots are monomial units (checked in
    `fibre_ideal.py`, `line_ideal.py`; `line6_scalar.md`).
  - So the TP section is the whole guarded chart over that (t, cd), not a smaller recovery chart.
- **The balancing** (`torus_guard.py`) multiplies each row by powers of z and position units. The generator re-expands
  every emitted row and asserts equality with the original in the localized ring, so the zero set on the chart is the
  same.

### The level-six rows: an independent engine (new)

- **Engine.** X73's referee wrote `swarm/X73/review/indep_engine.py` from the definitions, exact (rational real and
  imaginary parts):
  - Bishop tube coordinates;
  - harmonic chi;
  - F, G, H, W;
  - h from (D).

  The changes for level six (`review/cont/indep_engine6.py`, about 20 lines):
  - transverse truncation 6;
  - chi_6 solved from the pure coefficient of (W - w)_4;
  - h's Taylor coefficients to order 5 from (D), with h_FFFFF and the quartic n of log w;
  - log w composed to degree 4;
  - the nine coefficients (W - w)_4 at zeta zb^3, zeta^2 zb^2, zeta^3 zb and (H - h)_5 compared with `res_L6.json`
    (sha256 asserted).

  One fix to the original: `sp.nsimplify` in its C3 control turned an exact rational into surds at seed 3 and was
  removed. C3 is exact already.
- **Result** (`review/cont/logs/indep6_*.txt`).
  - Seeds 1-9, s-order 18 (seed 8 at 20).
  - All 24 compared quantities agree exactly: the three coefficients of C3, the twelve level-4/5 rows and the nine
    level-6 rows.
  - The pure W_4 coefficients vanish.
  - c_6 enters with -60 i conj(K)^2 (M126 Lemma 4.2).
  - 21-36 s per seed, under 1 GB.
- **Negative controls.**
  - Perturbing h_FFGGG (order 5) changes exactly the six L6_H rows.
  - Perturbing h_FFGG changes the five L5_H and the six L6_H rows.
- **Grade.** Exact, by the standard for an exporter (X73 REVIEW, verdict 0, for `res_L45.json`). As there, this is
  the referee's own check and names no grade. The same run confirms the level-five rows [c0286807] at nine more axes.
- **Not covered: the lane's construction of Psi, N_u, N_v, Dh5 from these rows.** That is the recovery of N and
  h_FFFFF and the frozen Taylor coefficients along the level-4 flow.
  - It is checked by the lane's two code paths: the polynomials of `line_ideal.py` against the dual numbers of
    `proj6_point.py`, and `line6_scalar_audit.py`. Both audits rerun identical.
  - The derivation was read and is correct:
    - on V(G), differentiating the five recovery identities gives A DN = -(0, Psi, 0, 2Y, 2Z) with the invertible
      recovery matrix A;
    - on DN = 0, D h_FFFFF = -H23[1]/C with C = -K^3 Kb^2/12.
  - The flow is X64's Bishop field ([6ef55225], ACCEPTED). In every generation with both (all but the tower-only
    runs), X64's D Xi equals the lane's first G row up to a Laurent unit.

### Verdicts

**C1. The full level-six first-derivative locus on the product section (TP21, TP37).**

- **Statement.** Take delta = w_0/(2i) = 1 and the lower constants (21788, 6888, 19272, 13681, 21986, 33157, 57281),
  over the algebraic closure of F_p, p = 65521 and 65537. On the guarded chart over t = 7633, cd = 44486 * 52806, the
  eight equations have no common zero. They are G = (D Xi, W12[2], W21[2], H22[1]), Psi, N_u, N_v and Dh5, with
  a, c, u, v, e free.
- **Grade.** CLAIM: a unit ideal at two primes on a sampled section.
- **Evidence.**
  - The cluster check above.
  - The rows are confirmed (engine above).
  - The combination layer is internally double-checked and its derivation read.
- **Meaning.**
  - No component of V(G, D Phi_6) on which t and cd are independent covers that point.
  - It is the only test of the whole first-derivative locus V(G, D Phi_6) on a five-dimensional section; C4 and C6
    use Psi alone.
  - For (T) it adds nothing beyond C2.
  - For a future argument without towers it is the relevant datum: whether V(G, D Phi_6) has dimension <= 1 is open.

**C2. The invariant part on the two sections (the lane's "hybrid" runs).**

- **Statement.** At the same profile and primes:
  - G, Psi, N_u, N_v and D^k Xi (2 <= k <= 8), without guard, have no common zero on t = 7633, c = 44486 (a, d, u, v,
    e free);
  - the same holds on the product section.
- **Rerun.** All four runs give UNIT, 37-71 s, at most 1.3 GB. The input sha256 are identical to the lane's
  transcripts: 15befba8..., f59fcb01..., 48dd79f3..., a29ede06....
- **The same sections with fewer equations (this review).** msolve `-g 1 -l 44`, 2 threads; solve times:

| Equations (all unguarded) | (t, cd), 65521 | (t, cd), 65537 | (t, c), 65521 | (t, c), 65537 |
|---|---|---|---|---|
| G, Psi, N_u, N_v, D^2..D^8 Xi (the lane's) | unit, 41 s | unit, 71 s | unit, 37 s | unit, 70 s |
| G, D^2..D^8 Xi (level five) | unit, 63 s | unit, 64 s | unit, 57 s | unit, 45 s |
| D Xi, ..., D^8 Xi (level four) | unit, 81 s | unit, 96 s | killed at 2 GB | killed at 2 GB |
| G, D^2..D^8 Xi at omega_G = l_FG = 0 | unit, 39 s | unit, 47 s | unit, 38 s | unit, 49 s |

- **Grade.** CLAIM.
- **Every row is necessary on an invariant S.**
  - S lies in V(G).
  - Xi_4 is constant on S, so every D^k Xi_4 vanishes there.
  - D^k Xi comes from X64's field, differentiated before the positions are fixed.

**C3. Four-dimensional sections.**

- **Reproduced at both primes.**
  - (t, c, a) = (7633, 44486, 31844): G has length 1078, and adding the quartic rows gives the unit ideal. Hashes
    identical (e96adecd..., b899a462...).
  - The SL pencil at a = 462: G has length 1510; G + Psi and all seven rows give the unit ideal. Six runs, 2-3 s.
- **Grade.** CLAIM. These are sub-sections of C1 and C2 and add nothing to them.

**C4. Psi does not vanish on V(G) (`fibre_four.md`).**

- **Reproduced.** All twelve commands for the seeded profile (230, ..., 346), positions (654, 22, 329), at both
  primes, 1-3 s each, give identical hashes and counts:
  - length 1226, squarefree e-eliminant;
  - every gcd with the guard, the Jacobian and both parts of Psi equal to 1;
  - G + Psi the unit ideal.
- **The logic was read.** It is correct:
  - Cramer recovery of M with determinant g_a g_b times a unit;
  - G' equivalent to D Phi_5 = 0;
  - Hensel lift over the unramified extension of Z_p[i];
  - Psi != 0 and the invertible Jacobian persist.
- **Grade.** Accepted in outline. The finite-field computation and the lift are exact; the implementation of Psi has
  only the lane's internal double check.
- **Meaning.** It answers open question 6(a) of the first review: Psi is not identically zero on V(G). It also shows
  that V(G) has three-dimensional components dominating the positions, which bears on the "Missing (a)" item of
  [4033d044] (below).

**C5. Component witnesses (`proj6_modular.md`).**

- **Rerun.** `proj6_audit.py` (19 s) and `line6_scalar_audit.py` (62 s), both identical to the transcripts.
- **Grade.** Accepted in outline, as the component statements the lane calls them.
- **Content.**
  - A smooth two-dimensional component of V(G, Psi) carries a nonzero further level-six derivative.
  - Seven particular combinations have an isolated simple root that the eighth rejects.

**C6. Dominance sampling (`sample_dominance.md`).**

- **Rerun** (112 s). Identical global degrees (14, 24, 24, 22, 30), input hashes and three unit draws.
- **The bound was read and is correct.**
  - A component C of codimension c is a component of c generic combinations, so deg C <= D^c by refined Bezout.
  - Hyperplane sections give an r-dimensional dominant C'.
  - Each coordinate is integral over k[y, 1/b] with deg b <= (N - r)(Delta - 1).
  - Lying over and the Schwartz-Zippel bound finish the argument.
- **The protocol.**
  - Draws come from OS randomness, written (by the protocol text) to an exclusive-create file before any solve.
    Git cannot confirm the order: the registration file was committed empty at 15:16 (3d26818), and the draws, the
    registration and the measurement arrive together in 532c328 (15:28). I take the protocol at its word.
  - Only "all three unit" counts.
- **Grade.** Accepted in outline as a probability statement: at p = 2013265921 and this profile, "a component of
  V(G, Psi) dominates (t, c, d)" has probability <= 4.2e-9 given the observations.
- **Consequence.** With verdict 1 of the first review (every threefold dominates the positions), a threefold closure
  at that profile and prime is excluded at the same level. It is CLAIM as evidence for characteristic 0.

**C7. No bounded-centre critical prime at p = 1** (`critical_continuation.md`, `critical_psi.md`,
`critical_axis_obstruction.md`, `critical_axis_certificate.txt`).

- **Statement** (`result.md`, Polar exclusions 1). At a generic position prime of a dominant threefold there is no
  prime with p = 1 and bounded centre x, uniformly in profiles and ramification. The steps:
  - the leading classification of the first part reduces to the curve Ec = (c+g)/(8d), Ed = (d-g)/(8c),
    Eg = Ex = 0;
  - on a regular level curve of (c+g)(d-g)/(cd), the top coefficients of two transverse determinants force
    d_inf = g, which is impossible; g = 0 uses the conserved 1/c - 1/d;
  - on the diagonal g = d - c a polynomial syzygy gives -c^2/6 = 0, and the first transverse Psi equation has
    constant term -12 beta;
  - at the crossings g = d and g = -c a divided identity in six level-five rows gives 38 = 0.
- **Grade.** CLAIM; the decisive computations are reproduced in an independent engine.
- **Checked by this review** (`review/cont/critical/`). The engine `own_rows.py` builds the critical-scale rows from
  the raw rows only (X64's `C3.txt`, X73's `res_L45.json`), with no lane code.
  - Its rows equal the lane's, layer by layer (`compare_lane.txt`).
  - The residue layers decompose into four one-dimensional primes, equal to the lane's A0-A3 (`own_leading.txt`).
    This answers the first missing item of the first review's verdict 6.
  - The level-curve determinants factor as the lane says. Their leading combination is
    H40 - 19 W31 = -8(d - g), so d_inf = g is forced (`own_levelcurve.txt`, twice).
  - The diagonal pairing is -c^2/6 (`own_diagonal.txt`).
  - At g = d and g = -c the first-layer equations in the five profile monomials have coefficient rank 3, and 2
    without the constant column, so they are inconsistent (`own_axis2.txt`; the lane's 38 = 0).
  - The axial witness is identical to the lane's (`compare_witness.txt`).
  - In the branches away from the g-family (`critical_faces.md` lines 35-45), the affine branch has first-order
    determinant (r - 1)^2 (r + 1)^6 / (...), with r = 16U - 1. On the stationary branch, the second-order
    c-coefficients contain 1818 d^3 - 25 d h_F. That is impossible at a generic position prime, where d is
    transcendental over the constants. This reading is mine; the check ended before its author wrote it up
    (`own_branches.txt`).
  - All 22 cited lane commands rerun with exit 0 (`critical/rerun/TIMES*.txt`).
- **Missing for accepted in outline.** A line-by-line read of the valuation argument: the divisions before
  reduction to residue, the fractional orders, uniformity in ramification (`critical_continuation.md`,
  `critical_axis_obstruction.md`). The sub-agent was cut off by an outage before writing its reading.

**C8. No logarithmically regular polar prime with stationary centre at h_F != 0** (`stationary_wall.md`,
`wall_exceptional.md`, `wall_irr_second.md`).

- **Statement** (`result.md`, Polar exclusions 2). Uniformly in profiles and residue dimension:
  - on the square-root wall (centre 1, B = conj((Tz)^2)), D_0 B = 0;
  - at B = 1, 4 the first transverse layer excludes the three equilibria;
  - elsewhere L = 2, P = 1, and the first layer leaves B = 2 or an irreducible quintic;
  - the second layer forces beta^2 = 0 on both.

  With the first part, a logarithmically regular polar prime at h_F != 0 has a varying centre and exact
  square-root spin.
- **Grade.** CLAIM; the decisive computations are reproduced in an independent engine.
- **Checked by this review** (`review/cont/wall/`). The engine `own_engine.py`, a Frenet face and Taylor engine,
  shares only the raw rows with the lane.
  - The wall determinant is -B(B - 4)(B - 1) (`own_face.txt`), the missing recomputation of the first review's
    verdict 5. The linear factor forces L = 2, P = 1; the quadratic factor gives the unit ideal over Q(B).
  - At (B, L) = (1, 2), (4, 2), (4, 4/3), the first transverse layer is the unit ideal with the guard, for all rows
    and for the six rows (`own_exc.txt`, `own_layers_exc.txt`). Without H40 it is not; H40 is needed.
  - At L = 2 the first layer kills 9B^2 - 40B - 32. It leaves B = 2 and the quintic, each with a seven-dimensional
    solution set in the first-layer unknowns and the profiles (`own_layers_strata*.txt`).
  - The second layer, with one logarithm, gives the unit ideal with the guard on B = 2 and on the quintic, over
    Q(A) (`own_layers_second_*.txt`).
  - Its first extraction (`own_transverse.py`) read a row's face at the stationary values. That shifted the window,
    so it was replaced by `own_layers.py` (faces from generic jets). Only the latter counts.
  - The lane's raw audit reruns identical to `wall_exceptional_audit.txt` (`wall/rerun/audit.out`).
- **Missing for accepted in outline.** A line-by-line read of D_0 B = 0 and of the Taylor flow at arbitrary
  ramification (`stationary_wall.md`). The sub-agent was cut off before writing it. Also an own check of the last
  logarithmic resonance (`own_bounded_affine.txt` is a start, not a reading).

**C9. Initial forms (`invariant_bounds.md`).**

- **Grade.** CLAIM, incidental.
- **Rerun.** `invariant_xi_exact.py` gives an identical transcript: in(D^n Xi_4) = (v/d)(1/(8td))^n P at every
  profile.
- **Meaning.** At this weight vector the initial-form method cannot separate the Xi tower. This is a useful negative
  result.

**C10. The five documentation fixes of the first review: all done.**

- `irregular_ties_checked.txt`: 42 triples through e = 23.
- `proj6_projective.md`, lines 44 and 49: the conormal command and its constant -1536.
- `proj6_linear_*.txt`: no L6 lines.
- `irregular_fast_plane.txt`: regenerated.
- `proj6_surfaces.md`, line 75: the heading now says "Real corollary of the complex result proved below".

### Errors and overstatements

No mathematical error found in what was checked. One placement point:

- **The invariant section tests read as level-six results.**
  - Where:
    - `result.md`, "Dimension measurements", the third table row and the paragraph after it;
    - `torus_level6.md`, "Two projection tests" (title "Two-dimensional position projections ...", inside a
      level-six report).
  - The lane lists the equations it used (G, three quartic rows, D^2 Xi, ..., D^8 Xi) and does not claim level six is
    needed. But nothing says that it is not, and the result sits under level six.
  - Correct statement: "The invariant part on both sections is empty already with G and D^2 Xi, ..., D^8 Xi (level
    five); on the product section the Xi_4 tower alone suffices. The level-six rows are not needed there. The
    level-six measurement on a five-dimensional section is TP21/TP37."

### Relation to the graph

- **The level-six rows: a new trust-base fact (Exporters and engines).** Proposed text:

  > **Level-6 near-axis rows: M126's engine with the sextupole (X78 brief's `export_L6.py`).** The nine rows
  > L6_W13, L6_W22, L6_W31 ((W - w)_4 at zeta zb^3, zeta^2 zb^2, zeta^3 zb) and L6_H05, ..., L6_H50 ((H - h)_5).
  > c_6 is eliminated (coefficient -60 i conj(K)^2), and h is taken to order 5 from (D), with new constants h_FFFFF
  > and the quartic n of log w.
  >
  > Output: `swarm/X78/scratch/res_L6.json` (not in git). `swarm/X78/brief/export_L6.py` regenerates it in about
  > 140 s with sha256 c691f0f3... (`brief/export_L6.txt`, `level6_regeneration.txt`, cluster jobs TP21/TP37).
  >
  > Status: proved (exact | no referee grade: the referee's own check, as for [c0286807]).
  >
  > Evidence:
  > - Exact agreement (rational real and imaginary parts) with an independent engine written from the definitions:
  >   X73's referee's `swarm/X73/review/indep_engine.py`, raised to transverse degree 6 by X78's continuation
  >   referee (`swarm/X78/review/cont/indep_engine6.py`, logs in `swarm/X78/review/cont/logs/`).
  > - It agrees at nine random general axes on all nine rows, and on C3 and the twelve level-4/5 rows.
  > - c_6 comes out as -60 i conj(K)^2 (M126 Lemma 4.2).
  > - Negative controls: perturbing h_FFGGG changes exactly the six L6_H rows; perturbing h_FFGG changes exactly
  >   the five L5_H and six L6_H rows.
  >
  > Tools: [c0286807], [64f35a61].

- **[4033d044] (R5): new evidence at generic constants.** This is the main graph item of the continuation. Proposed
  note:

  > **Sampled sections at one random profile (X78 continuation and its referee; CLAIM).**
  >
  > Setting: delta = 1, lower constants (21788, 6888, 19272, 13681, 21986, 33157, 57281), modulo 65521 and 65537.
  > The level-5 invariant equations G = 0 and D^k Xi_4 = 0 (2 <= k <= 8) have no common zero, without the guard
  > g_a g_b != 0:
  > - on the section t = 7633, c = 44486 (a, d, u, v, e free);
  > - on t = 7633, cd = 44486 * 52806 (a, c, u, v, e free). There D^k Xi_4 = 0 (1 <= k <= 8) alone suffice.
  >
  > By X75 (CLAIM), a transcendental closure has t nonconstant and a position image of dimension >= 2, so its
  > (t, c) or (t, cd) projection is dominant. At this profile it can therefore exist only if a sample point lies in
  > the exceptional set of that projection.
  >
  > The same holds at the profile with omega_G = l_FG = 0 (as at P*), the other five constants unchanged.
  >
  > This is evidence for (T), hence (R5), at generic constants, and at generic constants with omega_G = l_FG = 0. There is no
  > probability bound at these primes, and nothing about exceptional constants (compare P* [42a45e8c] at level 4).
  >
  > Files: `swarm/X78/torus_level6.md`, `swarm/X78/REVIEW.md` (addendum, verdict C2).

- **[4033d044]: level six on the first-derivative locus.** Proposed second note:

  > **Level 6 on V(G) = {D Phi_5 = 0} (X78 continuation).** On the fixed-w0 chart:
  > - V(G) has three-dimensional components dominating the positions. On them Psi is nonzero, where Psi is the
  >   level-6 obstruction, the first-order component (DN)(A,A,B,B) of D Phi_6. The evidence: the fibre over a
  >   position point has 1226 guarded points, at two rational profiles and two primes, and every one of them lifts to
  >   characteristic 0 (accepted in outline).
  > - At delta = 1, the profile above and p = 2013265921, three random position fibres of V(G, Psi) are empty. If a
  >   component dominated (t, c, d), this would have probability <= 4.2e-9. Grade: accepted in outline as a
  >   probability statement; CLAIM as evidence for characteristic 0. With the dominance of threefolds (X78), this
  >   excludes threefold closures at that profile and prime at the same level.
  > - The full level-6 first-derivative locus V(G, Psi, N_u, N_v, Dh5) on the guarded chart is empty on t = 7633,
  >   cd = 44486 * 52806 at 65521 and 65537 (cluster TP21/TP37; CLAIM).
  >
  > Rows: the level-6 engine fact.

- **Missing (a) of [4033d044]: is dim {D Phi = 0} = 1 at all constants?**
  - At level five, on the fixed-w0 chart and at the sampled profiles, no: V(G) has three-dimensional components (C4).
  - The count becomes favourable only with level six: eight first-derivative equations on the sevenfold. TP21/TP37
    are consistent with it, and open question 2 asks for it.
- **The first review's proposed note "Transcendental closures (X75, X78)"** (not merged yet). Replace two bullets:
  - "At p = 1 with bounded center ... g = d - c, c' = d' = 1/8. Grade: CLAIM." becomes: "**At p = 1 with bounded
    centre there is no such prime** at a generic position prime of a dominant threefold, at every profile and
    ramification (X78 continuation). Grade: CLAIM; the decisive computations are reproduced in the referee's own
    engine (REVIEW addendum, C7)."
  - "At h_F != 0, a logarithmically regular polar prime has exact square-root poles ..." gets the addition: "and its
    centre is not stationary (X78 continuation; CLAIM, decisive computations reproduced in the referee's own engine,
    REVIEW addendum, C8)."
- **Nothing in the graph is contradicted.**

### Open questions

1. **A probability bound for surfaces at the sampled profile.** Repeat C6's protocol with r = 2 on the coordinate
   projections (t, c) and (t, d). One of them dominates, since t is nonconstant and c, d cannot both be algebraic
   over C(t). Use G and D^2 Xi, ..., D^8 Xi at a 31-bit prime. Each empty draw contributes a factor
   5 (D^5 - 1)/(p - 1), with D the largest global degree. How many draws give a useful bound?
2. **Does V(G, D Phi_6), without Lie prolongations, have dimension <= 1 at generic constants?** Then level six would
   decide (T) without towers. TP21/TP37 exclude only components dominating (t, cd).
3. **Where is the exceptional set of profiles for the level-5 invariant sections, and what is its degree?** It is a
   proper closed set at delta = 1 (C2), not yet located.
4. **The p = 1 classification without a generic position prime.** C7 assumes a generic position prime of a
   dominant threefold. Surfaces remain.
5. **The varying-centre square-root wall at h_F != 0** (C8 leaves only this, with Riccati dynamics), and h_F = 0
   (first review, open question 3).
6. **Intermediate centres 0 < -v(x) < 1 at p = 1, and the supercritical tie** (first review, open questions 4 and
   5). The continuation did not address them.

### What it answers

- **The brief's order.** The continuation was asked (first review, Next steps) for:
  - the documentation fixes: done (C10);
  - level six as a count, capped at 60 minutes: done, in about 2 h with cluster help;
  - the g-family: done (C7);
  - the stationary square-root wall: done (C8).

  It kept that order and ended with about 1 h 50 unused, with the (t, c) first-derivative locus untested at level six.
- **Level six as a count.**
  - The answers, all at sampled profiles:
    - Psi != 0 on V(G) (C4);
    - V(G) has three-dimensional components;
    - V(G, Psi) does not dominate the positions (C6);
    - V(G, D Phi_6) does not dominate (t, cd) (C1).
  - The decisive sampled statement for (T), that the invariant part is empty on both sections, does not need level
    six (C2). Level six was not the missing filter at generic constants: the Lie towers of level five already empty
    the sections.
- **At generic constants the evidence now is:**
  - X64's level-four (t, cd) fibre;
  - X78's two level-five sections at two primes, also with omega_G = l_FG = 0;
  - the threefold probability bound.

  Together: no transcendental closure at generic constants, unless sample points fall on exceptional sets. This is
  CLAIM-level evidence for (T) and (R5) at generic constants.
- **Where a counterexample can still live:**
  - (a) at exceptional constants: a proper Zariski-closed set of profiles at delta = 1, not yet located. P* shows
    that such sets carry real structure at level 4. There only the uniform local analysis applies.
    - That analysis now excludes, at a generic position prime of a dominant threefold: constant-centre regular polar
      primes (first review, 3), p = 1 with bounded centre (C7), and the stationary wall at h_F != 0 (C8); the last
      two are CLAIM.
    - Left: varying-centre walls, h_F = 0, intermediate centres, the supercritical tie, surfaces and irregular
      primes.
  - (b) at the sampled profile, only on exceptional sets of the tested projections (surfaces). Threefolds are
    excluded with probability 1 - 4.2e-9 at p = 2013265921.
  - (c) on the strata K Kb = 0 and one-sided Q = 0, outside the lane.
- **Premise.** The level-six count was the right next step and the continuation answered it. It also showed,
  without saying so, that the hard part of (T) is uniformity in the constants, not the generic case. Generic
  sections are cheap with Lie towers: about a minute each, at most 1.3 GB. A brief for (T) should now aim at
  exceptional constants: their location, or arguments uniform in the constants.
- **For (N).** Nothing new is proved: (R5) still needs (T) at all constants. The generic-constant evidence is
  stronger, and quantified for threefolds.

### Tools and techniques

- **The level-six independent engine** (`review/cont/indep_engine6.py`).
  - It is the second engine for any level-six claim: about 30 s per axis, exact.
  - Level seven is the same change again: chi_7, h to order 6, the quintic of log w.
- **Lie towers on sampled sections.** G and D^k Xi up to k = 8 empty a five-dimensional section in about a minute
  at under 1.3 GB. The eight first-derivative equations alone need 14 GB on the cluster. For sampled tests of
  invariant loci, towers are the cheap filter.
- **Balancing with the existing inverse** (`torus_guard.py`). Rows are rewritten with powers of the Rabinowitsch
  inverse and the torus relation to lower their degrees to 14, with exact back-substitution as the check. This took
  the eight-equation section from no answer (SL21/SL37, over 112 GB) to 14 GB.
- **The dominance probability bound** (`sample_dominance.md`). It turns empty random fibres at a 31-bit prime into
  a quantified exclusion of dominant components at one profile. It extends to r = 2 (open question 1).
- **The initial-form obstruction** (`invariant_bounds.md`). At the weight vector found there, every iterate of the
  Xi tower keeps one initial factor at every profile, so this tropical route cannot certify (T).
- **The referee's own critical-scale and wall engines** (`review/cont/critical/own_rows.py`,
  `review/cont/wall/own_engine.py`). Each builds the polar layers from the raw rows only. They are reusable for the
  remaining polar cases: varying centre, intermediate centres.

### Important

1. **The level-six rows are now confirmed by an independent engine.** The proposed trust-base fact should be
   merged: every level-six claim rests on it (X78 and its brief).
2. **The invariant sections are level-five statements** (C2). The graph should record them as evidence for (T) and
   (R5) at generic constants, including generic ones with omega_G = l_FG = 0, not as level-six results.
3. **TP21/TP37 are read correctly** (UNIT, sound). SL21/SL37 have no answer and need no resubmission: TP21/TP37
   replace them.
4. **C7 and C8 stay CLAIM**, with their computations reproduced in independent engines. The line-by-line reading
   of the two valuation arguments is the missing step for accepted in outline; the outages cut it off.
5. **Nothing in the graph is contradicted.**

### Next steps

1. **(T) with a probability bound at one profile** (open question 1). Workstation, a few hours:
   - generate the global G and D^k Xi rows at a 31-bit prime;
   - draw m random (t, c) and m random (t, d) points;
   - solve each five-variable section (about a minute, at most 2 GB).

   Together with C6 this gives (T) at that profile with a stated error.
2. **Exceptional constants**, the real remaining question for (R5). Two routes:
   - the uniform local programme, with the cases left after C7 and C8 (varying-centre wall, h_F = 0, intermediate
     centres);
   - a line of profiles lambda_0 + s lambda_1, s symbolic, on the (t, c) section with D^k Xi (six variables,
     cluster). The eliminant in s lists the exceptional profiles on that line. Each can then be tested at level six
     with the confirmed rows.
3. **Constants with omega_G = l_FG = 0, the setting of P*.** The quantified version of C2 (next step 1) at a random
   such profile is cheap. It is the closest generic test to P*'s constants, and it may bear on (N_sigma) [7f470209].
4. **A short reading task for C7 and C8** (about 1 h for a referee): the valuation arguments of
   `critical_continuation.md` and `stationary_wall.md`, with the computations already reproduced here.

### Reproduction (this addendum)

My runs used a `git archive` copy of HEAD as `$W` (with `swarm/X78/scratch/res_L6.json` regenerated), cores 12-15,
`swarm/sw run X78`, msolve `-g 1 -l 44 --threads 2`. Scripts are in `review/cont/scripts/` and need `W` and `REPO`
set.

| Command | Output | Time | For |
|---|---|---|---|
| `review/cont/indep_engine6.py <seed> 18 [neg\|neg5]`, seeds 1-9 | `review/cont/logs/indep6_*.txt` | 21-36 s each | the level-six rows |
| `scripts/gen_tp.sh` (`torus_level6.py p full --guard --balanced-guard`) | `runs/sections/gen_tp_*.out` | 16 s, 0.56 GB | TP21/TP37 input hashes |
| `scripts/batch2.sh` (`line_ideal.py ... --extra Psi,Nu,Nv --weight 4`) | `runs/lane_reruns/summary.txt` | 20 s | SL21/SL37 input hashes |
| `scripts/sections.sh`, `batch1b.sh` (`torus_level6.py p hybrid\|five\|tower --top 8 [--section coordinate]`) | `runs/sections/` | 37-96 s per solve | C2 |
| `scripts/batch3.sh` (`torus_level6_sym.py p five --top 8`, omega_G = l_FG = 0) | `runs/symmetric/` | 38-49 s per solve | C2, symmetric |
| `scripts/batch2.sh` (`fibre_four`, coord4, line_four a = 462, `line6_scalar_audit.py`, `proj6_audit.py`) | `runs/lane_reruns/` | 1-62 s | C3, C4, C5 |
| `sample_dominance.py measure` | `runs/lane_reruns/sample_dominance_measure.txt` | 112 s | C6 |
| `invariant_xi_exact.py` | identical to `invariant_xi_exact.txt` | 1 s | C9 |
| `review/cont/critical/*.py`, `rerun.sh` | `review/cont/critical/*.txt`, `rerun/` | 1-145 s each | C7 |
| `review/cont/wall/*.py`, `rerun.sh` | `review/cont/wall/*.txt`, `rerun/` | 13-60 s each | C8 |

The two tower runs on the coordinate section were killed at the 2 GB cap and not repeated. They are not needed: the
level-five runs on that section are unit.

## Addendum 2026-12-04: reading of the valuation arguments behind C7 and C8

Referee of the reading task (addendum 2026-12-03, Next steps 4), the precondition of P3 in `rounds/R16/STRATEGY.md`.

- **Read line by line:**
  - for C7: `critical_continuation.md`, `critical_axis_first.md`, `critical_axis_obstruction.md`, `critical_faces.md`
    (all of it except the weight bookkeeping of lines 16-25, which the continuation referee's own engine reproduces
    layer by layer, `compare_lane.txt`), and in `critical_psi.md` the lift and the division;
  - for C8: `stationary_wall.md`, `wall_exceptional.md`, `wall_irr_second.md`, and the parts they cite:
    `bounded_speed_divisor.md` lines 93-107 (the Taylor homomorphism) and `logarithmic_unbounded.md` lines 76-88
    (the wall faces).
- **Checked against the text:** `critical_affine.txt`, `critical_axial.txt`, `critical_second.txt`,
  `critical_curve_certificate.txt`, `wall_order_one.txt`, and the continuation referee's own-engine logs in
  `review/cont/critical/` and `review/cont/wall/`.
- **Two new own-engine runs** (that referee's engines, raw rows only) for the two steps that had none. Cores 4-7, at
  most 2 GB. Scripts and logs in `review/read/`. Nothing committed; the graph is unchanged.

**Summary.**

- **Neither valuation argument has a gap or an error.**
  - Every division is by the actual element t (or T), and it comes after a polynomial identity in the actual
    bounded coordinates.
  - No step expands around residues or assumes integer orders. That makes both arguments independent of ramification
    and of fractional displacement orders.
- **The two steps without an own-engine check now have one.**
  - The reflected stationary branch U = Z = 0 of the critical classification (the lane says "by reflection")
    gives the mirror image: x = 32cV - 10c - 4d at first order, and h_F = 1818c^2/25 at second order. That is
    impossible, since c is transcendental over C.
  - The stationary wall at a free amplitude: the first transverse layer is the unit ideal over Q(A). Its elimination
    ideal in Q[A] is (A^2 - 2) times the lane's quintic in B = A^2. So the exceptional amplitudes are exactly the
    lane's, and each of them was checked before.
- **Grades.**
  - C7: ACCEPTED.
  - C8: ACCEPTED, as the statement on the square-root wall.
  - Its consequence for all logarithmically regular polar primes at h_F != 0 still rests on verdict 5 (CLAIM), which
    puts the prime on the wall.
  - Verdict 6 of the first review (the bounded-centre classification at p = 1) is a part of C7 and goes up with it.

### C7: the reading

The setting:

- S is a threefold of [29f45d4d] that is generically finite over the positions (t, c, d).
- v is a prime over the generic point of t = 0, normalized v(t) = 1, so the residues of c, d are algebraically
  independent over C.
- x is in O, and p = 1: U = Ec and V = Ed lie in O, and not both lie in m.

The steps:

1. **E = tD preserves O and m** (`critical_faces.md` line 3). The one-line reason is correct. In full:
   - Et/t = 2t(c + d - x) lies in tO.
   - After an étale extension, t = π^e exactly, so Eπ/π = Et/(et) lies in tO.
   - O is unramified over C(c, d)[π]_(π), and E maps that ring into O. A derivation of an unramified base into O
     extends uniquely, so E(O) ⊂ O and E(πO) ⊂ πO.

   This step uses that S is generically finite over the positions; on a larger S, p = 1 alone would not give it. Then
   Z = EU is bounded, and x' = 0 because Ex = tDx lies in tO.
2. **Taylor polynomials in t** (lines 29-33).
   - C3 and the trace are solved for EV and EZ with unit pivots. Every row becomes a polynomial in t, c, d, x, U, V,
     Z, 1/c, 1/d.
   - Every truncation holds modulo t^n O, the ideal of the actual element t, not modulo a power of m. This makes the
     whole argument independent of the ramification (line 35 says so explicitly).
3. **The normal-minor lemma** (lines 35, 45, 64-68).
   - The statement: suppose the rows vanish on a leading component, and a 2x2 minor of their differentials in the
     normals is a unit. Then the normals lie in tO. On the double component the same holds for L and n^2.
   - The proof is correct. If the least valuation μ were below v(t), every other term would have valuation above μ:
     tC, the quadratic terms in the normals, t times a normal and t^2, and on the double component L^2, Ln and n^3.
     That contradicts the unit minor.
   - v(n) = 1/2 is allowed. After division by t the remainder lies in m, so the 3x3 determinants of (A, B, C) vanish
     in residue.
4. **The stationary branch V = 0, 8dZ = U** (lines 35-43). Correct.
   - U - r_0 lies in tO, and the second-order unknowns are actual elements of O.
   - "x is algebraic over C(d)" uses that the residue field has transcendence degree 2, and it is not needed. c' != 0
     and d' = x' = 0 already make c transcendental over C(d, x): in characteristic 0, an element algebraic over the
     constants of a derivation is a constant.
   - I checked the two identities of `critical_second.txt` by hand. The profile group x^2 omega_F + 2x h_F omega_G
     + h_FF enters H40, H41 and H42 in the ratio -12 : 1 : -2. Then:
     - H42 + 2 H41 = 128 (45d^2 + 6dx + x^2 - h_F/2);
     - (H40 + 12 H41) - 5 (H42 + 2 H41) = -256 d (18d + 5x).
5. **The reflected branch U = Z = 0** (line 43): this review's run, see the summary
   (`review/read/own_reflected_branch.txt`, 34 s).
   - The minor gcd is V^2 (8cV - c - d)^2.
   - The second-order pivot is (6c + x)^2 (10c + 4d + x)^3 times a Laurent monomial.
   - Taking d-coefficients and eliminating x gives c (25 h_F - 1818 c^2). That is the mirror image of
     `own_branches.txt`.
6. **The affine branch** (line 45).
   - The normal minors and the first-order 3x3 determinant contain neither x nor the profiles. The determinant is
     (r - 1)^2 (r + 1)^6 / (2^20 c^3 d^2 r^4).
   - So the gcd (r - 1)^2 (r + 1)^2 over Q(c, d) leaves no exceptional residue point: r is algebraic over C(c, d),
     and coprime polynomials over Q(c, d) have no common root in its algebraic closure.
   - r = -1 gives U = V = 0, which p = 1 excludes. r = 1 is the diagonal of the g-family.
7. **The g-family off its crossings** (`critical_continuation.md` lines 12-20). Correct.
   - The minor (c + d)(c - d + g)(c + g)^2(d - g)^2 is a unit exactly off g = d - c, -c, d.
   - J, g and x are residue constants, and c is transcendental over the constant field k_0.
   - d = g(c + g)/((1 - J)c + g) lies in k_0(c). The denominator is nonzero because c is not in k_0.
   - The two determinants vanish identically in an indeterminate c. Their coefficients are polynomials in d, and
     d -> d_∞ = g/(1 - J) as c -> ∞. So the value at c = ∞ is the leading coefficient at d_∞, which forces J = 0.
   - At g = 0, d tends to -1/K != 0, with K = 1/c - 1/d.
8. **The diagonal** (lines 22-33). Correct.
   - Take a polynomial syzygy s over Q(r) of the eleven leading rows. Then Σ s_i c^(-w_i) R_i = t Σ s_i c^(-w_i) q_i
     + O(t^2) is an identity in O, so the pairing lies in tO.
   - The coefficients of s are units because r is transcendental over C. The pairing is -c^2/6 != 0.
   - The level-six Ψ equation (lines 35-39) is a second, independent exclusion; C7 does not need it.
9. **The axial crossings** (`critical_axis_first.md`, `critical_axis_obstruction.md`). Correct.
   - The first division is the same; it gives x = -6d at g = d and x = -6c at g = -c.
   - The second division. From Pv = 0 and Q_j v = P B_j:

     τ^(-1) (τ^(-1) R v - R Σ a_j B_j) = H v - (Σ a_j Q_j)(Σ a_j B_j) + O(τ).

     Every term is a polynomial in actual bounded elements (X = x/c, r, U, V, z, 1/c).
   - c and r are algebraically independent over C, so each power of c gives an equation. r is transcendental, so
     each power of r gives one.
   - 384Y + 728 omega_F - 1473 - 4(96Y + 168 omega_F - 313) - 7(8 omega_F - 37) = 38.

**The case split is complete.** The four branches meet as follows:

- branch 1 with branch 4 at g = d;
- branch 2 with branch 4 at g = -c;
- branch 3 with branch 4 at r = 1, the diagonal;
- every other intersection has U = V = 0.

**C7, grade ACCEPTED.**

- **Statement.** Let S be a threefold of [29f45d4d] that is generically finite over the positions (t, c, d). At a
  prime of S over the generic point of t = 0, x bounded and max(-v(Dc), -v(Dd)) = v(t) cannot hold together.
- **Scope.** Every fixed complex profile, exceptional values included, on the guarded chart, at every ramification
  index.
  - Every final contradiction is either free of the constants (-c^2/6, 38, d_∞ = g) or forces a transcendental to be
    constant (h_F = 1818 d^2/25).
- **Not covered:**
  - x unbounded at p = 1: m = p = 1, and 0 < -v(x) < 1;
  - p > 1;
  - primes whose position residues are dependent: surfaces, and non-generic primes.
- **Evidence:**
  - this reading;
  - every decisive computation in the continuation referee's own engine (addendum 2026-12-03, C7), and the
    reflected branch above;
  - all lane commands rerun identical.

### C8: the reading

1. **The setting** (`stationary_wall.md` lines 1-3). D preserves O and m, h_F != 0, x and l are bounded, and
   T = k^(-1/2) lies in m. Z = Tz is a unit: this is the conclusion of `logarithmic_unbounded.md` (verdict 5, CLAIM),
   used here as a hypothesis. The residue X of x is constant.
   - X^2 = h_F, because Dx = h_F - x^2 + βTZ and βTZ lies in m.
   - D_0 B = B(2P - L), from D(T^2 z^2) = T^2 z^2 (2 Dz/z - l). P is bounded because Dz/z = DZ/Z + l/2.
2. **D_0 B = 0** (lines 5-9). Correct, in any residue dimension.
   - If D_0 B != 0, B is transcendental over C. The residue point satisfies A, C_1, ΔA and ΔC_1, which are
     polynomials over Q in B, L, P. These pass to Q(B), which embeds in the residue field.
   - The profiles enter only the constant term of C. So C_1 = num(ΔC), F and Q are free of them (`own_face.txt`), and
     the computation is uniform in the profiles.
3. **Constant amplitude** (lines 11-17). Correct.
   - The constants of a derivation are algebraically closed in the residue field. So "L is algebraic over the
     residue constants" gives D_0 L = 0 even when B is not in C.
   - I compared the rows at B = 1 and at B = 4 with `own_face.txt`.
4. **The Taylor flow** (lines 21-33; `wall_exceptional.md` lines 12-24; `bounded_speed_divisor.md` lines 93-107).
   Correct.
   - Θ = -2D/l preserves O and m, since L is 2 or 4/3, and ΘT = T. After adjoining U^(1/m) (étale) and a root, T = p^m
     with Θp = p/m.
   - The Taylor map is an injective ring homomorphism into K[[v]][[p]]. It turns Θ into d/dv and sends T to p^m e^v.
     The coefficient field need not commute with Θ, and the argument does not use that it does.
   - The p^0 coefficient of the image of f is Σ v^j Θ_0^j(f-bar)/j!. So the p^0 trajectory is exactly (1, L, Z-bar),
     since X, L and Z-bar are Θ_0-constants (∂Z/Z = P - L/2 = 0).
   - At each p-order: the linearization has constant coefficients. The slope is triangular, with exponent 4/L. For
     (l, Z), adjugates and a Bézout combination give the gcd of the six minors as a scalar operator.
   - All homogeneous exponents have positive real part, and no positive multiple of a noninteger one is an integer.
     So q^1 arises only from T, at p^m, and it is constant in v (no root at 1).
   - At B != 1, 4 at most one noninteger rate occurs. The two quadratic families have nonreal amplitudes
     (B^2 = -1/3) and real ones (B^2 - 6B + 2 = 0), respectively. This agrees with `own_spectrum.txt`.
5. **The first layer.**
   - B = 1, 4: the H40 residuals are nonzero (own: `own_layers_exc.txt`).
   - Free amplitude, L = 2. The lane divides only by constants and by A^2 - 2 and 9A^4 - 40A^2 - 32
     (`wall_order_one.txt`). The remaining rows reduce to the quintic.
   - Own checks:
     - over Q(A) the first layer is the unit ideal (this review, `review/read/own_wall_generic_field.txt`, 16 s);
     - on 9B^2 - 40B - 32 it is the unit ideal;
     - on B = 2 and on the quintic it has a seven-dimensional solution set (`own_layers_strata*.txt`).
   - The elimination ideal in Q[A], with A(A^2 - 1)(A^2 - 4) and β inverted, is generated by
     (A^2 - 2)(80A^10 + 217A^8 - 3096A^6 - 16976A^4 + 66560A^2 + 1536) (this review,
     `review/read/own_wall_generic_elim.txt`, 5 min). That is exactly the lane's exceptional set, found independently
     of its pivots.
6. **The second layer** (`stationary_wall.md` lines 55-66, `wall_irr_second.md`). Correct.
   - B = 2 and the quintic avoid 1, 4, 4/5, B^2 = -1/3 and B^2 - 6B + 2 = 0; the quintic is irreducible of degree 5.
     So the only homogeneous exponent is the slope's 2.
   - q^1 occurs only at p^m, and there it is constant. So q^2 forcing occurs only at p^(2m), and one integration gives
     log degree at most 1. At every other p-order the q^2 coefficient is homogeneous and constant.
   - Dividing the q^j coefficients by p^(jm) gives T-jet coefficients over K((p)), with v = log T up to a constant.
   - The certificate leaves all these coefficients free. It is the unit ideal on both strata (own:
     `own_layers_second_*.txt`).
   - The other route (the rate-2 log rank and X75's `alt1`, lines 41-51) is not needed. I did not read X75's `alt1`.

**C8, grade ACCEPTED (the wall statement).**

- **Statement.** Take a prime over k = ∞ of a fixed-profile level-five invariant variety with h_F != 0, where:
  - D preserves the valuation ring and its maximal ideal;
  - x and Dk/k are bounded;
  - k^(-1/2) z is a unit.

  Then the residue of x is not constant.
- **Scope.** Every profile, residue dimension and ramification index.
  - The stationary-wall node splits by the profile combination h_FF + omega_F + 2 omega_G = 9 - 9B/4 into finitely
    many amplitudes: B = 1, 4, the roots of 9B^2 - 40B - 32, B = 2, and the quintic.
  - Each is closed by transverse order 2.
- **Evidence:**
  - this reading;
  - the continuation referee's own Frenet face and Taylor engine (addendum 2026-12-03, C8), and the two
    free-amplitude runs above;
  - all lane commands rerun identical.
- **The consequence stays CLAIM.** "No logarithmically regular polar prime at h_F != 0 has a stationary centre" needs
  verdict 5 (CLAIM) to put the prime on the wall.

### Errors and overstatements

No error. Two remarks on the text:

- **`critical_faces.md` line 39.** "x is algebraic over C(d)" holds for a threefold but is not needed; see C7, step 4.
  As written the step needs residue transcendence degree 2, and without it the argument works in any residue
  dimension.
- **`stationary_wall.md` lines 41-51.** That route needs the rate-2 log rank and X75's `alt1`. The direct second-order
  certificate (lines 55-66) makes it redundant, and only the latter has an own-engine check.

### Relation to the graph

Updates to [29f45d4d] (bullets in the entry):

- **The bullet "No bounded-centre critical prime at p = 1"** becomes: grade ACCEPTED.
  - Statement and scope as in C7 above.
  - Evidence: X78 REVIEW, addendum 2026-12-04 (the reading, and the reflected branch in
    `swarm/X78/review/read/own_reflected_branch.txt`); addendum 2026-12-03, C7 (own engine
    `swarm/X78/review/cont/critical/`).
  - Drop "Missing for accepted in outline".
  - It supersedes the first review's verdict 6.
- **The bullet "No logarithmically regular polar prime with stationary centre at h_F != 0"** becomes "The stationary
  square-root wall": grade ACCEPTED.
  - Statement as in C8 above.
  - Evidence: X78 REVIEW, addendum 2026-12-04 (the reading, and `swarm/X78/review/read/own_wall_generic_field.txt`,
    `own_wall_generic_elim.txt`);
    addendum 2026-12-03, C8 (`swarm/X78/review/cont/wall/`).
  - Clause (c) of the entry, "the residue of x is not constant" at every logarithmically regular polar prime with
    h_F != 0, stays CLAIM through verdict 5.
- **No graph fact is contradicted.**

### Open questions

1. **C7 without independent position residues.** The C7 proof uses four things:
   - E = tD preserves O and m;
   - the residues of c, d are algebraically independent;
   - x is bounded;
   - Ec or Ed is a unit.

   On a surface, or at a non-generic prime, the second fails and the first may fail. The normal-minor lemma and the
   divided syzygies do not need independence. The level curve at infinity and the extraction of c-powers do. Which
   exclusions survive one algebraic relation between c and d?
2. **The varying-centre wall at h_F != 0.**
   - The wall faces (`logarithmic_unbounded.md` lines 76-88) with X varying, ∂X = h_F - X^2, in the residue unknowns
     B, L, P, X.
   - Does the elimination of C8, step 2 (solve W, M for D_0 L and D_0 P, then generate A, ΔA, C, ΔC), still force
     D_0 B = 0, or a contradiction?
   - This is the first open node of the log-regular branch, and its engines exist (`review/cont/wall/own_face.py`,
     `own_engine.py`).

### What a lane on (T) by the uniform programme (P3) can build on

The precondition stated in STRATEGY P3 ("the one-hour reading ... since the tree builds on them") is now met.

- **Closed nodes, ACCEPTED:**
  - constant centre at a logarithmically regular prime with bounded quadrupoles [a5f03b8f];
  - C7, the generic position prime of a dominant threefold at p = 1 with bounded centre;
  - C8, the stationary square-root wall at h_F != 0.
- **Closed nodes, accepted in outline** (on X75's CLAIM inputs):
  - a threefold dominates the positions, with degree <= 17;
  - p >= 1 at its generic position prime, with m = p only at m = p = 1, omega_F = 4, l_FG = -2 omega_G (verdicts 1, 2,
    4).
- **Reductions that are only CLAIM:**
  - verdict 5: at h_F != 0 a logarithmically regular prime has bounded positions or lies on the square-root wall, and
    the stationary bounded-position case is excluded;
  - X75's velocity-leading field for p > 1.

  A tree that counts the log-regular branch as reduced to the wall rests on verdict 5. Its varying-centre analytic
  continuation (`logarithmic_unbounded.md` lines 49-68) and its jet certificates (`bounded_logs.py`) have not been
  read or recomputed.
- **Open nodes:**
  - the varying-centre wall at h_F != 0;
  - h_F = 0;
  - at p = 1: the polar centres m = p = 1 and 0 < -v(x) < 1;
  - p > 1, including the supercritical tie p - m_+ = 1/2 with omega_F != 4;
  - surfaces and non-generic primes;
  - the strata off the guarded chart.
- **Tools that are now reliable:**
  - the normal-minor lemma (reduced and double components, fractional orders);
  - divided syzygies, once and twice, for crossings and non-reduced components (`review/cont/critical/own_rows.py`,
    `own_axis2.py`);
  - the level curve at infinity, for families with a rational first integral;
  - the Taylor homomorphism with the exponent semigroup and the isolation of q^1;
  - the log-degree bound at the first resonance;
  - the residue elimination with Δ before passing to Q(B).

  All of them work at every ramification index, and on the closed nodes they gave contradictions that do not depend
  on the constants.
- **For P3's heuristic** (constants enter only through finitely many combinations of lowest weight), the two closed
  nodes are the pattern it hopes for:
  - In C7 the constants enter the second axial layer through five profile monomials and Y, and drop out.
  - In C8 they enter through one combination, which fixes the amplitude B. The node splits into finitely many values
    of B, each closed at transverse order <= 2, and on B = 2 and the quintic the first layer leaves a
    seven-dimensional family that the second layer kills.
- **Suggested first moves:**
  - read verdict 5's continuation (the same kind of reading task as this one);
  - then the varying-centre wall (open question 2), as the first node beyond depth 1.

### Important

1. **C7 and C8 (the wall statement) are ACCEPTED.** The graph bullets of [29f45d4d] should be updated (text above).
   Clause (c) stays CLAIM through verdict 5.
2. **The log-regular branch of P3's tree rests on verdict 5 (CLAIM).** That is the next reading.
3. **No error, and no graph fact contradicted.**

### Reproduction (this addendum)

From the repository root, `env REPO=$PWD SW_CORES=4-7 SW_MEM_GB=2 swarm/sw run X78 <script>`. Both scripts import
the continuation referee's engines (`review/cont/critical/own_rows.py`, `review/cont/wall/own_engine.py`), which read
only `swarm/X64/lane/polys/C3.txt` and `swarm/X73/brief/res_L45.json`.

| Command | Output | Time | For |
|---|---|---|---|
| `swarm/X78/review/read/own_reflected_branch.py` | `review/read/own_reflected_branch.txt` | 34 s, 0.1 GB | C7, reflected branch |
| `swarm/X78/review/read/own_wall_generic.py field` | `review/read/own_wall_generic_field.txt` | 16 s, 0.25 GB | C8, free amplitude |
| `swarm/X78/review/read/own_wall_generic.py elim` | `review/read/own_wall_generic_elim.txt` | 5 min, 0.25 GB | C8, exceptional amplitudes |

## Addendum 2026-12-04 (second): reading of verdict 5

Referee of the next reading task of the 2026-12-04 addendum (Important 2, "Suggested first moves"): verdict 5, so
that a lane on (T) by the uniform programme (`rounds/R16/STRATEGY.md`, P3) knows whether the log-regular branch is
reduced to the square-root wall.

- **Read line by line:**
  - `bounded_speed_divisor.md`, all 76 lines;
  - `logarithmic_unbounded.md` lines 1-70, the whole proof of the theorem, with the varying-centre continuation
    (lines 49-68). Lines 72-74 (a corollary on surfaces) were read in outline; lines 76-88 were read for C8;
  - the inputs they use: X75's position-divisor proposition (`swarm/X75/regular_position_prime.md` lines 24-109,
    with its elliptic step redone by hand) and X75's bounded-spin proposition (`swarm/X75/alt1.md` lines 11-84,
    ACCEPTED in X75 REVIEW, verdict 5).
- **Own engine for every computation of verdict 5** (scripts and logs in `review/v5/`). It shares only the raw rows
  with the lane (`swarm/X64/lane/polys/C3.txt`, `swarm/X73/brief/res_L45.json`, read by the loader of
  `review/cont/wall/own_engine.py`). The Laurent arithmetic and the Frenet dictionary are new. I re-derived the
  dictionary from level 2 of `swarm/X64/lane/polys/README.md`; it reproduces D x = h_F - x^2 + beta t z.
  - `own_logjets.py`: the polynomial-log jet certificates;
  - `own_v5_faces.py`: every exact face, linearization and elimination of the two proofs.
- **Reruns:** the five lane commands give identical transcripts (`review/v5/rerun/TIMES.txt`, each under 4 s).
- Cores 4-7, at most 2 GB. Nothing committed; the graph is unchanged.

**Summary.**

- **Verdict 5 has no gap and no error.** One step of the varying-centre continuation is stated too briefly: on a
  varying baseline the slope is coupled to the new l-coefficient. The conclusion does not change (Errors 1).
- **Every computation is reproduced in the own engine, with the lane's numbers.** This includes:
  - the three jet certificates (unit ideal over Q, lift multiplied back);
  - the linearization table;
  - the square-root faces and the cubic -3 b_d^3;
  - the x-pole top term -T^(-6) x^6/4;
  - the faces for 1 < w <= 2 and their eliminations, with the resultant gcds X^2 and X^20;
  - the sub-square-root spin part (-8X^2 + 10XL - 3L^2) z;
  - the trace X Dz - D^2 z on the varying baseline L = 2X.
- **Grades.** Verdict 5(a) ACCEPTED; verdict 5(b) ACCEPTED.
- **Consequences.**
  - Together with C8 (addendum 2026-12-04), clause (c) of [29f45d4d] is ACCEPTED in full.
  - The log-regular branch at h_F != 0 reduces, ACCEPTED, to a single node: the square-root wall with a varying
    centre.

### The reading of (a), `bounded_speed_divisor.md`

1. **The stationary baseline (line 7).**
   - X75's proposition with constant X gives h_F = X^2 and res(c + d) in {0, X/2}. After X = 1 that means
     R = res l = 2(X - res(c+d)) in {2, 1}.
   - At R = 1 the spin residue is constant, because P - 35W/4 = -z + constant there. Own: P_z - 35 W_z/4 = -1 at
     R = 1.
   - At R = 2, h_FF = 9 - omega_F - 2 omega_G. Own: the C face at x = 1, l = 2.
2. **The time change and the cover (line 9).**
   - E = -2D/l preserves O and m, since l is a unit (R = 1, 2).
   - Write t = pi^m U. Adjoining U^(1/m) is étale, and p = (pi U^(1/m))^(1/2) is a uniformizer of the next
     extension, with p^(2m) = t, T = ±p^m and Ep = p/m. E extends uniquely and preserves both valuation rings and
     their maximal ideals.
3. **The Taylor homomorphism (lines 11-20).**
   - T(f) = sum v^j E^j f / j! is a ring homomorphism O -> K[[p]][[v]], by Leibniz. It is injective, since its v^0
     coefficient is f.
   - It intertwines E with d/dv and sends T to p^m e^v.
   - The coefficient field need not commute with E, and nothing uses that it does.
4. **Exponent bounds (lines 22-39).**
   - At each p-order the new coefficients solve the T^0 linearization about the p^0 trajectory, in triangular
     order:
     - the slope, for x_n;
     - C and N, for l_n. Own: these are free of spin at T^0;
     - the trace, for z_n. Own: it is affine in spin at T^0, with a constant-coefficient operator on the baseline.
   - On the constant baseline the slope has no l_n term, since X' = 0.
   - Every new coefficient is an exponential polynomial over K with rational exponents.
   - **R = 1.** The normalized rows are polynomials in T^2 (own: every raw row has a single parity in the number of
     factors T^(±1)). The only homogeneous mode is r = 4, from the slope: C and N have no common root, and neither
     have W and P. So every positive p-order carries only positive even q-exponents.
   - **R = 2.** The exponents are integers, bounded below by 0, 0, -1 for x, l, z:
     - the only homogeneous spin modes are the common roots 0, -1 of W_z and P_z;
     - the Laurent bounds give forcings >= 0 for the slope, C and N, and >= -1 for the trace.
5. **The q^(-1) spin (lines 41-47).**
   - The q^0 coefficients of x, l, Z = T z lie in K[v][[p]]. Taking q^0 commutes with products, because all three
     have q-exponents >= 0. The q^0 coefficients obey the T^0 faces of the Z-normalized rows.
   - B = [q^0] Z has p-order >= m, since T = p^m q. Let b_d be its first nonzero coefficient. Then:
     - C forces L - 2 = O(p^(2d)) and [p^(2d)](L - 2) = 3 b_d^2/2;
     - the odd trace forces B' = O(p^(3d));
     - at p^(3d), P - 35W/4 has no linear part. Only b_d^3 and b_d [p^(2d)]L contribute, since every other
       product has higher order. The result is -3 b_d^3 != 0.
6. **L = 2 and odd exponents (line 49).** At the least odd exponent every equation is homogeneous, with symbol
   j + d/dv. That symbol is invertible on polynomials.
7. **Polynomial-log jets (lines 51-67).**
   - Regrouping q^(2j) into u^j = p^(2mj) q^(2j) gives coefficients in K((p))[Lambda]. The log degree is bounded by
     floor(j/j*) at every p-order, by an induction on j that runs p-order by p-order.
   - The degree bounds hold:
     - the slope operator 2 - Rj - R d/dLambda is invertible except at j*, where one integration of a constant
       forcing adds one log;
     - C and N have coprime symbols (at R = 1, u^3 the C symbol vanishes at r = 6, and the N row is used there);
     - the trace has a nonzero scalar term for j > 0;
     - floor is superadditive.
   - The case split is complete:
     - R = 1, resonant log force != 0: certificate `bounded_logs.py 1 3`;
     - R = 1, resonant log force = 0: constant coefficients, X75 `alt1_jets.py 1 3`;
     - R = 2, leading spin affine and nonconstant: certificate `--affine-zero`;
     - R = 2, constant leading spin z0 != 0 (the resonant force is beta^2 z0): certificate `bounded_logs.py 2 2`;
     - R = 2, z0 = 0: X75 `alt1_jets.py 2 3`.
   - The unit identities hold over Q in free unknowns, so they hold over K((p)).

### The reading of (b), `logarithmic_unbounded.md`

1. **x is bounded (line 9), at every h.**
   - Substitute z = k(Dx - h + x^2) in C3. Every monomial then has T-exponent >= -6 and x-jet degree <= 6, and
     -T^(-6) x^6/4 is the only monomial at both extremes (own).
   - Under log regularity v(D^j x) >= v(x). So that monomial strictly dominates at any pole of x.
2. **1 < w <= 2 (lines 11-37).**
   - The layers are as stated (own): C (-2,2), W (0,3), P (1,5), N (1,4), and at w = 2 one extra layer
     (i+2, j+1) each.
   - The lane's test "the interior face is the intersection of the two endpoint faces" is a complete proof. The
     weight line of that layer meets the concave minimum at w = 1 and w = 2, hence on all of [1, 2], and it is the
     only layer that does so inside.
   - All residue identities reproduce (own):
     - -4C - 2W = 13XP - 5X^2 + h + 5B;
     - the L-coefficient of the C face is (40B - 7X^2 + 4h)/(13X);
     - the P3 face at B = 0, and its values at h = X^2 and at h = 0;
     - the exceptional quartic 6265X^4 - 2168X^2 h + 976h^2;
     - the resultant gcds X^2 at h = 1 and X^20 at h = 0.
   - The resultant step is valid, since each resultant is a polynomial combination of its two arguments.
   - Scope: w = 2 is excluded at every h. The interval 1 < w < 2 is excluded at h != 0, and at h = 0 when X != 0.
3. **0 < w < 1 (lines 39-49).**
   - The normalized C and N have spin-free T^0 layers and spin degree <= 2j at t^j. So their residue equations are
     X75's leading pair:
     - the elliptic step (S_0 varies => h = 0) was redone by hand;
     - so S_0 is constant, with X constant and S_0 in {0, X/2}, or X varying and S_0 = 0.
   - The re-expressed rows carry p^((2m-2a)j) at t^j, with 0 < a < m.
   - The p^0 spin part of P - 35W/4 is -(4X - 3L)(2X - L) z at general jets (own). It excludes L = X, so L = 2X.
   - Constant X: the speed-two proof applies, with B = p^(m-a)[q^(-1)] z-hat of positive p-order.
4. **The varying-centre continuation (lines 51-68).**
   - **The p^0 trajectory.** X^2 = h + C q^2, with C != 0 since X varies, and z-hat_0 = A + B_0 X/q. Own: on
     l = 2x, with all l-jets equal to 2 D^k x, the trace's spin part is X Dz - D^2 z, and P - 35W/4 has none.
   - **The embedding.** The coefficients generate a countably generated field over Q. Embedding it in C over the
     profiles is injective and keeps every identity at every order.
   - **Along the path.** Slope, C and trace form a linear system with unit leading coefficients X, -L/4 and -X^2.
     Own: C contains l only through l and Dl, with Dl/2. So the formal series are the Taylor series of the analytic
     solutions with the same initial data, and the other rows continue by analytic continuation.
   - **At q = 0.**
     - The singular point is regular singular, with indicial roots 2, 3 and 0, -1.
     - The solutions are convergent Laurent series with log polynomials and integral exponents, bounded below by
       0, 0, -1.
     - The q^0 coefficients lie in C[log q][[p]] and take the values 1, 2, 0 at p = 0. They obey the same Z-faces,
       with d/dv replaced by d/d log q.
     - The cubic removes q^(-1). So B_0 = 0 and the baseline is even in q (X(q)), or constant (z-hat_0 = A). The
       odd-exponent step therefore applies unchanged.
     - The u-jets have coefficients in C((p)), and the three certificates apply.
   - Correct, apart from Errors 1.
5. **Bounded z** is finished by (a) and verdict 3. Hence w = 1 (line 70).

### Own engine (`review/v5/`)

| Check | Own result | Lane |
|---|---|---|
| `own_logjets.py 1 3 log` | unit over Q, lift I*A = 1; 51 equations, 30 unknowns, guard b * (log coefficient of x_2) | `bounded_logs_1.txt` |
| `own_logjets.py 2 2 log` | unit over Q, lift I*A = 1; 51 equations, guard b * (log coefficient of x_1) | `bounded_logs_2.txt` |
| `own_logjets.py 2 1 affine` | unit over Q, lift I*A = 1; 38 equations, guard b * zlin | `bounded_logs_affine.txt` |
| faces, bounded spin | C, N spin-free; W, P affine in spin; C uses only l, Dl (with Dl/2); the table at R = 1, 2 exactly; R = 2 trace z1 - z2 + constant | `speed_corner.txt` |
| faces, Z-variables | first layers T^-4, T^-3, T^-4, T^-3; faces free of profiles and beta at hFF = 9 - omF - 2 omG; C, N even and W, P odd in B; (3 - r)/2, r(1 - r), ratio 35/4; -9/4; cubics 15/4 and -3 | `speed_corner.txt` |
| x-pole | min T-exponent -6, max x-degree 6, joint part -x0^6/4 | `logarithmic_faces.txt` |
| w-faces and eliminations | all layers and identities of (b), step 2; sub-root spin part; gcds X^2, X^20 | `logarithmic_faces.txt` |
| parity | every raw row has one T-parity | (line 37) |

How the certificates were built:

- The ansatz has free polynomial coefficients of the proof's log degrees, and the slope is imposed as equations.
- Each row's window starts at its generic face.
  - That face was computed with free x-jets and again with the slope substituted; both give
    C3 -4, W11 -2, W30 -3, W31 -3, H30 -3, H31 -1, H40 -4, H41 -2.
  - So the coefficients of u^j enter a row only at T-exponent >= face + 2j, and the window is exact. A rerun with
    the ansatz one order longer gives the identical equations.
- The constant-coefficient complement (X75 `alt1_jets.py 1 3`, `2 3`) is ACCEPTED in X75 REVIEW, verdict 5, with
  that referee's own engine (mod two primes, through t^6 = u^3). It is not needed again for the grade.
  - My direct std of it in the own engine (`own_logjets.py 1 3 const`, `2 3 const`) exceeded the 1.5 GB watchdog,
    over Q and mod 32003.
  - A greedy linear pre-elimination (`--pivot`) produced equations of up to 10^5 terms, and I stopped it.
  - These runs are unfinished, not results. Their logs were not kept.

### Verdicts

**5(a), ACCEPTED.**

- **Statement.** Take a prime over t = 1/k = 0 of a level-five invariant variety. Assume:
  - D preserves the valuation ring and its maximal ideal;
  - c and d are bounded;
  - h_F != 0.

  Then the residue X of x is not constant.
- **Scope.** Every fixed complex profile, w0 != 0, every residue dimension and ramification index.
- **Evidence:** the reading above; own engine for every computation (`review/v5/`); lane reruns identical; inputs
  ACCEPTED (X75 verdict 5; X75's leading pair, re-derived in verdict 3).

**5(b), ACCEPTED.**

- **Statement.** Same prime and hypotheses on D, at h_F != 0. Then:
  - x and l = Dk/k are bounded;
  - z = 2(c - d) - beta t has exactly the pole order of sqrt(k);
  - equivalently, c + d is bounded and c, d have poles of order exactly sqrt(k), with opposite leading
    coefficients.
- **Scope.** As in 5(a).
- **Evidence:** as for 5(a).

**By-products at h_F = 0** (the same computations, ACCEPTED). At every log-regular polar prime:

- x and Dk/k are bounded;
- the spin pole order w is at most 2, and w = 2 is impossible;
- 1 < w < 2 forces the residue X = 0.

**The corollary on surfaces (lines 72-74): CLAIM, incidental.** It was read in outline, with no gap seen.

### Errors and overstatements

1. **`logarithmic_unbounded.md` line 60.** "The three linearized equations ... can be chosen as the slope, C, and
   the trace, in that order. Against the time-dependent baseline L = 2X, the slope operator on its unknown is
   X(2 - q d/dq)."
   - On a varying baseline the linearized slope also contains -(l_n/2) q dX/dq, and q dX/dq = C q^2/X != 0. So
     the slope and C form a coupled 2x2 first-order system for (x_n, l_n); they are not solved in order.
   - Correct statement: slope and C form a linear first-order system with leading coefficients X and -L/4, both
     units along the path. At q = 0 the coupling vanishes to order q^2, so the system is regular singular, with a
     triangular leading matrix and indicial roots 2, 3. Its solutions are convergent Laurent-log series with
     integral exponents, and the lower bound 0 holds.
   - The rest of the continuation is unchanged.
2. **This review, addendum 2026-12-04, C8 step 4 and "Read line by line".** These cite
   "`bounded_speed_divisor.md` lines 93-107". The file has 76 lines. The Taylor homomorphism is lines 9-20, the
   exponent bounds lines 22-39.

### Relation to the graph

In [29f45d4d], the bullet "[CLAIM] Stationary center at h_F != 0 and the square-root spin ...; No logarithmically
regular polar prime with stationary centre at h_F != 0 ..." becomes:

- **[ACCEPTED] Logarithmically regular polar primes at h_F != 0** (X78 verdicts 5(a), 5(b) and C8).
  - **Statement.** Take a prime over k = infinity of a fixed-profile level-five invariant variety. Assume D
    preserves the valuation ring and its maximal ideal, and h_F != 0. Then:
    - (i) x and Dk/k are bounded, and z = 2(c - d) - beta t has exactly the pole order of sqrt(k). So c + d is
      bounded, and c, d have poles of order sqrt(k) with opposite leading coefficients;
    - (ii) the residue of x is not constant. By (i), the prime lies on the square-root wall, where C8 excludes a
      constant residue.
  - **At h_F = 0:** x and Dk/k are bounded; z has no pole of the order of k; a spin pole order strictly between
    sqrt(k) and k forces the residue of x to vanish.
  - **Scope.** Every fixed complex profile, w0 != 0, every residue dimension and ramification index.
  - **Evidence.**
    - X78 REVIEW, addendum 2026-12-04 (second): the line-by-line reading; the own engine
      `swarm/X78/review/v5/own_logjets.py` (`own_logjets_1_3_log.txt`, `own_logjets_2_2_log.txt`,
      `own_logjets_2_1_affine.txt`) and `own_v5_faces.py` (`own_v5_faces_*.txt`); the lane reruns
      (`review/v5/rerun/`).
    - X78 REVIEW, addendum 2026-12-04 (C8).
  - **Covers:** (c).
  - **Remaining in this branch:** the square-root wall with varying centre (open question 1 below).
  - Drop "Missing for accepted in outline".

No graph fact is contradicted. The ACCEPTED fact [a5f03b8f] (verdict 3) is an input of (b), for bounded z.

### Open questions

1. **The square-root wall with varying centre at h_F != 0.**
   - This is the only open node of the log-regular branch at h_F != 0.
   - The question: is there a log-regular polar prime at h_F != 0 with x and Dk/k bounded, Z = T z a unit and X
     nonconstant?
   - The residue system:
     - unknowns X, B = Z^2, L, P;
     - partial X = h - X^2 and partial B = B(2P - L);
     - the faces of `logarithmic_unbounded.md` lines 76-88, with X varying.
   - Does C8's elimination (solve W and M for partial L and partial P, then A, Delta A, C, Delta C) force
     partial B = 0, or a contradiction? (Addendum 2026-12-04, open question 2.)
2. **h_F = 0 at log-regular primes.** Open:
   - X = 0 with 1 < w < 2;
   - 0 < w < 1;
   - the wall w = 1;
   - bounded positions with X = 0.

   Verdict 3 makes X constant for bounded positions, and h = 0 then gives X = 0.

### What it answers

- **The task's question.** Yes: the log-regular branch at h_F != 0 is reduced, ACCEPTED, to the square-root wall.
  With C8 it is reduced to the varying-centre wall alone. A P3 tree may count this node as closed except for that
  one child.
- **For P3's heuristic.** The node behaves as P3 hopes:
  - the constants enter only through h_F, scaled to 1, and at R = 2 through h_FF + omega_F + 2 omega_G = 9;
  - the square-root faces are free of every other profile and of beta;
  - the certificates are uniform in the remaining profiles.

### Tools and techniques

- **The varying-centre continuation** (`logarithmic_unbounded.md` lines 51-68), now checked. It turns a varying
  residue trajectory into a stationary limit:
  - embed the countably generated coefficient field in C;
  - continue the p-order linear ODEs from the ordinary point q = 1 to the regular singular point q = 0, where the
    centre tends to ±sqrt(h);
  - take q^0 coefficients there.

  It needs a p^0 trajectory that is explicitly integrable, with a regular singular limit. On the varying-centre wall
  the residue flow is not integrable in closed form: dX/dv = -2(h - X^2)/L with L unknown. So it is not a direct
  tool for open question 1, but it is the natural first idea there.
- **Exact windows from free-jet faces.** If a row's generic face is the same with free x-jets as with the slope
  substituted, then the u^j coefficients enter only from face + 2j on. That proves the truncation exact without
  numerical checks. `own_logjets.py` builds and decides each certificate in about 10 s and 0.5 GB, and is reusable
  for the wall nodes.

### Important

1. **Verdict 5(a) and 5(b) are ACCEPTED.**
   - Together with C8, clause (c) of [29f45d4d] is ACCEPTED (proposed text above).
   - The log-regular branch at h_F != 0 is reduced to the varying-centre square-root wall.
2. **No error.**
   - One imprecision: the slope is coupled to l on a varying baseline (Errors 1). It does not affect the result.
   - One wrong line citation in this review's 2026-12-04 addendum (Errors 2).

### Next steps

1. **The varying-centre square-root wall** (open question 1). It is the first node beyond depth 1 of P3's tree in
   this branch.
   - Engines: `review/cont/wall/own_face.py` and `own_engine.py` for the faces; `review/v5/own_logjets.py` for
     transverse jets.
   - The C8 elimination with X varying is a short computation and should come first.
2. **Enter the h_F = 0 by-products** (verdict 5 above) as nodes of P3's tree, next to open question 2.

### Reproduction (this addendum)

From the repository root, `env SW_CORES=4-7 SW_MEM_GB=2 swarm/sw run X78 <script> <args>`, or all of it with
`REPO=$PWD swarm/X78/review/v5/rerun.sh`.

| Command | Output | Time | For |
|---|---|---|---|
| `review/v5/own_logjets.py 1 3 log --trunc 1` | `review/v5/own_logjets_1_3_log.txt` | 10 s | certificate, R = 1 |
| `review/v5/own_logjets.py 2 2 log --trunc 1` | `review/v5/own_logjets_2_2_log.txt` | 10 s | certificate, R = 2 |
| `review/v5/own_logjets.py 2 1 affine --trunc 1` | `review/v5/own_logjets_2_1_affine.txt` | 8 s | certificate, affine spin |
| `review/v5/own_v5_faces.py bounded` | `review/v5/own_v5_faces_bounded.txt` | 1 s | table, sub-root, varying trace |
| `review/v5/own_v5_faces.py sqrt` | `review/v5/own_v5_faces_sqrt.txt` | 3 s | Laurent bounds, cubic |
| `review/v5/own_v5_faces.py xpole` | `review/v5/own_v5_faces_xpole.txt` | 1 s | x bounded |
| `review/v5/own_v5_faces.py wfaces` | `review/v5/own_v5_faces_wfaces.txt` | 3 s | 1 < w <= 2 |
| `review/v5/own_v5_faces.py parity` | `review/v5/own_v5_faces_parity.txt` | 1 s | even T-powers |
| `review/v5/rerun.sh` | `review/v5/rerun/TIMES.txt` | 30 s | lane reruns |

## Addendum 2026-12-05: late check of verdicts 1 and 4, and what (T)'s threefold half at h_F != 0 uses of results 5 and 6

Late check of single results (rules/REFEREE.md, "Checking a cluster result", last paragraph). The task:

- verdicts 1 and 4: the items listed there as "Missing for ACCEPTED", now that X75's inputs to them are ACCEPTED by
  X88's review (`swarm/X88/REVIEW.md`);
- whether (T)'s threefold half at h_F != 0 (the tree of X84 and X86) uses X78's results 5 and 6, graded CLAIM in the
  first review, or only X84's and X86's treatment of those nodes.

- **Read:**
  - `swarm/X88/REVIEW.md`, verdicts 1, 2, 5, 6 and 7 (the new grades of the inputs);
  - line by line, the parts the first review read only in outline: `irregular_position.md` lines 84-183 (the case
    m = p, the slope table, the support test, p > 1) and all 53 lines of `irregular_ties.md`;
  - `swarm/X75/regular_position_prime.md` lines 1-23, the corollary used for p = 0. The proof of the proposition
    (lines 24-109) was read line by line in the addendum 2026-12-04 (second);
  - for the second question:
    - `swarm/X83/tree.md`;
    - X84 `REVIEW.md`, `REVIEW_2.md`, and `REVIEW_3.md` with its addenda 1 and 2;
    - X86 `REVIEW_1.md` and `REVIEW.md`;
    - every link to X78 in the proof files of X84 and X86.
- **Own engine** (`review/late/`). It covers every computation that the first review listed as missing, and the
  parts it read in outline. The code is new. It shares with the lane only these inputs:
  - the raw rows `swarm/X64/lane/polys/C3.txt` and `swarm/X73/brief/res_L45.json`;
  - for the support test and for p >= 1:
    - the flow exports Q_2, Qb_2, Im(Qb Q_3) and Xi of `swarm/X64/lane/r4_exact.json`. These agree coefficientwise
      with X88's own derivation (X88 REVIEW, verdict 7);
    - the X88 referee's velocity faces `swarm/X88/review/own_boundary_3.json`, which come from the raw rows only,
      with no X75 or X78 code.
  - I re-derived the dictionary from level 2 of `swarm/X64/lane/polys/README.md`:
    - a = g/K, b = gb/Kb, c = Q Kb/K, d = Qb K/Kb, k = K Kb;
    - Dt/t = 2(c + d) - a - b and Da = h_F - a^2 - 2c(b - a).

    Both the Bishop section (K = 1) and the Frenet section (K = Kb = sqrt(k)) are built from it.
  - Lane code is imported only for comparisons: `own_frenet.py --compare-lane`, and the parsing of the lane's
    transcript in `own_oneposition.py`.
- **Rerun.** `review/late/rerun.sh` reruns all 15 own commands on HEAD. Every transcript is the same apart from
  timing lines (`review/late/rerun/TIMES.txt`, about 2 min in all).
- Cores 0-7, at most 3 GB, every run through `swarm/sw run X78`. Nothing was committed, and the graph is unchanged.

**Summary.**

- **Verdict 1: ACCEPTED.**
  - X88 verdicts 2 and 6 (ACCEPTED) supply its two X75 inputs.
  - The own engine recomputes, with the lane's values:
    - the coefficients -108 c d delta (stationary curve) and -108 R delta (active directions);
    - the unit ideal of the five one-position polynomials, together with the polynomials themselves.
- **Verdict 4: ACCEPTED.**
  - X88 verdicts 5 and 6 (ACCEPTED) supply the degree bound 23 and the velocity-leading field.
  - Every computation is now reproduced in the own engine:
    - the m = p axial expansion;
    - the whole slope table: 2393 identities, all primitive triples with e <= 23;
    - the three tie lines with the M chain, the half wall and the corner;
    - the support inequalities;
    - the m = p = 1 face;
    - the p > 1 bases and factorizations.
  - The parts read in outline before are now read line by line. No gap and no error.
- **The second question.** The threefold half at h_F != 0 does not use result 5. It uses result 6 only in its final
  form C7, which has been ACCEPTED since the addendum 2026-12-04 and supersedes verdict 6. In detail:
  - **C7** closes the node (G, p = 1, m <= 0) of X83's tree. X84 and X86 do not treat that node. Their proof files
    cite only `irregular_position.md` and `irregular_jets.py` from X78, that is, verdict 4 and its rows.
  - **Result 5** concerns logarithmically regular primes, the R rows. A threefold needs only the G rows, at a generic
    position prime selected through verdict 1 (X83 `tree.md` line 25).
    - Result 5 enters (T) only through the surface half: X84 REVIEW verdict 1 uses X83's R exclusion, which uses
      5(b), C8 and X83's wall.
    - 5(a) and 5(b) are ACCEPTED anyway (addendum 2026-12-04, second).
  - The other X78 inputs of the threefold half are:
    - verdict 1, to select the prime;
    - verdict 4, for the G rows p < 1 and m = p > 0, and for the conic reduction at p > 1.

    Both are ACCEPTED here.
- **Consequence for (T) at h_F != 0.** X84 REVIEW_3, addendum 2, lists what the threefold tree at h_F != 0 rests on:
  dim S <= 3, X78's reduction and three local items.
  - The first two are now ACCEPTED: dim S <= 3 by X88 verdict 1, X78's reduction by this addendum.
  - Below ACCEPTED remain only the three local items, all accepted in outline:
    - X84 REVIEW_3 verdict 5: the stationary conic at 1 < p < 2 off region I, with the ratios of its addendum 1;
    - X86 REVIEW_1 verdict 11: the open second factor 4hr + h + r = 0 at K_0 = 0;
    - X86 REVIEW_1 verdict 12: the exceptional fibre 2r^2 + 11r - 3 = 0 at K_0 = 0.
  - A late check of these three items is running beside this one (the referee of X84 and X86). I did not read its
    output.
- **The graph is behind the reviews** (Important 1).

### Verdict 1: the missing items

The first review (line 84) listed:

- X75 verdict 9 upgraded;
- an own recomputation of -108 c d delta and -108 R delta, and of the unit ideal of the five one-position
  polynomials.

1. **The X75 inputs, now ACCEPTED by X88.**
   - "Lower-dimensional images were excluded by X75" (line 57) is now X88 verdict 2, dim S <= 2 dim B, ACCEPTED. A
     threefold therefore has a position image of dimension at least two.
   - The velocity-boundary classification is X88 verdict 6, ACCEPTED at every complex profile, h_F = 0 and
     omega_F = 4 included:
     - the two conics eta = u(u+v) and eta = -v(u+v) at a = 0;
     - at a = 1, the ideal (3(U+V) - 4G, 2E - (U-V), UV), which gives the two isolated directions.

     This is exactly what `proj6_surfaces.md` uses.
   - Verdict 1 has no other external input.
2. **The stationary curve** (`own_stationary.py`, omega_F = 4).
   - Own setting:
     - c and d are functions of q, and D = y E_t + W E_q;
     - W = 2(c+d) - delta g(c-d)/(2q) + (3(c+d) + 2Hg)/(20qt) + C_0 x;
     - Dy follows from level two.
   - C3 has y-degree 1. Its y-coefficient is (c d/x^4) times the lane's Euler form (exact quotient).
   - W11/i has y-degree 2. Its y^2 coefficient has x-powers -4, 0, 1, 4, and [y^2 x^4] = -108 c d delta.
   - H03 has [y^3 x^12] = 9 c d delta.
3. **The active isolated directions** (`own_active.py`).
   - Own setting:
     - q = R + C/t, c = q/d and omega_F = 4 + 24C;
     - W = W_-8 x^-8 + W_-4 x^-4 + W_0 + W_1 x, with arbitrary coefficients and their E_d-jets.
   - The y^2 coefficient of C3 vanishes. The y coefficient is (rho(8 W_t - 2W) + B_d)/x^4, and B_d equals the lane's
     B exactly.
   - W11/i has [y^2 x^4] = -108 R delta, with x-powers -12, -8, -4, -3, 0, 1, 4.
   - H03 has [y^3 x^12] = 9 R delta.
4. **The one-position case** (`own_oneposition.py`).
   - Own setting: c(t) with jets H_j, and d, y, w. Dw is solved from C3, with pivot 8c/t.
   - Own weighted degrees, with weights 1, 1, 2 for d, y, w:
     - Dt <= 1, Dd <= 2, Dy <= 2 and Dw <= 3;
     - Q_j has degree j, and Qb_j has degree j + 1.
   - The top components of the exact rows have degrees W11 4, H03 5, H30 5, W12 6 and W21 6. Each is a
     (t, c)-monomial times a polynomial in H_1, H_2, z that is free of delta and of every profile.
   - At r = 0 each top component equals the lane's polynomial (ratio 1).
   - The Groebner basis over Q (sympy) is [1]. It is still [1] with any one of the five rows dropped.
   - The cylinder step (`proj6_surfaces.md` line 115) uses X75's `position_cylinder.txt`. Own values:
     - [w^2] W11/i = 64c(2H_1 + 1), which is the lane's 64(c + 2c_1);
     - at H_1 = -1/2, the top coefficient of [w y^0] is -392 c d^2;
     - [w^0 y^0] has d-degree 4 and [w y^0] has d-degree 2.
5. **The product case** was re-derived in the first review, in the own Bishop engine (`review/product_case.py`).
6. **Logic.** The first review read the whole argument. Nothing in this check changes that reading.

**Verdict 1, grade ACCEPTED.**

- **Statement.** At every choice of the complex profiles and w0 != 0, a level-five D-invariant threefold S with
  t c d != 0 and t nonconstant projects dominantly to (t, c, d).
- **Scope.** Every complex profile, including h_F = 0 and omega_F = 4. The proof excludes:
  - position images of dimension at most one, by X88 verdict 2;
  - each of the four kinds of two-dimensional image (first review, line 50).
- **Evidence:**
  - the first review: the reading, the reruns and the product case;
  - this addendum: the own stationary, active and one-position computations;
  - X88 verdicts 2 and 6.

### Verdict 4: the missing items

The first review (line 222) listed an own recomputation of the m = p axial expansion and of the tie table, and the
X75 inputs upgraded. Beyond that list, two things were not done:

- the case m = p, the tie table and the support checks were read only in outline;
- `irregular_ties.md` (tie lines, half wall, corner), the support test and the p > 1 bases had reruns but no own
  computation.

All of this is done here.

1. **Inputs.**
   - **The degree bound 23** limits the ramification denominators. It is X88 verdict 5, ACCEPTED (21 at
     omega_F = 4).
   - **The velocity-leading field and the boundary at a = 0 and a = 1** are used for p > 1. They are X88 verdict 6,
     ACCEPTED.
   - **p = 0** rests on X75 `regular_position_prime.md`.
     - Lines 10-18: if the three rates are bounded, pi, c and d are local coordinates at a general point of the
       divisor, and D is regular and tangent there.
     - The proposition, in the sharp form read in the addendum 2026-12-04 (second), then gives one of two cases:
       - the residue S_0 of c + d is 0;
       - X is constant, so X^2 = h_F, and S_0 = X/2.

       In both cases S_0 is algebraic over C.
     - The residues of c and d are algebraically independent at a generic position prime, a contradiction.
     - This is correct.
   - **x bounded with 0 < p < 1** was re-derived in the first review's own mu-lambda engine, with its logic read
     line by line.
2. **The rows** (`own_frenet.py`). The own normalized Frenet rows C, W, W_30 and W_31 come from the raw rows.
   - The section is K = Kb = 1/T with T^2 = t, and:
     - P_0 = (s+y)/2, Pb_0 = (s-y)/2, P_{j+1} = (D ± 2(beta t - y)) P_j;
     - Dt = 2t(s - x) and Dx = h_F - x^2 + 2 beta t y - beta^2 t^2.
   - They equal the lane's rows (X75 `alt1_faces`, through `irregular_jets.py`) term for term: 31, 88, 610 and 559
     terms. Every check below uses the own rows.
3. **m = p forces omega_F = 4** (`own_support.py` (1)).
   - The t^0 part of C is F - s_1, with F = (4 - o)x^2 - 3xs - 2 h_F omega_G x + 5h_F - h_FF.
   - Every t^k term with k >= 1 has x-degree plus jet order at most 2.
   - So (4 - o)x^2 is the only term at order -2p (line 86).
4. **m = p < 1: the axial expansion** (`own_axial.py`).
   - Own substitution:
     - n = 1/x, L = tx, E = nD;
     - Dn = 1 - h n^2 - 2 beta y n^3 L + beta^2 n^4 L^2;
     - E(n^i L^j) = n^i L^j ((i - j) Dn + j(2ns - 2));
     - Z_{k+1} = (E - k Dn) Z_k.
   - With omega_F symbolic, the only negative power in nC is (4 - omega_F)/n.
   - At omega_F = 4: A_00 = -3s - 2 h_F omega_G and B_00 = 2z + 2 beta(l_GG + omega_G^2). These are the lane's
     constant terms -A - 3s - 2hg and -2B + 4z + 4 beta(l_GG + g^2), solved.
   - The diagonal holds through total degree 2: nC = -A + (higher) and n^2 W = -2B + (higher). So A and B are
     unique, degree by degree.
   - n^3 P has no constant term. Its linear part is (-8s - 6 h_F omega_G) n + (-720s - 480 h_F omega_G) L, the
     lane's.
   - **Logic (line 98).**
     - For p != 1/2, one linear term dominates and makes s-bar algebraic over C.
     - For p = 1/2, let R = res(L/n) = -(8 s-bar + 6hg)/(720 s-bar + 480hg). Then E-bar log R = -4 and
       E-bar s-bar = -3 s-bar - 2hg.
     - Since s-bar is transcendental, (-3 s-bar - 2hg) R'(s-bar) = -4 R(s-bar) must hold as an identity of rational
       functions. It fails at s-bar = infinity: the left side tends to 0 and the right side to 4/90.
     - Correct, hg = 0 included (there R = -1/90 is constant).
5. **m = p > 1** (`own_support.py` (2) and (4)).
   - **The support test.** I applied it with my own code to the exported data in the Bishop section. Q_2, Qb_2,
     Im(Qb Q_3), L5_W12 and L5_W21 satisfy q - q_* >= d - d_*, with a unique q_* at the top degree. Xi and H03 fail
     at omega_F = 4, as the lane says; they are not used.
   - **The faces.** The X88 referee's faces of W12 and W21 at prolongation orders 0 and 1, in the chart a = 1 with
     G = 0, have reduced basis [e^2, u - e, v + e] over Q (e = eta).
     - So u/a, v/a and eta/a^2 all tend to 0.
     - The lane's basis, Z - 2H, U, H^2 in U = (u+v)/a, Z = (u-v)/a, H = eta/a^2, has the same radical.
     - Orders 0 alone do not give a zero-dimensional ideal, so the first derivatives are needed, as the lane says.
   - **Logic (lines 100-110).** The residue derivation of D/a kills c-bar, d-bar and the finite residue extension,
     while (D/a) log(t^p a) tends to -2p - 1. Correct. The tame root extension is harmless.
6. **m = p = 1** (`own_support.py` (3)).
   - Substitute a = r/t, u = Ua, v = Va, eta = B a^2 in the flow export. At the minimal t-order -3 the Xi face is
     -2r^3(l_FG + 2 omega_G), so l_FG = -2 omega_G.
   - The field EU, EV, EH and the first integral of `irregular_wall_one.py` are not part of verdict 4 and were not
     recomputed.
7. **The slope table for 0 < m < p < 1** (`own_ties.py`).
   - Own substitution, derived from Dt and Dx:
     - E xi/xi = (2/e)(xi^j s - xi^(j-i) X);
     - EX = (2i/e) xi^j s X - (1 + 2i/e) xi^(j-i) X^2 + xi^(j+i) h + 2 beta xi^(j+i+e) y - beta^2 xi^(j+i+2e);
     - Z_{k+1} = (E - kj E xi/xi) Z_k.
   - The check covers every primitive triple 0 < i < j < e <= 23, with omega_F both symbolic and 4 when 2i <= j.
     - The whole first coefficient of xi^(3j) P equals the sum the table selects, and every earlier order vanishes.
     - 305 identities for e = 3-12 and 2088 for e = 13-23, with the lane's count for each e.
   - **The diagonal.** A perturbation of A at order k changes xi^j C by -dA at order k and nothing below it.
     Likewise, a perturbation of B changes xi^(2j) W by -2 dB. Checked:
     - on 283 rays (e <= 12), four orders each;
     - on 52 rays (e <= 8), every order from 0 to the cap.

     So the solved A and B are unique.
   - **Logic (lines 117-152).**
     - At o = 4, or when 2i < j, the maximality of p gives A-bar = B-bar = 0 and Z-bar != 0.
     - o != 4 forces 2i <= j. The case 2i = j already fails on row 1 alone, since m < 1/2.
     - Rows 2-5 are nonzero, since s-bar is transcendental and X-bar, Z-bar != 0.
     - The comparison of orders gives the three lines and m = 1/2.
     - Correct.
8. **The tie exclusions** (`own_tiederiv.py lines 23`).
   - Apply E to the exact equation xi^(3j - j_0) P = 0, and reduce the first coefficient by the leading P relation.
     For all primitive triples with e <= 23:
     - o != 4, p = m + 1/2: 170 X^4 (o - 4)^2, on 41 triples;
     - o = 4, m > 1/2: 32640 X^5 (2H + 3s)/151, on 42 triples;
     - o = 4, m < 1/2: -2 X^3 H, on 42 triples.
   - At H = 0 the M chain follows. Its first coefficient is 4 beta X^3 C, and after C = 0 it is 4 beta X^2 T. After
     T = 0:
     - for 3m <= 1, the residue has y-derivative 8Xs (29 triples);
     - for 3m > 1, it is 44 beta X^4 L, and after L = 0 it is 4X^2 Z (43H + 55s) (13 triples).
   - **Logic, read.**
     - On the lines, E-bar kills X-bar, s-bar and Z-bar, and E-bar y-bar = Z-bar != 0. So y-bar is transcendental
       over the field generated by X-bar, s-bar, Z-bar and the constants.
     - C, T and L are conditions on profile constants alone. So imposing them in the whole row before taking the
       next coefficient is legitimate.
     - beta != 0, since w0 != 0.
     - Correct.
9. **The half wall m = 1/2, o = 4** (`own_tiederiv.py half`). The check covers every even e <= 22 and every
   p in (1/2, 1). It gives:
   - below 3/4, 20 cases: X(3H + 4s)(13H + 16s)/(60(2H + 3s));
   - above 3/4, 20 cases: 3744 Z^2/22801;
   - at 3/4, one case: 2X^3((32640T^2 + 365T - 2)H + (48960T^2 + 1008T)s)/(151T + 2), with T = X^2.

   All three are as in the lane.
10. **The corner (4, 3, 2)** (`own_tiederiv.py corner`).
    - P_0 = 0, and P_1, P_2 are as in `irregular_ties.md`.
    - Substituting s from P_1 into P_2 gives -10 H T^2 (728T + 11)/(340T + 7).
    - At H = 0, P_1 forces T = -7/340. There the s-coefficient of P_2 is 21924/1445 != 0, and the H-coefficient of
      P_1 is 1469/340 != 0.
    - So the lane's case analysis (lines 39-43) is correct.
11. **p > 1 with m < p: the conic classification** (`own_support.py` (2) and (5)).
    - The general-o inequality 2(q - q_* + d_* - d) + a_0 >= 0 holds in the same five rows (own code).
    - On a = 0 the X88 referee's W12 and W21 faces are -48(u + 3v) C_1 C_2 and 48(3u + v) C_1 C_2, with
      C_1 = -eta + u(u+v) and C_2 = eta + v(u+v). This is the lane's factorization, and it is free of G.
    - By the maximality of p, (U, V) != (0, 0), so C_1 C_2 = 0. The residues therefore lie on one of X88's two
      conics, where X88 verdict 6 gives the field.
    - Lines 170-177 add that the residue dynamics on c and Q have constant coefficients. The argument compares the
      simple poles of dlog c with the multiple pole of dQ. I read it, and it is correct; it is not part of the
      verdict.

**Verdict 4, grade ACCEPTED.**

- **Statement.** As in the first review (line 176). Let a fixed-profile level-five threefold dominate the positions.
  At a prime over the generic point of t = 0:
  - p >= 1;
  - m = p > 0 forces m = p = 1, omega_F = 4 and l_FG = -2 omega_G;
  - for p > 1, outside the tie p - m_+ = 1/2 with omega_F != 4, the residues obey X75's plane field on one of the
    two conics.
- **Scope.** Every fixed complex profile, at every ramification index allowed by X88's bound 23.
- **Inputs:**
  - X88 verdicts 5 and 6, ACCEPTED;
  - X75's proposition, for p = 0 (read in the addendum 2026-12-04, second);
  - the mu-lambda case (first review).
- **Evidence:**
  - the first review: the mu-lambda engine, the reading of the cases p <= 1/2, 1/2 < p < 1 and p = 2/3, and the
    reruns;
  - this addendum: the reading of `irregular_position.md` lines 84-183 and of `irregular_ties.md`, and the own
    engine for every computation.

**Verdict 2** (degree 17) was not part of the task and stays accepted in outline. Nothing uses it: see the first
review's note to verdict 2. The tie check runs on X88's bound 23.

### The second question: results 5 and 6 in (T)'s threefold half at h_F != 0

- **Which rows a threefold needs.**
  - dim S <= 3 (X88 verdict 1) splits (T) into a threefold half and a surface half.
  - A threefold dominates the positions (verdict 1). So it has primes over the generic point of t = 0, and X83's G
    rows alone decide it (`tree.md` line 25).
  - The R rows (logarithmically regular primes) and the I row (dependent positions) are needed only for surfaces and
    for non-generic primes.
- **Each G node and its X78 input:**

| Node (X83 `tree.md`) | X78 input | Grade of the X78 input | Treatment by X84/X86 |
|---|---|---|---|
| p < 1 | verdict 4 | ACCEPTED (this addendum) | none needed |
| p = 1, m <= 0 | C7 (the final form of result 6) | ACCEPTED (addendum 2026-12-04) | none |
| p = 1, 0 < m < 1 | the rows of `irregular_position.md` only | - | X84 `intermediate.md` and X86 (X84 REVIEW_3 verdict 6; X86 REVIEW_1, REVIEW) |
| m = p > 0 | verdict 4: only m = p = 1, omega_F = 4, l_FG = -2 omega_G remains | ACCEPTED | X84 `maximal.md` (X84 REVIEW verdict 2) |
| p > 1, m < p | verdict 4: conic reduction and the tie | ACCEPTED | X84 (`fast.md`, `tie.md`, `region_I.md`, `outer_faces.md`, `speed_faces.md`; REVIEW, REVIEW_2, REVIEW_3) |

- **How this was checked.**
  - The links to X78 in the proof files of X84 and X86:
    - `fast.md`, `maximal.md` and `tie.md` cite `irregular_position.md`, that is, verdict 4;
    - `projection.md` cites `irregular_jets.py`, that is, the rows.
    - None cites `critical_faces.md`, `critical_continuation.md`, `bounded_speed_divisor.md` or
      `logarithmic_unbounded.md`.
  - X84 `surface.md` uses C7's computations, but that belongs to the surface half.
  - At p = 1, 0 < m < 1, X83 `tree.md` line 36 records that C7's divided rows do not continue. X84 and X86 work
    there with their own engines.
- **Answer.**
  - **Result 6** (verdict 6, `critical_faces.md`) enters the threefold half only as part of C7, at the node
    p = 1, m <= 0. C7 is ACCEPTED, supersedes verdict 6, and is X78's own treatment. It is not X84's or X86's.
  - **Result 5** (verdicts 5(a) and 5(b)) is not used by the threefold half. It enters (T) only through the surface
    half: X84 REVIEW verdict 1 uses X83's R exclusion, which uses 5(b), C8 and X83's wall. It is ACCEPTED anyway
    (addendum 2026-12-04, second).
  - So the threefold half rests on ACCEPTED X78 results only (verdicts 1 and 4, and C7), together with X84's and
    X86's own treatment of the remaining G nodes.

### Errors and overstatements

1. **This review, verdict 1, "Missing for ACCEPTED" (line 87).** It attributes the coefficients -108 c d delta and
   -108 R delta to `proj6_active.py`. Only -108 R delta is there. -108 c d delta belongs to the stationary curve: it
   is printed (as -108 i c d delta in W11) by `proj6_stationary.py` in `proj6_stationary.txt`.
2. **This review, verdict 4, "Missing for ACCEPTED" (lines 222-226).** The list was incomplete. An ACCEPTED grade
   also needed:
   - a line-by-line reading of the case m = p, the slope table and the support test, which had been read in outline
     (line 211);
   - own computations for `irregular_ties.md` (tie lines, M chain, half wall, corner), for the support test, and for
     the m = p = 1 and p > 1 faces.

   All are done in this addendum.
3. No error in the lane's files.
   - `irregular_position.md` line 108 states the p > 1 basis in coordinates other than the X88 faces. The radical is
     the same (item 5 above).

### Relation to the graph

In [29f45d4d], the second evidence block (covers "(b) except the last clause") becomes two blocks:

- **[ACCEPTED] Verdicts 1 and 4.**
  - level "exact", grade "ACCEPTED".
  - verdict: "Every threefold dominates the positions ... (X78 REVIEW, verdict 1; ACCEPTED in the addendum
    2026-12-05); The generic pole of a threefold: p >= 1; m = p > 0 forces m = p = 1, omega_F = 4,
    l_FG = -2 omega_G; for p > 1 outside the tie p - m_+ = 1/2 with omega_F != 4 the residues lie on one of the two
    velocity conics (X78 REVIEW, verdict 4; ACCEPTED in the addendum 2026-12-05)".
  - verdict_refs: "swarm/X78/REVIEW.md#1. Every threefold dominates", "swarm/X78/REVIEW.md#4. The generic pole of a
    threefold", "swarm/X78/REVIEW.md#Addendum 2026-12-05".
  - covers: "(b) except the last clause (bounded centre) and the degree bound 17".
  - note: "Inputs ACCEPTED in X88 REVIEW: dim S <= 2 dim B (verdict 2), degree <= 23 (verdict 5), velocity-leading
    field and boundary classification (verdict 6); X75's position-divisor proposition for p = 0 (X78 REVIEW,
    addendum 2026-12-04 (second)). Own recomputations in `swarm/X78/review/late/`: the stationary and active
    coefficients -108 c d delta and -108 R delta; the unit ideal of the five one-position polynomials; the Frenet
    rows; the m = p axial expansion; the slope table for all primitive triples with e <= 23 (2393 identities); the
    tie lines, M chain, half wall and corner; the support inequalities; the m = p = 1 face; the p > 1 bases and
    factorizations from the X88 referee's own faces."
  - files: `swarm/X78/proj6_surfaces.md`, `swarm/X78/irregular_position.md`, `swarm/X78/irregular_ties.md`,
    `swarm/X78/review/late/`.
  - Drop the "Level CLAIM: a reduction to X75's CLAIM inputs ..." sentence of the old note.
- **[accepted in outline] Verdict 2** (degree <= 17), unchanged. It is not needed by any other result.

[a6f912ca]: in its list of reductions, verdicts 1 and 4 are now ACCEPTED. The threefold half at h_F != 0 uses X78
only through verdicts 1 and 4 and C7, all ACCEPTED.

No graph fact is contradicted.

### Open questions

None new. The open nodes of the h_F != 0 threefold tree are X84's and X86's, and they are listed in X84 REVIEW_3,
addendum 2.

### What it answers

- **(a)** Verdicts 1 and 4 have nothing missing any more. Both are ACCEPTED.
- **(b)** The threefold half at h_F != 0 does not use result 5. It uses result 6 only through C7, which is ACCEPTED
  and is X78's treatment, not X84's or X86's.
- **For (T) at h_F != 0.** With X88 and this addendum, the threefold tree's inputs from X75 and X78 are all
  ACCEPTED. What stands below ACCEPTED is X84's and X86's three local items, all accepted in outline.

### Important

1. **The graph is behind the reviews.** [29f45d4d] (updated 2026-12-03) still shows:
   - C7, C8 and verdict 5 as CLAIM. They are ACCEPTED in the addenda 2026-12-04 and 2026-12-04 (second);
   - verdicts 1 and 4 as accepted in outline, on CLAIM X75 inputs. They are ACCEPTED here, on X88's ACCEPTED
     verdicts.

   X88's merge (dim S <= 3 and the velocity-boundary inputs) is also pending. The merges should be done together,
   with the proposed texts of the three X78 addenda and of X88's review.
2. **What (T) at h_F != 0 still rests on, below ACCEPTED,** is only:
   - X84 REVIEW_3 verdict 5;
   - X86 REVIEW_1 verdicts 11 and 12.

   All three are accepted in outline, and their late check is running.

### Next steps

1. Finish the referee checks of X84 REVIEW_3 verdict 5 and X86 REVIEW_1 verdicts 11 and 12, which are already
   running. If all three become ACCEPTED, (T)'s threefold half at h_F != 0 is ACCEPTED.
2. Then merge into the graph: the X78 addenda of 2026-12-04, 2026-12-04 (second) and 2026-12-05, X88's review, and
   the X84 and X86 reviews.

### Reproduction (this addendum)

From the repository root, run `env SW_CORES=0-7 SW_MEM_GB=3 swarm/sw run X78 swarm/X78/review/late/<script> <args>`.
To run all of it: `REPO=$PWD swarm/X78/review/late/rerun.sh` (output in `review/late/rerun/`, about 2 min).

| Command | Output | Time | For |
|---|---|---|---|
| `own_stationary.py c3` | `own_stationary_c3.txt` | 1 s | verdict 1: the Euler form |
| `own_stationary.py w11` | `own_stationary_w11.txt` | 3 s | verdict 1: -108 c d delta, 9 c d delta |
| `own_active.py c3` | `own_active_c3.txt` | 1 s | verdict 1: B_d |
| `own_active.py w11` | `own_active_w11.txt` | 4 s | verdict 1: -108 R delta, 9 R delta |
| `own_oneposition.py` | `own_oneposition.txt` | 3 s | verdict 1: top components, unit ideal, cylinder |
| `own_frenet.py --compare-lane` | `own_frenet_compare.txt` | 1 s | verdict 4: rows |
| `own_axial.py --omF-symbolic`, then `own_axial.py 2` | `own_axial.txt` | 1 s each | verdict 4: m = p < 1 |
| `own_ties.py 3 12`, then `own_ties.py 13 23` | `own_ties.txt` | 5 s, 49 s | verdict 4: slope table |
| `own_ties.py --diag` | `own_ties_diag.txt` | 13 s | verdict 4: uniqueness of A, B |
| `own_tiederiv.py lines 23`, `half`, `corner` | `own_tiederiv.txt` | 16 s, 11 s, 14 s | verdict 4: ties, half wall, corner |
| `own_support.py` | `own_support.txt` | 2 s | verdict 4: C at t^0, supports, m = p = 1, p > 1 |
