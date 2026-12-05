# Review of the X84 continuation (5 Dec 01:53-02:30): affine tie closed, the conic "split" closes one order later

Referee (Opus), 5 Dec. Second review of X84; the first is `REVIEW.md` and stays as it is. Read: `BRIEF.md`
(Continuation), `result.md`, `NOTES.md`, `INBOX.md`, `balanced_affine.md` and `stationary_split.md` line by line,
`tie.md`, `fast.md`, `result_1.md`; the scripts `tie_balance.py`, `affine_uniform.py`, `stationary_chart.py`,
`conic_split.py`, `conic_witness.py`, `conic_weight.py` and their outputs. Cores 0-7, at most 3 GB. Own scripts and
logs in `review/c2/` (not committed). The graph is unchanged.

**Summary.**

- **The affine pair on the forced tie is excluded for every p > 1 and every complex profile with omega_F != 4:
  ACCEPTED** (local argument). I re-derived both halves in my own code (own charts, own normal solves, a different
  normal coordinate at the balanced speed), on the referee rows of `review/eng.py`:
  - the uniform part, with L kept as an indeterminate;
  - the balanced value p = 3/2 (H41 and H42 at q^3);
  - spot checks with the actual derivation at p = 5/4 (with and without K = 0), 7/4, 2 and 3.
  The forced tie now has one open family: a stationary position with a quadratic partner.
- **The conic "split" that stopped the lane is not an obstruction. It is an artefact of the order of the test.**
  - At p = 2, m = 7/5 both roots of the divided H30 fail the tangency of their normal graphs at q^6 = A^2, one order
    beyond the precision of the lane's test.
  - The lane tested the roots only through q^5 and stopped. It had named the q^6 test as its next step (estimated
    15-45 min). The run takes 2 s with the lane's own script (`conic_split.py review 8 5`).
  - Both descendants die in my engine at every profile with omega_F != 4, in both orientations; the lane's script
    agrees with both row generators.
  - So the per-node stop rule was not met. The coarse frontier on h_F != 0 is still 3 nodes, two of them narrowed.
    P3's failure test is not met.
- **The two roots are not new configurations.** They are the forced tie's two families continued into the unforced
  region:
  - P ~ -F/(16V) is the affine-pair relation 16UV = -F with a small rate U = P;
  - P ~ -(3/2) c A comes with d'' ~ -F/(8c) small, the stationary-quadratic family.
- **The real difficulty of the conic node is elsewhere** (own exploration; see "The stop").
  - Region I, where F = (4 - omega_F) A^2/T is the smallest small quantity: at seven sampled valuations both roots
    fail tangency at order min(A^2, A L), with profile-free coefficients at A^2 and K-dependent ones at A L. On the
    tie line A = L each root survives that order on one algebraic relation among the residue constants (c-bar, X-bar,
    K).
  - Off region I (ties, F not smallest) and at omega_F = 4, the transverse equation no longer has monomial roots. It
    has irreducible quadratic factors, coefficients in the residue constants V, X and, at the triple tie, the
    profile combination K = 2 l_FG + omega_F omega_G.
- **Continuation:** worthwhile, with the stop rule restated (Next steps 1).

## Verdicts

### 1. No affine pair on the forced tie, any p > 1 (`balanced_affine.md`): ACCEPTED (local argument)

- **Statement.** At a generic position prime with p > 1, m = p - 1/2, omega_F != 4, every complex profile, the
  configuration "both positions affine, 16UV = -F_0 != 0" (the affine alternative of REVIEW verdict 5(a)) does not
  occur. With REVIEW verdict 5(a) (ACCEPTED), the forced tie leaves only a stationary position with a quadratic
  partner.
