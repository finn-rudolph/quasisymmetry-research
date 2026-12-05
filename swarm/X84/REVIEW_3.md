# Review of the X84 second continuation (5 Dec 03:16-05:02): both p > 1 nodes closed, one node left

Referee (Opus), 5 Dec. Third review of X84; `REVIEW.md` and `REVIEW_2.md` stay as they are. Read: `BRIEF.md`
(Second continuation), `result.md`, `NOTES.md`, `INBOX.md`; `region_I.md`, `outer_faces.md`, `speed_faces.md`,
`intermediate.md` line by line; `fast.md` again (for the upgrades below); the scripts these cite and their
transcripts. Cores 0-7, at most 3 GB. Three parts were checked by forks of this referee (same instructions, separate
cores, 1 GB each): A the intermediate pair, B the conic at 1 < p < 2, C the conic at p >= 2. Their reports are
`review/c3/A_report.md`, `B_report.md`, `C_report.md`; the referee read them and spot-checked their files. Own scripts
and logs in `review/c3/` (not committed). The graph is unchanged.

**Summary.**

- **The forced tie is closed: ACCEPTED** (local argument). The stationary-quadratic family dies at second order
  (strict valuations) or at cubic order (p = 3/2, m = 1), at every complex profile with omega_F != 4, in both
  orientations. With REVIEW_2 verdict 1 (affine pair) nothing is left of the forced tie.
- **The unforced stationary conic is closed:**
  - region I (1/2 < delta < 1, 2 delta < p): **ACCEPTED**, uniformly in (p, m) and the profile;
  - p >= 2 off region I, every omega_F: **ACCEPTED**, with one harmless coding error corrected (K_0 was set to zero
    at omega_F = 4);
  - 1 < p < 2 off region I: **accepted in outline**. The decisive last point (p, m) = (3/2, 1/2) is re-derived by a
    different row choice, conditions and obstruction both (ACCEPTED). Of the three exceptional ratios
    F/(VL) = 1, -1/3, 1/4 on the tie p = 2 delta, 1/4 is checked at one valuation (accepted in outline); 1 and -1/3
    are reproduced but not re-derived: **CLAIM**.
- **Two inputs from the first review are upgraded** (own re-derivation, done here):
  - REVIEW verdict 4 (every unforced p > 1 conic is one stationary plus one affine position) from CLAIM to
    **ACCEPTED**: the Euler combination, its support and its two forms, and the 3 x 3 minor of the two-moving conic,
    all in an own engine;
  - REVIEW verdict 3 (intermediate node: both positions affine, 16UV = U + V - F_0) from accepted in outline to
    **ACCEPTED**.
- **The intermediate pair is narrowed, not closed.** Closed (ACCEPTED): F_0 = 0 with ordinary rates for every
  0 < m < 1, and the singular factor r^2 + 4r + 1 = 0. Open: the equal rate r = 1 (three loci) and F_0 != 0 (the
  transverse layer and four singular charts).
- **Frontier on the h_F != 0 tree: 3 coarse nodes before, 1 after** (the intermediate pair), plus two
  exceptional ratios at CLAIM level. P3's failure test is not met.
- **Continuation:** worthwhile, on the intermediate pair only. It does not fit in one 4 h lane (forks' estimate
  12-20 h for everything). See "Next steps".

## Verdicts

### 1. Region I and the forced stationary-quadratic family (`region_I.md`): ACCEPTED (local argument)

- **Statement.** Stationary position c, moving position d, p > 1, omega_F != 4, every complex profile. Neither root of
  the transverse equation survives:
  - region I, 1/2 < delta < 1 and 2 delta < p (F the smallest small quantity), including the tie A = L (m = 1);
  - delta = 1/2 (F a unit), the axial root: the stationary-quadratic family of the forced tie.
- **Proof read line by line.**
  - Scaled chart A = F u, L = F l, T = -b F u^2, e = -b F^2 l u^2 (b = omega_F - 4). The normalized rows are
    polynomials in (P, z, A, L, F, T, e). I checked that no raw monomial has a positive T power without an L or A
    factor and that the only negative T powers in the rows used are T^-1 A^2 in C3 (the F term) and T^-1 L A^3 in
    H30 (the K-term); H40, not used, has T^-1 L^2 A^4 = -L^2 A^2 F/b (`R_pureT.txt`). So after the substitution every row is a polynomial in (F, u, l, w, y): regularity in F
    is automatic, divisibility by F^k is the content, and the Taylor coefficients computed with F a unit are the
    scaled ones.
  - The two roots w = 0, -1/(16V) of H30's quadratic symbol are simple; the W30/W31 graph has unit determinant in the
    scaled normals (F^3 times a unit monomial in the ordinary ones).
  - Strict comparisons: v(A) < v(L): the u^2 coefficients 14/3, 175/54 are units. v(L) < v(A): the axial u l
    coefficient (1/c + 4K/b)/3 is nonzero because c-bar is transcendental over the profile field; the affine one is
    4K/(3b), and at K = 0 every u l^k coefficient vanishes (the free-L identity of REVIEW_2 verdict 1), so 175/54 u^2
    leads.
  - Tie v(A) = v(L): subtracting the H41, H42, T_P cubic coefficients gives B(R) = G(R) = 0 in residue, F small or a
    unit; B = 0 makes R-bar = c-bar S-bar a complex scalar, the H30 second-order relation 14R + 1 + 4cK/b = 0 then
    forces K = 0, R = -1/14, b = 33/40, and G = -1728/35 != 0. On the affine root H41 - H42 is a unit times F S^3.
  - The frozen-speed device is the one accepted in REVIEW_2 verdict 1; the actual-derivation checks below test it
    again.
- **Evidence, own** (`review/c3/R_region.py`): the REVIEW_2 fixed-valuation chart with the actual derivation
  (`review/c2/own_conic.build`, rows `review/eng.py`), every profile symbolic (omega_F = 4 + w4), own normal solve
  (W31 then W30 at small F; a joint W30/W31 solve at F a unit, where the W31 pivot alone is not a monomial). The
  region_I.md formulas for H30 (second order), H41, H42 and T_P (cubic, with the C-terms at F a unit) come out
  exactly at:
  - (3/2, 1), the forced tie, axial; also reflected (H41 changes sign, as a W-odd row);
  - (5/3, 1), the region-I tie, both roots, at orders 9 and 11 (stable); reflected at order 9;
  - (4/3, 3/4), u l leading, both roots, K general (orders 15 and 18) and K = 0 affine (175/54 u^2 at q^16);
  - (2, 10/7), u^2 leading, delta = 4/7 close to 1/2, both roots (orders 12 and 14);
  - (2, 3/2) and (5/4, 3/4), forced and strict, axial, K general and K = 0.
  Together with REVIEW_2's seven T_P samples this checks every coefficient the proof uses, at general profile, in an
  engine independent from the lane's frozen chart.
- **Reruns.** `region_certificate.py review / lane / reflected` and `region_second.py` byte-identical (4-6 s).
- **Scope.** Every p > 1 in region I and on delta = 1/2, every complex profile with omega_F != 4, both
  orientations. Note: `region_second.py` checked only the lane's "fixed" profile (h_F = -1, most profiles 0); the own
  runs above cover the general profile.
- **Missing.** Nothing for the local argument.

### 2. Upgrade of REVIEW verdict 4: unforced conics are stationary-affine: ACCEPTED (local argument)

- **Statement** (`fast.md`, first two sections). At a generic position prime with p > 1 and an unforced valuation
  (delta > 1/2 for omega_F != 4, delta > 0 for omega_F = 4), on the two conics of X78's plane field, the common part
  (S = 0, u != 0) and the smooth two-moving part (u S != 0) do not occur. Only one stationary and one affine position
  remain.
- **What was missing** (REVIEW verdict 4): an own derivation of the two Euler forms and of the 3 x 3 minor.
- **Own Euler combination** (`R_euler.py`, 1 s). Built on the referee rows with the referee's own derivation
  `eng.D`, with W31 in the lane's normalization (eng/t, as `compare_lane_rows.txt` gives):
  - support: (1,1,5) and (2,0,6) are the only minimal monomials on all of p > 1, delta > 0, at every profile, strictly
    on delta = 1; and (1,1,5) is the unique minimum at p = 1, 0 < m < 1;
  - the (1,1,5) part is exactly -16 t x (c5 + d5);
  - on the crossing c_k = u^k c, d_k = (-u)^k d the two forms are -16 X u^5 (c - d) and -256 c d u^6 (c + d), as in
    `fast.md`;
  - control: with the referee's own W31 normalization the support check fails and the forms change, so the test is
    sensitive.
  The logic (delta < 1, delta > 1, and delta = 1 where (X + 16cdu) c + (-X + 16cdu) d = 0 forces c d u = 0) was
  already checked in REVIEW.
