# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R13 (`rounds/R13/LANES.md`), opened 28 Nov 21:02, the first
round of the new process; its aim is agreed with the user after M119. R13's close merges
everything since commit 7f3423a (named at the top of R13's `LANES.md`).

## Now (30 Nov 09:05)

- M120 ENDED 29 Nov 22:05; refereed 22:07-23:03 (`swarm/M120/REVIEW.md`, c8d6c99): E1 (part (a)), E2-E3 (lines of
  (b)), E4-E6, E7-E8 ((i) lines) ACCEPTED; ILINE7 and MODELCERT ACCEPTED after REFCHK1 (31026947, passed 23:07);
  P1-P5 CLAIM. Every later CERTIFICATE OK of M120's jobs needs the same two-checker run (README REFCHK1). For R13's
  close: M120's review and its proposed fact texts. Follow-up lanes proposed to the user (22:00), not agreed: (i)
  development lane; a second exporter with a kept (the referee has since confirmed group 7 by a patched exporter2).
- **Overnight mandate (the user, 30 Nov ~00:00, asleep):** when M121's brief writer finishes, launch M121 on Opus,
  effort max, taking its suggestions into account (no showing the brief first). When M122 finishes, resubmit M120's
  cluster jobs with its code where sensible. When M121 ends: referee, then the follow-up lanes the referee
  recommends; keep going by judgement. Every incoming cluster result is checked by a referee agent. Not without the
  user: closing the round, graph changes, rules.
- M121 DROPPED before launch (30 Nov 00:26): its brief writer's first test tripped the agreed stop rule (no pure line
  identity up to degree 22 on M119's raw stage-10/11 system; `swarm/M121/BRIEF_NOTES.md`).
- **M123 ENDED 30 Nov 08:55** (wrap-up at the user's request, context near 1M; final `swarm/M123/result.md` in
  a315064). **Do not start M123's referee until the user says so** (the user, 08:5x). M123's advice on its pending
  jobs (result.md §8): EPS0 could be cancelled (low value, 380G; asked the user); PLANE2 redundant if chart_h1 is [1]
  at 65519; CONES redundant if both chart_h1 are [1]; lineA first to cancel if memory is short; keep the rest. Local
  line (1,-2,s) checkpoint `swarm/M123/scratch/lane/cert/1m2s_D46.cert.work/` (1.4 GB): resume only if LINES 1m2s
  fails (result.md §7), else delete. M123's rule notes for the user: SW_MEM_GB non-integer breaks `sw`'s cap check;
  `pgrep -f` matching the caller's own command line kills the caller.
  Later: OUT rows for its running jobs; the referee runs refcheck.py on the LINES certificates.
- New orchestrator session (the user, 30 Nov ~09:00): restart the watcher (command at the end of 'Now'); the ssh
  ControlMaster was renewed 08:2x (24 h).
- **Lane time limit: at most 5 h from now on** (the user, 30 Nov 08:5x; the user updates the rules). Briefs say so.
- Was running (30 Nov 01:40-08:55): M123 (Opus max, cores 0-7, 5 GB; ID in `swarm/.state/M123.agent`): (i) at stage
  10 by family certificates on M119's degree-18 matrix; its FAMILIES msolve jobs on the cluster (cone_hs [1] 03:07,
  plane1gs [1] 06:01, both mod 65521; chart_h1 at two primes running), LINES, CONES, EPS0 (`rounds/R13/JOBS.md`).
  Its cluster results get checked by M123's referee at lane end (batched). LINES 1m2s was preempted once (06:01).
  LINES 36s, 3m12s, 3m7s: exact certificates (CERTIFICATE OK, 08:29; certs 1.7-2.3 GB on the cluster; the referee
  should run refcheck.py on them as in M120's REFCHK). M60gen runs from bd5099c despite M123's 04:25 correction
  (missed by me); its target's coefficients are < 2^63 and it is lifting, so kept. PLANE2 31060928 waits.
  The ssh ControlMaster dropped ~07:xx and the user renewed it 08:2x: after a drop, the watcher stays alive but silent.
- M124 ENDED 02:45 and refereed (`swarm/M124/REVIEW.md`, 03:3x). **Switch CERT21D -> CERT21E** (only if CERT21D is
  preempted before `abcd.out.lu`/`abcd.ckpt` exist): 1. cancel CERT21D and confirm it ended (sacct); 2. if
  `work_cert_D21_k_2_g_17_r2/abcd.out.lu` or `abcd.ckpt` exists, keep CERT21D (resubmit it); 3. delete
  `abcd.out.lu.tmp`; 4. submit CERT21E (`swarm/M124/cluster/README.md`) from ONE pinned worktree, the same at every
  restart; 5. never run CERT21D's command there afterwards. Small open fixes in M124's code (old logs under
  --reuse-probe: compare the whole header incl. --newvars; require a header; hash the commit record): before it
  becomes the default for reuse of M120/M122 logs.
- The user's answers on the rule gaps (30 Nov 08:4x): referees no longer submit cluster requests; the stop-rule case
  for brief writers is in the user's rule edits; no resumable cluster jobs by default (not worth it every time; use
  M122/M124's code where a job is long and preemption likely); the waiting rule stays (M124's "moved to the
  background" remark: no change unless it recurs).
- M122 refereed (`swarm/M122/REVIEW.md`): tool ACCEPTED; until M124's fix, run M122's scripts with one fresh output
  directory per question (they reuse RESULT lines of another question). CERT21D is safe as submitted.
- Fixed 30 Nov 01:5x: `swarm/sw run` now prints its memory hint also for exit 143 when the scope's Result is oom-kill
  (M123's brief writer lost six runs to the silent case).
- M122 ENDED 01:01: resumable probe + LU file (`swarm/M122/lane/`, drop-in for M120's scripts: use them for long
  probe or certificate jobs at risk of preemption; not a default, the user 30 Nov). CERT21D (31040320, M122's code, after
  LUPROBE21B) replaced CERT21B. If LUPROBE21B is preempted: M122 README LUPROBE21C + CERT21C (cancel CERT21D).
- **LUPROBE21B (01:44): mod p, kappa^2 g^17 r2 lies in the universal stage-17 ideal at degree 21** (parity 1, K_21 of
  dimension 82): part (b) at every (h0, g0) with g0 != 0, CLAIM until CERT21D (31040320, M122's code, 1000G; eligible
  01:47) gives the exact certificate; then REFCHK-type two-checker run (`swarm/M120/cluster/README.md` REFCHK1,
  `review/refcheck.py`), a referee, and PROOF_B.md (M120's conditional write-up) to be completed. Tell the user first.
- CERT21D (31040320) RUNNING since 02:10: LU done 04:36 (rank 228714, 2 h 26; `abcd.out.lu` saved), lifting from
  04:41 (8-29 h, hourly checkpoints); a preemption restarts the same job, which reads the LU file and the lifting
  checkpoint. CERT21E is no longer needed. When it ends with CERTIFICATE OK: two-checker run (REFCHK, refcheck.py
  needs about 3 x the file's size in memory: file may be ~100 GB), referee, PROOF_B.md; tell the user first.
- Cluster-result check done (02:2x, 247k tokens, 24 min; addendum in `swarm/M120/REVIEW.md`, 898582c): LUCERT19,
  LUCERT20B, UNIVPURE8, LUPROBE21B correct as read, CLAIM; universal pure degree mod p exactly 21. Still to check
  later: UNIVPURE7 (ranks must match LUCERT18/19), CERT21D, and ILINE6 ((i) on s(1,1,1) at stage 15; its
  certificate passed both checkers, REFCHK2 02:41; a referee addendum is still due, batch it with the next result). UNIVCERT7 can only end without a target
  (cancel only if it blocks, the user's rule).
- M120's cluster jobs: `rounds/R13/JOBS.md`. The Singular route (UNIVPURE7B, UNIVCERT7B, UNIVCERT7) duplicates the
  LUCERT jobs: cancel them only if they block more urgent jobs (the user, 29 Nov 21:1x), e.g. LUPROBE21 (1.3 TB,
  after MODELA) or LUCERT20B waiting for memory (4 TB per user). Keep UNIVPURE7 (second engine for degree 19).
- Done 28 Nov: M112/AXREPRO check (29caeb2, ACCEPTED, relative to one exporter); M119 (ad36c71,
  the user's ultra experiment: sound; (i) at stage 10 known; modestly new: exact points, explicit surface containing
  Z, planes, J_8 nonempty); `rounds/R13/STRATEGY.md` (8646af4); M120's brief (`swarm/M120/BRIEF.md`, `BRIEF_NOTES.md`).
- Strategy in short: (ii-a) first, then (i), by recording the pivots of the elimination over Z[params] (low degree,
  so explicit curve lists), never minors; drop one-prime and modular-lift routes; park X58's lanes.
- Memory: one 9 GB cap for all agents' runs on the workstation (`HOWTO.md`, Agents).
- Cluster checkout cleaned 28 Nov (R13 `JOBS.md` NOTE row); `HOWTO.md` checks it before every submission.
- Next free IDs: M125, X59, S2.
- Watcher: restarted 29 Nov 19:4x (background Bash task of this session; restart after every exit). Its patterns:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig'`.

## Waiting for the user

0. Lessons dropped (29 Nov); the user's rule edits remove them (uncommitted at 15:0x). Leftovers flagged to the user:
   COMMON "Where things are" (two lines), `rules/close/RECORD_REFEREE.md` line 4, K numbers in `rules/CLUSTER.md`.
1. No separate (i) lane until M120 has its curve list (STRATEGY.md), unless the user wants two proof lanes; M120
   itself may work on (i) (the user, 29 Nov 19:47).
2. Later: X58's four lanes (parked; STRATEGY.md says none serves (i) or (ii-a) directly); exact Q-models as tool facts.

## For R13's close

- The graph merge reads every review changed since 7f3423a. The batched short referee of 27 Nov (31c0dfc: M93,
  M107, M108, X43's check, M109) worked under the old rules and already made its graph changes: tell the merge not
  to repeat them. M112 and M115 changed nothing; their `REVIEW.md` only propose graph changes (old format). The
  change to `swarm/X47/REVIEW.md` in 50c48bc is wording only. On top, by the user's decision: M115's three optional
  side facts, M117's list (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`), M112 (AXREPRO checked), M119's review.

## Outside the repository

- The experiments of 27-28 Nov: `~/Code/astra-AX`, `astra-AX0` (copied into `swarm/M112/astra/`,
  `swarm/M115/astra/`), `astra-ultra-AX` (copied into `swarm/M119/lane/`).
