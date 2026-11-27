Last updated 2026-11-27 18:55 by the batched short referee of R12 (Claude Opus 5.5): section "Batched short referee of R12"

# Knowledge reviews

One section per review (`rules/ORCH.md`, "A round's life" 2): entry -> kept / rewritten / merged / archived / moved to
attempts, with the reason; then what was checked against sources and found wrong.

## Round 8 close (20 Nov): migration of `KNOWLEDGE.md` (70 entries, K1-K70) into `knowledge/`

Done by one Opus agent on the orchestrator's behalf (decision a-c of `IDEAS.md` Sec. 2). Old file: `KNOWLEDGE.md` at
commit 1bb08c2 (left in place; the orchestrator repoints the rules). Sources read: `rules/ORCH.md`, `IDEAS.md` Sec. 2,
`rounds/R9/STATUS.md`, `rounds/R8/RESULTS.md` (Sec. 3, 5, 6), `RESULTS_REVIEW.md`, `rounds/R8/LANES.md`, R8 and R1-R7
`JOBS.md`, `rounds/R1-R7/HISTORY.md`, `rounds/R9/IDEAS.md`, and for the checks below the REVIEWs of M35, M41, M45,
M49, M50, M51, X37, M48, the prior-art checks of M39-M60 and X37, referee_round3 (X15, X18, X25, X26, M31, M32),
`swarm/M31/result.md`, `swarm/M52/result.md`, `qslib/README.md`.

Counts (after the fresh check below): kept 39, rewritten 28 (8 of them merged updates or other entries), merged 2,
archived 1, moved to attempts 0
(attempt content was copied into `attempts.md`; no entry was only an attempt record). The two "Update" bullets
misfiled at the top of section C (M54 referee, M59 referee) went into K65 and K67 (and K31). Every entry now carries
"added <date> by <agent>" and, if rewritten, "rewritten 2026-11-20 by the round-8 knowledge review".

