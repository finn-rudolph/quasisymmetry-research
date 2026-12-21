# Orchestrator working memory

**Pressure verification complete.** The joint cached audit 33707756 of the X261 join at
`621db2e` proved all 44 frozen statements and 44 witnesses at their frozen types with only the
standard axioms; merged into `swarm` at `e5ac75e`. [R24](../../rounds/R24/RESULTS.md) closed at
`aa79c34`; its files and those of [pressure verification](../../rounds/pressure-verification/LANES.md)
are frozen from the opening of R25.

**R25 open** (19 Dec 09:46, [LANES](../../rounds/R25/LANES.md), aim and decisions in
[aim.md](../../rounds/R25/aim.md)); the watcher watches R25.
1. **M274** ENDED: `QS.Rigidity` (with B nowhere zero), its witness and definitions frozen with the
   user's go and merged at `3e39862`; review FAITHFUL; the referee shows it implies `QS.PressureRigidity`.
   `statements/Rigidity.md` is its source of truth; the paper excerpt `swarm/M274/paper_main.tex` is only its
   origin (the user). No cluster check for this merge (the user, 19 Dec). Proof lane later.
1b. **M275** (definitions lane): independent, Fable 5.2 xhigh, cores 4-7, 3 GB, 5 h, started 2026-12-19 15:08. pyenv copied from M163.
2. **M273** (cost map) ENDED 12-20 03:45 (57 min, 41.05 USD); measured map in swarm/M273/cost_map.md; Astra referee
   started 03:45 on cores 0-3. M273/giants DROPPED by the user (20 Dec), as M273 recommended.
3. **X312** (mathematical cost map; the user, 19 Dec: separate lane, Astra persistent): ranks the
   written proof by mathematical cost (case distinctions, explicit calculations vs principles,
   definitions, objects; not lines). ENDED 16:01; review ACCEPTED (7d22e23).