- **Own two-moving chart** (`R_smooth.py`, 3 s). Frozen chart with P = e Dc and V = e Dd both units,
  n = z/c - u^2, small (n, L, A, F, T), own row normalization:
  - every row vanishes at n = L = A = F = T = 0 for arbitrary P, V (the conic is exact);
  - the T column is zero in every row;
  - the W31 n-column is -192 c d S^3, and the reduced 3 x 3 (H30, W30, H41 in L, A, F) after eliminating n is
    entry for entry the matrix of `fast.md`;
  - the 4 x 4 determinant of (W31, H30, W30, H41) in (n, L, A, F) is -32768 S^6 c^2 d^3 u^8; at omega_F = 4 that of
    (W31, W30, H41) in (n, L, A) is -24576 S^6 c^2 d^3 u^6. Both are unit monomials.
- **Level of the resulting fact.** The local argument is ACCEPTED. It inherits X78's plane-field reduction (accepted
  in outline).

### 3. Upgrade of REVIEW verdict 3: intermediate node, both positions affine: ACCEPTED (local argument)

- The missing item was an own derivation of the sole initial monomial -16 X d^5(c + d) of the Euler combination over
  0 < m < 1. `R_euler.py` gives it (verdict 2). The rest was checked in REVIEW verdict 3.
- So 16UV = U + V - F_0 with U, V differential constants is ACCEPTED as a local statement; it inherits X78's
  reduction to the generic position prime (accepted in outline).

### 4. The stationary conic at p >= 2 off region I, and the rate bound (`outer_faces.md`): ACCEPTED (fork C)

- **Statements.**
  - (a) Rate bound: v(P) >= min{v(A), v(L), v(F), v(e)/2} on the stationary conic, every p > 1, every omega_F.
  - (b) p > 2, delta > 1 (omega_F != 4) and p > 2, every delta > 0 (omega_F = 4): the three faces (centre leading,
    centre ~ sqrt(e), sqrt(e) leading) have the unit ideal.
  - (c) p > 2, delta = 1, omega_F != 4: the face forces f = -12, w = 0; the exact base model c' = 0, d' = V,
    V' = A V, A' = -A^2, F = -12 c A V; its first L-perturbation needs 32k = 5 and 16 omega_F = 67 with
    k = c K_0/(4 - omega_F), impossible since c-bar is transcendental.
  - (d) p = 2: delta > 1 face, the triple tie delta = 1 (omega_F != 4 and = 4), and omega_F = 4 with delta < 1: unit
    ideals.
- **Evidence** (fork C, `review/c3/C_*`):
  - reruns of all 13 transcripts byte-identical (15-109 s);
  - own engine (eng.py rows with every Laurent term, own solves): the lane's angular polynomials equal the own leading
    coefficients times unit monomials at (2, 1), general profile; derivative rows agree up to the frozen-speed Euler
    term beta a (row), which stays in the ideal;
  - (a): rows vanish on a = l = f = j = 0 (pure conic, no pure positive T powers); column rank 4 (omega_F != 4, also
    without DDH) and 3 (omega_F = 4);
  - (b): own unit ideals at (5,3), (4,2), (3,1), general profile, and at an omega_F = 4 sample (Singular, units
    inverted);
  - (c): the base model kills the top part of all 13 rows; at (3, 2), both orientations, the face ideal is
    (W, f + 12), and the own 3 x 3 minors of (dW, df, l-column) vanish only at 512 c K_0 + 15 = 0 and 16 w4 = 3,
    i.e. 32k = 5, 16 omega_F = 67;
  - (d): own Groebner bases [1] (the triple tie at (2, 1), general profile, 19 s).
- **Correction** (fork C): at omega_F = 4 the lane's angular code sets K_0 = 0 (Errors 1). Redone with c K_0 free, the
  two affected ideals (p = 2 triple tie at omega_F = 4; the A = L tie at omega_F = 4 for 1 < p < 2) are still [1].
- **Coverage** for p >= 2 is complete: for p > 2, L never leads; v(x) >= 0 lies in delta > 1; x = 0 identically is
  impossible (Dx = h_F != 0 there); omega_F = 4 covers every delta > 0.
- **Missing.** Nothing for the local statements.

### 5. The stationary conic for 1 < p < 2 off region I (`speed_faces.md`): accepted in outline; one locus CLAIM (fork B)

Cones (o = omega_F): o != 4: the tie p = 2 delta (F = L < A) and strictly speed-leading (p < 2 delta); o = 4: centre
leading, the A = L tie, strictly speed-leading. Fork B checked this list: ACCEPTED (for p < 2 the centre never leads
alone when o != 4).

| Result (hypotheses) | Grade | Evidence |
|---|---|---|
| (a) Strictly speed-leading axial sheet, every profile, o = 4 included: needs a/j -> 32, then two incompatible conditions | accepted in outline | own T_P units at (3/2, 0), (5/4, 1/2), (4/3, 2/3) at o = 4; at (3/2, 1/2) an own route (X from H30) gives (24 w4 - 1) in all H4 rows and then T_X = 2048 c^2 V^2 (32 c K_0 + 2 w4 - 1), incompatible by transcendence (orders 7 and 8 agree). Missing: a uniform own derivation |
| (b) Strictly speed-leading affine sheet: only m = p - 1 with a/j = 256/9 (o = 4 included) | accepted in outline | own: all five H4 rows carry (256 c V - 9 X) at delta = 1, p = 4/3, 3/2, 5/3; unit lowest coefficients at delta != 1; the o = 4 cubic forms (8V - 5X^2), (12V - 7X^2) at (4/3, 2/3). Missing: a uniform own derivation |
| (c) Equal-correction sheet: K_0 = 0, omega_F = 1657/352, (cV)^2 = -297/370688 and p = 3/2, m = 1/2 | ACCEPTED at p = 3/2; uniform in p accepted in outline | own (X from H42, the lane uses H41): H30, H41, H43 give a rank-3 linear system in (c K_0 y, w4 y, y), y = (cV)^2, with the unique solution of the lane, without transcendence; at p = 4/3 and 5/3 the lane's two entries reappear |
| (d) The last point (3/2, 1/2): tangency fails, T_X = -764060/294849 and T_V = -796821/(8386816 c) at q^2, both signs, both orientations | ACCEPTED | own route (X from H42, V from H30); the precision is checked: v(dH30/dP) = 2, v(dH42/dP) = 3, v(dH30/dX) = 5 |
| (e) The tie p = 2 delta with F/(VL) separated from 0, 1, -1/3, 1/4 | accepted in outline | reruns; minors ((f-1)^2), the coefficient -4kf/3, the gcd 8(3f+1)^2(4f-1) reproduced. Own (`B_ftie.py`, (4/3, 2/3), numeric profile with omega_F = 1/2, rows built symbolically and evaluated at rational c, d, X): at nine values of f the lowest affine H30 and H41 coefficients are the lane's H2(f), B3(f) times f-free constants, the axial H30 the lane's axial coefficient; on this slice H2, B3 have no common root. K_0 != 0 kills the affine sheet at first order; the axial sheet does not use K_0. Missing: the third DW coefficient (needed for all omega_F) in a second engine |
| (f1) F/(VL) = 1/4 | accepted in outline | own (`B_ftie.py ratio=1/4`, same valuation, numeric profile, V = V0 (1 + mu)): W30 on the H30 graph has q^6 coefficient with numerator 49 (10192 omega_F - 39085) at omega_F = 1/2, the lane's coefficient; at omega_F = 39085/10192, mu solved from W30, H41 is nonzero at q^7 (same at orders 9, 10); also with K_0 free. Missing: a second profile or symbolic profiles |
| (f2) F/(VL) = 1 and -1/3 | CLAIM | reruns identical, argument read. An own solve stops at the vanishing P-pivots; needed: a chart with t = q^6 at -1/3 (n ~ a^(1/2)) and the division by the two base models at 1 (about 1-2 h) |

- Reruns: all 21 transcripts byte-identical (2-293 s).
- Note: `speed_last.py` hard-codes omega_F, K_0 and sigma^2 from the lane's elimination; its three transcripts
  certify the obstruction only. Item (c) now certifies the conditions.
- **Missing for ACCEPTED of the node.** Own checks of (f2), of the third DW coefficient in (e), and uniform own
  derivations of (a), (b). For accepted in outline throughout: (f2) only.

### 6. The intermediate affine pair (`intermediate.md`) (fork A)

Setting: p = 1, 0 < m < 1, U = res(t Dc), V = res(t Dd); at F_0 = 0, r = 16U - 1 and V = (1 + 1/r)/16. All 32
certificates rerun byte-identically; the three Groebner certificates [1] are reproduced by Singular std over Q on the
lane's generator lists; fork A's own chart (`review/c3/A_own.py`, eng.py rows, own solves) reproduces the decisive
coefficients.