- **Read line by line.** The argument is complete.
  - **p != 3/2.** It uses the frozen-speed chart, with e constant during differentiation and L = e/t kept as an
    indeterminate. Then:
    - the constant terms of W30, W31 and H vanish identically in L;
    - the (n, z) minor of W30, W31 is a unit at L = 0;
    - the augmented 3 x 3 determinant vanishes identically in L, so H has no q^1 term;
    - the q^2 coefficient of H at L = 0 is the unit -1400/27 U V X^2.
    Here H = H30 + (4/3) K q L X^3 is the regular part. So v(H) = 2 v(q), while H30 = 0 forces
    H = (4/3) K q L X^3. That needs K != 0 and v(L) = v(q), which is p = 3/2. Two further points hold:
    - the expansion in q with coefficients regular in L is legitimate for either sign of v(L) - v(q);
    - any normal of valuation below v(q) would give a kernel vector of the residue minor.
  - **p = 3/2.** It uses the actual derivation E = q^3 D, q^2 = t. After the W30, W31 solve (unit determinant),
    H41 and H42 vanish through q^2 identically, and their q^3 coefficients are unit multiples of U/c - B/d and
    U/c + B/d. Their sum forces res(U/c) = 0, against U a unit. No profile or position is specialized.
- **Evidence, own** (`review/c2/`). Own truncated ring and charts on the referee rows (`review/eng.py`); no lane code.
  - **Uniform part.** `own_uniform.py` gives:
    - the raw H30 monomials with negative T-power, -(4/3) omega_F omega_G x^3 - (8/3) l_FG x^3, i.e. the Laurent
      part is exactly -(4/3) K q L X^3;
    - the W30, W31, H constant terms are 0;
    - the minor (-1/32) U V (192UV - 16L(U+V) + L^2)(512UV - 24L(U+V) + L^2) c^-3 d^-2;
    - the augmented determinant 0 identically in L;
    - the q^2 coefficient -1400/27 U V X^2 at L = 0.
    All identical to the lane.
  - **Balanced value.** `own_tie.py 2 2 3 3 general` keeps omega_F = 4 + w4 as a profile, with a unit w4, and uses
    the normal n = 16 U (q^3 Dd) - w4 X^2. The lane's normal moves omega_F. Results:
    - pivots 8c (C3) and 32d (W11);
    - the normal determinant -(3/4) c^-3 d^-2 X^6 w4^3;
    - [q^3] H41 = -(805/4608) w4 X^5 (16U/c - w4 X^2/(dU)) and [q^3] H42 the same with +;
    - with B = w4 X^2/(16U) these are -(805/18) U B X^3 (U/c -+ B/d), the lane's;
    - [q^2] H30 = -(1/54) X^3 (175 w4 X + 72 w4 omega_G + 288 omega_G + 144 l_FG), the lane's -(8/27) X [...];
    - H40, H43, H44 and the two tangency rows give further unit conditions at q^3.
  - **Spot speeds, actual derivation** (`own_tie.py`, general profile). H30 after the normal solve:
    - p = 2, 3 (q^2 = t) and p = 7/4 (q^4 = t): first term -175/54 w4 X^4 at t^1, which is -1400/27 U V X^2;
    - p = 5/4: first term -(4/3) K X^3 at t^(3/4); with K = 0 imposed, -175/54 w4 X^4 at t^1.
    This checks the frozen-speed device itself on both sides of p = 3/2.
  - **Reruns.** `tie_balance.py review 3` and `affine_uniform.py review` are byte-identical to the lane's
    transcripts (1 s each).
- **Scope.** Every p > 1, every complex profile (h_F = 0 included), omega_F != 4, every ramification.
- **Level of the resulting fact.** The local argument is ACCEPTED. The node's closure inherits X78's reduction
  (accepted in outline), as in REVIEW verdicts 2 and 5. It supersedes REVIEW verdict 5(b) (CLAIM).

### 2. The stationary conic at p = 2, m = 7/5 (`stationary_split.md`): computations ACCEPTED, interpretation rejected

- **The divided equation: ACCEPTED** (own, every profile with omega_F != 4). Each item is reproduced:
  - the pure-conic identity at q = 0 for arbitrary P: all 11 output rows vanish with z = P^2/c;
  - the W31 pivot -192 V^3/d^2;
  - the Newton polygon of R = H30(q, P, Z(q, P)), with vertices (0,5), (1,2), (2,1) in (deg P, deg q);
  - the edge factors (2w/c + 3X) for P = w q^3 and w (16 w - w4 X^2/V) for P = w q.
  At the lane's profile (w4 = -4) this is the lane's P(4P + q X^2/V). The roots are simple and the pole orders of
  Dc are 7/5 and 9/5, as stated.