4. **X313** (route 19→30, X312 review next step 2; repository, Astra xhigh, 8-11, 2 GB, 5 h) and
   **M276** (fresh proof of 30 on the closed-line plateau, next step 1; repository, Fable 5.2 xhigh,
   12-15, 2 GB, 4 h): brief writers started 12-20 03:35. X313 ENDED 04:19 (31 min); its referee restarted by hand 04:22 (the queued one died: script edited
   in place, see HOWTO). M276 LAUNCHED 03:52 (referee queued). M276's writer: the X312 referee's start
   (second variation of the signed area) cannot work alone; the P5 rows must enter nonlinearly. The user, 20 Dec: launch each when its
   brief is ready (no further go needed). Both writers are pointed to the user's remark that there
   are counterexamples in R^{2,1} (positive definiteness, not flatness, matters); each decides whether
   its brief uses it. Correction (X313's writer): the repository records one, M126 Theorem 2
   (reports/geometric.tex, "Why positivity is necessary"): Lorentz-invariant vacuum field with a closed
   elliptic axis; it refutes "symmetric => no closed elliptic axis", not the pressure theorem itself.
5. **X314** (outside the R25 aim, the user wants it, 20 Dec): analytic fields, QS on two flux surfaces ⇒
   axisymmetry, or a counterexample (OPEN_QUESTIONS 2.b, analytic case; tried before without success).
   Repository, Astra persistent, cores 4-7, 2 GB, 6 h. Brief writer started 12-20 03:58; launch when the
   LAUNCHED 04:23 with `LAUNCH_LONG_OK=X314` (the user's go for 6 h); referee queued.
6. **X315** (build speed; Lean proof lane, worktree ~/Code/mhd_wt/X315, Astra xhigh, cores 0-3, 3 GB, 5 h;
   the user's go 20 Dec): RawTangent typeclass experiment, then 13's definition/proof split for 20. Brief written
   by ORCH (Lean lanes have no brief writer). LAUNCHED 04:31 with `pressure_lane.sh X315`. Heavy builds on the
   cluster from run-33707756-0. No proof referee needed if the check passes with no new sorry and no GAP.
**The user, 20 Dec 06:40:** weekly Claude limit resets 13:00 (23 % used, ultra plan): hurry. No 4-lane limit
today. Referees run on Opus by default (Agent tool, opus; launch_research.sh skips the Astra referee unless
REFEREE=astra). X314's queued Astra referee stopped; give it an Opus referee when it ends. M276's Astra referee
was already running and continues.
7. **M277** (third-order QS classification) and **M278** (fourth-order), repository, Fable 5.2 xhigh, cores 8-9
   and 10-11, 2 GB, 4 h: brief writers started 06:45; launch when ready (the user's go).
   M278 LAUNCHED 06:56 (fourth order = P5 in the graph's numbering; most strata already in the graph; open:
   cubic-first with shear j2 at p'(0) != 0, and the full jet over a circle at w0 = 0). Opus referee when it ends.
   Graph scope note for the round's close: ad58b373 and dca0c785 hold at zero transform derivatives (justified for
   fields by 75fd8d98, open for jets at fourth order).
8. **P1** (planner, not a lane; Opus xhigh via Agent tool, cores 18-19, started 06:55; the user, 20 Dec): plan for
   formalizing `QS.Rigidity` and how X313 feeds in, in rounds/R25/rigidity_formalization/plan.md (statements to
   write, proof-writer lanes). No brief writer, no referee. The user runs no programs today: slice reserve 3 GB
   (cap 12 GB) via swarm/.state/slice_reserve_gb, also in X315's worktree (its swarm/sw updated, uncommitted).
9. **X316** (bridge statements to `QS.Rigidity`; Lean statement lane, worktree ~/Code/mhd_wt/X316, Astra xhigh,
   cores 12-15, 4 GB, 4 h; the user, 20 Dec: start without waiting for P1): LAUNCHED 06:53. When it ends: a fresh
   **Opus careful reviewer** (Agent tool, opus; rules/lean/STATEMENT_REFEREE_CAREFUL.md), then the user freezes.
   ENDED 07:10 with B1-B5 at ef144ed; Opus careful review via pressure_review.sh (now Opus by default,
   REVIEW_MODEL) started 07:11. Then the user freezes.
10. **M279** (prototype of X313's ending; Lean proof lane, worktree ~/Code/mhd_wt/M279, **Opus xhigh** (the user),
   cores 0-1, 3 GB, 4 h): LAUNCHED 07:00 with PRESSURE_ALLOW_CLAUDE=1. X315 (paused on 0-3) resumes on 2-3 or on
   the first free block. P1's plan done (rounds/R25/rigidity_formalization/plan.md): 41 + bridges B1-B6; B4
   (collar, cb833b77) is the bulk; next lane proposed: L1, the B4 split.
11. **M280** (B4 split for QS.Rigidity; repository, Fable 5.2 xhigh, cores 2-3, 3 GB, 4 h; the user's go 20 Dec):
   LAUNCHED 07:21. Opus referee when it ends. X316's drafts copied to swarm/M280/x316_drafts/ (Claude lanes
   cannot read worktrees); tell it if the review changes B4.
**Standing decisions of the user, 20 Dec 07:15:** (a) freeze a statement on a FAITHFUL careful review without
asking (reopening a frozen row still needs the user's go); (b) when Lean proof writing is ready, start **Opus xhigh**
proof writers (M numbers, `PRESSURE_ALLOW_CLAUDE=1 swarm/ORCH/pressure_lane.sh`) without asking. Plan for
QS.Rigidity: after X316's freeze, P0 (assembly) and proof lanes for B1, B2, B3, B5; B4's lanes after M280 (split)
and its statements. **Memory (the user, 07:25):** don't ration it; proof writers share the mmapped Mathlib
oleans, so per-lane allocations may sum past 15 GB (the 12 GiB slice cap still protects the machine). The binding
limit is the lane count: **cores do not restrict which lanes start (the user, 10:00)**; check_lane_slot allows any
overlap, range 0-15, at most 16 active lanes (LANE_LIMIT). Start queued lanes as soon as their briefs are ready.
12. **M281** (the user, 07:45: "Are there smooth equilibria that are QS on a shell and practically useful?";
   repository, Opus xhigh, cores 14-15 once X316's review frees them, 3 GB, 4 h): brief writer started 07:46; it
   makes "practically useful" precise; check its reading with the user. Opus referee when it ends.
   Core plan after X316's freeze: proof writers P0+B1 share 12-13, B2 shares 0-1 with M279, B3 and B5 on 4-7 when
   X314 ends (about 10:25) or as the 10-lane limit allows.
13. **X316 ENDED, FAITHFUL, frozen and merged (c6102f5)**; my cached rerun at ef144ed: build, axioms, fit ok.
   Proof lanes (Opus xhigh, 4 GB, 4 h): M282 (45 assembly + B5) and M283 (B1) on 12-13, M284 (B2) on 0-1 with M279,
   launched 07:51-07:53. M285 (B3) brief written (cores placeholder), waits for a core block. Final module of 45
   imports 41's proof: cluster build only. B3's solid-torus argument needs a proof referee.
   M281's brief is ready: show the user its reading of "practically useful" (U1 QS one helicity on every torus,
   U2 no Killing field on any open part of the shell, U3 dp != 0) before launching on 14-15.
   M278 URGENT 07:46: literal fourth-order jets with a first pair and shear have closed non-circular members;
   forwarded to M277's INBOX (same pitfall at third order).
14. **09:40-09:55:** watcher was unarmed 07:46-09:39 (my slip): always re-arm right after an ack. B1 (M283) and B2
   (M284) proved, checked, merged (aedcaee, 4476d03). M282 PAUSED, its build SUB 33831330 (8 c, 64 G, 2 h; archive from
   bundle, sha ok); resume M282 on 12-13 when it ends. X315's three jobs OUT (bench: RawTangent whole 5,088 s -> 114 s
   typed); X315 RESUMED 09:45 on 12-13, 250 min, 4 GB. M285 (B3) RUNNING on 0-1 since 09:41. Opus referees of M278
   (10-11) and M280 (2-3) running since 09:42. M279 PAUSED: X313's ending kernel-checked in ~115 s; its benches
   bench (8 c, 380 GB, 24 h) and bench-e (4 c, 380 GB, 8 h) need the user's go (size). Next lane: B4 statement lane
   (Astra xhigh, X317) from M280's split.md after its referee; M280 §9 follow-ups.
15. **09:55, the user's go:** M279 benches submitted (33831723, 33831724; cluster worktree ../mhd-M279). Lanes queued for
   cores: X317 (B4 statements, Astra xhigh, 2-3 after M280's referee; brief committed), M286 (check of B4.5_shear,
   Opus, 4-5), M287 (M181 Prop A for B4.4, Fable, 6-7), M288 (rows R.1-R.6, Fable, 8-9 after M277), M289 (the
   user 09:56: shear iota' at a single QS surface, smooth vs analytic; Fable, 10-11 after M278's referee).
   Brief writers for M286-M289 running.
16. **10:00:** X317 RUNNING (09:56), M288 RUNNING (09:56), M286 RUNNING (09:58). M277 ENDED 09:57, Opus referee on 8-9.
   M290 (the user: OPEN_QUESTIONS Question 4, **Opus max**, with brief writer) brief writer started 10:00.
17. M289 RUNNING 10:01 (10-11). For the round's close: OPEN_QUESTIONS 2.a/2.b/2.c's smooth "yes"/"no" rest on X167, which is
   axisymmetric on its QS interval: say so (M281's and M289's brief writers).
18. **10:12** M280 reviewed (Opus): split, B4.1a-d, B4.2, B4.3, B4.4a, J1, J2 (new shear route), C ACCEPTED; forwarded
   to X317, M286 (narrowed to analysis/conventions), M287 (test the two shortcuts first), M288, M289. For the close:
   REVIEW proposes extending 0eb11dc3 to finite order >= 3 and a new fact (zero shear at order exactly two). M285 (B3)
   merged 91a4dd8. X315 PAUSED for X315/weights SUB 33833117. When X317 freezes: Opus proof writers for
   B4.1a-d, B4.2, B4.3, B4.4a, J1, J2, C.
19. **10:15** M291 (the user: make explicit the unknown constant of a quantitative QS barrier, design implications; Opus
   max): brief writer started; it identifies which statement the user means; check with the user before launch.
20. **The user, 10:25: "fourth-order QS" means M278's STRICT definition** (the degree-4 radial force equation has a
   periodic beta_4); literal-order counting gets a note in the graph at the close. M292 (closure on Gamma_0/1/3 at
   rational meeting angles, b99627ae; Fable xhigh) brief writer started 10:26. M291: waiting for the user to confirm
   candidate 1 (cb049dac). Cluster: all four jobs FAILED 10:10 with Disk quota exceeded = file count (scratch out/ has
   890k files); clean redundant project copies of ended lanes, then resubmit M282/build, M279/bench(-e), X315/weights.
21. **The user, 10:32: no NOTE rows for cluster deletions in JOBS.md** (cluster_rm.sh's own log suffices). Removed today's 21.
22. **Run `date` before writing a time** into an inbox note or a row (10:50: three notes carried guessed times 10-20 min ahead; corrected). Brief writers must run tests through `swarm/sw run` (M296's ran plain taskset because no cores file existed: write `swarm/.state/<ID>.cores` when starting the brief writer).
23. **The user, 10:54: until the weekly reset at 13:00 the round's aim does not restrict which lanes run** (use up the weekly limit). Started at 10:54: an Opus xhigh referee addendum to M275 review next step 1 (`swarm/M275/REVIEW_addendum.md`, cores 14-15).
24. **12:19: Fable usage limit hit** (resets 13:00): M292 and M299 ended rc 1. Every other Fable lane (M289, M293, M295, M300) will stop at its next call. After 13:00, resume each with its remaining time (rename result.md to result_<n>.md first, and record the session in its row). M299 is PAUSED, M292 has gone to its referee. Opus lanes are unaffected.
25. **The user, 12:24: no need to ask before long cluster jobs** (there was no such line in `rules/`; my own habit, from R16's strategy). M293's 48 h `gb_real_q` submitted. Brief writers M311 (Theorem Q without closed lines, Opus xhigh, 4-5, 4 h) and X319 (continuation from one resonant torus, Astra persistent, 6-7, 6 h) started 12:25, from X314's referee's recommendations: launch when in. X319 NOT launched (12:31): its brief writer finds it ill-posed (no jet condition from a second torus at finite distance; the symmetric base is c∇φ, done by X142); alternative: settle d975806e (X142 second order, doubled frequency). The user, 12:36: no d975806e lane.
26. **12:35, the user: Fable lanes continue on Opus max.** Stopped M293, M300 (stop file, kill by PID); resumed M289 (100 min), M293 (133), M295 (135), M299 (161), M300 (170) on `CLAUDE_MODEL=opus CLAUDE_EFFORT=max` in their own sessions (result.md of M289, M295, M299 moved to result_1.md). M292 not resumed (finished; with its referee).
27. **13:30, the user: the agents' shared memory cap is 11 GB** (`slice_reserve_gb` 4 in main, the 222 worktrees and ../mhd-M279; swarm.slice set to 11G). Witness lanes M312–M315 paused 13:31 (the user: step back, what do the witnesses need?).
28. **16:10, the user edited rules/lean/PROOF_LANE.md** (committed): a step becomes a named lemma after about 1 h, and lanes return to
   their named lemmas until about 20 min before the limit. When a proof lane still ends early with lemmas left, resume that lane
   (its thread) rather than starting a new one. Hard analytic cores on Astra persistent (the user, M320 → X321; X322 likewise).
29. **Merge checks:** also run `check.forbidden` of lean-pressure/check.py on the lane's files (an uncommented `maxHeartbeats` fails
   check.sh step 2: M306's ClaimD:1399, fix asked of M322). **Donor cache:** after X315's merge (16:55) the verified cache
   33707756 is stale for X315's 443 modules; cluster builds in 13's cone or above use X315's project
   `../out/X315/weights/run-8ba1846b9b0d9fc16695928aaf64f0a3793fc61f/project/lean-pressure` (M282 first). Suggested: one full
   check.sh of swarm on the cluster from it, as the new verified base, once ClaimD is fixed.
30. **16:50:** `QS.CauchyKovalevskaya` sorry-free (M312, M315, M324); the witnesses of B4.4, A4, B4.4b, B4.4c, Propositions A, B too.
   Open for witnesses: `unitStrengthCollar` (M327, meridianArc). Running: M318 (Prop B core), M322, M323 (J2), M327, X321, X322
   (B4.5 cores), M279 (resumed 16:39), M328 brief writer. M327 restarted 16:38 in a fresh session after a false-positive safety flag.
31. **17:10, the user: power-save mode, withdrawn at 17:08** (the laptop stays in normal mode; M279 and M328 told both times).
Later, to agree with the user: independent Fable lanes on new proofs of the costliest parts,
and a proof lane for `QS.Rigidity` once the structure is clear.

**Cluster cleanup** (redundant now; `cluster_rm.sh`, a NOTE row each): the projects of run-33701935-0 and stage-2
run-33677465-0 removed 20 Dec, and the local worktree `join261` removed (branch kept). Left: the donor builds of the joint
audit (identify before deleting). Keep ORCH/checkX190 33126660-0 (`pressure_merged.sh` checks it at every start) and
`run-33707756-0` (the verified build).

33. **21 Dec 03:55, the user: batch25 merged** (fe45c18; M318, X323, M282): `QS.Rigidity` proved; integrated check 33884030
   passed at 7f753b7 (lean tree identical). **New verified cache:** `out/ORCH/checkM282/run-33884030-0` (project in pool: `~/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0/project`) (supersedes X315's
   weights project as donor). **M279 set aside** (the user): route (a) not ported; branch M279 kept. Call `QS.Rigidity` by name,
   not "45" (the user: the register numbers 01–44 only).

34. **04:19, the redundancy census** (the user: an agent, not a lane; no brief, row or referee): Opus xhigh via the Agent tool,
   cores 0-3, 3 GB, about 4 h. It writes only `rounds/R25/lean_redundancy_census/` (README.md first) and SUB/OUT rows of
   `ORCH/census` in JOBS; it makes no commits (commit its directory when it reports). It reads the verified cache 33884030 and
   never builds in it. The user (04:22): readability is a goal in its own right, not "only" (the agent told).

35. **04:36, the user: do X313's shorter ending anyway** (clarity; M279's route (a) stays set aside). Planner (an agent, not a lane):
   Opus xhigh via the Agent tool, cores 4-7, 3 GB, 2-3 h; writes only `rounds/R25/X313_ending/` (plan.md), no cluster jobs, no
   commits. It answers: natural-language gap lanes first? statement lanes? which proof writers, in what order? the gain.

## After every compaction or restart

1. Before decisions, reread [ORCH](../../rules/ORCH.md), [COMMON](../../rules/COMMON.md),
   [CLUSTER](../../rules/CLUSTER.md), applicable role rules, `rules/lean/*.md` and **all** of
   [lean/README.md](../../lean/README.md) and [the pressure guide](../../lean-pressure/README.md).
   Carry the user decisions below into handoffs. The user retired `AGENTS.md`. Leave its deletion untouched.
2. Run `git log --oneline -30` and `git status -sb`. Check the round and live registers,
   `swarm/sw status --tsv rounds/pressure-verification/LANES.md`, active worktree notes,
   requests and launcher logs. Verify the local memory cap.
3. Reconcile `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` with the job log.
   Check `swarm/ORCH/watch_round.sh status`. Keep the [watcher](HOWTO.md#watcher) and turn
   active. Check live worktree requests separately. Process events before acknowledging them.

## Decisions of the user

- R25 (19 Dec): see its [aim](../../rounds/R25/aim.md). Only `QS.PressureRigidity` and its
  witness stay frozen; the X186 theorem sits beside it; lines do not matter, build time does.
- Pressure verification (until R25): Astra xhigh for all roles,
  up to six agents including referees subject to available slots. Next ID X312. ORCH uses 16–19.
  Write Lean briefs, follow [proof review rules](../../lean-pressure/README.md#proof-checks)
  and automatically referee research and tooling. Freeze faithful statements after checks.
  Ask before reopening one. Keep (N) and its caches separate. No final pressure comparator
  run (18 Dec): the cached audit with `final` is the last check before merging.
- **10 GB total local cap** for agents and builds. Keep `swarm.slice` at 9 GiB with swap off.
  Serialize small targeted builds on the shared `pressure-slot-audit.lock` with one Lean thread.
  `check.sh` takes its own lock. No local clean build. Defer expensive checks during outages.
- In every brief and merge, reassess inherited and new calculations. Prefer shorter mathematical
  arguments or direct checks. Group by identity, with no file size or workstation memory target.
  Justify retained bulk in `QS/Data/` with generators, commands, hashes and the
  [index](../../lean-pressure/CALCULATIONS.md). Keep applications in `QS/Proofs/`.
- Ask authors about simple speedups over 15 minutes. Around 256 GB measured peak, assess easy
  simplifications. X271 at 364 GB and X257 at 673 GiB are approved. Ask about substantially
  larger peaks without a simple fix. Avoid elaborate tuning.
- Preserve numbered questions. Never commit PDFs or issue new certificates via M152 or M155.
  Never push `pre-squash-swarm` or M197’s private history. Edit shared scripts atomically.

32. **20:07, graph items for the round's close (added since entry 30):** M279 REVIEW (b₀₃ = 0 gap; optional fact: 23's lower tests ↔ X313's F, D); M328 REVIEW (proposed open fact: the local short form of 21's divergent end, an alternative proof of 8760daf8's divergent part; add the pivot 88g²−74g−13 to the exceptional list first).