| Result | Grade | Own evidence |
|---|---|---|
| V1. Free affine vanishing (six rows zero at 1, A, T, A^2) and the two-normal determinant | ACCEPTED | determinant at 8 rates (equal up to the factor 16V - 1 of the normal choice); vanishing through q^4 at m = 1/3, general profile |
| V2. 0 < m < 1/2, F_0 = 0, ordinary r: the AT equation has position gcd (r+1)^3 in both alternatives | ACCEPTED | AT coefficients of six rows at 8 rates, general profile (profile- and F-free); T^2 parts at 2 rates; own gcd |
| V3. 1/2 < m < 1, F_0 = 0, ordinary r: the quartic, chi, then rank 3 in (r - r0, tau, A) | ACCEPTED | cubic forms at 5 rates; own elimination gives the quartic; transverse columns at m = 3/4 (after a chart shift); Singular [1] |
| V4. m = 1/2, F_0 = 0, ordinary r: the sextic and its transverse kill | ACCEPTED | the full physical weight-4 field equal at r = 2, -3 (all 12 rows); Singular [1] |
| V5. r^2 + 4r + 1 = 0, F_0 = 0, every 0 < m < 1 | ACCEPTED | H_T, M_AT, M_TT, the radial A^2/T pair and the K_0 term reproduced; Singular [1]; the augmented determinant itself only in the lane's two row generators |
| V6. F_0 != 0 (m = 1/2, omega_F != 4, K_0 = 0): finitely many rate pairs at each profile on the ordinary chart | accepted in outline (a necessary condition, not a closure) | reruns; logic; no second engine for R or P |
| V7. r = 1, F_0 = 0, o = 4, K_0 = 0, m >= 1/2: bounded displacements and the simple unbounded roots excluded | accepted in outline | reruns; logic of the weighted bounds checked; no second engine for 3585/3525 and -64 X Z^2/3 |
| V7. r = 1: the double direction A = o(z^4), r - 1 = 128 c z - 8192 c^2 z^2 + o(z^2) | CLAIM (an identification, not an exclusion) | reruns |
| V7. The exact static base c' = 1/8 + k c, d' = 1/8 - k d | ACCEPTED | own: all 13 eng rows vanish, a perturbed control does not |

With verdict 3, V1-V5 are local statements resting only on X78's reduction (accepted in outline).

## Errors and overstatements

1. **K_0 = 0 at omega_F = 4 in the angular code** (fork C). `angular_system.py:16` substitutes
   lFG = ((4 - o) K/c - o omG)/2, which at o = 4 forces K_0 = 2 lFG + 4 omG = 0. The rows DB, DB2 contain
   -4 c K_0 a^3 l^2 and -2 c K_0 a^3 l^2 at o = 4; they are dropped in `angular_gb_four_triple.txt` (p = 2, delta = 1)
   and `angular_gb_four_la.txt` (1 < p < 2, A = L). Correct: with c K_0 free both ideals are still [1]
   (`review/c3/C_four_fix.txt`). `outer_faces.md:7` ("equations free of the singular radial term") holds for H30
   only. No conclusion changes.
2. **H40's Laurent term is omitted** in `stationary_chart.py` (fork C): L^2 A^4/T times
   -(2/3) omF omG^2 - 2 omF lGG - (4/3) omG lFG - 2 mFGG. Harmless: DJ (where it would enter at weight 5) is used
   only on faces with l a f = 0 and never in a basis or rank. `outer_audit.txt`'s "all 13 coincide" runs both raw
   tables through the same chart code, so it is not evidence for that term.
3. **Precision of the last point** (`speed_faces.md:71`). The argument names only the row orders. It also needs
   v(dH30/dP) = 2 and v(dH41/dP) = 3 on the W30 graph; both hold (fork B).
4. **`result.md` line 16 and line 38: understatements.** "The earlier reduction of all unforced p > 1 conics to this
   configuration is still graded CLAIM" and "the intermediate classification accepted in outline": both are now
   ACCEPTED (verdicts 2, 3).
5. **`result.md` line 3 and the table, 1 < p < 2: overstatement of the grade only.** "Both p > 1 nodes close locally"
   holds, but at 1 < p < 2 it rests on two exceptional ratios (verdict 5(f2), CLAIM) and on the sheet reductions
   (accepted in outline).
6. **`result.md` line 3, "The equal-rate case and the half-wall with F_0 != 0 are the remaining loci": correct, but
   the equal-rate locus is larger than the paragraph at line 30 suggests.** The bounded and simple-root exclusions
   hold only for o = 4, K_0 = 0, m >= 1/2. Open at r = 1: every 0 < m < 1/2 (any o, K_0); 1/2 <= m < 2/3 with
   K_0 != 0; and the double direction (fork A).
7. **Minor.** `result.md` line 11 ("fails its normal-graph tangency or its cubic rows"): off the tie the failure is
   the second-order H30 row on the W graph, not a tangency. `speed_faces.md:49` ("The sole open supercritical
   location") is an intermediate statement closed later in the same file. `region_second.py` and
   `outer_second.py` use the "fixed" profile only; the own general-profile runs (verdicts 1, 4) supersede them.

## Relation to the graph

The proposals of X83 REVIEW, X84 REVIEW and REVIEW_2 are not merged yet. The texts below amend X84 REVIEW
"Relation to the graph" entry 3 (as amended by REVIEW_2) and entry 4.

1. **Entry 3, replace the whole entry by:**
   - **[ACCEPTED local arguments; inputs accepted in outline] Generic-position configurations of a threefold (X84).**
     At a prime over the generic point of t = 0 with independent position residues c, d and p >= 1, every complex
     profile:
     - p > 1, unforced: only a stationary position with an affine partner (ACCEPTED, X84 REVIEW_3 verdict 2: Euler
       combination and two-moving minor re-derived in an own engine). This configuration is excluded:
       - in region I (1/2 < delta < 1, 2 delta < p, omega_F != 4) and for p >= 2 at every omega_F: ACCEPTED
         (REVIEW_3 verdicts 1, 4; own engines at general profile);
       - for 1 < p < 2 off region I: accepted in outline (verdict 5), except the two ratios F/(VL) = 1, -1/3 on
         p = 2 delta, which are CLAIM.
     - forced tie delta = 1/2, omega_F != 4: excluded (affine pair: REVIEW_2 verdict 1; stationary-quadratic family:
       REVIEW_3 verdict 1). ACCEPTED.
     - p = 1, 0 < m < 1: both positions affine with 16UV = U + V - F_0 (ACCEPTED, verdict 3). Excluded for F_0 = 0
       with r = 16U - 1 != 1 (ordinary rates and r^2 + 4r + 1 = 0), every 0 < m < 1 (ACCEPTED, verdict 6, V1-V5).
       Open: r = 1, and F_0 != 0 (then m = 1/2, omega_F != 4, K_0 = 0, finitely many rate pairs per profile on the
       ordinary chart, accepted in outline).
     - Uses X78's reduction to the generic position prime (accepted in outline, on X75's velocity input).