- **The finite jets: ACCEPTED as an exact finite-order statement.**
  - On both Hensel-lifted normal graphs all 13 rows vanish through q^5, at every profile with omega_F != 4
    (`own_conic_7_5_general.txt`).
  - The lane's explicit witnesses rerun byte-identically (`conic_witness.py lane`, 3 s).
- **The interpretation is rejected.** The lane reads "two descendants survive; local increase; per-node stop".
  - At q^6 both roots fail the tangency of their normal graph, T_P = E(P(q)) - (K lam P + Z):
    - root P ~ -(3/2) c X q^3: T_P = -14 c X^2 q^6;
    - root P ~ (w4 X^2/(16V)) q: T_P = (175/18) c X^2 q^6.
    These are determined: P is known modulo q^7 from H30 through q^8.
  - In C3 normalization (pivot 8d on D^2 c) these are -112 c d X^2 and 700/9 c d X^2, which C3, W11 and H32 show
    at q^6.
  - Checks:
    - own engine at the lane's profile and at every profile with omega_F != 4;
    - the reflected orientation (d stationary), with identical coefficients;
    - the lane's `conic_split.py` at order 8 with the referee rows and with its own X78 rows (identical
      transcripts, 2 s each).
  - So at this valuation no descendant survives. The stationary-affine conic is excluded there at every profile
    with omega_F != 4.
- **Missing.** Nothing for the computations. The node is not closed; see verdict 4.

### 3. The near cone p = 2, m = 4/3 (`stationary_split.md`, last section): ACCEPTED, scope wider than stated

- `conic_split.py review 7 3` reruns byte-identically.
- The own engine, at every profile with omega_F != 4, gives T_P at q^4 = A^2 order with the same coefficients:
  -14 c X^2 and 175/18 c X^2, i.e. -112 c d X^2 and 700/9 c d X^2 in C3.
- The lane's "at this fixed profile" understates the scope.

### 4. New (referee): the conic node at sampled valuations

Exact computations in the own engine, general complex profile with omega_F = 4 + w4, w4 != 0. They are results on
parameter slices, so CLAIM. Here delta = p - m, and the small quantities are F, A, L with valuations 2 delta - 1,
delta and p - 1.

| (p, m) | Regime | First failure of T_P on both roots | File |
|---|---|---|---|
| (2, 7/5), (2, 4/3) | F < A < L | A^2: -14 c X^2, 175/18 c X^2 | `own_conic_7_5_general.txt`, `own_conic_4_3_general.txt` |
| (3, 7/3), (3, 9/4) | F < A < L | A^2: the same two coefficients | `own_conic_p3_7_3.txt`, `own_conic_p3_9_4.txt` |
| (3/2, 5/6), (4/3, 3/4) | F < L < A | A L: -X (1 + 4 c K/w4) and 4 c X K/w4 | `own_conic_p3_2_5_6.txt`, `own_conic_p4_3_3_4.txt` |
| (3/2, 5/6), (4/3, 3/4) with K = 0 | F < L < A | root 0 at A L: -X; root 1 at A^2: 175/18 c X^2 | `own_conic_p3_2_5_6_K0.txt`, `own_conic_p4_3_3_4_K0.txt` |
| (7/4, 1) | F < A = L | A^2 = A L: -X (1 + c (14 X + 4 K/w4)) and (1/18) c X (175 X + 72 K/w4) | `own_conic_p7_4_m1.txt` |
| (7/4, 1) with K = 0 | F < A = L | -X (1 + 14 c X) and 175/18 c X^2 | `own_conic_p7_4_m1_K0.txt` |

- **Region I.** "F smallest" means 1/2 < delta < 1 and 2 delta < p. There the Newton polygon always has the same two
  edges, (2w/c + 3X) and w(16w - w4 X^2/V). The tangency defect fails at min(A^2, A L) with the coefficients above.
  At a tie A = L the two contributions add.
