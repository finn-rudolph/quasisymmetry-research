Last updated 2026-11-22 09:44 by the referee of round 9's record (Claude Opus 5.5)

# Review of `rounds/R9/RESULTS.md` (draft of commit 254a5ae)

Read: RESULTS.md (as of 0ef1512; the cleanup commits c530f7b, e1f8296, 0ef1512 did not touch it); `rules/COMMON.md`,
`REFEREE.md`, `ORCH.md` ("A round's life", "Keeping the files clean"); `knowledge/graph/README.md`,
`knowledge/INDEX.md`, the full `swarm/sw facts render`; the REVIEWs of M62, M63, X38 (with its cluster addendum), X39,
M64, M65, X40, M66; the round-9 addenda of M52 (2026-11-21, A1-A7), M47 (2026-11-21, G1-G4), M48 (2026-11-20, A1-A3);
M40 REVIEW verdicts 1-9, X37 REVIEW verdicts 1-3, M46 v9, M49 v7, M53 v2; `swarm/M67/PRIOR_ART.md`;
`rounds/R9/IDEAS.md`, `rounds/R10/IDEAS.md`, `rounds/R9/JOBS.md`, `rounds/R9/LANES.md`, `rounds/R8/RESULTS.md` (Sec. 3,
6) and its review; `swarm/M34/theorem.md`, `swarm/M66/result.md` Sec. 5.1; `git diff c0c4502..HEAD -- knowledge/graph`
(66 facts and the layout) and the graph commits since round 9 opened (20 Nov 09:20). No computation was rerun: every
claim of the record was checked against the verdict it cites, and the grade check is a reading of the cited verdicts
(scratch script that lists every evidence entry added or changed since c0c4502).

## Verdict

RESULTS.md is fit to be round 9's record after the corrections below. Its architecture is right and I found no wrong
mathematical claim: Theorem 1 at finite stages and the scope D_ell are stated as X40 v13 and M65 v1 accept them; the
mechanisms of Sec. 2 match the ACCEPTED verdicts; the M67 census is labelled as what it is (a prior-art step, CLAIM,
census evidence, unrefereed), and nothing in the record or in the graph's evidence rests on it or on M61. The
drafter's own derivation (Sec. 1: the guard lines h0 = 0 and 8h0 + g0 = 0 lie wholly in g (g - 4h) > 0) is correct:
on h0 = 0, g (g - 4h) = g^2; on g0 = -8h0, g - 4h = 3g/2, so g (g - 4h) = 3g^2/2; both are > 0 for g0 != 0. It is
labelled as the drafter's.

What needs fixing (20 corrections): the one-paragraph summary says "decided mod p" without the primes and states a
heuristic as fact; the scope lemma's grade must follow Theorem 1's footing (corrected in the graph: 6394de0d is
proved in outline overall); "every qexp export read by an exact (AX) fact" is one fact too wide (X37's stage-9
conditional 11bdaf28 was not compared); several samples read as general (pitchfork "at real points of H", U11 "on
actual stage-9 jets"); a few grades are missing or lumped (M66 v8, v13; M64 v1-5, v8, v10; M66 v3 vs v5; X40 v5 vs
v6); U10's "third role" does not name the other two; M48's chart AN is a three-parameter run, not a plane; Sec. 4
has the R9/R10 merge direction backwards.

## Verdicts per section

- **Header and summary.** The header's conventions are right. Summary items (1), (2), (5) and "decided no finite
  statement for all parameters" are exactly what the sources support. (3): "reality adds no mechanism" is M65's
  conclusion, "heuristic as a general statement" (M65 v11): correction 1. (4): "decided mod p" names no primes, and
  "by certificates instead of F4" omits that the residual conic was closed by weighted F4 (X38 v9-11): correction 2.
