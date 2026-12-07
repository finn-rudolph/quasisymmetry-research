Last updated 2026-12-07 15:50 by the record drafter of round 17 (Claude Opus 5.5), with the corrections of
`RESULTS_REVIEW.md`

# Round 17: what we understand now

Round 17 runs from the last merge c468a64 (5 Dec 21:59) to 3068177 (7 Dec 14:24). Its aim (`rounds/R17/aim.md`):
make the proof of (N) [2f15dd88] understandable, simpler and ready to formalize. The lanes are in
`rounds/R17/LANES.md`; S2's proof map and its follow-ups in `rounds/R17/N_proof_map/` (`proof_map.pdf`,
`FOLLOWUPS.md`). M141's late referee (addendum of 5 Dec 23:40) also counts. Grades come from the reviews. Shorthand:
"X89 v1" is verdict 1 of `swarm/X89/REVIEW.md`; "add." an addendum. Fact ids are those after this round's graph
merge, with the corrections of `RESULTS_REVIEW.md` Sec. 2.

**In one paragraph.** (T) [a6f912ca] now holds at every complex profile, h_F = 0 included: the threefold half by one
uniform argument with no exceptional set (X89, N = 0 [866bc8b6]), the last open surface nodes at h_F = 0 by M154. The
top layer of (N) became a 7-page text (M147), then a 10-page text for C^6 pairs without analyticity (M156). It gives
more than (N): a closed QS vacuum axis with W != 0 at one point is a circle with h_F > 0 and u a rotation (M144 v3,
M147 v7 [f27f23fa], with (D) [568b700f] for h_F = 0). The level-5 rows, which S2 called the weakest footing, have two
symbolic derivations (M145). The algebraic core got a place lemma [b3997828], two certificate formats with checkers
(M152/1 ACCEPTED [eb941ee0], M155/1 in outline [b5a0c4ca]) and 23 certificates (M152, M155). What
did not happen: one argument for invariant curves and surfaces (S2-1; M146, M154), and a periodic-orbit proof of (N)
(M149).

## 1. What changed in the picture

### 1.1 (T) at every complex profile (X89, M154, M146, M148)

- **Threefolds: N = 0, uniformly** (X89 v1-v5, ACCEPTED, exact; v6, ACCEPTED, composition). At every complex
  profile, h_F = 0 and omega_F = 4 included, the generic affine velocity fibre is empty. Method: degenerate the
  positions radially, (t, c, d) = (1, C, D)/z, lift five boundary syzygies into I : h, and analyse a finite family
  over a complete local base at its three limit points (two conic branch points, one collision point). With
  dominance [5d4db2d5] this replaces the prime tree (X78 v4, [28d6e278], [669e3fa2], [5e09f856], [935284c5]) and both
  degree bounds (X89 REVIEW, "How far the aim is reached"). S2 counted that tree at about 1570 lines, 43 % of the
  hand text; X89's `proof.md` has about 180. It is uniform but only partly readable: two universal steps are symbolic
  certificates (same section). R16's unexplained "excess length at embedded points of the conics" (R16 RESULTS
  Sec. 3 item 6) is now located: I : h has length 14 at each conic branch point p_u, p_v (2 more at q iff g = k = 0),
  none of it affine (X89 v3, v5); the five lifted syzygies remove the conics themselves from the closed fibre.
- **Dominance, a second proof** (M148 v1, ACCEPTED for delta != 0, every other constant). Five boundary types, closed
  by three exact identities and a field-only end at a new position boundary t = infinity (Lemma 6). Not a "one
  boundary direction, no cases" proof (M148 REVIEW, What it answers).
- **Surfaces at h_F = 0** (M154 v1-v3, ACCEPTED). The sub-wall node 0 < w < 1 falls to one 3x3 determinant at the
  first transverse order (`swarm/M154/subwall.md`), at every h_F [e7997b82]; the wall w = 1 at h_F = 0 to the brief
  writer's first test [8deda986]. With X89 v6 and [90f798f4] for constant t, **(T) at h_F = 0 [30ee138c] is proved**,
  hence (T) at every complex profile. M146 Theorem 1 [6f1ca3a6] (v1, ACCEPTED, all fourteen constants) excludes
  surfaces over a position curve with the field, R0's eta^2-coefficient and the velocity boundary: a second proof of
  that part of [0e11e0c0].