- **Which coefficients are units.** c-bar is transcendental over C and the profiles (independent residues). The
  differential constants V-bar and X-bar, however, are only algebraic over C(c-bar): the constants of the residue
  derivation form a field of transcendence degree 1 that contains c-bar. Hence:
  - the A^2 coefficients -14 c X^2 and 175/18 c X^2 are monomials, so units;
  - -X(1 + 4 c K/w4) is a unit for every K; 4 c X K/w4 vanishes only at K = 0, and then A^2 closes;
  - at the tie A = L (p = 7/4, m = 1) each root fails except on one relation among the residue constants:
    c(14 X + 4K/w4) = -1 for root 0, and 175 w4 X = -72 K for root 1. At K = 0 they become c X = -1/14 and none.
    On these loci the test moves to the next order; they are the first exceptional residue loci of the node.
- **Off region I and at omega_F = 4** (exploratory). The edge equation is no longer split with monomial roots:
  - p = 3, m = 2 (F = A): an irreducible quadratic in w with coefficients in c, V, X, w4;
  - p = 2, m = 1 (F = A = L): an irreducible quadratic whose constant term contains 96 X^3 K;
  - p = 3/2, m = 3/4 (F = L): linear factors with non-monomial coefficients, roots such as
    (V - 3 X^4 w4^2/V - 2 X^2 w4)/(16V - 48 X^2 w4);
  - p = 3, m = 1 (A = L < F): non-monomial roots;
  - omega_F = 4 (sample profile, p = 2, m = 7/5): a single edge 405 c V X^2 - 480 V w^2/c - 520 V X w - 62 X^2,
    irreducible over Q(c, V, X) (discriminant X^2 V (1048000 V - 119040/c)).
  - At p = 3, m = 1 both roots give a T_P that is nonzero at a random rational point (orders q^3, q^2): evidence, not
    a residue statement.
  - Where V-bar and X-bar enter non-monomially, exceptional relations among these differential constants are
    possible. They are algebraic over C(c-bar), not necessarily in C. Such relations would become sub-cases.

### 5. Incidental (`conic_balanced_test.txt`, `conic_weight4.txt`): no grade

- The degree-17 eliminant at p = 2, m = 1, omega_F = 4 is exploratory, as the lane says.
- The weighted chart `conic_weight.py` is a useful tool (see "Tools").

## Errors and overstatements

1. **`result.md` line 3, result 2 and "Scope of the stop" (line 15).**
   - The lane writes: "splits into at least two configurations ... meets the continuation's per-node stop rule";
     "This local increase is the specified stopping condition"; "The calculation gives a lower bound on the number
     of conic descendants".
   - Correct: at p = 2, m = 7/5 both roots are excluded at q^6, at every profile with omega_F != 4. The number of
     descendants there is zero, and the stop rule was not met.
2. **`stationary_split.md` line 1 (title) and line 56 ("Interpretation").** The same correction. The two
   "descendants" are the two simple roots of the transverse equation, and each fails one order later.
3. **`result.md` line 27 ("Ideas left at the stop", first item).**
   - The lane writes: "Estimated 15–45 minutes".
   - Correct: the step is `swarm/sw run X84 swarm/X84/conic_split.py review 8 5`, 2 s, and it decides both roots.
     The lane stopped with 1.8 h of its 2.4 h left.
4. **`stationary_split.md` line 62 and `result.md` result 3: an understatement.**
   - The lane writes: "at this fixed profile".
   - Correct: every profile with omega_F != 4 (verdict 3).
5. **`result.md` result 1: an understatement.** "local exclusion CLAIM pending referee review" is now ACCEPTED
   (verdict 1).
6. **`balanced_affine.md`: a minor point.** "two raw engines" means two row generators. The chart and normal-solve
   code was the lane's in both. That is now re-derived independently (verdict 1).

## Relation to the graph

The proposals of X83 REVIEW and X84 REVIEW are not merged yet ([29f45d4d] does not mention X84). The texts below
amend X84 REVIEW, "Relation to the graph", entry 3.