2. **[a6f912ca] Missing (1), as proposed in REVIEW Relation 4: replace** "threefolds: the three generic-position
   configurations of X84 (entry 3)" **by** "threefolds: the intermediate affine pair at p = 1 on r = 1 and on
   F_0 != 0 (X84 REVIEW_3, open questions 1-2), and the exceptional ratios F/(VL) = 1, -1/3 at 1 < p < 2 (CLAIM)". The rest of
   that proposal stands (dim S <= 3 is still X75's CLAIM).
3. **[29f45d4d] (b):** add "the unforced supercritical and forced-tie configurations at a generic position prime are
   excluded (X84; entry 3)".
4. No fact is contradicted.

## Open questions

1. **Equal rate r = 1 at the intermediate node** (F_0 = 0, U = V = 1/8). Three loci:
   - (a) 0 < m < 1/2, every omega_F and K_0: the two-normal determinant has a double zero; nothing is computed.
   - (b) 1/2 <= m < 2/3 with K_0 != 0 (omega_F = 4): the radial Laurent term S = (4/3) K_0 A^3/T survives.
   - (c) K_0 = 0, m >= 1/2: the double direction A = o(z^4) near the exact family c' = 1/8 + k c, d' = 1/8 - k d,
     whose rates are not constant. Does the first centre correction to this family obstruct?
2. **F_0 != 0** (m = 1/2, omega_F != 4, K_0 = 0):
   - (a) the transverse layer at the finitely many rate pairs on the curve P (bidegree (13, 13)) and on the minor
     Phi, uniformly in the remaining profiles;
   - (b) U = 0 or V = 0;
   - (c) the normal factors 3hr - h - r - 1 and 4hr + h + r.
3. **The exceptional ratios** F/(VL) = 1, -1/3 at 1 < p < 2 (verdict 5(f2)): an own re-derivation.
4. **dim S <= 3** (X75 verdict 9) remains the one CLAIM under the threefold half of (T).

## What it answers

- **The brief** (REVIEW_2's order and stop rule): region I uniformly, including the forced family: done; the tie
  lines and omega_F = 4: done, and beyond (all of p >= 2 and of 1 < p < 2); the intermediate pair: begun and
  narrowed. The restated stop rule was applied correctly: every algebraic rate was carried one layer beyond its
  creation, and no split was counted as a survivor.
- **P3's test on the h_F != 0 tree.** Not met: 3 coarse nodes before the session, 1 after. The session used its 1.8 h.
- **Premise.** Right: these are exactly the generic-position configurations (T) needs at h_F != 0.
- **What follows for (T) at h_F != 0**, on the grades above. (T) at h_F != 0 reduces to:
  - the intermediate pair on the loci of open questions 1-2;
  - the exceptional ratios F/(VL) = 1, -1/3 at 1 < p < 2 (CLAIM; an own check is cheap);
  - the inputs dim S <= 3 (X75, CLAIM), X78's reduction to the generic position prime and the surface exclusion's
    inputs (both accepted in outline).
  Every G result here holds at every complex profile, h_F = 0 included; only surfaces used h_F != 0.

## Tools and techniques

- **F as a coefficient in a scaled chart** (`region_I.md`). When the number of F-orders below the test order is
  unbounded (delta -> 1/2), substitute A = F u, L = F l, T, e as monomials in (F, u, l): the rows become polynomials,
  the normal graph is regular at F = 0, and Taylor coefficients computed with F a unit are the scaled ones. It
  unified the forced and unforced families and closed region I uniformly. Reusable wherever a small parameter's
  valuation can approach zero.
- **Solving a row for a residue constant** (`speed_last.py`): when a necessary condition fixes a relation among
  differential constants (here X = (256/9) c V and (cV)^2 = sigma^2), solve one row for that constant as a normal and
  test the tangency of the resulting graph. A nonzero constant defect closes the locus. The same device should test
  the exceptional loci left at the intermediate node.
- **Own fixed-valuation re-derivation with a different normal choice.** Fork B's check of the last point (X from H42
  instead of H41) re-derived both the necessary conditions (a rank-3 linear system, no transcendence needed) and the
  obstruction. A cheap pattern for decisive endpoints.
- **The exact Euler combination** is a profile-uniform exact consequence; at p = 1 its sole initial monomial is
  -16 t x d^5(c + d). On the exact equal-rate family c' = 1/8 + k c, d' = 1/8 - k d one has
  d^5(c + d) = k^4 (1/4 + k (c - d)), so its A-linear term is -4 X k^4 A (heuristic: it bounds k against the next
  weights; the displacement terms of the static rows enter at the same order and must be computed).

## Important

1. **The forced tie and the unforced conic are closed** (verdicts 1, 4, 5): ACCEPTED in region I, on the forced tie
   and at p >= 2; accepted in outline at 1 < p < 2 except two exceptional ratios (CLAIM).
2. **Two inputs are upgraded by this review**: REVIEW verdict 4 (CLAIM -> ACCEPTED) and verdict 3 (accepted in
   outline -> ACCEPTED). `result.md` still lists them at the old grades.
3. **One coarse node is left at h_F != 0: the intermediate pair**, with a larger equal-rate locus than `result.md`
   line 30 suggests (Errors 6).
4. **A coding error with no effect**: K_0 = 0 was imposed at omega_F = 4 in the angular code; the two affected unit
   ideals hold with K_0 free (Errors 1).

## Next steps

1. **Further lane on the intermediate pair: worthwhile.** It is the last coarse node for the threefold half of (T)
   at h_F != 0, the method has closed every other node, and each locus has an explicit next computation. It does not
   fit in one 4 h lane (forks' estimate 12-20 h in all; the lane's own 1-2 h per chart). Proposal:
   - **Lane 1** (Astra, effort max, repository, 4 h, 3 GB, the cluster; brief by a brief writer), the mechanical
     loci first, each re-used from an existing script:
     - open question 1(b): the equal-rate charts with S = (4/3) K_0 A^3/T as an extra column (template:
       `critical_singular_forcing.py`);
     - open question 2(b), 2(c): U = 0 or V = 0, and the two normal factors, by augmented three-normal charts
       (templates: `critical_augmented.py`, `critical_singular_forcing.py`);
     - open question 1(a): r = 1 at m < 1/2 by a weighted blow-up in (r - 1, z, A, T), first at one valuation
       (m = 1/3), then uniformly;
     - stop rule as in REVIEW_2.
   - **Lane 2** (after lane 1, or beside it on other cores): the two hard loci.
     - Open question 2(a): the transverse layer at F_0 != 0 at the finitely many rate pairs; rank of the three-column
       matrix over the function field of each component of P and Phi (full rank at random F_p points first, then
       the rank-drop locus exactly). Heavy elimination may need the cluster.
     - Open question 1(c): perturb the exact family c' = 1/8 + k c, d' = 1/8 - k d by the centre; compute the first
       solvability condition (Melnikov type) in the residue derivation; the Euler combination (Tools) gives one
       necessary condition.
   - Second engines ready: `review/c3/A_own.py` (p = 1 chart), `review/c2/own_conic.py` (fixed valuation),
     `review/eng.py` (rows).
2. **A short referee-sized check** (Opus, 1-2 h, 2-3 GB): the exceptional ratios F/(VL) = 1, -1/3 at 1 < p < 2
   (open question 3), extending `review/c3/B_ftie.py` (a t = q^6 chart at -1/3; the division by the two base models
   at 1). It would make the 1 < p < 2 node accepted in outline throughout.
3. **Alternative route, exploratory** (REVIEW open question 3, unchanged): the (t, x, c) projection for threefolds.
   If it excludes the strictly dominant position velocity, it bypasses the intermediate node altogether. Worth one
   exploratory lane if lane 1 stalls on open question 1(c) or 2(a).
4. **For the graph merge:** REVIEW Relation 1-4, REVIEW_2 Relation 1-2 and this review's Relation 1-3 together.
   dim S <= 3 (X75 verdict 9) is the input that most needs an upgrade after the intermediate node.

## Reproduction (this review)

From the repository root, `env SW_CORES=<cores> SW_MEM_GB=1 swarm/sw run X84 swarm/X84/review/c3/<script> <args>`.

| Command | Output | Time | For |
|---|---|---|---|
| `R_region.py 2 2 3 5 axial [reflect]` | `R_region_223_axial_refl.txt` | 10 s | verdict 1, forced tie |
| `R_region.py 3 3 5 9 axial/affine [reflect]`, `... 11 ...` | `R_region_5_3_*.txt`, `R_region_335_*_refl.txt` | 11-138 s (0.9 GB at order 11) | verdict 1, region-I tie |
| `R_region.py 12 9 16 15/18 axial/affine`, `12 9 16 22 affine Kzero` | `R_region_12_9_16_*.txt` | 2-10 s | verdict 1, u l leading |
| `R_region.py 7 10 14 12/14 axial/affine` | `R_region_7_10_14_*.txt` | 2 s | verdict 1, u^2 leading |
| `R_region.py 2 3 4 6 axial`, `4 3 5 8 axial [Kzero]` | `R_region_2_3_4_*.txt`, `R_region_4_3_5_*.txt` | 3-6 s | verdict 1, forced strict |
| `region_certificate.py review/lane/reflected`, `region_second.py` | `R_rerun_*.txt` (identical) | 4-6 s | verdict 1, reruns |
| `R_pureT.py` | `R_pureT.txt` | 1 s | verdicts 1, 2 |
| `R_euler.py lane`, `R_euler.py eng` (control) | `R_euler_lane.txt`, `R_euler_eng.txt` | 1 s | verdicts 2, 3 |
| `R_smooth.py gen`, `R_smooth.py o4` | `R_smooth_gen.txt`, `R_smooth_o4.txt` | 3 s | verdict 2 |
| fork A, B, C scripts and reruns | `A_*`, `B_*`, `C_*` (times in `A_rerun_log.txt`, `B_TIMES.txt`, `C_rerun_times.txt`) | 1 s - 16 min | verdicts 4-6 |

No run was stopped by a limit except fork B's and fork C's exploratory runs listed in their reports (killed at the
1 GB cap; none is used). No cluster request.

## Addendum 2026-12-05: the ratios F/(VL) = 1 and -1/3 (verdict 5 (f2), open question 3)

Late referee (Opus), cores 8-11, 3 GB; the check proposed in "Next steps" 2. Own scripts in `review/c4/`:
`D_exc.py` (extends `review/c3/B_ftie.py`, which is unchanged), `RUN.sh`, transcripts, `TIMES.txt`. Rows from
`review/eng.py`, chart from `review/c2/own_lib.py` (the build of `own_conic.py` copied, with a q weight option and
extra small symbols). No lane code. The graph is unchanged.

**Chart.** t = q^N, x = X q^-M, D = q^-K E on the tie K = 2M: L = q^(K-N), a = cA/L = c X q^(N-M), and
f = F/(VL) = (4 - o) X^2/V exactly. With V = V0 (1 + mu), V0 = (4 - o) X^2/f0, one has f = f0/(1 + mu) with mu a free
small unknown of any valuation. Profiles: fork B's sample (o = 1/2, K_0 = 0) and a second one (o = 7/3,
K_0 = 479/48); c, d, X at two rational points; both orientations.

