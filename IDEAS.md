Last updated 2026-11-20 21:28 by the orchestrator (Claude Opus 5.5)

# Ideas for later

Ideas that are not part of the current round's plan: parked, with the reasoning at the time. Nothing here is a task
until the user picks it up.

## 1. A quantitative version of the nonexistence result (the user, 19 Nov; parked)

**The user's idea.** Analyticity "doesn't mean anything in practice". Once nonexistence is proved for analytic B, make
a quantitative statement, for example: if a field deviates by X from analyticity (measured by Sobolev norms), it cannot
be quasisymmetric with helicity denominator (M/N or N/M) at most Y.

**Assessment (orchestrator, 19 Nov).**
- Where analyticity enters. For vacuum fields it costs nothing: B = grad chi with chi harmonic is real-analytic, so the
  vacuum theorem (Theorem 1 / Theorem A) covers every smooth field. For pressure (Theorem A_p) it is a genuine hypothesis
  (MHS is of mixed type), used in one step only: Lemma F_p turns "all Taylor coefficients of the deviation from
  symmetry vanish at the crossing" into "the deviation vanishes". For C^infinity fields the method gives infinite
  flatness of the deviation at the crossing; for C^k fields, vanishing to order about k (stage L controls about L
  derivatives). With quantitative analyticity (Gevrey bounds, analyticity radius), flatness plus coefficient bounds
  gives vanishing on a ball of controlled size (standard).
- The link "regularity defect <-> helicity denominator" is not visible in the method: the obstruction sits at a fixed
  jet order (stage 10), and the helicity enters at most as a parameter, not through the number of derivatives.
  It would need its own heuristic.
- The realistic quantitative version is quantitative rigidity from the certificates. An exact certificate
  1 = sum a_i g_i (g_i the stage-10 QS conditions) gives, on any bounded set of jets, max_i |g_i| >= 1 / sum sup |a_i|:
  an effective Lojasiewicz inequality. With Taylor's theorem: if ||B||_{C^12} <= K near the crossing and B is QS up to
  a residual eps there, then the non-symmetric part of the jet is at most f(K, eps). That is the physically meaningful
  form (real devices are only approximately QS).
- Caveats: the constants are probably astronomically small (certificate coefficients of hundreds to thousands of bits)
  unless optimised; it needs exact certificates for ALL parameters (today: (ii-b) all g0 != 0; lines; (i) generically);
  the step from the crossing to the whole torus (unique continuation) is only logarithmically stable quantitatively; a
  good theorem should reproduce the known scaling of approximate QS (Garren-Boozer: achievable to second order near the
  axis, failing at third), not only some eps > 0.
- When: after exact all-parameter statements exist (round 9 or later).

## 2. Knowledge base and file formats

Currently agents write their results in NOTES.md, and we have a single KNOWLEDGE.md. 
- I am not sure whether markdown is the most natural file format for agents to write.
- Is our linear KNOWLEDGE.md still appropriate? It certainly doesn't scale arbitrarily. I don't know how agents handle 
  knowledge, but as a human I would find a tree based structure useful. If I think a topic could be loosely relevant to 
  what I am doing, I can dig deeper into this branch and don't have to pollute my context with details of other topics.
- We need to make sure that nothing relevant gets lost, but still keep KNOWLEDGE.md small and focused. This could favor 
  a hierarchical approach to knowledge organization, where KNOWLEDGE.md is an overview and contains pointers to details, 
  which are stored in other files. KNOWLEDGE.md is already at >700 lines, which feels large to me. But maybe it is still
  tiny to an agent. Is this an issue? Is knowledge organization currently a bottleneck (in the sense that either valuable 
  information is lost, or the context of agents is polluted with facts not relevant to their work)?

### Plan (agreed with the user, 20 Nov; the orchestrator)

Measured on 20 Nov: `KNOWLEDGE.md` 839 lines / 72 KB (about 18-20k tokens), 71 entries; a lane reads about 118 KB
before its brief (KNOWLEDGE, STATUS, PROBLEM_STATEMENT, rules, INDEX). 37 entries came from rounds 1-7, 33 from round 8
(two days). No entry was ever removed (32 commits), though the file says to prune; entries grow by appended "Update"
bullets (K57 has four), K41 is superseded (generic validity of (AX)(i) was proved by M46 + M49) and two updates about
K65 / K67 sit misfiled at the top of section C. Round-8 lanes cite 0-6 entries each, prior-art checks 2-9. At least 5
of 19 round-8 briefs repeated earlier work (M44, M45, M53, M60, X37); every prior-art check caught it. The round-8
drafter found four places where `STATUS.md` disagreed with the reviews (Theorems G, G*, M31's slices, near-symmetry
rigidity). So: the format (markdown) is not the problem; the problems are no pruning, low relevance per lane of what
everyone reads, retrieval at brief time, and drift between summary layers (the same facts in many files).

