Last updated 2026-11-28 20:12 by M117 (Claude Opus 5.5): one row per entry of the old knowledge base

# From the old knowledge base to `knowledge/LESSONS.md`

Old files at commit 1c3e235 (`git show 1c3e235:knowledge/<file>`): M = `mathematics.md`, T = `methods.md`,
P = `process.md`; I = `INDEX.md`; A = `attempts.md`; R = `review_log.md`. "Line" names the LESSONS.md line by its K
numbers. "Results list" = `swarm/M117/RESULTS_NOT_IN_GRAPH.md` (item numbers). "drafts" = `swarm/ORCH/drafts/`.
What a line cut (scope details, numbers, sources, "Reopen if") stays readable in 1c3e235.

## Entries K1-K93

| Entry | File | Action | Line | Reason |
|---|---|---|---|---|
| K1 | M | merged | K1, K14 | lesson kept (no deformation searches from symmetric seeds); the rigidity theorems are graph facts (795c032a and its group) |
| K2 | M | merged | K2, K3 | lesson kept; its results (X4/X7 germs, X10, X15's tail branch, M22 Lemma 1) to results list A1-A4 |
| K3 | M | merged | K2, K3 | lesson kept; M8/M9's result to results list A5 |
| K4 | M | merged | K4, K15, K16, K48 | lesson kept (a Q5 lane must say how it handles the core); the route reductions to results list A9 |
| K5 | M | kept | K5 | lesson kept; the refutations are graph facts (57782af9, 395fa4f1, ab73d952); jet-level detail cut |
| K6 | M | kept | K6 | lesson kept; the scopes (D_ell, pressure region, h != s, C^1 witness) are graph facts (6394de0d, 4b2a142b, 881d8f5d, e3a277c0) |
| K7 | M | kept | K7 | lesson kept; its case list is in the graph (c0355e38, 6ba22aae, b99154b5, 6aa2ca0d, c9108d5f, ae723db4, d5eeb6cf) or results list B2, B4 |
| K8 | M | kept | K8 | lesson kept; its instances to results list A11 |
| K9 | M | merged | K9, K92 | lesson kept (counts choose the stage, never emptiness); M64's recipe shortened to "on the stratum, forced zeros first"; M64's h0 = 0 count to results list B3 |
| K10 | M | kept | K10 | lesson kept; X24/X32/X36 to results list A13; the mechanism counts are graph facts (67e22ac9, 6770bf8b, 4b2a142b) or B18 |
| K11 | M | kept | K11 | lesson kept; results to results list A14, A15 |
| K12 | M | merged | K12, K13, K17, K50 | lesson kept (the closed-line branch is (W) only); definitions and certified zeros to results list A17 |
| K13 | M | merged | K12, K13, K17, K50 | lesson kept (do not rescan); the screens and the (W) tests to results list A18-A20 |
| K14 | M | merged | K1, K14 | lesson kept (a proof must use force balance); result to results list A6 |
| K15 | M | merged | K4, K15, K16, K48 | folded into the Q5 line; result to results list A7 |
| K16 | M | merged | K4, K15, K16, K48 | folded into the Q5 line; result to results list A8 |
| K17 | M | merged | K12, K13, K17, K50 | lesson kept (work only at the named gaps); the closed branches and gaps to results list A21 |
| K18 | T | kept | K18 | lesson kept; run sizes cut (in the JOBS files) |
| K19 | T | kept | K19 | items (1)-(5) compressed; the tool names (`ax1.py --pelim`) cut; the line is cited by `qslib/engines/axis.py` |
| K20 | T | merged | K20, K54 | the slice pitfall is in drafts COMMON.md; kept the dominant-component point |
| K21 | T | merged | K21, K46 | method kept; X55/M66 details cut (graph facts 395fa4f1, cdb49a21) |
| K22 | T | merged | K22, K23 | kept |
| K23 | T | merged | K22, K23 | the list of what worked compressed; its checker pitfall moved to the K40 line |
| K24 | T | merged | K24, K25 | kept; M7's S4 detail is in graph fact aab386a4 |
| K25 | T | merged | K24, K25 | kept; the run counts are in graph fact b4e9106f |
| K26 | T | merged | K26, K47 | kept (cited by `qslib/acceptance.py`); the observation to results list A23 |
| K27 | T | merged | K38, K27 | method kept; the lemmas to results list A10 |
| K28 | T | merged | K71, K28 | lesson kept (M40's test is a filter); the re-centring identity is in the graph (c437be02, d23b8cb5, dd5bb762) |
| K29 | T | merged | K57, K29 | kept ("a stage-L claim needs a stage-L export", cited by qslib); "an engine dividing by g0 fails at g = 0" cut (named in `qslib/engines/__init__.py`) |
| K30 | T | merged | K30, K49 | lesson kept; the test itself to results list A22 |
| K31 | T | kept | K31 | `pkill -f` and running Singular through `qslib.singular.run` are in drafts COMMON.md; msolve under `ulimit -v` cut (`swarm/sw run` sets the threads); `patch`, Singular loop and buffering details cut |
| K32 | P | merged | K32, K33 | kept |
| K33 | P | merged | K32, K33 | kept; the case list cut |
| K34 | P | merged | K34, K68, K36 | kept short; the exploration-lane scope cut (the drafted process has other lane types) |
| K35 | P | dropped | - | drafts LANE.md: `NOTES.md` is the lane's memory, a fresh agent continues from it |
| K36 | P | merged | K34, K68, K36 | kept (one instance) |
| K37 | P | merged | K69, K37 | kept short |
| K38 | T | merged | K38, K27 | kept (cited by qslib) |
| K39 | T | merged | K39, K44, K85 | the lint rule is in drafts COMMON.md; kept what it does not say (master's remaining misreadings, generator bugs in valid syntax) |
| K40 | T | kept | K40 | kept, with K23's checker pitfall |
| K42 | T | merged | K42, K58, K59 | method kept; why the pivots are monomials is in the graph (cf78fbd6, 892a2711, 383be15b) |
| K43 | T | merged | K43, K61 | kept; the second target's chart is in the graph (f54f8dbc, c4655d1a) |
| K44 | T | merged | K39, K44, K85 | `-S` is in drafts COMMON.md; kept `-q 1` |
| K45 | T | kept | K45 | lesson kept; the per-locus detail is in graph facts (584ee5f0, 176699ef, 75e0c575, 634ee970, 53994033, 841e645a, 00066630) and results list B10 |
| K46 | T | merged | K21, K46 | the pitfalls kept; the per-lane recipes cut |
| K47 | T | merged | K26, K47 | kept; the escape formula is graph fact 322e3b60 |
| K48 | M | merged | K4, K15, K16, K48 | lesson folded into the Q5 line; the results are graph facts (4db99d57, 1b4e9340, 076c6e13, aae3be07, a9f7a164) |
| K49 | T | merged | K30, K49 | kept |
| K50 | M | merged | K12, K13, K17, K50 | the result is graph fact 90e8ff87 (open cases aab386a4); the lesson folded into the closed-line clause |
| K53 | T | merged | K53, K56 | kept; results are graph facts (fc3ae9bc, 5883af2c) |
| K54 | T | merged | K20, K54 | kept; M67/M68 numbers in graph facts 13abce5a, 09dced9c |
| K55 | T | kept | K55 | kept; the mirror is in graph fact 2126543d |
| K56 | T | merged | K53, K56 | kept; fault-placement detail cut |
| K57 | P | merged | K57, K29 | kept; the comparison recipes shortened, examples (M49, X51) cut |
| K58 | T | merged | K42, K58, K59 | kept (the `cleardenom` guard) |
| K59 | T | merged | K42, K58, K59 | kept (promote, specialise, never rebuild at a point) |
| K60 | T | merged | K60, K81, K83, K89 | the `-l 44` rule is in drafts CLUSTER.md (cited there); kept `-m 300` and CPU time |
| K61 | T | merged | K43, K61 | kept |
| K62 | T | kept | K62 | the `afterany` part is in drafts CLUSTER.md |
| K63 | M | kept | K63 | shortened to the pricing lesson; the decided runs are graph facts (0ff527cf, d8c90967, 97c10cc1); the E_T part is in the K66, K88 and K71, K28 lines |
| K64 | T | kept | K64 | kept; core[14]'s identity to results list B1; M69's syzygy is in graph fact 97c10cc1 |
| K65 | T | kept | K65 | shortened; the reconstruction and cross-check recipes cut; results to results list B4-B6 |
| K66 | M | merged | K66, K88 | lesson kept; results are graph facts (b439afee, d3459ac5, 1c454826, 45dd7b17) or results list B7 |
| K67 | T | kept | K67 | shortened; the tangent-cone pitfall and the M108 eliminant floor cut (M108 in graph fact 6957894c) |
| K68 | P | merged | K34, K68, K36 | kept (premises need sources) |
| K69 | P | merged | K69, K37 | evidence in git is in drafts COMMON.md; kept the `git add` pitfall and the inputs of cited runs |
| K70 | T | kept | K70 | the request rule (g = 4, line check, never weight solve mode) is in drafts CLUSTER.md (cited there); kept soundness, the line's sign, controls |
| K71 | M | merged | K71, K28 | lesson kept; the structure is in the graph (f306189d, eaaacfba, 6cde18ab, 684e7444, 2755f7f2, 049269e1) |
| K72 | T | merged | K72, K78, K86 | lesson kept; the lattice lemma to results list B8 |
| K73 | T | merged | K73, K79 | kept; result is graph fact 29d8475f |
| K74 | P | dropped | - | policy history (no time limits, 23 Nov) superseded by the drafted process (time limits in drafts LANE.md, ORCH.md) |
| K75 | T | merged | K75, K77, K80 | kept; the hidden-factor pitfall (one instance, X41) cut; results are graph facts (a43ac028, 3806c377, 90646929) |
| K76 | P | dropped | - | covered by drafts: COMMON.md (reformulate, never squeeze into memory; "internally checked"), LANE.md (`scratch/` with generator and sha256) |
| K77 | T | merged | K75, K77, K80 | kept; results are graph facts (eae5508f, b10530d6) |
| K78 | T | merged | K72, K78, K86 | lesson kept; Lemma D is graph fact edcba67e; the product reduction to results list B9 |
| K79 | T | merged | K73, K79 | kept; results are graph facts (edc3b52d, 902f1626) |
| K80 | T | merged | K75, K77, K80 | kept; result is graph fact 2b24f666 |
| K81 | T | merged | K60, K81, K83, K89 | the build policy and `-V` are in drafts CLUSTER.md (cited there); kept "a constant factor moves no wall" |
| K82 | T | merged | K82, K90 | the driver and its use are in drafts CLUSTER.md (cited there); kept CPU type and memory request |
| K83 | T | merged | K60, K81, K83, K89 | kept in one clause |
| K84 | T | merged | K84, K93 | lesson kept; the lemmas are graph facts (cec55bc5, 2e47fe33, 0ccb5a02, 0a191581, 029cccaf); M93's measurements and the plane remark to results list B13, B14 |
| K85 | T | merged | K39, K44, K85 | kept in one clause (`qslib/README.md` has the reader) |
| K86 | T | merged | K72, K78, K86 | lesson kept; M87's scan to results list B15 |
| K87 | P | dropped | - | drafts ORCH.md: a lane that edits shared code works in its own git worktree |
| K88 | M | merged | K66, K88 | lesson kept; results are graph facts (5b284e96, 4fdfb117) |
| K89 | T | merged | K60, K81, K83, K89 | qslib and the drivers set the policy; kept for direct calls |
| K90 | T | merged | K82, K90 | the quotas are in drafts CLUSTER.md (cited there); kept the checkpoint pitfalls; the copy-and-move procedure cut |
| K91 | M | kept | K91 | lesson and pitfall kept; results are graph facts (9c93afb9, 68342c39, ec538089, b5b9aa4b, d6cc5cff, bb37a100) |
| K92 | T | merged | K9, K92 | kept; results are graph facts (028c727c, f04ab334) |
| K93 | T | merged | K84, K93 | kept; results are graph facts (00066630, 00f9e6e1, 420abca6, 0e37d935, 3618a90b) |
| K41, K51, K52 | I | - | - | already gone before this cleanup (K41 removed, K51 in K23, K52 in K24); no line |

## `INDEX.md`: header, rules and the section "Tool pitfalls that can silently falsify a result"

| Entry | Action | Where now | Reason |
|---|---|---|---|
| Header, entry format, rules, tags | replaced | LESSONS.md header | one file, rewrite-only; tags dropped |
| Index lines of the K entries | replaced | the K lines | one home per lesson |
| Pitfall: msolve misreads input forms | merged | drafts COMMON.md; K39, K44, K85 line | the rule says it; the line keeps the rest |
| Pitfall: msolve `-S` | dropped | drafts COMMON.md | the rule says it |
| Pitfall: `-l 44`, buffered log | merged | drafts CLUSTER.md; K60 line | |
| Pitfall: a rerun is not a second engine | merged | K57, K29 line | |
| Pitfall: checkers that pass faulty input | merged | K40, K31, K42 lines | |
| Pitfall: controls and guards | merged | K64, K42, K59 lines; drafts COMMON.md (guard loci) | |
| Pitfall: evidence that git ignores | merged | drafts COMMON.md; K69, K37 line | |
| Pitfall: cluster jobs | merged | K69, K37; K60, K81, K83, K89; K82, K90 lines; drafts CLUSTER.md | the checkpoint driver's refusal of a second command cut (the driver enforces it) |
| Pitfall: workstation | merged | drafts COMMON.md (`pkill -f`, `swarm/sw run`); K31 line | |
| Pitfall: mod p | merged | K22, K23; K57, K29 lines | "an engine dividing by g0 fails at g = 0" cut (see K29) |
| Pitfall: sampling | merged | drafts COMMON.md; K20, K54 line | |
| Pitfall: reading jets, closure lemmas | merged | K26, K47; K45 lines | the tangent-cone pitfall cut (see K67) |
| Pitfall: numerics | merged | K21, K46; K24, K25 lines | |
| Archived and merged numbers | dropped | this table, row K41, K51, K52 | |

## `attempts.md` (the ledger of attempts per open statement)

The ledger is dropped as a whole: it is history, and the drafted process does not use it (independent lanes get no
history, drafts BRIEF_INDEPENDENT.md; brief writers search the graph, the round's reviews and the lanes' results,
drafts BRIEF_REPO.md). Its lessons were already in K entries; its results are in the graph or in the results list.

| Section | Action | Results list | Reason |
|---|---|---|---|
| Header and format | dropped | - | |
| (AX)(i) for all (h0, g0, s0) | dropped | B1, B2, B3, B6, B7, B9, B13, B15, B16, B19 | history; the rest of its results are graph facts |
| (AX)(ii-a) first target | dropped | B11, B14, B17 | as above |
| (AX0)(i) | dropped | B12 | as above |
| (AX_p) | dropped | A13, B18 | as above |
| (AXG'_10), (AXG_10), (A*_10) | dropped | A25, B20 | as above |
| Q5 | dropped | A3, A9, A12 | as above |
| Degenerate-axis cases (Q3), Theorem B | dropped | - | results in the graph (Theorem B's inputs, X53's facts) |
| Q6 | dropped | A24 | the graph has only the open question f67de93b |
| Q7, Q8 | dropped | A15, A16 | Q7's theorems are graph facts (56696956, 68ab61b5) |
| Q9 | dropped | A21 (the gaps) | |
| (W) on closed-line surfaces | dropped | A17 | M44's results are graph facts |
| Constructions | dropped | A19-A21 | |
| Trust base of the exact (AX) and (AX0) results | dropped | - | the engines are graph facts (tools and engines) |
| Closed finite statements: how they were closed | dropped | - | the statements are graph facts; the methods are lines K23, K65, K67, K43 |

## `review_log.md`

| Entry | Action | Reason |
|---|---|---|
| All sections (the round-8 migration, about 60 reviews of 20-27 Nov, the closes of rounds 9-11, the batched referee of R12) | dropped | history of edits to the knowledge base; its corrections were applied to the entries before this cleanup; the text stays in 1c3e235 |
