# Orchestrator working memory

**Pressure verification complete.** The joint cached audit 33707756 of the X261 join at
`621db2e` proved all 44 frozen statements and 44 witnesses at their frozen types with only the
standard axioms; merged into `swarm` at `e5ac75e`. [R24](../../rounds/R24/RESULTS.md) closed at
`aa79c34`; its files and those of [pressure verification](../../rounds/pressure-verification/LANES.md)
are frozen from the opening of R25.

**R25 open** (19 Dec 09:46, [LANES](../../rounds/R25/LANES.md), aim and decisions in
[aim.md](../../rounds/R25/aim.md)); the watcher watches R25.
1. **M274** (statement of `QS.Rigidity`, the X186 theorem; name by the user) RUNNING since 09:50:
   Fable 5.2 xhigh, cores 4-7, 3 GB, 4 h, worktree `~/Code/mhd_wt/M274`, launched with
   `PRESSURE_ALLOW_CLAUDE=1 swarm/ORCH/pressure_lane.sh M274`. When it ends: careful review by a
   fresh Astra xhigh referee (`rules/lean/STATEMENT_REFEREE_CAREFUL.md`; `pressure_review.sh` is
   for Fable reviews of Astra lanes, so launch it by hand); freeze only with the user's go.
   **The user, 10:55-11:08 (M274 INBOX 10:58, 11:05, 11:08):** take the shape of Theorem `thm:main` of
   `~/Code/qs-paper/quasisymmetry.tex` (excerpt `swarm/M274/paper_main.tex` on branch M274): one notion of
   quasisymmetry per surface, b any smooth periodic function, no constant/nonconstant split. State it with
   rigor, not in the paper's wording; conclusions beyond the paper's (helicity, force-free) are welcome;
   flag every difference from what was proved. The referee compares with this.
   ENDED 11:47 at 2558f0f; the user (11:52) adds "B nowhere zero on U": M274 resumed 11:52 for 40 min
   for that edit (INBOX 12:00). Careful Astra referee: blind phase running (codex thread in
   `swarm/.state/codex_referee_M274.thread`, cores 4-7). Phase 2: `codex exec resume <thread>` with the
   comparison and mechanical phases on M274's final commit (targeted builds, not the package check),
   source = the user's theorem as restated in INBOX 10:58-12:00; verdicts in `swarm/M274/REVIEW.md`.
2. **M273** (cost map) PAUSED 10:38 for M273/main (resume when it reports; map from records done), started 09:56: Opus xhigh, cores 0-3, 2 GB, 4 h, main checkout,
   launched with `launch_research.sh M273` (its Astra referee is queued). Brief writer's first test:
   13's raw-row chain RawNormal → RawArea → RawR43 → N → SignedForms holds about 23 h of the
   46 h recorded, a lower bound for any cold build; 25 and 21 come next. Expect a cluster request
   M273/main = 33713390 submitted 10:15 (32 cores, 384 GiB, 12 h). M273/giants (512 GB, 24 h) held
   until the map is in (the user, 19 Dec); then decide with the user.
3. **X312** (mathematical cost map; the user, 19 Dec: separate lane, Astra persistent): ranks the
   written proof by mathematical cost (case distinctions, explicit calculations vs principles,
   definitions, objects; not lines). RUNNING since 11:02, cores 8-11, 2 GB, 5 h; Astra referee queued.
Later, to agree with the user: independent Fable lanes on new proofs of the costliest parts,
a build-speed lane (Opus) and a proof lane for `QS.Rigidity` once the structure is clear.

**Cluster cleanup** (redundant now; `cluster_rm.sh`, a NOTE row each): run-33701935-0
(pool, 21 GB, superseded by run-33707756-0, the verified build to keep), X261 stage-2
run-33677465-0 and the donor builds of the joint audit. Keep ORCH/checkX190 33126660-0:
`pressure_merged.sh` checks it at every start. Keep `run-33707756-0` (M273 measures from it). The local worktree `join261` can go.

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