**f = -1/3: accepted in outline** (was CLAIM).
- P = L (phi + n) with the exact affine rate phi = (1 - f)/(16 - L/V). After z <- W31, W30 at q = 0 is
  n (7 mu + 48 n) times a unit: no term linear in n alone (the degenerate w-pivot), while the a-coefficient is a unit.
  So W30 is q-regular of order N - M, and H41 is reduced modulo W30 by Weierstrass division (the lane's IFT in a).
- On W30 = 0, H41 = n^3 (b + O(n, mu)): every term is divisible by n^3, through weight 7 at p = 4/3 (mu^4 n^3
  included) and through weight 4-5 at the other valuations. The normalization-free ratio
  [n^3]/(a-coefficient) is -6912/49 = (8/7)/(-7/864), the lane's limit 8/7 over its column -7/864 in
  `meet_forms.txt`. The same ratio holds:
  - at p = 6/5 (s >> a, q weight 1), 4/3 (s ~ a), 3/2 and 8/5 (s << a);
  - at both profiles, K_0 = 0 and K_0 != 0;
  - at the second point, and in the reflected orientation.
  H42, H43 and H44 give the same ratio. H30 gives [n^2]/(a-coefficient) = 72/7 = (16/63)/(2/81).
- So H41 = 0 forces n = 0, hence a = 0: the ratio is excluded. Side remark: at p = 6/5, H40 on W30 = 0 has n^2 q mu^2
  terms (weight 5). H40 is not used.

**f = 1: accepted in outline** (was CLAIM).
- Method. The units stay symbolic for the derivative rows: E is the actual derivation with z eliminated, and the
  lane's normalization is used (DW = E(W30), DB = E(d H41), DB2 = E(d H42)). Then c, d, X are made numeric and
  omega_F = 4 + w4 is kept symbolic.
- Base pair. Every row and derivative row at q = 0 (a = s = 0) is divisible by b0 = w (16 (1 + mu) w - mu), which
  vanishes on both base rates.
- Graph. G_R = (C_W R - C_R W)/q. G_H41 has the unit w-pivot -67228 w4^3/295245, and its graph at q = 0 is the affine
  rate mu/(16(1 + mu)). Any solution lies on this graph.
- K_0. G_H30 at the meeting point is nonzero at both K_0 != 0 profiles and zero at K_0 = 0, which forces K_0 = 0.
- Coefficients on the graph (K_0 = 0). W = q^2 O(q, mu). G_DW, G_DB, G_DB2 and H30 itself are q^2 times
  -16807 w4^2 (8 w4 + 3)/1062882, 2401 w4^3 (3280 w4 + 2907)/57395628, -2401 w4^3 (2608 w4 + 2655)/57395628 and
  -128 w4 (10 w4 + 3)/729. These factors are 8o - 29, 3280o - 10213, 2608o - 7777 and 10o - 37: exactly the lane's
  four roots (`meet_certificate.txt`). The same four factors appear:
  - at p = 4/3 and p = 3/2;
  - at the second point;
  - in the reflected orientation.
- Degree check. Up to (q, mu)-degree 5 (order 11) every term of G_DW, G_DB and G_DB2 has the factor q^2, so there is
  no mu^k or q mu^k term.
- Conclusion. The roots are pairwise distinct, so the ratio is excluded.
- Side remark: G of E(H30) has different second coefficients at p = 4/3 (590 w4 + 237) and at p = 3/2 (670 w4 + 261).
  It picks up s-terms. It is not used.

**Scope and what is missing for ACCEPTED.**
- Fixed valuations only, as for f = 1/4 in verdict 5 (f1). For f = 1 there are no own runs at p < 4/3 (s >> a): the
  division by the base pair at a = 0 with s != 0 needs L as an indeterminate (a free-L chart, as in
  `review/c2/own_uniform.py`).
- Identities "for all s, f". They are checked only through the printed degrees. To all orders they rest on the
  lane's unrestricted-speed certificate (`affine_vanish.py`, rerun on the referee rows) and on fork B's generic-f
  samples.
- Two numeric profile samples are used, not symbolic profiles.

**Effect on this review.**
- Verdict 5 (f2): CLAIM -> accepted in outline. The stationary conic at 1 < p < 2 off region I is now accepted in
  outline throughout, with all three exceptional ratios included.
- ACCEPTED still needs the items listed under verdict 5 "Missing" other than (f2): the third DW coefficient in (e)
  and uniform own derivations of (a) and (b).
- Relation entry 1: replace "except the two ratios F/(VL) = 1, -1/3 on p = 2 delta, which are CLAIM" by "including
  the ratios F/(VL) = 1, -1/3, 1/4 on p = 2 delta (REVIEW_3 addendum)".
- Relation entry 2: drop "and the exceptional ratios F/(VL) = 1, -1/3 at 1 < p < 2 (CLAIM)".
- Open question 3 is answered at this grade. (T) at h_F != 0 now reduces to the intermediate pair (open questions
  1-2) and the inputs listed in "What it answers".
- No error is found in `speed_faces.md` on these two ratios.

**Reproduction.** `bash swarm/X84/review/c4/RUN.sh` (17 runs, 2 s - 76 s each, 2.8 min in all, within the 3 GB cap). A rerun
of all 17 runs with the final script gives transcripts identical to the first runs (times excepted).

## Addendum 2 2026-12-05: V6 and V7 of verdict 6 (X86 REVIEW, Next steps 3)

Late referee (Opus), cores 12-15, 2 GB. These are the two checks proposed in X86 `REVIEW.md` Next steps 3 (also X86
`REVIEW_1.md` open questions 3-4). Own scripts and transcripts are in `review/c5/` (`RUN.sh`). Rows come from
`review/eng.py`; charts from `review/c2/own_lib.py` and `review/c3/A_own.py`. X86 fork O's `own_f.py` is extended and
fork E's `own_double.py` is rerun. The lane's equations enter in one place only: the three angular coefficients in V6.
The graph is unchanged.

**V6: the profile map (o, chi, eta)(r, h) contracts no curve. V6: accepted in outline -> ACCEPTED** (by a route
that needs neither R nor P).
- Setting: F_0 != 0, m = 1/2, o != 4, K_0 = 0, on the ordinary chart (r+1)(h+1)(rh-1)(3rh-r-h-1)(4rh+r+h) != 0.
- Inputs: the three position-free angular coefficients of X86 `ordinary.md`:
  - f_H, of H30/A^2;
  - f_c, of c(H41 + H42)/A^3;
  - f_d, of d(H41 - H42)/A^3.

  They are taken from X86 `ordinary_transport.calc`, on both raw tables; the two outputs are identical.
- Structure (`V6_contract.py`):
  - f_H is affine in (o, eta); f_c and f_d are affine in (o, chi).
  - Their denominators are guard products only, (hr-1)(4hr+h+r)(3hr-h-r-1)^k (`V6_dens.txt`).
  - The Cramer determinant of (f_c, f_d) in (o, chi) is X84's Phi, of bidegree (4, 4), times guards.
  - The eta coefficient of f_H is a guard product.
  - So off Phi the map (r, h) -> (o, chi, eta) is regular. Bidegrees: o is (6,6)/(6,6), chi (8,8)/(7,7), eta
    (7,7)/(6,6).
- Test (2-3 s):
  - A curve contracted by the map lies in the common zero set of the three 2 x 2 Jacobian minors (at its smooth points
    all three gradients are normal to it).
  - The minor numerators, with every factor shared with the guards, Phi or o - 4 removed, have bidegrees (18, 18),
    (17, 17) and (19, 19).
  - Already gcd(J_{o,chi}, J_{o,eta}) = 1 over Q, hence over C. So the common zero set is finite and no curve is
    contracted.
  - Second test: J_{o,chi} is irreducible over Q, and none of o, chi, eta is constant along it.
- Consequence:
  - At a fixed complex profile the fibre off the guards and Phi is finite. So the residue rates of any solution are
    algebraic over C, hence complex scalars.
  - On Phi, X86's length-30 scheme gives the same (X86 `REVIEW_1.md` verdict 5).
  - This is exactly the input X86 `ordinary.md` takes from X84 ("the two residue rates are complex scalars").
  - X84's own route (the radial eliminant R, the curve P(13, 13), o nonconstant along P) is no longer needed. It still
    has no second engine.
- Own engine for the inputs (`V6_own.py`, `V6_own_runs.txt`):
  - Setup: eng rows, the A_own chart, every raw monomial kept, the actual derivation, all profiles other than o
    symbolic.
  - o is made free by fixing X = X0 after the build, with o = 4 - F_0/X0^2. Fork O had X0 = 1 only, so o was tied to
    the rates.
  - At 8 rate pairs and X0 = 1, 2, 1/3 (24 runs, 5-7 s each), the own coefficients are position-free. They equal the
    lane's f_H, f_c, f_d times X0^2, X0^3, X0^3: 24 of 24.
  - Sample points only, not an identity in (r, h); X86 verdict 5 uses the same standard.
  - A first attempt that wrote o = 4 - F_0 iX^2 with X symbolic was wrong: E then acts on the profile through iX.
    It is not used.

**V7: the bounded chart and the simple unbounded roots. V7 (first row): accepted in outline -> ACCEPTED.**
- Setting: r = 1, F_0 = 0, o = 4, K_0 = 0, m >= 1/2.
- **Own bounded chart** (`V7_bounded.py`, orders 4 and 5 give identical transcripts, 42-44 s each):
  - Chart: eng rows, the A_own chart at m = 1/2: t = q^2, A = X q, T = q^2, so tau = 1/X^2 is free. U = V = 1/8,
    lFG = -2 omG; c, d, X and every profile symbolic.
  - The normals are chosen differently from the lane:
    - W30 solves the displacement of c's rate (the lane displaces V);
    - W31 solves the displacement of d's rate (the lane solves R);
    - H30 solves the profile lFF at a free X at order 2, and the correction of X at order 3 (the lane solves tau);
    - z = Z X q.
  - Every row vanishes at orders 0 and 1.
  - Order 2:
    - The (W31, H30) Jacobian in (w1, lFF) has determinant -15X^3/(8(c-d)(c+d)), a unit.
    - The solution reproduces the lane's leading values exactly: (r-1)/A = R0 (all six terms) and
      eta = -(403 + 4 tau)/96, i.e. tau0 = -24 eta - 403/4.
    - H41..H44 vanish.
  - Order 3: after lifting, W30 = W31 = H30 = 0. H41, H42, H43, H44 are X^3/(1024cd), -X^3/(1024cd),
    -X^3/(3072cd), X^3/(2048cd) times c(M - 3585) +, -, +, - d(M - 3525), with the lane's M exactly.
  - Without the lane's form: P = (H41 - H42) 512cd/X^3 and Q = (H41 + H42) 512cd/X^3 satisfy P/c - Q/d = -60.
    So H41 = H42 = 0 is impossible at unit c, d.
  - In tau: M - 3585 = 2(128 chi - 128 Z + 21 + tau(18 - 64 Z)) and M - 3525 has 51 in place of 21. The decisive
    number is 2(51 - 21) = 60. The constants 3585 = 3627 - 42 and 3525 = 3627 - 102 come from writing tau through
    eta.
  - Uniformity in m >= 1/2: these are polynomial identities in tau (after the factor X^3), so they hold at
    tau0 = 0 (m > 1/2) as in the lane's tau-uniform chart. Corrections smaller than A do not reach order A^3.
- **Gamma and the weight-four identity** (-64 X Z^2/3, i.e. J = 3 E H30 + W31 -> -64 A z^2 in fork E's
  normalization):
  - Fork E's engine (eng rows, own physical chart, profiles and (v, z, A, T) symbolic) was run at six more position
    pairs (`V7_own_double_more_full.txt`), eight in all with (2, 3) and (3, 7).
  - J vanishes below weight 4 and its weight-4 part is exactly -64 A z^2 at all eight.
  - W31's weight-3 form is a constant times Gamma (with 128c) at all eight (`V7_gamma_check.txt`).
  - Positions are numeric: sample points, not an identity in (c, d). The lane's engine has the identity
    symbolically.
- **Dense-chart identity** (J vanishes through A^2 on the ordinary W graph, every rate, profile and tau; the lane had
  no second engine) (`V7_dense.py`, `V7_dense_runs.txt`):
  - Chart: eng rows, the A_own chart at m = 1/2, o = 4, K_0 = 0, the (n, z) graph of W30 and W31. E H30 is formed in
    the full chart, then restricted to the graph.
  - The q^0, q^1, q^2 coefficients are zero at r = 2, -3, 1/2, 5, 7/3, -2/5, with c, d, X and every profile
    symbolic. Orders 4 and 5 agree at r = 2.
  - Since X is free, the q^k coefficient keeps the A^a T^t terms apart.
- **Grade.** The bounded-displacement exclusion and the simple-root exclusion: ACCEPTED (local argument). The weighted
  bounds were checked by fork A. The double-direction rows of V7 are superseded by X86 `REVIEW_1.md` verdict 4.

**Effect.**
- The X86 `REVIEW_1.md` and `REVIEW.md` Relation entries that cite "X84 V6" and "X84 V7, accepted in outline" now read
  ACCEPTED:
  - "F_0 != 0, K_0 = 0, ordinary chart: ACCEPTED (uses X84 V6, ACCEPTED, REVIEW_3 addendum 2)";
  - "F_0 = 0, r = 1, K_0 = 0, m >= 1/2: ACCEPTED (X86 `REVIEW_1.md` verdict 4 with X84 REVIEW_3 V7, addendum 2)".
- X86 `REVIEW.md` Relation 2, "What stays": drop "X84 V6 and V7" from the inputs accepted in outline.
- **Correction to X86 `REVIEW.md` Next steps 3** ("with both, the h_F != 0 tree would rest on X78's reduction and
  dim S <= 3 only"): this overstates. The tree at h_F != 0 now rests on:
  - dim S <= 3 (X75, CLAIM);
  - X78's reduction (accepted in outline);
  - three local items, all accepted in outline:
    - this review's verdict 5, the stationary conic at 1 < p < 2 off region I (items (a), (b), (e), (f1), and the
      ratios of addendum 1);
    - X86 `REVIEW_1.md` verdict 11, the open second factor 4hr + h + r = 0 at K_0 = 0;
    - X86 `REVIEW_1.md` verdict 12, the exceptional fibre 2r^2 + 11r - 3 = 0 at K_0 = 0.
- No error is found in `intermediate.md` on V6 or V7.

**Tools.** Showing that a profile map from a rate plane contracts no curve (gcd of the Jacobian minors, after
removing guards) gives "rates are complex scalars" in one exact step, with no eliminant curve. It applies wherever
rates are fixed by profile equations; here it took 2 s.

**Next steps.** Referee-sized checks of the three local items above. For verdict 5 these are: uniform own derivations
of (a) and (b), and the third DW coefficient in (e). For X86 verdicts 11 and 12: an own rank test over Q(r) with the
pole ideal, and the completeness of the degree-8 list. After them the h_F != 0 tree would rest on dim S <= 3 and X78's
reduction only.

**Reproduction.** `bash swarm/X84/review/c5/RUN.sh` (281 s in all, within 2 GB). A full rerun reproduced every transcript in `review/c5/`
exactly (times excepted).

## Addendum 3 2026-12-05: verdict 5, items (a), (b), (c), (e) (Addendum 2, Next steps)

Late referee (Opus, API credits), cores 12-15, 2 GB. This is the check of the X84 half of Addendum 2's Next steps.
- A fork of this referee did the computations on cores 12-13 at 1 GB. Its scripts and transcripts are in `review/c6/`
  (`RUN.sh`).
- The referee read the transcripts and re-derived the item (c) determinant by hand. A referee rerun of
  `angular_own.py 5`, `analyse.py 5` and `extra.py` reproduced the transcripts (times excepted; 170 s).
- Engine (`review/c6/free.py`): rows from `review/eng.py`, an own frozen-speed chart, o and all 13 profiles symbolic.
  No lane code is used; the lane's polynomials enter only as data to compare with.
- The graph is unchanged.

**Engine checks** (`laurent_probe.txt`):
- The only negative T powers are T^-1 A^a with a >= 2, and their profile factor is divisible by (4 - o).
- H30's K_0 term is written with k = c K_0/(4 - o).
- The pivots are 8c (C3), 32d (W11) and -192 V^3/d^2 (W31 in z), as in the lane.

**Charts:**
- weighted in s = L, for the angular polynomials at s -> 0;
- exact in L and F;
- exact in L, F and P, for the pure-speed models;
- P and L exact with F = L(P + V) - 16PV + n: the unconstrained affine chart.

**Uniformity in p.** The claims "identically in s, f" are checked as polynomial identities, exact in L. The decisive
leading coefficients are nonzero at s = 0, so they stay nonzero for small s. This is what fork B's fixed valuations
did not give.

**(a) The strictly speed-leading axial sheet: accepted in outline -> ACCEPTED.**
- The pure-speed models, the axial one and the affine one P(16V - L) = LV - F, solve every row and E V, E z, exactly in
  L and F (`lin_exact.txt`).
- On the W30/W31 graph at F = 0, with A = TcVx, exactly in L:
  - the T coefficients of H30, H41, H42, DW30, DW31, DH30, DH41, DH42 and DDW30 all carry the factor
    10Lc + 4Ld + Vcx - 32Vc;
  - so they vanish at x_0(L) = 32 - (10c + 4d)L/(cV), term for term as in `axial_free.txt`;
  - DW31 stands for Z1: a graph derivative differs from the plain one by a multiple of E W31.
- At s = 0 (`analyse_5.txt`):
  - DW = a/256 - j/8, which is proportional to a - 32j, with x-pivot 1/256.
  - On the DW graph at x = 32 the second coefficients are -32(24o - 97) (B), -32(3o - 2)/3 (DB),
    -8(12o - 89)/3 (DB2) and -2(24o - 97)/3 (Z), as in `l_checks.txt`.
  - They generate [1] in Q[o]. They contain no k and no other profile, so o = 4 is included.

**(b) The strictly speed-leading affine sheet: accepted in outline -> ACCEPTED.**
- On the unconstrained affine chart, exactly in L, P and the profiles, before the f relation (`affine_exact.txt`):
  - H41, H42, DW30, DW31, DH41 and DH42 have zero coefficients at 1, A, T and A^2;
  - regular H30 has zero A coefficient.
- So B and DW lie in (a^3, aj, j^2) for every s and f. Before this, that rested only on the lane's `affine_vanish.py`.
- At s = f = 0: B = (3/2)(9x - 256)j^2 and DW = (1/4)(9x - 256)j^2 for every o.
- At o = 4 with j = y a^2 the cubic coefficients are 27(8y - 5)/16 and 3(12y - 7)/16, as in `l_interior.txt`.

**(c) The equal-correction sheet: from "ACCEPTED at p = 3/2, uniform in p accepted in outline" to ACCEPTED.**
- Both roots x_B and x_Sigma have residue 256/9.
- x_Sigma - x_B = (17920/243) r + 1024(5186c + 99d)/(6561c) r^2 + ..., exact in L on the P-exact chart
  (`affine_r.txt`, 107 s). The first coefficient is the lane's (`speed_roots.txt`).
- The remaining entries (`extra.txt`), all equal to `speed_columns.txt`, normalization included:
  - the j-entry of x_Sigma - x_B: -(65536/19683)[73728k(o - 4) - 35840o + 166985];
  - the j-entry of H/j: (2048/2187)[32768k(o - 4) - 2304o + 9513];
  - the r-entry of H/j: -16.
- A first run carried the affine root's s-correction only to t^0 and gave a wrong r-entry. It was corrected before any
  result was used.
- The determinant, worked by hand from these entries, is -(8388608/531441)(105472k(o - 4) - 110880o + 521955): the
  lane's eliminant.
- The rest is logic, read: transcendence of c gives K_0 = 0 and o = 1657/352; equal valuations give p = 3/2, m = 1/2.
- With (d) (ACCEPTED), the strict-speed affine sheet at 1 < p < 2 is closed: ACCEPTED.

**(e) The tie p = 2 delta, F/(VL) separated from 0, 1, -1/3, 1/4: accepted in outline -> ACCEPTED.**
- Axial point (`speed_faces.md`:11), with j = (4 - o)a^2/f (`extra.txt`):
  - W, B, B2, Z, DW, DB, DB2 and DZ vanish at w = a = 0. This is exact in L and F, by the axial model.
  - Their (w, a) columns carry no o and no profile.
  - The 25 nonzero 2 x 2 minors generate ((f - 1)^2) in Q[f], as in `angular_rank.txt`.
- Affine sheet, with o, f and all profiles symbolic (`analyse_5.txt`):
  - the W pivot is -(f - 1)(3f + 1)(4f - 1)/192;
  - H's first a coefficient is -4fk/3, which forces K_0 = 0;
  - H2, B3 and the third DW coefficient DW3 equal `l_cubic.txt` (ratio 1).
- Elimination of o:
  - Res_o(H2, B3) and Res_o(H2, DW3) are 8(3f + 1)^2(4f - 1) times coprime factors of degree 6 and 7;
  - their gcd is 8(3f + 1)^2(4f - 1), as in `l_checks.txt`;
  - with f(f - 1)(3f + 1)(4f - 1) inverted, (H2, B3, DW3) is the unit ideal.
- The lower powers vanish for every s by the identities in (b).

**Unchanged:**
- The exceptional ratios stay accepted in outline: f = 1/4 (verdict 5 (f1)) and f = 1, -1/3 (Addendum 1). They were
  checked at fixed valuations with numeric profiles, and at f = 1 there is no run with s >> a.
- The fork's estimate for these in the same chart is 30-60 min: the weighted chart's leading polynomials at those f,
  and the P-exact chart near f = 1 for s >> a.
- The frozen-speed device (REVIEW_2 verdict 1) was not checked again.

**Verdict 5 now:**

| Item | Before | Now |
|---|---|---|
| (a), (b) | accepted in outline | ACCEPTED |
| (c) | ACCEPTED at p = 3/2; uniform in p in outline | ACCEPTED |
| (d) | ACCEPTED | ACCEPTED |
| (e), including the axial minors | accepted in outline | ACCEPTED |
| (f1) f = 1/4; Addendum 1: f = 1, -1/3 | accepted in outline | accepted in outline |

- The node (the stationary conic at 1 < p < 2 off region I) stays accepted in outline. The only reason left is the three
  exceptional ratios on p = 2 delta.
- For ACCEPTED: own checks of those three ratios, uniform in s, with symbolic profiles.

**Correction to Addendum 2** (its Next steps, and its correction of X86 `REVIEW.md` Next steps 3):
- Its list for verdict 5 left out two items: the uniformity of (c), and the exceptional ratios. Addendum 1 itself grades
  f = 1, -1/3 at fixed valuations only.
- It also left out the surface exclusion's inputs ("What it answers"; X84 `REVIEW.md` verdict 1, accepted in outline).
- So "after them the h_F != 0 tree would rest on dim S <= 3 and X78's reduction only" overstated.
- With this addendum and the X86 `REVIEW_1.md` addendum of the same date, the generic-position threefold tree at
  h_F != 0 rests on:
  - dim S <= 3 (X75, CLAIM);
  - X78's reduction to the generic position prime (accepted in outline);
  - the surface exclusion's inputs (accepted in outline);
  - the ratios F/(VL) = 1/4, 1, -1/3 at 1 < p < 2 (accepted in outline).
- Every other local item of the tree is ACCEPTED.

**Relation entry 1** (as amended by Addendum 1): replace the bullet "for 1 < p < 2 off region I: accepted in outline
(verdict 5), ..." by "for 1 < p < 2 off region I: ACCEPTED, except the ratios F/(VL) = 1/4, 1, -1/3 on p = 2 delta,
which are accepted in outline (verdict 5; REVIEW_3 addenda 1 and 3)". The p = 1 item of the same entry is replaced as
in the X86 `REVIEW_1.md` addendum of this date.

**Next steps.** A referee-sized check of the three ratios in the `review/c6/` chart (about 1 h). After it the tree at
h_F != 0 would rest only on dim S <= 3, X78's reduction and the surface exclusion's inputs.

**Reproduction.** Run `bash swarm/X84/review/c6/RUN.sh`. It makes 7 runs of 13-107 s each, all within 1 GB. The
`.pkl` files are regenerable: `angular_own.py` writes them.

## Addendum 4 2026-12-05: the ratios F/(VL) = 1/4, 1, -1/3, and the surface exclusion's inputs (Addendum 3, Next steps)

Late referee (Opus, API credits), cores 0-7, 3 GB. These are the last items under (T) at h_F != 0 still accepted in
outline. A fork of this referee did the ratio computations on cores 0-3 at 1 GB. Its scripts, transcripts, `RUN.sh`,
`TIMES.txt` and report are in `review/c7/`.
- The referee read the report and the transcripts, checked the argument below, and reran `ratios.py plain` (25 s) and
  `lam_exact.py` (4 s). Both transcripts are identical (times excepted).
- The two surface inputs were checked by the referee: X75 `REVIEW.md` and X73 `REVIEW.md`, addenda of this date.
- The graph is unchanged.

**Engine.**
- The engine is `review/c6/free.py` (Addendum 3) with rows from `review/eng.py`. o, k = c K_0/(4 - o) and all 13
  profiles are symbolic, and c, d, V are symbolic.
- No lane code is used. `speed_faces.md`, `meet_certificate.txt` and `quarter.txt` serve only as data for comparison.
- In the s -> 0 limit, each effective row (W, H, B, B2, H43, H44, Z and their derivatives) is a monomial in c, d, V
  times a polynomial in (a, j, f, w, o, k) (`ang_plain.txt`, 89 s). So the decisive numbers are free of positions and
  of the other profiles.
- The reflected orientation gives the same polynomials, up to the sign of the W-odd rows (`ang_reflect.txt`).

**Uniformity in s.** For each ratio the conclusion reads "a test row on a regular graph = (small variable)^m times a
unit". Two parts give it:
- (S0) The graph pivot and the leading coefficient at s = 0, f = f0, from the polynomials above.
- (U) The lower Taylor coefficients vanish identically in (s, f - f0).
  - At generic (s, f) they vanish by identities that are exact in L. These are the base models (`c6/lin_exact.py`)
    and the unrestricted-speed identities (`c6/affine_exact.py`); both were rerun here and are identical. At
    f = 1/4 one more identity is needed: lambda_B, done exactly here.
  - The graphs at f0 are regular in (small variable, s, f - f0) jointly. On the generic set they are reparametrizations
    of the ordinary simple-root graph, so the coefficients continue analytically.
  - Example, f = -1/3. Near f0 the a-graph and the ordinary w-graph are one curve. Off f0 it has a simple zero
    a = A_1 n + ... with A_1 != 0, so B = O(a^3) = O(n^3) there. Hence b_0 = b_1 = b_2 = 0 off f0, so identically.
  - Since every graph is regular jointly in s, this covers s >> a, s ~ a and s << a at once, i.e. every 1 < p < 2.

**f = -1/3 (affine sheet): ACCEPTED** (`ratios_plain.txt`).
- W at a = 0 is -n^2/9 + ... in n = w - phi, with no linear term. The a-pivot is 7/648, and the graph is
  a = (72/7) n^2 + ..., with a = 0 at n = 0 for all s, f (the base model).
- On this graph B, B2, H43, H44, Z, DW, DB, DB2 and DZ vanish through n^2. Their n^3 coefficients are pure numbers,
  for example B: 8/7, the lane's limit.
- So B = n^3 times a unit, which gives n = 0 and a = 0.
- K_0 stays free, and no transcendence is used.
- Sample checks: at f = -1/3 + 1/97 and -1/3 - 2/89, B again vanishes through n^2.

**f = 1/4 (radial graph): ACCEPTED.**
- At the base, H's w-pivot is -7/192 and W's w-derivative is 0.
- lambda_B exactly in L, all profiles (`lam_exact.txt`): D_B = D_W (L(c + d) - 24(Ud + Vc))/(32c). So
  lambda_B = (L(c + d) - 24(Pd + Vc))/(32c) is a polynomial, regular for every s, and -3/4 at s = 0. The lane's factor
  512UV - 24L(U + V) + L^2 divides D_B.
- (R - lambda_R W) on the H graph has zero a^0 and a^1 coefficients for every row.
- The a^2 coefficient of the B combination is -3k(512k - 173)/112, and the gcd over all rows is k (as the lane says).
  K_0 = 0 follows from B alone by the transcendence of c-bar, the device of verdicts 1 and 4. At s = 0 it also follows
  from B together with DW, whose coefficient is k(1024k - 437).
- At k = 0 two coefficients are the lane's exactly (ratio 1):
  - W on the H graph: a^2 (10192o - 39085)/6272;
  - the B combination: a^3 (-3(93520o - 377093)/1568).

  Their resultant in o is 564307968.
- Verdict 5 (f1) was at fixed valuation with a numeric profile. It is now checked for every s, with symbolic profiles.

**f = 1 (the base rates meet): ACCEPTED.**
- Every row at a = 0 is divisible by b0 = w(16w - (1 - f)), with f symbolic. At the meeting point C_W = 1/16, and
  G_B's w-pivot is -9/128 (the lane's value).
