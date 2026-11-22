Last updated 2026-11-22 09:45 by the orchestrator (Claude Opus 5.5): the referee's corrections applied

# Round 9: what we understand now

Grades in the words of `rules/COMMON.md`, quoted from the REVIEW verdicts named ("v6" = verdict 6 of that lane's
`swarm/<ID>/REVIEW.md`); "mod p" names its primes; a result on a plane, line or sample is not a result for all
parameters. Facts by 8-hex id (`swarm/sw facts show <id>`); I.., U.. are entries of `rounds/R9/IDEAS.md` (one carried
over keeps its number in `rounds/R10/IDEAS.md`); K.. are lessons (`knowledge/INDEX.md`). Sources read at commit
85ff841 (22 Nov). M61 is paused: its cluster answer (request M61/IIA10W) and its referee are pending, and nothing
below rests on it.

**In one paragraph.** Round 9 decided no finite statement for all parameters; its lanes were mostly explorations, and
what changed is the understanding. (1) Theorem 1 asks less than it seemed: (AX) at any finite stage, per part and per
point, or its analytic version, and (i) only on the elliptic region D_ell. (2) The obstruction is explicit: stage L+1 is
the prolongation of stage L along the re-centring field at every axis-type jet; at stage 10 that is five named
functionals on the 3-dimensional stage-9 cover at invariant jets, and fourteen, with complex constants, at general jets.
(3) None of this decides (i): six exploration lanes found meaning and counts but no route, and reality adds no mechanism
(heuristic as a general statement, M65 v11); (i) remains "five functions on a 3-fold have no common zero" (K71, K66).
(4) One plane of (i), h0 = 3 with g0 s0 != 0, was decided mod 2147483647 and 2147483629 (CLAIM; at stage 11, by line
certificates interpolated to plane certificates, the residual conic closed by weighted F4), and CORE10 now equals an
independent core exactly. (5) Theorem G never needed (AX)(i).

## 1. Theorem 1, and what a nonexistence proof for an elliptic axis still needs

**Implication.** Theorem 1 is now [c288533e] (supersedes 80cae07b). Its hypothesis is (AX) at finite stages [71997388]:
each part at some finite stage, which may depend on the part and on the real parameter point; the analytic version
suffices too, but analytic (i) alone does not ((ii-a), (ii-b) stay) (X40 v13, ACCEPTED as an implication; v11). Proved
in outline overall, on M25's line system (accepted in outline). **Scope** [6394de0d] (M65 v1: the scope argument
ACCEPTED; on Theorem 1's footing, so proved in outline overall, as Theorem 1): (i) is needed only on D_ell = {g s != 0,
g (g - 4h + 4s) > 0}, two open convex wedges up to sign; (ii-a), (ii-b) only on g (g - 4h) > 0. This drops the
hyperbolic region and the plane v = g - 4h + 4s = 0, which holds (1, -2, 3/2), the only point where (i) is exact over Q;
it removes no open special locus of (i) (note at 6394de0d). Drafter's check for (ii), verified by the referee of this
record: g (g - 4h) is g^2 on h0 = 0 and 3 g^2 / 2 on 8h0 + g0 = 0, so for g0 != 0 both guard lines of the (ii-a) first
target lie wholly in g (g - 4h) > 0: the scope relieves nothing there.

Status against `rounds/R8/RESULTS.md` Sec. 3:

| R8 row | Item | After round 9 |
|---|---|---|
| 1 | M25's line system | accepted in outline [7a77245e]; unchanged |
| 2, 8 | qexp, CORE10, generic validity of (i) | Fact E still in outline [8da8c3b8]; the qexp exports read by the exact facts of (AX)'s parts equal e50's (the eight calls of M62 v4; X37's stage-9 conditional on g0 = -8h0 [11bdaf28] was not compared), and CORE10 equals e50's core, exactly (M62 v1-v4, ACCEPTED, two checkers) [73a41666, 4031ca90]: the sampled link of [fc3ae9bc] is closed |
| 3, 4 | (ii-b); (ii-a) second target | exact over Q [cefabb8d, dc3f3ff7]; unchanged |
| 5 | first target, h0 g0 (8h0 + g0) != 0 | chart L = 0: the plane mod 65521, 65519 (CLAIM, M52 v6) [ae723db4]; chart L != 0: line h0 = 1 at both primes [621bd608], six points mod 65521 [b9112a7a]; plane chart AN: no answer at 65521, the 65519 run cancelled after 12 h (M52 v9) |
| 6 | first target, h0 = 0 | CLAIM mod 65521, 32003, 65519; the stage-9 eliminant's roots equal the census hits at 229, 251 (M52 Addendum A2, A4) [dc3541db] |
| 7 | first target, 8h0 + g0 = 0 | CLAIM mod 65521, 32009 (M27's engine) and mod 65521, 65519 (X37's chart) (M52 v13) [c4655d1a] |
| 9 | (i), all parameters | plane h0 = 3 at stage 11 mod 2147483647, 2147483629 (CLAIM, X38 v11) [97c10cc1], a part of [f785685f]; lines (3, 6, t), (3, -12, t) at stage 10, same primes (CLAIM, X38 v8) [7773d0ac]; earlier lines and census unchanged |
| 10 | (i) on h0 = 0 | census only [344bb284]; it meets D_ell where g (g + 4s) > 0 (M65 v1) |
| 11 | over Q | unchanged; (i)'s one exact point lies outside D_ell |

**Still open for the elliptic case**, in this scope:
- (i) on Z ∩ D_ell at some finite stage, Z the inexplicit exceptional set of generic validity [f785685f]. Decided mod p
  so far (CLAIM, two primes each: 65521 and 65519 for 0ffe66e9 and 1de2d8ff, 2147483647 and 2147483629 for X38's): one
  plane (stage 11, [97c10cc1]) and seven lines [0ffe66e9, 1de2d8ff, 7773d0ac]; no plane at stage 10 [73f54d5f].
- The first target of (ii-a) mod p on chart L != 0 off h0 = 1 [b9112a7a]; mod 65521 and mod 65519 every other piece
  is decided (M52 v14, Addendum A6).
- Over Q: (i) beyond generic validity; the first target beyond M31's slices.
- The trust base: M25's line system and qexp's Fact E, both in outline.

Even complete, this covers only vacuum, stellarator-symmetric fields with an elliptic axis (`rounds/R8/RESULTS.md`
Sec. 3, first paragraph).

**Other theorems.**
- Theorem G [6493f896] needs (AXG'_L) [1da07e86], whose scope (S != 0, (P, u11) != 0) holds no invariant jet: (AX)(i) is
  not an input (M66 v12; K5 corrected). At stage 10 the 6-jets of M36's two certified real stage-9 jets do not extend
  [cdb49a21] (exact, ACCEPTED, v6), the first exact stage-10 statement on Y'; (AXG'_10) holds near every invariant
  stage-9 jet with h g s != 0 that does not extend, not uniformly (v8, ACCEPTED (proved)) [1be56361]; for arcs only
  real-analytic curves of jets matter (M66 Prop. Z, v13, ACCEPTED (proved); a weakening of M37's T.2). Theorem G* as
  stated contains (AX)(i) through (A*_L) [2a32ce71]; with a weight odd under the half-turn its input (A^a_L) does not
  (v12: the implication ACCEPTED (proved); a note at d9e8e3c6, not a fact).
- Theorem A0: (AX0)(i) chart Q = 0 is CLAIM mod 65521, 65519 [43c16443]; chart Q != 0 gave no answer at 65521, the
  brief's one symbolic job (M48 Addendum A1-A3) [ea4faafd]. `swarm/M34/theorem.md` still states (AX0) at stage 9.
- Theorem A_p: M47's four-parameter runs (G4, G4G) are refereed: CLAIM mod 65521, 32009 on the pieces of [c3077840,
  f5c137b1] (M47 Addendum G2-G4); chart nr3 of (ii-b) and chart B for all four parameters are open [5120c321].

R8 Sec. 6, item by item: 1 settled (M52's and M48's chart AN gave no answer at 65521, M52's 65519 run was cancelled
after 12 h and M48's was not submitted; M52 and the job-log readings CEN3, AXP2b, G4, G4G, C10SYM at 65519 refereed,
above); 2 one plane, at stage 11; 3 and 5 not done; 4 no answer; 6 done: the core identity (M62), CEN3's root check,
M57's and M59's reruns (477a428), an E_T point, not at a second prime but M65's certified real one (v4), which shows E_T
non-empty in characteristic 0, the purpose of that item (M40 REVIEW v8); not done: the M34 restatement, rank C = 26 at
M56's zeros; 7 unchanged.

## 2. Mechanisms: what the round learned about the structure

1. **The stage tower is a prolongation tower.** At every axis-type jet, symmetric or not, the z-type coefficients of
   the stage-(L+1) obstruction are the linearised stage-L conditions on the re-centring vector xi(y) = d_z y + a.y,
   and the z-free ones never obstruct: a jet extends one stage (after a change of its top stream coordinates) iff
   xi(y) is tangent to the stage-L variety [d23b8cb5] (invariant; M63 v1-2), [c437be02] (general; M66 v1-2), both
   proved, ACCEPTED. M40's "v in Pi" sees only the 2-jet part of xi, which is why it fails where stage 10 holds (K28).
2. **Five functionals.** At every invariant stage-9 jet with h g s != 0, the 12 invariant stage-10 conditions, affine
   on the 5-dimensional fibre and the 7 level-9 coordinates, have rank 7; the left kernel is four functionals with
   coefficients in (h, s) and one with the jet-dependent Omega / (2240 h s) [f306189d] (exact, ACCEPTED, M63 v6), from
   a block triangular in the z-exponent with pivots s, g, h, h s [584ee5f0]. This explains U1. None of CORE10's five
   informative rows is a unit on the cover (CLAIM mod 43, 47; M63 v11). So (i) is the emptiness of the common zeros
   of five explicit functions on the 3-dimensional stage-9 cover: meaning, no decision (K71).
3. **The tower at every stage (X39).** The fibre image has one canonical form for every L >= 9 [eaaacfba]; d_x lifts
   four of the five stage-10 functionals from stage 9, all five on (5h + 4s)(g - 4h + 4s) = 0 [7ba570a5]; the frozen
   tower is finitely generated over constant-coefficient operators off h = s (generators by stage 14) and not on h = s
   [97381efd] (exact, ACCEPTED, X39 v1-6). A generator count bounds no deciding stage (v9). h = s, where finite
   generation fails, is also M31's stage-9 degree-drop plane with M46's cusp escape and the plane where the transverse
   flux Hessian is scalar (v14, ACCEPTED): the three roles of U10, with no causal link known.
4. **Gauge, dictionary, pivots (M64).** M31's line model is M18's jet model in the gauge u = N/W; its residuals T and D
   obey a first-order syzygy, so half of each stage's raw rows follow from lower stages [d3987f71], which explains U6
   [383be15b]. A parameter-free dictionary maps the line unknowns to the fibre directions at stages 5-11 [892a2711], and
   every CORE10 pivot is a single 2-jet block entry times earlier pivots [cf78fbd6]: U3 explained for CORE10, the
   linear-form guards being other entries of the same block (ACCEPTED, M64 v1-5: the gauge and the syzygy proved, the
   dictionary and the pivot decomposition exact). M52's N17 is M63's Omega_0 modulo the stage-5 condition, off 8h0 + g0
   = 0 (ACCEPTED (exact), v8) [c6e4bc52]. The block entries are inhomogeneous in every weighting of (h0, g0, s0)
   (exact), and no group action is known behind the monomials (heuristic) (v10): no parameter reduction.
5. **The count model (heuristic; M64 v11-12).** Levels 1 and 3 fix the line functions and leave five free low
   unknowns; stage 9 adds five equations (square), stage 10 is the first stage with excess: five functions on a
   3-fold, margin 2 (M65 REVIEW, last section). Every stage-9 set tested has the counted dimension (CLAIM). A criterion
   from k of the five functions fails in expected dimension 3 - k (I5). The count says which stage decides, not why
   stage 10 is empty (K7; U2 partly, U12).
6. **Closure and the analytic version (X40).** Where the crossing fibre is smooth, the stage-9 family is smooth over a0
   [e6dbe69f] (proved, ACCEPTED, v1), so ordinary closure excludes no sheet; the five sampled fibres are reduced (CLAIM
   mod 65521, v2). The image jump of U11 survives on one actual stage-9 arc (one sheet over (3, 5, 7), mod 65521, v6),
   and the output-saturated limit hides Smith torsion (orders 1, 2 on that arc, v6, and on X39's (2, 3, 5) family over
   Q(a), v5) (CLAIM). Finite (i) implies analytic (i); an exclusion on the total full-jet family would give analytic
   nonexistence, one on a frozen (h, g, s) slice would not (v11, ACCEPTED).
7. **The real picture (M65).** (i) is a transversality statement over R as over C (heuristic reading, M65 v11). Inside
   D_ell, (R_A) and (R) fail at a certified real jet [45dd7b17, accd84a5, refuted; v4] that stage 10 still excludes
   [13aaadad; v5], and two triples of stage-10 rows have certified real common zeros [d3459ac5; v2] (exact, ACCEPTED).
   Reality enters Theorem 1 only through the scope D_ell (K66; heuristic as a general statement, v11).
8. **The non-symmetric case (M66).** At general axis-type jets the obstruction is the invariant one with complex
   structure constants: nine fibre directions with pivots W0, the complex strain sigma, nu = -i (sigma + 2 eta), eta
   (Hess_perp chi) and sigma eta, and 14 functionals at stage 10 [eed8cb38] (exact, ACCEPTED, v3-4). U7's factors are
   the invariant trace of one shear lambda = eta + 2 sigma (the shear law ACCEPTED (exact), v3), U9's plane that of the
   factor 5 eta + 4 sigma (exact in E_C, v4; the third-order term accepted in outline, v5): a structural home, not a
   meaning (U17). Over C the structure degenerates on the cones u11^2 + s2^2 = 0, P^2 + h^2 = 0, over R only on S = 0,
   eta = 0, W0 = 0 (M66 `result.md` Sec. 0 D; v11). At the three real points of H = {det M = 0} examined, real
   non-invariant stage-9 jets branch off the invariant family, and 2 of M36's 21 samples of Y' connect to H (numerical,
   v9-10).
9. **CORE10 equals e50's core (M62).** Given qexp's pivot labels, M50's exporter reproduces qexp's export polynomial by
   polynomial (54 of 55 rows identical, one up to the factor h0), and its elimination returns 18 of CORE10's 19 rows up
   to sign, the 19th being (2h0 - g0) times another (v1-2); the qexp exports behind the exact facts of (AX)'s parts
   equal e50's (v4; X37's stage-9 conditional [11bdaf28] not compared); the ideal a unit-pivot elimination outputs does
   not depend on the pivot rows [a4731932] (all ACCEPTED). Still shared: M25's model and formulas, python-flint, the
   elimination order (v9).
10. **X38's plane h0 = 3.** The first two-parameter piece of (i) decided mod p, at stage 11: line certificates on
    about 1420 vertical lines interpolate to plane certificates [72c2e645], resultants and a fibre lemma bound the
    common zeros of three certificate curves [91e6b7a5] (both proved, ACCEPTED), and the rest, 2317 points on the
    conic 48 g0 s0 = (g0 - 24)(g0 + 42), is closed by weighted F4 [97c10cc1] (CLAIM mod 2147483647, 2147483629, one
    exporter chain, v11; about 100 core-hours, K67). No recorded locus contains the conic (U13).
11. **The I24 census (M67: a prior-art step, no lane, not refereed).** The four rows core[5, 6, 8, 9] (span F1..F4 by
    M63 v9, CLAIM) have no common zero on the stage-9 cover at any of the 331 032 points of F_p^3 with h g s != 0 (half
    computed, the other half by the sign symmetry K55), p = 29, 31, 37, 41, 43, 47 (29 and 41 are bad primes of CORE10's
    stage-9 core); pairs: 208 hits (the control), triples: 12 isolated hits (`swarm/M67/PRIOR_ART.md`; CLAIM, census
    evidence). As the count predicts: evidence that (i) holds without the jet-dependent F5, not a proof (I24).

## 3. Surprises, and what did not work

Surprises:
- The stage of (AX) was never part of Theorem 1's proof (M27, round 3), only of its hypothesis as stated: any finite
  stage serves, per part and point (X40 v13).
- Theorem G never needed (AX)(i) (M32 Remark 2 said so); K5 and the attempts ledger had drifted to (AXG_10) and
  briefed M66 on it (M66 v12, Errors 9).
- (R_A) fails over R at a certified jet in D_ell, a probe M56's referee had rated low priority (M65 v4); and the
  scope D_ell drops the plane that holds (i)'s only exact point over Q (6394de0d).
- U7's factors and U9's plane, unexplained at invariant jets, are traces of complex quantities at general jets (Sec.
  2.8); the certificate residual on h0 = 3 is a conic (U13); the U11 jump persists on an actual stage-9 arc (one sheet,
  Sec. 2.6); h = s, M31's degree-drop and cusp-escape plane, is also where finite generation fails and the flux Hessian
  is scalar (U10).
- Four briefs carried a wrong premise that the lane or its referee corrected: X39's "six generators, formally
  integrable after stage 10" (X39 Errors 1), X38's Pade check with one projection (X38 v3), X40's "Fuchsian
  division" (X40 Errors 1), M66's "the same bottleneck as Theorem 1" (M66 Errors 9).

What did not work (scope in brackets):
- A decision route for (i) from structure: the five functionals (M63 v11), a stage-9 criterion with a small failure
  set (I5), the frozen tower (I1 partly, I15 not as posed; X39 v9-10), transport and closure off the crossing (I20;
  X40 v1, v6, v11), reality (K66), general jets (K71) [explorations; each gave meaning, none an all-parameter
  decision].
- Sign arguments: five of the six constant-coefficient stage-10 functionals at general jets cannot be definite by
  symmetry, the sixth takes both signs [numerical, M66 v7]; no sign over R on D_ell (K66).
- Direct F4 on symbolic charts: M52's chart AN of (ii-a) on the (h0, g0)-plane [84000 s, 75 GB, 65521; M52 v9] and M48's
  chart AN of (AX0)(i) in all three parameters (h, s, g_1) [84000 s, 46 GB, 65521; M48 Addendum A1]: no answer; CORE10
  on X38's conic: no answer in 90 s [a gate, not a negative; X38 v14].

## 4. Open ends

- Elliptic case: [f785685f] (I3, I18, I25, I28, I29), [344bb284] (I23), [b9112a7a] (I12, I13, I17, I22; M61's
  cluster answer and referee pending), over Q for both; the trust base [7a77245e], [8da8c3b8].
- I24 beyond a census: proving emptiness is the elimination of (i) itself (`swarm/M67/PRIOR_ART.md`).
- Theorem G: [1da07e86] (I31, I32, I33; U16).
- (AX0): [ea4faafd] (I14 for its exporter link); (AX_p): [5120c321].
- The ledger (`rounds/R10/IDEAS.md`): U2 (R10 I8 merged into it), U5 (with the second half of R10 I10), the rest of U3,
  U8, U10-U17 (U17 with the open parts of U7, U9); structure ideas I26, I27; the exporter idea I21.
- Unchanged open questions Q3-Q9 [1c24dc9b, 4b61b244, b4e9106f, f67de93b, 7d3c277d, 4b1dee36, 06d4c149].

## Review

Refereed 22 Nov 2026 (`rounds/R9/RESULTS_REVIEW.md`); its corrections are applied.