1. STATUS.md structure (decided). One `###` subsection per statement; inside it short bullets, `####` subsections or
   tables with short cells; no giant lines; grade, scope and pointers only, details in the reviews; rewrite, do not
   append. Template `rounds/template/STATUS.md`, policy in `rules/ORCH.md` ("Keeping the files clean"); templates for
   `JOBS.md` and `BULLETIN.md` too. Next: rewrite `rounds/R9/STATUS.md` into this structure (content unchanged), with
   a fresh check that nothing was lost or changed.
2. `knowledge/` directory (decided). `knowledge/INDEX.md`, always read: one line per entry (number, tags, the lesson
   in one sentence, pointer); tool pitfalls that can silently falsify a result stated in full there, since a lane
   does not open a branch it does not suspect. Topic files, read on demand:
   - (AX)-family mathematics (axis statements, stages, exceptional sets, real jets);
   - other mathematics (near-symmetry rigidity, constructions, the general case, one-torus test, closed lines);
   - exact certificates and lifts over Q;
   - Gröbner bases, msolve and the cluster (formulations, charts, weighted orders, censuses);
   - numerics (real points, certification, searches);
   - process (briefs, referees, evidence, git);
   - `archive.md` (superseded entries, each with what superseded it).
   Lessons only, never results. Migration: one Opus agent splits `KNOWLEDGE.md`; a fresh agent checks that every
   lesson is in the new files or archived with a reason; then `rules/COMMON.md`, `LANE.md`, `REFEREE.md` and `INDEX.md`
   point to `knowledge/INDEX.md`. The migration doubles as the knowledge review of round 8 (item 5).
3. Briefs name the entries a lane must read in full (proposed): the prior-art check, which already searches for them,
   lists them in `PRIOR_ART.md`, and `MISSION.md` gets a line "Required reading".
4. Rewrite, do not append (decided): an entry states the current lesson; history is in git; superseded entries go to
   the archive.
5. Knowledge review at every round's close (decided; `rules/ORCH.md`, "A round's life"): Opus xhigh agents with fresh
   context check the knowledge base against its sources, deduplicate it, clean it up and keep only what is still
   relevant; the orchestrator checks that no live lesson was lost.
6. Check after round 9: do briefs still repeat earlier work (prior-art findings), how much of the always-read layer
   do lanes use (citations), did STATUS drift from the reviews (the next RESULTS review).

An independent assessment of these policies and of round 8's process follows below (Opus xhigh, 20 Nov).

### Independent assessment (20 Nov, Opus xhigh)

Sources: the plan above, `rules/*.md`, `rounds/R8/*`, the files of M39-M60 and X37, git (466 commits, 18 Nov 10:16 to
20 Nov 10:20). "Evidence" is what the files show; "judgement" and the bold verdicts are my opinion. Times are
commit times.
Checks of the plan's numbers. `KNOWLEDGE.md`: 839 lines, 72 KB, 70 entries (not 71). The always-read set is 117 KB
(about 30k tokens); KNOWLEDGE is 61 % of it. Lanes cite 0-8 entries (the plan says 0-6; M39 cites 8), prior-art
checks 2-9. Not in the plan: briefs already name entries; every round-8 `MISSION.md` cites 3-13. All 18 prior-art
checks asked for changes (M45, M53: "do not launch as written"). Confirmed: 4 STATUS drifts, 28 RESULTS corrections.

#### The agreed policies

1. **STATUS in `###` subsections: do it, with two additions.** Evidence: R9 `STATUS.md` has 18 lines over 300
   characters; one table cell has 3,777. Neither a human nor a diff can read that. But structure alone will not stop
   drift. The 4 drifts were paraphrased grades or a lane's own wording (Theorem G*: STATUS followed M37 `result.md`
   l. 22, which its referee had marked wrong). Add: (a) quote each grade from the REVIEW verdict and name it ("M57
   REVIEW, verdict 3"); (b) no job IDs, times or "running" in STATUS (the template's "Pending: <cluster jobs>" invites
   churn; job state lives in JOBS.md). A size budget (say 15 KB) helps. Cost: one rewrite and check, about 2 agent-h.