- On the G_B graph, G_H has constant term -k/12, so K_0 = 0.
- At k = 0, H, G_DW, G_DB and G_DB2 vanish through a^1. Their a^2 coefficients are:

  | Row | a^2 coefficient |
  |---|---|
  | H | 8(10o - 37)/9 |
  | G_DW | -7(8o - 29)/768 |
  | G_DB | -(3280o - 10213)/18432 |
  | G_DB2 | (2608o - 7777)/18432 |

  These are Addendum 1's four factors and `meet_certificate.txt`'s. Their Groebner basis in Q[o] is [1].
- The divisibility by the base pair holds for every s: both base rates solve every row exactly (`lin_exact`), so the
  quotient C_R is regular, including where the rates meet. With (U) this covers s >> a (p < 4/3). Addendum 1 had no
  run there.

**Errors.**
- None, in `speed_faces.md` or in Addenda 1 and 3.
- Precision (`speed_faces.md`:47, "the quadratic coefficients at f = 1/4, s = 0 have gcd k"): B alone also allows
  k = 173/512. The gcd needs a second row, or the transcendence of c-bar.

**Not machine-checked.**
- The continuation step (U). It is written out above and read; it is the lane's argument.
- lambda_DW for every s. It is not needed, given the transcendence.
- The frozen-speed device. It is ACCEPTED in REVIEW_2 verdict 1 and is not checked again.