- **h_F != 0 is no longer used.** After M154, h_F != 0 entered only curve type (i) and X83's wall, and both have
  ACCEPTED h_F = 0 replacements; delta != 0 is used everywhere outside the framework (M154 v5). R16 credited dropping
  h_F = 0 for making (T) feasible ("prove less", R16 RESULTS Sec. 1.1). The dropped case fell within 14 hours of
  X89's launch (6 Dec 21:21 to M154's review, 7 Dec 10:48).
- **What did not unify.** S2-1 asked for one valuation argument for dim S in {1, 2}. M146 (fresh) did not find it and
  started at the wrong end: its inflection stratum (t = infinity) is "nearly a regular point" in the section K = 1;
  its referee: build the argument at t = 0 (M146 REVIEW, What it answers). M154 (development) produced one case table
  over t = 0 with shared faces, "a reorganization, not one argument" (M154 REVIEW, What it answers), for a stated
  reason: the residue is rigid at a transversal place and free at a tangent prime (M154 v4, accepted in outline). The
  surface half shrinks (about 30 -> 19 pages, CLAIM, M154 v7); the curve half does not.

### 1.2 The top layer: short, without analyticity, and a classification of closed axes (M147, M156, M144, M143)

- **The composition as a text** (M147 v1-v7, ACCEPTED; `swarm/M147/composition.tex`). Three simplifications of
  M142: W u = grad F x grad G holds on the whole neighbourhood, so W is constant on Gamma without definiteness; flow
  boxes replace the global chart; D and the eight rows are Laurent in t, c, d (two engines), so the orbit closure needs
  no slope guard and no profile recovery [d25aee00]. The endgame is the pointwise Riccati identity
  h_F = x' + |a|^2 - 2 omega tau/kappa^2 of (L2) with V = tau T + kappa m. Direct inputs of (N): [a282cf5c],
  [c398917b] at h_F != 0, [8af2d63b], [64f35a61], [c0286807] (M147 REVIEW, Important). Definiteness enters only for
  W != 0 and the sign of h_F (M144 REVIEW, Tools); closedness twice (M147 Errors 6).
- **Without analyticity** (M156 v1-v9, ACCEPTED). (N) for B in C^6, u in C^1, elliptic at one point; C^2 (even
  C^1) by Weyl's lemma. A prime ideal of a maximal subarc replaces the identity theorem, ODE uniqueness at a zero of D
  replaces analytic continuation; k = 6 is counted by two engines; (C1)-(C3), (C5), (C6) hold in C^6 form. This
  answers M153's open question 1.
- **Closed axes with W != 0 are Killing circles.** A real C^2 pair along a closed curve with W != 0 at one point and
  h_F != 0 is a circle with constant data, h_F = 4|Q~|^2 > 0, u a rotation (M144 v3, M147 v7, ACCEPTED; [f27f23fa]);
  on arcs, u is a screw motion (M144 v3). "(T) at h_F = 0 => (D)" is ACCEPTED as an implication (M147 v8), so with
  M154, (D) [568b700f] holds: no closed axis with W != 0 and h_F = 0. M154 REVIEW cites only M144 v5 and grades (D) in
  outline; the orchestrator's correction in M154's LANES row sets it ACCEPTED through M147 v8. M147 v8 is the
  node-by-node trace M154's open question 1 asks for, and M156 v11 confirms the grade for C^2 pairs; for C^6 pairs (D)
  is in outline (M156 v11). **What is left of closed axes in vacuum is W = 0 on Gamma** [b43e3abd] (M147 open question
  2, M144 open question 3).
- **Question A on flat tubes: yes** ([d1f7594a]; M143 v1-v3, ACCEPTED, exact through (T) at h_F != 0). Every flat QS
  vacuum tube is Killing and has nontrivial holonomy; every real-analytic QS vacuum germ along an axis arc with
  W h_F != 0 is Killing [59382f99]. My reading, unrefereed: M143's Links 0-1 and 3-4 use no condition on h_F; Link 2
  needs the real h_F = 0 part of (R5), which M144 v5 gives only in outline (M147 v8 states only (D)). So with (T) at
  h_F = 0 proved, M143's open question 1 (germs with h_F = 0) is settled at most in outline; no review grades it.
- **[9ff16166]'s "equivalently" was not a theorem** (M144 v7). Its field form is (N); it is split into (F) [f27f23fa]
  proved, (L) [e1b4e0f8] open, (D) [568b700f].

### 1.3 The trust base and the machine layer (M145, M149, M151, M152, M155, M157, M153)

