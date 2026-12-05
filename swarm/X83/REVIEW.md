# Review of X83: (T) by the uniform programme, the varying-centre wall and the depth-two tree

Referee (Opus), 4-5 Dec. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, `wall.md`, `tree.md` (all of
them line by line), the scripts `brief/vwall_faces.py`, `wall_reduced.py`, `wall_resultants.py`,
`wall_exceptional.py`, `wall_normal.py`, `parabolic_fan.py`, `parabolic_faces.py`, and their transcripts; for the
inputs X78 REVIEW (addenda of 4 Dec: C7, C8, verdicts 5(a), 5(b)), `rounds/R16/STRATEGY.md` P3, the graph facts
a6f912ca, 29f45d4d, 4033d044. Cores 0-7, at most 2.5 GB. Scripts and logs in `review/` (not committed). The graph is
unchanged.

**Summary.**

- **The wall exclusion holds: ACCEPTED.** At every fixed complex profile with h_F != 0 (and w_0 != 0) a fixed-profile
  level-five invariant variety on the guarded chart has no logarithmically regular prime over t = 1/k = 0. Every
  computation behind it was re-derived independently of the lane's code: a second face engine, then Singular (or sympy
  for the transverse determinant) in place of the lane's flint (table in "Reproduction"); every one agrees with the
  lane's numbers. It needs only X78's ACCEPTED 5(b) and C8, not X75's CLAIM inputs.
- **The parabolic fan is right as stated** (reproduced by a second engine): at the one profile P0 (h_F = 0,
  omega_F = 4, l_FF = -4, m_FFF = 8, all else 0) flat residue data pass all 13 first faces for every 0 <= w < 2.
  Its use as the stop signal is overstated: the four h_F = 0 nodes were already open before the lane (X78 REVIEW,
  second addendum, open question 2), P0 lies on a stratum of codimension 5 inside h_F = 0, and at a generic h_F = 0
  profile the C3 face (-h_FF) removes flat data for all 0 <= w <= 1 (own computation). Only 1 < w < 2 with X = 0
  stays flat at every profile.
- **The two unbounded refinements at non-generic primes are right** (ACCEPTED, elementary valuation theory). They
  bound an enumeration of *all* primes, which no proof needs; the lane says so too.
- **Premise.** The stop was triggered inside h_F = 0. The goal does not need h_F = 0: (T) feeds (R5) and so (N),
  and a closed axis is elliptic iff h_F < 0 (`statements/KNOWN_THEOREMS.md` Sec. 3). On h_F != 0 the P3 test was not
  met. See "Stop criterion: significance and routes around it".

## Verdicts

### 1. No logarithmically regular polar prime at h_F != 0 (`wall.md`): ACCEPTED

- **Statement.** Let S be an irreducible X-invariant subvariety of dimension >= 2 of the fixed-w_0 chart
  K Kb Q Qb != 0, w_0 != 0, on which Phi is constant, at a fixed complex profile with h_F != 0. Then no divisorial
  valuation of S over t = 1/k = 0 has D preserving its valuation ring and maximal ideal.
- **Scope.** Every fixed complex profile with h_F != 0 (beta != 0 as in X78's chart); every residue dimension and
  every ramification index. Inputs: X78 5(b) (the prime lies on the square-root wall: x, l bounded, Z = T z a unit)
  and C8 (constant centre residue excluded on the wall), both ACCEPTED. X75's CLAIM inputs (degree 23, dimension,
  velocity classification) are not used.