1. **Entry 3, forced tie: replace** "an affine pair (only at p = 3/2, m = 1 with 2 l_FG + omega_F omega_G != 0;
   CLAIM) or a stationary position with a quadratic partner (classification ACCEPTED, verdict 5)" **by:**
   - "a stationary position with a quadratic partner. The classification is ACCEPTED (X84 REVIEW verdict 5(a)). The
     affine pair is excluded for every p > 1 and every complex profile with omega_F != 4 (X84 `balanced_affine.md`; ACCEPTED as a
     local argument, X84 REVIEW_2 verdict 1, re-derived in an own chart and normal solve)."
2. **Entry 3, unforced conics: add** "Excluded at (p, m) = (2, 7/5) and (2, 4/3) for every complex profile with
   omega_F != 4, in both orientations. Both roots of the transverse rate fail the tangency of their normal graph at
   order A^2 = (t^p x)^2 (exact; X84 REVIEW_2 verdicts 2-3, two chart codes and two row generators). The same holds,
   at order min(A^2, A L), at (p, m) = (3, 7/3), (3, 9/4), (3/2, 5/6), (4/3, 3/4), and at (7/4, 1) off one relation
   among the residue constants per root (CLAIM, sampled valuations, X84 REVIEW_2 verdict 4)."
3. No fact is contradicted. The node list of [a6f912ca] Missing (1), as proposed in X84 REVIEW Relation 4, is
   unchanged except that the forced tie is now one family.

## Open questions

1. **Region I uniformly.** For all (p, m) with 1/2 < delta < 1 and 2 delta < p, and omega_F != 4: is the tangency
   defect of the two normal graphs a unit at order min(A^2, A L)?
   - The sampled coefficients are -14 c X^2 and 175/18 c X^2 at A^2, and -X(1 + 4 c K/w4) and 4 c X K/w4 at A L.
   - They are universal at the sampled points.
   - On the tie line delta = p - 1 (A = L) the two add. Each root then survives on one relation among the residue
     constants (verdict 4). Do those loci close at the next order?
2. **Off region I and omega_F = 4.** Do the algebraic roots of the transverse equation (irreducible quadratic edges)
   fail tangency? On which loci of the differential constants (V-bar, X-bar, profiles) does the test degenerate?
3. **The forced stationary-quadratic family** (delta = 1/2). It is the delta -> 1/2 end of the root
   P ~ -(3/2) c A. Does it fail at the analogous order?
   - In the stationary chart at delta = 1/2 the W31 pivot becomes (12V/d^2)(3 d X^2 w4/c - 16 V^2)
     (`own_conic_forced.txt`). This is a unit on that family, since d-bar is quadratic and V-bar affine in the
     residue time.
4. **The intermediate affine pair** (p = 1, 0 < m < 1, 16UV = U + V - F) is unchanged and not yet attempted.

## What it answers

- **The brief.** The continuation took the review's order:
  - item 1 (the affine forced tie) is closed: ACCEPTED;
  - item 2 (the stationary conic) was begun and stopped at a split that is not one;
  - items 3 and 4 were not reached.
  The session used 37 min of 2.4 h.
- **P3's tests on the h_F != 0 tree.** Neither is met.
  - Frontier: 3 coarse nodes before and after. The forced tie is narrowed to one family. The conic is closed at six
    sampled valuations of region I (two exact at every profile, the rest CLAIM), and at the seventh off one relation
    among the residue constants per root.
  - Constants at the sampled valuations: the profiles enter only through K = 2 l_FG + omega_F omega_G, the
    combination that already governed the affine tie.
  - The differential constants V-bar and X-bar enter non-monomially off region I. That is the place to watch.
- **Premise.** The brief asked what (T) at h_F != 0 needs: the generic-position threefold configurations.
- **If the results hold as stated.** (T) at h_F != 0 reduces to:
  - the intermediate affine pair;
  - the stationary-affine conic off the closed valuations (uniform region I; region II; omega_F = 4);
  - the forced stationary-quadratic family;
  - dim S <= 3 (X75, CLAIM) and X78's threefold reductions (accepted in outline).

## The stop: significance and routes around it

The user's question.

### 1. Is the stop significant?