- **Sec. 1 (Theorem 1).** Implication, hypothesis and supersession as in c288533e (X40 v13, ACCEPTED as an
  implication, proved in outline overall). Scope as in M65 v1, but its grade: correction 3 (and the graph, below).
  Drafter's check: correct (above); correction 4 only shows the derivation. Table: rows 1, 3-4, 6-7, 9-11 match the
  graph and the verdicts; row 2/8 is one fact too wide (correction 5); row 5 omits that the 65519 chart-AN run was
  cancelled (correction 6). "Still open": right in content; the lines' primes are not named (correction 7). "Other
  theorems": right in content; M66 v8 and v13 lack their grades, and v8 is now a fact (correction 8). R8 Sec. 6 item by
  item: item 1 says "both chart AN runs gave no answer" (M52's 65519 run was cancelled, M48's was not submitted); item
  6 counts M65's real E_T point as "an E_T point at a second prime" (correction 9). `swarm/M34/theorem.md` indeed
  still states (AX0) at stage 9.
- **Sec. 2 (mechanisms).** Items 1, 2, 5, 10 and the census figures of 11 (331 032 points, 208 pair hits, 12 triple
  hits, bad primes 29 and 41) match their verdicts. Item 3: "a third role" leaves the reader to guess the other two
  (U10: M31's degree-drop plane with M46's cusp escape, and the loss of finite generation); wording (correction 10).
  Item 4: grades lumped as "exact", and "No group action, no parameter reduction (heuristic)" under-grades the exact
  part of M64 v10 (correction 11). Item 6: X40 v5 (one family over Q(a)) and v6 (one arc mod 65521) are lumped
  (correction 12). Item 7: "transversality statement" is a reading (correction 13). Item 8: nu missing among the
  pivots; the shear law is exact (v3), only the third-order dictionary is in outline (v5); the pitchfork was seen at
  three points of H, not "at real points of H" in general (correction 14). Item 9: same width as row 2/8
  (correction 15). Item 11: half of F_p^3 was computed, the other half by K55 (correction 16).
- **Sec. 3.** Surprises: all sourced; U11's persistence is one arc of one sheet, and the h = s wording repeats item 3
  (correction 17). The four wrong brief premises match X39 Errors 1, X38 v3 and Errors 5, X40 Errors 1, M66 Errors 9
  (K68 counts 4 of 9). "What did not work": right; "Direct F4 on planes" includes M48's three-parameter chart AN
  (correction 18).
- **Sec. 4.** Every R10 entry is pointed to (I3, I12-I14, I17, I18, I21-I23, I25-I29, I31-I33; U2, U3, U5, U8,
  U10-U17); the ledger line has the merge direction backwards and calls I21 an explanation idea (correction 19).
- **Missing.** A "Review" line at the end, as in round 8 (correction 20).

## Corrections to RESULTS.md (old -> new; line breaks of the file shown as spaces)

1. **l. 17-18 (heuristic stated as fact).** "and reality adds no mechanism;" -> "and reality adds no mechanism
   (heuristic as a general statement, M65 v11);"
2. **l. 18-19 (mod p without primes; method).** "(4) One plane of (i), h0 = 3, was decided mod p (at stage 11, by
   certificates instead of F4)," -> "(4) One plane of (i), h0 = 3 with g0 s0 != 0, was decided mod 2147483647 and
   2147483629 (CLAIM; at stage 11, by line certificates interpolated to plane certificates, the residual conic closed
   by weighted F4),"
3. **l. 27-28 (grade).** "**Scope** [6394de0d] (M65 v1, ACCEPTED):" -> "**Scope** [6394de0d] (M65 v1: the scope
   argument ACCEPTED; on Theorem 1's footing, so proved in outline overall, as Theorem 1):"
4. **l. 31 (derivation shown; optional).** "Drafter's check for (ii): the guard lines h0 = 0 and 8h0 + g0 = 0 lie wholly
   in g (g - 4h) > 0." -> "Drafter's check for (ii), verified by the referee of this record: g (g - 4h) is g^2 on
   h0 = 0 and 3 g^2 / 2 on 8h0 + g0 = 0, so for g0 != 0 both guard lines of the (ii-a) first target lie wholly in
   g (g - 4h) > 0: the scope relieves nothing there."