2. **`knowledge/`: needed for growth, but aimed at the wrong layer.** At round 8's rate (33 entries in two days) the
   file doubles in about two rounds, so a split will be needed. But the plan does not show that knowledge storage is
   today's bottleneck, and the design misses the main problem it cites, briefs that repeat earlier work.
   - The repeated work was earlier *results and attempts* (C1, C7, M7, M28, X25/X26, M25's line variables; "Closest
     earlier attempts" in the checks of M44, M45, M53, M60, X37), mostly not in KNOWLEDGE. "Lessons only, never
     results" keeps them out of the new tree as well.
   - M44's first brief (168dad8) cited K13 and K17 and still proposed to re-screen the families that K13 says not to
     rescan. K13 says "not QS" without saying that round 1 tested (W) too. The defect was an entry's scope; a
     one-sentence index line loses scope.
   - Lanes seldom miss a recorded lesson: of 21 referee reports, two name one (M55: K57's export check skipped for
     the h = 0 exports; M60: K64, moot).
   - Gain: always-read drops from about 19k to 4-5k tokens for each of about 65 agents per round (lanes, referees,
     checkers, drafters): about 1M input tokens per round, a few per cent more working context per lane. Small.
   - Failure modes: six topic files misfile lessons that span statements and tools (K59, K61, K63, K70 are (AX) and
     Gröbner at once); an index line without scope; a lane never opens the file it needed.
   - Better: at most three topic files; tool pitfalls by tool, in full in the index (as planned); lessons about
     approaches filed by open statement, as a ledger ("(AX)(i), all parameters: formulation, wall, scope, pointer").
     That ledger is what every prior-art check rebuilds by grep (M51, M52, M60 and X37 each re-measured the (AX)(i)
     walls). Every index line states its scope.
3. **Required reading: harmless, mostly done.** Briefs already cite 3-13 entries. It matters only after the split.
   Risk: the list becomes the ceiling of what a lane reads.
4. **Rewrite, do not append: right and cheap, one piece missing.** `rules/REFEREE.md` still asks for new entries
   ("at most three"), and referees wrote "Update (M5x referee)" bullets (K57 has four; two more are misfiled at the top
   of section C). Ask referees for the replacement text of an existing entry.
5. **Knowledge review at every close: right idea, too wide.** A full review of 70+ entries "against its sources" is
   costly done well and superficial done fast; "keep only what is still relevant to a future decision" asks agents to
   predict the plan. Cheaper and safer: review the delta (entries added or changed this round, entries the RESULTS
   review marks superseded); archive, never delete; a full review every third round. Give the orchestrator a table
   (entry -> kept / merged / archived, reason), not a diff.
6. **Check after round 9: needed, wrong measures.** Citations do not measure use. Repeated briefs are not what
   `knowledge/` targets (item 2). Use round-8 baselines the changes can move (Recommendation 10).

#### Other inefficiencies in round 8

Shape of the round (evidence). 22 lanes, 52 lane-hours; median lane 1.6 h (M54 25 min, M52 7.3 h). Brief -> launch:
median 37 min (16-56, 16 lanes); lane end -> REVIEW: median 26 min (14-44). Checks run 1,100-1,800 words against "at
most one page", REVIEWs 1,900-3,500 against "a page or two": about 8k words of paper per lane, 1.7k of them result.

a. **Workstation memory is the binding limit on computation** (evidence). 15 GB in all, about 7 GB free for four
   lanes of 3 GB (`rules/COMMON.md`); M52 reported swap with two lanes running (bulletin 19 Nov 13:24). Eight of 22
   lanes hit the 3 GB wall (M41, M42, M47, M48, M51, M52, M53, M60). Runs that failed locally took minutes on the
   cluster: M47's hh-line 179 s at 11.6 GB, M52's chart AN on h0 = 1 629 s at 8.6 GB. M52's request for SW_MEM_GB=5
   was refused (`swarm/M52/result.md` l. 98). M51's and M60's gates ("decide a plane in 3 GB, then one cluster
   request") failed, so (AX)(i)'s split charts never reached the cluster, while M52's split core closed a plane of
   (ii-a) at 84 GB; R9 `LANES.md` B1 lists it as "not yet tried". Judgement: a 3 GB gate before a 380 GB machine
   tests the workstation, not the formulation.
b. **The scarce model went early** (evidence). Fable ran M39 (library), M44, M45 (long shots; M45's check said "do not
   launch as written"), M49 (a 40-min measurement), M40, M46, M48; its limit hit about 05:00 on 19 Nov, 14 h into the
   round. The lane the round names as its bottleneck (R9 B1) waits for the reset on 22 Nov. No AWS use is recorded.
c. **Lane slots were half idle** (evidence). From 18 Nov 21:26 to 19 Nov 20:52 lanes used 50 of 94 slot-hours (54 %),
   M52 about 4 of its hours waiting. On 19 Nov, with the user choosing lanes, 1-2 ran most of the day; none
   15:50-16:28. Judgement: the 4-lane cap was not the constraint; memory, the ~40-min brief pipeline and the supply
   of good next questions were.
d. **Cluster** (evidence). 61 outcomes; 22 were no answer, 19 of them round-7 brute-force runs (M25-M27, M31, M34,
   M35, M37; roughly 300-350 job-hours, mostly 32 cores). Round-8 requests mostly answered (CEN1-5, CORE10, OCERT,
   C10SYM B, G4G, IIA10 B, L1CERT); no answer: AX11R, I11s/c, PB's plane. On mit_preemptable, long single runs restart
   from scratch: AX11R and C10SYM chart AN twice each, IIA10 AN once. Second primes ran after the first (IIA10 AN at
   65519 was submitted 16 h after 65521 started). REQ -> SUB took 2-5 min: fast.
e. **The orchestrator did clerk and lane work** (evidence). 176 ORCH commits: 75 cluster events, 63 lane life cycle,
   26 working-memory bookkeeping. It rewrote M55's `recon_fast.py` (3 commits, about 200 lines, 14:48-18:53) after OOM
   kills at 48 and 128 GB (twice) and a 500 GB resubmission, and ran salvage pollers for CEN3. Coordination files
   took about 330 commits in two days (JOBS 91, LANES 83, WORKING_MEM 62, STATUS 43, KNOWLEDGE 31, rules 19).
   Slips: JOBS times guessed (20 Nov 08:31); a commit swept up M59's unfinished files (592c234); a resubmitted command
   was cut (19 Nov 03:19); WORKING_MEM dated 04:53 held 15:50 content and stale 18 Nov items (8b468a5); LANES says M60
   ended at its context limit, M60's NOTES says every variant was measured. Context compaction at 16:50 on 19 Nov.
f. **One fact, many files** (evidence). IIA10's state sits in R8 STATUS, R8 LANES (4 times), RESULTS, R9 STATUS, R9
   LANES, WORKING_MEM and two JOBS files: one answer, about eight edits. `rules/COMMON.md` says "each fact lives in one
   place"; the round files contradict it by design. RESULTS.md (362 lines) restates STATUS in prose; its review asks
   to "regenerate RESULTS from the corrected STATUS".
g. **Unrefereed inputs in STATUS** (evidence). Five cluster results entered STATUS from the orchestrator's reading of
   logs (IIA10, CEN3, AXP2b, C10SYM B at 65519, G4/G4G; `RESULTS_REVIEW.md`, "Unrefereed inputs"); M47's REVIEW has
   no G4 addendum. Step 6 of "A lane's life" has no referee.
h. **Computation did not become understanding** (evidence, then judgement). RESULTS.md is organised by grade and
   parameter coverage; "mechanism" occurs once (l. 236). Five lanes (M53-M55, M57, M59; about 10 lane-hours) made
   mod-p statements exact; four (M43, M46, M49, M50) proved and checked generic validity of (AX)(i). The named
   bottleneck, (AX)(i) at all parameters, gained lines (M60) and census evidence (M41); no plane, and the one
   mechanism found (M40's (R) => (i)) fails at isolated points. Structural observations were accepted and left: M51's
   identities (core[14] = (2h0 - g0) core[2]; stage 10 = five functions on the 536-point cover), Astra's idea 4 (M60:
   "not attempted"), M56's real zeros of det S. No template asks "what would we understand if this works, or
   fails?". Judgement: the process rewards raising evidence levels; the exactness lanes were cheap and left a reusable
   method, but the round's momentum went there.

What worked (evidence): checks that measure (K68; M53, M57, M60 usefully re-targeted); referees that rerun (M41's
found CEN3's root-extraction bug); the RESULTS draft + review (28 corrections, 4 drifts) in about 30 min.

#### Recommendations (most valuable first)

1. **A memory tier between 3 GB and the cluster.** More RAM in the workstation (64-128 GB, if the board takes it);
   or `swarm/sw run` over ssh to a cloud machine from the AWS credit (128 GB is about $1/h; ask the user first); or a
   `swarm/sw quick` path that submits a job of at most 1 h / 64 GB and waits, without the orchestrator. Recalibrate
   gates to that tier. Gain: the largest (item a). Cost: half a day, little money. Test: lanes hitting a memory wall
   (R8: 8 of 22); hours stopped or waiting for jobs under 64 GB (R8: M52 about 4 h, then stopped).
2. **The strongest model for the hardest structural question.** Fable / Astra for "why" and "find a formulation";
   Opus for libraries, measurements and pipeline replays, perhaps at xhigh, not max. Gain: B1 would not wait 2.5
   days. Cost: none. Test: Fable hours on structural lanes (R8: about half: M39, M46, M48, M49 were not).
3. **Understanding as a deliverable.** Each brief: what we learn if it works and if it fails. Each `result.md`: a
   short "what this says about the structure" (graded heuristic). At a round's close, replace the prose copy of
   STATUS in RESULTS.md by one or two pages "what we understand now": mechanisms, surprises, unexplained regularities,
   with pointers (keep the review of grades). Gain: the process serves the owner's aim and loses a duplicate layer.
   Cost: a paragraph per lane; two pages for the owner per round. Test: the owner says whether the R9 page told him
   something new; number of R9 lanes whose question is an explanation.
4. **Fold the prior-art search into brief writing.** The orchestrator and the user agree a question of at most ten
   lines; a fresh Opus xhigh agent searches and writes MISSION.md and PRIOR_ART.md together, with "Required reading";
   the user approves. For a long or costly lane, add an independent check. Gain: all 18 R8 briefs were changed anyway;
   one round trip and the search leave the orchestrator's context. Cost: as now. Test: briefs changed after drafting;
   "repeats earlier work" findings (R8: 5 of 18).
5. **One home per fact.** Grades: STATUS only, quoted from a named REVIEW verdict. Job state: JOBS.md only (others name
   the request). LANES row: state in at most 20 words plus a pointer. Gain: fewer drifts and edits. Cost: discipline;
   the STATUS migration does most of it. Test: drifts at the next RESULTS review (R8: 4); coordination commits per
   lane (R8: about 15).
6. **Referee cluster results before they change STATUS.** A fresh agent (about 20 min) reads the logs, checks the
   input's hash and writes the dated addendum; batch several. Cost: about 5 short agents per round. Test: unrefereed
   inputs at the next close (R8: 5).
7. **Clerk work off the orchestrator.** A script drafts the OUT row (sacct state, elapsed, MaxRSS, gen_solve's UNIT /
   BASIS / NO ANSWER) and copies and strips logs; a finisher agent, not the orchestrator, debugs a stopped lane's code.
   Submit both primes at once when an answer gates a lane; send single runs over 12 h to a non-preemptible machine
   (AWS: only when the user asks for it, `rules/ORCH.md`). Cost: an afternoon of scripting. Test: ORCH commits per cluster
   outcome (R8: 1.2); hours between the first prime's answer and the second's.
8. **Re-scope the `knowledge/` plan** (policies 2, 4, 5): at most three topic files; a ledger of attempts per open
   statement; scope in every index line; delta reviews with archiving; REFEREE.md asks for replacement entries. Gain:
   the plan's benefit at lower cost and risk; faster checks. Test: attempts a check finds that the ledger lacks
   (target: at most one per check); always-read under 15 KB.
9. **Keep documents to their stated length**, or change the limits: checks one page, REVIEWs two, LANES cells one
   line. Test: median words (R8: about 1,400 and 2,400).
10. **Measure R9 against R8 baselines**: memory walls 8/22; slot use 54 %; repeats 5/18; STATUS drifts 4; unrefereed
    inputs 5; Fable hours on non-structural lanes about half. Drop the citation count.

### Decisions (the user, 20 Nov, after the assessment; the orchestrator)

The user adopted the plan above, the assessment's recommendations a-l below, the per-round `IDEAS.md` with a ledger of
unexplained regularities, and exploration lanes; the memory tier is deferred (ideas, not memory, are the main limit;
`mit_normal` estimated a week's wait on 20 Nov). Written into `rules/ORCH.md`, `REFEREE.md`, `LANE.md`, `CLUSTER.md`,
`COMMON.md` and `rounds/template/` on 20 Nov.

| # | Decision | Where |
|---|---|---|
| 1 | STATUS: one `###` subsection per statement; grade quoted from a named REVIEW verdict; no job IDs or running states | ORCH "Keeping the files clean"; template |
| 2 | Templates for STATUS, IDEAS, JOBS, BULLETIN; a new round is built from them | ORCH "A round's life"; `rounds/template/` |
| 3 | A per-round `IDEAS.md`: every idea tested, set aside with a reason, or carried over; ledger of unexplained regularities | ORCH; LANE "End"; REFEREE |
| 4 | Exploration lanes without a required result; a brief need not ask for a statement decided at some level | ORCH "A lane's life"; LANE; K34 |
| 5 | Round close: RESULTS.md = 1-2 pages "what we understand now" (not a copy of STATUS), its review also checks STATUS grades; knowledge review; closing notes; process check | ORCH "A round's life" |
| a | `knowledge/`: INDEX.md (always read, scope in every line, tool pitfalls in full), `mathematics.md`, `methods.md`, `process.md`, `attempts.md` (ledger of attempts per open statement) | ORCH "Keeping the files clean" |
| b | Knowledge review of the round's added or changed entries, removed entries deleted (archive dropped by the user, 20 Nov; a row in review_log.md and git keep them), full review every third round, table kept / rewritten / merged / archived | ORCH "A round's life" |
| c | Referees give replacement text for existing entries (no "Update" bullets), a new entry only if none fits, and attempts-ledger lines | REFEREE |
| d | (as 1) | |
| e | One home per fact: grades in STATUS, job state in JOBS.md, a lane's state in LANES at most about 20 words, ideas in IDEAS.md, lessons in the knowledge base | ORCH "Keeping the files clean" |
| f | A cluster-result check (fresh Opus xhigh, about 20 min, batched) before a cluster result changes STATUS | ORCH "A lane's life" 6; REFEREE; CLUSTER |
| g | The orchestrator does not do lanes' work (a finishing agent debugs a stopped lane's code); a script drafts OUT rows and copies logs; both primes at once when an answer gates | ORCH "Role"; CLUSTER |
| h | Fable and Astra for structural, explanatory and formulation lanes; Opus max for libraries, measurements, replays, pipelines | ORCH standing rules; COMMON "Setup" |
| i | Briefs say what we learn if the lane works and if it fails; `result.md` has "What this says about the structure"; RESULTS.md as in 5 | ORCH "A lane's life" 1; LANE "End" |
| j | Changed (the user, 20 Nov): for every lane, one fresh agent searches, runs the first test and writes `PRIOR_ART.md` and `MISSION.md` together from a question agreed with the user; no separate checker (the value of the round-8 checks lay in that work by a fresh agent) | ORCH "A lane's life" 1-2; REFEREE "Prior-art check and brief" |
| k | Replaced (the user, 20 Nov): no hard size limits; every agent judges what is sensible and relevant; regular cleanup cycles at every round's close (all maintained files, the whole set every third round) | ORCH "Keeping the files clean", "A round's life" 2; REFEREE |
| l | Process check at each close against the previous round; round-8 baselines below | ORCH "A round's life" 4 |
| m | Referees, cluster-result checkers and the agents of a round's close write the graph, the knowledge entries, the attempts ledger and the round's IDEAS.md themselves; lanes never write facts; the orchestrator reviews every diff and commits (the user, 20 Nov) | ORCH "A lane's life" 5-6, "Keeping the files clean"; REFEREE; `knowledge/graph/README.md` |

Round-8 baselines (from the assessment): lanes at a memory wall 8 of 22; lane-slot use 54 % (18 Nov 21:26 to 19 Nov
20:52); briefs that repeated earlier work 5 of 18; STATUS drifts found by the record's review 4; cluster results in
STATUS without a referee 5; Fable on non-structural lanes about half of its lanes (M39, M46, M48, M49).

Still to do, before round 9's first lane (1 and 2 done 20 Nov: 4f51d93, bb26c1a; the STATUS -> knowledge-graph
migration done 20 Nov, see the proposal below; 3 done 20 Nov: `swarm/ORCH/cluster_out.py`, 21 offline tests; the
live comparison waits for the cluster login):
1. Rewrite `rounds/R9/STATUS.md` into the new structure (content unchanged; grades quoted from REVIEW verdicts; job
   state moved out), then a fresh check that nothing was lost or changed.
2. Migrate `KNOWLEDGE.md` into `knowledge/` (decision a), which is also round 8's knowledge review (decision b), then a
   fresh check against the old file; then point `rules/COMMON.md`, `LANE.md`, `REFEREE.md`, `INDEX.md` to
   `knowledge/INDEX.md`.
3. The OUT-row script (decision g).

### Proposal: a knowledge graph of facts instead of STATUS.md (the user and the orchestrator, 20 Nov)

Inspired by Danus (github.com/frenzymath/Danus, `danus/core/DATA_MODEL.md`): one markdown file per verified fact with a
YAML header (content-hashed id, predecessors = the dependency edges, glossary, references), statement and proof in the
body; no status field (only verifier-accepted facts exist); revocation moves a fact and all its descendants to
`_revoked/` with a log; the overview is computed on demand and never stored, "so no double-write drift". Danus as a
system does not fit us (an LLM verifier of natural-language proofs; no evidence levels, cluster or checker programs;
codex-bound); we will not pilot it (the user). Its data model fits: "one home per fact" holds by construction, the
trust base becomes explicit, revocation becomes mechanical.

Design for us:
- `knowledge/graph/<id>.md`, plain text in git, global (not per round). Header fields: `id`, `title`, `statement`
  (with hypotheses), `supersedes`, `status` (open / partial / proved / refuted / superseded), `evidence` (a list:
  level, grade, the REVIEW verdict it is quoted from, scope, files, `depends_on` ids). Body: short notes and pointers;
  proofs stay in the lanes.
- Ids: the first 8 hex digits of SHA-256 of the statement and hypotheses as written at creation. The statement is
  frozen; restating it (e.g. stage 9 -> stage 10) creates a new fact with `supersedes`. Title, status and evidence
  change without changing the id; parallel lanes need no counter. References carry both, `[[3f9a1c07|(ii-a) first
  target]]`; existing short names ((AX)(ii-a), Theorem A0^(2)) become titles.
- Open questions are facts with status `open`; tools and engines are facts too (qexp with Fact E, CORE10, M25's line
  system, the certificate checkers), so a dependency on an exporter is an edge.
- No written STATUS.md. A command (e.g. `swarm/sw status [--topic AX] [--open]`) renders the overview on demand from
  the graph: grouped by statement, with title, id, level, grade and what is open; filters let a lane read only what
  concerns it. The same script checks the graph: references resolve and their titles match; no fact is graded above
  what it depends on; every quoted verdict exists; revoking a fact (a bug in an exporter or checker) lists every
  descendant. At a round's close it may write a snapshot `rounds/R<n>/STATUS.md` marked "generated; do not edit".
- Per-round STATUS copies end; a round keeps `LANES.md`, `IDEAS.md`, `JOBS.md`, `BULLETIN.md`, `RESULTS.md`.
- Unlike Danus, CLAIMs mod p and numerical results are facts with their level, since they guide the work.
- The knowledge index can be generated the same way, from a one-line summary field in each entry of the topic files,
  so that neither overview is ever written by hand.
- What stays written by hand: the fact files, the knowledge entries, `RESULTS.md` ("what we understand now"),
  `IDEAS.md` with the ledger. Their size is judged by the writer, not capped; the cleanup cycles prune them.

Migration (done 20 Nov: 119 facts, `swarm/facts.py` with 30 tests, a fresh check with 20 injected faults and two
passes; the rules switched): one agent fixes the schema, writes the render-and-check script with tests and
turns each `###` subsection of `rounds/R9/STATUS.md` into fact files (plus the tool facts); a fresh agent checks that
the rendered overview says what STATUS.md says (nothing lost, no grade or scope changed) and that the checks run; then
the rules switch to the graph and `rounds/R9/STATUS.md` becomes a generated snapshot.