**No. It is an artefact of the order of the test (bookkeeping), not of the method, the profile or the chosen point.**

- **What triggered it.** At p = 2, m = 7/5 the divided H30 has two simple roots, and both lift to jets satisfying
  all 13 rows modulo q^6.
- **Order.**
  - On a root of H30 the rate P_k is fixed by H30 at q^(k+2). The tangency E P = K lam P + z at q^k needs P_k,
    through V d/dd P_k.
  - With H30 through q^7 (the lane's runs) tangency is determined through q^5 only.
  - The first nonzero defect sits at q^6 = A^2. That is the same A^2 order at which the lane's own m = 4/3 test
    failed, at q^4 there. The lane's witnesses lay one order below the test.
- **Profile.** The fixed profile was harmless. The closure holds at every complex profile with omega_F != 4.
- **Method.** The normal graph plus its tangency closes the point. Nothing new is needed there.
- **Bookkeeping.** Two roots of a transverse equation are the normal output of a Newton polygon with two edges, not
  a growth of the case tree.
  - Here the two edges are the forced tie's two families continued into the unforced region. Root P ~ -F/(16V) is
    the affine pair 16UV = -F with U = P small; root P ~ -(3/2) c A carries d'' ~ -F/(8c), the stationary-quadratic
    family.
  - The rule as applied counted sub-configurations at an arbitrary precision. It should count them only after each
    has been carried one full transverse layer beyond the layer that created it. Here the split is created by the
    powers of F (and F^k A), and the next layer is the first order where A^2 or A L enters the tangency.

### 2. Where the node's real difficulty lies, and how to get around it

1. **Region I, uniformly in (p, m) and the profile.**
   - The obstacle is that v(F) = 2 delta - 1 -> 0 as delta -> 1/2. The number of F-orders below A^2 is then
     unbounded, so no fixed truncation covers the region.
   - The way around is the lane's own device for L in `affine_uniform.py`:
     - keep F and L as indeterminate coefficients and expand only in A, T (and e = T L);
     - use the frozen-speed chart of `stationary_chart.py` / `conic_weight.py`;
     - solve the two edges as series in A whose coefficients are rational in F and L (the powers of F that appear
       in denominators mark where region I ends);
     - show that T_P at A^2 (and A L) is a unit.
   - F is a unit at delta = 1/2. So the same computation, run without assuming F small, should also treat the forced
     stationary-quadratic family, the third open configuration (open question 3).
2. **Off region I and omega_F = 4.**
   - The (p, m)-plane is cut into finitely many cones by the ties among the weights of the monomials of R and T_P
     (the normal fan of their supports, at bounded weight). Work cone by cone.
   - On an algebraic edge root, test tangency by the resultant in w of the edge polynomial and the leading face of
     T_P. No explicit root is needed.
   - Coefficients that involve c only besides profiles are nonzero by the transcendence of c-bar over C.
   - The leftover loci are algebraic relations among c-bar, V-bar, X-bar and the profiles; the first ones already
     appear on the tie line A = L of region I. They are finitely many per cone and become sub-cases, each needing
     the next order.
   - omega_F = 4 (F = 0) is one more cone family, with a single quadratic edge.
3. **Restate the stop rule** (`Next steps`).

## Tools and techniques

- **Tangency of a normal graph.** A transverse rate P solved from a row with a unit pivot is a function of the chart
  coordinates. Its E-derivative must then equal the field. The defect is determined through order (precision of the
  row) - (order of the pivot) - 1, and that is how far the row must be carried. This is the test that closed the near
  cone and now closes the split. Reusable at every node where a normal is fixed algebraically.
- **The referee's fixed-valuation engine** `review/c2/own_conic.py` (with `own_lib.py`) is a ready second engine
  for the next lane. It handles:
  - any (p, m) = (K/N, M/N);
  - symbolic or numeric profiles, and omega_F = 4 + w4;
  - both orientations;
  - the Newton polygon of the divided H30, Hensel lifts (with non-monomial roots through auxiliary unit symbols)
    and the tangency defects, with the precision through which each is determined.
- **The frozen weighted chart** of the lane (`stationary_chart.py`, `conic_weight.py`) gives the multivariate
  expansion in (P, A, L, F, T, e) for route 1 above.
- **Unification of forced and unforced.** The forced tie's two families and the unforced conic's two roots are one
  family over delta >= 1/2, with F passing from a unit to a small quantity. Treating F as a coefficient, as L was
  treated for the affine tie, puts them in one computation.

## Important

1. **The stop was premature.** The conic "split" at p = 2, m = 7/5 closes at the next order, q^6. Both roots are
   excluded at every profile with omega_F != 4 and in both orientations (verdict 2). The lane's own script decides
   it in 2 s. The per-node stop rule was not met, and the conic node is open only off the closed valuations.
2. **The affine forced tie is ACCEPTED** (verdict 1). The forced tie is now the stationary-quadratic family alone.
3. **The frontier on h_F != 0 stays at 3 coarse nodes, two narrowed.** P3's failure test is not met. The difficulty
   of the conic node is off region I and at omega_F = 4: algebraic transverse roots, and residue constants entering
   non-monomially. The two roots at the stop are not where the difficulty lies.

## Next steps

1. **Continue X84's line** (Astra, effort max, repository, 4 h, cores 0-7, 3 GB, with the cluster; brief by a
   brief writer). Restate the stop rule: "count a node's descendants only after each has been carried one full
   transverse layer beyond the layer that created it (for the conic: through the first order where A^2 or A L enters
   its tangency); stop if more survive than the node had".
   - (a) Region I uniformly, by the F-as-coefficient frozen chart (route 1). It includes the forced
     stationary-quadratic family at F a unit.
   - (b) Off region I and omega_F = 4 cone by cone (route 2), first the three tie lines delta = 1, p = 2 delta and
     delta = p - 1.
   - (c) The intermediate affine pair (REVIEW Next steps 1, item 3).
   - Second engine: `review/c2/own_conic.py` at sample valuations, `review/eng.py` for rows.