- **What X83 adds** is the varying-centre wall (X nonconstant, so X is transcendental over the constants of the
  residue derivation). I read the argument line by line; it is complete:
  - W11 and W30 are linear in (dL, dP) with determinant -B(B-1)(B-4), so off B = 0, 1, 4 they give the residue
    field; then W31 factors as F G8 over the guards.
  - **D_0 B != 0.** B is transcendental over Q, so Q(B) embeds in the residue field. On F the profiles enter C3 only
    through q(X) = omega_F X^2 + 2 omega_G X + h_FF, a polynomial in X with constant coefficients; q''' = 0 and two
    derivatives give J, DJ, D^2 J. On G8, G8 and three derivatives (no profile occurs in W11, W30, W31). The
    resultants in l of J with DJ and D^2 J have a gcd whose non-guard part is free of the last variable. So the
    two resultants are coprime in Q(B)[last variable], and a Bezout identity evaluated at the residue point gives
    1 = 0. This is valid even if the other residues are algebraic over B, as the lane says. The guard factors
    removed (B, B - 1, B - 4, X, 1 - X^2, the pivot c(B), a and a - 1 on the graph of G) are all nonzero at the
    residue point; multiplying by denominators only weakens the equations.
  - **D_0 B = 0.** Then P = L/2. X (hence 1/X^2) is transcendental over the constants, which contain B, so every
    X-coefficient of an equation in (B, X) vanishes at B. This forces B in {0, 1, 4}.
  - **B = 1, 4.** W11 has a constant pivot for dL. The common invariant divisor over Q(X)[L] is 1 at B = 1 and
    L - 4X/3 at B = 4. On (B, L, P) = (4, 4X/3, 2X/3) the 13 faces vanish iff the profile lies on the lane's
    one-parameter stratum (h_FF = h_FFF = 3, l_FF = -l_GG = m_FFF/3, all other profiles 0; h_F = 1).
  - **Transverse layer at B = 4.** Take n = l - 4x/3, v = Z - A and mu = min(nu(T), nu(n), nu(v)) > 0. Modulo
    valuation 2 mu, nine rows (C3, DC3, W11, DW11, W30, DW30, W31, H30, DH30) are linear forms in
    (n_0..n_2, v_0..v_3, beta T, m_FFF beta T). Their coefficients are polynomials in the actual x, and the
    determinant is -1280 x (x^2 - 1)(118448 x^6 - 96764 x^4 - 69996 x^2 + 37287)/81 (own; the lane gave its value
    at x = 2, -4940587520/9). That is a unit at transcendental X, so the adjugate puts every column, T included, in
    valuation >= 2 mu, against the minimum. Splitting off m_FFF beta T as its own column covers every value of the
    free profile m_FFF, 0 included.
- **Evidence, own.** Each item below was computed from the raw rows, through my own code and a different engine:
  - **The 13 faces.** Recomputed with X78's v5 engine (`review/v5/own_logjets.py`), which has its own Laurent
    arithmetic and Frenet dictionary; the lane's faces come from `review/cont/wall/own_engine.py`. All 13 agree
    with `brief/vwall_faces.txt` with ratio 1 (`review/own_faces_v5.txt`).
  - **F.** Derived in the original coordinates (X, B, L), not in the lane's ratios. Singular resultants give
    degrees (83, 30) and (100, 35) in (B, X). The gcd has the factors B, B - 1, B - 4, X - 1, X + 1 only
    (`review/own_res_F.txt`).
  - **G8.** My own reduced-chart code with Singular resultants. J has degrees (12, 3, 3), as in the lane; R_1, R_2
    have degrees (110, 12) and (151, 18). The gcd has degree 0 in s and is the lane's degree-11 polynomial in B times
    the pivot quartic, B and B - 4 (`review/own_res_G.txt`).
  - **Constant amplitude.** A Groebner elimination in Q[B, X] with B(B-1)(B-4) X (1 - X^2) inverted. The gcd of
    all X-coefficients is 1 (`review/own_wall_const.txt`; the lane's resultants: 32 B^2 (B-4)(B-1)^2, all guards).
  - **B = 1, 4.** Singular std over Q(X), then the invariant closure: 1 at B = 1, 3L - 4X at B = 4. The profile
    ideal of all 13 faces on the survivor is exactly the lane's stratum, of dimension 1 (`review/own_exc.txt`).
  - **Transverse layer.** Own linearization (a formal small parameter, D^k x expanded exactly to first order) of the
    v5 engine's first two T-layers. The epsilon^0 part of all 13 rows vanishes identically on the stratum (the
    converse direction). The 9 x 9 determinant polynomial is the one above, for A = 2 and A = -2. All 26 forms (13
    rows and their D) have full rank 10 in their 10 unknowns at a sample point, which supports the 9 x 9 choice
    (`review/own_normal.txt`).
- **Reruns.** All six replay commands of `wall.md` give byte-identical transcripts, and `vwall_faces.txt` is
  regenerated byte-identically (sha256 f3e80848...). Each command takes 1-9 s (`review/rerun/`).
- **File.** `swarm/X83/wall.md`. Nothing is missing for the grade.

### 2. Flat parabolic data at P0 (`parabolic_fan.py`, `parabolic_faces.py`): ACCEPTED, with a scope note

- **Statement (as the lane states it).** Take h_F = 0, beta = 1, omega_F = 4, l_FF = -4, m_FFF = 8 and every other
  profile 0 (P0). Then X = L = 0, all normalized positive jets 0 and a spin amplitude A != 0 satisfy the first
  nominal face of every one of the 13 rows, for every rational spin weight 0 <= w < 2. The slope is imposed before
  the faces are taken.
- **Evidence.** The rerun is identical. An own fan with the v5 engine (`review/own_fan.py P0`) gives the same
  breakpoints (0, 1, 2; and 1/2 in H44) and no obstruction (`review/own_fan_P0.txt`).
- **Scope, own computation.** P0 is special.
  - The lane's symbolic faces (`parabolic_faces.txt`) show that flat data need:
    - at w = 0: h_FF = h_FFF = h_FFFF = 0, l_FF = -(omega_F^2 - 6 omega_F + 12), and m_FFF fixed by W30. This is a
      codimension-5 stratum of h_F = 0;
    - at 0 < w <= 1: h_FF = h_FFF = h_FFFF = 0.
  - At two random profiles with h_F = 0 (`review/own_fan_random1.txt`, `random2.txt`), flat data are obstructed at
    every weight 0 <= w <= 1. The C3 face alone gives -h_FF != 0 there.
  - For 1 < w < 2 the generic first faces of all 13 rows contain no pure spin term. So the flat data pass at P0, at
    both random profiles, and at every profile where these generic faces are the actual first faces.
  - Exact at the profiles named. "1 < w < 2 passes at every h_F = 0 profile" is CLAIM: at special profiles a face
    can drop and the next one was not tested.
- **What it shows.** At h_F = 0 the first faces carry no information on flat data in 1 < w < 2, at any profile, and
  in 0 <= w <= 1 on the stratum h_FF = h_FFF = h_FFFF = 0. It shows no compatible higher jets and no S, as the lane
  says.

### 3. The degree-23 bound is generic only; the non-generic refinements are unbounded (`tree.md`, last section): ACCEPTED

- **(i) Scope of 23.** A degree bound n for S over the positions bounds the ramification index over a base DVR of
  C(t, c, d). It therefore bounds the denominators of pole orders relative to t only at primes over a base valuation
  with nu(t) = 1. Example: the generic divisor t = 0, where X78 swept the ties through e = 23. Correct. The lane's
  URGENT status line of 22:39 corrected the brief, not a graph fact: [29f45d4d] (b) is scoped to "every prime over the
  generic point of t = 0".
- **(ii) Monomial valuations.** The monomial valuation on C(t, c) with weights (N, M) on (t, 1/c) is divisorial, and
  so is every prolongation of it to the function field of S. It gives c the pole order M/N relative to t. For
  M/N > 1 the prime is irregular, by the accepted log-regular bounds (x, l bounded; z of order < 1 in t-units).
  Correct. Invariance of such a prime uses [29f45d4d] (a) (CLAIM), as the lane's root does.
- **(iii) Weighted blow-ups.** Blow up at a general smooth point of an invariant polar curve with y = pi^N Y. I
  checked the chart computation:
  - pi^(N-r) D = b(0,0) d/dY + O(pi), so the divisor is invariant with a nonzero residue velocity;
  - every listed state function has a constant residue;
  - variation appears only at order N.

  Correct, conditional on a surface S existing.
- **What it does not show.** A proof needs one prime per S, not all of them; the lane says this as well. So (ii) and
  (iii) show that the all-prime enumeration has no uniform depth, not that the programme branches without end.

### 4. The depth-two tree (`tree.md`): accepted in outline, as bookkeeping

- The rows inherit their grades correctly. I checked the R rows against X78's verdicts 3, 5(a), 5(b) and C8, the G
  rows against verdict 4 and C7, and the global surface remarks against verdict 7.
- The tree should note that C7 and C8 are ACCEPTED in X78 REVIEW but still CLAIM in the graph until the R16 merge.
- One inconsistency; see Errors 3.
- The weight catalogue (`face_weights.py`, `.json`, `.txt`) is CLAIM, incidental. It is a support table of input
  weights, not a closure. I reran nothing in it beyond reading the generator.

### 5. First unresolved equations at the open nodes (`tree.md`, middle section): CLAIM, incidental

These are mostly restatements of X75/X78 face identities, which are ACCEPTED where X78 REVIEW says so. Among the new
ones, I checked these by hand:
- at h_F = 0 with bounded spin, the leading pair forces h_FF = S_0 = L = 0;
- the trace identity at L = 2X.

## Errors and overstatements

1. **`BRIEF.md`, "CLAIM inputs the tree rests on".** "The bound 23 also bounds the ramification, hence the
   denominators of the pole orders."
   - Correct: it does so only over a base valuation of the positions where t has order 1, such as the generic
     position divisor (verdict 3 (i)).
   - The lane's URGENT status line fixed this. No graph fact needs a change.
2. **`result.md`, "What failed", and `tree.md`, "Depth-two stop test".** "The parabolic open frontier increases from
   one node to four at the same profile. This meets P3's stated stop test."
   - The four h_F = 0 children (X = 0 with bounded spin, 0 < w < 1, w = 1, 1 < w < 2) were open before the lane
     (X78 REVIEW, addendum 2026-12-04 (second), open question 2). The lane closed one node, the varying-centre wall,
     and opened none in R.
   - Correct statement: "At P0, which lies on a codimension-5 stratum of h_F = 0, none of the four h_F = 0
     log-regular nodes closes at the first faces. At a generic h_F = 0 profile, flat data are excluded for
     0 <= w <= 1, and only 1 < w < 2 with X = 0 passes the first faces with flat data."
   - Whether that meets the P3 test depends on how the test counts nodes (see the stop-criterion section).
3. **`tree.md`, table row "R | h_F = 0, bounded spin": "X = 0 open".** The tree's own text two sections later
   derives h_FF = S_0 = L = 0 there from X75's leading pair. So the node is closed off h_FF = 0, and only the stratum
   h_FF = 0 is open. The same leading pair governs 0 < w < 1 (X78 REVIEW, second addendum, (b) 3). The 0 < w < 1 node
   at X = 0 therefore also needs h_FF = 0 on the spin-free pair (my reading of the same identity; CLAIM).
4. **Minor.**
   - `BRIEF.md` cites `brief/vwall_N.out` and other first-test outputs, which are not in git. They were CLAIM and are
     superseded by the lane's exact files.
   - The brief writes N = (B - 1) F G8. After cancellation the numerator is F G8, with (B - 1) in the denominator
     (`review/own_wall_derive.txt`). Nothing depends on it.

## Relation to the graph

1. **[29f45d4d], clause (c): extension (new, ACCEPTED).** Proposed bullet:
   - **[ACCEPTED] No logarithmically regular polar prime at h_F != 0** (X78 5(b), C8; X83).
     - **Statement.** At a fixed complex profile with h_F != 0, an S as in the entry has no divisorial valuation
       over t = 1/k = 0 at which D preserves the valuation ring and its maximal ideal. Equivalently, every prime of S
       over t = 0 is irregular.
     - **Scope.** Every fixed complex profile with h_F != 0, w_0 != 0; every residue dimension and ramification
       index. It does not use X75's CLAIM inputs.
     - **Evidence.**
       - X83 `wall.md`: exact over Q (resultant gcds in the ratios L/X, P/X, 1/X^2; the constant-amplitude
         coefficient gcd; gcds over Q(X)[L] at B = 1, 4; the profile stratum; the 9 x 9 transverse minor).
       - X83 REVIEW, verdict 1: the faces from the v5 engine; F in the original coordinates and G8 by Singular
         resultant gcds; the constant amplitude by Groebner elimination; B = 1, 4 and the stratum over Q(X); the
         transverse determinant by an own linearization, giving the identical polynomial.
     - **Covers:** the varying-centre square-root wall, the last open child of (c). "Remaining in this branch"
       becomes "none at h_F != 0".
   - In the bullet "Logarithmically regular polar primes at h_F != 0" (X78's second addendum), replace "Remaining in
     this branch: the square-root wall with varying centre" by a pointer to the new bullet.
2. **[a6f912ca], Missing (1).**
   - Remove "varying-centre square-root walls at h_F != 0".
   - Replace "h_F = 0 (bounded positions with centre residue 0, unbounded quadrupoles)" by:

     "h_F = 0, log-regular, X = 0. Bounded spin and 0 < w < 1 force h_FF = 0 (X75's leading pair). For
     0 <= w <= 1 flat residue data fail the C3 face unless h_FF = 0, and need h_FF = h_FFF = h_FFFF = 0. For
     1 < w < 2 flat data pass all first faces at generic profiles (X83 REVIEW, verdict 2)."
   - Add a note: "(N) needs (T) only at real h_F < 0 (Gamma is elliptic iff h_F < 0), so h_F != 0 suffices for the
     route (T) => (R5) => (N)."
3. **[29f45d4d], entry (a)/(b), note (new, ACCEPTED, verdict 3).** "The degree bound 23 bounds ramification over a
   base valuation of C(t, c, d). It bounds pole-order denominators relative to t only at primes over a base valuation
   with nu(t) = 1, such as the generic divisor t = 0. At other primes the orders relative to t are unbounded:
   monomial valuations on (t, c), and weighted blow-ups at points of a polar curve of a surface (X83 `tree.md`)."
4. **No graph fact is contradicted.**

## Open questions

1. **At h_F != 0, the irregular generic-position nodes.** These are:
   - p = 1, 0 < m < 1 (internal wall at 2m = 1);
   - m = p = 1 with omega_F = 4, l_FG = -2 omega_G;
   - p > 1: the two unforced conics, and the tie p - m_+ = 1/2.

   The question for each: does the varying-residue device (constants turned into polynomials in a varying residue,
   then removed by differentiation) close it? At m = p = 1 the residue r has E log r = -3, so r varies.
2. **Surfaces and non-generic primes.** Take a surface S and its generic divisor over t = 0 in a dominant
   two-position projection, (t, c) or (t, cd).
   - Is the ramification there bounded by a degree bound for S over that plane?
   - Which of C7's exclusions survive with one independent position residue (X78 REVIEW, C7 reading, open
     question 1)?
3. **h_F = 0, 1 < w < 2, X = 0, flat data.** Flat data mean the induced derivation vanishes on every measured
   residue, so D vanishes along the prime. Do the first faces in the saturated derivation E = pi^(-r) D (or in the
   quotient by the h_F = 0 scaling) carry a varying residue and an obstruction at generic profiles?
4. **h_F = 0 on the stratum h_FF = h_FFF = h_FFFF = 0.** Is it special for (T)? For example, does it carry
   level-five solutions of a known class (Killing, algebraic orbits) whose primes realize the flat data? If it does,
   no local argument at that node can work.

## What it answers

- **Task 1 (the tree to depth 2).** Done. The bookkeeping is correct, with Errors 3.
- **Task 2 (finite, or where it branches without end).** The lane gives two answers.
  - An all-prime enumeration at I has no uniform depth (verdict 3). That is true, but it is not the question a proof
    needs.
  - At h_F = 0 the four parabolic children pass the first faces at P0 (verdict 2).
  - Neither shows that the programme cannot be finite.
- **Task 3 (close open nodes).** The first node, the varying-centre wall, is closed exactly: ACCEPTED, verdict 1. With
  X78, the whole log-regular branch at h_F != 0 is closed. This is the brief's "if it succeeds" for that branch, and
  it is real progress for (T): at h_F != 0 a counterexample S has only irregular polar primes. The lane did not
  work the next nodes at h_F != 0; it stopped after 23 minutes of 4 h.
- **Premise check.**
  - The brief and STRATEGY P3 posed (T) "for every choice of the lower constants". The project needs (T) only where
    it gives (N), and that is h_F < 0, since Gamma is elliptic iff h_F < 0 ([4033d044]: "Real data are what (N)
    needs"; `KNOWN_THEOREMS.md` Sec. 3).
  - The P3 failure test was evaluated on the full constant space. It was triggered at h_F = 0, on a special profile,
    by nodes that were open before.
  - The brief's first test was a good one: it set up the varying-residue device and the B = 4 survivor, and the lane
    made both exact.
- **If verdict 1 holds as stated** (it does): at h_F != 0, (T) reduces to the irregular branches G (p = 1 with a
  polar or intermediate centre; p > 1) and I (surfaces, non-generic primes). Every one of these was already open; none
  is new.

## Tools and techniques

- **The varying-residue device, made exact.** Constants are D_0-constants. Along a varying residue X they become
  polynomials in X with constant coefficients, and differentiation in X (d/dX = D_0/(dX)) removes them. This gives
  equations free of the constants with no sampled profile.
  - Together with the weighted quotient chart (l = L/X, s = P/X, a = 1/X^2, E = D_0/X), it lowered the elimination
    to three variables, with resultant gcds of B-degree <= 151 in seconds.
  - It applies wherever a residue moves with a known law: m = p = 1 (E log r = -3) is the next candidate.
- **The Bezout argument over Q(B) with a transcendental residue,** after stripping guard factors that are nonzero at
  the residue point. It is valid in any residue dimension. It needs a gcd that is free of the last variable, not a
  constant multivariate gcd, and the lane got this right.
- **The transverse minor with a split profile column.** Treating m_FFF beta T as a column of its own makes the minor
  free of the profile, and one determinant covers every value of m_FFF.
- **The exact lower-envelope fan check** (`parabolic_fan.py`; own: `review/own_fan.py`). For any rows and any spin
  weight it lists the breakpoints and tests one point per interval. It is cheap (seconds) and reusable for the
  w-fans at irregular nodes.

## Important

1. **Verdict 1 is ACCEPTED.** At h_F != 0 there is no logarithmically regular polar prime, at every complex profile,
   residue dimension and ramification. The proposed graph text is above (Relation 1). Together with X78, the
   log-regular branch of (T) at h_F != 0 is closed.
2. **The stop signal does not concern what the goal needs.** It lies in the h_F = 0 subtree, which (N) does not need
   (elliptic iff h_F < 0). The four nodes were open before, and three of them fail for flat data at a generic h_F = 0
   profile. The conclusion "(T) rests on P2 and evidence" should not be drawn for h_F != 0 on this evidence; see the
   next section.
3. **The scope of the bound 23** (Errors 1, verdict 3): it bounds denominators only at primes over the generic
   position divisor. No graph fact has to change.

## Stop criterion: significance and routes around it

The user's question, after the regular checks.

### 1. Does it block the line?

**Short answer: it does not block the line that matters, and the lane stopped too early.**

- **What triggered the stop.** Three things:
  - (a) at P0 the four log-regular h_F = 0 children pass the first faces with flat residue data;
  - (b) refining "R, h_F = 0" by the spin weight gives four open nodes;
  - (c) an enumeration of all primes at I by pole orders is unbounded.
- **Constant range.** Each item, in turn:
  - (a) and (b) live at h_F = 0. A closed axis is elliptic iff h_F < 0, and (R5) gives (N) at the constants of the
    axis. The chain (T) => (R5) => (N) therefore needs (T) only at h_F != 0, really only at real h_F < 0.
  - On h_F != 0 the log-regular branch is closed in full (verdict 1). The open nodes there (G: p = 1 with
    0 < m < 1, m = p = 1, the p > 1 conics and the tie; I) are those the X78 referees listed before the lane. None
    was added, so the P3 test "the open nodes increase at depth 2" is not met on h_F != 0.
  - (c) is not specific to h_F = 0, but it bears on an enumeration that no proof uses (verdict 3).
- **Mechanism or bookkeeping?** Mostly bookkeeping, with one real limit.
  - **The chosen profile.** P0 lies on a codimension-5 stratum of h_F = 0. At a generic h_F = 0 profile the C3 face
    is -h_FF on flat data, and it excludes them for every 0 <= w <= 1. X75's leading pair closes bounded spin at
    X = 0 off h_FF = 0 (`tree.md`); the same pair should do so at 0 < w < 1 (Errors 3, CLAIM). So "four open
    children at one profile" becomes one flat child at a generic h_F = 0 profile (plus the non-flat residue cases of
    w = 1 and 1 < w < 2 that were open before).
  - **The counting.** The literal test counts children of one node, and every depth-1 node with open children
    "increases" under that count, including G. A count that compares the frontier before and after the lane gives
    9 open nodes before and 8 after on the brief's list (the wall closed, none added).
  - **The real limit** is the node h_F = 0, 1 < w < 2, X = 0. Here flat data pass all first faces at every generic
    profile. Flat data mean the induced derivation vanishes on every measured residue, so there is no varying residue
    for the device, and constants of all weights enter the first faces at once. P3's premise ("constants enter
    through lower layers, lowest weight first") holds at irregular primes, where the leading field at infinity is
    free of constants. It does not hold at log-regular primes, where x and l are bounded. At h_F != 0 the varying
    centre (dX = h_F - X^2) made up for this; at h_F = 0 with X = 0 nothing does. So the residue-level step of the
    mechanism fails at this one node. It is a limit of the method at a node, not a proof that the tree is infinite.
- **Would one more order decide it?**
  - Not in the same bookkeeping. On flat data the next equations involve the unknown valuations of x, l and Dz/z
    relative to T, so "one more order" is a new fan in those rates, not one layer.
  - A renormalization could decide it: the saturated derivation E = pi^(-r) D, or the quotient by the h_F = 0
    weighted scaling, as the lane's chart (l, a) is the quotient at h_F != 0. This is open question 3.
- **Would a generic profile decide it?** In part.
  - It removes 0 <= w <= 1 for flat data (own computation), and bounded spin and 0 < w < 1 at X = 0 (h_FF = 0
    forced).
  - It does not decide 1 < w < 2.
  - (T) has to hold at special profiles too, so h_F = 0 needs the stratum h_FF = h_FFF = h_FFFF = 0 in any case.

### 2. Routes around it

| Route | What | Weight | Next lane? |
|---|---|---|---|
| A. Rescope P3 to h_F != 0 | State the target as (T) at h_F != 0 (for (N): real h_F < 0) and re-evaluate the P3 test on that tree. R is closed there; the frontier is G (p = 1 with 0 < m <= 1, p > 1) and I. No mathematics needed for the rescoping; a graph note (Relation 2). | none | The decision, by the orchestrator and the user; it is the precondition of B and C |
| B. The irregular G nodes at h_F != 0 | First m = p = 1 (omega_F = 4, l_FG = -2 omega_G), where E log r = -3 makes r vary: the varying-residue device of verdict 1 applies (the lane's third idea). Then the transverse rows on the two unforced conics, then the tie with its (4 - omega_F) term. Engines: X78's `critical_faces`, `irregular_position.md`, the X83 resultant code. | Workstation; m = p = 1 about half a day (the lane's estimate), the conics a day | **Yes, first.** In the repository, Astra xhigh, 4 h, cores 0-7, 3 GB. The P3 test is applied to the h_F != 0 tree only. |
| C. Surfaces and non-generic primes by one distinguished prime | Choose the generic divisor over t = 0 in a dominant two-position projection ((t, c) or (t, cd), dominant by X75's position-dimension input). Bound the degree of S over that plane, hence the ramification and the pole-order denominators there. Then redo C7's exclusions with one independent position residue (open question 2). This avoids verdict 3's unbounded families altogether. | Half a day of mathematics, then a measurement of degrees (mod p, workstation or cluster) | **Yes, second** (or in parallel). In the repository, Opus xhigh or Astra xhigh, 4 h. It is the part of (T) that no route has touched. |
| D. h_F = 0 by renormalization | Only if (T) at all constants is wanted (for (R5) in full, not for (N)). At flat data pass to E = pi^(-r) D, or to the weighted quotient of the h_F = 0 scaling, so that a residue varies; then redo the first faces at a generic h_F = 0 profile, then on h_FF = h_FFF = h_FFFF = 0. Test: do the renormalized first faces carry an obstruction at a generic profile? | A workstation day; uncertain | Later, short and exploratory (Astra, repository); not before B and C |
| E. Locate special constants first | For the stratum h_F = h_FF = h_FFF = h_FFFF = 0 (and P0): check whether known level-5 solutions (Killing, algebraic orbits, P*-type) realize the flat data. If they do, no local argument at that node can work, and the node must be handled by the global exclusions ([c398917b], [90f798f4]). | An hour of reading and a small computation | An add-on to D, or a referee-sized check |
| F. Avoid the tree | M140's dimension-uniform forms (D'_J) with the constants as unknowns, which is P2's route. Inverting h_F (route A) shrinks those eliminations too. | Cluster scale | Not a direct successor of X83; it stays P2 |

**Recommendation.** Take A now (a decision and a graph note), then launch B (Astra, repository). Run C next to B,
or right after it. D and E are for (R5) in full and can wait. The P3 failure test should be re-applied after B, on
the h_F != 0 tree, counting the frontier before and after.

## Next steps

1. **Route A, then a lane on route B** (repository, Astra xhigh): the generic-position irregular nodes at h_F != 0,
   starting with m = p = 1 by the varying-residue device.
2. **A lane on route C** (repository, Opus or Astra xhigh): surfaces through one distinguished prime of a
   two-position projection, with a degree bound and C7-type exclusions using one independent position residue.
3. **Later, for (R5) in full:** routes D and E at h_F = 0.
4. **For the graph merge:** Relation 1-3; C7 and C8 to ACCEPTED as X78 REVIEW's addendum proposes, if not done
   already.

## Reproduction (review)

From the repository root, `env SW_CORES=0-7 SW_MEM_GB=3 swarm/sw run X83 <script> <args>`.

| Command | Output | Time | For |
|---|---|---|---|
| the six `wall.md` replay commands | `review/rerun/*.txt` (identical to the lane's) | 1-9 s each | verdict 1, reruns |
| `swarm/X83/review/own_faces_v5.py` | `review/own_faces_v5.txt`, `review/own_layers_v5.txt` | 20 s | 13 faces, second engine |
| `swarm/X83/review/own_res.py F` | `review/own_res_F.txt` | 9 s | branch F, original coordinates |
| `swarm/X83/review/own_res.py G` | `review/own_res_G.txt` | 17 s | branch G8 |
| `swarm/X83/review/own_wall.py derive`, `const` | `review/own_wall_derive.txt`, `review/own_wall_const.txt` | 3 s each | field, factorization; constant amplitude |
| `swarm/X83/review/own_exc.py` | `review/own_exc.txt` | 2 s | B = 1, 4, profile stratum |
| `swarm/X83/review/own_normal.py` | `review/own_normal.txt` | 5 s | transverse 9 x 9 determinant |
| `swarm/X83/review/own_fan.py P0`, `random 1`, `random 2` | `review/own_fan_*.txt` | 7-9 s each | verdict 2 and its scope |

Unfinished, not results: two direct Groebner checks of branch F were stopped, one after 20 min (an elimination over
Q with B a variable) and one after 8 min (std over Q(B)). The resultant check above replaced them. Peak memory of all
runs was below 0.4 GB.