- **The rows.** A referee's real-coordinate engine reproduces C3 and all twelve rows of `res_L45.json` exactly;
  [c0286807] can be ACCEPTED (exact) (M145 v2). `swarm/M145/hierarchy.md` derives levels 2-5 from the PDE (v1). The
  four genuine rows H03, W12, W21, H22 are equivalent to the eight on any irreducible D-invariant S of X88's chart
  (v4, v8; [9229f3d5]); M149 Theorem 1 re-derived the identities independently in the chart (M149 v1).
- **The literature** (M151 REVIEW). No published statement implies (N) (group 0). Levels 2-3 are first- and
  second-order QS in vacuum Boozer coordinates up to the flux label, and C3 = (3/2) kappa^2 Q2 identically (A:
  ACCEPTED (exact), with the level-2 relabeling step in outline, so accepted in outline in the graph [4c382de0]; C:
  ACCEPTED (exact)). No general criterion applies at every value of the constants; missing are an explicit
  exceptional set, codimension above one, nonresonant exponents (What it answers; groups 1-3 accepted in outline).
  Two typos in JSL20b (ACCEPTED; [fb08a2be]).
- **Certificates.** M152's place lemma (clauses E, S, G, C, R, F; v3; [b3997828]) and its checker (second add.,
  ACCEPTED [eb941ee0]: a PASS proves the conclusion at every place of the given chart form, under the assumptions
  printed on the PASS line (the new code checked by behaviour, not line by line); normal form and case split stay
  hand steps); 11 certificates, among them pole type (ii) at all constants with delta != 0 (v1). M155: clauses T
  (twisted jets) and P (first exponent outside a semigroup), and 12 certificates for X75's alternative 1 at h_F != 0
  and alternative 3 at type (iii) (M155 v1, v2, v4, v5, ACCEPTED); the full row set is stronger than X75's exponent
  tables (v6). Checker M155/1 [b5a0c4ca] is accepted in outline, with two fail-open rules no certificate uses (v3).
  The pole table [58f63063] stays a hand input.
- **Formalization** (M153 REVIEW). Scoping only, no proof assistant: about 70k-167k Lean lines restated, heuristic
  (v2); first milestone (N) from (C1)-(C6) as axioms. One measured finding: on M152's hardest closing the Sylvester
  degree and order are not attained, so no support-only bound can guard a modular closing (v4, ACCEPTED). The
  constant-centre input C8 is not needed for (N) (v1, accepted in outline).
- **S2's five soft spots** (`proof_map.pdf` Sec. 0) after the round: (1) the rows: closed (M145); (2) sample and
  mod-p second engines: gone with the threefold tree (X89) and for alternatives 1-3 (M152, M155), still in the census
  of [0e11e0c0] and in X75's `alt1_jets` complement inside [0d12eb98]; (3) no stored cofactors: M152's format stores
  small exact closings instead (M152 Tools); (4) inputs graded only in reviews: the one-slope theorem is now its own
  fact [5dc10038] (M147 REVIEW, Relation item E); (5) bookkeeping: [a5f03b8f]'s note and [28d6e278]'s files fixed by
  the record's referee; "twelve constants" noted on [c398917b], [4033d044] (frozen statements); X84's K_0 = 0 files
  and lane headers unchanged.

### 1.4 Wrong or overstated

- M155 REVIEW's S = 4 branch ("[58f63063]'s type-(iii) derivation omits the branch S = 4": Important 2, the Summary's
  attribution, open question 1, the proposed note) is withdrawn: the factor S - 4 is X88's pivot c0 d0 inside the
  solved residual D_e, not in W11, and small quadrupoles at m <= 1/2 are covered (M157 v1-v4, ACCEPTED). Commit
  3ae86eb's message ("[58f63063] misses S = 4") is superseded.
- M152's "X75's cubic is not found in the canonical chart" and "rows outside the eight canonical files": rejected;
  chart-form rows hide the cubic at a D-regular place, true-jet rows show it (M152 v5, v6).
- M153's brief notes (l. 41-42: "The same argument with an a priori degree bound needs only R_i mod p") are wrong for
  M152's hardest closing (M153 v4, Important).
- M149's brief writer: "(P) has no perturbative content" fails at special helices (M149 REVIEW, What it answers).
- Graph texts: [0e11e0c0]'s note credits the one-slope theorem for excluding x = k +- i beta t; the transverse layer
  does it (M153 REVIEW, Relation to the graph 1). X80 REVIEW and [79ea58dd] cite M126 Thm 4 for Thm 3 (M143 Errors 5).
  [c398917b] and [4033d044] still say "twelve constants" (M147 REVIEW, Notes).

### 1.5 Off the aim