2. **A cheap first check** (minutes, any lane or a referee). Run `own_conic.py` on a grid of region-I valuations with
   numeric profiles, to see whether the A^2 / A L coefficients stay universal before a uniform proof is built.
3. As in REVIEW Next steps 2-4: the (t, x, c) projection (open question 3 there), surfaces at h_F = 0, the graph
   merge of REVIEW Relation 1-4 together with Relation 1-2 here.

## Reproduction (this review)

From the repository root. All runs use `swarm/sw run X84 ...` on cores 0-7 with 3 GB. `review/c2/run_all.sh`
reruns everything; times are in `review/c2/TIMES.txt`.

| Command | Output | Time | For |
|---|---|---|---|
| `review/c2/rerun.sh` (lane scripts) | `rerun_*.txt`, identical to the lane's | 1-3 s each | reruns |
| `conic_split.py review 8 5`, `conic_split.py lane 8 5` | `rerun_split85_review.txt`, `rerun_split85_lane.txt` | 2 s each | verdict 2: q^6 failure, both row generators |
| `own_uniform.py` | `own_uniform.txt` | 2 s | verdict 1, uniform part |
| `own_tie.py 2 2 3 3 general` | `own_tie_balanced.txt` | 3 s | verdict 1, p = 3/2 |
| `own_tie.py` at p = 2, 3, 7/4, 5/4 (and K = 0) | `own_tie_p*.txt` | 1-3 s each | verdict 1, spot speeds |
| `own_conic.py 5 7 10 8 1 2 fixed / general / general reflect` | `own_conic_7_5_*.txt` | 1-2 s | verdict 2 |
| `own_conic.py 3 4 6 7 1 2 general` | `own_conic_4_3_general.txt` | 5 s | verdict 3 |
| `own_conic.py` at the valuations of verdict 4 | `own_conic_p*.txt`, `own_conic_omF4.txt`, `own_conic_forced.txt` | 1-250 s | verdict 4, open question 3 |

No run was stopped by a limit except one exploratory region-II run, which I stopped myself: its row check
on symbolic roots grew past 1 GB in 6 min. It was rerun without that check (18 s); the stopped run is recorded in
`TIMES.txt`. No cluster request.