5. **l. 38, row 2/8 (too wide).** "every qexp export read by an exact (AX) fact equals e50's," -> "the qexp exports read
   by the exact facts of (AX)'s parts equal e50's (the eight calls of M62 v4; X37's stage-9 conditional on
   g0 = -8h0 [11bdaf28] was not compared),"
6. **l. 40, row 5 (missing).** "plane chart AN: no answer at 65521 (M52 v9)" -> "plane chart AN: no answer at 65521, the
   65519 run cancelled after 12 h (M52 v9)"
7. **l. 48-49 (mod p without primes).** "Decided mod p so far: one plane (stage 11) and seven lines [0ffe66e9,
   1de2d8ff, 7773d0ac];" -> "Decided mod p so far (CLAIM, two primes each: 65521 and 65519 for 0ffe66e9 and 1de2d8ff,
   2147483647 and 2147483629 for X38's): one plane (stage 11, [97c10cc1]) and seven lines [0ffe66e9, 1de2d8ff,
   7773d0ac];"
8. **l. 61-64 (grades; new fact).** "(AXG'_10) holds near every invariant stage-9 jet with h g s != 0 that does not
   extend (v8, proved); for arcs only real-analytic curves of jets matter (v13)." -> "(AXG'_10) holds near every
   invariant stage-9 jet with h g s != 0 that does not extend, not uniformly (v8, ACCEPTED (proved)) [1be56361]; for
   arcs only real-analytic curves of jets matter (M66 Prop. Z, v13, ACCEPTED (proved); a weakening of M37's T.2)." And
   in the same item: "(v12, ACCEPTED as an implication; a note at d9e8e3c6, not a fact)" -> "(v12: the implication
   ACCEPTED (proved); a note at d9e8e3c6, not a fact)".
9. **l. 70-73 (R8 Sec. 6, items 1 and 6).** "1 settled (both chart AN runs gave no answer;" -> "1 settled (M52's and
   M48's chart AN gave no answer at 65521, M52's 65519 run was cancelled after 12 h and M48's was not submitted;" and
   "an E_T point (M65's certified real one, v4);" -> "an E_T point, not at a second prime but M65's certified real
   one (v4), which shows E_T non-empty in characteristic 0, the purpose of that item (M40 REVIEW v8);"
10. **l. 91-92 (wording: which roles).** "h = s is also where the transverse flux Hessian is scalar (v14): a third
    role of that plane (U10)." -> "h = s, where finite generation fails, is also M31's stage-9 degree-drop plane
    with M46's cusp escape and the plane where the transverse flux Hessian is scalar (v14, ACCEPTED): the three roles
    of U10, with no causal link known."
11. **l. 97-98 (grades).** "(exact, ACCEPTED, M64 v1-5). M52's N17 is M63's Omega_0 (exact, v8) [c6e4bc52]. No group
    action, no parameter reduction (heuristic, v10)." -> "(ACCEPTED, M64 v1-5: the gauge and the syzygy proved, the
    dictionary and the pivot decomposition exact). M52's N17 is M63's Omega_0 modulo the stage-5 condition, off
    8h0 + g0 = 0 (ACCEPTED (exact), v8) [c6e4bc52]. The block entries are inhomogeneous in every weighting of
    (h0, g0, s0) (exact), and no group action is known behind the monomials (heuristic) (v10): no parameter
    reduction."
12. **l. 106-107 (scope of v5, v6).** "The image jump of U11 survives on an actual stage-9 arc and hides Smith torsion
    (CLAIM mod 65521, one arc, v5-6)." -> "The image jump of U11 survives on one actual stage-9 arc (one sheet over
    (3, 5, 7), mod 65521, v6), and the output-saturated limit hides Smith torsion (orders 1, 2 on that arc, v6, and on
    X39's (2, 3, 5) family over Q(a), v5) (CLAIM)."
13. **l. 109 (reading stated as fact).** "(i) is a transversality statement over R as over C." -> "(i) is a
    transversality statement over R as over C (heuristic reading, M65 v11)."
14. **l. 114-120 (pivots; grades; sample read as general).** "nine fibre directions with pivots W0, the complex strain
    sigma, eta (Hess_perp chi) and sigma eta" -> "nine fibre directions with pivots W0, the complex strain sigma,
    nu = -i (sigma + 2 eta), eta (Hess_perp chi) and sigma eta"; "U7's factors are the invariant trace of one shear
    lambda = eta + 2 sigma, U9's plane that of 5 eta + 4 sigma (accepted in outline, v5):" -> "U7's factors are the
    invariant trace of one shear lambda = eta + 2 sigma (the shear law ACCEPTED (exact), v3), U9's plane that of the
    factor 5 eta + 4 sigma (exact in E_C, v4; the third-order term accepted in outline, v5):"; "Real non-invariant
    stage-9 jets branch off the invariant family at real points of H = {det M = 0}," -> "At the three real points of
    H = {det M = 0} examined, real non-invariant stage-9 jets branch off the invariant family,"
15. **l. 123-124 (too wide; as correction 5).** "every qexp export behind an exact (AX) fact equals e50's (v4);" -> "the
    qexp exports behind the exact facts of (AX)'s parts equal e50's (v4; X37's stage-9 conditional [11bdaf28] not
    compared);"
16. **l. 132 (how the census covers F_p^3).** "at any of 331 032 points of F_p^3 with h g s != 0," -> "at any of the
    331 032 points of F_p^3 with h g s != 0 (half computed, the other half by the sign symmetry K55),"
17. **l. 147-148 (sample read as general; U10).** "the U11 jump persists on actual stage-9 jets (Sec. 2.6); h = s has a
    third role (U10)." -> "the U11 jump persists on an actual stage-9 arc (one sheet, Sec. 2.6); h = s, M31's
    degree-drop and cusp-escape plane, is also where finite generation fails and the flux Hessian is scalar (U10)."
18. **l. 160-161 (not a plane).** "- Direct F4 on planes: M52's chart AN of (ii-a) [84000 s, 75 GB, 65521; M52 v9] and
    M48's chart AN of (AX0)(i)" -> "- Direct F4 on symbolic charts: M52's chart AN of (ii-a) on the (h0, g0)-plane
    [84000 s, 75 GB, 65521; M52 v9] and M48's chart AN of (AX0)(i) in all three parameters (h, s, g_1)"
19. **l. 171-172 (merge direction backwards).** "- The ledger: U2 and U5 (merged into `rounds/R10/IDEAS.md` I8, I10),
    the rest of U3, U8, U10-U17 (U17 with the open parts of U7, U9); explanation ideas I21, I26, I27." -> "- The ledger
    (`rounds/R10/IDEAS.md`): U2 (R10 I8 merged into it), U5 (with the second half of R10 I10), the rest of U3, U8,
    U10-U17 (U17 with the open parts of U7, U9); structure ideas I26, I27; the exporter idea I21."
20. **End (missing).** Append, as in round 8: "## Review" / "Refereed 22 Nov 2026 (`rounds/R9/RESULTS_REVIEW.md`); its
    corrections are applied."

## Graph changes (made; `swarm/sw facts check`: 153 facts, 0 errors, 1 known warning)

- **6394de0d** "Scope of (AX) in Theorem 1: the elliptic region D_ell (M65)": grade ACCEPTED -> accepted in outline;
  verdict quotes M65 v1 (the scope argument ACCEPTED) and X40 v13 (Theorem 1's footing: proved in outline overall);
  verdict_refs add `swarm/X40/REVIEW.md#13`; note says why. Status stays proved.
- **388e24d8** "M40's engine": the old entry (M40 v4, CLAIM | ACCEPTED) gets the `covers` it lacked (the two
  identifications, one slice each); a new entry numerical | none quotes M65 v4-5 (the referee's cross-check of M56's
  Q-model of this engine at the real E_T jet: JetSys to 645 digits at levels <= 8, CORE10 to 361 digits), with a note
  naming the ACCEPTED results that are exact relative to the engine. Status stays open.
- **1be56361** (new lemma, group (AXG'_9)) "Stage-10 extension is relatively closed near the invariant family (M66)":
  M66 v8, exact | ACCEPTED (level exact, not proved, because it rests on the exact fibre count of eed8cb38); depends
  on eed8cb38; placed after cdb49a21 in `layout.toml`.
- **1da07e86** "(AXG'_L)": its note points to 1be56361 instead of carrying v8's grade itself.

## Grade check: facts round 9 added or changed (`git diff --name-status c0c4502..HEAD -- knowledge/graph`)

### The doubts raised by the cleanup agents

- **388e24d8 (M40's engine).** No grade drift. M65 v4 accepts E_T(R) "ACCEPTED (exact, computer-assisted, on M56's
  Q-model of M40's engine)": the result is exact relative to the engine, and tools cap no level (README, "Level
  propagation"). The engine itself is cross-checked only at samples (M40 v4 on slices, M63 v9 at three fibres, M65's
  JetSys and CORE10 at one real jet), which is what status open means for a tool ("open = only cross-checked at samples
  (CLAIM)"). The M40 v4 entry's "level CLAIM, grade ACCEPTED" is the referee's word for a slice identification and
  right; it lacked `covers` (a slice result without `covers` reads as the whole tool): corrected. The M65 cross-check is
  now an entry of its own.
- **6394de0d (scope lemma).** Not consistent with the graph's convention, corrected. The level check passes (proved on
  proved), but grades: its statement ends "Hence Theorem 1 holds with ... restricted to", so its conclusion is
  Theorem 1 itself, on M25's in-outline footing. Results on that footing carry "accepted in outline" in the graph
  although their own step is ACCEPTED: Theorem 1 (c288533e, X40 v13 "proved in outline overall") and Theorems A0,
  A0^(2), A0^(M) ("ACCEPTED as implications ... on M27's footing (M25 in outline)"). As ACCEPTED, the index showed the
  restricted Theorem 1 better established than Theorem 1.
- **73a41666 (CORE10) and f54f8dbc (X37's chart B), grade none.** No drift. CORE10's status rests on the round-9 entry
  exact | ACCEPTED (M62 v1-2, "ACCEPTED (exact, two checkers)"; v2: "its 18 pivots equal core10.log's"); its grade-none
  entry is the round-8 reading of (c) off one engine's log (M46 v9: "(c) rests on one engine"), kept with its note.
  X37's chart B is a tool read by the referee as part of an ACCEPTED result (X37 v2: "the reduction code (read)"):
  exactly the README's case "grade none, with that verdict quoted and the reason in note".
- **M66 verdicts 8 and 13.** Verdict 8 is now a lemma fact (1be56361): an ACCEPTED (proved) statement with its own
  hypotheses, cited by the record and by 1da07e86, whose grade lived only in a note. Verdict 13 (Prop. Z) stays a note
  on 1da07e86: it is an implication (the conclusion of Theorem G from "no real-analytic curve of such jets"), a fact
  would need its own open hypothesis fact, and its referee calls it "not new in substance" (a weakening of M37's T.2,
  ACCEPTED in round 3, itself not a fact). It should follow the orchestrator's choice for G* with an odd weight (also a
  note, M66 v12): record both as implications or neither.

### Table (40 facts with new or changed evidence, 1 new tool, 25 with notes or edges only, 1 new fact of this review)

| Fact | Entry (level / grade) | Verdict quoted | Result |
|---|---|---|---|
| 13aaadad Stage 10 excludes the real E_T jet (M65) | exact / ACCEPTED | M65 v5 "ACCEPTED (exact, computer-assisted), with the referee's parametric certificate" | ok |
| 383be15b D[1,1,0], D[0,3,0] multiples of D[0,0,1] (M62) | exact / ACCEPTED; proved / ACCEPTED (covers qexp's exports) | M62 v7 "ACCEPTED (exact)"; M64 v5 "ACCEPTED (proved; exact checks)" | ok |
| 388e24d8 M40's engine (tool, open) | CLAIM / CLAIM (covers); CLAIM / ACCEPTED (M40 v4) | M63 v9 "CLAIM"; M40 v4 "ACCEPTED as identifications: exact mod p on one slice in two engines, plus one slice over Q" | corrected (covers added to the v4 entry; M65 cross-check added) |
| 4031ca90 e50 (tool, partial) | exact / ACCEPTED (covers) | M62 v1, 2, 4 "ACCEPTED (exact, two checkers)" | ok |
| 45dd7b17 (R_A) over R (refuted) | exact / ACCEPTED | M65 v4 "ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's engine)" | ok |
| 584ee5f0 Fibre directions triangular, stages 9-11 (M63) | exact / ACCEPTED | M63 v4 "ACCEPTED (exact; three engines)", v5 "ACCEPTED (exact; two independent symbolic engines)", v7 "ACCEPTED (exact) for the identities and the counts" | ok |
| 6394de0d Scope of (AX) in Theorem 1 (M65) | proved / ACCEPTED | M65 v1 "ACCEPTED (proved; hand argument from refereed statements, formulas exact)"; X40 v13 "proved in outline overall" | corrected -> accepted in outline |
| 6610a882 M47's G4 export (tool) | CLAIM / CLAIM | M47 Addendum G1 "validated at CLAIM level at both primes" | ok |
| 71997388 (AX) at finite stages | exact / ACCEPTED (covers (ii-b), second target) | X40 v13 "ACCEPTED" (truncation of stage-L' jets) | ok |
| 72c2e645 Plane certificates from line certificates (X38) | proved / ACCEPTED | X38 v4 "Lemma ACCEPTED" | ok |
| 73a41666 CORE10 (tool, proved) | exact / ACCEPTED; old exact / none | M62 v1-2 "ACCEPTED (exact, two checkers)"; M46 v9 "(c) rests on one engine" | ok |
| 7773d0ac (i) on (3, 6, t), (3, -12, t) (X38) | CLAIM / CLAIM | X38 v8 "CLAIM (two primes, two writers, two exporters)" | ok |
| 7ba570a5 Line and axis lifts (X39) | exact / ACCEPTED; CLAIM / CLAIM (covers) | X39 v1 "ACCEPTED (exact)", v3, v4 (i) "ACCEPTED (proved, given verdict 2)"; v4 (ii) "CLAIM (points)" | ok (level exact by its dependency eaaacfba) |
| 892a2711 Dictionary, stages 5-11 (M64) | exact / ACCEPTED | M64 v2 "ACCEPTED (exact; two independent engines) at stages 5-11", v3 "ACCEPTED (exact)" | ok (statement stops at 11) |
| 8da8c3b8 qexp (tool, partial) | exact / ACCEPTED (covers the calls) | M62 v1, v4 "ACCEPTED (exact, two checkers), as an exporter identity per call" | ok (Fact E still in outline) |
| 91e6b7a5 Fibre bound for three certificate curves (X38) | proved / ACCEPTED | X38 v6 "ACCEPTED" | ok |
| 97381efd Finite generation, failure on h = s (X39) | exact / ACCEPTED | X39 v5, v6 "ACCEPTED (proved, given verdict 2)" | ok (level exact by its dependency) |
| 97c10cc1 (i) at stage 11 on h0 = 3 (X38) | CLAIM / CLAIM | X38 v11 "CLAIM (two primes; the argument ACCEPTED, items 4, 6, 10 ...)" | ok |
| a2adde55 M62's identity checkers (tool) | exact / ACCEPTED | M62 v3 "ACCEPTED as checkers of these identities (exact)" | ok |
| a4731932 Pivot independence (M62) | proved / ACCEPTED | M62 v5 "ACCEPTED (proved)" | ok |
| accd84a5 (R) (refuted) | exact / ACCEPTED | M65 v4 (as 45dd7b17) | ok |
| b99154b5 (ii-a) on h0 = 0 fails at stage 9 at finitely many g0 | CLAIM / CLAIM | M52 Addendum A5 "CLAIM (three primes)" | ok |
| c288533e Theorem 1 | proved / accepted in outline | X40 v13 "ACCEPTED as an implication ... proved in outline overall" | ok |
| c3077840 (AX_p) (ii-b) s1, four parameters (G4) | CLAIM / CLAIM | M47 Addendum G2 "CLAIM (two primes)" | ok |
| c437be02 General re-centring identity (M66) | proved / ACCEPTED | M66 v1, v2 "ACCEPTED (proved)" | ok |
| c6e4bc52 CORE10's and M52's rows as functionals (M63) | CLAIM (covers) x2; exact / ACCEPTED (covers M52 part) | M63 v9, v10 "CLAIM"; M64 v8 "ACCEPTED (exact)" | ok (partial) |
| cdb49a21 The 6-jets of M36's jets do not extend (M66) | exact / ACCEPTED | M66 v6 "ACCEPTED (exact, computer-assisted)" | ok |
| cf78fbd6 Source of CORE10's monomial pivots (M64) | exact / ACCEPTED | M64 v4 "ACCEPTED (exact)" | ok |
| d23b8cb5 Invariant stage 10 = re-centring (M63) | proved / ACCEPTED; CLAIM (covers) | M63 v1 "ACCEPTED (proved; exact)", v2 "ACCEPTED (proved)"; v2 e9 check "CLAIM" | ok |
| d3459ac5 Real common zeros of three rows (M65) | exact / ACCEPTED | M65 v2 "ACCEPTED (exact, computer-assisted)" | ok (M67's census in the note labelled unrefereed) |
| d3987f71 T, D and their syzygy (M64) | proved / ACCEPTED | M64 v1 "ACCEPTED (proved; exact check)", v5 "ACCEPTED (proved; exact checks)" | ok |
| dc3541db (ii-a) first target on h0 = 0 | CLAIM / CLAIM | M52 v12, Addendum A4 "CLAIM (three primes)" | ok |
| e6dbe69f Bounded stage-9 continuation (X40) | proved / ACCEPTED | X40 v1 "ACCEPTED (proved; relative to M25's line system and M64's syzygy)" | ok |
| eaaacfba Fibre image, every stage L >= 9 (X39) | exact / ACCEPTED | X39 v2 "ACCEPTED (exact, computer-assisted; the exhaustion by hand)" | ok |
| eb84e467 X38's plane-certificate pipeline (tool) | exact / accepted in outline | X38 v4 "implementation accepted in outline" | ok |
| ec89daa4 M50's core and CORE10, same ideal (M62) | proved / ACCEPTED | M62 v6 "ACCEPTED (proved, relative to (A1) ...)" | ok |
| eed8cb38 General stage-10 obstruction (M66) | exact / ACCEPTED | M66 v3, v4 "ACCEPTED (exact)" | ok |
| f306189d Five functionals (M63) | exact / ACCEPTED; CLAIM (covers) | M63 v6 "ACCEPTED (exact)"; v8 "CLAIM" | ok |
| f5c137b1 (AX_p) on h^ = 0, 32 h^ + g0 = 0 (G4G) | CLAIM / CLAIM | M47 Addendum G3 "CLAIM (two primes)" | ok |
| f785685f (AX)(i) at finite stages | exact / ACCEPTED (covers off Z) | X40 v13 "ACCEPTED" | ok |
| da8923c5 sympy (new external tool, open) | none | external | ok |
| 1be56361 Stage-10 extension relatively closed (M66) | exact / ACCEPTED | M66 v8 "ACCEPTED (proved), with verdict 3 for the constancy" | new (this review) |
| 1af6196b, 1ca0e753, 1da07e86, 2a32ce71, 2d14d9a0, 3fa6c8e6, 5120c321, 73f54d5f, 80e146af, 881d8f5d, 8906f171, 8fed9423, ae63ff29, b4e9106f, b9112a7a, c4a63570, c9108d5f, d9e8e3c6, da8faea6, dc3f3ff7, ec334c80, f24e9594, f54f8dbc, f55883cb | evidence unchanged in round 9 (notes, `missing`, edges: e50 as `checked_by`, A0 facts repointed to c288533e) | - | ok |
| 80cae07b Theorem 1 at stage 10 | status proved -> superseded | named in c288533e's `supersedes` | ok |

## Counts for the process check

- **Grade drifts found by the record's review: 1 in the graph, plus 1 scope omission** (round 8's baseline: 4 STATUS
  drifts):
  1. 6394de0d: proved | ACCEPTED for a statement whose conclusion is Theorem 1 on its in-outline footing; fixed to
     accepted in outline (graph convention: c288533e, Theorems A0).
  2. 388e24d8 (scope, not grade; from the graph's migration, round 8): the M40 v4 slice entry had no `covers`; added.
  In the record itself: 20 corrections, of which 13 concern grades or scope (1-3, 5, 7, 8, 11-16, 17) and 7 pointers or
  wording (4, 6, 9, 10, 18-20).
- **Cluster results that changed the graph in round 9 without a referee or cluster-result check: 0** (round 8's
  baseline: 5). Every cluster result that changed a fact since round 9 opened was checked first: M48/C10SYM (chart AN
  no answer, chart B at 65519; M48 Addendum 2026-11-20); M52/IIA10, CEN3, AXP2b (M52's joint REVIEW, 20 Nov); M41/CEN3c,
  CEN3q (M52 Addendum 2026-11-21); M47/G4, G4G (M47 Addendum 2026-11-21); X38/plane_closure (X38 REVIEW addendum,
  21 Nov 20:37). M61/IIA10W (calibration line UNIT, plane running) is in no evidence entry: b9112a7a names the request
  as missing only. Two unrefereed local results stand in graph notes, labelled as such: M67's census (d3459ac5) and
  M61's prior-art measurement that set I11 aside (b9112a7a). The graph's one remaining "unrefereed" entry is older
  (2d14d9a0: M32 G9c, G9d at 32003, rounds 3-7).

## Open ends

1. M61: its cluster answer (M61/IIA10W) and its referee; the first target of (ii-a) mod p closes only then. Nothing in
   the record or the graph's evidence rests on M61 now.
2. 11bdaf28 (X37's stage-9 conditional on g0 = -8h0, exact) reads a qexp stage-9 export that M62 did not compare, and
   its entry lists no qexp in `depends_on` (a round-8 entry). M62's `harm_gen.py` at that call is minutes (M62 Open
   ends); then its exporter link is exact like the others.
3. For the orchestrator or the user: whether Theorem G with the hypothesis "no real-analytic curve of such jets"
   (M66 Prop. Z, v13) and Theorem G* with an odd weight (M66 v12) become implication facts; both are notes now. I made
   M66 v8 a fact (1be56361); v13 stays a note pending that choice.
4. For the orchestrator: whether the convention behind correction 3 (a result whose conclusion is a theorem on an
   in-outline footing carries "accepted in outline", even when its own step is ACCEPTED) should be one sentence in
   `knowledge/graph/README.md` ("Evidence, levels, grades, status"); it is applied consistently now, but written
   nowhere.
5. `rounds/R9/IDEAS.md` (closed) U9's state says "(M66, exact; `swarm/M66/REVIEW.md` verdict 5)"; verdict 5 is
   "Accepted in outline (exact, one symbolic engine)", and the factor 5 eta + 4 sigma is exact in E_C (verdict 4).
   R10 U17 cites verdicts 3 and 5 correctly; the closed file may stay as it is.
6. After the corrections: `swarm/sw facts render --out rounds/R9/STATUS.md` (the round's snapshot).