**Grade.**
- Verdict 5 (f1) and Addendum 1 (f = 1, -1/3): accepted in outline -> **ACCEPTED** (local arguments).
- With Addendum 3, verdict 5 is ACCEPTED in all items. The stationary conic at 1 < p < 2 off region I is **ACCEPTED**.

**The surface exclusion's inputs** (X84 `REVIEW.md` verdict 1, Inputs and "Level of the resulting fact"):
- **X75's transverse-divisor reduction: ACCEPTED** (X75 `REVIEW.md`, addendum 2026-12-05).
  - It is a proof check, and its inputs are ACCEPTED: the pole part of [58f63063] (M137) and [c398917b].
  - On a transverse disc the arclength lemma needs no global n = 1 step.
  - Side note for [29f45d4d](d), X78 7(a), which is not used here: the formal version needs D not identically 0 on the
    curve. A curve of stationary states inside S would escape it.
- **X73 `one_slope.md`, complex case: ACCEPTED** (X73 `REVIEW.md`, addendum 2026-12-05).
  - Own exact faces on model curves with symbolic exponents and a correction symbol:
    - for d > 0: -4L^2(d + 1), -8L^2(L + 1), -4L^3 d(d + 1);
    - for l ~ -k: 1/2, (4V + 1)/2 with -2(20V - 1), and 2Vm^2.
  - The bounded case was cross-checked (Groebner basis [1]).
  - The section was derived from the level-two equations, and the bar exchange was checked on all 13 rows.
