# Review of X84: P3 at h_F != 0, surfaces excluded, three threefold configurations left

Referee (Opus), 5 Dec. Read: `BRIEF.md`, `result.md`, `NOTES.md`, `INBOX.md`, the proofs `slope_projection.md`,
`algebraic_centre.md`, `maximal.md`, `fast.md`, `tie.md` (line by line), `projection.md`, `surface.md` (in outline);
the scripts `spin_certificate.py`, `spin_chart.py`, `position_infinity.py`, `position_samples.py`,
`position_transverse.py` and the generators they import (X78 `irregular_jets.py`, X75 `alt1_faces.py`). For the
inputs: X83 REVIEW, X83 `tree.md`, X78 `irregular_position.md`, X75 REVIEW verdict 9 and `orbit_closure.md` (last
section), X73 `one_slope.md` and X73 REVIEW verdict 2, the graph facts 29f45d4d, a6f912ca. Cores 0-7, at most 2 GB.
Own scripts and logs in `review/` (not committed). The graph is unchanged.

**Summary.**

- **The surface exclusion holds: ACCEPTED** as an argument. At every fixed complex profile with h_F != 0 there is no
  invariant surface (Phi constant, D not identically zero) on the guarded chart. I re-derived every decisive
  computation in an own engine (own Frenet dictionary, own charts and fields, no lane code): the layers and weighted
  forms of the fast-spin exclusion, the profile-free field at s = infinity, the constant ratio r = +-i, the conic (1)
  in all eleven remaining rows, the eight census polynomials (equal to the lane's), and the transverse determinants
  of both families (at j = 1 the lane's pivots and the lane's determinants up to sign; nonzero also at j = 3 for the
  moving family and at j = 2 for the constant one). The census reruns identically (190 s).
- **Its inputs are lighter than the lane says.** It does not need X75's CLAIM dimension or degree inputs, nor the
  position-dimension input (verdict 1, "Inputs"). It needs the invariance of polar divisors (X75's transverse-divisor
  reduction; I read it: accepted in outline), X83's ACCEPTED regular-prime exclusion and X73's complex one-slope
  theorem (accepted in outline).
- **m = p = 1 is closed: ACCEPTED** as a local argument. The Euler table is reproduced by the own engine (ratio 1
  in all four rows); the combination, the modes, the T-coefficients and the trace were rechecked.
- **The other three threefold nodes are narrowed, not closed.** Intermediate node: accepted in outline. Forced tie
  classification: ACCEPTED. Conic exclusions and the tie's p = 3/2 restriction: CLAIM (reruns identical).
- **Frontier.** On the h_F != 0 tree, 5 open nodes before the lane, 3 after (the lane's count "eight, at most seven"
  mixes in h_F = 0 nodes). P3's failure test is not met.
- **(T) now has a clean frontier at all constants** (my reading, "Important"): threefolds need only the three
  generic-position configurations, which are profile-uniform. Surfaces at h_F = 0 need only two log-regular nodes with
  a varying centre. X83's stop signal (flat data with X = 0) no longer arises for (T).
- **Continuation:** worthwhile; see "Next steps", 1.

## Verdicts

### 1. No invariant surface at h_F != 0 (`slope_projection.md`, `algebraic_centre.md`): ACCEPTED

- **Statement.** Fix complex profiles with h_F != 0 and w_0 != 0 (so beta = i w_0/4 != 0: W on the axis is
  -4 i beta in the Frenet gauge). Let S be an irreducible X-invariant surface of the guarded fixed-w_0 chart with
  Phi constant and D not identically zero on S. Then S does not exist.
- **Proof structure, read line by line.**
  1. **t, x independent is impossible.** Take the generic prime over t = 0 of the (t, x) projection; x is a unit
     with transcendental residue and the loss of D is read from Dt/t and Dx.
     - Both bounded: excluded by X83 verdict 1 (the only use of h_F != 0).
     - Dt/t strictly dominant: the saturated foliation is transverse, against the invariance of polar divisors.
     - Dx dominant, of pole order lambda > 0: then v(y) = -1 - lambda, v(s) >= -lambda, and E = D/(t y) is
       logarithmically regular. The new local exclusion: in C3, H30, W30, H40 a single layer (I, K) is minimal in
       both coordinates, which forces a = P = U = 0 in residue. The trace W11 + 4 y C3 has lower hull
       {(-2,-4), (0,-5)} (the lane's normalization). Its layer (-2,-4) leaves -40 beta - 52 x P, so 0 < lambda <= 2
       is impossible: at lambda = 2 every term of the (0,-5) layer contains some S_j or some Y_j, j >= 1. For
       lambda > 2, B = w/t^2 and weights (1,1,2,3,4) on (a, P, U, V, B): the weighted forms of H30, W30, H40,
       E H30 and E^2 H30 give P, then U = -4a^2 and a, then V, then B equal to zero in the rescaled residues,
       against the minimum. The rescaled-residue argument needs only that E H30 has lowest weight 3 and
       E^2 H30 lowest weight 4. It is valid at every ramification and every profile.
  2. **x algebraic over C(t).** The slope gives y = (x_t/beta) s + g(t), s is transcendental over L = C(t, x), and S
     is finite over L(s). At the prime over s = infinity with L in its residue field:
     - x_t/beta = +-1 means a constant metric slope (X73 one-slope theorem);
     - otherwise C3 bounds D s = O(s^2), and E = D/s is logarithmically regular with delta = 2t d/dt on L;
     - the top forms in s are profile-free;
     - a constant ratio r forces u = 0 and r = +-i;
     - a varying ratio forces the conic (1), hence t = C T_0(j), x = k + beta C Z_0(j);
     - the first transverse layer in (sigma, n) is linear homogeneous in (k, b_C, G), with a nonzero 3 x 3
       determinant, so b_C = 0.
     I checked the parametrization (delta j = j v, delta T_0 = 2 T_0, r dT_0 = d(j - 2/j)) and the formula for g by
     hand.
  3. **The census argument is rigorous.** An extra component dominating r gives a curve of degree <= 13^3 = 2197
     (refined Bezout, three cuts). It misses the 2198 fibres r = 2..2199: each is two reduced points of the conic,
     where the implicit function theorem gives local uniqueness. So it would need 2198 distinct r-values at infinity,
     more than its degree allows.
- **Scope.** All complex profiles with h_F != 0, every ramification index and residue dimension. Cases 1 (except its
  log-regular branch) and 2 hold at every h_F. At h_F = 0 the same proof reduces surfaces to log-regular primes with a
  transcendental centre residue (Open question 2).
- **Inputs.**
  - Invariance of every polar divisor for the saturated foliation. This is X75 `orbit_closure.md`, section
    "Transverse divisors give ordinary Puiseux ends". A transverse divisor gives an analytic disc leaf with a Puiseux
    end, excluded by X73's curvature-pole types and X75's local exclusions (X75 REVIEW verdicts 2-6, ACCEPTED). I read
    it. It is the same reduction as the formal separatrices in [29f45d4d] (d) (accepted in outline), and I grade it
    accepted in outline.
  - X83 verdict 1, ACCEPTED.
  - X73 `one_slope.md`, complex case, accepted in outline (X73 REVIEW verdict 2).
  - "t varies": constant t means constant curvature, so every orbit is Killing ([90f798f4], proved), so D = 0 on S.
- **The position-dimension input is not needed** (own argument). The chart state is (t, x, c, d, Dc, Dd, D^2 c), with
  beta fixed by w_0. If s were algebraic over L (or the positions had dimension 1), then c, d, x would be algebraic
  over C(t). Every D-jet would then be algebraic over C(t), and dim S <= 1. In particular X75's CLAIM verdict 9
  (dimension bounds, degree 23) is not used for surfaces.
- **Evidence, own** (`review/`). Each check below uses the own engine `eng.py` (raw rows X64 `C3.txt`, X73
  `res_L45.json`; dictionary derived here from X64 README level 2). Its 13 rows equal the lane's (X78
  `irregular_jets.py`) up to a power of t (`compare_lane_rows.txt`).
  - Step 1 (`own_spin.py`, `own_spin_l2.py`), from own rows, own chart and field:
    - the joint minimal layers, and the trace hull {(-1,-4), (1,-5)} (= the lane's shifted by the t-normalization);
    - the term list -40 b t^3 y^4 - 52 t^2 x y^2 y_1;
    - the pivots -4 and -8(1 - t^2 a^2), with Y2 of weight >= 2 and S3 of weight >= 4 (so E keeps the filtration);
    - the three weight-2 forms, W30 + 3 H30 = 208 P^2, E H30 -> 32V/3, E^2 H30 -> -160 beta B/3;
    - every term of the (1,-5) layer containing some S_j or Y_j, j >= 1.
  - Step 2a (`own_infinity.py`), the s = infinity field over Q(r, u, v, z), built with sympy:
    - the C3 speed coefficient -4 A^2 t (d+1)(f^2 - 1), all other degrees <= max(d+2, 3);
    - all 14 top forms are t^i0 times a profile-free polynomial;
    - S_2 = 2rv + rz - u^2 - 2u + v^2, and the delta-z pivot 8(1 - r^2);
    - constant ratio: delta u = -u(3u+2), W31 = -32u(r^2 - 1)(12u^4 + 31u^3 + 30u^2 + 4u + 8), and H30 at u = 0
      equal to 128(r^2 - 1)(r^2 + 1)/3;
    - the conic in all 11 rows.
  - Step 2b (`compare_limits.py`): my eight cleared limit polynomials equal the lane's census polynomials up to
    -3, 1, -1. The census therefore applies to them; it reruns identically.
  - Step 2c (`own_transverse.py`): an own chart (j, sigma, n), with E n solved from C3, Taylor series in j - j0. It
    checks:
    - that the next order in s carries only the factors x and beta t, with no profiles;
    - that the zeroth order vanishes;
    - moving family, j0 = 1: H30 pivot -144896/3, determinant +12271867653150167126618669056/27 (the lane: minus
      that);
    - moving family, j0 = 3: a nonzero determinant;
    - constant family, j0 = 1 and 2: pivot -256/3, determinant -1565704557953024/27 (the lane: plus that);
    - stable from 12 to 14 series terms.
    The opposite signs are normalization.
- **File.** `slope_projection.md`, `algebraic_centre.md`, with `spin_certificate.txt`, `position_constant.txt`,
  `position_samples.txt`, `position_transverse.txt`. Nothing is missing for the grade of the argument.
- **Level of the resulting fact.** Accepted in outline: two inputs are accepted in outline. It does not depend on any
  CLAIM.

### 2. m = p = 1 excluded (`maximal.md`): ACCEPTED (local argument)

- **Statement.** At a prime over the generic point of t = 0 of a fixed-profile threefold, with c, d independent
  residues, v(x) = -1 and D/x logarithmically regular, no configuration exists. This holds for every complex profile,
  given omega_F = 4 and l_FG = -2 omega_G (X78's reduction).
- **Read line by line.** Checks:
  - the falling-factorial residues and E R = 3R;
  - the Euler combination, cancelling the bilinear parts identically, with single part -4(w-5)(w-3) f(w), profile
    part 132 K R^2 and C3's profile killed by (w-3);
  - the mode decomposition, valid since (E-5)(E-3) f(E) is square-free and f(6) = -35 != 0;
  - rational independence of 1, lambda, lambda' by the 3-cycle;
  - at most one cubic mode, by transcendence degree;
  - the Z^1-coefficient of the trace, -24(2 lambda^2 - 14 lambda + 23), coprime to f;
  - the particular solutions for q and M;
  - the identity M(s^2 - 4q) = s Es Eq - q (Es)^2 - (Eq)^2;
  - the Delta argument (a simple zero is forbidden by 4M = (Es)^2 - (E Delta)^2/(4 Delta));
  - the final cases. With C = 0, c + d = -2H/3. With C = 1/11 the trace makes c - d a complex scalar (needed, since
    the differential constants may have transcendence degree one).
- **Evidence, own** (`own_maximal.py`).
  - The four leading rows from the own engine, at omega_F = 4 and l_FG = -2 omega_G, divided by r^2, r^4, r^5, r^3,
    equal the table's Euler symbols exactly (ratio 1).
  - The combination, (1), C3 and H30 on the stated s, q and M are rechecked, and so are the coefficients of T^2,
    T^24 and T^20 (7D^2/4, -9C^2(11C - 1)/2420, B^2(20484C - 1265)/71280).
  - So are Delta for C = 0 and C = 1/11 and the trace coefficients 3/2 and -27/22.
- **Level.** The local argument is ACCEPTED. The node's closure inherits X78's reduction to this case (verdict 4,
  accepted in outline, on X75's velocity-leading input).

### 3. Intermediate node p = 1, 0 < m < 1: both positions affine (`fast.md`, last section): accepted in outline

- **Statement.** c = U l + c_0 and d = V l + d_0, with partial l = 1 and U, V differential constants, not both zero,
  with 16UV = U + V - F. Here F = (4 - omega_F) res(t x^2), nonzero only at m = 1/2.
- **Checked.** My engine reproduces the three critical faces 8q'' = s' - F, 8J'' = y'' and
  8q^(5) - 32M''' - s^(4) = 0, at m = 1/3, 1/2 and 2/3. At 2m > 1 the C3 face is first (4 - omega_F) X^2, forcing
  omega_F = 4 (`own_faces.txt`). The polynomial deduction (degrees, the identity J y = 2qs' - sq', 4M = (s')^2 -
  (Delta')^2/(4 Delta)) is correct.
- **Missing for ACCEPTED.** An own derivation of the Euler combination's sole initial monomial -16 X partial^5(c+d)
  over 0 < m < 1. It gives the polynomiality of s.

### 4. Unforced conics p > 1: only one stationary and one affine position (`fast.md`): CLAIM

- The common part (exponential crossing) is excluded by the two Euler forms -16 X u^5 (c - d) and
  -256 cd u^6 (c + d). The logic is right: at delta = 1 both coefficients must vanish. The two-moving branch is
  excluded by unit minors.
- `conic_certificate.py` and `kinematic_certificate.py` rerun identically. Neither the Euler forms nor the minors
  were re-derived.
- **Missing.** An own derivation of the two Euler forms and of the 3 x 3 minor 6291456 c^3 d^3 u^5 S^7.

### 5. Forced tie (`tie.md`)

- **(a) Classification: ACCEPTED.** At p > 1, m = p - 1/2 and omega_F != 4, the only leading configurations are an
  affine pair with 16UV = -F_0 and a stationary position with a quadratic partner.
  - My engine reproduces the four faces C3 -> q'' = -F_0/8, W11 -> J'' = 0, H30 -> q'''' - 2M'' = 0 and
    W30 -> (d c'''' - c d'''')' = 0, at p = 5/4, 3/2, 2 and 7/2.
  - The deduction is elementary and correct: M = ((q')^2 - J^2)/(4q) is bounded, so it is constant; J'''' = 0 gives
    K'' = 0; then K = A_0(q' - J)/q is proper.
- **(b) The affine pair needs p = 3/2, m = 1 and 2 l_FG + omega_F omega_G != 0: CLAIM.**
  - `affine_second.py fast` and `tie_models.py` rerun identically; not re-derived.
  - Missing: an own second-order normal elimination (the coefficient 1503238553600 U^4 V^4).

### 6. Incidental results: CLAIM

- `algebraic_centre.md`, last section: on a threefold, the s = infinity prime over C(t, r) with x/s -> 0 and D/s
  logarithmically regular is excluded. Rerun identical.
- `projection.md`: a degree bound for a maximal surface witness. The cut lemma and the iteration are plausible;
  `degree_bound.py` reruns identically. It is superseded by verdict 1.
- `surface.md`: C7 with one varying residue on a surface. `surface_diagonal.py` reruns identically. It is superseded
  by verdict 1.

## Errors and overstatements

1. **`result.md` line 30, the frontier count.** "The h_F != 0 frontier strictly shrinks from its prior count of
   eight. On an unchanged all-prime list it has at most seven ..."
   - X83 REVIEW's count (9 before, 8 after) was on the brief's full list, which includes the h_F = 0 R-nodes.
   - Correct: on the h_F != 0 tree the open nodes before X84 were 5: G (p = 1, 0 < m < 1), G (m = p = 1), G (the
     unforced conics, counted as one node), G (the forced tie), and I.
   - After X84 there are 3, each narrowed. m = p = 1 is closed. I is closed for (T): surfaces are excluded, and a
     threefold only needs its generic position prime.
2. **`result.md` line 3 and `slope_projection.md` lines 3, 67, the inputs.**
   - The lane cites "X75's CLAIM-graded root inputs" and "the position-dimension input".
   - Correct: the surface proof uses only the polar-divisor invariance (accepted in outline), X83 verdict 1, X73's
     one-slope theorem and [90f798f4]. The position-dimension input follows (verdict 1, "Inputs").
   - This is an understatement; it changes the grade the graph can give.
3. **The scope of h_F != 0 is understated.** Only the log-regular branch of step 1 uses h_F != 0. The G results
   (verdicts 2-5) hold at every profile.
4. **Minor.**
   - `algebraic_centre.md` writes k for the slope intercept, while t = 1/k is the curvature variable.
   - The two determinants in the table have the opposite sign in my normalization; they are nonzero either way.

## Relation to the graph

X83 REVIEW's proposals (Relation 1-3) are not merged yet; the texts below assume them.

1. **New entry under [29f45d4d], or a new fact.** Proposed text:
   - **[ACCEPTED argument; inputs accepted in outline] No invariant surface at h_F != 0 (X84).**
     - **Statement.** At every fixed complex profile with h_F != 0, the guarded fixed-w_0 chart has no irreducible
       X-invariant surface S with Phi constant and D not identically zero on S. With (a) of this entry, every S of
       (T) at h_F != 0 is a threefold.
     - **Scope.** Every complex profile with h_F != 0, every ramification index.
     - **Proof structure.**
       - (i) At the generic prime over t = 0 of the (t, x) projection, the logarithmic loss is regular (X83),
         transverse (invariance) or carried by Dx (a new weighted-residue exclusion, uniform in profiles and h_F).
         So x is algebraic over C(t) and y = (x_t/beta) s + g(t).
       - (ii) At the prime over s = infinity over generic finite curvature, the profile-free field forces
         x = k +- i beta t or (x - k)^2 = beta^2 (t^2 - 4Ct - 4C^2).
       - (iii) A first transverse layer forces beta C = 0.
     - **Evidence.**
       - X84 `slope_projection.md`, `algebraic_centre.md`, exact certificates (`spin_certificate.txt`,
         `position_constant.txt`, a fibre census of 2198 integer fibres with a Bezout bound 2197,
         `position_transverse.txt`).
       - X84 REVIEW verdict 1: every decisive computation re-derived in an own engine (own dictionary, charts and
         fields); identical pivots and determinants, also at a second evaluation point.
     - **Uses.**
       - The invariance of polar divisors (X75 `orbit_closure.md`, last section; accepted in outline, X84 REVIEW).
       - X83's exclusion of log-regular polar primes at h_F != 0 [ACCEPTED].
       - X73 `one_slope.md`, complex case (accepted in outline).
       - [90f798f4].
       - Not used: X75's dimension and degree bounds.
     - **Level.** Accepted in outline.
2. **[29f45d4d] (b): extension.**
   - Replace "a centre x of maximal pole order forces that order to be that of k, omega_F = 4 and
     l_FG = -2 omega_G" by "... and that case is excluded (X84 `maximal.md`; the local argument ACCEPTED, X84 REVIEW
     verdict 2): no such prime has a centre of maximal pole order."
   - The level stays that of X78's reduction (accepted in outline).
3. **New entry, CLAIM: "The remaining generic-position configurations of a threefold (X84)".** At a prime over the
   generic point of t = 0 with p >= 1, in addition to the closed cases:
   - p = 1, 0 < m < 1: c, d affine in the residue time, with 16UV = U + V - F (accepted in outline, verdict 3);
   - p > 1, unforced: one position stationary, the other affine (CLAIM, verdict 4);
   - forced tie p - m = 1/2, omega_F != 4: an affine pair (only at p = 3/2, m = 1 with 2 l_FG + omega_F omega_G != 0;
     CLAIM) or a stationary position with a quadratic partner (classification ACCEPTED, verdict 5).
   - All three hold at every profile.
4. **[a6f912ca], Missing (1).**
   - Remove "surfaces (p = 1 off a generic position prime, polar leaves with infinite holonomy, non-tree fibres)" at
     h_F != 0, and "irregular polar primes".
   - Replace them by "threefolds: the three generic-position configurations of X84 (entry 3); surfaces at h_F = 0:
     the log-regular nodes 0 < w < 1 and w = 1 with a varying centre (X84 REVIEW, open question 2)".
   - Missing (2) (surfaces on exceptional sets at the sampled profile) is subsumed when that profile has h_F != 0.
5. **No fact is contradicted.**

## Open questions

1. **The three threefold configurations.** Does the next transverse layer close each of them?
   - The affine pair at p = 3/2: the A^2 coefficient and the singular term -(4/3)(2 l_FG + omega_F omega_G) L A^3/T
     meet at the same order.
   - The stationary-quadratic tie: its first-order normal matrix is degenerate.
   - The stationary-affine conic.
   - The affine intermediate pair (16UV = U + V - F).
2. **Surfaces at h_F = 0.**
   - At h_F = 0, verdict 1 reduces a surface to a log-regular prime over t = 0 whose centre residue X is
     transcendental, with partial X = -X^2.
   - By X83's tree these are the R-nodes 0 < w < 1 and w = 1 with varying X. Bounded spin and 1 < w < 2 with X != 0
     are excluded (ACCEPTED); w >= 2 and polar x, l are closed.
   - Does X83's varying-residue device close them, as it closed the h_F != 0 wall?
3. **A second distinguished prime for threefolds** (the lane notes the generalization, `slope_projection.md` line 67).
   - On a threefold, t and x are independent; otherwise y is affine in s and the positions have dimension <= 2.
   - Take the generic prime over t = 0 of a (t, x, c) projection. Verdict 1, step 1, applies there verbatim, except
     when Dc has a strictly dominant logarithmic loss. The residue derivation then fixes x (a transcendental constant)
     and moves c.
   - If that regime can be excluded for c and for d, then c and d are algebraic over C(t, x). That contradicts
     dominance, and threefolds are excluded without the G nodes.
   - Its sub-cases resemble the G nodes with x-bar transcendental instead of d-bar. At p = 1 with bounded positions,
     X84's `surface.md` (CLAIM) already covers one varying residue.
4. **Dimension.** dim S <= 3 is still X75 verdict 9 (CLAIM). (T) needs it to reduce to surfaces and threefolds.

## What it answers

- **The brief.** All of P3 at h_F != 0, routes B and C.
  - Route C (surfaces): answered completely, by a better route than the brief's. The lane did not bound degrees and
    redo C7. It chose the (t, x) projection, where the centre residue is transcendental, and then a prime at
    s = infinity where the field is profile-free.
  - Route B: the first node closed, the three others narrowed to explicit residue dynamics.
- **P3's failure tests on the h_F != 0 tree.** Neither is met. The frontier went from 5 to 3 nodes. The constants at
  the remaining nodes enter only through finitely many lowest-weight combinations: F = (4 - omega_F) X^2 and
  2 l_FG + omega_F omega_G.
- **The time.** The lane ended by itself after 92 min of 4 h, at its context limit. Its own estimates for the next
  steps (2-4 h each) were not attempted.
- **Premise.** The brief asked what (N) needs: (T) at h_F != 0. The lane showed more: its G results are
  profile-uniform, and its surface argument uses h_F != 0 in one branch only.
- **If the results hold as stated** (they do, at the grades above):
  - (T) at h_F != 0 reduces to the three threefold configurations. It also needs dim S <= 3 (X75, CLAIM) and X78's
    threefold reductions (accepted in outline on X75's velocity inputs).
  - The surface case at h_F != 0 is settled at the level "accepted in outline".

## Tools and techniques

- **Distinguished projections.** Choose the prime so that the troublesome residue is transcendental: the centre over
  (t, x). The logarithmic loss then has three branches (regular, transverse, centre-dominant), each closed by a
  uniform result. The algebraic relation that follows (y affine in s over C(t, x)) is used globally, at a second
  prime where the leading field is profile-free. It is the natural tool for open question 3.
- **The weighted-residue exclusion.** Take the minimum of valuations divided by weights. The lowest weighted forms of
  a row and of its E-derivatives then kill the coordinates one weight at a time. It needs only the lowest weights of
  E^k(row) and the filtration property of E. It holds at any ramification and needs no exponent bound.
- **The bounded fibre census.** A generic statement over Q(r) about the components dominating r follows from
  B + 1 exact fibres, a Bezout bound B and the count of points at infinity. It replaces a Groebner basis over Q(r)
  that times out. Reusable wherever a one-parameter generic ideal is too large.
- **Euler symbols** at the maximal centre: bilinear operators in (w, P) on c (x) d. Polynomial multipliers in E
  cancel the bilinear part. Then come square-free eigenmode projectors and rational independence of cubic roots by a
  3-cycle. Reusable at any node where the residue derivation acts by constant weights.
- **The referee engine** `review/eng.py`: an own Frenet dictionary on the raw rows. Its 13 rows equal X78's
  generator (`compare_lane_rows.txt`), with charts for the (t, x), s = infinity and generic-position regimes. It is a
  ready second engine for the continuation.

## Important

1. **Surfaces at h_F != 0 are excluded** (verdict 1). The argument is ACCEPTED and every decisive computation was
   re-derived in an own engine. The fact rests only on inputs accepted in outline: polar-divisor invariance and X73's
   complex one-slope theorem. It does not rest on X75's CLAIM dimension and degree bounds. The lane graded it CLAIM
   and listed heavier inputs than it uses.
2. **(T) has a clean frontier, at all constants.**
   - Threefolds need only the three generic-position configurations (verdicts 3-5). These are profile-uniform, so
     closing them would close threefolds at every h_F.
   - Surfaces at h_F = 0 need only the log-regular nodes 0 < w <= 1 with a varying centre (open question 2).
   - The flat X = 0 data at h_F = 0, which stopped X83, do not arise for (T): the surface prime has a transcendental
     centre, and threefolds use the generic position prime. Route D of X83 REVIEW (renormalization at flat data) is
     therefore not needed for (T). Its place is taken by open question 2.
3. **The frontier count in `result.md`** should read 5 -> 3 on the h_F != 0 tree (Errors 1).

## Next steps

1. **Continuation on the threefold configurations: worthwhile.** It is the main line: closing them gives (T) at
   h_F != 0, given dim S <= 3 and X78's reductions. The method has worked twice: X83 closed the wall and X84 closed
   m = p = 1, each in under two hours.
   - Each remaining node is an explicit residue motion (affine or quadratic in an additive residue time) with a
     concrete next computation.
   - **Setup.** One repository lane, Astra at max effort (as X84), 4 h, cores 0-7, 3 GB, with the cluster. Brief by a
     brief writer, pointing at this review's open question 1 and the lane's "Ideas not pursued".
   - **Order.**
     1. The forced-tie affine pair at p = 3/2. Keep L/A through the next normal layer: the singular term and the A^2
        term compete there. This is one explicit computation.
     2. The unforced conic with one stationary and one affine position. The stationary position is a transcendental
        differential constant. The first normal rows are polynomial in the residue time over the constants, so they
        hold coefficientwise.
     3. The intermediate affine pair, including the stationary position on the half-wall m = 1/2.
     4. The stationary-quadratic tie at second order.
   - **Stop rule.** If a node's second normal layer leaves more open sub-configurations than it had, stop and report
     (P3's test, per node).
   - **Checks.** Use `review/eng.py` as the second engine for every closing determinant. The lane should write smaller
     steps to disk, since X84 ended at its context limit.
2. **Exploratory, beside 1 or after it** (Opus or Astra xhigh, 2 h): open question 3, the (t, x, c) projection for
   threefolds. One test: classify the strictly dominant position velocity at p = 1 with bounded positions, using
   `surface.md`'s one-residue C7. If it closes uniformly, it may make item 1 unnecessary.
3. **For (R5) in full, later** (short, Astra xhigh): open question 2, surfaces at h_F = 0 by X83's varying-residue
   device on the R-nodes 0 < w < 1 and w = 1 with varying X. It replaces route D of X83 REVIEW.
4. **For the graph merge:** Relation 1-4. A referee-sized upgrade of the invariance input is cheap: read X75
   `orbit_closure.md`'s last section as a reduction, as here. dim S <= 3 (X75 verdict 9) remains the one CLAIM under
   the threefold half of (T).

## Reproduction (review)

From the repository root: `env SW_CORES=0-7 SW_MEM_GB=2 swarm/sw run X84 swarm/X84/review/<script> <args>`.
`eng.py` caches its rows in `review/scratch/rows_cd.pkl` (regenerable, not for git).

| Command | Output | Time | For |
|---|---|---|---|
| lane certificates (`review/rerun/rerun.sh`) | `review/rerun/*.txt`, identical to the lane's | 1-8 s each; census 190 s | all verdicts, reruns |
| `eng.py`, `compare_lane_rows.py` | `compare_lane_rows.txt` | 2 s | own rows = lane rows |
| `own_spin.py`, `own_spin_l2.py` | `own_spin.txt`, `own_spin_l2.txt` | 1 s each | verdict 1, step 1 |
| `own_infinity.py` | `own_infinity.txt` | 234 s | verdict 1, s = infinity field, constant ratio, conic |
| `compare_limits.py` | `compare_limits.txt` | 7 s | census polynomials equal |
| `own_transverse.py moving 1 12`, `moving 3 12`, `constant 1 12`, `constant 2 12`, `moving 1 14` | `own_transverse_runs.txt` | 1-4 s each | verdict 1, transverse |
| `own_maximal.py` | `own_maximal.txt` | 6 s | verdict 2 |
| `own_faces.py` | `own_faces.txt` | 6 s | verdicts 3, 5(a) |

All runs fit in the 2 GB cap (SW_MEM_GB=2). No run was stopped by a limit.
