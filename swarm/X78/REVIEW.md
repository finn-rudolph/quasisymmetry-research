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
