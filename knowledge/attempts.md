Last updated 2026-11-27 18:55 by the batched short referee of R12 (Claude Opus 5.5): M93, M107, M108, X43 check lines

# Knowledge base: ledger of attempts per open statement

What was tried for each open statement: formulation or approach, where it stopped (wall, measurement), its scope, and
where to read more. What is proved, with its grade, lives in the fact graph (`knowledge/graph/`; facts are named
here as [[id|title]], `swarm/sw facts show <id>`), lessons in the topic files (K<n>), ideas not yet tried in the
round's `IDEAS.md`. Read the statement's section before writing or checking a brief.
Job names (AXP2, CEN3, IIA10, ...) are cluster requests; their rows are in `rounds/R<n>/JOBS.md` (R1-R7 together;
lanes that submit their own jobs: `swarm/<ID>/cluster/JOBS.md`); job state lives only there. "mod p" = two primes
unless said; "unrefereed" or "job log(s)" = job-log reading only, no cluster-result check.
Referee reports of rounds 3-7: `swarm/ORCH/referee_round3.md` ("referee_round3").

Format: `- <who> (<round>): <approach>. Stopped: <wall or outcome>. Scope: <what it covers>. <pointer>`.
Append a line per new attempt; rewrite a line when its outcome changes.

## (AX)(i) for all (h0, g0, s0), stage 10: the bottleneck of Theorem 1

Statement: no invariant stage-10 jet with s0 != 0 ([[73f54d5f|(AX)(i)]], [[8fed9423|Q2. Proof of (AX)]]). Proved: one
point p0 = (1, -2, 3/2) over Q (M43) and generic validity (outside a non-explicit proper closed Z; M42-M50). Mod p:
stage 11 holds on all of g0 s0 != 0 at 65521 and 65519 ([[0ff527cf|(AX)(i) at stage 11 on h0 g0 s0 != 0 (M88)]],
[[d8c90967|(AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed)]], CLAIM). Open: anything over Q beyond p0
(the one-prime lift: X45, X48, X51 below). Theorem 1 needs (i) only at some finite stage at each parameter point
([[f785685f|(AX)(i) at finite stages]], [[c288533e|Theorem 1]]; X40 REVIEW verdict 13): stage-11 and stage-12 results
count, and stages combine across regions. It needs (i) only on D_ell = {g0 s0 != 0, g0 (g0 - 4h0 + 4s0) > 0}
([[6394de0d|Scope of (AX) in Theorem 1: the elliptic region D_ell (M65)]]): not on the hyperbolic region nor on the
plane v = 0, which holds p0. Every failure lies over the container pi(E_T(R)) ([[dd5bb762|Support of (AX)(i) at stage 10
is E_T (M40 Theorem 2)]]), so Theorem 1 holds with (i) replaced by that explicit set ([[30948700|Theorem 1, container
form: (AX)(i) replaced by pi(E_T(R))]]).

- M25, M27 (rounds 4-5): (i) on 34 slices (30 + 4; CLAIM mod p). referee_round3 M27.
- M25 AX, M27 AXP1, AXm2h (submitted rounds 4-5, ran in round 7): unsplit symbolic Gröbner runs (M25's line variables;
  M27's fraction-free form; AXm2h on s0 = -2 h0). Stopped: no answer in 22-24 h at up to 380 GB (M25 AX at F4 degree
  21, matrices 1.07e6 x 3.66e6, about 2 h per step). Each at one prime (M25 AX 65521, AXP1 32009; AXm2h both); the
  48 h reruns were cancelled 18 Nov at the user's decision. Scope: whole statement (AXm2h: the line s0 = -2h0, not a
  guard of CORE10). K18; R8 JOBS (OUT 18 Nov; NOTE 18 Nov 21:05).
- M31 (round 7): rational slices; stage-9 cover; homotopy continuation; properness and mixed volume. Stopped: stage 10
  `[1]` at 150 random slices, stage 9 finite of degree 536 with drops on four planes (both CLAIM); HC found 396 of
  535 points; weighted forms degenerate, mixed volume 628 > 536. Scope: slices. `swarm/M31/result.md`;
  referee_round3 M31.
- M32 (round 7): mechanism (TR_9) (transversal rigidity at invariant stage-9 jets => (i)). Stopped: implication
  ACCEPTED; (TR_9) on 10 slices CLAIM. Scope: slices. referee_round3 M32; continued by M40.
- M40 (round 8): re-centring, (R) => (i) and the nr2-half of (ii-a) (K28). Stopped: (R) holds on 20 slices, but (R_A)
  fails at (1, 3, 39) mod 53 and, over R, on a real curve through a certified jet in D_ell (M65), where stage 10
  holds: not an all-parameter route. `swarm/M40/REVIEW.md`.
- M41 (round 8): F_p census of F_p^3 at the 11 primes 31-73 with positive controls (K54). Stopped: no hit (CLAIM);
  evidence only; on h0 = 0 stage 9 fails on what looks like a curve. `swarm/M41/REVIEW.md`.
- M42 (round 8): generic validity by properness at a slice; weights {1..5}^5, toric (BKK), syzygy rounds. Stopped:
  B-faces vanish on two 2-dim cones for every p; one orbit O* at infinity left; "escape to O*" was a static root
  (K47). Superseded by M46. K41 (removed; `review_log.md`); `swarm/M42/REVIEW.md`.
- M43, M46, M49, M50 (round 8): exact slice at p0 (Prop. 1), reduction to stage 9 (Lemma 2), everything at infinity
  over p0 except O* cleared without weights (M46 Lemma E, Theorem 1), O* by a local length and a rational dual-basis
  certificate (M49 OCERT), second engine for the pivot structure (M50). Outcome: generic validity PROVED
  (computer-assisted, relative to qexp and CORE10; CORE10 = the second engine's core exactly since M62). Does not give
  Z. K53, K56, K57, K58; `swarm/M46/`, `swarm/M49/`, `swarm/M50/REVIEW.md`.
- M51 (round 8): direct F4 on CORE10, charts Q = 0 / Q != 0, equation subsets, partial eliminations, sign charts; the
  referee's Newton-polytope rescaling. Stopped: gate failed: plane h0 = 3 at an F4 degree-14 wall in 3 GB; the line
  (1, -2, t) decided at two primes (CLAIM); exact identities core[14] = (2h0 - g0) core[2] etc. K63; `swarm/M51/`.
- M56 (round 8): real-jet sign route (det S on real invariant stage-9 jets). Stopped: det S takes both signs
  (certified zeros on (h, g) = (1, 6)): dead for any sign statement; rank C = 26 at its zeros computed, not
  certified. E_T(R): M65. K66.
- M60 (round 8): stage 11; weighted F4 by Kummer substitution (K70); eight stage-11 plane formulations; stage 12.
  Stopped: lines `[1]` in 5-71 s (four lines, two primes, three cores; CLAIM); no plane in 3 GB (weighted degree
  17-19); stage-12 plane export > 3 GB; its structural reduction (R1)-(R3) of the Q != 0 part not reached. The
  in-plane generic line closes at the same weighted degree in 9 s: the plane's cost is the second parameter, not the
  order. K63, K70; `swarm/M60/REVIEW.md`.
- X37 (round 8): formulation benchmarks for (ii-a) and (i). Stopped: the symbolic (i) plane unresolved locally.
  `swarm/X37/result.md`.
- M62 (round 9): trust base, not the statement: e50 with qexp's c-jet pivot labels plus M50's Singular elimination
  reproduce CORE10 polynomial by polynomial (two checkers, exact); OCERT's verifier on M50's own core passes (prior
  test) and is only a consistency check (same ideal, [[ec89daa4|M50's own core and CORE10 generate the same ideal
  (M62)]]). Stopped: done. Scope: no new parameters. `swarm/M62/REVIEW.md`.
- M63 (round 9): structure of stage 10 over stage 9 (ledger U1): triangular in the z-exponent, rank 7 and cokernel 5
  at every invariant stage-9 jet with h g s != 0, five explicit functionals (four with jet-independent coefficients),
  the same pattern at stages 9 and 11; CORE10's rows identified with them. Stopped: each of CORE10's five informative
  stage-10 rows (F1, F2 among them) has zeros on the cover (census mod 43, 47, CLAIM), so (i) is still the
  common-zero emptiness of five functions on X9 (K63, K71). Scope: invariant jets, all parameters (exact); census at
  two small primes. [[f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)]];
  `swarm/M63/REVIEW.md`.
- X39 (round 9): the obstruction tower at the crossing (I1, I15): derivatives along the line (d_x) and the axis
  (d_zz), finite generation, the (T)/(F) forms of (i), a moving connection off a = 0. Stopped: the tower is explicit
  at every stage and finitely generated off h0 = s0 (exact, [[97381efd|Finite generation of the frozen obstruction
  tower, and its failure on h = s (X39)]]), but frozen lifts omit the affine source and the image jumps at a = 0
  (CLAIM, sample families); (T) and (F) restate the common-zero problem; no identity excludes the common zeros.
  Scope: frozen low jets, h g != 0. K71; `swarm/X39/REVIEW.md`.