| Entry | File | Action | Reason |
|---|---|---|---|
| K1 | M | rewritten | evidence "proved (refereed)" overstated; grades now as referee_round3 (see below) |
| K2 | M | kept | |
| K3 | M | kept | |
| K4 | M | rewritten | scope: the one-torus test was tried (K48); only the Newton form is untested |
| K5 | M | rewritten | scope sharpened: 3 <= L <= 9, why (A*_9) fails (RESULTS_REVIEW item 10) |
| K6 | M | rewritten | the "price is one stage" sentence was imprecise (see below) |
| K7 | M | rewritten | Update bullets merged; "isolated" superseded; X37 case reclassified; scope fixed (check) |
| K8 | M | kept | |
| K9 | M | rewritten | "55 real of 536" corrected (see below) |
| K10 | M | kept | |
| K11 | M | kept | |
| K12 | M | rewritten | five lanes (M44 added); pointer K52 -> K24 |
| K13 | M | rewritten | scope now says (W) was tested too (the defect behind M44's first brief); dead pointer fixed |
| K14 | M | kept | |
| K15 | M | kept | |
| K16 | M | kept | |
| K17 | M | kept | |
| K18 | T | rewritten | scope: after a structural reduction the cluster did decide (CORE10, C10SYM, M52 chart B) |
| K19 | T | kept | |
| K20 | T | kept | M52's row-subset lesson removed after the check (pending M52 referee, below) |
| K21 | T | kept | |
| K22 | T | kept | |
| K23 | T | rewritten | K51 merged as (f), with its checker pitfall; (d) points to K65 |
| K24 | T | rewritten | K52 merged (a floor needs the Jacobian spectrum); plant count updated (see below) |
| K25 | T | rewritten | scope: MS10a/u/w run counts (about 370k) added |
| K26 | T | kept | |
| K27 | T | kept | |
| K28 | T | rewritten | "Real zeros of det M: open" superseded by K66 (archived as a statement) |
| K29 | T | kept | |
| K30 | T | kept | |
| K31 | T | rewritten | M50 referee's Singular update merged; the 3 GB checker abort (misfiled M59 update) moved here |
| K32 | P | kept | scope line: round 8 repeated the pattern |
| K33 | P | kept | scope line: (AX0) stated at stage 9 (M34 -> M48) |
| K34 | P | kept | already restricted to target lanes on 20 Nov |
| K35 | P | kept | scope line: M55 |
| K36 | P | kept | |
| K37 | P | kept | scope line: round-8 instances (exit status swallowed, AXm2h "COMPLETED") |
| K38 | T | kept | scope line: M50's e50 |
| K39 | T | kept | "hand-written ones included" (from K40's update) |
| K40 | T | rewritten | Update bullet merged into the lesson |
| K41 | - | archived | superseded by M46 + M49 + M50 (K53, K56): generic validity of (AX)(i) proved without weights |
| K42 | T | rewritten | "full symbolic stage-10 core needs > 3 GB" superseded by K58 / CORE10; M52 labelled unrefereed |
| K43 | T | kept | scope line: AX11R outcome |
| K44 | T | kept | "also belongs in rules/LANE.md": done, sentence dropped |
| K45 | T | kept | |
| K46 | T | rewritten | M56 referee's update merged |
| K47 | T | rewritten | M46 Prop. 5 update merged into the scope |
| K48 | M | rewritten | "injective on generic Solov'ev tori" overstated (see below) |
| K49 | T | kept | |
| K50 | M | kept | |
| K51 | - | merged into K23 | it declared itself "adds to K23"; now K23 (f) |
| K52 | - | merged into K24 | it declared itself "adds to K24"; the S4 fact stays in K24's scope and K12 |
| K53 | T | rewritten | "given (c)" restated as "relative to qexp and CORE10" (M50; RESULTS_REVIEW item 3) |
| K54 | T | rewritten | scope: for (ii-a) the census tests nr2, ni2 in the radical (RESULTS_REVIEW item 1) |
| K55 | T | kept | |
| K56 | T | kept | |
| K57 | P | rewritten | four Update bullets (M50, M53, M54, M55 referees) merged into one lesson |
| K58 | T | kept | the stale "> 3 GB locally (K42)" dropped; M50's `gexpn` caveat added |
| K59 | T | kept | |
| K60 | T | kept | "-l 44: a non-unit answer is not sound" added from `rules/LANE.md` |
| K61 | T | kept | |
| K62 | T | rewritten | "CLAIM until G4's check passes": G4 printed CHECK OK (job log, unrefereed), still CLAIM |
| K63 | M | rewritten | M60 update merged; job ID removed; cluster scope fixed; lesson restored (check) |
| K64 | T | rewritten | M59 referee's update merged |
| K65 | T | rewritten | M55 referee's update and the misfiled M54 update merged |
| K66 | M | kept | "supersedes K28" sentence moved (K28 rewritten); tracker caveat (RESULTS_REVIEW item 23) |
| K67 | T | rewritten | the misfiled M59 update merged (C7 stripping, further closure tools) |
| K68 | P | rewritten | counts corrected (see below); lesson extended: repeated work was earlier attempts |
| K69 | P | kept | |
| K70 | T | kept | evidence: soundness ACCEPTED (re-derived by the referee) stated |

File: M = `mathematics.md`, T = `methods.md`, P = `process.md`. Placement follows the old sections A / B / C.

### Checked against sources and found wrong (fixed in the new files)

1. K1, Evidence "proved (refereed; X21 audit)": referee_round3 grades X15 and X18 Theorem 1, X25's global corollary
   and Solov'ev c = 2, and X26's global theorem ACCEPTED, but formal germs (X15), all Solov'ev c > 0 (X25) and the
   genericity of the seeds (X26) only "in outline" (also `rounds/R8/RESULTS_REVIEW.md` item 11). Fixed.
2. K6, "the price with pressure is one stage: (AX_p) needs stage 11": per `swarm/M35/REVIEW.md` stage 11 is needed for
   (i) and (ii-a); (ii-b) and chart B of (ii-a) are decided at stage 10 (M47). Fixed.
3. K7: (a) "failed for ALL parameters at stage L on a finite set" is no longer true (curves: M48, M41; almost a whole
   line: M47); (b) the X37 case "(ii-a) first target on 8 h0 + g0 = 0: stage 11 ... 125 s, stage 10 native 7.7 h" was
   listed among the failures at stage L, but stage 10 holds on that line (AXP2b) and `swarm/X37/REVIEW.md` says the
   gain is not separated between chart and stage. Now listed as a cost observation only.
4. K9, "55 real of 536 for (AX)(i) at stage 9": 536 is the generic degree; the 55 real points are of the 535 points at
   (1, 6, 1) (CLAIM; `swarm/M31/result.md`, referee_round3 M32). Fixed.
5. K13: the scope did not say that round 1 tested the weak form (W) too (`swarm/M44/PRIOR_ART.md`; the round-8
   assessment names this as the cause of M44's first brief re-proposing a rescan), and "Reopen if" pointed to
   `src/qsdiag.py`, removed on 18 Nov (now `qslib.acceptance`). Fixed.
6. K24, "5 of 17 isolated plants never hit": after the calibration CALb finished, 5 of 20 (`rounds/R8/JOBS.md`,
   M38/CAL row of 18 Nov 11:41; referee_round3 M38 addendum). Fixed.
7. K48, "It is injective on generic Solov'ev tori": `swarm/M45/REVIEW.md` Error 2: shown only for 2 <= k <= 9 at
   s = 1/4, c = 2, numerically; for all k open and doubtful. Fixed.
8. K63, Scope "the cluster was not tried": true only for CORE10 in direct F4; round 7's unsplit symbolic runs of (i)
   ran on the cluster with no answer in 22-24 h (`rounds/R8/RESULTS_REVIEW.md` item 6 corrected the same sentence in
   RESULTS). Its "Reopen if" named a job ID (job state lives in JOBS.md). Fixed.
9. K68, "16 of about 20 orchestrator briefs were revised ... by their prior-art check": the 20 Nov assessment counted
   18 prior-art checks, all of which asked for changes (two "do not launch as written"), and 5 of 18 briefs repeating
   earlier work; confirmed here by the recommendation lines of the 18 `PRIOR_ART.md` files (M49, M50, M54, M55, M56
   had none). Fixed.
10. Stale but not wrong when written: K28 (real zeros of det M "open", answered by M56), K42 ("> 3 GB", answered by
    M50 / CORE10), K53 ("given (c)", answered by M50), K62 (G4's check now passed). Updated; old statements in
    `archive.md`.

Not changed, though checked: K7's census numbers (8 of 15 primes 211-283; the M41 REVIEW also counts 9 of 16 with
F_101), K43, K59 (M34's 11 h / 38 GB run), K60, K64, K65 (L1CERT numbers), K66, K67 against their REVIEWs and JOBS rows.
No evidence level was raised.

### Lessons whose placement was a judgement call

- K63 and K66 (approach limits for (AX)(i), stated in terms of F4 and real certificates) stay in `mathematics.md` as in
  the old section A; K28, K42, K43, K45, K55, K59, K61 ((AX)-specific methods) stay in `methods.md`. Both groups are
  cross-referenced in `attempts.md` under (AX)(i), (ii-a), (AX0)(i), (AX_p).
- K40 (shared library as a common mode) is a process lesson about a tool; kept in `methods.md` beside K39.
- K57 (second engines) is in `process.md` (old section C) although it is mostly about exporters and eliminations.
- M52's row-subset lesson (from an unrefereed lane) was first added to K20; the orchestrator removed it after the
  fresh check; M52's referee admitted it into K19 as item (5) ("Review of M52 (20 Nov)", below).

### For the orchestrator

- Still pointing to `KNOWLEDGE.md`: `rules/COMMON.md` l. 17, 40, 51; `rules/LANE.md` l. 10, 32, 64, 79 (K39, K44);
  `rules/REFEREE.md` l. 11, 48; `rules/ORCH.md` l. 122; the top-level `INDEX.md` l. 25; `rounds/R9/STATUS.md` l. 246;
  `rounds/R9/IDEAS.md` U2 (K7; its title still says "isolated parameters", K7 now has curves) and U3 (K42, K59). The
  K-numbers are unchanged except K41 (archived), K51 (-> K23), K52 (-> K24).

### Fresh check (20 Nov 11:48)

A fresh Opus agent checked the migration against `KNOWLEDGE.md` and the sources (findings in its scratchpad file
`knowledge_check.md`, not in the repository). The nine corrections above were confirmed. Applied on the orchestrator's
decisions:
- K63: the lesson's recommendation restored as M51's referee wrote it ("Do not brief a cluster run of the full system
  or of a plane calibration"); the migration had replaced it by "Do not brief another local direct-F4 attempt",
  following the round-8 assessment's judgement (`IDEAS.md` Sec. 2, item a), which was not adopted as a decision. The
  judgement was removed from the entry; the referee's conditions (C10SYM chart AN as the free calibration; at most one
  measurement job after an AN/B ratio) are in Scope; the newer observation (M52's split core closed (ii-a)'s plane
  chart B at 84 GB, unrefereed) is in "Reopen if". Index line changed with it.
- K7: "In every case decided so far" -> "In every case examined (Scope)"; (AX0_2)(i) shows no stage-9 curve (M59
  REVIEW verdict 7) added to "Not shown"; (R_A) moved from curves to finite sets; AXP2b marked unrefereed.
- K20: M52's lesson removed (above); M52 labelled unrefereed in K42.
- K6 (M47's planes: CLAIM mod p), K33 (M34's `theorem.md` not yet restated), K48 (no axis needed, M45 verdict 12),
  K65 (28 instead of 45 primes), K67 ("no method yet" for three parameters, as R8 RESULTS Sec. 2.1), `archive.md` K41
  ("relative to qexp and CORE10").
- Index: pitfalls added in full (K57's export-comparison rule, K39's linter blind spots, K64's controls, K19's
  guards, the remaining silent msolve misreadings of `qslib/README.md`, K65's content hash, K67's tangent cones,
  K37's target list, K31's `import *` and `pkill -f`); lines K5, K20, K63, K67 changed with their entries.
- `attempts.md`: AXP2 memory (96G / 100 GB, not 64-100 GB), PB is refereed (M47 verdict 8), M40's E_q line describes
  the second target's chart, M25 AX / AXP1 / AXm2h primes and the cancelled 48 h reruns, H9, MS10 coverage per run,
  M31 and M48 CLAIM labels; added: 34 slices (M25, M27), non-guards of CORE10, M60's in-plane line, owed checks (E_T
  point, rank C, AXP2b at 32009), CEN4 on h0 = 0, X37's point (0, 6) and h0 = 0 probe.

## 20 Nov: archive removed (the user)

`archive.md` is deleted: superseded entries are deleted, not archived; this log keeps one row per removed entry with
the reason, and git keeps the text. The removed archive (K41 in full, sentences cut from live entries):
`git show df8dad9:knowledge/archive.md`.

## Review of M52 (20 Nov)

By the referee of M52 (`swarm/M52/REVIEW.md`, Knowledge changes), who also checked M41's CEN3 and M27's AXP2b. One row
per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K7 | M | rewritten (Scope) | AXP2b refereed (CLAIM) and X37's chart decides the diagonal at stage 10 too, so the "cost only" gain is now attributed (mostly the chart); new curve instance: M52's chart L = 0 fails at stage 9 over a curve of degree >= 1124, holds at stage 10; CEN3's finite set has degree 2632 over the closure |
| K18 | T | rewritten (Scope, index line) | M52's plane chart B refereed; the generic chart of both split cores (M48, M52) gave no answer: do not resubmit it as is. Settles the candidate entry of R9 `LANES.md` C (no new number) |
| K19 | T | rewritten (item (5), Evidence, index line) | the held-back M52 lesson, admitted (decision below) |
| K31 | T | rewritten (one bullet, index line) | tool pitfall: msolve under `ulimit -v` without `OMP_NUM_THREADS` dies at start; also in the index's pitfall list (a crash read as a memory wall) |
| K43 | T | rewritten (Scope, Evidence, index line) | the first chart decides the guard line 8h0 + g0 = 0 at stage 10 in 662-771 s (X37's 180 s "no answer" was a time cap) |
| K59 | T | rewritten (one bullet, Scope, Evidence, index line) | tool pitfall: a split chart rebuilt at a point can split on another factor (M52's `chart.py --spec`); also in the index's pitfall list, since charts on different factors do not cover |
| K63 | M | rewritten ("Reopen if", index line) | (ii-a)'s split core: chart B closed (refereed), chart AN not |
| attempts.md | A | rewritten ((ii-a): M27 AXP2b, M41 CEN3, X37, M52, Over Q) | outcomes and grades after the review |

Decision on the held-back lesson ("Pending M52 referee", removed here; text in git before this change): admitted,
in K19 (formulation rules), not in K20 (sampling). The dimension count is right, a minimal-`[1]` subset is
overdetermined by one, so it is generically non-empty over a hypersurface of the parameters; but the one measurement
says that the k-robust subset is not the cheaper input (its F4 basis exploded where the full chart stayed small), so
the lesson tells a future lane to send the full chart. Evidence words: heuristic (the count) and one measurement.

## Review of M62 (21 Nov)

By the referee of M62 (`swarm/M62/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K57 | P | rewritten ("How to compare", Faults, Scope, Evidence, index line; pitfall line "A rerun ...") | M62: with the first pipeline's pivot labels the second engine's output is the same polynomials, an exact identity in seconds; the sampled ideal-level comparison becomes the fallback; a set-wise matcher passes a swap across stages (M62's prior checker, demonstrated); exporters that strip different guards agree only off the guard loci |
| K42 | T | rewritten (Scope, Evidence, index line) | M50's pipeline gives CORE10 exactly with qexp's labels (its two g0-power differences were pivot choices); 8h0 - g0 is no guard (raw D[0,3,0] = (8h0 - g0) D[0,0,1]); "(M52, unrefereed)" dropped, M52 is refereed |
| K58 | T | rewritten (one bullet, Evidence, index line; pitfall line on `cleardenom`) | a removed content is a guard unless its quotient is already a row (8h0 - g0, 2h0 - g0 in the (AX)(i) core) |
| attempts.md | A | rewritten ((AX)(i): the M43-M50 line, an M62 line, "Not tried" without OCERT on e50's core; Trust base) | the CORE10 identity and the exporter link of the exact (ii-a), (ii-b) facts are exact; (AX0) still sampled |

## Cluster-result check of CEN3c, CEN3q, G4, G4G (21 Nov)

By the cluster-result checker (`swarm/M52/REVIEW.md` and `swarm/M47/REVIEW.md`, Addenda 2026-11-21). One row per entry
touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K7 | M | rewritten (finite-set bullet of Scope, Evidence line) | CEN3 on h0 = 0 at a third prime (65519); the eliminant's F_p-roots are exactly the census hits at 229 and 251 (completeness test passed) |
| K62 | T | rewritten (Evidence) | G4's check and degree read and graded (CLAIM) in the M47 REVIEW addendum; "M47's REVIEW has no addendum" no longer true |
| attempts.md | A | rewritten ((ii-a): the M41 line and "Over Q"; (AX_p): the M47 line) | CEN3 completeness and 65519; G4 and G4G graded, guard curves of G4G identified over Q and sampled |

## Review of M63 (21 Nov)

By the referee of M63 (`swarm/M63/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K28 | T | rewritten (Lesson, Scope, Evidence, index line) | M63: with the whole re-centring vector the test is stage 10 at invariant crossing jets (z-free conditions never obstruct; proved, M63 REVIEW verdicts 1-2); v in Pi keeps two of five obstruction dimensions |
| K45 | T | rewritten (Scope, Evidence, index line) | M63: the five free coordinates are ker T_9 on the even level 8 (four) and one level-7 direction, at every jet with h g != 0 (exact) |
| K71 | M | added | M63: the invariant stage-10 obstruction is five explicit functions on the stage-9 cover; none is a unit; the structure gives meaning and counts, no decision route for (AX)(i); a 2-second exact engine for column questions |
| attempts.md | A | appended ((AX)(i) and (ii-a) first target: M63 lines) and rewritten ((AX)(i) "Not tried": U1 explained) | M63 refereed |

## Review of X39 (21 Nov)

By the referee of X39 (`swarm/X39/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K71 | M | rewritten (title, Lesson, Scope, Evidence, Reopen if, index line) | X39: the obstruction tower is explicit at every stage and finitely generated off h = s (exact, X39 REVIEW verdicts 2-6); frozen lifts omit the affine source and the image jumps at a = 0 (verdict 13, CLAIM); a generator count bounds no deciding stage (verdict 9); tool pointers (symbolic-degree engine, pooled engine) |
| attempts.md | A | appended ((AX)(i): X39 line) and rewritten ((AX)(i) "Leads": I1 tried, I20, U9-U11) | X39 refereed |

## Review of M64 (21 Nov)

By the referee of M64 (`swarm/M64/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K42 | T | rewritten (Scope, new "Why monomials" bullet, Evidence, index line) | M64: CORE10's pivots are single 2-jet block entries through a parameter-free dictionary (exact, M64 REVIEW verdicts 2, 4); other pivot rows meet the forms g0 + 8m(h0+s0), g0 + 8m(2h0+s0); 8h0 - g0 explained by the T-D syzygy (verdict 5) |
| K9 | M | rewritten (a count that worked, Scope, Evidence, index line) | M64's count (z-type rows after the T-D syzygy minus unit pivots recounted on the stratum, `strata.py`) matched every stage-9 set tested (verdicts 5, 11; dimensions CLAIM, two primes) |
| K7 | M | rewritten ("Why stage 10" bullet, "Not shown", Evidence, index line) | U2 explained only as an expected-dimension statement (M64 verdict 11, heuristic) |
| attempts.md | A | appended ((AX)(i) and (AX)(ii-a) first target: M64 lines) and rewritten ((AX)(i) "Leads": U3, U6 explained; I23, I24, U12) | M64 refereed |

## Review of X38 (21 Nov)

By the referee of X38 (`swarm/X38/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K67 | T | rewritten (title, new mod-p bullet, Scope, Evidence, index line) | X38: L + a complete line identities with an entry-degree bound are a plane certificate (lemma ACCEPTED, X38 REVIEW verdict 4); two resultants, the fibre bound (verdict 6) and weighted F4 on the residual conic decided h0 = 3 at stage 11 mod p (verdict 11, CLAIM); costs from the cluster logs |
| K63 | M | rewritten (Lesson's last sentence, Evidence, index line) | a plane of (AX)(i) was decided mod p by certificates, not by F4 (X38 REVIEW verdict 11) |
| K65 | T | rewritten (two bullets, Evidence, index line) | guarded diagonal rescaling cannot lower certificate denominators, a weighted point-lift support did (X38 theorem.md Lemma 3, REVIEW verdicts 1-2); the prior check's Pade projections were one vector (verdict 3) |
| K31 | T | rewritten (one bullet, Evidence, index line) | the workstation suspends: X38's "clock discrepancy" was a 32-min suspend (REVIEW, Errors 1; journalctl) |
| attempts.md | A | appended ((AX)(i): X38 line) and rewritten ((AX)(i) "Not tried" and "Leads": I4 tried, I25, U13) | X38 refereed |

## Review of X40 (22 Nov)

By the referee of X40 (`swarm/X40/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K72 | T | added (entry, index line; next free K73) | X40: closure of the degenerating stage-9 family by a 37-generator count and a smooth special fibre (lemma ACCEPTED, X40 REVIEW verdict 1; five fibres reduced mod 65521, two solvers, verdict 2); bounded-input against output-saturated images (lattice lemma ACCEPTED, verdict 4; samples CLAIM, verdicts 5-6). No existing entry covers degenerations in a parameter |
| K71 | M | rewritten (Lesson, Scope, Evidence, Reopen if, index line) | transport on the actual stage-9 cover examined: closure excludes no smooth sheet, the jump persists on an actual arc, F5 is no single residue (X40 REVIEW verdicts 1, 6, 7, 11) |
| K6 | M | rewritten (Lesson, Scope, Evidence, index line) | Theorem 1 needs (AX) only on the jets of the analytic solution: any finite stage per part and point, or the analytic version (X40 REVIEW verdict 13, ACCEPTED as an implication) |
| attempts.md | A | (AX)(i): statement paragraph rewritten (finite stages serve), X40 line appended, "Leads" rewritten (I20 tried; I26, I27) | X40 refereed |

## Review of M65 (22 Nov)

By the referee of M65 (`swarm/M65/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K66 | M | rewritten (title, Lesson, Scope, Evidence, Reopen if, index line) | M65: inside D_ell E_T(R) is not empty and two triples of stage-10 rows have real common zeros (certified, M65 REVIEW verdicts 2, 4, 5); "(R_A) over R open" was out of date; reality enters Theorem 1 only through the scope (verdict 1) |
| K6 | M | rewritten (Lesson, Scope, Evidence, index line) | Theorem 1 needs (AX) only where the flux Hessian at the crossing is definite: (i) on D_ell, (ii) on g (g - 4h) > 0 (M65 REVIEW verdict 1, ACCEPTED) |
| K8 | M | rewritten (Scope, Evidence, index line) | not seen for (AX)(i): its loci are real planes, its sub-systems have real points (M65 verdict 8, heuristic) |
| K46 | T | rewritten (two bullets, Scope, Evidence, index line; pitfall line "Numerics") | M65: second model by a parametric Krawczyk with exact invariants (verdict 5); arb balls and Python's max / <, Jacobian errors seen as linear Newton convergence, trackers with per-coordinate relative scales (result.md Sec. 5, 10) |
| attempts.md | A | (AX)(i): statement paragraph (D_ell), M56 line (E_T(R) clause), M65 line appended, "Leads" rewritten (I24 costed; I28-I30; U4 in part, U14, U15) | M65 refereed |

## Review of M66 (22 Nov)

By the referee of M66 (`swarm/M66/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K5 | M | rewritten (title, Lesson, Scope, Evidence, index line) | Theorem G needs (AXG'_L), whose scope has no invariant jet (M32 Remark 2); (AXG_10) adds (AX)(i); G* with an odd weight avoids it; for arcs only curves matter; first exact stage-10 statement on Y' (M66 REVIEW verdicts 6, 12, 13); M66's brief had followed the old wording (Errors 9) |
| K28 | T | rewritten (Lesson's last sentence, Scope, Evidence, index line) | the re-centring identity holds at every axis-type jet and stage; the 7 z-free rows of stage 10 never obstruct (verdicts 1-2) |
| K71 | M | rewritten (Lesson, Scope, Evidence, index line) | general axis jets examined: the same structure with complex constants, no decision; odd functionals cannot carry a sign (verdicts 3, 4, 7) |
| K21 | T | rewritten (Lesson, Scope, Evidence, index line) | certified non-extension of a certified point by fibre-constant coefficients in seconds; pitfall: fibre block at an exact solution (verdict 6) |
| attempts.md | A | section retitled "(AXG'_10), (AXG_10), (A*_10)"; statement paragraph rewritten; M66 line and Leads appended | which finite statement Theorem G / G* need (verdict 12); M66 refereed |

## Round 9 close (22 Nov): cleanup of round 9's knowledge changes

By one Opus agent of the round's cleanup cycle (`rules/ORCH.md`, "A round's life" 2), 22 Nov 09:20. Scope: every
entry that `git diff c0c4502..85ff841 -- knowledge/*.md` adds or changes, and `attempts.md` for the statements round 9
worked on. Sources read: the REVIEWs of M62, M63, X39, M64, X38, X40, M65, M66 (verdicts, errors, knowledge changes),
the addenda of 21 Nov in `swarm/M52/REVIEW.md` (CEN3c, CEN3q) and `swarm/M47/REVIEW.md` (G4, G4G), the addendum of
20 Nov in `swarm/M48/REVIEW.md`, `swarm/M67/PRIOR_ART.md`, `swarm/M61/result.md`, `rounds/R9/LANES.md`,
`swarm/sw facts render --index`. The text before this review is in commit 85ff841. Counts: kept 9, rewritten 13,
merged 0, removed 0, added 0 (two ledger lines added: M67, M61).

| Entry | File | Action | Reason |
|---|---|---|---|
| K5 | M | rewritten | the sentence "M66's brief missed the first point" is history of a brief, not a lesson (moved to the orchestrator as a process candidate); Scope wording tightened |
| K6 | M | rewritten | Lesson made one statement (state a finite statement with the scope its theorem uses: any finite stage, D_ell); added that the analytic version replaces (AX) as a whole, analytic (i) alone does not suffice (X40 REVIEW verdict 11, Errors 2); index line shortened |
| K7 | M | rewritten | (R_A) was listed only as a finite set mod 53; M65 shows it fails on a real curve E_T through a certified jet in D_ell where stage 10 excludes the jet (M65 REVIEW verdicts 4-5, "the K7 pattern"), now under curves; pointer to K6 (any finite stage); the cost-only bullet repeated K43's numbers, cut to a pointer; update trail removed |
| K8 | M | kept | checked against M65 REVIEW verdict 8 |
| K9 | M | rewritten | the M64 paragraph tightened; its duplicate "predicts expected dimensions, never emptiness" (Scope) merged into it; h0 = s0 = 0 has the pivot count only (M64 REVIEW verdict 11) |
| K21 | T | kept | checked against M66 REVIEW verdict 6 |
| K28 | T | rewritten | Scope said "(R_A) open (K66)", out of date since M65 refuted (R_A) over R (45dd7b17); Lesson reordered into one statement (the re-centring identity first, M40's test as a filter); title and index line |
| K31 | T | rewritten | the suspend bullet tightened (exact suspend times dropped) |
| K42 | T | kept | checked against M62 REVIEW verdicts 1, 2, 7 and M64 REVIEW verdicts 2, 4, 5 |
| K45 | T | kept | checked against M63 REVIEW verdict 6 |
| K46 | T | rewritten | M65 REVIEW Errors 5 (a CORE10 point certified at the midpoint parameters only; the referee's parametric Krawczyk covered the ball) added to the bullet, the index line and the pitfall line "Numerics" |
| K54 | T | rewritten (Scope, Evidence) | the generic stage-9 degree of CORE10 drops to 535 at p = 29, 41 (M67's prior-art census, whose own log summaries mislabelled these primes; `rounds/R9/IDEAS.md` U8): measure it per prime |
| K57 | P | kept | checked against M62 REVIEW verdicts 1-4, 9 |
| K58 | T | kept | checked against M62 REVIEW verdicts 6-7 |
| K62 | T | kept | checked against `swarm/M47/REVIEW.md` Addendum 2026-11-21 (G1) |
| K63 | M | rewritten | Scope still called M48's C10SYM chart AN "pending" and carried M51's referee's conditional rule; the job gave no answer at the 84000 s cap (`swarm/M48/REVIEW.md` Addendum 2026-11-20), so the rule's outcome is recorded: direct DRL F4 for (i) closed; "Reopen if" names M61/IIA10W instead of the answered request; "on CORE10" dropped from the title (M60's stage-11 core too); index line |
| K65 | T | kept | checked against X38 REVIEW verdicts 1-3 |
| K66 | M | rewritten | "no ... three-row criterion gives (i)" overstated: two triples were tested (M65 REVIEW Errors 1); the untested quadruple was censused by M67 (CLAIM) |
| K67 | T | rewritten | title shortened; Scope attributed "about 100 core-h per plane" to `rounds/R8/RESULTS.md` Sec. 2.1, but it is X38's figure |
| K69 | P | rewritten | inputs and helpers of a cited run: a cluster helper not in git left a second-engine check conditional (`swarm/M52/REVIEW.md` Addendum 2026-11-21, A3, A7), a git-ignored `.pkl` input (X40 REVIEW Errors 4), an input over 2 MB regenerated by hash (M62 REVIEW, Reruns); index line and the pitfall line "Evidence that git ignores" |
| K71 | M | rewritten | four referees' updates (M63, X39, X40, M66) merged into one statement with the four failed routes as bullets; "None is a unit on the cover" overstated: shown for CORE10's five rows, F1 and F2 among them (M63 REVIEW Errors 3); title and index line |
| K72 | T | kept | checked against X40 REVIEW verdicts 1-6 |
| attempts.md | A | rewritten ((AX)(i)) | lines in round order (X37, M62 moved); M40 line: "an E_T point at a second prime still owed" is moot, (R) is refuted exactly (accd84a5, M65 REVIEW verdict 4); M56 line; M63 line (unit overstatement, M63 REVIEW Errors 3); M67 line added (I24 census); guard locus: M64's count; "Not tried" and "Leads" split into tried in round 9 and open |
| attempts.md | A | rewritten ((ii-a) first target) | M41 line condensed (CEN3 completed, M52 REVIEW Addendum 2026-11-21); X37 line; M52 line (I12 is M61's); M63 line: "N17 = Omega_0 / nr2, CLAIM, two fibres" superseded by M64's exact identity (M64 REVIEW verdict 8, kept in the M64 line); M61 line added (paused, unrefereed, M61/IIA10W pending); "R9 `LANES.md` A1, A4": there is no A4, B2 meant |
| attempts.md | A | rewritten ((AXG'_10)) | the M66 line moved before "Not tried" |

Round 9's attempts are now in the ledger for every statement worked on: (AX)(i) (X38's plane route, M63, X39, M64,
X40, M65 with (R) / (R_A) over R, M67's census, M62 for the trust base), (ii-a) first target (M63, M64, M61 pending),
(AXG'_10) (M66), trust base (M62).

Not changed, though checked: the facts named in the edited entries (`swarm/sw facts check`: 0 errors, 1 known
warning on 0e3b3ff8). No evidence level was raised.

## Cluster-result check of M67/CENQ (22 Nov)

By the referee of M67's census (`swarm/M67/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K54 | T | rewritten (Lesson, Scope, Evidence, index line) | the quadruple census at 21 primes 29-113 (5.2 M points of the half, no hit); the predicted one-in-three detection rate measured on finite sets known to be non-empty (two triples of CORE10 rows, one with a certified real zero: each seen at 7 of 21 primes); 0.1 s per point for msolve -g 1 on the 9-row subsystem (M67 REVIEW verdicts 3, 5, 6) |
| K66 | M | rewritten (Scope: the census sentence; Evidence trail) | "no common zero over the closure of F_p at six primes" -> at the F_p-points of 21 primes, with a pointer to fact 09dced9c (verdict 5) |
| attempts.md | A | rewritten ((AX)(i): M67 line; "Not tried") | the census extended to 21 primes on the cluster (M67/CENQ); the census option removed from "Not tried" (done), the line-test option kept (R10 IDEAS I17) |

## Review of M71 (22 Nov)

By the referee of M71 (`swarm/M71/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K38 | T | rewritten (title, Lesson, Scope, Evidence, index line) | M71: the Cartesian second engine made symbolic by parametrising it by the line functions ((L13) and Lemma 3 with all jets of stage <= 7 at a general point, 0.2 s; M71 REVIEW verdict 6, ACCEPTED); exporter rows checked against an independent recipe (verdict 5); pitfall: per-variable fraction-free multipliers leave a spurious complex factor ((a + i) in M25's T11, D11) |
| K6 | M | rewritten (Evidence) | Theorem 1 and Theorems A0, A0^(2), A0^(M) ACCEPTED as implications once M25's part was proved (M71 REVIEW verdicts 11-13); "proved in outline" was out of date |
| attempts.md | A | "Trust base of the exact (AX) and (AX0) results" rewritten (first bullet; M71 line; last bullet with I14, I35) | M71 refereed: M25's Theorem-1 part and Fact E ACCEPTED; 7a77245e split |

## Review of M70 (22 Nov)

By the referee of M70 (`swarm/M70/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K45 | T | rewritten (Lesson, Scope, Evidence, index line; pitfall line "Reading jets") | the gap is closed exactly for Pi and E_T on h g s != 0 (M70 REVIEW verdict 3); at h = 0 the family grows to six and e7_5 enters N0 (verdict 5) |
| K63 | M | rewritten (Lesson, Scope, Evidence, Reopen if, index line) | the E_T formulations die at 3 GB on a line already and E_T's components have degree >= 126 mod p (verdicts 6-7): reducing (i) to E_T does not shrink a plane |
| K42 | T | rewritten (Scope, Evidence, index line) | M40's engine has the same monomial-pivot structure in both sectors, exact cores in about 3 min (verdicts 2-3) |
| K73 | T | new (index line; next free K74) | an F4-free method that worked: Newton branches mod p and a relation finder bound a curve's degree, with a planted-curve control (verdict 6); no entry fitted |
| attempts.md | A | (AX)(i): M70 line appended; guard-locus line (ET0, M70/ET_H0); open leads (I39-I41, U20) | M70 refereed |


## Short referee of M68, M69, M73 (22 Nov)

By the batch referee of the prior-art checks M68, M69, M73 (`swarm/M68/REVIEW.md`, `swarm/M69/REVIEW.md`,
`swarm/M73/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K54 | T | rewritten (Scope's last sentence, Evidence, index line) | M68 refereed: a third of CORE10's stage-9 fibres at p = 43, 47 degenerate (escape cone D about 14/p, branch locus B about 0.8/p; CLAIM), the cover's monodromy S_536 (exact, accepted in outline) gives 1 - 1/e for an F_p-rational sheet (M68 REVIEW verdicts 1-5) |
| K64 | T | rewritten (Lesson's last sentence, Scope, Evidence, index line) | M69 refereed: two certificate orders share an artefact locus when one syzygy of the support lies in both column sets (X38's quadric cone; CLAIM mod p; M69 REVIEW verdicts 1-2, 6) |
| attempts.md | A | (AXG'_10) statement paragraph: the odd weight and Prop. Z point to the new implication facts a9af98f1, 313adedb and their hypotheses 58ff8e19, af717400 | task B of the batch (M66 REVIEW verdicts 12, 13 made implication facts) |
| K73 | T | rewritten (Scope, Evidence) | a branch carries no information about another function beyond its value at the start point (M73 REVIEW verdict 4) |
| attempts.md | A | (AX)(i): M68, M69, M73 lines; "Not tried" (other planes closed, F_p(h0) walled) and the open leads (U8, U13 explained, I41 answered; U18, U19 open) rewritten | M68, M69, M73 refereed |

## Review of X41 (23 Nov)

By the referee of X41 (`swarm/X41/REVIEW.md`, Knowledge changes). One row per entry touched. Proposed process text on
lane length, cluster requests and internal audits is in the REVIEW for the orchestrator's K74 (not edited here).

| Entry | File | Action | Reason |
|---|---|---|---|
| K75 | T | new (index line; next free K76) | a method that worked where K63/K67 had no route for a two-parameter projection: reduction to a rank-9 free algebra, norms, finite/proper models, Galois transport (X41 REVIEW verdicts 3-9); no entry fitted (K67 is certificate-based) |
| attempts.md | A | (AX)(i): X41 line; open-leads paragraph (I3 tried, I43 answered in part) | X41 refereed |

## Review of M75 (23 Nov)

By the referee of M75 (`swarm/M75/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K77 | T | new (index line; next free K79) | a method that worked: linearising in (background monomial) x unknown gives injectivity at every background by linear algebra and gcds, exact and generic, where whole-chart msolve runs did not finish in 3 GB (M75 REVIEW verdicts 2-3, ACCEPTED); no entry fitted (K65/K67/K75 are certificate and norm methods) |
| K78 | T | new (index line) | a route that decides nothing: the face system's leading systems at infinity for escape along L at stage 11, and the product-coordinate reduction that replaces them (M75 REVIEW verdicts 9-11); K47/K53 are about other escapes |
| attempts.md | A | (AX)(i): M75 line; open leads (I43 tried by M75; I49-I52; U23, U24) | M75 refereed |

## Referee of checks without a lane: M74, M77, M78, the panel filter (23 Nov)

By the referee of checks without a lane (`rounds/R10/CHECKS_REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K78 | T | rewritten (index line) | M78's Lemma D (ACCEPTED, verdict 7): with the quadratic terms the raw generator-level leading systems along L are the face ones off explicit curves, so they only exclude (raw face cones without torus zeros) and never show escape; the reduced-coordinate classes of M75 are not covered (Errors 2-3) |
| K71 | M | rewritten (a fifth failed way; index line) | M74 (verdicts 1-3): the odd stage-10 block has no jet-independent row in (dP, du11), so rank C <= 26 has no stage-11 analogue |
| attempts.md | A | (AX)(i): lines M74, M77, M78; open leads (I42, I48, I52 tried) | the three checks refereed |

## Review of M76 (23 Nov)

By the referee of M76 (`swarm/M76/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K77 | T | rewritten (index line) | M76 (verdicts 3-5): Macaulay-linearising all parameters but one makes the contents univariate, so exceptional sets become exact by factor comparison and number-field rank tests (the five lines exact in seconds; the chart off a finite set); its walls (r-only chart in Python, Singular over Q) and the pivot-order artefacts recorded |
| attempts.md | A | (AX)(i): M76 line; open leads (I49, I50 tried) | M76 refereed |

## Review of S1 (23 Nov)

By the referee of S1 (`swarm/S1/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K55 | T | rewritten (and index line) | S1 (verdict 10): the sign symmetry is the mirror z -> -z through the osculating plane at the crossing (exact), so it holds for every stage, part and engine |
| attempts.md | A | (AX)(i): S1 line | S1 refereed: dictionary (= M32 Sec. 2, now jet-intrinsic), no physical reading of the ledger's loci, iota_1 not a symmetry of D (CLAIM) |
| attempts.md | A | Q8 line rewritten | X8's entry said "third-order solutions, fourth-order floor" (its brief's title); its result is no third-order solution in one stellarator-symmetric QA basin (CLAIM); X31 V2 and S1's P1 (I53) added |
| K68 | P | kept | S1 ran without a prior-art check (the user's choice) and re-derived M32 Sec. 2 (round 3) as new: one more instance of "never skip the check for a new question"; no rewrite needed |

## Review of M79 (23 Nov)

By the referee of M79 (`swarm/M79/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K79 | T | new (index line) | M79 (verdicts 1-5): numerical monodromy sized E_T's fibre over h = 1 where F4 (P43) and censuses could not; the referee's complex Krawczyk made 6341 of its points exact; within-run capture-recapture failed; unrecorded detours made cluster edges irreproducible |
| K63 | M | rewritten (index line) | M79 (verdicts 1-2): E_T has more than 10^4 points over h = 1 (exact), its component through M65's jet at least 183889 (numerical): no plane section of E_T is in reach; P43's death and P31's prospects recorded |
| K54 | T | rewritten (scope) | M79 (verdict 1): the censuses' O(1) E_T points per plane against more than 1e5 over C: a census cannot size a plane section |
| K73 | T | rewritten (scope, reopen) | M79 (verdict 1): E_T's degree over h is at least 183889, far past the relation finder; the Hermite-Pade extension is moot for E_T |
| K46 | T | rewritten (a bullet over C; scope; index line) | M79 and its referee: float64 suffices in M70's kernel form; in the raw 56 x 56 system only with column scaling and not near s = 0 or at huge jets; complex Krawczyk at 400 bits in 2 s a point |
| attempts.md | A | (AX)(i): M79 line; I44 tried; I56, U26 in the open leads | M79 refereed |

## Review of M80 (23 Nov)

By the referee of M80 (`swarm/M80/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K80 | T | new (index line) | M80 (verdicts 1-6): a finite exceptional set known only as common zeros of multipliers certified without locating it (generic rank, reduction mod one prime, l-adic Newton-polygon integrality, local tests, all reductions enumerated); 5dcb6653 proved |
| K77 | T | rewritten (one sentence, evidence, index line) | the unlocated finite set of the two-parameter form is now decided by K80 |
| K78 | T | rewritten (one pointer) | the n = 8 case of M64's product reduction: the v_s0 = 0 half now holds for every g0 != 0 (5dcb6653 proved) |
| attempts.md | A | (AX)(i): M80 line; open leads: I49 worked | M80 refereed |

## Review of M81 (23 Nov)

By the referee of M81 (`swarm/M81/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K66 | M | rewritten (lesson, scope, evidence; index line) | M81 (verdicts 1, 4, 6): stage 10 excludes all 1237 certified real E_T points over h = 1, every row takes both signs and follows no sign of g, s, g - 4h + 4s, q, r; the arcs (numerical) |
| K46 | T | rewritten (two bullets, scope, evidence; index line) | M81 and its referee (verdicts 2, 3, 8, 9): CORE10's point by elimination, uniqueness of the (nr2, ni2) match only in arb; float64 fails on CORE10's stage-9 core; Krawczyk PASS gives rank C_I = 26; E_T box radius relative to max(|m|, 1) |
| attempts.md | A | (AX)(i): M81 line; I56 tried; I58, U28, U29 in the open leads | M81 refereed |

## Review of M84 (23 Nov)

By the referee of M84 (`swarm/M84/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K81 | T | added (index line) | M84 (verdict 1): msolve master 0ae16f24 runs the same F4 pair structure 4.2-6.1x faster on two lines (preprocessing 19-25x, +30-38 % memory); it reorders the algorithms assessment's solver options; `-V` says 0.11.0; `--elim-drl` |
| K82 | T | added (index line) | M84 (verdict 2): DMTCP checkpoint/restore and continuation reproduce the reference's F4 statistics; same CPU type; the driver does not bind images to the command (Errors 2-3) |
| K83 | T | added (index line) | M84 (verdict 3): Groebner.jl traces no gain; 16-bit-prime traces replay nowhere else; plain Groebner.jl as a second engine for lines |
| K39 | T | rewritten (scope, evidence; index line) | M84 (verdict 4): master's parser status (20 of 30 refused, 10 silent, 1 new silent) |
| K44 | T | rewritten (title, a `-q 1` bullet, scope, evidence; index line) | the algorithms assessment's `-q 1` finding (refuses inhomogeneous input, segfaults on a homogeneous toy), reproduced at 65521 by this referee |
| K31 | T | rewritten (the `swarm/sw run` bullet; index line) | M82's check: `ulimit -v` killed FLINT builds at 0.8-1.3 GB resident; `swarm/sw run` caps resident memory by cgroup since 23 Nov |
| INDEX tool pitfalls | - | rewritten (msolve bullet, cluster bullet, workstation bullet) | master's silent forms; engine identity (`-V`) and checkpoint-tag reuse; `ulimit -v` against FLINT |
| attempts.md | A | (ii-a) first target: M84 line | M84 refereed; plane runs pending |

## Orchestrator, lane policy (23 Nov)

By the orchestrator on the user's instruction (no time limit and no checkpoints for lanes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K74 | P | rewritten (title, lesson's rules sentence, evidence line; index line) | the user dropped time budgets and checkpoint reviews; the referee at the end stays; usage recorded per lane |

## Cluster-result check of M81/ARCS (24 Nov)

By the cluster-result checker of M81/ARCS (`swarm/M81/REVIEW.md`, cluster-result check). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K66 | M | numbers and scope rewritten (1464 points, 23 arc points, the cluster arcs; "not tested" list; index line) | cluster M81/ARCS: 227 more certified real E_T points over h = 1, all excluded by stage 10; arcs through all 1127 |
| K46 | T | one clause added to the tracker bullet (re-tracked arcs leave the recorded path; certify and compare); scope, evidence | 4 of 195 re-tracked cluster half-arcs diverged (code version, machine) |
| attempts.md | A | (AX)(i): M81 line, the cluster outcome | M81/ARCS checked |

## Review of M83 (24 Nov)

By the referee of M83 (`swarm/M83/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | T | new (index line) | M83 (verdicts 1-16, Errors 1): the one-prime integral-model route: thick-boundary Corollary T, (T1) by D(t)-certificates, (T2) by Lemma G' over Q(t), adapted charts to order 1; the reconstruction wall for e-graded units; residue classes, not values; joint grading of the wt-top forms on the plane |
| INDEX | - | next free entry K85 | K84 added |
| attempts.md | A | (ii-a) first target: M83 line | M83 refereed; RECON400, RECON72 utT, Z2U pending |

## Review of M85 (24 Nov)

By the referee of M85 (`swarm/M85/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | T | rewritten (index line too) | M85 (verdicts 1-10): (T2) in family form has no exceptional classes; Lemma E and Lemma R where bases in Q[x, t] are out of reach; only the roots of D remain, theta = product removes them at corners; reconstruction form (block order) diagnosed; one-prime proofs must close every class whatever the region of interest |
| attempts.md | A | (ii-a) first target: M85 line | M85 refereed; item 3 pending on nine cluster answers |

## Round 10 close (24 Nov): cleanup of round 10's knowledge changes

By one Opus agent of the round's cleanup cycle (`rules/ORCH.md`, "A round's life" 2), 24 Nov 16:58. Scope: every entry
that `git diff 436aac3..c666417 -- knowledge/*.md` adds or changes, and `attempts.md` for the statements round 10
worked on. Sources read: the REVIEWs of M70, M71, X41, M75, M76, S1, M79, M80, M81, M84, M83, M85 (verdicts, errors,
knowledge changes, open ends), `rounds/R10/CHECKS_REVIEW.md`, `swarm/M72/PRIOR_ART.md`, `swarm/M82/PRIOR_ART.md`,
`rounds/R10/STRATEGY_i.md` Sec. 0, `rounds/R10/container_theorem.md` Sec. 1, `rounds/R10/LANES.md`, the OUT rows of
`rounds/R10/JOBS.md` (M61/IIA10W, M70/*, M84/MPLANE, M84/PCAPCK, X41/*, ORCH/ckfix), the header of
`swarm/M84/cluster/msolve_ckpt.sbatch`, `swarm/sw facts render --index`. The text before this review is in commit
c666417. Counts: kept 18, rewritten 10 (and the methods header, one pitfall line), merged 1 (a duplicate of K79 into
K46), removed 0, added 0 (ledger: three lines added, M72, M82, the strategy assessment).

| Entry | File | Action | Reason |
|---|---|---|---|
| K6 | M | kept | checked against M71 REVIEW verdicts 11-13; update trail cut to the last rewrite |
| K63 | M | rewritten (Lesson, Scope, Evidence, Reopen if, index line) | the E_T walls now include the cluster's (M70/ET_LINES no answer at 80000 s, 75-92 GB; ET_PLANES P43 out of memory at 398 GB; P31 cancelled); "every E_T form died at 3 GB on a line" was too broad (reduce_ff was measured on a plane, M70 REVIEW verdict 7); the Reopen condition "the weighted order decides a plane of a split chart at cluster scale (M61/IIA10W)" has fired for (ii-a) (job log), so the untried analogue for (i) is named; E_T's size pointed to K79 instead of restated |
| K66 | M | rewritten (Scope, Evidence) | numbers checked against M81 REVIEW verdicts 1, 4, 6 and fact b439afee; the arc paragraph tightened; Evidence said "at 1237 points"; it is 1464 (cluster-result check, verdict C2) |
| K71 | M | kept | checked against `rounds/R10/CHECKS_REVIEW.md` verdicts 1-3; bullet punctuation; trail cut |
| methods header | T | rewritten | `qslib/README.md` named twice |
| K18 | T | rewritten (Scope, Evidence, index line) | "the generic chart of both split cores did not decide" is out of date for (ii-a): in a weighted order M52's chart AN plane gave `[1]` at 65521 in 23 h / 111 GB (M61/IIA10W) and with master at both primes in 6-7 h (M84/MPLANE); job logs, no cluster-result check yet |
| K42 | T | kept | checked against M70 REVIEW verdicts 2-3; trail cut |
| K70 | T | rewritten (Lesson bullet, Scope, Evidence, index line) | "Not tried: the cluster" and "planes not" out of date: (ii-a)'s chart AN plane closed in the weighted order on the cluster (job log) |
| K73 | T | kept | checked against M70 REVIEW verdict 6, M73 REVIEW verdict 4, M79 REVIEW verdict 1; trail cut |
| K55 | T | kept | checked against S1 REVIEW verdict 10 |
| K45 | T | rewritten (one phrase, Evidence) | "not known (not at the 26 F_31-rational jets)" was ambiguous: rank N0 was constant in e7_5 there (M70 REVIEW verdict 5, Errors 4) |
| K39, K44, K83 | T | kept | checked against M84 REVIEW verdicts 3, 4, 6 |
| K60 | T | rewritten (title, Lesson, Scope, Evidence, index line) | at plane size the pair cap cost time, not memory: 0.11.0 on the IIA10W plane 23 h / 111 GB with `-m 300`, 6 h 26 / 129 GB without (M61/IIA10W against M84/PCAPCK; one run each, job logs); M84 REVIEW verdict 5 had only the trend |
| K81 | T | rewritten (Lesson, Scope, Evidence, index line; "Reopen if" dropped) | the plane runs ended (master 7 h 22 / 183 GB at 65521, 6 h 09 at 65519: 3.1x and +65 % memory against 0.11.0's 23 h / 111 GB; job logs), inside the expectation the Reopen line set; master without a pair cap not run; the algorithms-assessment ranking sentence tightened |
| K82 | T | rewritten (the tag bullet, the image bullet, Scope, Evidence, index line) | the driver was fixed after M84 REVIEW Errors 2-3 and tested (ORCH/ckfix: another command refused, exit 4; only images newer than the CPU signature restored); only directories started before 11-23 21:31 keep the old pitfall; the 132 GB plane image counted in Slurm's peak (M84/PCAPCK) |
| INDEX pitfalls, "Cluster jobs" | - | rewritten | as K82: the silent tag-reuse path now exists only for directories older than 11-23 21:31 |
| K31 | T | kept | checked against `swarm/M82/PRIOR_ART.md` "What is new"; trail cut |
| K38 | T | kept | checked against M71 REVIEW verdicts 5-6 |
| K64 | T | kept | checked against M69 REVIEW verdicts 1-2, 6; trail cut |
| K75 | T | kept | checked against X41 REVIEW verdicts 3-9; "Reopen if: n/a" removed (the format omits it) |
| K77 | T | rewritten (format) | the M76 part, the pivot-order remark and the "sufficient only" limits stood as loose paragraphs outside Lesson/Scope; now sub-bullets of the Lesson; superseded f835a25f named as such in Evidence; CHARTELIM's cancellation noted |
| K80, K78 | T | kept | checked against M80 REVIEW verdicts 1-6, Errors 1 and `rounds/R10/CHECKS_REVIEW.md` verdicts 7-9 |
| K84 | T | rewritten (Lesson, Scope, Evidence, index line) | the per-unit state on g0 = 6 is a ledger matter (moved to `attempts.md`, M85 line); M83 REVIEW Errors 2 (a reconstruction validates p only if p is not among its dropped primes) added to the reconstruction bullet; M85 REVIEW Errors 1 (Lemma R's reducedness sufficient, not necessary) stated where Lemma R is; index line without results |
| K54 | T | kept | checked against M67 REVIEW verdicts 5-6, M68 REVIEW verdicts 1-5, M79 REVIEW verdict 1; trail cut |
| K46 | T | kept (one number) | M79's certified points: "about 5000" -> 6341 (M79 REVIEW verdicts 1-2); trail cut |
| K79 | T | merged | its raw-system Krawczyk and float64 pitfalls repeated K46's "over C" bullet; replaced by a pointer to K46 |
| K74, K76 | P | kept, not edited | process entries of the orchestrator (the user's decisions of 23-24 Nov); suggestions in the report to the orchestrator |
| review_log, Review of M85 | - | corrected | K84's file is T (methods), not M |
| attempts.md | A | rewritten ((AX)(i)) | header names `rounds/R<n>/JOBS.md` and lane-own job logs; statement paragraph: the container form 30948700; M70 line: "Pending on the cluster" replaced by the outcomes (no answer on lines, plane OOM, P31 cancelled); guard locus: ET0 no answer at both primes; M73 line: ET_LINES gave no answer; M75 line: f835a25f superseded, the remaining exactness done by M76, M80; X41 line: its later requests over Q ended without answers; new line: the strategy assessment (`rounds/R10/STRATEGY_i.md`, unrefereed) and the container form |
| attempts.md | A | rewritten ((ii-a) first target) | M61 line: M61/IIA10W answered at 65521, no answer at 65519, rerun; M84 line: the three plane runs ended `[1]` (job logs, no check yet); new lines M72 and M82 (prior-art checks without a lane that priced K67 over Q at stages 10 and 11: walled / not launched; neither was in the ledger, M82's own search noted it); M83 line: the pending jobs and "Next" moved to M85, Errors 1 and 5 named; M85 line: "closed at every class" overstated for crt (off the roots of its D) and Bs (at t0 = 3, F_p-rational classes in outline), REVIEW verdicts 3, 5, 6; pointer to the new fact 3bf648c8; "Over Q: nothing yet. Plan: K67 on charts B and AN (measure D first)" replaced (measured by M72, M82) |

Round 10's attempts are in the ledger for every statement worked on: (AX)(i) (M67's census at 21 primes, M68, M69, M70,
M73, X41, M75, M76, M80, M74, M77, M78, S1, M79, M81, the strategy assessment), (ii-a) first target (M61's cluster
answer, M72, M82, M84, M83, M85), the trust base (M71), Q8 (S1's proposal), (AXG'_10) (the implication facts of M66).

Not changed, though checked: the facts named in the edited entries (`swarm/sw facts check`: 0 errors, 1 known
warning on 0e3b3ff8). No evidence level was raised; job-log readings are labelled as such.

## Review of M90 (24 Nov)

By the referee of M90 (`swarm/M90/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K31 | T | rewritten (the two Singular bullets, evidence; index line) | `qslib.singular.run` replaces the lanes' runners (verdict 1); two silent Singular traps found by the referee: an identifier that shadows a ring variable, a non-prime characteristic replaced by 32003 under `--no-warn` (Errors 1, 3) |
| K40 | T | rewritten (lesson, evidence; index line) | `qslib.singular`'s converters and `check_basis` are part of the library's common mode; the user's decision on referees' use of the runner (verdict 1) |
| K81 | T | rewritten (the `-V` and `-e` bullets, evidence; index line) | the build is now recorded by `Run.summary()`, the CLI and gen_solve's header; `run_msolve(elim_drl=)` (verdict 3) |
| K85 | T | added (index line) | msolve's `-P 1` conventions: the sign, reordered variables, the added variable `A`, the radical (verdict 4; the referee's substitution checks) |
| INDEX tool pitfalls | - | rewritten (Singular checkers bullet, cluster bullet) | Errors 1 and 3; K85 |

## Cluster-result check of M61/IIA10W 65519d (25 Nov)

By the cluster-result checker of M61/IIA10W 65519d (`swarm/M84/REVIEW.md`, Addendum 2026-11-25). One row per entry
touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K18 | T | rewritten (Scope, Evidence, index line) | the chart AN plane is `[1]` by 0.11.0 at 65519 too (37 h), checked; "master-only at 65519" was out of date |
| K70 | T | rewritten (Scope, Evidence, index line) | the plane at 65519 (37 h, 111 GB); both plane runs cluster-result checked |
| K60 | T | rewritten (one sentence in the Lesson, Evidence, index line) | the same capped 0.11.0 run took 23 h at 65521 and 37 h at 65519 with equal pair counts (node variance at least 1.6x); "no cluster-result check yet" was out of date (addendum 24 Nov) |
| K81 | T | rewritten (Lesson parenthesis, Scope, Evidence, index line) | plane at 65519: master 6.1x faster than 0.11.0; pairs reduced differ there (391889 against 392186), so "same pair counts" was too strong; "no cluster-result check yet" was out of date |
| attempts.md | A | rewritten ((ii-a) first target: the M61 and M84 lines) | M61/IIA10W 65519d `[1]`, checked; b9112a7a CLAIM at two primes |

## Review of M89 (25 Nov)

By M89, referee of `swarm/M64/review/ref_u2jet_sym.py` (`swarm/M89/REVIEW.md`, Knowledge changes). One row per entry
touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K57 | P | rewritten (one sentence in Scope) | an all-symbolic second engine in sympy is cheap on sparse polynomial rings (0.4 s), not on expressions (unfinished in 25 min) (verdict 1) |
| attempts.md | A | rewritten ((ii-a) first target: Statement) | Theorem 1 needs the first target only over pi(E_A(R)) cap D_ell,0 (4fdfb117, verdict 2) |

## Referee of M61 (25 Nov)

By the referee of M61 (`swarm/M61/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K70 | T | rewritten (new bullet on the weight scale, Controls bullet, Scope, Evidence, index line) | x2 = (4,8,2,2,4) against x1 = wsearch's vector: a generic line of (ii-a)'s chart AN 2.2x faster at half the memory, and the plane closed at x2 (verdict 9); a planted finite set is a cheap control in the weighted path (verdict 4), so "a K64 control at the decided weights is out of reach" was too strong; "lane unrefereed" out of date |
| K63 | M | index line only ("job log" -> "checked") | M61/IIA10W is cluster-result checked (`swarm/M84/REVIEW.md` addenda 24-25 Nov) |
| attempts.md | A | rewritten ((ii-a) first target: the M61 line, the M83 line's sentence on the (u) input) | M61 refereed; deliverable 1 reproduced (3bf648c8); stratum (u) on g0 = 6 rests on checked runs at both primes |

## Short referee of M87's prior-art check (25 Nov)

By the short referee of M87's prior-art check (`swarm/M87/REVIEW.md`; Route C, no lane). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K86 | T | new (index line) | a decided plane's own leading-order systems are generator-level artefacts at every edge (its ideal is (1) in the torus); Route C's edges need the family with h0 - c a variable; in equal characteristic (T1) is automatic, (T2) carries the content (verdicts 1, 3; Errors 3-5) |
| INDEX | - | next free entry K87 | K86 added |
| attempts.md | A | new line ((AX)(i): M87) and one sentence in "Not tried" (I76) | Route C not launched (the user, 25 Nov): its frame accepted in outline, B5 added, the first test's exclusions only; R11 I76 open |

## Short referee of M92's prior-art check (25 Nov)

By the short referee of M92's prior-art check (`swarm/M92/REVIEW.md`; I70, the restricted container E_A, no lane).
One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K45 | T | rewritten (title, Lesson, Scope, Evidence; index line; pitfall bullet "Reading jets") | on s = 0 the free set changes (e7_0 replaces e7_4): models that hold e7_4 = 0 are singular there (rank 27 mod p at random points, two engines; verdict 4) |
| K54 | T | rewritten (one sentence of Scope, Evidence; index line) | a census counts about one F_p-point per Q-component, never a size; M40's s = 0 census covered 913 of 2756 points, not F_53^2 (verdict 5) |
| K88 | M | new (index line) | E_A is E_T's trace on s = 0 (outline), with a certified real point in D_ell,0 and of the order of 5e4 complex points (heuristic): no small finite job (verdicts 1-3) |
| INDEX | - | next free entry K89 | K88 added |
| attempts.md | A | header sentence of the (ii-a) first target rewritten; new line (M92) | I70 tried by the prior-art check; premise refuted |

## Referee of M91 (25 Nov)

By the referee of M91 (`swarm/M91/REVIEW.md`; the msolve master suite, master as the fail-closed default). One row per
entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K81 | T | rewritten (the suite-and-tooling bullet, Scope's "not measured", Evidence; index line) | master is the default of qslib and the drivers, run only with a fingerprint pass of M91's suite (PASS on ws, v3, spr, znver4; reproduced, nine injected faults caught: REVIEW verdicts 1-3); gen_solve's header has the build since M90 |
| K44 | T | rewritten (title, Lesson, Scope, Evidence; index line; pitfall bullet) | master's `-S` = 0.11.0's on three toys at two primes, and both saturate one of them ((xy - x, xz - 2x; x) -> (y - 1, z - 2)): "returns the first k-1 polynomials" was too strong (REVIEW verdict 7, reproduced) |
| K39 | T | rewritten (Scope, Evidence; index line; pitfall bullet) | master also misreads exponents >= 65536 and a non-prime characteristic (13 forms), and its column is pinned by the suite since M91 (REVIEW verdict 1) |
| K82 | T | one sentence (Lesson bullet), index line, pitfall bullet | the driver now refuses to continue a directory without a cmd file unless `MSOLVE_VER` is given (this review's fix; REVIEW Errors 3) |
| K89 | T | new (index line; pitfall bullet "Cluster jobs") | OpenMP spin-wait of master at 16 threads on AMD EPYC 7352 nodes, 12-22x, removed by `OMP_WAIT_POLICY=PASSIVE` (M88/W11H3T, W11H3L logs; REVIEW verdict 5) |
| INDEX | - | next free entry K90 | K89 added |


## Review of M86 (25 Nov)

By the referee of M86 (`swarm/M86/REVIEW.md`, Knowledge changes). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | T | rewritten (two Lesson bullets, Scope, Evidence, Reopen if; index line) | M86 (verdicts 1-12): (T2) decided at the associated primes of the special fibre (bases over Q(t) for dominating primes, transfer for vertical ones); theta = T U at bad corner points by Proposition K with mod-p tests of a minute; the class t = 3 mod v closed; costs; the Reopen condition "cut, cvt at t = 3 resist Lemma R and its length version" did not fire and is replaced |
| attempts.md | A | (ii-a) first target: M86 line; "Over Q" line | M86 refereed; item 3 decided yes at 65521 (CLAIM) |

## Short referee of M95's prior-art check (26 Nov)

By the short referee of M95's prior-art check (`swarm/M95/REVIEW.md`; I27, closure at singular crossing fibres, no
lane). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K72 | T | rewritten (title, Lesson, Scope, Evidence, new Reopen if; index line) | Lemma K ACCEPTED (verdict 1): with the generator bound the expected dimension of the crossing locus suffices, no smoothness; the total family, not a frozen slice (frozen and total closure differ on h0 = 0; at folds only smoothness differs: verdicts 4-5, Errors 2); silent at L and at stage >= 10 (verdicts 4, 6) |
| K71 | M | two sentences (Scope "Not examined", Reopen if) | closure at singular fibres examined at stage 9 (M95); what remains is stage >= 10 at a point of Z |
| attempts.md | A | new line ((AX)(i): M95) | I27 answered at stage 9 by the prior-art check, no lane (the user, 26 Nov) |

## Referee of M94 (26 Nov)

By the referee of M94 (`swarm/M94/REVIEW.md`; the edge g -> 0 of E_T(R), exploration lane). One row per entry
touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K91 | M | new (entry and index line) | no entry covered CORE10's normalisation or the wall g0 -> 0; changes Route B's decisions (divide rows by g h^a s^b; plan the edge through (AX0)'s stage-9 jets, not more arcs): verdicts 4-11 |
| K66 | M | one clause in Scope | its "no common near-zero away from g s ~ 0" read the small rows near g ~ 0 as unexplained; they are CORE10's factor (verdict 10) |
| INDEX header | - | "next free K90" -> K92 | K90 existed already |
| attempts.md | A | new line ((AX)(i): M94) | the edge g -> 0 of Route B, where it stopped, scope |

## Referee of M96 (26 Nov)

By the referee of M96 (`swarm/M96/REVIEW.md`; the anatomy of stage 10 of (AX)(i), exploration lane). One row per entry
touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K71 | M | rewritten (title, a sixth item, Scope, Evidence, Reopen if; index line) | its "naming the obstruction does not decide (i)" is now false off E_T: the identity S v = L F puts every common zero of F1..F4 into E_T (verdicts 3-6); where it stops (E_T, heuristic: verdict 10) is the decision-relevant part |
| K45 | T | one clause in Scope; index line | the constancy of Pi on the free family now has a reason (the family moves M inside col C, verdicts 1-2), and its failure mode at s = 0 a candidate mechanism |
| attempts.md | A | new line ((AX)(i): M96) | the identity route of U2, where it stopped (E_T), scope |

## Short referee of M98 and M99 (26 Nov)

By the batched short referee of the prior-art checks M98 (U31, U34) and M99 (U36), which launched no lane
(`swarm/M98/REVIEW.md`, `swarm/M99/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K91 | M | rewritten (title, Lesson, a Pitfall, Scope, Evidence; index line) | stage 10 sees the wall only through F5 and one row of Phi_6, with a residue formula (M99 verdicts 1-4): the Z_0 reduction holds where rho != 0, so {rho = 0} and the pole-3 ends join its soundness list; pitfall: an arc's limit compared with the (AX0) jet at the last point's h faked non-convergence twice (M99 Errors 1-2) |
| attempts.md | A | new line ((AX)(ii-a): M98) | why g0 = 2h0 is special at chart N's boundary, where it stopped, scope |
| attempts.md | A | new line ((AX)(i): M99) | F5's residue at the wall g = 0, where it stopped, scope |
| (none for M98) | - | no K-entry | no decision rests on g0 = 2h0 (outside D_ell for (ii); a known plane of D for (i)) |

## Short referee of M101 and M102 (26 Nov)

By the batched short referee of the prior-art checks M101 (I84, I87) and M102 (I86), which launched no lane
(`swarm/M101/REVIEW.md`, `swarm/M102/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K45 | T | rewritten (two sentences of Scope, Evidence; index line) | its open item "whether Pi depends on the free coordinates at s = 0" is closed for h g != 0, and the "candidate mechanism" does not exist (M101 verdicts 1-2; fact 634ee970) |
| K71 | M | one clause in Scope, Source | "s = 0 predicted only" is now proved, with F4, F5 absent off Omega_0 = 0 (M101 verdicts 3-5) |
| K88 | M | one sentence in Scope, Source | the s = 0 Cramer rule makes the first target over E_A three functions; the listing wall is unchanged (M101 verdict 9) |
| K65 | T | two items (denominators; small-prime root tests), Evidence, Source; index line | no entry said what a fixed-support denominator contains beyond the eliminant, nor how root tests at small primes mislead (M102 verdicts 1-2) |
| attempts.md | A | new line ((AX)(ii-a) first target: M101) | the s = 0 Cramer rule and I84, where it stopped, scope |
| attempts.md | A | new line ((AX)(i): M102) | I86, answered no, scope |


## Referee of M100 (26 Nov)

By the referee of M100 (the (AX_p) expected-dimension count, and its prior-art check's vacuum count for U38;
`swarm/M100/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K92 | T | new (index line under Methods) | no entry said how to choose the stage of a multi-parameter campaign from a Jacobian count, nor how such counts fail (forced zeros; pessimism in parts (ii)) (M100 verdicts 3-10) |
| K9 | M | one clause in Lesson, one sentence in Scope; index line | "pressure needs one stage more" made exact (K92); forced zeros must be imposed; the (AX_p) count's two failures (M100 verdicts 8, 10, Errors 5) |
| K7 | M | one sentence in the "Why stage 10" item; index line | the same count with pressure gives stage 11 and reproduces both pressure cases of the Scope (M100 verdict 10) |
| K10 | M | one sentence in Scope, Evidence; index line | the isodynamic guard is not needed for (AX_p): its normalisation K(x0) = 1 excludes isodynamic jets (M100 verdict 11) |
| INDEX header | - | "next free K92" -> K93 | K92 taken |
| attempts.md | A | new line ((AX_p): M100) | the count, where it stopped, scope |

## Referee of M97 (26 Nov)

By the referee of M97 (Z_0 mod p, target lane) with its cluster-result check (`swarm/M97/REVIEW.md`). One row per
entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K70 | M | rewritten (title, the planes item, a solve-mode item, a control, Scope, Evidence; index line) | weighting decided a second plane DRL could not at the same memory (M97's Z_0, x2: 2 h at 125 GiB where DRL died at 128 GB in degree 18); the line predicts direction, not size; solve mode is not helped (M97 verdicts 1, 7) |
| attempts.md | A | new line ((AX)(i): M97) | I82's Z_0 decided mod p, the reduction as an implication, the open strata |
| attempts.md | A | new line ((AX0)(i): M97) | the whole statement mod p in M40's model; chart AN of model J not rerun |

## Short referee of M103 (26 Nov)

By the short referee of M103's prior-art check (the Cramer rule on g = 0, R11 I85 and U37; `swarm/M103/REVIEW.md`).
One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K45 | T | Scope: the g = 0 case and the method for a new wall; Evidence, Source; index line | the family grows by k0 at g = 0 and k0 takes [x^5 z]; three inputs re-checked over Q in seconds with the definition engines (M103 verdicts 1-2, 5) |
| K71 | M | one clause in Scope, Evidence, Source; index line | the identity on g = 0 puts Z_0 into V cup P (M103 verdict 3) |
| K91 | M | one sentence in the pitfall, Source; index line | odd-sector limits at class-1 ends must be compared with y0 + t k1, not y0 (M103 verdict 8) |
| attempts.md | A | new line ((AX)(i): M103) | I85 answered, U37 explained, where it stopped, scope |

## Referee of M104 (26 Nov)

By the referee of M104 (weights for plane-sized weighted F4, R11 U32, I75; with the cluster-result check of P1, P2,
P3 and ETL; `swarm/M104/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K70 | M | rewritten from the lane's proposal (title, the guard weight, scale, lines, calibration, the decided planes, Scope, Evidence, Reopen); index line | the guard weight carried to three planes (M104 verdicts 1-3, 5); lines give the sign, not the size or the best g (P3 g8, verdict 6); cross-node times marked (verdict 3) |
| attempts.md | A | new lines ((AX)(i): M104; (ii-a) first target: M104) | P1 and the wall-run proposals (I93, I94); P3's re-runs of the chart-AN plane |

## Referee of M88 (26 Nov)

By the referee of M88 ((AX)(i) by weighted F4: T1 the plane h0 = 3, T3 all three parameters, T2 ET0; with the
cluster-result check of its answered jobs; `swarm/M88/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K63 | M | rewritten (title, lesson, scope, evidence, reopen); index line | the wall was 3 GB and DRL: weighted F4 with master decided (i) at stage 11 mod p on planes in minutes and on all three parameters in 14-28 h (verdicts 1-5); the price per direction (verdict 11); h0 = 0 needs its own core (Open ends 2) |
| K18 | M | scope and evidence: M88's three-parameter run added; index line | the same recipe as (ii-a)'s plane decided a three-parameter core (verdict 1) |
| K67 | M | scope: three parameters mod p by one F4 run; index line | X38's route against M88's (verdicts 1, 3) |
| K82 | M | images: 161 GiB msolve -> 380 GiB Slurm peak; master under DMTCP at volume size, no restore; index line | W11ALL logs at both primes (Errors 3) |
| attempts.md | A | new line ((AX)(i): M88); guard locus h0 = 0: M88's ET0 split and the referee's stage-11 plane | verdicts 1, 6-9; Open ends 2 |

## Short referee of X42 (26 Nov)

By the short referee of X42's prior-art check (E_T as a route to (AX)(i) in characteristic 0; no lane;
`swarm/X42/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K63 | M | Lesson: the E_T sentence extended (weights do not shrink a zero-dimensional ideal; E_T's ends as a route to characteristic 0); Scope: X42's weighted s-line mod 65521; Source; index line | X42 verdicts 1-3, 5: the degree argument, the ends at h = ∞ (>= 10219 with multiplicity), the reproduced line runs |
| attempts.md | A | new line ((AX)(i): X42) | the route, where each step stopped, scope; the remainder in R11 I97, I98 |

## The I95 checker (26 Nov)

By the confirmation checker of R11 I95 (the guard plane h0 = 0 of (AX)(i) at stage 11, found by M88's referee;
`swarm/M88/review/I95_CHECK.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K70 | M | Controls: a non-unit control over a curve of jets in DRL, never in the Kummer form; Scope: Singular `std` / `slimgb` in wp and `std` in dp tried (no answer in 25-58 min on lines msolve decides in 2.4-6 s), out of "Not tried"; Source; index line | I95_CHECK verdicts 4-5, Errors 1 |
| K63 | M | the guard plane h0 = 0 clause: "not yet checked" replaced by the confirmation (d8c90967); index line | verdicts 1-3 |
| attempts.md | A | guard locus h0 = 0: the referee's plane marked confirmed; new line (the I95 checker) | verdicts 1-5 |

## Referee of M105 (26 Nov)

By the referee of M105 (guard weights by default: `qslib.weights`, `qslib.calibrate`, the F4 profile, the rule draft;
`swarm/M105/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K70 | M | title; Calibration rewritten (the tool is `python -m qslib.calibrate` / `qslib.msolve reweight`; g = 4 unless the line check says g = 1; the median unknown weight is no rule); the best-g bullet qualified and a fourth plane sign (nr2 k 3); Scope: three parameters (M93's lines, nr2's zg^4 plane) out of "Not tried", I100; Source; Reopen if; index line | verdicts 2, 4, 6; `PRIOR_ART.md` Sec. 5 |
| attempts.md | A | new line ((AX)(i): M105) | verdict 6; Open ends 2-3 |

## Short referee of M106, batched with X44's kappa_6 check (26 Nov)

By the short referee of M106's prior-art check (Route D for (AX0)(i), R11 I96; no lane) and of X44's exact check
kappa_6 = 30 g'(x0) (`swarm/M106/REVIEW.md`; item 2 is its verdict 10). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K18 | T | scope: the generic chart of both split cores closed in a weighted order (M48's chart AN in 3.5 min locally); source; index line | verdicts 3, 7 |
| K59 | T | scope: both full charts in the weighted form (13 s and 3.5 min on 4 cores); evidence and source; index line | verdicts 1, 3, 4 |
| K63 | M | lesson: the price per parameter direction depends on the system (35x, 21x on (AX0)(i)'s chart AN); scope: C10SYM's chart AN from "undecided" to "decided"; source; index line | verdicts 3, 9; Errors 1 |
| K70 | T | which g to send: a heavier g can beat g = 4 where lines cannot rank (g = 16 on M106's plane and volume); the decided runs: (AX0)(i)'s chart AN on the workstation; scope: three parameters (M106); source; index line | verdict 9 |
| attempts.md | A | (AX0)(i): M97's line (kappa_6 exact, models on slices), new lines for M106 and its referee, "Over Q" with I101 | verdicts 1-7, 10 |

## Short referee of X46 (27 Nov)

By the short referee of X46's prior-art check (a stratified Cramer rule for (AX_p), R11 I102; no lane;
`swarm/X46/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K10 | M | rewritten (title, Lesson in two bullets, Scope, Evidence, Reopen if; index line): porting mechanisms, not only statements; M96's re-centring container gives (AX_p) no container and no fewer parameters (f < k < f + d fails at stages 9 and 10); no new entry, since K10 is the porting entry; the pressure Lemma 1 (6770bf8b) in Scope | verdicts 1-5, 12 |
| attempts.md | A | (AX_p): one line for X46 and the pressure Lemma 1 | verdicts 1-6, 12 |

## Referee of X45 (27 Nov)

By the referee of X45 (the g0-edge of M93's lift of W11ALL at 65521 by valuations, R11 I98, I83, I99;
`swarm/X45/REVIEW.md`). One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | M | rewritten: a bullet on the pointwise route (divided coordinates with a unit minor, exact chain identities, a residue unit mod p; no (T2)) and where it stops (a residue family at kappa_6 = W2 = 0; low-jet poles); Scope and Evidence extended; index line | verdicts 1-12 |
| K45 | M | one sentence: at h = g = 0 the e7_5 direction moves F4 and F5 (not F1..F3), so it is no free direction for the stage-10 functions there; index line | verdict 10 |
| attempts.md | A | (AX)(i): new line for X45 | verdicts 1-12 |

## Referee of X47 (27 Nov)

By the referee of X47 ((AX0)(i) at stage 10 over Q by the one-prime lift at 65521, R11 I101; `swarm/X47/REVIEW.md`).
One row per entry touched.

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | M | rewritten: five bullets (complete-intersection (T2) without a basis over Q; cheap (T1) by cancelling a common order-two coefficient; walls by integral ratios, formal uniqueness and relative (T1); a residue graph closed by a unit Jacobian including theta; rank-two normal sheets) and a generator pitfall (a loop rebinding generator names); Scope and Evidence extended; index line | verdicts 4-7, 9 |
| K67 | M | two bullets: a plane reduced to a line (piece B); Cramer circuits with exact left relations, without expansion (D(h, s) g_1^2); Scope sentence and Evidence; index line | verdicts 1, 2 |
| attempts.md | A | (AX0)(i): new line for X47; the closing "Over Q" line rewritten | verdicts 1-10 |

## Referee of X49 (27 Nov)

By the referee of X49 (the remaining strata of (AX0)(i)'s one-prime lift at 65521, R11 I107; `swarm/X49/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | M | new bullet (a free top-level direction breaks a raw graph argument: exact quotient coordinates first; silent columns in a raw level chain); Scope and Evidence extended; index line | verdicts 1-4 |
| attempts.md | A | (AX0)(i): new line for X49; the closing "Over Q" line rewritten | verdicts 1-10 |

## Referee of X50 (27 Nov)

By the referee of X50 (the structural lane on the lift from a mod-p unit to characteristic 0; `swarm/X50/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | M | Lesson head rewritten around the exact local condition (029cccaf) and its number-field converse; new bullet "(T2) is sufficient, not necessary"; Evidence extended; index line | verdicts 1-7 |
| K84 | M | X50's full replacement declined: it drops the costs, pitfalls and scope that briefs use | verdict 18 |
| attempts.md | A | (AX0)(i): new line for X50 | verdicts 1-18 |

Checked against sources: the (theta^2 - p) example X50 presents is M83's Sec. 2 Remark 2 (credited in the review). The
zero-dimensionality hypothesis of 2e47fe33's Lemma E' is in the graph statement, not in M85's `theorem.md`. It is
unnecessary (REVIEW verdict 11), and a note was added rather than a restatement.


## Referee of X48 (27 Nov)

By the referee of X48 (the strata I105 and I104 of W11ALL's g0-edge at 65521; `swarm/X48/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | M | the pointwise-route bullet rewritten (a surviving residue family one order up: exact graph, exact first-order identity, order-two obstruction mod p; the common linear row and binary pencil at a rank drop; twice-normalized chart at the pencil's zeros; selected-minor projections and contracted weighted bases); Scope and Evidence extended; index line | verdicts 1-13 |
| attempts.md | A | (AX)(i): new line for X48 | verdicts 1-14 |

Checked against sources: K84's earlier sentence that the single e5_1 pole was "a finite test, unfinished" and that the
pointwise route stops at kappa_6 = W2 = 0 (X45) is superseded by X48 (rewritten, not appended).

## Referee of X53 (27 Nov)

By the referee of X53 (the backbone of the main implications; `swarm/X53/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K6 | M | lesson and scope rewritten: real scopes for A_p (p0 != 0, pressure elliptic region) and for A0 at a nested axis (h != s); finite-stage reading written out for A_p; a C^1 witness suffices; evidence and index line | verdicts 1-6 |
| attempts.md | A | (AX0)(i), (AX_p), degenerate-axis cases: new lines for X53; the M100 line's "stage 10 fails for (i)" made an expectation | verdicts 3, 5, 6, 12 |

Checked against sources: M100 REVIEW (l. 114) says stage-10 failures of (i) are "expected" over every parameter
point; the ledger and 5120c321 said "fails" (rewritten). X53's other lesson proposals (K5, K1/K2, K10/K27, K12, K17,
K28) were not adopted: wording only, no decision changes (REVIEW verdict 13).

## Referee of X52 (27 Nov)

By the referee of X52 (the structural review of why stage 10 works for (AX)(i); `swarm/X52/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K91 | M | escape sentence rewritten ((N) automatic where h s kappa_6 != 0; the limit of g^2 e7_1); stale "U35 not shown" removed; evidence and index line | verdict 4 |
| K10 | M | count criterion rewritten (relative k, the finite endpoint, codimension needs transversality at zeros); pressure stage 10 k >= 8 from the top block; reopen condition; scope, evidence, index line | verdicts 7-9 |
| K71 | M | the M96 bullet names the basis-free transfer and the C_8 reading of rank L = 2; evidence | verdict 1 |
| K45 | T | kept: its "Method for a new wall" already states X52's portable test | verdict 11 |
| attempts.md | A | (AX)(i): new line for X52 | verdicts 1-12 |

Checked against sources: K91 listed U35 under "Not shown", but 13108f34 (exact over Q, X45 REVIEW verdict 13) answers
it. X52's proposals that the graph already implements (F5's polynomial normalization, U35's level, kappa_6 = 30
g'(x0) exact, [x^5 z] at kappa_6 = 0) were not re-entered.

## Referee of X49's continuation (27 Nov)

By the referee of X49's continuation (step 1 of the lift's re-gate: earlier poles at the (h, s) corner;
`swarm/X49/REVIEW_2.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | M | X49 bullet extended (guarded projections P_L, chains of graph comparisons for one unbounded unknown, several unbounded directions leave positive-dimensional systems; the lift stopped); new pitfall bullet (simultaneous `compose` keeps h in substituted values: a false rank 14); scope, evidence, index line | verdicts 2-3, 5, 8-9; Errors 1 |
| attempts.md | A | (AX0)(i): X49's line rewritten for both turns and the stop; the "Over Q" line rewritten (both routes stop at the corner) | verdict 9; "Stopping" |

Checked against sources: X49's `earlier.md` and `result.md` count the z = 0 branch as closed; the referee's kernel
charts (on X49's projection and on an independent one) and X49's own matrix evaluated at h = 0 give rank 13 at all
ten centres, so no lesson or fact records that closure.

## Referee of X55 (27 Nov)

By the referee of X55 (the real geometry of Theorems G, G* and their inputs; `swarm/X55/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K5 | M | lesson and scope rewritten: the curve form (Prop. Z's input, a finite second-jet image) also fails at stage <= 9, exactly, also at fixed c; evidence and index line | verdicts 1-2 |
| K21 | M | "never a branch" replaced: a point certificate also gives the local branch (IFT) and certified local ranks of projections; a patch needs a parametric inclusion; evidence and index line | verdict 1 |
| K20, K28, K33 | T | kept: X55's proposals are wording, no decision changes | verdict 9 |
| attempts.md | A | (AXG'_10) section: new line for X55 | verdicts 1-5 |

Checked against sources: M36's C1 (rank 3 of the second-jet projection, float at 16 jets) is now exact at the two
certified jets (two engines); 58ff8e19's "a pencil of 2-folds" was an expected dimension (made so in the fact); the
G*.1 normalisation and M32 Prop. 6's rate, which X55 lists as gaps, were already corrected in referee_round3 or the
graph.

## Referee of X54 (27 Nov)

By the referee of X54 (the soundness of the computational inferences; `swarm/X54/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K54 | M | the S_536 sentence conditional on the generic degree (upper bound CLAIM); "15-25 primes" marked heuristic (assumed group, independence); evidence; index line | verdicts 2, 5 |
| K65 | M | the random-evaluation bullet called a probabilistic cross-check; the exact assertion stays the full identity | verdict 6 |
| K84 | M | (T1) written as theta^k in I + p at q (the old display was the conclusion itself in the mixed-characteristic ring); M[p] in the torsion test; the contraction check names the inclusion it leaves open; evidence | verdicts 5, 9 |
| K60, K70, K81 | T | kept: X54's proposals are wording ("-l 44" interval, weighted point counts belong to `qslib/README.md`), no decision changes | verdicts 3, 4 |
| attempts.md | A | (AX)(i): M68's line (13abce5a partial); new line for X54 | verdict 2 |

Checked against sources: 13abce5a was "proved" on a degree premise that M31 measured only mod 65521 and M42 named
as open; the M68 referee's specialisation sketch presupposed it. K84's (T1) display, read in the local ring, already
stated theta^k in I_q.


## Referee of X51 (27 Nov)

By the referee of X51 (the g0-edge of W11ALL's lift at 65521: the core map, stratum A, C1; `swarm/X51/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K84 | M | pointwise-route bullet: X51's pole chart, the finite-algebra reading; price paragraph: timings, "not shown" | verdicts 3-7 |
| K57 | P | one more form: a Singular control that receives only constants (X51's C1 slice) | Errors 3 |
| attempts.md | A | (AX)(i): new line for X51 | verdicts 1-9 |

Checked against sources: M64 Sec. 1.2's line dictionary is a top-order derivation and e78f3c05 covers the 2-jet only;
the 3-jet identity behind ni3 = -e4_2 is now checked on qexp's slaved field (`swarm/X51/review/ref_u3jet_L7.txt`).

## Referee of X56 (27 Nov)

By the referee of X56 (prior-art check of R11 I112, no lane; `swarm/X56/REVIEW.md`).

| Entry | File | Action | Reason |
|---|---|---|---|
| K67 | M | Cramer-circuit bullet: what a circuit cannot do (det in (I : g_1^oo) ∩ Q[h, s]; s forced at (AX0)(i)'s corner); evidence; index line | verdicts 2-4 |
| attempts.md | A | (AX0)(i): new line for X56; the closing paragraph rewritten (I112 dead as posed, the held certificate) | verdicts 3, 6, 9 |

Checked against sources: X56's citations of M108 Sec. 3 (C_V, C_13, s = -h, deg >= 2600) and R11 U46 match; M108's
check is unrefereed. The s = 0 graph was already exact (X49 REVIEW verdict 2); the corner Jacobian over Q is new.

## Round 11 close (27 Nov): cleanup of round 11's knowledge changes

By one Opus agent of the round's cleanup cycle (`rules/ORCH.md`, "A round's life" 2), 27 Nov 16:40. Scope: every entry
that `git diff a78d8e1..bb99ac8 -- knowledge/*.md` adds or changes (round 11 opened 24 Nov 17:24), the attempts ledger
for the statements round 11 worked on, and K76 (the orchestrator's request). Sources read: the REVIEWs of X45, X47,
X48, X49 (and REVIEW_2), X50, X51, X52, X54, X55, X56 (verdicts, knowledge changes), `rounds/R11/LANES.md`, the M77,
M88, M93 rows of `rounds/R11/JOBS.md`, `rules/CLUSTER.md` ("Weights", Access), `rules/LANE.md` (Cluster requests),
`qslib/README.md` (weighted inputs), the graph's statuses of every fact the five files link. The text before this
review is in commit bb99ac8. Counts: kept 27 (several with evidence trails cut), rewritten 8 (K76 among them), split 1
(K84 into K84 and the new K93), merged 0, removed 0; ledger: about a dozen places edited, no line added.

| Entry | File | Action | Reason |
|---|---|---|---|
| K5, K6, K7, K9, K66, K88 | M | kept (K5, K88: evidence trail cut to the last rewrite; K66: scope rewrapped) | K5 checked against X55 REVIEW verdicts 1-2; the others read for duplicates and stale pointers, not re-checked line by line |
| K10 | M | kept (scope rewrapped, trail cut) | the mechanism bullet checked against X52 REVIEW verdicts 7-9 (top block, coker C10^p >= 10, the dimension test) |
| K63 | M | rewritten (Lesson regrouped: decided runs, price per direction, E_T, X38; Scope, Evidence, Reopen if; index line) | the guard plane h0 = 0 is confirmed (the I95 checker; Singular `[1]` at both primes, M88/I95SING, job logs not yet checked); ET0's plane runs were cancelled once d8c90967 covered h0 = 0; the Reopen condition on I95 and ET0 was out of date |
| K71 | M | kept (a broken line joined, trail cut) | round-11 clauses checked against the M96, M101, M103, X52 verdicts it cites |
| K91 | M | rewritten (the escape link, the closing sentences, Evidence; index line) | it linked 0d44ccda, superseded by ec538089 (X51's referee); "plan the edge through (AX0)" has been done: Z_0 `[1]` mod 65521, 65519 (98b7cf3a, CLAIM) and the reduction bb37a100 (ACCEPTED, superseding 319e2825) close the edge with bounded low jet where h s kappa_6 P5 != 0; what is left is named |
| K18 | T | rewritten (the weighted-order paragraph, Evidence) | the same numbers stood in K18, K59, K63 and K70: K18 keeps its own point (the split cores' generic charts closed when weighted) and points to K59, K63 |
| K21, K54, K59, K65, K67, K82 | T | kept (evidence trails cut to the last rewrite; K65 and K67 sources completed) | spot-checked: K21 against X55 verdict 1, K54 against X54 verdict 5; K67's circuit bullet against X56's knowledge changes |
| K31, K39, K40, K44, K72, K81, K85, K86, K89, K92 | T | kept, not edited | read for duplicates and stale pointers (K39's 13 forms agree with K81 and the index); not re-checked against the M90, M91, M95, M87, M100 reviews |
| K45 | T | rewritten (Scope regrouped by locus: h g s != 0, s = 0, g = 0, h = 0, method for a new wall; X45 source added) | five referees had appended one clause each; nothing removed |
| K60 | T | rewritten (one sentence) | "Since 25 Nov a rule" restated as a pointer to the rule, without the policy date |
| K70 | T | rewritten (103 -> 78 lines; Not tried, Reopen if, Evidence, trail) | collected updates of six reviews: the calibration CLI is in `qslib/README.md` ("The line check"), the request rule in `rules/CLUSTER.md` ("Weights"), W11ALL's and (AX0)(i)'s run costs in K63 and K59; dropped: "on all three planes the best g tried was the median unknown weight" (M106's plane contradicts it: the median's g = 3 was 10x slower than g = 8; no statistic predicts g); "Not tried: g > 1 on the runs K18 and K63 call the wall (R11 I93)" out of date (M106 ran (AX0)(i)'s wall at g = 16; W11ALL is decided) |
| K84 | T | rewritten and split (Lesson, tests regrouped: (T1)/(T2), (T2) without a basis over Q, charts/corners/walls, pitfalls; Scope's per-stratum results replaced by `attempts.md` pointers; trail cut; index line) | seven reviews had appended to it (177 lines, a 20-line index line); the ideal-level tests (M83-M86, X47, X50) stay in K84 |
| K93 | T | new (split from K84; index line; next free K94) | the pointwise route (X45, X48, X51 at W11ALL's g0-edge; X47's graph pieces and X49's raw corner of model J; X54 verdict 9's contraction check; the `compose` pitfall) is a different method with its own stop; no graph fact cites K84 for it |
| K90 | T | rewritten (Lesson's incident sentence, CKPT_ONE, the move procedure's tail, third place, Evidence) | "CKPT_ONE not yet on a production run" was out of date (Q2PLANE 65519, master, 375-405 GiB images); "With M88's five runs there, each quota holds" was state, not a lesson; gpool's rule is in `rules/CLUSTER.md` |
| K57, K69, K87 | P | kept (K57: X51 source and trail; K87: rewrapped) | X51's C1-slice bullet checked against X51 REVIEW (Errors 3) |
| K76 | P | rewritten (Lesson, Evidence; index line) | the orchestrator's request: "Cluster requests stay free; early escalation costs only a round trip" contradicted the structure-first rule (`rules/LANE.md`, Cluster requests); the lesson kept (do not fit a needed computation into local caps) with the rule's frame; the policy-history sentence removed |
| INDEX | - | rewritten (lines of K63, K70, K76, K84, K91; K93 added; next free K94) | as the entries |
| attempts.md | A | rewritten ((AX)(i): Statement (mod p at stage 11 on all of g0 s0 != 0); M94, M97 lines (their superseded facts' restatements ec538089, bb37a100); X45, X48, X51 lines point to K93, X47, X49 lines to K67/K84/K93; the closing paragraph: round 11's tried ideas, open ones in `rounds/R12/IDEAS.md`; X45, X48, X51 and the (AX0)(i) "Over Q" line point to the `missing` of 0ff527cf and ea4faafd for the lifts' open strata (the graph cleanup's one home); X42 line: 319e2825 now bb37a100; (AX_p): X46 line, X52's bound) | links to superseded facts; one home for open strata; ledger state after round 11 |

Round 11's attempts are in the ledger for every statement worked on except the prior-art checks M93 (the
three-parameter lift of (i), and its cluster gate M93/GATE), M107 (folded into X47's line) and M108 ((AX0)(i) by more
Cramer circuits): unrefereed, so not entered (`rules/ORCH.md`, A lane's life 2); several lines cite them.

Not changed, though checked: the facts named in the edited entries (statuses read from `knowledge/graph/`; only
0d44ccda and 319e2825 were superseded, and the ledger's M81 and M75 lines already name their successors). No
evidence level was raised; job-log readings are labelled as such.

## Batched short referee of R12 (27 Nov): M93, M107, M108, X43's check, M109

By the batched short referee of the prior-art checks M93, M107, M108, X43's check and the library lane M109
(`swarm/<ID>/REVIEW.md`; X43: section "Check"). Their attempts, left out at round 11's close as unrefereed, are now
in the ledger.

| Entry | File | Action | Reason |
|---|---|---|---|
| K67 | M | Cramer-circuit bullet: the eliminant floor (I : theta^k) ∩ F_p[s], the generic-lift trap, den against det, det's size; evidence; index line | M108 REVIEW verdicts 1-5 |
| K84 | M | Scope: (i)'s three-parameter thick units (sizes, gate) and (ii-a)'s plane probes; evidence; index line | M93 REVIEW verdicts 3, 5, 6; X43 REVIEW Check verdicts 1-3 |
| attempts.md | A | (AX)(i): M93 line; (AX0)(i): M107, M108 lines; (ii-a) first target: X43's check line | the five reviews |

Checked against sources: the gate outcomes against the M93/GATE rows of `rounds/R11/JOBS.md` and `rounds/R12/JOBS.md`
(job logs, no cluster-result check); C_V against `swarm/X47/theorem.md` l. 111. M109: no knowledge change (the limit
of `stacks check` is a code fix, `swarm/M109/REVIEW.md` Errors 1).