- **M149** (S2-9): (P) not proved. ACCEPTED: local rigidity of bounded solutions near helices with q != 0 that pass a
  test at the centre eigenvalues (no i nu eigenvector in ker dR_{0,1,2,5}, Prop. 8, v5; a second-order version, Prop.
  10, v8; [ad3f9f88]); the first test fails on curves of helices (v7, numerical at three points). At six real
  quadrupole-free helices with h_F < 0 the linearised level-5 system has a periodic mode (Prop. 9, v6: exact for the
  rows of (S'), numerical to 1e-47 for R3, R4, R6, R7; [bf6c8cd9]); the second order is inconsistent there (v9, 40
  digits). The referee recommends no lane on (P) without a global mechanism; the user keeps one,
  M149-b, for R18 (LANES, Next lanes).
- **M141's late referee** (add. 5 Dec 23:40, CLAIM): the 944 C17b leftovers (the survivors besides X31's and the
  helical family's) lie on two non-real 2-dimensional families on 4 nu^2 k0^2 = -1 [700884f7]; nothing real is new at
  p = 17 and 19 (CLAIM per prime). Parallelism of X^[p] to X does not classify; the p-adic lift does.

## 2. What the theorems still need

| Statement | State after R17 | Open input | Where it lives |
|---|---|---|---|
| (N) [2f15dd88], (N_sigma) [7f470209], [c288533e] | proved; a 7-page text, a C^6 text without analyticity | none mathematical. For readability: the dim <= 2 half (about 1450 lines, S2) | M147, M156 `composition.tex`; S2-1: M146 REVIEW open question 1, Next steps 2; M154 `result.md` Sec. 2; R18's aim |
| (T) [a6f912ca], [30ee138c], [866bc8b6] | proved at every complex profile | readable versions of X89's two certificates; (T) with four rows [6bf976cc] | X89 open questions 1-3 (X89-a); M145 open question 1 (M145-a) |
| complex (R5) [4033d044] | (T) covers K Kb Q Qb != 0 | the stratum K Kb Q Qb = 0; W = 0 | M154 open question 2 |
| Closed vacuum axes beyond (N) | W != 0 at a point: a Killing circle with h_F > 0 (with (D)) | W = 0 on Gamma [b43e3abd] (equivalently at one point, M147 v1); cf. [7e947c5b] | M147 open question 2; M144 open question 3; LANES "Open items carried over" (a tracked fact, the user) |
| Machine layer of (N) | 23 certificates; place lemma [b3997828]; checker M152/1 ACCEPTED [eb941ee0] | M155/1's holes X1, X2 [b5a0c4ca]; rows 3-8 of M155's list ([a5f03b8f], [1acb4528]/[0d12eb98], [90f798f4], [866bc8b6], the arclength lemma); the pole table [58f63063]; the census of [0e11e0c0] | M155 REVIEW Next steps; M157 REVIEW (raw rows; `review/fj.py`); M155-a, M155-c |
| Formalization | scoped; milestone M1 fixed (M156) | Lean pilots (parked: no Lean this round, the user); a jet-level interface | M153 `scoping.tex` Sec. 3.3 (M153-b); M156 open question 1 |
| Levels vs literature | levels 2-3 = QS1/QS2 | level 4 = QS through r^3? [1728231a] | M151 open question 1 (M151-a) |
| A [d1f7594a] (vacuum area condition) | proved on flat tubes (M143) | none (M143 v5: nothing inside A stays open); outside A: germs with h_F = 0 (Sec. 1.2; [30ee138c]'s and [59382f99]'s notes) | M143 open question 1 |
| A_p [190c9e49], [5c4e1065], Q4 [4b61b244], Q6 [f67de93b], (AX)(i) [f785685f] | unchanged (pressure parked by the user) | as in R16 RESULTS Sec. 2; on flat tubes the pressure analogue needs (R6_p) [c94dfb8a], (T_p) [0b7ac780] | LANES "Open items carried over" (parked); M143 REVIEW Next steps 2; M141 late addendum, open questions ([3fc450df], [700884f7]) |

## 3. Observations across lanes

1. **X89's radial family looks like M146's all-large boundary.** X89 scales t, c, d, a, u, v by 1/z and eta by 1/z^2
   (`swarm/X89/proof.md` Sec. 1); M146's Lemma 4.1 grades t, c, d, a, u, v by 1 and eta by 2. Both find the top system
   free of the profiles (X89: "the profile-independent state limit"; M146: constant-free except T = delta t). X89 used
   it for the generic fibre of a dominant S and succeeded uniformly; M146's Prop. D [090c104e] (that boundary is
   empty off Tcd = 0, for every valuation of type (H)) is CLAIM, mod two primes (M146 v6). My reading, unrefereed: the
   two may be one lead, and X89's exact closed fibre (two directions, all 24 rows) may give Prop. D at generic
   directions. The curve and surface exclusions of the existing proof work at t = 0 instead (M146 REVIEW, What it
   answers).