- M64 (round 9): where the monomial pivots come from (U3) and why stage 10 decides (U2). The line model is the jet
  model in the gauge u = N/W, T and D satisfy a syzygy (half of the raw rows redundant; U6), a parameter-free
  dictionary maps M63's fibre columns to qexp's rows (exact, stages 5-11), CORE10's 18 pivots are single 2-jet block
  entries times history ([[cf78fbd6|Source of CORE10's monomial pivots (M64)]]); an expected-dimension count recounted
  on strata ((AX)(i) on h0 = 0: two functions already at stage 7, empty over a generic point of the plane). Stopped:
  no symmetry and no parameter reduction (the block is inhomogeneous; the dependent direction is not a symmetry); the
  count explains which stage has excess, not the emptiness (K63, K71). Scope: invariant line system, h g s symbolic;
  dimensions on strata CLAIM (two primes). K9, K42; `swarm/M64/REVIEW.md`.
- X38 (round 9): I4 as fixed-support certificates on the plane h0 = 3 at stage 11 (M60's core; support from a
  weighted point lift, 1206 -> 844 columns, line denominators of degree about 1590), three orders on about 1420
  vertical lines each on the cluster (X38/plane_closure, ~100 core-h), interpolation with an entry-degree bound,
  resultants, residual on the conic 48 g0 s0 = (g0 - 24)(g0 + 42) closed by one weighted-F4 run per prime.
  Stopped: done; the plane at stage 11 is decided mod 2147483647 and 2147483629 ([[97c10cc1|(AX)(i) at stage 11 on the
  plane h0 = 3 (X38)]], CLAIM; one exporter chain); the lines g0 = 6, -12 at stage 10 ([[7773d0ac|(AX)(i) on the lines
  (3, 6, t), (3, -12, t) (X38)]]). Scope: h0 = 3, stage 11, two primes; not stage 10 on the plane, not other planes,
  not Q. K65, K67; `swarm/X38/REVIEW.md`.
- X40 (round 9): I20, the obstruction off the crossing: the pointwise stage-9 varieties at a0 != 0 with (h0, g0, s0)
  frozen and their limit a0 -> 0 (full-jet closure, actual arcs, bounded-input images, the affine source).
  Stopped: at a smooth crossing fibre every sheet is a bounded limit of regular stage-9 jets
  ([[e6dbe69f|Bounded stage-9 continuation at smooth crossing fibres (X40)]], proved), so closure excludes nothing;
  the image jump (U11) persists on an actual arc, the bounded-input image is smaller (Smith torsion 1, 2), the affine
  source is nonzero in the common quotient, F5 is no single residue; the contact derivative restates the five
  functions (K71). Scope: (3, 5, 7) and four special-plane points mod 65521, one arc (CLAIM); h0 = 0, s0 = 0 not
  covered. K72; `swarm/X40/REVIEW.md`.
- M65 (round 9): (AX)(i) over R (exploration): the real scope, real zeros of the stage-10 rows on CORE10's cover,
  E_T(R) (U4), an isotropy audit of the loci of (i). Stopped: no real mechanism. Inside D_ell det S changes sign
  (M56), E_T(R) is a non-empty real curve ([[45dd7b17|(R_A) over R]] refuted; stage 10 excludes its certified point,
  [[13aaadad|Stage 10 excludes the real E_T jet (M65)]]), two triples of rows have certified real common zeros
  ([[d3459ac5|Real common zeros of three stage-10 rows in D_ell (M65)]]); no row or constant combination has a sign
  on a real fibre (12 points, CLAIM); the only definite form among the loci, kappa^2 + 4h^2, has no real point and no
  known exception (heuristic). Scope: certified points and one numerical arc in D_ell; other triples untested over R
  (the quadruple F1..F4: M67's census). K66; `swarm/M65/REVIEW.md`.
- M67 (round 9 prior-art check at p = 29-47; round 10 cluster request M67/CENQ at p = 53-113; no lane): I24, the four
  constant-coefficient stage-10 functionals F1..F4 (= span of core[5], core[6], core[8], core[9]) with the stage-9
  core, at every F_p-point with h0 g0 s0 != 0 (half, by K55) at 21 primes (85 min on 4 cores for 29-47, 135 core-h on
  the cluster for 53-113; Singular as a second engine at every triple hit). Stopped: no common zero of the quadruple
  at any prime (5 197 744 points of the half); pairs about p/2 hits per prime in the half (a curve), triples 17
  isolated hits, each triple at 7 of 21 primes (controls). Scope: F_p-rational points only; 29 and 41 are bad primes
  (generic stage-9 degree 535); CLAIM ([[09dced9c|F1..F4 have no common zero on the stage-9 cover (M67)]]), evidence
  that (i) holds without the jet-dependent F5, no proof (proving it is the K63 elimination). `swarm/M67/PRIOR_ART.md`,
  `swarm/M67/REVIEW.md`.
- M68 (round 10 prior-art check; no lane): the geometry of the stage-9 cover (monodromy, branch and escape loci) as a
  way to split (i) or to locate Z. Stopped: answered by the first test: the monodromy group is S_536
  ([[13abce5a|Monodromy of the stage-9 cover of (AX)(i) is S_536 (M68)]], partial: exact given the generic degree 536,
  whose upper bound is CLAIM; X54 REVIEW verdict 2), so nothing splits; U8's degenerate fibres are the escape cone D
  (degree about 184 on a line, six rational planes) plus a branch locus B (CLAIM, census at 43, 47); the odd degeneracy
  H is not in the ramification locus (18 points mod 53); Z's container is E_T ([[dd5bb762|Support of (AX)(i) at stage 10
  is E_T (M40 Theorem 2)]]), not a locus of the cover. Scope: CORE10's stage-9 cover; samples at six primes. K54;
  `swarm/M68/PRIOR_ART.md`, `swarm/M68/REVIEW.md`.
- X54 (round 11, Codex, gpt-6.2-sol; review of the computational inferences, the user's request; toys only): the premise
  "generic degree 536" of the stage-9 cover. Stopped: the degree upper bound over Q(h0, g0, s0) is on record nowhere
  (M31's slices are mod 65521; M42 named the lemma and left it; M43's (b9) unproved); every specialisation gives
  only >= 536; a Hensel argument proves S_536 given the bound. Scope: 13abce5a only. `swarm/X54/gaps.md` Sec. 1,
  `swarm/X54/REVIEW.md` verdict 2; route: R11 I114.
- M69 (round 10 prior-art check; no lane): I25(a) and U13, X38's plane route on another plane and over F_p(h0).
  Stopped: X38's residual conic is an artefact of two certificate orders (they share the quadric cone
  48 g s = (g - 8h)(g + 14h) through one syzygy, on every plane; CLAIM mod p, a prediction on h0 = 7 checked by the
  referee), so a further plane's residual is predictable, but each plane costs about 100 core-h and decides one value
  of h0 mod p (closed by the user, 22 Nov); the route over F_p(h0) is walled by size: the certificates have degree about
  1600 in h (measured on one line), so about 1600 planes' worth of samples (heuristic). Scope: X38's stage-11 support
  and its three orders. K64; `swarm/M69/PRIOR_ART.md`, `swarm/M69/REVIEW.md`.
- M70 (round 10): I34, (i) through its container E_T (the stage-9 jets where M40's test fails; [[dd5bb762|Support of
  (AX)(i) at stage 10 is E_T (M40 Theorem 2)]], h0 = 0 included). Exact on M56's Q-model: rank C <= 26 at every jet, the
  odd core N (6 x 6) and the even core EC9 (5 unknowns), K45 closed on h g s != 0 ([[bcdabf6c|rank C <= 26 at every jet
  (M70)]], [[e5f61417|Odd core N of M40's model (M70)]], [[176699ef|Even core EC9 and K45 for Pi (M70)]]); the h = 0
  chart ([[841e645a|M40's model on the guard plane h = 0 (M70)]]). Stopped: E_T is not small: its components through the
  two known F_p-points have degree >= 126 (Newton branches, mod 43, 53; [[29d8475f|E_T mod 43, 53: smooth points on
  components of degree >= 126 (M70)]]), and every F4 form of E_T (kernel, chart; lines, the plane h = 23 mod 43) died at
  3 GB locally. On the cluster (job logs, no answer): the lines L43 = (23, 26, t) mod 43 and L31 (a generic s-line mod
  2^31 - 1) at gen_solve's 80000 s in F4 degree 13 (75-92 GB); the plane h = 23 mod 43 out of memory at 398 GB (F4
  degree 36); P31 (h = 1 mod 2^31 - 1) cancelled after M79; ET0 below. Scope: E_T's structure for all parameters
  (exact); its size at two F_p-points. K45, K63, K73; `swarm/M70/REVIEW.md`, `rounds/R10/JOBS.md`.
- M73 (round 10 prior-art check, no lane): I41, F1..F5 composed with M70's two Newton branches of E_T. Stopped: answered
  by the first test: at both E_T jets ((23, 26, 11) mod 43, (1, 3, 39) mod 53) each F_i is non-zero (M40's engine;
  F1..F4 also from CORE10's rows), so every valuation is 0 and no F_i vanishes identically on the two components; the
  values decide this, a branch adds nothing. M67's 17 census triple jets are all rigid (none on H or E_T; two of the 17
  fibres have a double point, at (45, 52, 8) mod 107 the triple jet itself). Scope: two E_T points and 17 census points,
  exact mod p (CLAIM). Left: E_T ∩ {F1 = 0} as an elimination over all parameters (behind K63: M70/ET_LINES gave no
  answer). `swarm/M73/PRIOR_ART.md`, `swarm/M73/REVIEW.md`.
- X41 (round 10, Codex; I3 re-aimed): normalized first-order resonances of the linearisation J_L along the symmetric
  jets L (kernel with v_s0 = 1), with guarded eliminations to a rank-9 algebra over the (h0, g0)-plane (K75). Outcome:
  stage 10 has generically nine reduced resonant backgrounds over every (h0, g0) (a genus-one divisor, S9 monodromy), so
  no first-order statement; at stage 11 the normalized failure set Gamma11 is finite, empty on h0 = 0 and on
  g0/h0 = -16, -8, 2, 8; its constructed part is exactly 1612 pairs (one Galois orbit; 68 real, 38 with g0
  (g0 - 4h0) > 0), each with one background at which the full stage-11 germ is symmetric ([[a43ac028|Normalized Gamma11
  is finite (X41)]], [[3806c377|Constructed Gamma11: 1612 pairs in one Galois orbit (X41)]], [[812095de|Local rigidity
  at the constructed Gamma11 backgrounds (X41)]], [[90646929|Generic normalized stage-10 resonances: nine reduced points
  (X41)]]; accepted in outline; the construction of the 1612 pairs and the local rigidity ACCEPTED after the cluster
  rerun of the RUR's source identities, `swarm/X41/REVIEW.md` Addendum 2026-11-23). Stopped: at the user's wrap-up after
  one 7.5 h turn; the non-constructed points of Gamma11 are bounded by implicit containers, not located (the T-branch
  point location died at 64 GB on the cluster); the v_s0 = 0 half of J only at (1, 6) (referee evidence:
  `swarm/X41/REVIEW.md` verdict 14); escape as |a| -> infinity along L not studied. Its later exactness requests over Q
  (sigma11 in module and ratio form, the guard lines, the h0 = 0 unit certificates, the stage-10 full source) ended
  without answers (time or memory at 16-67 GB; job logs). Scope: near L only: removes, at stage 11, approach to s0 = 0
  through finite symmetric jets except over Gamma11 and h0 = 0; decides (i) at no point of D_ell. `swarm/X41/result.md`,
  `swarm/X41/REVIEW.md`; follow-up M75 (I43).
- M75 (round 10, Fable; I43 re-aimed after X41, exploration, 150 min): where stage-11 failures can reach s0 = 0 through
  L. (1) The v_s0 = 0 half of J11 by linearising X41's reduced rows in the background monomials (K77): exact off a curve
  d(r, z) = 0 of X41's chart, every background ([[f835a25f|The v_s0 = 0 half of J11 is injective off a curve of X41's
  chart (M75)]], ACCEPTED, since superseded by M76's form); exact at five rational points; mod p (two primes)
  everywhere: the five excluded lines, and the whole chart (cluster M75/LEAVES: the chart with U1 = 1 is [1] from the
  rows of stage <= 10 alone, 3-4 min on 16 threads, so also [[b1f6d4ba|The v_s0 = 0 half of J10 is injective on X41's
  chart (M75/LEAVES)]], CLAIM); the half fails at stage 9 on a curve ([[a2ecf21b|The v_s0 = 0 half fails at stage 9
  (M75)]], CLAIM). M76 and M80 made the curve d = 0 and the five lines exact. (2) Escape along L: the face system's
  weight-cone leading systems decide nothing (K78); M64's product coordinate reduces a7-/a6-lowest escape to stage-10/9
  finite-background questions (I48, or a failure of the half there). Stopped: at the time budget; whole-chart msolve
  runs stopped unfinished at 2.4-3.2 GB; the leaves at the lane's 150-1250 s caps (locally feasible: 15-25 min, 2.3 GB
  each); Singular over Q on the lines did not finish (1300 s; the referee's module std over Q[tau, a2]: 600 s). Scope:
  first order along L and the edge s0 = 0 only; decides (i) at no point of D_ell. `swarm/M75/result.md`,
  `swarm/M75/theorem.md`, `swarm/M75/REVIEW.md` (M75/LEAVES: its Addendum 2026-11-23).
- M76 (round 10, Opus; I49, I50, computational, 150 min): the v_s0 = 0 half of J11 exactly, by K77 with a2 (on the
  chart A2) Macaulay-linearised too. (1) The five lines outside X41's chart: exact at every tau != 0 and every
  background, footing qexp's J (X41's line reductions replayed exactly) ([[eae5508f|The v_s0 = 0 half of J11 on the
  five lines outside X41's chart (M76)]], ACCEPTED): univariate contents, the 14 factors common to all orders (degree
  <= 2) pass exact rank tests. (2) X41's chart: exact off a finite set F of (r, z) ([[b10530d6|The v_s0 = 0 half of
  J11 is injective off finitely many points of X41's chart (M76)]], ACCEPTED): eight orders over Z[r, z] share only
  r = 3, 7r + z = 24 and M75's conic, each decided along the curve; F is not located (mod 65521 about 30 F_p-points
  per U_m, Prop. 1 at all of them). Stopped: at its checkpoint; the chart with r the only parameter (1428 x 5220 over
  Z[r]) did not finish phase 1 in Python (15 min, 2.15 GB; cluster M76/CHARTELIM); Singular over Q on a line did not
  finish (600 s; the referee's on h0 = 0: none in 1500 s); exact resultants to locate F not attempted (factor degrees
  up to (93, 50)). Scope: first order along L, the edge s0 = 0; decides (i) at no point of D_ell.
  `swarm/M76/result.md`, `swarm/M76/theorem.md`, `swarm/M76/REVIEW.md`.
- M80 (round 10, Opus; I49, computational, 150 min): M76's finite set F decided without locating it (K80): the
  A2-Macaulay matrix has generic rank 96 (exact), rank at a point >= rank at its reduction mod l = 2^61 - 1, every point
  of F is integral above l (l-adic Newton polygons with unit coefficients; four structural branches at the chart's
  boundary excluded by local tests), and all reductions have rank 96 except five non-chart points no point of F
  reaches ([[2b24f666|The v_s0 = 0 half of J11 at the finite set F of X41's chart (M80)]], ACCEPTED). With the two M76
  parts this proves [[5dcb6653|The v_s0 = 0 half of J11 along the symmetric jets is injective]] (exact, relative to
  qexp and X41's reductions). Stopped: done (at its budget, with a cross-check on the M76 referee's three orders
  unfinished). Dead: exact resultants of factor pairs (minutes each, ~10^3 pairs); Sylvester-degree integrality.
  Scope: first order along L, stage 11, the edge s0 = 0. `swarm/M80/result.md`, `swarm/M80/theorem.md`,
  `swarm/M80/REVIEW.md`.
- M74 (round 10 prior-art check, no lane; I42): M40's rank C <= 26 identity one stage up, the odd stage-10 block of
  M40's engine reduced by M70's staircase. Stopped: answered by the first test: the block is overdetermined by nine
  (M66's nine odd functionals), its 15 x 6 core has jet-dependent entries in every row, and no jet-independent row in
  (dP, du11) exists (three coordinate-space points with independent Pi10 = span(v)); Pi10 lies in Pi9, and "v in
  Pi10" over the two known E_T jets is an inconsistent 9 x 2 affine system ([[049269e1|Odd stage-10 block of M40's
  model (M74)]], CLAIM mod p, one engine). Scope: the identity route to (i) at stage 11 is closed (K71); the 9 x 2
  system is a per-point add-on for any E_T section (I44). `swarm/M74/PRIOR_ART.md`, `rounds/R10/CHECKS_REVIEW.md`.
- M77 (round 10 prior-art check; I48): the stage-10 second-order class at X41's nine resonances, census over F_p^2.
  Outcome: nonzero at all 68214 F_p-sheets (p = 101-127; branch points included), no common zero curve of its
  components, [1] for the full fibre at points mod 65521, 65519, 101 ([[bb4140b9|The stage-10 second-order class has
  no zero on the normalized resonances (M77)]], CLAIM). Stopped: the plane system with (h0, g0) symbolic exceeds 2.5
  GB locally (cluster M77/Q2PLANE, pending); lane M77 briefed (a reduced formulation), waiting for that answer.
  Scope: the a7-lowest escape regime and the stage-10 local statement near L over X41's chart.
  `swarm/M77/PRIOR_ART.md`, `rounds/R10/CHECKS_REVIEW.md` (verdicts 4-6).
- M78 (round 10 prior-art check, no lane; I52): weight-cone leading systems along L WITH the quadratic terms.
  Stopped: answered by the first test: every nonlinear monomial of qexp's raw stage <= 11 conditions has an exact
  dominator, so N never reaches a leading system off 2964 explicit curves of (h0, g0) ([[edcba67e|Exact-background
  domination along L at stage 11 (M78 Lemma D)]], ACCEPTED): the method returns the raw face scan (K78). A
  pointwise face certificate exists mod p (F4 degree <= 7); over Q(r, z) not tried. Scope: the edge s0 = 0 only;
  M75's reduced-coordinate classes untouched (domination for X41's reduced rows not checked). `swarm/M78/PRIOR_ART.md`,
  `rounds/R10/CHECKS_REVIEW.md` (verdicts 7-9).
- S1 (round 10, Opus; the user's question, exploration, no prior-art check, 40 min of 150): a physical reading of (AX)'s
  parameters and loci. Outcome: the near-axis dictionary of M32 Sec. 2 (round 3) re-derived, now from the jet alone and
  exact for every jet ([[2126543d|Jet dictionary at an axis-type crossing: torsion, Frenet shear, flux Hessian, sigma'
  (S1, M32)]]): tau = g/2 - h, u a pure Frenet shear of rate 2 s0, on D_ell s0 = 0 iff sigma'(x0) = 0 (a renaming of
  (i)'s conclusion, no new handle); for Boozer fields g v = 4 (2 pi (iota - N/M)/(kappa L))^2 ([[5cedd853|Near-axis
  reading of D_ell: g0 v0 = 4 (2 pi (iota - N/M)/(kappa L))^2 (S1, M32)]]); the sign symmetry is the mirror (K55);
  symmetric jets over D_ell are helical. No physical reading of the guard ratios, conics (U13, U24), resonances or
  Galois data; M23's first-order involution is not a symmetry of the stage-9 escape locus D (CLAIM, 65521, 6 points per
  plane). Stopped: question answered. Scope: readings only; decides nothing. Proposals: I53 (near-axis periodicity, a Q8
  question), I54, I55. `swarm/S1/result.md`, `swarm/S1/REVIEW.md`.
- M79 (round 10, Opus; measurement; I44, U20): the size of E_T's fibre over h = 1 by numerical monodromy from M65's
  real jet (M70's kernel form in float64; local runs and 4 x 62 cluster cores, 100 min). Outcome: 183952 points, at
  least 183889 verified ([[edc3b52d|E_T's component through M65's jet meets h = 1 in >= 183889 points (M79)]],
  numerical); the referee certified 6341 of them in M56's raw model, so E_T has more than 10^4 points over h = 1
  ([[902f1626|E_T has more than 10^4 points over h = 1 (M79)]], exact); size a few 1e5 (heuristic; the estimates
  still rose with the sample); 1130 real points, 434 in D_ell (I56). Stopped: measurement done; route 1 (one section
  lifted along h) and every route that needs a complete plane section of E_T are priced out (2e4-9e4 core-h), and
  M70/ET_PLANES P31 cannot be expected to finish. Scope: one component over C (no start point for others); no closed
  orbit, no trace test, no upper bound. K79; `swarm/M79/result.md`, `swarm/M79/REVIEW.md`.
- M81 (round 10, Opus; measurement; I56): stage 10 at the certified real points of E_T over h = 1 (M65's test for
  13aaadad: CORE10's point with nr2 = q/2, ni2 = -r/2 found by elimination, parametric Krawczyk, five rows) and the
  real arcs of E_T(R) through the 434 in D_ell (float64, 750 half-arcs of at most 2000 steps). Outcome: stage 10
  excludes all 1127 and 110 new certified points (544 in D_ell) with all five rows non-zero
  ([[9ce2c912|Stage 10 excludes the 1237 certified real E_T jets over h = 1 (M81)]], exact; the referee reran all
  1237 in own code and M65's msolve construction at a sample); no row sign-definite; along the arcs every row changes
  sign and no common near-zero away from g s ~ 0 (numerical); the rows' size falls with |g| (a fit, not a law).
  Stopped: budget. Cluster M81/ARCS (all 1127 starts, both directions, up to 20000 steps, no stop at D_ell's
  boundary; 2004 half-arcs, 9.8e6 steps): 227 more certified points over h = 1 (28 in D_ell), all excluded with five
  rows ([[b439afee|Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81)]], exact, referee's code and
  the lane's refine.py); no common near-zero away from g s ~ 0, h ~ 0 (numerical; the ten smallest arc minima
  certified non-zero). Scope: points and truncated arc pieces, not components; no completeness (Route B's wall).
  `swarm/M81/result.md`, `swarm/M81/REVIEW.md` (cluster-result check).
- Strategy assessment (round 10, the user's request; unrefereed, its small tests CLAIM): a proof of (i) is a
  three-parameter elimination, an identity, or a complete certified atlas of E_T(R); none is in reach (every measured
  size is set by the 536-sheet cover: certificate degree about 1600 per parameter direction, at least 1e5 core-h per
  prime for a CLAIM, no route to exactness; no ledger entry points to an identity; no completeness argument for an
  atlas). Its Route A became Theorem 1's container form (30948700, ACCEPTED by its referee). Scope: (i) on D_ell and
  the (ii-a) first target (Part II: M72, M82, M83 below). `rounds/R10/STRATEGY_i.md` Sec. 0-4,
  `rounds/R10/container_theorem.md`.
- M87 (round 11 prior-art check; no lane): Route C of the strategy assessment, "Z is finite". The decided plane
  h0 = 3 (97c10cc1) is specialised at the place h0 = 3, and two transverse planes are added (M88). A failing jet of a
  component that dominates h0 is non-integral there (K84's Lemma V with uniformiser h0 - 3). That gives the edges B1
  s0 -> 0, B2 g0 -> 0, B3 infinity (Fable's field at h = k = 0 lies on every plane's line at infinity) and B4 jet
  escape. The transverse planes add B5, h0 -> 0, which the strategy had missed. The frame is accepted in outline.
  Stopped: not launched (the user, 25 Nov), on cost and payoff. The cost is two planes, B5, and about ten ideal-level
  edge analyses, each a (T2) with h0 symbolic near the boundary ((T1) is automatic in equal characteristic, K86). The
  payoff is a CLAIM that decides no point of D_ell. The first test (generator-level leading systems of M60's plane
  core at its boundary, mod 65521) cannot measure an edge: the plane's ideal is (1) in the torus (K86). Only its
  exclusions hold, for the family: g0 -> 0 on 111 of 120 sampled rays, jet escape on 117 of 120, and bounded jets
  with only g0 or only s0 -> infinity. Scope: the plane form of Route C; no edge was analysed at the ideal level.
  Open: R11 I76. `swarm/M87/PRIOR_ART.md`, `swarm/M87/REVIEW.md`.
- M95 (round 11 prior-art check; no lane): I27, closure of the regular locus at singular crossing fibres (the folds of
  M68's branch locus B, s0 = 0, h0 = 0). Ranks of the 56 raw stage-9 rows in the total family (parameters moving),
  and Lemma K: 37 local generators by the T-D syzygy, then Krull. Stopped: answered at stage 9; not launched (the
  user, 26 Nov). No closure condition at a crossing jet whose crossing locus has its expected dimension
  ([[36dd3176|Stage-9 closure is automatic where the crossing locus has its expected dimension (M95 Lemma K)]],
  proved). Total rank 37 at two fold points, at (ii-a) jets and at three C0 jets (CLAIM mod p). A frozen slice
  misleads: the C0 jets are isolated in theirs. The symmetric family L on s0 = 0 is excess, but its jets are
  symmetric. Generic points of h0 = 0 carry no crossing jet. Stage >= 10: Lemma K is silent, and the question is
  vacuous for (i) until a point of Z. Scope: stage 9, g0 != 0, sample points mod p. K72; `swarm/M95/PRIOR_ART.md`,
  `swarm/M95/REVIEW.md`.
- M94 (round 11, Fable; exploration; I56, U28): the edge g -> 0 of E_T(R) on Route B, after M81's "rows small near g =
  0". Outcome: the smallness is CORE10's factor g h^a s^b ([[9c93afb9|CORE10's rows carry the factor g h^a s^b (M94)]],
  CLAIM mod p); the stage-9 jet escapes only along the shear chain ([[68342c39|Shear chain of M40's stage-9 model at g =
  0 (M94)]], exact; [[0d44ccda|Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P)]], proved in
  outline under (N); restated with (N) automatic where h s kappa_6 != 0 as [[ec538089|Escape of the stage-9 jet at the
  wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52)]], ACCEPTED); the ends are real (AX0) stage-9 jets or
  14-of-15 points, F1..F4 finite at both, F5 polar at the second ([[b5b9aa4b|E_T(R) at the wall g = 0: two kinds of ends
  (M94)]], numerical); two real (AX0) stage-9 jets with s != 0 certified ([[6aa2ca0d|(AX0)(i) fails at stage 9
  (exceptional curve)]]). Stopped: explanation done; no ideal-level run (the flat limit at g0 = 0 needs a re-elimination
  keeping e5_1, e6_2, e7_1). Scope: M81/ARCS half-arcs with bounded kernel-form point (49 resolved), not E_T(R) as a
  whole; s, h -> 0 not done. Open: Z_0 (F1..F4 on (AX0)'s stage-9 jets; R11 I82), chain chart (I83), s -> 0 (I84). K91;
  `swarm/M94/result.md`, `swarm/M94/REVIEW.md`.
- M96 (round 11, Fable; exploration; U2 with U5): why stage 10 is empty, as identities among the five stage-10
  functions. Outcome: the re-centring identity read on the left kernel of C is one identity S v = L F with F1..F4 only
  ([[6cde18ab|Stratified Cramer rule at invariant stage-9 jets (M96)]], [[75e0c575|Odd system at invariant stage-9
  jets: level-8 block, free family through Z (M96)]], exact, two engines); common zeros of F1..F4 lie in E_T
  ([[2755f7f2|Common zeros of F1..F4 on the stage-9 cover lie in E_T (M96)]]), so (i) at stage 10 is three functions on
  the curve E_T where rank L = 2. Stopped: on E_T no third identity; the two candidate sources (the pitchfork's next
  order, stage 11's re-centring) act at stages 11-12 (heuristic); three exact E_T jets, M81's sign patterns. Scope: h g
  s != 0; g = 0 (N1) and s = 0 (N4) predicted, not checked. K71; `swarm/M96/result.md`, `swarm/M96/REVIEW.md`.
- M99 (round 11 prior-art check, no lane; the user, 26 Nov): U36, F5's simple pole at the class-2 ends of the wall
  g = 0. Outcome: k0 is invisible to F5 at g = 0, the chain's first-order footprint on the read rows of Phi_6 is the
  one row x^3 y^2 z, Res F5 = 2240 h s rho C on class 2 and F5 -> F5(y0) + 2240 h s rho c' on class 1
  ([[d6cc5cff|F5 at the wall g = 0 of E_T(R): residue 2240 h s rho C on class 2, F5(y0) + 2240 h s rho c' on class 1
  (M99)]], numerical, two routes). So the edge reduces to Z_0 (I82) where rho != 0 (heuristic). Stopped: answered
  numerically; why one row (U35, lane M97), rho's closed form, {rho = 0} and the pole-3 end open. Scope: eight
  half-arcs of M81/ARCS, not E_T(R) as a whole. K91; `swarm/M99/PRIOR_ART.md`, `REVIEW.md`.
- M97 (round 11, Opus; target lane; I82, U35): Z_0, the edge g -> 0 of (i) for bounded low jets. Outcome: Z_0 mod 65521
  and 65519 ([[98b7cf3a|Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97)]], CLAIM;
  weighted x2 planes on the cluster, K70), no (AX0) jet on h = 0, U35 as identities mod p ([[13108f34|The shear chain on
  the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97)]]), and the reduction as an implication
  ([[319e2825|Z_0 excludes near-failures of (i) at the wall g = 0 with bounded low jet and h s kappa_6 P5 != 0 (M94,
  M97)]], accepted in outline; restated without (N) as [[bb37a100|Z_0 excludes near-failures of (i) at the wall g = 0 on
  h s kappa_6 P5 != 0, without (N) (M94, M97)]], ACCEPTED, X51's referee). Stopped: deliverable met. Scope: bounded
  levels 3-5, h* s* kappa_6* P5* != 0, under Proposition P's (N); open: kappa_6 -> 0 ends (real ones likely), P5 = 0 on
  S0, unbounded low jets with class 3, the corners, Q (R11 I82). `swarm/M97/result.md`, `swarm/M97/REVIEW.md`.
- M102 (round 11 prior-art check, no lane; the user, 26 Nov): I86, whether the denominators of (i)'s fixed-support
  certificates (X38, M69; degree about 1600 per direction) contain the norm of det S, the equation of pi(H). Outcome:
  no. X38's three sections share only linear forms and an order artefact on six lines at two primes, so the norm
  divides at most one; fresh sections at p = 11, 13, 43, 53 are regular at H points at the controls' rate (CLAIM).
  Stopped: answered; the bulk of a denominator is its section's own minor (K65), deg pi(H) not computed (no decision
  needs it). Scope: X38's support and orders; small-prime sections are not X38's. K65; `swarm/M102/PRIOR_ART.md`,
  `REVIEW.md`.
- M103 (round 11 prior-art check, no lane; the user, 26 Nov): I85, M96's identity on the wall g = 0, and U37.
  Outcome: the identity holds there as w S (1, -1)^T = L F, w = q + 4hs, by M96's proof with its g = 0 inputs
  re-checked over Q in two definition engines; so Z_0 lies in V cup P ([[53994033|Cramer rule on the wall g = 0; Z_0
  lies in V cup P (M103)]], proved). V's F_p-points appear only mod 103, 109 (census to 131, F1..F4 != 0 there);
  U37's small q + 4hs marks class-1 ends with y0 in V (numerical, four ends). Stopped: answered; it decides nothing
  new mod p (Z_0 is `[1]` at two primes). Scope: h s != 0, (AX0) jets of M40's model; class-2 ends of U37 untested.
  Open: Z_0 over Q through V and P (R11 I92). K45, K71, K91; `swarm/M103/PRIOR_ART.md`, `REVIEW.md`.
- M104 (round 11, Opus; target lane; R11 U32, I75): weights for plane-sized weighted F4 (K70). Outcome: the weight
  of the Rabinowitsch (guard) variables is the knob that carries to planes: (i)'s plane h0 = 3 at stage 11 at x2 g4
  in 806 CPU s / 2.7 GB against the production x1 g1's 1611 s / 4.4 GB (one node per prime, both primes; `[1]`s of a
  decided plane); scaling the unknowns alone (x2 g1) lost 4x there (I75 did not work alone); ET0's two lines prefer
  g = 1; a calibration tool ([[f254848b|M104's Kummer re-weighting and line restriction (cal104.py, prof104.py)]]).
  Stopped: deliverables met. Scope: one (i) plane (stage 11, 65521/65519); E_T's forms have no covering vector
  (K63), and no three-parameter run and no ET0 plane has run with g > 1. Open: the runs K18 and K63 call the wall,
  guard-weighted (R11 I93), ET0's plane with z^2 (I94). K70; `swarm/M104/result.md`, `REVIEW.md`.
- M88 (round 11, Opus; target lane; Route D at stage 11): M60's stage-11 core, covering weighted order, msolve master
  under DMTCP on the cluster. Outcome: the plane h0 = 3 `[1]` at both primes in 3-6 min / 5 GB (a second solver for
  [[97c10cc1|(AX)(i) at stage 11 on the plane h0 = 3 (X38)]]), the plane s0 = 2 likewise, and **all of h0 g0 s0 != 0 in
  one run per prime** (14 h 08 / 27 h 33, 161 GiB; [[0ff527cf|(AX)(i) at stage 11 on h0 g0 s0 != 0 (M88)]], CLAIM,
  cluster-result checked). Stopped: deliverables met. Scope: stage 11, 65521 / 65519, h0 g0 s0 != 0 (g0 = 0, s0 = 0
  lie outside (i)); not over Q, one exporter. Price per direction: K63. `swarm/M88/result.md`, `REVIEW.md`.
- M93 (round 11 prior-art check, no lane; the user, 26 Nov; R11 I67): lift W11ALL's `[1]` at 65521 (M60's stage-11
  core, h0 g0 s0 inverted) to characteristic 0 by thick boundary units (K84). Measured mod 65521: the fibre boundary
  at jet infinity is never empty (57781 weightings), five charts of P(1; 2,1,3,2,2) of orders 1, 3, 3, 3, 8 (D = 1 on a
  line), edges g0, h0, s0 -> 0 of orders 3, 4, 8; with three parameters the order-1 unit has D = 1 (12 s), the
  others did not fit 3.5 GB. The gate (M93/GATE, job logs): chart nr2 (order 3) answered in 74 s / 5 GB; the g0-edge
  (order 3) and the ni3 vertex (order 8) out of memory at 380 G, the s0-edge (order 8) at 192 G (its 380 G rerun
  running). Stopped: no lift lane (about 5 %, heuristic); the g0-edge was taken pointwise instead (X45, X48, X51).
  Open: jet infinity over the torus and the other strata (`missing` of [[0ff527cf|(AX)(i) at stage 11 on h0 g0 s0 !=
  0 (M88)]]). Scope: one prime, CLAIM measurements. K84; `swarm/M93/PRIOR_ART.md`, `REVIEW.md`.
- X42 (round 11 prior-art check, no lane; the user, 26 Nov): E_T as a route to characteristic 0 (the orchestrator's
  question): E_T's ideal mod p under calibrated weights, cut by two of (i)'s three functions on E_T to a finite set, the
  third non-zero there, lifted to Q. Stopped: walled at step 1 by degree (a plane section has > 10^4 points, 902f1626; a
  weighting never shrinks a zero-dimensional ideal, in solve mode it multiplies it, K70); mis-posed at step 2 (on a
  curve two functions have no common zero in general; their emptiness on E_T is [[09dced9c|F1..F4 have no common zero on
  the stage-9 cover (M67)]], which needs no E_T); step 4's ends of plane-section size (at h = ∞ >= 10219 with
  multiplicity, exact; distinct ends heuristic), as families M93's edges. E_T's conditions lie in the radical of (i)'s
  ideal on h g s != 0 (2755f7f2), so no (i) computation needs E_T as input. Weighted E_T line unfinished at 2.6 GB
  (seven weightings) and 4.5 GB (three). Scope: M70's kernel form on the s-line (3, 7, t) mod 65521, one engine; the
  planes argued, not run. Left: R11 I98 (p-adic reading of 319e2825, now bb37a100, at M93's g0-edge, conditional). K63;
  `swarm/X42/PRIOR_ART.md`, `REVIEW.md`.
- M105 (round 11, Opus; target lane, infrastructure; the user, 26 Nov: guard weights by default): the guard-weight
  line check for M93's gate units of the three-parameter lift (and X43's PLANEBOUND units), with a library tool
  ([[4a7cd524|qslib.weights and qslib.calibrate (Kummer re-weighting, guard weights, line restriction, the line
  check)]]). Outcome (exact -g 2 at 65521, one generic line, 4 threads): nr2 k 3 and ni3 k 8 (three parameters) run
  2.2-2.3x faster at g = 4, largest matrix 3.8-9x smaller (the referee reproduced both, ni3 on a second line); the g0
  edge's line 1.2x faster at g = 1 with a 7.6x smaller matrix at g = 4; s0 k 8's line exceeds 3.5 GB at both
  weights. nr2 k 3's plane at zg^4 then took 1.6x less CPU and half the memory of the plain one (30658145, job log).
  Stopped: deliverables met; calibration only, nothing decided. Scope: costs on lines, single runs. Left: the g0 edge
  at zg^4 above 128G (R11 I100), CALM93, CALX43, the s0 and ni3 plane pairs. K70; `swarm/M105/result.md`, `REVIEW.md`.
- X45 (round 11, Codex, Astra then gpt-6.2-sol; exploration; R11 I98 with I83, I99): M93's lift of W11ALL at 65521, the g0-edge by a
  pointwise valuation argument in M40's model. Outcome: the bounded-stratum lemma without (N), at one place
  ([[00066630|Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45)]], ACCEPTED as an
  implication); residue units at 65521 for kappa_6 a unit (WALLPK), kappa_6 in m with W2 a unit (KU, KP) and the
  ordinary h-corner ([[1adf35ab|X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2,
  ordinary h-corner)]], CLAIM); so bounded-low counterexamples with h s units have kappa_6, W2 in m; the h0-edge with
  integral raw coordinates reduces to d8c90967 ([[20033f92|The integral part of W11ALL's h0-edge above 65521 reduces to
  the plane h0 = 0 (X45)]]). Stopped: stop criterion met. Left to X48: kappa_6 = W2 = 0 (a residue family e3_3 = 0, e4_4
  = h^3 s, so no residue unit closes it; R11 I105) and the single e5_1 pole (I104); FIBRE (branch count) out of memory
  at 58 GB. Scope: one prime, M40's coordinates (not M93's M60-core charts). K93, K45; `swarm/X45/result.md`,
  `REVIEW.md`.
- X48 (round 11, Codex, gpt-6.2-sol; structural; R11 I105, I104): X45's two residual strata of the g0-edge at 65521, one order
  past the residue. Outcome: kappa_6 = W2 = 0 closed by an exact residue graph, an exact first-order identity and
  order-two obstructions mod p (Z2PLANE 51 GB; walls, rank divisor, K0 by a common linear row and a binary pencil, its
  16 zeros over h^2 = -1 by a twice-normalized Hensel chart; vertical graphs by transverse tests); the single e5_1 pole
  by the full residue system Sigma (a plane unit in 18 s, which also covers the zero amplitude) ([[00f9e6e1|The strata
  I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48)]], ACCEPTED as an implication; its tests
  [[d5eeb896|X48's residue tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma)]], CLAIM). Stopped:
  stop criterion met; the direct A1 wall plane out of memory at 64 GB (closed after the sign descent u = h^2). Left to
  X51: kappa_6 in m with a pole and the rest (R11 I108). Scope: one prime, M40's coordinates. K93;
  `swarm/X48/result.md`, `REVIEW.md`.
- X51 (round 11, Codex, gpt-6.2-sol; structural; R11 I108): the rest of W11ALL's g0-edge at 65521 and its transfer into M93's
  lift. Outcome: an exact triangular map between M60's and M40's cores ([[734d261f|Triangular dictionary between M60's
  core and M40's EC9 core (X51)]]), so M93's finite g0-edge is M40's "h, s units, core integral"; its last stratum A
  (kappa_6 in m with an e5_1 pole) closed in the integral pole chart t = 1/e5_1, Z = g e5_1 by residue units and X48's
  graph tests rerun on F ([[420abca6|The stratum A and M93's finite g0-edge of W11ALL above 65521 are empty (X51)]],
  ACCEPTED as an implication; its tests [[c4cdbab1|X51's pole-chart tests at the g0-edge have no point mod 65521
  (stratum A)]], CLAIM; all local, under 25 s each); C1 closed except its rank-13 locus e3_0 = e3_2 = e3_3 = 0 (residue
  units, CLAIM, not in the graph). Stopped: stop criterion met; the unrestricted C1 residue solve SIGSEGV at 1.8 GB (not
  needed). Open strata of M93's lift: `missing` of [[0ff527cf|(AX)(i) at stage 11 on h0 g0 s0 != 0 (M88)]] (core poles
  B, C2b; C1's rank-13 locus, where F4's slope is 7680 s l - 1440 s g against h T; C2a; s0 in m; parameter infinity); D3
  priced them (no leading-order exclusion at the samples). Scope: one prime. K93, K57; `swarm/X51/result.md`,
  `REVIEW.md`.
- X52 (round 11, Codex, gpt-6.2-sol; structural review of why stage 10 works, the user's request; no runs): one transfer
  lambda: coker A -> coker C, lambda(o) = S v, behind the stratified Cramer rules, with rank dim coker C - dim coker
  C_8 ([[684e7444|Stage-10 transfer at invariant stage-9 jets: lambda(o) = S v, image ker(Q_9 -> coker C_8) (X52)]],
  ACCEPTED; standard linear algebra on M96's identities); a 13-column Schur chart at the wall g = 0 (a shorter proof
  of M94's Proposition P with the limit of g^2 e7_1; the referee: (N) is automatic where h s kappa_6 != 0 by X45's
  exact residual); the pressure top block (coker C10^p >= 10, outline); a standard-results map. Stopped: stop
  criterion met. Decides nothing new: emptiness on E_T, E_A and Z_0's V, P is untouched. Scope: invariant crossing
  jets, the three strata. `swarm/X52/mechanism.md`, `swarm/X52/REVIEW.md` (verdicts 1-12).
- Guard locus h0 = 0: AXh0 (M27, ran in round 7, stage 10, 65521): no answer in 22 h at 70 GB; M31 H9 (stage 9 on
  h0 = 0, 65521 only): H9i timeout at 5 h 33 min, 68 GB, the (ii-a) parts OOM-killed at 128 GB; M51's h0 = 0 core (41
  equations in 12 unknowns): degree-12 wall at 3 GB; census only (M41); M64's count: functions from stage 7, stage 9
  empty over a generic point of the plane (CLAIM; I23); M70: by M40 Theorem 2, (i) on h0 = 0 follows from the
  inconsistency of ET0 (E_T at h = 0 in M70's exact h = 0 chart, 24 equations in 23 unknowns; every F_31-rational
  invariant stage-9 jet over h = 0 is rigid, CLAIM): locally F4 degree 9 at 3 GB; M70/ET_H0 at 65521 and 65519 and its
  control (the even core alone): no answer at 80000 s (F4 degree 10-12, 74-130 GB; job logs). M88 (round 11): ET0
  weighted (lines in minutes; DRL's generic line OOM at 190 GB) and split exactly by e3_3 into four charts: e3_3 =
  1/24, 1/32 `[1]` on the plane at both primes, main2B at 65521 (CLAIM, checked); main2A and the full ET0 were running
  at the lane's end (`swarm/M88/result.md` Sec. 4, `REVIEW.md` verdicts 6-9). The referee of M88: the same plane at
  stage 11 by core60 on (0, g0, s0) (70 rows, 14 unknowns, monomial pivots) `[1]` at both primes in 2.5-3 min locally
  (R11 I95; `swarm/M88/REVIEW.md` Open ends 2), confirmed by the I95 checker (next line). s0 = -2h0, g0 = 8h0,
  16h0 + g0 = 0 are not guards of CORE10 and need no run once it is decided ([[73f54d5f|(AX)(i)]]).
- The I95 checker (round 11, Opus; confirmation check of the referee's h0 = 0 plane at stage 11): regenerated from the
  raw export with its own scripts, hashes equal, `[1]` mod 65521 and 65519 (220.7 s, 1.78 GB each, the referee's F4
  counts); exporter = mod-p exporter, monomial pivots, guards g0 s0, Kummer on the unknowns only; Singular agrees at
  sample points; the stage <= 8 core non-unit (dimension 4) at random points. Stopped: deliverables met except the
  stage-9 positive control on a line (DRL killed at the 3 GB and 6 GB caps in F4 degree 9) and Singular on a line
  (four formulations, no answer in 25-58 min): cluster requests M88/I95CTL, I95SING. Scope: stage 11, two primes,
  g0 s0 != 0 on h0 = 0 ([[d8c90967|(AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed)]], CLAIM); not
  over Q, one exporter. `swarm/M88/review/I95_CHECK.md`.
- Not tried: CORE10's split charts or the weighted order on the cluster at stage 10 (M88 decided stage 11); X38's
  certificate route at stage 10; a second exporter on X38's conic (another plane: closed by the user, 22 Nov; over
  F_p(h0): walled, M69); a weighted-F4 line test of core[0..4] + core[5, 6, 8, 9] against the full CORE10 (M67's option,
  not run; R10 IDEAS I17). Ideas of `rounds/R9/IDEAS.md`, tried in round 9 without a route: I1 (X39), I2 (partly), I4
  (X38: one plane at stage 11 mod p), I5 (nothing lighter than the five functions), I20 (X40), I24 (M67: census, no
  quadruple zero); set aside: I6. Tried in round 10 (`rounds/R10/IDEAS.md`): I3 (X41, partly), I43 (X41; M75, partly),
  I50 (M76: worked), I49 (M76, M80: worked, 5dcb6653 proved), I42 (M74: no identity), I48 (M77), I52 (M78: void at
  generator level), I44 (M79: E_T's sections far too large), I56 (M81: stage 10 excludes every certified real point
  of E_T over h = 1); set aside or closed there with their reasons: I17, I18, I25, I26, I28, I29, I40, I58; U3, U10,
  U11, U17-U20, U23, U24, U26. Tried in round 11 (`rounds/R11/IDEAS.md`, each with its verdict): I27 (M95), I39 (M88;
  ET0 unfinished, made unnecessary by d8c90967), I67 (X50), I82 (M97), I83, I98, I99 (X45), I84, I87 (M101), I85
  (M103), I86 (M102), I95 (the I95 checker), I97 (X42), I104, I105 (X48), I108 (X51), U2 and U5 (M96), U28 (M94); not
  launched: I76 (Route C, M87). What stays open is in `rounds/R12/IDEAS.md`.

## (AX)(ii-a) first target (no stage-10 jet with nr2 != 0), mod p and over Q

Statement: [[f55883cb|(AX)(ii-a) first target]]. The second target (nr2 = 0 => ni2 = 0) is exact over Q (M57).
Pieces: the plane h0 g0 (8h0 + g0) != 0, the lines h0 = 0 and 8h0 + g0 = 0 (each with g0 != 0). Theorem 1 needs it
only over pi(E_A(R)) cap D_ell,0 ([[4fdfb117|Theorem 1, restricted container form: pi(E_T(R)) cup (pi(E_A(R)) x
{0})]], no open input; M89); that set is not empty and E_A is not small (M92 below, K88).

- M31 (round 7): 79 rational slices at stage 10 (mod 65521 and characteristic 0; CLAIM); 21 further points (M27).
- M27 AXP2 (round 5, ran in round 7): unsplit, (h0, g0) symbolic, stage 10. Stopped: OOM at 96G (100 GB RSS, 65521),
  then no answer in 24 h at 380 GB (65521; at 32009 every target hit the 7 h 47 min per-target timeout); the 48 h
  rerun was cancelled 18 Nov at the user's decision. AXP2h (h0 = 0): OOM at 64G at both primes, then no answer (7 h
  47 min per target, 380 GB); reruns cancelled. AXP2b (8h0 + g0 = 0): `[1]` at 65521 and 32009 (M27's engine, guard h0
  only; CLAIM, `swarm/M52/REVIEW.md` verdict 13: regenerated at both primes, pcross at five points; outputs not in
  git). R1-R7 JOBS; R8 JOBS; `rounds/R8/RESULTS_REVIEW.md` "Unrefereed inputs".
- M40 (round 8): (R) => (i) and the nr2-half of (ii-a) (M40 Theorem 2, implication ACCEPTED); (R) on 20 slices
  (CLAIM); not an all-parameter route (K28). Its chart B (q = 0, r != 0: jets with nr2 = 0, ni2 != 0, the second
  target) is non-empty at stage 9 on a curve E_q (degree 336 on g0 = 6) and empty at stage 10 on the 8 lines tested
  (two primes, CLAIM; M40 REVIEW verdict 6, Errors 1-2).
- M41 (round 8; CEN3 completed in round 9): census of F_p^2 at 25 primes and of four lines at 32 primes (nr2, ni2 in
  the radical everywhere; CLAIM). On h0 = 0 stage 9 fails at finitely many g0 (CEN4: hits at 8 of 15 primes 211-283,
  +- pairs; CEN3: an eliminant of degree 1316 in u = g0^2 at six primes, whose F_p-roots are exactly the census hits
  at 229 and 251), and stage 10 with it appended is `[1]` at 65521, 32003 and 65519 in two engines sharing the
  eliminant (CLAIM, `swarm/M52/REVIEW.md` verdict 12 and Addendum 2026-11-21). K7, K54, K55; `swarm/M41/REVIEW.md`.
- X37 (round 8): chart split on the non-zero normal coordinate (K43). The first chart (r2 != 0) did not decide g0 = 6
  locally at stage 10 or 11; it decided 8h0 + g0 = 0 at stage 11 in 125 s and at stage 10 in 662-771 s / 3.2 GB (65521
  and 65519, CLAIM), and the point (0, 6) in 0.57 s; AX11R (plane, stage 11, 65521 only): no answer in 23 h at
  130 GB (F4 degree 18, then falling back). The referee's probe of the first chart on h0 = 0 at stage 10: no answer in
  480 s locally (F4 degree 13). `swarm/X37/REVIEW.md`.
- M52 (round 8, ended 20 Nov): split symbolic core (s0 = 0; top-down elimination over Q, pivot factors h0, g0,
  8h0 + g0; a6 row dropped, a4, a5 eliminated, ratio; charts on L: B = {L = 0}, AN = {L != 0}). Outcome: chart B
  `[1]` on the whole plane at 65521 and 65519 (5-8 h, 84 GB); the first target on h0 = 1 at both primes (chart AN
  629-796 s, 8.6 GB); all CLAIM, refereed. Stopped: the plane chart AN, no answer at 65521 (84000 s cap, 75 GB, F4
  degree 17, 63k pairs pending, about 1.3 of 32 cores busy), cancelled at 65519; locally (3 GB) no chart AN line and
  not the plane chart B. Scope: stage 10, this formulation, msolve 0.11 DRL. Row subsets chosen at points: K19 (5).
  Next: `rounds/R10/IDEAS.md` I12 (weighted F4; M61, below); I11 (chart AN over F_p(h0, g0)) set aside on M61's
  prior-art measurement (`rounds/R9/IDEAS.md` I11).
  `swarm/M52/result.md`, `REVIEW.md`.
- M63 (round 9): at s0 = 0 the five coefficient functionals [x z^5], [x y z^4], [x^3 z^3], [x y^2 z^3],
  [x^3 y z^2] + [x y^3 z^2] of Phi_6 are necessary at every invariant stage-9 jet (exact); with V9 they form a necessary
  subsystem without M52's row c17 and nr2-pivots (cost not measured: `rounds/R9/IDEAS.md` I17). Stopped:
  exploration lane, no decision. `swarm/M63/REVIEW.md`.
- M64 (round 9): the first target at s0 = 0 in M31's export by M43's rule: unit pivots 1, 1, 4, 3, 3, the first
  function already at stage 8 (exact count), 338 jets with nr2 != 0 at stage 9 (CLAIM, two primes); 8h0 + g0 and
  16h0 + g0 are forced only by the single rows of stages 5-6, so the guard line 8h0 + g0 = 0 is a pivot artefact
  (two charts instead: `rounds/R9/IDEAS.md` I22) and 24h0 + g0 = 0 is not special (generic point of the line, stages
  9-10, CLAIM two primes); M52's N17 is Omega_0 modulo the stage-5 condition, exactly, for all (h0, g0) off
  8h0 + g0 = 0 ([[c6e4bc52|CORE10's and M52's stage-10 rows as jet functionals (M63)]]). M52's L is not explained.
  Stopped: exploration lane, no decision. `swarm/M64/REVIEW.md` verdicts 6-8.
- M61 (round 9; refereed 25 Nov): I12, weighted F4 (K70) on M52's chart AN; unknown weights (4,8,2,2,4), twice
  wsearch's vector, which halved a generic line's time and memory. Local: chart AN `[1]` on h0 = 1 (110 s / 0.9 GB,
  where DRL took 629-796 s / 8.6 GB on 32 cores), on g0 = 6 (with chart B: the first target on g0 = 6 at both primes,
  reproduced by the referee; [[3bf648c8|(AX)(ii-a) first target on g0 = 6]]) and on two generic lines (279-285 s,
  1.9 GB); X37's chart and pcross on the whole line g0 = 6 not decided at 6 GB (unfinished); the plane locally no
  answer in 30 min at 6 GB. On the cluster (M61/IIA10W, msolve 0.11.0, `-m 300`): the plane `[1]` at 65521 (22 h 59,
  111 GB) and at 65519 (no answer at the 84000 s cap, F4 degree 30, 92 GB; `[1]` in the rerun M61/IIA10W 65519d with
  a 168000 s cap, 37 h 16, 111 GB); both cluster-result checked (`swarm/M84/REVIEW.md` Addenda 2026-11-24,
  2026-11-25). The line inputs are the plane inputs restricted (referee). Scope: stage 10, CLAIM at two primes.
  `swarm/M61/result.md`, `REVIEW.md`.
- M72 (round 10 prior-art check, no lane; dropped by the user, 22 Nov): the first target exact over Q by K67 at stage
  10; certificate degrees measured on a generic line mod 2^31 - 1 (sizes, one engine, unrefereed). Stopped: chart AN
  (and chart N, no split) walled: deg D = 2648-2795 in every presentation tried (weights, inverse row in or out, no
  split), about 1.7e9 coefficients of about 1e4 bits per plane certificate, 1e5-1e6 core-h; chart B liftable (deg D
  about 650, about 1e2 core-h) but it would not change Theorem 1's status; the guard lines need a line formulation
  first (X37's first chart 50-100x too large for K65). Found: M52's inverse row is not needed (chart N's rows alone
  are `[1]` at generic points; a heavy weight on the Rabinowitsch variable shrinks lift supports 5-20x). Scope: one
  generic line, stage 10. `swarm/M72/PRIOR_ART.md`, `prior/`.
- M82 (round 10 prior-art check, no lane): M72's question at stage 11 (the stage Theorem 1 can use, fact 71997388).
  Stopped: the gate was not passed: chart N's certificate degree on two generic lines fell to about 1500 (best 1493
  over 19 weightings; 0.57-0.67 of stage 10's), not to about 1000, and stage 12 is no lower; price about 3e4 core-h
  (range 1e4-1e5) and 0.7-1 TB, 150-200 times the largest exact certificate built (M59), plus the guard lines and the
  lines through the origin shared by all orders (g0 = 2h0, 4h0, 8h0). Not launched; its brief (phase 1: shrink and
  price) is for the case that the integral-model route (M83, M85) is blocked. Scope: sizes, one prime, one engine,
  unrefereed. `swarm/M82/PRIOR_ART.md`, `MISSION.md`.
- M84 (round 10, engineering; refereed): M61's IIA10W plane (chart AN) with msolve master (`-m 300`) at 65521 and
  65519, and with 0.11.0 without a pair cap under DMTCP checkpoints at 65521. Outcome (cluster-result checked,
  `swarm/M84/REVIEW.md` Addendum 2026-11-24): master `[1]` at 65521 in 7 h 22 (183 GB) and at 65519 in 6 h 09
  (185 GB); 0.11.0 `-m 0` `[1]` at 65521 in 6 h 26 (msolve's peak 129 GB). With M52's chart B the first target on
  h0 g0 (8h0 + g0) != 0 holds mod 65521 and mod 65519 (CLAIM: 0.11.0 twice at 65521 and once at 65519 (M61/IIA10W),
  master agreeing at both; b9112a7a). K60, K81, K82;
  `swarm/M84/result.md`, `swarm/M84/REVIEW.md`, `rounds/R10/JOBS.md` (M84/MPLANE, M84/PCAPCK).
- M83 (round 10, Fable; refereed): from the mod-p UNIT to a proof at one prime (65521), the integral-model route
  (K84; `rounds/R10/STRATEGY_i.md` Part II).
  - Lemmas N, T, G', V, V', C, S ACCEPTED ([[cec55bc5|From a mod-p UNIT to characteristic 0: thick-boundary Nakayama
    step (M83)]]); (H0) exact on g0 = 6, and on the plane by the referee.
  - The skeleton has the strata (u), (n), (a), (c1)-(c3). On g0 = 6, (n) is empty mod 65521; stratum (a) is covered
    by ten units and two empty corners (the cover ACCEPTED); six units closed off finitely many residue classes.
  - Stopped: wrapped up with cluster jobs pending, taken over by M85. Its (T2) step, taken one arc at a time, left
    exceptional residue classes t mod v (each holding infinitely many t, REVIEW Errors 1); M85's family form removed
    them. The (u) input (charts B and AN mod p) rested on then unchecked runs (REVIEW Errors 3, 5); on g0 = 6 it
    is checked at 65521 and 65519 since: M61's line runs and the plane runs restricted to the line
    (`swarm/M61/REVIEW.md` verdicts 5, 7).
  - Scope: one prime, the line g0 = 6, stratum (a). `swarm/M83/result.md`, `theorem.md` Sec. 6-9, `REVIEW.md`.
- M85 (round 10, Fable; refereed): M83's route on g0 = 6 at 65521 in family form (t a ring variable);
  [[3bf648c8|(AX)(ii-a) first target on g0 = 6]].
  - Lemmas (ACCEPTED): [[2e47fe33|Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria
    (M85)]]: (T2) has no exceptional classes in family form; only the roots of the certificate D remain.
  - Closed at t = 3 mod v: a3vwt (every class), crt (theta = T; every class off the roots of its D), Bs (Lemma E; at
    every F_p-rational class in outline); Bn void there (off the roots of a degree-12 factor). t = 3, 6, 27/5, 2/3
    are genuine jumps over Q, and a3vwt and Bs close at t = 3 anyway (REVIEW verdicts 3, 5, 6, 8).
  - Stopped: context, item 3 (the class t = 3 mod v) not decided: nr2wt, nr3wt, a2vwt, Z2, cut wait for bases over Q
    (M85/FRECON, FRECON2, FRECON3); cut and cvt need theta = T U (T W): certificate (CERTP) and Lemma R's reducedness
    mod p (RADP). Bases in Q[x, t] of ideals that contain the e-divisor curve are out of reach (rtP: 94 % of 552503
    terms at 1116 bits).
  - Scope: one prime, the line, stratum (a); (c1)-(c3), (u), the plane not addressed. K84.
  - Next: put in the nine answers of `swarm/M85/REVIEW.md` Open ends 2; then one plane probe per difficulty (Open
    ends 3). `swarm/M85/result.md`, `theorem.md`, `REVIEW.md`.
- M86 (round 11, Fable; refereed): the class t = 3 mod v on g0 = 6 at 65521 (M85's item 3), and Lemma R with lengths
  (I66). [[3bf648c8|(AX)(ii-a) first target on g0 = 6]].
  - Lemmas (ACCEPTED): [[0ccb5a02|Lemma R with lengths: p-torsion is seen at the associated primes of the special
    fibre (M86)]], [[0a191581|Corner and thick units at one residue: Propositions K and V (M86)]].
  - Outcome: item 3 decided yes (CLAIM, one prime): all ten units closed over t = 3 mod v, so with (u) and (n) the
    first target holds on that class, h0 = 3 included. Three of M85's nine cluster answers were used (FRECON3 utT,
    FRECON2 a2vwt, Z2: bases over Q with t a variable); cut, cvt closed by theta = T U at 4 + 8 bad corner points
    (Proposition K, mod-p tests of a minute; CERTP and RADP never answered at 128-380 GB); nr2wt, nr3wt by M83's
    bases over Q(t) plus one quotient mod p (Proposition V). REVIEW verdicts 6-11.
  - Stopped: brief answered. Weakest inputs: Z2's (T1f) certificate (one engine, 65521), the in-outline footing of
    M83's nr2wt, nr3wt, a2vwt data, the nr3wt torsion test (one engine pair). Theorem L's length test not run (not
    needed). At t0 = 27/5 the bad point of cut is double: Proposition K does not apply as stated.
  - Scope: one prime, one class of the line, stratum (a); other classes, (c1)-(c3), the plane not addressed.
    `swarm/M86/result.md`, `theorem.md`, `REVIEW.md`; K84.
- M92 (round 11 prior-art check, no lane; the user, 25 Nov): I70, the restricted container E_A at s = 0 (hope: empty
  or a few points, each tested by stage 10). E_T's branches followed to s = 0 (M81's real arcs, 120 complex witness
  points from h = 1) and E_A's square system solved at s = 0 in a chart holding e7_0 (K45). Stopped: premise refuted.
  A real E_A jet in D_ell,0 certified, the end of a real arc of E_T(R) ([[5b284e96|E_A(R) meets D_ell,0: a certified
  real E_A jet, end of a real arc of E_T(R) (M92)]]); E_A is E_T's trace on s = 0 (outline), about 5e4 complex points
  (heuristic); a complete list is E_T's plane-section wall (K63, K79). Scope: stage 9, M56's Q-model; stage 10 not
  tested at any E_A jet. `swarm/M92/PRIOR_ART.md`, `REVIEW.md`; K88.
- M98 (round 11 prior-art check, no lane; the user, 26 Nov): U31 with U34, why zero torsion g0 = 2h0 is special.
  Outcome: at the wt-boundary of chart N (the generators' top forms, (h0, g0) symbolic, stages 9 and 10) two rows are
  s1v times linear forms in (a3v, a2v^2) with determinant 8 h0 tau; Gamma = {nr2 = s1v = 0, 3 h0 a3v + 2 a2v^2 = 0} is
  in it for every (h0, g0), the surface {nr2 = 0, 3 h0 a3v + 2 a2v^2 = 0} only on g0 = 2h0 ([[71ee0c04|Zero torsion on
  the wt-boundary of (ii-a)'s chart N: a 2 x 2 determinant 8 h0 tau (M98)]], exact, two pipelines); U34's locus is
  that surface. Census: no other jump of the boundary off the guards (CLAIM, every slope mod 101, 103, 1009). Stopped:
  answered for (ii-a)'s boundary; not tested whether the escaping sheets reach it, nor the (i) link (M46's C4 depends
  on tau alone and falls into C1 at tau = 0, exact), the raw origin of tau, X41's guard, core[14], X38's root. Scope:
  understanding only; g0 = 2h0 is outside D_ell for (ii). `swarm/M98/PRIOR_ART.md`, `REVIEW.md`.
- M101 (round 11 prior-art check, no lane; the user, 26 Nov): I87 with I84, M96's Cramer rule and M94's chain method
  on the face s = 0. Outcome: I87's premise is false. Z stays in col C where h != 0, Pi is constant on the s = 0
  families where h g != 0, and the free level-7 coordinate does not enter. The identity holds at s = 0 with
  v = q (1, -1), and off Omega_0 = 0 with F4, F5 absent: q S (1, -1)^T = L' (F1, F2, F3)^T, so F1 = F2 = F3 = 0 forces
  E_A ([[634ee970|Odd system and Cramer rule on the face s = 0 (M101)]], exact, two engines). The first target over
  E_A is three functions on E_A (outline). I84: no rank drop in the e7_0 chart and E_A ends are regular limits
  (outline). Stopped: answered; E_A is not listed (K88). Scope: s = 0 with h g != 0; Omega_0 = 0 and the Gamma ends
  (q -> 0; R11 U39) not studied; no stage-10 test at an E_A jet. K45, K88; `swarm/M101/PRIOR_ART.md`, `REVIEW.md`.
- M104 (round 11, Opus; target lane; R11 U32): M61's chart-AN plane (input 8b94098f) re-run at 65521 with the guard
  zt -> zt^4 and zt^8 (x2): `[1]` in 21 min / 11.8 GiB and 66 min / 21.5 GiB against x2 g1's 7 h 22 / 184 GB on
  another CPU model (calibration of K70, the same engine: not a second check of
  [[b9112a7a|(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0]]). Stopped: deliverable met. Scope: one
  chart, one prime. Open: Route D (three parameters, priced at 200 days / 600 GB from DRL factors in R10) re-priced
  with the guard weighted (R11 I93). K70; `swarm/M104/result.md`, `REVIEW.md` verdict 3.
- X43's prior-art check (round 11; launched X43, R11 I65): the plane's one-prime route at 65521 under the guard
  weight. Outcome: stratum (n) void on h0 g0 (8h0 + g0) != 0 ((n1) `[1]` at 65521 by msolve and Groebner.jl, at 65519
  by msolve; unweighted out of memory at 3 GB); a3vwt's (T1f) with D = 1 on the whole plane (two engines); utP's corner
  certificate D = 1 on g0 = 6 at zg^4; vtP and nr2wt (order 4) unfinished at 3 GB. The E_A route moves the wall (K88).
  Scope: CLAIM, mod p. X43's lane results (paused): unrefereed, not entered. K84; `swarm/X43/PRIOR_ART.md`,
  `REVIEW.md` (Check).
- Over Q: no piece. K67 is priced out on chart AN (M72, M82 above); the route under work is M83's, M85's and M86's
  (one prime, then the plane; `swarm/M85/REVIEW.md` Open ends 3 for the plane's open strata); on g0 = 6 the genuine
  special class t = 3 mod v is closed at 65521 (CLAIM, M86); other exceptional classes of the units are open. 65519
  is the second prime of every decided piece mod p (h0 = 0 also at 32003, 8h0 + g0 = 0 also at 32009).

## (AX0)(i), simple zero of W at the crossing, stage 10, all (h, s, g_1)

Statement: [[ea4faafd|(AX0)(i)]]; [[881d8f5d|Theorem A0]] needs it. (AX0) as M34 stated it at stage 9 is false (M48).

- M34 (round 7): slice at stage 9; AX0P1 (stage 9, (h, s) symbolic): no answer at 20000 s, 26-28 GB; AX0P1s10 (stage
  10, g_1 free with a Rabinowitsch guard): no answer at 11 h, 38 GB, both primes. R1-R7 JOBS.
- M48 (round 8): g_1 promoted to a parameter, top-down elimination with monomial pivots (K59): 17 equations in 3
  unknowns. Outcome: lines s = 1, s = 2, h = 1 and the guard locus h = 0 at 65521 and 65519; census at p = 101-113
  (27,924 points, no hit); C10SYM chart Q = 0 `[1]` for all (h, s, g_1) with h s g_1 != 0 (h = 0 separately) at both
  primes (46 min, 15 GB each; both checked); chart Q != 0 (AN; 17 equations + guard, 7 variables): NO ANSWER at 65521
  at msolve's 84000 s cap (32 threads, -m 300, -l 44; F4 at degree 21 with about 9000 pairs pending, matrix 366786 x
  756447, 46 GB; request M48/C10SYM). It was the brief's one symbolic job: not resubmitted, 65519 not run. All CLAIM
  (M48 REVIEW verdicts 4-9, Addendum 2026-11-20). Stage 9 fails on a curve in (h, s) (K7).
  `swarm/M48/REVIEW.md`.
- M97 (round 11, target lane on Z_0, I82): in M40's model at g = 0 the whole statement mod 65521 and 65519 (chart AN
  of M48's model included): F1..F4 vanish at every stage-10 jet and at g = 0 see only the stage-9 jet, so Z_0's `[1]`
  (core + F1 + F2, (h, s) symbolic, five unknowns squared, about 2 h and 125 GiB at 32 threads; the DRL forms died at
  128 GB) and "no stage-9 jet on h = 0" decide it ([[ea4faafd|(AX0)(i)]], CLAIM entry). Scope: kappa_6 != 0 for
  g_1 != 0 (an identity, numerical then, exact since 26 Nov: `swarm/M106/REVIEW.md` verdict 10); the models agree on
  slices only. `swarm/M97/REVIEW.md` verdicts 1, 2, 4.
- M106 (round 11, prior-art check of R11 I96, no lane): M48's model-J chart AN with (h, s, g_1) symbolic (C10SYM's
  input) in a weighted order: unknowns (k3v1, k3v3, k4v4) -> powers (3, 2, 4), guard zg0 -> zg0^16; msolve master,
  4 threads: `[1]` at 65521 and 65519 in 3.5 min / 4.1 GB each on the workstation; chart B in the same weighting in
  13 s. With M48's h = 0 core this decides the whole statement mod both primes in model J, A0's own model
  ([[ec049f39|(AX0)(i), chart Q != 0, all (h, s, g_1)]], [[ea4faafd|(AX0)(i)]], CLAIM). g = 8 and 32 did not fit
  4.8 GB at the volume. `swarm/M106/PRIOR_ART.md` Sec. 0, 4-5.
- Referee of M106 (26 Nov): reran all four decisive charts on the committed qslib (hashes and F4 counts identical), and
  chart AN again with an own Kummer writer and msolve run directly; reran h = 0 at 65519 (`[1]` in 26 s); the stage-9
  volume control (must be non-unit) unfinished at 2.6 GB in both forms. `swarm/M106/REVIEW.md` verdicts 1-7.
- M107 (round 11 prior-art check of R11 I101; launched X47): model J's core over Q (17 rows, small denominators, equal
  to M48's mod-p core) and the first boundary inventory of the lift at 65521: jet infinity and the s-edge closed exactly
  (finished and accepted in X47's review, [[d4dedf66|Strata of the one-prime lift of (AX0)(i) at 65521 (X47)]]); edge
  orders h 6, s 4, g_1 2 with D != 1 on the g_1-edge; every row vanishes on h = s = 0; the h-edge and the corners
  unfinished at 2 GB; Singular std over Q on one line unfinished at 560 s (mod p 3.8 s). Stopped: brief written
  (CLAIM measurements, one prime). `swarm/M107/PRIOR_ART.md`, `REVIEW.md`.
- X47 (round 11, target lane, Codex, Astra then gpt-6.2-sol, R11 I101; brief of the prior-art check M107): over Q in model J.
  Piece B (h = 0): guard equation, z-pivots and the sign parity t = s^2 reduce M48's native core to the z-line; two
  K65 certificates (BPLANE, 192 primes, 5 min) and an exact gcd of six linear factors, each fibre closed over Q:
  proved ([[23824c47|(AX0)(i) on h = 0 over Q (X47)]]). Piece A (h s g_1 != 0): a Cramer circuit for g_1^2 (1769-square
  minor, 77 exact left relations in Q[h, s], 71 s) confines every jet to D(h, s) = 0, D not expanded
  ([[6957894c|(AX0)(i) off the curve D(h, s) = 0 over Q (X47)]]). One-prime lift at 65521: jet infinity over the
  torus, the bounded s-edge, the bounded h-edge (order 4 on the simple-root open via a complete-intersection T2, both
  pivot walls via the integral ratio P/h and relative T1, the graph at z = 1/24 by a Jacobian) and the rank-two
  g_1-edge sheet closed ([[d4dedf66|Strata of the one-prime lift of (AX0)(i) at 65521 (X47)]]); the integral torus
  rests on the mod-p UNIT. Stopped (end of context): the g_1-edge at rank drop and with k3v3 a unit, the h,s and other
  guard corners, parameter poles, mixed jet infinity; partial fans unrefereed. Failed variants: uniform h^3 on the
  strict chart (HSTRICT3: normal form h^3), the h^3 colon (timeouts at 1200 s and 7200 s), HREG4FLAT (466-element
  reconstruction, no candidate at 7936 bits), HWALL2's z = 1/24 input (misguarded by a shadowing loop). All checks
  rerun by the referee. K67, K84, K93; `swarm/X47/result.md`, `theorem.md`, `swarm/X47/REVIEW.md`.
- M108 (round 11 prior-art check of R11 I106, no lane): shrink D(h, s) = 0 by more Cramer circuits and close the
  rest by K67. Outcome (mod 65521 on h = 3, 5): every g_1^2 circuit vanishes on the order-jump curves C_V (X47's
  g_1-edge rank drop) and C_13, forced by the eliminant (I : g_1^2) ∩ F_p[s]; g_1^3 circuits lifted at a point of C_V
  avoid them in den but not in det M, which also keeps s = -h; deg det M(3, s) >= 2600. Stopped: walled as posed;
  exact route about 10 % at thousands of core-h (K67; heuristic). Scope: two lines, seven circuits, one prime.
  `swarm/M108/PRIOR_ART.md`, `REVIEW.md`.
- X49 (round 11, gated structural lane, Codex, gpt-6.2-sol, R11 I107; brief of its prior-art check; two turns): the lift's open
  strata at 65521. (h, s) corner in M48's raw coordinates: level-8 quotient coordinates (the planned s = 0 graph fails
  on k8v1 != 0), then guarded projections P_L (levels >= L eliminated by monomial pivots) and chains of graph
  comparisons close raw levels 3-6 integral with any higher poles and a single k4v0 pole of any order
  ([[0e37d935|Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49, continuation)]]); only z
  unbounded in the core and v4-maximal first poles at levels 4-5 by initial forms, in outline
  ([[3618a90b|Single-direction poles at the raw (h, s) corner by initial forms (X49)]]). Stopped (the user's re-gate on
  the earlier poles, 27 Nov 14:08-14:44, did not pass): wherever two or more raw directions are unbounded (v0/v1/v2
  first poles at levels 4-5, simultaneous poles, the k3v0 pole over z = 1/8, x or w unbounded, mixed core infinity:
  156 occupied cones) the necessary systems stay positive-dimensional after one or two strict steps; levels 3-5
  integral with a level-6 pole leaves 10 + 30 exact centres of rank 13 of 14 with an s-tangent (the lane's closure of
  the 10 was an evaluation error, REVIEW_2 Errors 1). g_1-edge (first turn): Gamma_V confined to at most 60 residue
  h-values at quadratic order, the eight multiplier centres exact over Q with positive-dimensional direction schemes,
  the z-unit residues located; no T2, nothing closed there. Scope: one prime, raw coordinates of model J; the other
  guard corners, parameter poles and mixed infinity with a non-unit parameter untouched. K93; `swarm/X49/result_1.md`,
  `result.md`, `earlier.md`, `theorem.md`, `swarm/X49/REVIEW.md`, `REVIEW_2.md`.
- X50 (round 11, structural lane, Codex, gpt-6.2-sol, the user's request): one principle behind the lift at one prime
  (M83-M86, X45, X47, X48). Outcome: the exact local condition, q off V(I : (p theta)^oo), with its number-field
  converse ([[029cccaf|Valuative lift criterion: characteristic-0 centres above p are the points of V(I : (p theta)^oo)
  (X50)]], ACCEPTED, textbook algebra). The other outcomes are the sharp (T2) test, the order-two coefficient formula,
  the divided-minor common-row lemma, a shorter proof of M85's Lemma E, and a decision procedure for X48's and X49's
  strata (consistent with both lanes). Stopped: deliverables met, no runs. Scope: method only, no stratum closed.
  `swarm/X50/principle.md`, `procedure.md`, `swarm/X50/REVIEW.md` (verdicts 1-18).
- X53 (round 11, review lane, Codex, gpt-6.2-sol, the user's request): the backbone of the main implications. For (AX0)(i):
  at a strict-extremum (nested) axis a simple zero forces h != s (rank-one Hessian), so the physical Theorem A0 needs
  (i) only on real h != s, with a C^1 witness. Stopped: review done, no runs. Scope: no open case decided (D(h, s) is
  not expanded; R11 I109). `swarm/X53/backbone.md` Sec. 4, `swarm/X53/REVIEW.md` verdicts 3, 5.
- X56 (round 11, prior-art check of R11 I112, Codex, gpt-6.2-sol; no lane, the user): a Cramer circuit of the raw rows
  with h, s as coefficients for a target s^m g_1^k, whose det would be a unit at the corner. Outcome: impossible as
  posed: s^m cancels in Cramer's rule, so det g_1^k lies in the ideal, and the exact s = 0 graph (all h) forces s | det
  for every support ([[c1729b41|The s = 0 graph forces s into every (AX0)(i) Cramer determinant (X56)]], proved; the
  corner Jacobian rank 16 along the graph also over Q). A standard basis modulo (h, s)^3 did not finish in 220 s.
  Held, not launched: a guard-cleared corner certificate u(h, s)(h s g_1)^N in I with u(0, 0) != 0 (strip certified
  h^a s^b from a raw det, or guard-divided columns); first test if reopened: on one raw circuit mod p, orders on lines
  s = c, h = c and through the origin (u(0, 0) != 0 iff the origin order is a + b); heuristic odds 10-20 %; Theorem
  A0 stays low-odds even then. `swarm/X56/PRIOR_ART.md`, `MISSION.md`, `swarm/X56/REVIEW.md` verdicts 1-9.
- Over Q: what is left is piece A over the curve D(h, s) = 0 (X47); the lift's open strata: `missing` of ea4faafd. Both
  routes stop at the corner h = s = 0: more Cramer circuits (R11 I106) are walled there (every det vanishes to high
  order at the corner, M108), and the lift at 65521 (R11 I107) stopped there (X49: no step for several unbounded raw
  directions). A raw circuit cannot be a unit there either (X56): what is open is a guard-cleared corner certificate
  (held, `swarm/X56/MISSION.md`) or another idea. The certificate exists if piece A holds (1 is then in (I : (h s
  g_1)^oo)); its size is the question.

## (AX_p), pressure, stage 10-11, parameters (h^, g0, c0, p0) and s0

Statement: [[5120c321|(AX_p)]]; [[190c9e49|Theorem A_p]] needs it; it contains vacuum (AX), so (i) waits for (AX)(i).

- X32, X36 (round 4): invariant MHS model on the line; (B_p) false below stage 9 and vacuum-form (R*_p) false at stage
  14 (exact): with pressure the conclusion is axisymmetry (K10).
- M35 (round 7): Lemma F_p; slices and lines. Stopped: (i), (ii-a) need stage 11 (two isolated points for (i), three
  slices for (ii-a)); (ii-b) stage 10 on four lines, stage 9 fails at 16 p0; AXPiibS (four parameters, stage 9)
  cancelled (cannot be `[1]`); the slice h^ = 0 of (ii-a) at stage 11: no answer in 6 h at both primes. K6, K7.
- M47 (round 8): coordinates h^, c0 (K61): (ii-b) and chart B of (ii-a) on whole (c0, p0)-planes at seven (h^, g0);
  interpolated four-parameter export (K62, G4: CHECK OK): (ii-b) s1 = 0 and chart ni3 for all four parameters off
  g0 (16h^ + g0) at two primes; chart nr3 of (ii-b) and chart B of (ii-a): no answer at 7200 s (F4 degree 16 / 20,
  31-57 GB); PB: chart B on an h^-line `[1]` (179 s, 11.6 GB), on the (h^, g0)-plane no answer (71 GB, 10000 s,
  degree 16); G4G (guard loci as three-parameter statements, two primes): (ii-b) and chart B on h^ = 0, (ii-b) on
  32h^ + g0 = 0 off three curves of chart nr3 (one p0-line on each: `[1]`); on 16h^ + g0 = 0 s1 and chart B no answer
  at 3000 s; I11s, I11c ((i) at stage 11 on an s0-line and a c0-line): no answer at 20000 s (36-103 GB). G4 and G4G
  checked (CLAIM, `swarm/M47/REVIEW.md` Addendum 2026-11-21), I11 a job-log reading; PB graded in verdict 8 (chart B
  on the h^-line, CLAIM, one prime). `swarm/M47/`; `rounds/R8/cluster_out/M47_*`.
- M100 (round 11): an expected-dimension count of the even sector (pcross over dual numbers; K92). Stopped: answered,
  no solver run. (i) and (ii-a) are expected empty from stage 11 (margins 6, 8), (ii-b) from stage 10 (margin 1 after
  the forced s1 = 0); stage-10 failures of (i) are expected over every parameter point. The count was pessimistic for
  chart B at stage 10 (planes and h^ = 0 clean; unexplained). Untested: the (ii-a) first target at stage 10 (R11 I89),
  a stage-11 (ii-a) generator without the level-10 rows (I90). The odd sector has no pressure engine (about 1000-1200
  lines). Scope: counts CLAIM at stages 4-14, the reading heuristic ([[028c727c|(AX_p) expected-dimension count, even
  sector (M100)]]). `swarm/M100/result.md`, `swarm/M100/REVIEW.md`.
- X46 (round 11, prior-art check, no lane; R11 I102): M96's re-centring container ported to pressure. Stopped: walled
  for its payoff by a count. The odd sector keeps vacuum's shape ([[67e22ac9|Odd sector of the pressure jet system at
  the crossing has vacuum's shape (X46 check)]], accepted in outline), the tails p1, l1, p2, l2 make the stage-9
  container dominant, and stage 10's odd cokernel is >= 7 against five parameters (expected empty; >= 10 by X52's top
  block, K10). The tails absorb the stage-10 obstructions 5 -> 4 -> 0 (CLAIM, three primes). The referee found the
  pressure Lemma 1 in vacuum form ([[6770bf8b|Velocity of the odd second jet with pressure: M40's Lemma 1 in vacuum form
  (X46 referee)]], exact, one engine): v^p != 0 on (i)'s scope. Untested: the pressure odd ranks (generic Pi10^p = 0 is
  the open condition); Theorem 2_p not written. Scope: (i), (ii-a) first target; heuristic (K10).
  `swarm/X46/PRIOR_ART.md`, `swarm/X46/REVIEW.md`.
- X53 (round 11, review lane): the physical scope of Theorem A_p: (AX_p) is needed only for p0 != 0 on the elliptic
  region g0 (g0 - 4h^ + 4s0) > 0 (g0 (g0 - 4h^) > 0 for (ii)), each part at its own stage ([[4b2a142b|Scope of (AX_p)
  in Theorem A_p: the elliptic pressure region (X53)]], accepted in outline). Stopped: review done, no runs. Not done:
  M35 Prop. 1 to proof level (R11 I110). `swarm/X53/REVIEW.md` verdict 6.
- Not covered at all: W = 0 crossings and C(p_axis) = 0 with pressure. Over Q: nothing.

## (AXG'_10), (AXG_10), (A*_10): axis points without stellarator symmetry, stage 10

Statement: Theorem G needs [[1da07e86|(AXG'_L)]] (jets with strain and (P, u11) != 0), whose scope contains no
half-turn-invariant jet, so it does not contain (AX)(i) (M32 Remark 2); [[2d14d9a0|(AXG_10)]] is (AX)(i) plus the
non-invariant jets with P = u11 = 0 plus (AXG'_10) (M66 REVIEW verdict 12). [[d9e8e3c6|Theorem G*]] with weight 1
needs [[2a32ce71|(A*_L)]], whose invariant part is (AX)(i); with an odd weight
([[a9af98f1|Theorem G* with an odd weight]]) its hypothesis [[58ff8e19|(A^a_L) (odd weight)]] has no invariant jet.
For arcs only curves of jets with strain must be excluded ([[313adedb|Theorem G for curves of jets (M66 Prop. Z)]],
from [[af717400|(AXG'_L) for curves (M66 Prop. Z)]]). K5.

- M32 (round 7): Theorem G from (AXG'_L); slices G9c-e `[1]` at stage 9 (fixed rational second jets). Missed Y' (K20).
- M36 (round 7): (AXG'_9) FALSE (certified real stage-9 jets with strain, a real 3-fold Y'); none of 186 sampled real
  points of Y' extends to stage 10 (float). K5, K21.
- M37 (round 7): Theorem G* from (A*_L); Lemma H, Prop. T / F; Y' fails the tangency test at 44 real jets (float);
  (A*_9) false. referee_round3 M37.
- TS10e (both primes), TS9e (round 7, 2-parameter slices meeting Y', plain msolve): no answer in 22 h at 149-261 GB;
  TS10h, BS10 cancelled 19 Nov. R8 JOBS.
- M66 (round 9, exploration): the stage-10 structure at general axis jets: the invariant obstruction with complex
  constants (pivots W0, sigma, eta, sigma eta; 14 functionals; stage L+1 = the xi-prolongation of stage L;
  [[c437be02|General re-centring identity at axis-type jets (M66)]], [[eed8cb38|Stage-10 obstruction at general
  axis-type jets: nine directions, complex pivots, 14 functionals (M66)]]); exact non-extension at M36's two certified
  jets ([[cdb49a21|The 6-jets of M36's certified real stage-9 jets do not extend to stage 10 (M66)]]); float: every
  graded piece fails at 25 non-invariant jets, Y'-type branches leave the invariant family at three real points of H,
  2 of M36's 21 samples connect to H. Stopped: no reduction of (AXG'_10) to a small statement, no sign (odd
  functionals change sign under the half-turn); the non-invariant real components have no exact or certified
  description. Scope: W0 sigma eta != 0, strata at points. `swarm/M66/result.md`, `swarm/M66/REVIEW.md`.
- X55 (round 11, review lane): the real geometry of G, Prop. Z and G*. Prop. Z's input = finite second-jet image of
  E_L (Nash cells); false at stage <= 9 ([[395fa4f1|(AXG'_9) for curves]]: rank 3 of the second jet and of
  (c, x~, y~) at M36's two jets, exact, two engines), so fixing c alone does not help at stage 9. Closed-axis
  variants of G*: weight a(c) per axis, two-parameter weights, the guarded weight (P~^2 + s1~^2) keeping the maximum
  in E_L and, with |eta|^2, in M66's regular chart; P = T = 0 on a closed axis forces ellipticity and reduces to M23
  Lemma 5 (in outline). Stopped: no stage-10 test run; no global description of Y'. Scope: two points; implications
  for closed axes. `swarm/X55/realgeom.md`, `swarm/X55/REVIEW.md`; I113.
- Not tried: M60's weighted F4 (K70) on these slices, locally first.
- Leads: `rounds/R9/IDEAS.md` I31 (certify the pitchfork; Y' from H), I32 (certified boxes of Y' with the odd weight),
  I33 (the odd constant-coefficient towers as a filter); guards W0, u11^2 + s2^2, P^2 + h^2 for any exact run.

## Q5: the general case far from symmetry (a real stage-10 jet with strain at a point of U)

Statement: [[b4e9106f|Q5. General case far from symmetry]] (vacuum class (b) on U; MHS: stage 11). K4 lists the
routes; none decided.

- Exact routes (rounds 3-5): M18 (stage 10 on the rank-two stratum; Delta(u.grad F) lemma), X13 (exact elimination:
  computational impasse; one input set misread, K39), M21 (strain form, finite type; core at levels 3-5 undecided),
  M20 (frames, Cartan-Kähler: normal forms, no decision), X16 (non-isometric groups, K16), M28 (curves, EDS, strata,
  torus identities: Theorems Q, K2; Newton form untested as a jet engine), M4 / P2 (integral identities, K15).
- Near symmetry: X15, X17-X20, X22-X26 (rigidity, K1); the tail branch (X15) shows non-symmetry must be read from the
  low part of the jet (K2).
- Numerical searches: M15, M16, X3, X5, X11, X12, M19: undecided, drift to the degenerate loci (K25). M38 + MS10a,
  MS10u, MS10w (round 7-8: about 370k walled multistart runs): no zero; Good-Turing coverage about 40 % of the basin
  mass for MS10a (f1/n 0.60), about 47 % for MS10u (0.53; another landscape, no plant reached), about 24 % for MS10w
  (0.76); 5 of 20 isolated plants never hit, so isolated zeros are not excluded (K24).
- MHS far from symmetry: X24 (strain form, finite type on an open patch, 29-parameter stage-10 core saved,
  undecided); X33 (exact rank stratification; two slices `[1]` mod 2 primes; the off-L stage-10 lift OOM at 256 GB on
  the cluster at F4 degree 9, Q lifts of the slices timed out). R1-R7 JOBS (X33, X34 rows).
- One torus: M45, linearised one-torus test at Solov'ev tori: not a route (K48).

## Degenerate-axis cases (Q3) and the finite statements of Theorem B

Statement: [[1c24dc9b|Q3. Crossing with W = 0]], [[17156c4e|(AX0_M), M = 3..5]], [[946b76e8|(AX0_2)]], and the
inputs (P_G), (U), (S), (S0), (R*) of [[0aaac2d6|Theorem B]].

- Theorem B's (P_G), (U), (S), (S0), (R*) (rounds 4-5: M22, M24, M25, M26, M27, X27, X29): slices and one-parameter
  results; M25 G1, G2, Z1, ZE, U3 and M26 S0 jobs mostly OOM or no answer. Superseded where W has a zero of order
  <= 5 on the line by Lemma F0^(M) (M34) and (AX0_M).
- (AX0_M), M = 3..5: slices only (M34); M58 (round 8) not launched, its prior-art check judged the value low.
- (AX0_2) at h = 0 (outside Theorem A0^(2)); a second symbolic engine for (AX0_2) (agreement only on slices mod p).
- X53 (round 11, review lane): regularity hypotheses of Theorem B: a C^1 witness and an axis that is only a strict
  extremum set (no regular levels, no parity) suffice ([[e3a277c0|C^1 normalised vacuum witnesses are analytic where W
  is not the zero germ (X53)]], [[a3061058|W is not the zero germ near a strict-extremum closed axis (X53; extends M26
  Lemma 21)]], ACCEPTED); the finite inputs are unchanged. `swarm/X53/REVIEW.md` verdicts 1-3.
- Not covered: W-zeros of order >= 6, h(x0) = 0 with M >= 2, g == 0 on the line, W = 0 on the line near x0. A
  statement for all M is impossible (helicoid fields, M34). K6.

## Q6: exceptional symmetric data

- X17 (Exc non-empty; translation exceptions rigid; rotational exception open), X19 (k^2 = 1/11 rigid; k^2 = 1 open in
  two directions), X22 (k^2 = 1 log / P2 closed; Gaussian pressure seed rigid; hyperboloidal pressure seed open), X20
  (pressure exceptions exist; second-order obstruction), X23 (separable and multipole axisymmetric vacuum profiles
  non-exceptional), X25 (Solov'ev family rigid), X26 (exceptions inside E113 = 0). Open: equilibria with nested tori
  inside E113 = 0, isodynamic seeds, X22's hyperboloidal seed. K1; referee_round3 X17-X26.

## Q7, Q8: finite trigonometric degree >= 3; closed non-planar axes at third order (vacuum)

- Q7: M28 Theorems Q, K2 (orbits on parallel planes or spheres; trigonometric degree <= 2 => axisymmetric). Degree
  >= 3 not attempted since.
- Q8, near-axis: L1, M5, M13 (QA / QH floors scale with the radius: Garren-Boozer, K11); M3, M10 (nearly circular
  axes, fourth order); X8 (vacuum tower about a stellarator-symmetric 3D closed axis, one QA basin, nfp = 2: second
  order solved to 3.6e-11; third order NOT solved, a resolved positive local residual 4.6e-6 with the axis amplitude
  free; fourth order unresolved; numerical CLAIMs, `swarm/X8/result.md`); X28 (axis hierarchy; eta = -1
  exclusions); X30, X35 (mode-2 theorems over Q, all eta; toric reduction); M23 (vacuum third order = a flow on 7
  numbers; closed axes pass third order with pressure; fourth iff F4 = D4 = 0; fifth fails numerically); X31 (M23's
  axes certified; both explicit families fail fifth order; V2: at a stellarator-symmetric point with kappa(0) = nu = 1,
  T(0) = 0 only the helix, exact). Open: vacuum third order on closed axes (periodic orbits of M23's flow; a local
  decision needs Taylor order 15-20, M23); a structural argument at order >= 4. Proposed, not run: S1's P1 (R10 I53),
  the stellarator-symmetric version as symmetric periodic orbits through Fix(R), with the question whether
  periodicity forces sigma'(phi0) = 0 (then (AX)(i) would not be needed for Boozer fields); referee's assessment in
  `swarm/S1/REVIEW.md` (Open ends).

## Q9: cases outside every theorem

- Degenerate axis with u.B = 0; class (c) away from certified seeds (M12 Theorem C, X2); non-analytic fields (C8);
  shells without axis; zero-field axis (C1); flat or rank-zero cores. Gaps of the closed degenerate branches: K17.
  Zero parallel current (J.B = 0) not pursued (the user, 13 Nov).

## (W) on closed-line surfaces (side question; not the Boozer form)

- L2 (branch found in (W)), M7 (order-by-order solver; planar S4 "floor" not converged, K24), X1, X14 (finite
  closed-line zeros certified, no periodic axis), M44 (exact (W)-only example not found; the straight-axis corner with
  B_phi = 0 obstructed at r^5, K50). Open: g'g'' != 0 throughout, constant B0, B_phi != 0 bases, leading terms A0 = 0
  or m >= 2, the branch at finite c_a. K12.

## Constructions: an exact non-symmetric QS equilibrium

- Round 1 (C1-C8): zero-field axis, J.B = 0, |B| constant on closed lines, u first, ansatz brute force, flat metric,
  vacuum / force-free, non-analytic and glued: only symmetric, isodynamic or open-line solutions (K13, K17). Published
  families (Landreman, Issan et al., López, Sengupta, GLT) fail in (B) and in (W) (K13). Optimised fields stall at the
  near-axis floor (L1, M5, M13; K11). M44 (round 8): no (W)-only example (K50).

## Trust base of the exact (AX) and (AX0) results

- Inputs accepted only in outline until round 10: M25's line system (Lemma 1, Props. 2, 4, 5); qexp's Fact E. Earlier
  checks: K38 Cartesian residuals (M35), M50's second engine (K57), M54's `engine2_slice.py`.
- M62 (round 9): harmonised pivot labels, then polynomial identities file against file (K57). Stopped: done, exact,
  two checkers: CORE10 = e50 + M50's elimination; qexp's exports behind M43 Prop. 1, M31 Theorem 1 (charts A-D2), M54,
  X37 (plane, h0 = 0), M52's split core, M53 (g0 = 6), M57 equal e50's. Scope: the exporter link only (shared model,
  formulas, python-flint; reductions after the export not checked). `swarm/M62/REVIEW.md` verdicts 1-4.
- M71 (round 10): M25 read to proof level where Theorem 1 uses it; 7a77245e split (the user, 22 Nov). Stopped: done.
  [[0daabb1d|M25's line system: the part Theorem 1 uses (M71)]] ACCEPTED: Lemma 1; the harmonic expansion and gauge;
  Lemma 3 off shell with a hand proof of (b); (L13) an exact symbolic identity in an independent Cartesian engine
  (all jets of stage <= 7, multipliers exactly powers of k, g as M27 states; a harmless extra factor (a + i)).
  [[8da8c3b8|qexp]]: Fact E's necessity and Fact E in full proved for every call (principal symbol 4 g0 d_y^4; pivots
  rational x g0). Theorem 1 and Theorems A0, A0^(2), A0^(M) ACCEPTED as implications (M22 Prop. 2 read as M26 Prop.
  base). Scope left: [[e3024e53|M25's line system: the rest]] (Prop. 2 (ii), the Count, `linesys.py`, Theorem L; in
  outline). `swarm/M71/REVIEW.md` verdicts 6, 9, 11-14.
- Still at sample points: M35's adapted-variable engine with X29's exporter + M34's driver
  ([[dbdb7d35|X29's exporter with M34's driver]]), the (AX0) exporter link (R10 IDEAS I14); M35's pressure line
  system [[992e4afc|M35's line system with pressure]] (R10 IDEAS I35). `rounds/R8/RESULTS.md` Sec. 3.

## Closed finite statements: how they were closed (templates for the open ones)

- (AX)(ii-b), all g0 != 0: M31 Theorem 1 (SLP certificates, two checkers) + M54 on 16h0 + g0 = 0 (K65 line
  certificates after a reduction certificate). K23, K65.
- (AX)(ii-a) second target, all g0 != 0: X37's chart B (K43) + M57 (three bivariate certificates + Lemma C, K67).
- (AX0)(ii), all h: M55 (chain of four line certificates, link 1 on the cluster; K65).
- (AX0_2), all h != 0: M53 ((ii), chain of six line certificates) + M59 ((i), three bivariate certificates, C7
  stripped, Lemma C; K67).
