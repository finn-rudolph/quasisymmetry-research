# Review of X88: dim S <= 3 under (T), the degree bound 23, the velocity boundary (5 Dec 15:58-16:45)

Referee: Claude Opus 5.5 (API credits), cores 0-7, 3 GB. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`,
`proof.md` and `surface.md` line by line, all six scripts; X75 `orbit_closure.md` (two sections), `mixed_velocity.md`,
`velocity_ends.md`; X75 REVIEW verdict 9, X78 REVIEW verdicts 1, 2, 4, X84 REVIEW verdict 1, X86 REVIEW; graph
[a6f912ca], [29f45d4d], [7f4c1a9f], [d5aef20e], [90f798f4], [145cd31a], [c0286807], [6ef55225].

**In short.** The lane proves (D3) as asked, by a shorter route than X75 for the position-surface case, and certifies
X75's velocity inputs to X78 (degree <= 23, velocity-leading field, velocity-boundary classification) exactly in
characteristic zero. The proof is complete and correct as written. All five certificates rerun identically. My own
engine reproduces every decisive computation: own section, own solve of C3 and W11, literal derivatives with the
full field, faces taken after differentiation, a different charge for H03, a different Groebner ordering, my own
Hilbert-series conversion, and Macaulay ranks mod p. **Grades: (D3), (I), (III), (IV), (V), (VI) ACCEPTED.** No
error. The top model agrees with X73's `principal_part`, so [145cd31a] is not touched (no URGENT).

## Verdicts

### 1. (D3): dim S <= 3 (`proof.md`)

**Statement.** Fix arbitrary complex lower constants and w_0 != 0 (delta = w_0/(2i) normalized to 1 by dilation).
Let S be an irreducible D-invariant subvariety of the 7-dimensional fixed-w_0 quotient (t, c, d, a, u, v, eta) with
t c d != 0, on which the eight fixed-profile rows hold, and on which t is not constant. The rows are 6 H_03 = Xi_4 -
h_FFF and the seven level-five rows, with the profile values fixed. This is the same as "Phi constant on S" wherever
Phi is regular at the generic point of S (`proof.md` l. 7). Then dim S <= 3.

Scope: all complex profiles, **including h_F = 0** and omega_F = 4, with no exceptional set. Independent bars
(complex) include the real case.

**Grade.** ACCEPTED.

**Evidence.** The logic is (I) + (III) + (IV), read line by line (verdicts 2-4). Every computation it uses was rerun
and recomputed in my own engine (see "Own engine" below).

### 2. (I): dim S <= 2 dim B (`proof.md` §1, §5)

**Statement.** At the generic point of B, (Dt, Dc, Dd) lies in T_B, because D preserves the ideal of S. By level two,
(a, u, v) is an invertible affine image of (Dt/t, Dc/c, Dd/d) over K_B:
- a = c + d - (delta t + Dt/t)/2;
- u = Dc/c - sigma, v = Dd/d + sigma, with sigma = delta t + 2(c - d).

The fixed Xi_4 equation has eta^2-coefficient -16 t^2 c d, a unit on the chart, so eta is algebraic over the rest.
Hence trdeg_{K_B} C(S) <= dim B.

**Grade.** ACCEPTED (elementary).

**Checks.**
- Level two re-derived by hand from the X64 polys README (K' = g - 2 Kb Q, g' = h_F K - 2 gb Q). This gives
  Dt = t(2(c+d-a) - delta t), Da = h_F - a^2 - 2 delta t c, Dc/c = u + sigma. The identity b - a = delta t follows
  from w_0 = 2i(K gb - Kb g).
- The eta^2-coefficient -16 t^2 c d was recomputed in my engine (`own_field.txt`), as was the absence of h_FFF from
  Xi = 6 H_03 + h_FFF. It agrees with [7f4c1a9f] (unit top coefficient, ACCEPTED).

### 3. (III): no fourfold over a position surface (`proof.md` §5; second proof `surface.md`)

**Statement.** If dim B = 2 and t varies, then dim S <= 3.

**Grade.** ACCEPTED: the projective argument. The second proof (`surface.md`) is also ACCEPTED; it is not needed.

**The projective argument, as read.**
1. A fourfold forces the affine (a, u, v)-image of the generic fibre to be dense in the affine plane Pi that
   corresponds to T_B.
2. Take the closure of the covered fibre in P^4 (a, u, v, w, h), with eta = 2 w^2.
3. Project from (0:0:0:1:0) to P^3 (a, u, v, h). The centre is not on the boundary: there the first form restricted
   to a = 0 is a unit times (u s - eta)(eta + v s), which is -eta^2 at u = v = 0.
4. The image is closed and contains the closure of Pi, hence its whole line at infinity P(L).
5. The linear part of a on T_B is -dt/(2t), which is nonzero because t varies (characteristic 0). So P(L) has
   infinitely many points with a != 0.
6. By (6), the boundary has at most two such images, at every position and every value of G. Contradiction.

This uses only the eight order-zero forms. I checked that the eight order-zero velocity faces alone generate (6)
over Q[U_1, V_1, E, G] (own engine). It also needs the boundary classification at a non-generic position (the generic
point of B). That holds because (6) is an ideal equality over the polynomial ring in G, and the a = 0 factorization
is G-free.

**`surface.md`, as read.**
- The two cases (q algebraic over C(t), or t, q independent) are exhaustive.
- The spin coefficient (c - d)(16 Eq - 1/t) + 4 delta t q is correct. The spin variation enters linearly only,
  because the quadratic part of (2) involves y and p alone.
- The restriction to the ray y = 0 is legitimate, as `surface.md` explains:
  - the residuals are polynomials in (y, p) over K_B that vanish identically, so every homogeneous component
    vanishes;
  - the top derivation D_1 preserves (y), and D_1 p is in (y);
  - so the top components can be computed modulo y with D_1 = p ∂_q.
- l = A_0 + B_0 q with A_0 in {0, 1}. The constants of ∂_q are algebraic over C(t). The place over q = ∞ forces
  B_0 = 0.
- The cylinder: 64(c + 2c_1) = 0 and then -392c != 0. The exchange symmetry (C3 even, W11/i odd, delta -> -delta) is
  checked in the certificate.
- Own engine (`own_surface.py`): the quadratic part of t C3 - 8 D^2 q is -2y(dU + cV) + (4 - omega_F) y^2/(4t), and
  the spin derivative is -(c-d)/t + 4 delta t c d. Both agree with (2).
- The ray and cylinder coefficients (32(l_2 - l_1)/q^2; -(8t^2/(3q^3))(l - l_1)(l - l_1 - 1); 64(c + 2c_1);
  -520c - 320c_1 - 128c_1^2/c) come from X88's raw engine. They agree with X75's transcripts (`position_surface.txt`,
  `position_cylinder.txt`), which X75 produced on the X73 `pole_symbols` code path. I did not recompute them myself.

### 4. (IV): the generic position fibre is finite (`proof.md` §2, §4)

**Statement.** At every fixed complex profile, at the generic point of the position torus, consider the 24
generators (8 outputs, orders 0, 1, 2), homogenized to the nominal velocity degrees d + j (table in §2). They cut out
a projective scheme X_P in P^4 whose Hilbert function is at most that of the profile-free state limit, in every
degree. The state limit has Hilbert polynomial 4n + 72, exactly over Q. With the two boundary conics (degree 4), the
affine part is finite.

**Grade.** ACCEPTED.

**Checks of the argument.**
- The T-scaling is correct as written:
  - a term with position exponents alpha and velocity exponents beta gets T^{sum alpha + sum beta - b - j};
  - the profiles have degree 0;
  - the nominal state bound b + j holds for every derivative, because each Dx raises the state degree by at most
    one (checked with all profiles symbolic, `own_field.txt`).
- Rank can only drop from the generic position to the T-line, and from the T-line to T^{-1} = 0. So
  HF_{X_P}(n) <= HF_special(n) for every n. This is valid at each fixed profile vector separately, because the
  special model is the same for all of them.
- A further affine curve would add positive degree beyond the conics, and a surface would raise the polynomial's
  degree. Both contradict 4n + 72.
- The brief's request "the top model is a specialization of the very generators, with nominal degrees and T-powers
  valid at all profiles" is met:
  - X88's universal audit has the profiles symbolic;
  - my literal computation takes the state face of the full order-0, 1, 2 generators at two random profile
    vectors. The asserted bounds hold, the faces are profile-free, and the two runs give byte-identical top
    generators.

**Own recomputation.**
- **Hilbert polynomial.** My top ideal has Hilbert polynomial 4n + 72 over Q (Singular, ordering Dp, my own
  conversion of `hilb(.,1)`). The Hilbert function equals the polynomial from n = 11; HF(4..14) =
  69, 118, 176, 227, 242, 182, 121, 116, 120, 124, 128.
- **h-powers and charts.** h^10 is in the ideal and h^9 is not. The affine chart h = 1 is the unit ideal. The special
  boundary has 4n + 30.
- **Without a Groebner engine.** Macaulay-matrix ranks mod 1000003 give HF = 182, 121, 116, 120, 124 at n = 9..13,
  equal to the Singular values (`own_hilb_macaulay.txt`).
- **Same ideal as X88.** My 24 generators and X88's generate the same ideal: mutual reduction is zero both ways.
  21 of 24 generators are identical. The three H_03 generators differ, because I used the raw charge 3 and X88 used
  the charge-0 scalar. That confirms the unitriangularity claim of §2.

### 5. (V): degree <= 23, or <= 21 if omega_F = 4 (`proof.md` §3-§4)

**Statement.** At every fixed complex lower and upper profile, the covered affine fibre at the generic position has
length 2N. N, the length in eta, satisfies 2N + P_{X_P ∩ {h=0}}(n) <= 4n + 72. Here P_{X_P ∩ {h=0}} = 4n + 26 over
Q(G), with G = (omega_F - 4)/(16 t c d) transcendental when omega_F != 4, and 4n + 30 at G = 0. So N <= 23, or 21.
A dominant S has [C(S):C(t,c,d)] <= N. Ramification indices over divisorial valuations of C(t, c, d) are <= N, by
sum e_i f_i <= [L:K].

**Grade.** ACCEPTED.

**Checks.**
- The affine points are isolated in X_P. So X_P = Z ⊔ Y with Y supported on h = 0. X_P ∩ {h = 0} ⊂ Y gives
  P_{X ∩ {h=0}} <= P_Y for n >> 0, by Serre vanishing for the kernel.
- The cover is free of rank 2.
- The boundary ideal is generated by the nominal forms, each a single position monomial times a polynomial in
  Q[a, u, v, eta, G]. Field extension preserves the Hilbert function.
- **Own boundary.** I took the velocity faces of my literally differentiated generators, with omega_F and delta
  symbolic, then set omega_F = 4 + 16 t c d G.
  - Each face is one position monomial t^nu c d, with nu = 2, 1, 0, 3, 2, 1, 0, -1 in table order, times a
    polynomial in (a, u, v, eta, G).
  - No other profile and no delta survives.
  - Hilbert polynomials: 4n + 26 over Q(G) and 4n + 30 at G = 0 (`own_hilb_boundary.txt`).

### 6. (VI): velocity-leading field and boundary classification (`proof.md` §3)

**Statement.**
- **The field.** The velocity-leading field is (3); with all profiles symbolic only omega_F enters, through G.
- **Plane a = 0.** At every position and profile, the boundary meets a = 0 exactly in the two smooth conics
  eta = u(u+v) and eta = -v(u+v). All prolongations vanish on them.
- **Chart a = 1.** The eight order-zero forms generate exactly (3(U+V) - 4G, 2E - (U - V), UV) over Q[U, V, E, G].
  This gives two weighted points, (Y, 0, Y/2) and (0, Y, -Y/2) with Y = 4G/3. On the cover they form a length-four
  scheme, which collides into C[w/a]/((w/a)^4) at G = 0.
- **Reducedness.** The conics are generically reduced for every G.

**Grade.** ACCEPTED.

**Own recomputation.**
- The field: all seven velocity-leading parts equal (3) with all 13 profiles and delta symbolic
  (`own_field.txt`). Term counts 4, 4, 4, 3, 36, 36, 142, as in X88's `raw.txt`.
- The plane a = 0: the first face at a = 0 is (8/3)(u^2 + uv - eta)(uv + v^2 + eta). The factor is 8/3 rather than
  16 because my H_03 normalization differs by 6.
- The conics: all 24 faces vanish on both conics.
- The chart a = 1: the ideal equality holds for all 24 forms and for the 8 order-zero forms. The reduced basis is
  identical to X88's.
- Reducedness: the linear coefficient 4 of both boundary polynomials already forces multiplicity one at generic G
  and at G = 0. For every G, X88's G-free normal minors -124416 and 497664 settle it (rerun, not recomputed).
- Tangency of the conic ideals under (3) was checked by hand at a = 0. Tangency of (6) to all orders is X88's
  certificate (rerun).

### 7. Comparison with X64/X73 (`crosscheck.py`)

**Statement.** The two derivations agree coefficientwise:
- the full Q_2, Qb_2, i Im(Qb Q_3) and Xi agree with X64's export;
- the seven state-leading rows agree with the profile-free part of X73's `principal_part`.

**Grade.** Exact; rerun identically. This is not needed for the proof. It shows that no top model differs from
X73's (the brief's URGENT condition is not met).

### 8. Incidental

These are exact:
- the special model has h^10 in I and h^9 not in I;
- its affine chart is empty.

Both were reproduced. "Whether the generic affine length is zero remains open" (`result.md`) is the correct scope.

### Own engine (`review/`)

- **`own.py`.** Raw rows only. The section is Kb = 1, K = 1/t, the mirror of X88's.
  - It solves C3 for (r_2 + s_2)/2, checking that the r_2 and s_2 coefficients are equal (8cd/t each).
  - It solves W11/i for D eta (pivot 32cd).
  - It checks that both rows vanish on the solved field.
  - Then it differentiates the eight outputs literally (charged derivative D + m(a - 2c), H_03 with m = 3) to
    order 2, with the full field.
  - Modes:
    - `field`: all profiles symbolic;
    - `top <seed>`: random profiles, delta = 1, state faces at (1, 3, 5);
    - `boundary <seed>`: omega_F and delta symbolic, velocity faces, plus one fully numeric sample.
- **`own_hilb.py`.** Singular through `qslib.singular.run`, with my own scripts and my own Hilbert conversion.
  Modes: `top`, `boundary`, `compare` (the ideal against X88's), `macaulay` (flint `nmod_mat` ranks), `locate`
  (mod p, below).
- **`own_surface.py`.** Equation (2) of `surface.md`.

No X88 or X75 module is imported, except by `own_hilb.py compare`, which imports X88's `top.py` for the comparison
only.

## Errors and overstatements

None that affects a result. Two precisions:
- **`proof.md` §4 (l. 126).** "136 minimal leading monomials" belongs to Singular's default ordering dp. Under Dp the
  basis differs; the Hilbert series does not. Harmless.
- **`proof.md` l. 7.** "Equivalently, one can impose the eight fixed polynomial rows directly on S" is the right
  reading for (T). Orbits of levels <= 5 satisfy the rows with their actual constants, so the rows hold on the orbit
  closure whether or not Phi's recovery is defined there. The text is correct; this is the form the graph should
  state.

## Relation to the graph

1. **[29f45d4d] (a): new evidence entry (proposed text).**
   > [exact | ACCEPTED] Dimension and degree bound (X88). Fix complex lower constants and w_0 != 0. Let S be an
   > irreducible D-invariant subvariety of the fixed-w_0 quotient chart t c d != 0 on which the eight fixed-profile
   > rows hold (Xi_4 = h_FFF and the seven level-five rows; equivalently Phi constant where it is regular on S), with
   > t not constant on S. Then dim S <= 3. If S dominates (t, c, d), then [C(S) : C(t, c, d)] <= 23 (<= 21 if
   > omega_F = 4), and so is every ramification index over a divisorial valuation of C(t, c, d). All complex
   > profiles, including h_F = 0 and omega_F = 4; no exceptional set.
   > Proof:
   > - dim S <= 2 dim B (level two and the unit eta^2-coefficient -16 t^2 c d);
   > - dim B = 2: the dense velocity plane projected to infinity meets at most two boundary directions with a != 0
   >   (second proof at level four, `surface.md`);
   > - dim B = 3: Macaulay ranks are semicontinuous towards the profile-free state limit (Hilbert polynomial 4n + 72,
   >   exact over Q), and the two boundary conics take the whole linear coefficient 4;
   > - the degree bound: 2N + P_boundary <= 4n + 72, with P_boundary = 4n + 26 over Q(G) and 4n + 30 at G = 0.
   >
   > Grade. ACCEPTED (X88 REVIEW, verdicts 1-5). Engines: X88's raw-row engine (section K = 1); the referee's engine
   > (section Kb = 1, literal derivatives, Dp ordering, Macaulay ranks mod p); X75's mod-p numbers agree. Covers:
   > from (a), the dimension bound and the degree bound. Files: `swarm/X88/proof.md`, `swarm/X88/surface.md`,
   > `swarm/X88/{raw,top,boundary,surface,crosscheck,hilbert}.py` with their `.txt`, `swarm/X88/review/own*.py`,
   > `swarm/X88/review/own*.txt`. Verdicts: swarm/X88/REVIEW.md#1, #4, #5.

   - Still CLAIM in (a) (X75, not touched by X88): every divisor of S over k = ∞ is invariant; the upper values have
     dimension <= 1 (finite if dim S = 3).
   - X75's existing CLAIM entry: remove "the degree bound 23, the dimension bounds" from its "not checked" list.
2. **[29f45d4d] (b).**
   - Replace "Level CLAIM: a reduction to X75's CLAIM inputs (entry (a)): the velocity-boundary classification, the
     degree bound 23 (ramification denominators) and X75's velocity-leading field (for p > 1)" by "Its X75 inputs
     are ACCEPTED (X88 REVIEW, verdicts 5, 6): the velocity-boundary classification, the degree bound 23 and the
     velocity-leading field. Level: accepted in outline."
   - X78 verdict 1's "lower-dimensional images were excluded by X75" is now X88's (I): dim S = 3 forces dim B >= 2.
   - The other "Missing for ACCEPTED" items of X78 verdicts 1 and 2 are unchanged: own recomputation of -108 c d
     delta, -108 R delta and of the one-position unit ideal; the corrected ideal and the conormal.
3. **New entry, or an item of [29f45d4d] (proposed text).**
   > [exact | ACCEPTED] The velocity boundary (X88). On the fixed-w_0 quotient, give a, u, v velocity degree 1 and
   > eta degree 2.
   > - The velocity-leading field is Dt = -2at, Dc = cu, Dd = dv, Da = -a^2,
   >   Du = G a^2 - a s/4 + eta - u s, Dv = G a^2 - a s/4 - eta - v s, D eta = 5a^2(v - u)/4 + 5 a eta/2 - eta s,
   >   with s = u + v and G = (omega_F - 4)/(16 t c d).
   > - At every position and profile, the zero set at infinity (h = 0) of the fixed Xi_4 row, the seven level-five
   >   rows and their prolongations is:
   >   - the two smooth conics a = 0, eta = u(u+v) and a = 0, eta = -v(u+v), generically reduced for every G;
   >   - the scheme 3(U+V) = 4G, 2E = U - V, UV = 0 in the chart a = 1, of length 4 on the cover eta = 2w^2.
   > - Its Hilbert polynomial on the cover is 4n + 26 at transcendental G and 4n + 30 at G = 0.
   >
   > Grade. ACCEPTED (X88 REVIEW, verdict 6). Files: `swarm/X88/proof.md` §3, `swarm/X88/boundary.py`,
   > `swarm/X88/review/own_hilb_boundary.txt`.
4. **[a6f912ca].**
   - X86 REVIEW's proposed "What stays under (T)'s threefold half at h_F != 0: dim S <= 3 (X75, CLAIM)" becomes:
     dim S <= 3 is ACCEPTED (X88).
   - Under (T) at h_F != 0 the threefold half now rests on X78's reduction (accepted in outline), X84 V6 and V7, and
     the ratios. X88 is ACCEPTED, so no input is CLAIM any more. Surfaces at h_F != 0 are X84 verdict 1 (ACCEPTED).
   - Note: (D3) and the degree bound hold at h_F = 0 too. There (T) reduces to surfaces and to dominant threefolds
     of degree <= 23.
5. **[145cd31a]**, "Missing for ACCEPTED: an independent rank-8 minor and an own computation of the top parts":
   - X88's `crosscheck.py` recomputes the profile-free part of X73's `principal_part` (the seven level-5 rows and
     the field) from the raw rows, coefficientwise equal.
   - My engine reaches the same top ideal by literal differentiation.
   - The own computation of the top parts is therefore done (profile-free part). The independent rank-8 minor is
     still missing.
6. **No fact is contradicted.**

## Open questions

1. **N = 0 at every profile?** Is the affine part of X_P at the generic position empty, at every fixed complex
   profile?
   - Evidence that it is:
     - the state limit has an empty affine chart;
     - two random full-profile samples are empty: X75's, and mine at an independent point (mod 32003,
       `own_locate_sample.txt`);
     - both samples have X_P with Hilbert polynomial 4n + 54.
   - Where the excess sits (mod 32003, saturation by a, `own_locate_*.txt`, CLAIM):
     - in the state limit, the excess 42 = 72 - 30 splits into 14 at the isolated directions (length 18 against 4
       on h = 0) and 28 on a = 0;
     - at the sample, the isolated directions carry **no** excess (length 4 = 4), and all 28 of 54 - 26 sits on
       a = 0, at embedded points of the conics.
   - The obstruction to a uniform proof is therefore mainly on the conics, not only at the isolated directions, as
     X75 `mixed_velocity.md` suggested.
2. **Can the projected-boundary argument also give X78 verdict 1?**
   - For dim S = 3 over a surface B, the velocity curve's points at infinity lie in P(L_x) ∩ boundary: the a = 0
     point of P(L_x), or an isolated direction lying in L_x.
   - Does D-invariance then force a contradiction more simply than X78's four cases?

## What it answers

- **The brief.** (D3) in (T)'s form: done, exact, ACCEPTED. (V) and (VI): done, ACCEPTED.
  - The requested hand steps of (III) are written (`surface.md`), including why the ray Dt = 0 is legitimate and
    which C3 terms carry Dt.
  - The lane also found a shorter proof of (III).
  - The top model is now exact over Q, so no modular transfer is needed.
- **The premise.** It was right.
  - (D3) is exactly what (T) needs: dim S <= 3 reduces (T) to surfaces and threefolds.
  - X75's three velocity inputs were the remaining CLAIM-level inputs of X78 verdicts 1, 2, 4. The brief writer's
    widening (V, VI) was needed and is now done.
- **For (T) at h_F != 0.** Every input is graded accepted in outline or better:
  - the threefold tree (X84, X86);
  - X78's reduction;
  - X84 V6 and V7;
  - the ratios;
  - surfaces (X84 verdict 1);
  - dim S <= 3 (this review).

  A counterexample to (T) at h_F != 0 could now live only in a gap of one of the accepted-in-outline arguments, or
  off (T)'s chart (K Kb = 0 identically, one-sided Q = 0). The cases still listed in [a6f912ca] Missing (1) are
  re-sorted by the pending graph merge of X83/X84/X86 (X86 REVIEW, Relation 2). I did not re-audit them.
- **At h_F = 0.** (D3) and degree <= 23 hold there as well. What remains is the h_F = 0 tree, for surfaces and
  dominant threefolds.

## Tools and techniques

- **The projected tangent plane at infinity (X88, new).**
  - Suppose an invariant S makes the velocity fibre dense in T_B.
  - Then the projective closure of the fibre maps onto the closure of an affine plane. Its line at infinity must be
    covered by boundary points.
  - A linear form nonzero on T_B (here -dt/(2t)) then contradicts any boundary with finitely many directions off
    that form's zero set.
  - Short, uniform in the profiles, and it needs only the order-zero rows.
  - It should transfer to other "fibre over a lower-dimensional position image" cases: level 6, and the pressure
    analogue of (T).
- **Literal state limit (referee).**
  - Differentiate with the full field at random numeric profiles. Take the state face after differentiation. Compare
    two profile vectors.
  - This checks "the top model is a specialization of the actual generators" directly, instead of re-deriving the
    principal field.
  - About 10 s here.
- **Macaulay ranks as a solver-free Hilbert check (referee).**
  - HF(n) = #monomials - rank, mod a large prime, at a few n beyond the regularity.
  - Cheap (11 s here). It needs no Groebner engine, so it is a genuinely different second solver for Hilbert-function
    claims. Recommended for referees of every "Hilbert polynomial of a special model" argument.
- **Saturation by a to locate excess length (referee).** It separates the a != 0 and a = 0 parts of the boundary
  excess in seconds. This is the starting point for open question 1.

## Important

1. **(D3) is ACCEPTED: dim S <= 3 at every complex profile, including h_F = 0.**
   - It was the last CLAIM-level input under (T)'s threefold half at h_F != 0.
   - With it, (T) at h_F != 0 rests on inputs graded accepted in outline or better.
2. **X75's velocity inputs to X78 are ACCEPTED:** degree <= 23 (21 at omega_F = 4), the velocity-leading field, and
   the boundary classification. X78 verdicts 1, 2, 4 are accepted in outline without CLAIM inputs. [29f45d4d] (b)
   should drop "Level CLAIM".
3. No accepted fact is shown wrong. The top model agrees with X73's `principal_part`: no URGENT.

## Next steps

1. **Graph merge** of X88 with this review, together with the pending X83/X84/X86 merge. The texts are in
   "Relation to the graph".
2. **Lane: N = 0 uniformly** (open question 1). Workstation, a few hours.
   - It would exclude dominant threefolds at every profile. With X78 verdict 1 (every threefold dominates, accepted
     in outline, all profiles) it would exclude every threefold.
   - That is a second proof of (T)'s threefold half at h_F != 0, independent of the X84/X86 tree, and the first one
     at h_F = 0. At h_F = 0 only surfaces would then remain.
   - Suggested route: X78's corrected generators (elements of I : h valid identically in the family,
     `proj6_projective.md`), iterated until the special model's excess vanishes. Alternatively, a local h-adic
     analysis at the embedded points on the conics, where the excess sits at a generic profile.
   - The first test is cheap: locate the embedded points on the conics of the sample (saturations, mod p, seconds).
3. **Small referee task:** an independent rank-8 minor for [145cd31a] Proposition 3. The top parts are now
   recomputed.
4. **Exploratory:** open question 2, a projected-boundary proof of X78 verdict 1.

## Reproduction (this review)

From the repository root, cores 0-7 (`swarm/sw run X88 ...`).

| What | Command | Time |
|---|---|---|
| Lane reruns, on copies with `ROOT` fixed | `swarm/X88/review/copy/{raw,top,boundary,surface,crosscheck}.py` | 0.5 s, 21 s, 3 s, 0.5 s, 0.7 s |
| Lane rerun transcripts | `review/rerun_*.txt` | identical to the lane's `.txt` up to sha and peak lines |
| Own field, eta^2 coefficient | `own.py field` (`own_field.txt`) | 0.4 s |
| Own top generators | `own.py top 1`, `own.py top 2` (`own_top_*.txt`, `.json` byte-identical) | 11 s each |
| Own boundary faces and sample | `own.py boundary 3` (`own_boundary_3.txt`) | 21 s |
| Own top Hilbert polynomial (Dp) | `own_hilb.py top` (`own_hilb_top.txt`) | 319 s |
| Own boundary | `own_hilb.py boundary` (`own_hilb_boundary.txt`) | 25 s |
| Ideal equality with X88 | `own_hilb.py compare` (`own_hilb_compare.txt`) | 46 s |
| Macaulay ranks mod 1000003 | `own_hilb.py macaulay` (`own_hilb_macaulay.txt`) | 11 s, 0.5 GB |
| Excess location, mod 32003 | `own_hilb.py locate top`, `own_hilb.py locate sample` (`own_locate_*.txt`) | 4-5 s |
| Equation (2) | `own_surface.py` (`own_surface.txt`) | 1 s |

The full-profile sample in characteristic 0 (`own_hilb.py sample`, ordering Dp) was stopped by its 1800 s limit. That
run is unfinished, not a result (`own_hilb_sample.txt`). The mod-p `locate sample` run replaces it.
