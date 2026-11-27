Last updated 2026-11-27 16:59 by the referee of round 11's record (Claude Opus 5.5)

# Review of `rounds/R11/RESULTS.md` (draft of 27 Nov 16:37)

Read: `RESULTS.md` (the drafter read its sources at 82f4f53); `rules/COMMON.md`, `REFEREE.md`, `ORCH.md`;
`knowledge/graph/README.md`, `knowledge/INDEX.md`; the Verdicts sections of every REVIEW the record cites (M86, M88 and
`review/I95_CHECK.md`, M89, M92, M94-M98, M100, M101, M103-M106, X42, X45-X56, X49 `REVIEW_2.md`, M84's addenda);
`rounds/R11/LANES.md`, `JOBS.md` (every row cited), `STRATEGY.md` Sec. 2 and 6, `swarm/M93/PRIOR_ART.md`,
`swarm/X43/pricing.md`, `rounds/R10/STRATEGY_i.md` Route D; `rounds/R11/IDEAS.md` and `rounds/R12/IDEAS.md` as of
1c000c2 (X57's second pass). The cluster was read only by `sacct` for the four jobs below. For the grades:
`git diff a78d8e1..HEAD -- knowledge/graph` (the last commit before round 11 opened: 54 facts added, 40 changed), with
a script that lists every evidence entry added or changed since then and the verdict text it cites; two forks of
this referee checked the entries against their verdicts (groups split by lane), and I checked each finding they
reported before changing anything. No computation was rerun.

## Verdict

`RESULTS.md` is a sound record of round 11 after the corrections below. Every fact id resolves, and the architecture
is right: mod p is decided, the systems over Q are not, and the methods stop at the boundary. I found no wrong
mathematical claim. The corrections are about scope and pointers:
- The header says every lane and check is refereed except X43. The prior-art checks of M93, M107, M108 and X43, and
  the library lane M109, have no referee.
- The M93 gate is read as three of four units out of memory. The two order-8 units ran out of memory at 128 GB and
  at 192 GB weighted, but their plain 380 GB reruns are still running (`sacct`, 16:4x).
- Several verdict numbers are wrong or lumped. 00066630's grade is X45 v3, not v1; 36dd3176's is M95 v1, not v3-5;
  10219 ends is X42 v3; 029cccaf is X50 v1-3. The groups c1729b41 (X56 v2-4), 634ee970 (M101 v1-9) and 53994033
  (M103 v1-7) mix grades.
- "The one boundary jump" of chart N is a census (M98 v5, CLAIM).
- "The same strata" in Sec. 1.4 item 3 joins three different systems without evidence.
- The pointwise lift is K93 since the cleanup split K84.
- K89 should be K81.
- Sec. 4 still says "X57 decides". X57 has sorted the ideas, so most of the numbers it lists are closed in round 11's
  file.

The graph needed two grade changes, five verbatim quotes, one scope fix and seven footing or scope notes. Of the four
doubts the cleanup raised, I lowered one grade (e78f3c05's third entry) and kept the other three.

## The four grade doubts of the graph cleanup

1. **6770bf8b** (proved, one entry exact | none: X46's referee's own sympy computation). **Kept.**
   - The README allows status proved on a referee's own finding with grade none and a note, as with 30948700 in round
     10.
   - The claim is not decisive in the sense of `rules/COMMON.md`: `revoke --dry-run` shows that nothing loses status or
     level, and its consequence v^p != 0 enters only heuristic statements (5120c321, K10).
   - The vacuum control reproduces M40's Lemma 1 identically with the same code.
   - X54's referee read the fact and left it as it is (X54 v11).
   - What would settle it is already in its `missing`: (P'(0), s1'(0)) from pcross's own export at a few rational
     points. Run that check before anything comes to rest on the lemma.
2. **13108f34 and 00066630** (exact | ACCEPTED, relative to rows tied to M40's engine modulo five primes). **Kept.**
   - X45 v2 and v13 grade the identities "exact, relative to the lane's rational rows".
   - Those rows are not a reconstruction from M40's engine. `swarm/X45/rows_q.py` assembles M40's invariant conditions
     over Q directly. Its stages 5-9 equal M56's Q-model coefficient by coefficient (exact), and its stage-10 rows
     equal M40's native engine coefficient by coefficient at five primes (a cross-check of two implementations, not a
     sample).
   - "Exact relative to the exporter it names" is the README's convention, and every "exact, relative to M56's
     Q-model" fact stands on the same footing.
   - What is missing is a tool fact for either Q-model, so `revoke` cannot see them. I wrote that into 00066630's
     `missing`; 13108f34's `missing` already says it. A tool fact for the two Q-models would be a convention change for
     the whole graph (Open ends 2).
3. **e78f3c05, third entry** (level CLAIM, grade ACCEPTED, from M40 v4: "ACCEPTED as identifications: exact mod p on
   one slice in two engines, plus one slice over Q"). **Grade -> CLAIM.**
   - A slice result is CLAIM (`rules/COMMON.md`), and it was the graph's only CLAIM | ACCEPTED pair.
   - The entry moved verbatim from 388e24d8 into this new fact in round 11.
   - The whole statement rests on the first entry, M89 v1, exact | ACCEPTED for all s0, and nothing downstream
     changes: 13aaadad, 9ce2c912, b439afee, c6e4bc52 and 734d261f depend on the fact, which keeps its level.

## Graph changes (made; `swarm/sw facts check`: 248 facts, 0 errors, the known warning on 0e3b3ff8)

- **e78f3c05** Identification nr2 = q/2, ni2 = -r/2:
  - third entry: grade ACCEPTED -> CLAIM, with a note giving the reason;
  - first entry: `depends_on` + 0daabb1d (M25's line system: the part Theorem 1 uses; M89 v1 says "relative to ...
    0daabb1d").
- **190c9e49** Theorem A_p: grade ACCEPTED -> accepted in outline, by the README's footing rule.
  - The quoted verdict itself lists M35 Prop. 1 and the pressure line system as in outline (M35 v2); X53 v6 says "the
    pressure footing stays in outline".
  - Status proved is unchanged.
  - The grade predates round 11, but X53's referee changed the file in round 11. It is the one entry in the round's
    changed set whose own proof applies an input that is accepted only in outline.
- **00066630** Valuation lemma (X45): `missing` names the footing of its exact inputs (doubt 2).
- **c4630cbc**, **d5c9a75c** (second entry), **98b7cf3a**, **9c93afb9** (second entry), **71ee0c04**: the verdict
  quotes are made verbatim (M97 v4, M97 v1, M94 v10, M98 v5's "New, exact"). The additions that were in the quotes
  moved to the notes. No grade changed.
- **6aa2ca0d** (first entry): `covers` said both certified jets have a simple zero of g. M94 v9 encloses g'(x0) only at
  the first; at the second (50437+) g'(x0) = 0.978 is numerical. Status partial is unchanged: it rests on the first.
- **6957894c** (AX0)(i) off D(h, s) = 0:
  - The note and `missing` now say that the 77 left relations have one checker: the lane's `aleftq.verify` and
    `aplane.py`, read and rerun by the referee, who re-derived the adjugate argument.
  - `rules/COMMON.md` asks two independent checkers for exact certificates. Piece B has two (Singular); piece A does
    not.
  - Grade kept: the decisive-claim rule is met by the referee's re-derivation, and the gap is the second checker
    (Open ends 3).
- **43c16443**: `missing` as its sibling ec049f39 (over Q on D(h, s) = 0).
- **ec049f39**: `missing` adds the scope of the mod-p entry, h s g_1 != 0 (chart AN's guard; M106 v3, v7); h = 0 is
  23824c47.
- **6cde18ab** (first entry): `depends_on` + 584ee5f0. M96 v3's footing names "(FAM) = 176699ef, 584ee5f0".
- **00f9e6e1**: note that I104 needs no 1adf35ab (X48 Errors 1). The quote's "from 1adf35ab" is a second route, so
  `assumes` is right.
- **420abca6**: body note that "the hypotheses of (a)" in (b) are c4cdbab1 and d5eeb896, not (a)'s stratum
  conditions. The statement is frozen.

Not changed, after checking:
- ec538089 and 734d261f depend on 00066630 for X45's exact inputs (v2, v4) and its finite-order passage (v1). Under
  the README, depending on an implication alone uses its proof, which is what they use.

## Grade check: facts round 11 added or changed

All 94 facts were checked: every evidence entry added or changed since a78d8e1 against the verdict it cites, for grade
word, level, scope, status, footing and `assumes`.
- **Correct as they stand:**
  - The (AX0) lift and the routes over Q: 029cccaf, 0e37d935, 1fe0eca7, 3618a90b, 23824c47, d4dedf66, c1729b41,
    ea4faafd, d5c9a75c (status).
  - Statements decided mod p: ec049f39, 98b7cf3a and c4630cbc (grades), 0ff527cf, d8c90967, 344bb284, 97c10cc1,
    1adf35ab, d5eeb896, c4cdbab1, b9112a7a, 3bf648c8.
  - Lemmas and implications: 0ccb5a02, 0a191581, e3a277c0, a3061058, 4b2a142b, 395fa4f1, 13abce5a, 30948700,
    4fdfb117, 5b284e96, 20033f92, 00f9e6e1, 420abca6, 734d261f, 0d44ccda, 319e2825, bb37a100, ec538089, 68342c39,
    2755f7f2, 6cde18ab, 75e0c575, 634ee970, 53994033, 684e7444, 36dd3176, 71ee0c04, 67e22ac9.
  - Side results: 9c93afb9, b5b9aa4b, d6cc5cff, 028c727c, f04ab334.
  - Tools: 2a76debd, 4a7cd524, f254848b, 388e24d8 (its removed entry is e78f3c05's third).
- **Body-only changes and older entries:**
  - The new `depends_on` e78f3c05 of 13aaadad, 9ce2c912, b439afee and c6e4bc52, and e6dbe69f's footing, are
    consistent with the container theorem's second reading (SR2, SR3).
  - The `missing` fields of 73f54d5f, f785685f, 67940337, f55883cb and 80ed3538 are consistent with their parts.
- **Changed:** the entries listed under Graph changes.

## Corrections to RESULTS.md (old -> new; line numbers of the draft, its line breaks shown as spaces)

1. **l. 11-13 (who is refereed).** "Round 11 ran from 24 Nov 17:24 to 27 Nov 16:2x (`rounds/R11/LANES.md`). Every lane
   and check is refereed except X43 (the (ii-a) plane at 65521), which is paused and outlives the round: its bulletin
   CLAIMs are unrefereed, and nothing below rests on them." -> "Round 11 opened on 24 Nov 17:24; its close began on 27
   Nov 16:2x (`rounds/R11/LANES.md`). Every lane is refereed except X43 (the (ii-a) plane at 65521), which is paused
   and outlives the round (its bulletin CLAIMs are unrefereed, and nothing below rests on them), and the library lane
   M109 (tested, no referee). The prior-art checks of M93, M107, M108 and X43 have no referee."
2. **l. 23-24 (summary (3): M93's gate).** "and three of the four boundary units tested with three parameters ran out
   of memory (up to 380 GB)." -> "and of the four boundary units tested with three parameters one answered, the
   g0-edge unit ran out of memory at 380 GB, and the two order-8 units at 128 GB and at 192 GB weighted (their plain
   380 GB reruns are still running)."
3. **l. 26-27 (summary (4)).** "and Z_0 closes it there." -> "and Z_0 (two primes, CLAIM) closes it there as an
   implication (bb37a100)."
4. **l. 27-29 (summary (5) is a reading).** "(5) The picture changed: deciding the systems is no longer the problem;
   the passage to characteristic 0 is, and it fails where several directions escape together, near the solutions the
   theorems allow (Sec. 1.4)." -> "(5) The picture changed: deciding the systems is no longer the problem; the passage
   to characteristic 0 is. The known methods stop where several directions escape together, and in the drafter's
   reading this is near the symmetric jets s = 0, which solve the systems (Sec. 1.4)."
5. **l. 40-41.** "applied to Theorem 1 in v4, to A0 in v3, v5)" -> "applied to Theorem 1 in v4, to A0 in v3)". X53 v5
   is the nested restriction h0 != s0.
6. **l. 45 (table).** "[ec049f39, 43c16443] (M106 v3, v7)" -> "[ec049f39 (M106 v3), 43c16443 (M48 v9); the whole
   domain M106 v7]".
7. **l. 46 (table).** "and at one point" -> "and at one point, (1, -2, 3/2) (73f54d5f)".
8. **l. 84-85.** "(c1729b41, X56 v2-4, ACCEPTED (proved))" -> "(c1729b41: X56 v2, v4 ACCEPTED (exact over Q, relative
   to model J), v3 ACCEPTED (proved))".
9. **l. 93-95 (M93's gate).** "Its cluster gate answered one of four units: the g0-edge unit ran out of memory at 380
   GB, the two order-8 units at 192 GB with guard weight 4 (`JOBS.md` 11-26 17:53 to 11-27 06:43)." -> "Its cluster
   gate answered one of four units: the g0-edge unit ran out of memory at 380 GB (and at 128 GB with guard weight 4),
   the two order-8 units at 128 GB and at 192 GB with guard weight 4; their plain reruns at 380 GB are still running
   (`JOBS.md` 11-26 17:01 to 11-27 06:43; no outcome row yet)."
10. **l. 97-98.** "[00066630] (X45 v1, ACCEPTED as an implication)" -> "[00066630] (X45 v3, ACCEPTED (proved) as an
    implication from Z_0; its inputs v1, v2, v4)".
11. **l. 115.** "2-5 weeks for the native line h0 = 0" -> "2-5 lane-weeks for the native line h0 = 0" (X43
    `pricing.md`).
12. **l. 126-127.** "(029cccaf, X50 v1-7, ACCEPTED (proved); a textbook fact, Stacks 00IA)" -> "(029cccaf, X50 v1-3,
    ACCEPTED (proved); a textbook fact, Stacks 00IA)". v4 is in outline, and v5-v7 are other results.
13. **l. 128 and l. 138 (K84 was split after the drafter read it).** "and the valuation arguments are sufficient tests
    of it (K84)" -> "and the valuation arguments (K93) are sufficient tests of it (K84)"; "(X45, X48, X51; K84)" ->
    "(X45, X48, X51; K93)".
14. **l. 131-132.** "it worked for (AX0)'s bounded s-edge (X47, order 4)" -> "it worked for (AX0)'s bounded s-edge
    (X47 v5: s^4 times a unit in I_q, (T1) at k = 5)".
15. **l. 139-141 ("the same strata" is unsupported).** "and Groebner runs of the same strata exceed 380 GB (M93's
    gate; X43's thick units)." -> "and the Groebner runs tried on boundary units of (i) and (ii-a) exceeded 380 GB or
    are unfinished (M93's gate; X43's thick units; that these are strata of the same kind is the drafter's reading)."
16. **l. 148.** "at least 10219 ends at h = infinity (X42 v4, in outline)" -> "at least 10219 ends at h = infinity
    (X42 v3; the count exact, its reading in outline)".
17. **l. 167-169.** "(634ee970, M101 v1-9, ACCEPTED (exact))" -> "(634ee970, M101 v1-6, ACCEPTED (exact); the
    first-target reading on E_A accepted in outline, v9)"; "(53994033, M103 v1-7)" -> "(53994033, M103 v1-3, ACCEPTED;
    V finite CLAIM, P empty heuristic, v6-7)".
18. **l. 188-189.** "(36dd3176, M95 v3-5, ACCEPTED (proved))" -> "(36dd3176, M95 v1, ACCEPTED (proved); the expected
    dimension measured, CLAIM, v3-5)".
19. **l. 190-191 (a census read as exact).** "Zero torsion g0 = 2h0 is the one boundary jump of (ii-a)'s chart N, by a
    2 x 2 determinant 8 h0 tau (71ee0c04, M98 v1, ACCEPTED (exact))" -> "Zero torsion g0 = 2h0 is a boundary jump of
    (ii-a)'s chart N, by a 2 x 2 determinant 8 h0 tau (71ee0c04, M98 v1, ACCEPTED (exact)); that it is the only one
    off the guards is a census (M98 v5, CLAIM)".
20. **l. 195-196.** "so no pressure container exists at stage 9 or 10 (X46's check, heuristic; I102 did not work)" ->
    "so no pressure container exists at stage 9 or 10 (X46 v4: heuristic, one of its two conditions still open; I102
    did not work)".
21. **l. 205.** "(M91, K89)" -> "(M91, K81)". K89 is the OpenMP lesson; the suite gate is in K81.
22. **l. 228.** "M93's gate: three of four units out of memory (380 GB; 192 GB weighted)" -> "M93's gate: the g0-edge
    unit out of memory at 380 GB, the order-8 units at 128 GB and 192 GB weighted (their 380 GB reruns still
    running)".
23. **l. 233.** "out of memory at 380 GB, dropped" -> "out of memory at 380 GB at 65521, and the 65519 run cancelled
    unanswered after 19 h 34 at 740 GB; dropped".
24. **l. 238 and the list (Sec. 4).** "Ideas are named by their numbers in `rounds/R11/IDEAS.md`; X57 decides what
    moves to round 12's file." -> "Round 12's `IDEAS.md` (X57; table `swarm/X57/table.md`) carries I65, I89-I92,
    I103, I109, I110, I113, U44-U46 and the new I115-I126, U47; round 11's file closes the rest (tried or set aside,
    with merges into I115, I117, I65)."
    - Then name the ideas in the list by these round-12 entries, and drop the numbers round 11's file closes, unless
      a statement stays open in the graph. Examples: I56, I76, I100, I106-I108, I111, I112, I114, U39, U40, I72-I74,
      I77-I79, I93, I94, U33, U41-U43.
    - X57's second pass (1c000c2) changed the carried set while I was reading, so check this against the final
      round-12 file.
25. **l. 252-254.** "## Review  Not yet refereed." -> "## Review  Refereed: `rounds/R11/RESULTS_REVIEW.md`."

Optional (the meaning is right as drafted):
- l. 182 "14 certified": the simple zero is enclosed at one of the 14 jets and numerical at the others (6aa2ca0d, M94
  v9, M97 v3).
- l. 175 "(68342c39, M94 v1" -> "M94 v1-2".

## Counts for the process check

- **Grade drifts found by the record's review: 2 grades in the graph** (round 10: 2; round 9: 1):
  - e78f3c05's third entry: CLAIM-level slice evidence graded ACCEPTED, moved into a new fact in round 11.
  - 190c9e49: ACCEPTED on a footing accepted in outline. This one predates round 11.
- **Also in the graph:**
  - 5 quotes that were not verbatim;
  - 1 scope overstatement (6aa2ca0d);
  - 7 footing or scope notes (00066630, 6957894c, ec049f39, 43c16443, 6cde18ab, 00f9e6e1, 420abca6).
- **In the record:** 25 corrections. Of these, 15 concern grades, footing or scope (1-4, 8-10, 12, 14-20, 22) and 10
  concern pointers or wording.
- **Cluster results that changed the graph without a referee or cluster-result check: 0.**
  - Every request named in a round-11 evidence entry has a check: M88 v1, v3, v7-8; I95C; X45 Addendum A; X47 v1 and
    v9; X48 Addendum A; M97 v1; M86 v11; M84's addenda.
  - d8c90967 names M88/I95SING and I95CTL only as missing. Their Singular UNITs (`JOBS.md` 11-27 12:33, 15:58) are
    unchecked outcomes, and the record says so.

## Open ends

1. **6770bf8b:** its second leg (pcross at a few rational points), cheap. Do it before anything rests on the lemma.
2. **For the orchestrator: the Q-models as trust base.**
   - M56's Q-model and X45's rational rows carry many exact entries (all "exact, relative to ..."), and no tool fact
     names either.
   - With tool facts, `revoke` would see them and the footing of 13108f34 and 00066630 would be explicit. Levels
     would not change, since tools cap no level.
   - Without them, the convention stays as the referees write it. This is a change for the whole graph, so it is
     yours to decide.
3. **6957894c:** a second, independently written checker of the 77 left relations over Q[h, s] (Singular, as for
   piece B). A few hours.
4. **Pending on the cluster (`sacct`, 27 Nov 16:4x):**
   - M93/GATE: the plain 380 GB reruns of the order-8 units (s0 edge, ni3 vertex), still running.
   - M88/I95: the two Singular non-unit controls, still running.
   - A short check then records the four Singular runs on d8c90967 (`JOBS.md` 11-27 15:58).
5. **R11 IDEAS verdicts:** X57's states read "Tried", "Set aside" or "Carried". For a tried idea, `rules/ORCH.md`
   asks for worked / did not work / partly. Not in my scope; the orchestrator may ask X57.
6. After the corrections: `swarm/sw facts render --out rounds/R11/STATUS.md`.
