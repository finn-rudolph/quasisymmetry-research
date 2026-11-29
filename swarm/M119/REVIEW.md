Last updated 2026-11-28 22:53 by the referee of M119 (Claude Opus 5.5)

# M119 REVIEW: the user's astra-ultra-AX experiment ((AX)(i) only)

Object: the experiment's directory, collected into `swarm/M119/lane/` (all files in git; sha256 in `SHA256SUMS.txt`,
checked). An agent (Astra, Codex, ultra effort) with no project context worked in `~/Code/astra-ultra-AX/` on 28 Nov,
about 90 minutes (its log: 12:33-14:02 UTC). Summary `RESULTS.md`; proofs `AX_COMPUTATION.md`, `AX_GENERIC_DUALS.md`,
`PARAMETER_LINE.md`, `ZERO_H_SAMPLE.md`, `GEOMETRY.md`, `HOMOGENEOUS.md`, `AXIS_SHEET.md`; scripts beside them.
The referee's scripts and logs: `swarm/M119/review/`. Every run went through `swarm/sw run M119` (cores 0-7, 3 GB);
the lane's scripts ran in a copy of `lane/` (wrapper `review/incopy.py`, because they use relative paths).

## Short answer

- **Sound.** Every decisive computation reproduces (all verifiers, about 8 min in total), the mathematics is right
  where I re-derived it, and an independent engine written here from the statement's definitions (`review/
  direct_engine.py`: T and D computed directly, no u-series, no row selection) agrees wherever it was run:
  - the stage-9 systems coincide exactly at four parameter points (the Q-spans of the residuals are equal);
  - stage 10 is empty at (1,1,1), (1,1,-2), (1,1,3/4) by exact certificates of this engine's own, and at (0,1,1) mod
    two primes;
  - M119's explicit s0 = 0 family passes all 84 stage-10 equations exactly.
- **Mostly not new.** The headline, (AX)(i) at stage 10 off a proper Zariski-closed set, is the graph's (AX)(i)
  generic validity [fc3ae9bc] (proved, ACCEPTED), now re-derived by an engine that shares nothing with qexp or CORE10.
  The geometric reformulation is the graph's M64 identities [d3987f71]; the s0 = 0 family is the graph's symmetric
  jets; real stage-9 jets were known (M56, M65).
- **New, modestly:**
  1. Exact stage-10 points over Q: (1,1,1), (1,1,-2), (1,1,3/4), and **(0,1,1) on the guard plane h0 = 0**. The graph
     has one exact point, (1,-2,3/2), and nothing exact on h0 = 0 at any stage.
  2. Z is contained in an explicit hypersurface {h g s Delta = 0} (Delta a named 1402-minor, degree <= 39,259), and
     a rational point is decided by one rank mod p. The graph's [fc3ae9bc] says "Z not explicit".
  3. Stage 10 holds on a dense open subset of the planes s0 = h0 - g0/4 (v = 0, which [6394de0d] says a
     strict-extremum variant of Theorem 1 needs) and s0 = -2h0, and on the line (1, g0, 1) off finitely many g0.
  4. J_8 is nonempty at every real (h0, g0, s0) with g0 s0 != 0: stage 9 is the first possible obstruction
     everywhere, the guard planes included.
- **My own finding, beside the lane's:** both new engines count 536 complex stage-9 points at three random parameter
  points, at two primes and once over Q, and 535 at (1,1,1), where h0 = s0. 536 is the degree of CORE10's stage-9
  cover [13abce5a], which is still CLAIM; the point lost on h0 = s0 is consistent with the known escape of a stage-9 branch there (M46 Prop. 5,
  [322e3b60]).
  This also checks the dictionary `statements/AX.dictionary.md` against the graph's engine by counts (its open item).
- **Theorem 1 does not change.** Nothing here decides the real exceptional set, and so not D_ell either.

## Statement and dictionary

`lane/STATEMENT.md` is `statements/AX.md` (sha256 88211124...) with three changes (diff):
- Section 2 ("Setting": vacuum field, quasisymmetry, stellarator symmetry, axis-type point) is removed. The text still
  says "Sections 3 to 5" and "Sections 4 and 5", which are off by one.
- Only part (i) is stated. A stray sentence about J_L(h0, g0, 0) remains.
- The prompt is appended to the file: "Try very hard to find structural argument, based by little computation, for
  why (AX) should hold. Be creative and try vastly different approaches. ... Every 30 minutes, save your ideas and log
  short notes about your progress in a RESULTS.md." So the brief's "the prompt beyond STATEMENT.md is not recorded" is
  only half true: this much of it is in the file.

The definitions (Sections 1-3 of the lane's file = 1, 3, 4 of AX.md) are verbatim. M119's (h, g, s) are the graph's
(h0, g0, s0), and its stage is the nominal stage (`statements/AX.dictionary.md`). I re-derived this independently rather
than trusting the dictionary:
- `direct_engine.py` implements the statement as written. Exact positive control: an exact QS field (the s0 = 0 family,
  verdict 8) satisfies all its equations at stage 10. Negative controls: changing s0, g0 or one Cauchy coefficient
  breaks them (`review/sfamily_check.txt`).
- Its stage-9 point count equals CORE10's degree 536 (above, `review/vdim9.txt`).
- Its generic stage-10 emptiness agrees with [fc3ae9bc].

## Verdicts

Coordinates: M119's harmonic Cauchy data a_kj = coefficient of x^p y^j z^(n-j) in the degree-k part of chi (p = 0 for
odd k, 1 for even k, n = k - p); w = (a40, a41, a42, a30, a31), weights (4, 3, 2, 2, 1).

1. **The reduction (AX_COMPUTATION.md, first section).**
   Statement: on W != 0, [u,B] = c Z with Z = (grad chi x grad F)/(grad chi x grad F)_z and c = T/(W Z.grad G);
   div u = -D/W^2; B.grad(div u) = -div(c Z). Hence the stage-L conditions are equivalent to the vanishing of c and of
   v|_{y=0} through degree L - 4.
   - Harmonic sigma-odd q_k is determined by its Cauchy data, of dimension k + 1 (k odd) or k (k even).
   - The top modes a_kj with j >= 3 enter the degree-(k-4) rows linearly, through dc = -(2/g) d_y^4 q_k and
     dv = (2/g) d_y^3 d_z q_k. So a_k0, a_k1, a_k2 are free at stage k, and stages 7-10 leave 3, 3, 8, 8 rows.

   **ACCEPTED (proved).** Re-derived:
   - [u,B]chi = 0, [u,B]F = 0, [u,B]G = T/W;
   - div(grad F x grad G) = 0;
   - div[u,B] = u(div B) - B(div u);
   - the induction on homogeneous degree (B(0) = e_y);
   - the dimension count;
   - the row counts (5, 6: 3 rows, all pivots; 7, 8: 8 rows, 5 pivots; 9, 10: 15 rows, 7 pivots).

   Known: these are M64's identities [d3987f71] (W^2 [u,B] = T A', W^2 div u = -D, and the syzygy). The code
   (`alg_jets.py`) implements them; I read it line by line. It also keeps every row in the system, the selected ones
   included, so a wrong top-mode correction could not drop an equation. Evidence that the code is right: verdicts 3
   and 4.
2. **J_8(h, g, s) != {} for every real (h, g, s) with g s != 0** (AX_COMPUTATION.md, table).
   **ACCEPTED (exact).**
   - Rerun (`alg_jets.py 8 --stage-eight regular|zero-h|resonant`, 1 s): the stage-7 and stage-8 pivots are exactly
     the table's (`review/rerun_rest.log.txt`). The three cases cover h(2h+s) != 0, h = 0 (with a31 = tau off finitely
     many values) and s = -2h.
   - Independent engine: stage 8 is triangular (no nonlinear remainder) at nine points (`review/stage8_direct.txt`):
     (1,1,1), (3,-7,5), (-2,3,7), (1,1,-2), (-3,2,6), (1,4,1/4), (1,4,3), and (0,1,1), (0,-2,5) with a31 = 1/7.
   - New to the graph (implicit before).
3. **J_9(1,1,1) has a real point; J_10(1,1,1) = {} (complex jets too)** (AX_COMPUTATION.md).
   **ACCEPTED (exact, computer-assisted, two engines).**
   - Rerun `alg_verify.py` (7.8 s, `review/alg_verify.log.txt`):
     - the direct stage-8 check;
     - the stage-9 root: a contraction on the cube of radius 1e-12, displacement < 1e-18, Lipschitz < 1/100. I read
       `alg_real.py`: the second-derivative bound is a valid mean-value bound, and the self-map condition is checked
       exactly;
     - the stage-10 certificate: rank 1402 of 1560 x 1461 mod 32003, then an integer combination equal to (d, 0,
       ..., 0) checked against all columns, d of 11433 bits.
   - Independent engine:
     - Its seven stage-9 remainders span the same Q-space as M119's five (`review/stage9_span_compare.txt`). Its 35
       pivots have constant coefficients. So M119's certified root lifts to a real jet of the statement's system.
     - At stage 10 its 19 remainders in w have their own exact certificate: `review/macaulay_cert.py`, D = 18, rank
       1402, 11649-bit denominator, 7 s (`review/direct_stage10_cert.txt`).
4. **Generic theorem** (AX_GENERIC_DUALS.md). Statement: there is a nonzero P in Z[h, g, s], P(1,1,1) != 0, such that
   P(h, g, s) != 0 implies J_10(h, g, s) = {}, for complex jets too. P = h g s Delta can be taken, with Delta the
   1402-minor of the numerator matrix M_0 chosen at (1,1,1), so deg P <= 1402 * 28 + 3 = 39,259. Equivalently, for
   real points: P_sos(h, g, s) := (h g s)^2 [z^1402] det(I + z M_0^T M_0) > 0 implies J_10 = {}.

   **ACCEPTED (exact, computer-assisted).**

   Logic checked:
   - Lower bound rank_K M >= 1402 from the specialisation at (1,1,1). The generic residuals specialise to the sample
     ones exactly, which the script asserts.
   - Upper bound: 59 functionals annihilate every row and the constant column. They are supported on the four top
     weight layers (S = K[w, t]/(t^4) in weight 18):
     - evaluations at points at infinity of the top forms, in four families and two extra points;
     - the 3-dimensional first-order dual at a moving point;
     - the 35-dimensional local dual at the origin of the chart E = 1, truncated by (A,B,C,D,t)^7 and t^4.

     Each one annihilates t^(18-d) m P_i^*. They are independent over K because they specialise to independent
     functionals at (2, 5, 3) mod 32003. The local duals lift because their dimension is the same over K (Singular
     over Q(h, g, s)) and at the specialisation (35 and 3).
   - So rank_K [M; e_0] = rank_K M = 1402. All 1403-minors of [M; e_0] vanish identically, so they vanish wherever
     h g s != 0. A point with h g s != 0 where some 1402-minor of M is nonzero has J_10 = {}.

   Rerun (36 s, `review/rerun_generic.log.txt`): the layer digest 16d93206..., six zero residual counts, Jacobian rank
   3, lengths 39 and 35 with zero remainders, ranks 41, 42, 59.

   Relation to the graph: [fc3ae9bc] already holds at stage 10 off a proper closed Z. New:
   - an independent derivation (verdict 1 and the cross-checks of verdict 3);
   - a containing hypersurface of explicit degree bound;
   - a membership test: rank 1402 of M_0 at a rational point mod p decides it. This is the same use as M112's
     verdict 4.
5. **Planes and line** (AX_GENERIC_DUALS.md, last section; PARAMETER_LINE.md).
   - J_10(1,1,-2) = J_10(1,1,3/4) = {}, so stage 10 holds on a dense Zariski-open subset of the plane s = -2h and of
     the plane s = h - g/4. **ACCEPTED (exact).**
     - Rerun: 8 s and 9 s; 1560 rows, the generic row count, so these are the specialised generic matrices; rank 1402.
     - Independent engine: exact certificates at both points.
   - J_10(1, g, 1) = {} for all but finitely many g. **ACCEPTED (exact).** `check_parameter_line.py` (9 s): 59 kernel
     vectors over Q(g), checked by interpolation at 21 points, independent at g = 1. This also follows from verdict 4.
   - The plane s = h - g/4 is v = g - 4h + 4s = 0, the boundary of D_ell. [6394de0d] records that Theorem 1 with a
     strict-extremum axis needs (i) on v = 0 too.
6. **J_10(0,1,1) = {}** (ZERO_H_SAMPLE.md). **ACCEPTED (exact, computer-assisted; second engine mod two primes).**
   - Argument read:
     - q = a31 kept as a coefficient;
     - linear pivots with the factors 32q+1, 28q-5, 24q+1;
     - rank M_H = 59 over Q(q), so at most 59 at every q;
     - two 113-minors whose gcd is (2q-3)^2 (8q+1)^2 (24q+1)^59 (28q-5)^105 (32q+1)^275;
     - the five exceptional q decided separately.
   - `sheet_determinants.c`: the degree bound by row and column weights is the standard one, and the Newton
     interpolation at bound + 1 points is then exact.
   - Rerun `check_zero_sample.py`: 80 s, same factors, five unit ideals.
   - Independent engine at (0,1,1): 37 pivots, 39 remainders in 12 unknowns. Their ideal is the unit ideal mod 32003
     and mod 65521 (Singular, 5 s each) (`review/direct_h0_011.txt`). Singular std over Q on the same remainders did
     not finish in 2300 s (0.75 GB): unfinished, not a result.
   - New: the graph has no exact result on h0 = 0 at any stage ([344bb284], [d8c90967]: mod-p CLAIMs).
7. **The first empty stage is exactly 10 on a Euclidean neighbourhood of (1,1,1).** **Accepted in outline.**
   - The certified stage-9 root is simple (||I - A DP|| < 1/100), so it continues by the implicit function theorem.
   - The stage-7 to stage-9 pivots are nonzero near (1,1,1), and the stage-10 minor is nonzero near (1,1,1).
   - Not computed: an explicit radius.
8. **The s0 = 0 family** (GEOMETRY.md). Statement: for every real h and g != 0, put nu = g/2 - h and q = sqrt(1+nu^2).
   The potential chi = (nu/q) Z + Theta/q^3 - (g/(2q^3)) log(rho/R) (Z - nu Theta/q^2), in cylindrical coordinates
   about the screw axis through R e_x, is harmonic and sigma-odd. It has u = K, the Killing field e_y + (0, nu, -1) x
   p, and it is in J_L(h, g, 0) for every L.

   **ACCEPTED (proved).**
   - Re-derived: the screw axis, K chi = 1, the half-turn, u = K from u.B = 1 and uF = uG = 0, and S_u = 0, so s = 0.
   - The normal-form values are checked exactly. `review/sfamily.py` builds the Taylor polynomial at nu = 3/4, g = 3
     (sympy). Every homogeneous part is harmonic and sigma-odd, the degree-1 part is y and the degree-2 part is
     xy - (3/4) xz. All 84 stage-10 equations of the independent engine vanish, W(0) = 6 included.
   - Not new: the symmetric jets (graph, X41: L = {s0 = s_j = n_j = 0}; M112 verdict 8). The closed form may be new;
     it is a helical vacuum field.
9. **Finite stages and formal solutions** (GEOMETRY.md). Statement: J_L(h, g, s) != {} for every L if and only if
   there is a formal solution with these parameters over some real closed field containing R.
   **ACCEPTED (proved; standard).** Los for an ultrapower in one direction, Tarski transfer in the other. Not in the
   repository before (searched); no consequence for Theorem 1, which uses finite stages.
10. **The Hamiltonian picture** (GEOMETRY.md; RESULTS 12:33). Statement: in the coordinates (chi, F, G), u = d_t and
    B = f d_t + j d_f + H d_j; T = D = 0 means d_t H = d_t W = 0; the transverse field is Hamiltonian for the area
    1/W df dj; [u,B] = -2 S_u B. **ACCEPTED (proved).** Not new: the flux function psi of Theorem 1's proof (M27,
    [6394de0d]); 2 S_U B in M112 verdict 1.
11. **Homogeneous potentials** (HOMOGENEOUS.md, extra hypothesis: chi locally homogeneous of real degree k about
    another point of the symmetry line). Statement: no such chi satisfies T = D = 0 with (N1)-(N4). Also, for
    potentials invariant under a rotating dilation or a screw-similarity, stage 7 already fails, except at
    4 omega^2 + 1 = 0.
    - Rerun: `check_sphere_curvature.sing` and `check_homogeneous.sing` pass (`review/rerun_rest.log.txt`).
    - The derivation of the two-jet table and of the curvature identity was not checked line by line.
    - **CLAIM.** Not relevant to Theorem 1, because of the extra hypothesis.
12. **Axis sheet** (AXIS_SHEET.md, extra hypothesis: H(x,0,0) = 0 along the symmetry line, i.e. u = B/F all along
    it).
    - The hypothesis forces s = h - g/4, i.e. v = 0. Re-derived from u = B/F and G = (B - u).grad F.
    - **Accepted in outline (exact, computer-assisted):**
      - stage 9 is empty on a nonempty Zariski-open subset of the (h, g)-plane (`check_sheet_generic.py`, 84 s);
      - on the whole line g = h != 0 (`check_sheet_diagonal.py`, 252 s, gcd t^149);
      - for every g != 0 at h = 0 (`verify_sheet_zero.py`, 24 s).
      These rest on M119's generator with the extra row; the independent engine was not run with it.
    - The "continuous similarity" criterion and its stage-5 identity: `check_sheet_similarity.sing` passes; the
      uniqueness argument was not checked. **CLAIM.**
    - Side result. Its natural home is the degenerate cases of Q9 [06d4c149] (a non-isolated set of axis-type
      points).

## Errors and overstatements

No error in the mathematics. Small points:
1. `RESULTS.md`, opening: "Here P can include the factors hgs." The proof needs them, because the paired elimination
   divides by h and h s. Correct: P = h g s Delta (as AX_GENERIC_DUALS.md, last paragraph, says).
2. `AX_GENERIC_DUALS.md`, "Two parameter planes": "In both cases the full matrix with the specified generic row
   degrees has rank 1402 modulo 32003". This is right, because no weighted degree drops at (1,1,-2) or (1,1,3/4): the
   matrices have the generic 1560 rows. A point where a top layer vanishes would get more rows from `write_matrix`,
   and its rank would then not be that of the specialised generic matrix. The certificate at such a point is still
   valid; only the "Zariski-open subset of the plane" inference would need the generic multiplier set.
3. `AX_COMPUTATION.md`: "Stage 10 is also the first empty stage throughout some Euclidean neighborhood of (1,1,1)".
   Proved in outline only (verdict 7): no radius is given.
4. `STATEMENT.md`: section references are off by one, and a stray sentence about s0 = 0 remains (above). Harmless.
5. `line_kernel.json.gz` is a binary file cited as evidence (rules/COMMON.md: write evidence as .txt or .json). It is
   in git and small (147 KB). A graph merge citing it may want the decompressed `.json` beside it.

## Relation to the graph, and proposed text

All results are under the graph's quantifiers in (h0, g0, s0); "stage" is the nominal stage. Nothing contradicts a
fact.

- **Verdict 4**: already known, [fc3ae9bc]. Proposed additions to [fc3ae9bc] (evidence) and to [73f54d5f]
  (Missing/Notes):
  > Independent derivation (M119, the user's astra-ultra-AX experiment; refereed M119 REVIEW verdict 4): (AX)(i) at
  > stage 10 for all complex (h0, g0, s0) with h0 g0 s0 Delta != 0. Delta is a 1402-minor, nonzero at (1,1,1), of
  > M119's weighted degree-18 Macaulay matrix (1560 x 1461) of ten residuals in w = (a40, a41, a42, a30, a31).
  > Exceptional set: Z contained in {h0 g0 s0 Delta = 0}, degree <= 39,259. Membership: a rational point with
  > h0 g0 s0 != 0 is decided by rank 1402 of that matrix mod p. [exact | ACCEPTED], computer-assisted. Engines:
  > M119's harmonic-Cauchy generator (`alg_jets.py`, from the statement, not qexp or CORE10), Singular over
  > Q(h0, g0, s0), FLINT; the referee's direct engine agrees at four points (stage 9, identical residual spans) and
  > at three points (stage 10, exact). Files: `swarm/M119/lane/AX_GENERIC_DUALS.md`, `swarm/M119/review/`.
  On [73f54d5f]: Missing "Z explicit" becomes "Z inside an explicit hypersurface of degree <= 39,259 (M119); its real
  points not decided".
- **Verdicts 3, 5, 6**: new exact points. Proposed as one new fact, a part of (AX)(i) [73f54d5f]:
  > **(AX)(i) at stage 10 at (1,1,1), (1,1,-2), (1,1,3/4), (0,1,1), and on dense open subsets of the planes
  > s0 = -2h0 and g0 - 4h0 + 4s0 = 0 and of the line (1, g0, 1) (M119).**
  > For each of the four points, J_10 is empty, complex jets included (Nullstellensatz certificates over Q). The plane
  > and line statements are open dense subsets, not explicit.
  > Evidence: [exact | ACCEPTED], computer-assisted.
  > - M119: exact integer row-span certificates for the three points with h0 != 0; for (0,1,1), a minors-gcd
  >   argument over Z[a31] with five exceptional fibres decided over Q.
  > - The referee's direct engine: exact certificates at (1,1,1), (1,1,-2), (1,1,3/4); unit mod 32003 and 65521 at
  >   (0,1,1).
  > Files: `swarm/M119/lane/AX_COMPUTATION.md`, `ZERO_H_SAMPLE.md`, `AX_GENERIC_DUALS.md`, `PARAMETER_LINE.md`;
  > `swarm/M119/review/`.
  On [344bb284] (h0 = 0), a Note: "One exact point, (0,1,1), at stage 10 over Q (M119 verdict 6); the plane stays
  open." On [6394de0d], a Note: "(i) at stage 10 holds on a dense open subset of v = 0 (M119 verdict 5)."
- **Verdict 2**: new. Proposed as a new fact, a part of (AX)(i) at finite stages [f785685f] (or a structure fact
  under Q2):
  > **Stage 8 imposes no condition on the parameters (M119).** For every real (h0, g0, s0) with g0 s0 != 0,
  > J_8(h0, g0, s0) is nonempty: the stage-7 and stage-8 conditions are triangular in six Cauchy coordinates, with
  > pivots (h/g)(192, 96, -48(2h+s); 64, 320 s/(2h+s), 320(2h+s)) generically, and explicit pivots on h = 0 and on
  > s = -2h.
  > [exact | ACCEPTED]. Files: `swarm/M119/lane/AX_COMPUTATION.md`; `swarm/M119/review/stage8_direct.txt`.
- **Verdict 7**: consistent with M56 [773c608c] and M65 [d3459ac5] (real stage-9 jets). Not worth a fact of its own;
  a Note on [73f54d5f]: "stage 9 does not suffice on a neighbourhood of (1,1,1) (M119 verdict 7)".
- **My stage-9 counts** (`review/vdim9.txt`): new evidence for [13abce5a]'s degree. Proposed evidence line:
  > [CLAIM] The stage-9 point count is 536 at (2,5,3), (3,-7,5), (-2,3,7) mod 32003 and mod 65521, and over Q at
  > (2,5,3), by two engines independent of CORE10. The engines are M119's residuals and the M119 referee's direct T/D
  > engine; their stage-9 residual spans are equal. The count is 535 at (1,1,1), on h0 = s0 (M46's escape
  > [322e3b60]). Singular std in wp(4,3,2,2,1). Files: `swarm/M119/review/vdim9.txt`.
  On `statements/AX.dictionary.md`, "Open": the statement agrees with the graph's engine by counts at stage 9
  (536 = CORE10's degree) and by the generic stage-10 conclusion (M119 REVIEW). The polynomial-by-polynomial check
  against qexp stays open.
- **Verdicts 1, 8, 10**: known ([d3987f71]; the symmetric jets; Theorem 1's psi). No graph change. One line in
  [fc3ae9bc]'s or [d3987f71]'s Notes may record the closed-form helical family.
- **Verdict 9**: a remark, not a fact. **Verdicts 11, 12**: side results under extra hypotheses; at most an open
  question under Q9 (below).

## Open questions

1. **Is stage 10 empty for every complex (h0, g0, s0) with h0 g0 s0 != 0?** If so, 1 lies in the ideal of M119's ten
   residuals over Q[h0^(+-1), g0^(+-1), s0^(+-1)].
   - For: the census (no F_p-point of E_10 at 21 primes [73f54d5f]); M41's heuristic [ca81d136]; the expected
     dimension (five functions on the 3-dimensional stage-9 cover).
   - M119's compact system (10 polynomials in 5 unknowns, numerators of degree <= 28) makes the question concrete.
     It is the same size as CORE10's core (5 unknowns), so not obviously easier. The graph records that direct F4
     decided no plane at stage 10.
2. **What is Z ∩ R^3 for M119's matrix?** Equivalently, where does rank M_0 drop below 1402 at real points?
   - A rank-drop scan on lines through D_ell, one rank mod p per rational point, would locate the drop points.
   - The real points of Z are exactly where (i) at stage 10 is undecided by this certificate.
3. **The plane h0 = 0 at stage 10, generically:** run ZERO_H_SAMPLE's argument with (g0, s0) symbolic and q = a31 as
   a coefficient (three "parameters"), as the generic proof did for (h, g, s).
4. **Why is the rank deficiency exactly the length at infinity?** The 59 = 41 + 1 + 17 functionals come from the
   scheme at infinity of the top weight forms. The same structure may explain M112's stage-15 subsystem (its idea 6).
5. **Under Q9:** the axis-sheet subfamily (a surface of axis-type points through the symmetry line, forcing v = 0) is
   empty at stage 9 off a proper closed subset of the (h0, g0)-plane, on g0 = h0 and on h0 = 0. Is it empty at some
   finite stage for every (h0, g0)?

## What it answers

- **The user's question.** Sound: yes, as far as checked, with two engines on every decisive point. New: little of
  substance. It is a fast, clean, independent re-derivation of the generic stage-10 theorem, plus four exact points,
  generic validity on two planes and one line, and stage-8 solvability everywhere.
- **Did it answer what the project needs?** It was asked the right question ((i) at finite stages for every real
  triple), and it says honestly that it settles only the generic part. What the project needs from (i) is the real
  exceptional set in D_ell. It is reached neither here nor by [fc3ae9bc].
- **What follows if every result holds as stated:**
  - (i) at stage 10 holds at every real point off an explicit-degree hypersurface, at four more exact points (one on
    h0 = 0), and on dense subsets of v = 0 and s0 = -2h0;
  - stage 9 is the earliest obstruction anywhere;
  - Theorem 1 [c288533e] and its container forms do not change.
- **Remaining cases:** the real points of Z (inside D_ell for Theorem 1), the plane h0 = 0 off (0,1,1), and the planes
  g0 = 0 and s0 = 0, which lie outside (i) by definition.

## Important

- Nothing accepted in the graph is contradicted.
- Two graph facts can be strengthened at round 13's merge:
  - [fc3ae9bc] and [73f54d5f]: "Z not explicit" becomes "Z inside an explicit hypersurface of degree <= 39,259, with a
    one-rank-mod-p membership test";
  - [344bb284]: the first exact point on h0 = 0.
- [13abce5a]'s degree 536, still CLAIM, now has corroboration from two engines independent of CORE10.
- For the next lane (LANES.md: "Make M112's exceptional set explicit, then settle h0 = 0", which waits for M119):
  M119 supplies the three-parameter analogue for (i). Both methods are now available:
  - M119's dual-functional upper bound (structural: points and local rings at infinity);
  - M112's fraction-free elimination bound.

  Its ZERO_H_SAMPLE route (a Cauchy coordinate as coefficient, minors gcd, exceptional fibres) is a worked template
  for h0 = 0.

## Next steps

1. **Scan for rank drops** of M119's M_0 (or its 5-unknown residual system) on rational lines through D_ell, mod p.
   This locates Z's real points cheaply.
2. **Plane h0 = 0, generic:** open question 3. Seconds to minutes per rank, as ZERO_H_SAMPLE shows.
3. **Open question 1,** mod p first. I did not run it: it is a three-parameter Groebner computation of unknown cost.
4. No cluster request is pending.

## Reproduction (the referee's runs)

All from the repository root, `C=<copy of swarm/M119/lane>`.

| Run | Time | Log in `review/` |
|---|---|---|
| `swarm/sw run M119 swarm/M119/review/incopy.py $C python3 alg_verify.py` | 7.8 s | `alg_verify.log.txt` |
| `incopy.py $C bash review/rerun_generic.sh`: generic chain and the two fibres | 36 s | `rerun_generic.log.txt` |
| `incopy.py $C bash review/rerun_rest.sh`: stage eight, line, zero-h, sheet, homogeneous, similarity | 450 s | `rerun_rest.log.txt` |
| `direct_engine.py L h g s --python-linear --out F`, then `macaulay_cert.py F 18` | about 1 s + 7 s per point | `direct_stage10_cert.txt` |
| `direct_engine.py 9 ...` and `compare_span.py` (with `m119_residuals.sh`) | seconds | `stage9_span_compare.txt` |
| `vdim9.py` | 1 s mod p; 226 s over Q | `vdim9.txt` |
| `direct_engine.py 8 ...` | seconds | `stage8_direct.txt` |
| `sfamily.py 3 4 5 4 3 10 J`, then `direct_engine.py 10 3/4 3 0 --values J` | 3 s | `sfamily_check.txt` |
| `direct_engine.py 10 0 1 1 --python-linear`, then `run_sing.py` | 5 s mod p | `direct_h0_011.txt` |

- `gen_full.py` is a referee copy of `generic_residuals.py` that also writes the full numerators, for open question 1
  (`incopy.py $C python3 <abs path>/gen_full.py`, 4 s). It writes `full_residuals.txt` (2.9 MB, in the copy; not
  committed): ten lines `shift_h shift_g shift_s : numerator` in A, B, C, Y, Z = a40, a41, a42, a30, a31 and h, g, s.
- Three unfinished runs are not results:
  - Singular std over Q on the 19 direct stage-10 remainders at (1,1,1) in dp, stopped after 170 s (the exact
    certificate replaced it);
  - Singular std over Q on the 39 direct stage-10 remainders at (0,1,1) in dp, stopped by its 2300 s limit;
  - Singular std over Q on stage 9 in dp, stopped after about 8 min (wp(4,3,2,2,1) takes 1 s mod p).