- So the surface exclusion at h_F != 0 (verdict 1) is **ACCEPTED** as a fact: it was ACCEPTED as an argument, and
  all its inputs are now ACCEPTED (X83 verdict 1 was already).

**Effect on (T) at h_F != 0.** Addendum 3 listed four items still below ACCEPTED:
- dim S <= 3: ACCEPTED, by X88 verdict 1 (X78 `REVIEW.md`, addendum 2026-12-05);
- X78's reduction to the generic position prime: ACCEPTED, by the same X78 addendum;
- the surface exclusion's inputs: ACCEPTED here;
- the ratios: ACCEPTED here.

Every local item of the tree was already ACCEPTED, including X86 `REVIEW_1.md` verdicts 11 and 12 (addendum
2026-12-05). So, on the reviews' grades, **(T) at h_F != 0 holds at ACCEPTED level in both halves**: surfaces (X84
verdict 1) and threefolds (X78 verdicts 1 and 4, C7; X84; X86). The graph does not show this yet. It needs the
pending merges together: X84 REVIEW to REVIEW_3 with all addenda, X86, X78's addenda, X88, and the X73 and X75
addenda of this date.

**Relation to the graph.** These texts amend the earlier proposals.
- Entry 1, as amended by Addenda 1 and 3: replace "for 1 < p < 2 off region I: ACCEPTED, except the ratios
  F/(VL) = 1/4, 1, -1/3 on p = 2 delta, which are accepted in outline" by "for 1 < p < 2 off region I: ACCEPTED,
  including the ratios F/(VL) = 1/4, 1, -1/3 on p = 2 delta (REVIEW_3 verdict 5; addenda 1, 3, 4; uniform in s,
  symbolic profiles, `review/c7/`)".
- X84 REVIEW Relation 1 ("No invariant surface at h_F != 0"):
  - in the heading, replace "[ACCEPTED argument; inputs accepted in outline]" by "[ACCEPTED]";
  - under "Uses", replace "(X75 `orbit_closure.md`, last section; accepted in outline, X84 REVIEW)" by "(X75
    `orbit_closure.md`, last section; ACCEPTED, X75 REVIEW addendum 2026-12-05)";
  - replace "X73 `one_slope.md`, complex case (accepted in outline)" by "X73 `one_slope.md`, complex case (ACCEPTED,
    X73 REVIEW addendum 2026-12-05)";
  - replace "**Level.** Accepted in outline." by "**Level.** ACCEPTED (X84 REVIEW_3 addendum 4)".
- [29f45d4d]: the evidence entry for "every divisor over k = infinity is invariant" proposed in the X75 addendum.
- [d5aef20e]: the note change proposed in the X73 addendum.

**Next steps.**
- Graph merge of the whole (T) chain at h_F != 0 in one pass. The reviews carry the texts. After it, the
  graph's (T) entry at h_F != 0 can be marked ACCEPTED.
- Optional: make step (U) a machine check (Taylor coefficients with f - f0 symbolic). A sympy attempt hit the time
  limit; flint would do it.
- For X78 7(a) (not needed for (T)): close the stationary-curve case named above.

**Reproduction.** Run `bash swarm/X84/review/c7/RUN.sh`. It makes 9 runs of 15-89 s each, about 6 min in all, at
1 GB. A full rerun by the fork reproduced every transcript (times excepted). The `.pkl` files are regenerable:
`ang.py` writes them. One exploratory run with f - f0 symbolic was stopped at the time limit; it is unfinished and not
used.