2. **The thirteen constants collapse at the boundaries, and omega_F = 4 recurs.** X89's universal steps see the
   profiles only through g = omega_F - 4 and k = 2 l_FG + omega_F omega_G (X89 v3, v4; open questions 1-2 ask why).
   omega_F - 4 is the numerator of X88's G = (omega_F - 4)/(16 tcd), the coefficient of M148's isolated directions
   (Y = (omega_F - 4)/(12 tcd), kappa = (omega_F - 4)/12) and the kappa = (omega_F - 4)/(24 d0) of M146 Theorem 1
   [6f1ca3a6]; in R16 the only survivor of one threefold case sat at omega_F = 4 (R16 RESULTS Sec. 1.1). No lane
   explains it. By M151's Result A [4c382de0], omega_F = 3 + (B20 + 3 B2c)/etabar^2, so omega_F = 4 means
   B20 + 3 B2c = etabar^2 (Boozer's etabar, not the chart's eta).
3. **Two false alarms in one day, one cause.** M152's missing cubic (chart-form rows, a residual with a pole) and
   M155 REVIEW's S = 4 branch (a solved residual carrying X88's pivot cd) both came from evaluating solved rows at a
   place where a pivot vanishes or a residual is polar (M152 v5, M157 v2). M157 names the misreading: "reading the
   solved residual D_e as if it were the row W_11"; the alarm stood for 53 minutes (3ae86eb 13:31 to 3068177 14:24).
   Both referees conclude: take leading equations from raw, division-free rows or true jets (M157 Important 2; M152
   Tools). M152's open question 3 asks where else this hides information (X78 5(b), C8, [1acb4528]).
4. **Few rows do the work.** M146 Theorem 1 and Lemma A [5ffc5ac5] use only the field, R0's eta^2-coefficient and the
   velocity boundary; M148 uses R0, R1, R3, R5 directly and no row in its last step; X89's collision point uses rows
   from 6H03, W12, W21 only; M145 reduces the eight rows to four. How few rows (T) needs is asked in three places:
   M148 open question 1 (the field and (K3) alone, the level-5 rows only through their velocity-leading parts), X89
   open question 3 and M145 open question 1 (the four genuine rows instead of the eight; [6bf976cc]).
5. **Results of the same round were missed** (cf. R16 observation 4). M149's brief gave (K5) without X73's
   compatibility lemma and did not mention M145, ACCEPTED two minutes before the brief's commit (7e21abb 22:42,
   0d47809 22:45), and the lane spent about an hour re-deriving it (M149 REVIEW, What it answers); M154 REVIEW graded
   (D) from M144 v5 after M147 v8 had ACCEPTED it (orchestrator's correction). Independent lanes left cited evidence
   out of git as `*.out`/`*.log` (M146, M148, M149 REVIEWs; M148 proposes a line in the independent-lane template);
   M147's PDF is gitignored (M147 Errors 4).

## 4. Also in this round

- **Agents.** S2 (strategy, Opus): proof map, no gap, nine ranked follow-ups, all done or dropped by 7 Dec 07:35
  (`FOLLOWUPS.md`). Checking agents Q1, Q2 became M143, M144. In the repository: X89 (Astra), M145, M147, M151-M153,
  M155, M156 (Opus), M154 (Fable). Independent (Fable): M146, M148, M149; M150 was stopped by the user at 22:52
  (literature lanes run in the repository) and replaced by M151. M157: no brief; its brief writer's first test was
  refereed instead.
- **Process and rules.** COMMON.md dropped the finite-stage big open questions (435c2f5); `rounds/R<n>/aim.md` is
  required to open a round (6150721); independent lanes never get the round's aim (835d81d). No Lean this round, and
  new lanes beyond S2's follow-ups needed the user's go (the user, 6-7 Dec).
- **Carried into R18** (aim: a more conceptual proof of (N), less casework): `rounds/R17/LANES.md`, Next lanes
  (X89-a, M148-a, M151-a, M149-a, M149-b, M155-a, M155-c, M153-b, T-a, M145-a), and its "Open items carried over"
  for the merge.
