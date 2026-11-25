Last updated 2026-11-25 11:11 by the orchestrator (Claude Opus 5.5), session of 25 Nov

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`. Current round:
`rounds/CURRENT` (R11). Lanes, planned lanes and open items: `rounds/R11/LANES.md`; ideas and the ledger:
`rounds/R11/IDEAS.md`; results: the knowledge graph (`swarm/sw facts render --index`, full `render`); lessons:
`knowledge/INDEX.md`; round 10's record: `rounds/R10/RESULTS.md` (refereed); history of round 10: its frozen files.

## Fresh session: first steps

1. `git log --oneline -30`; read this file, `rounds/R11/LANES.md`, `rounds/R11/IDEAS.md`, the tail of
   `rounds/R11/JOBS.md` and `rounds/R11/BULLETIN.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. If ssh says "Permission denied", ask the user
   for `! ssh engaging true` (Duo; the login expires about daily). Before every submission: `git push`, then on the
   cluster `cd ~/orcd/scratch/orch/mhd && git pull -q --ff-only origin swarm`; jobs whose code may change run from a
   pinned worktree (`rules/CLUSTER.md`). Outcomes: `swarm/ORCH/cluster_out.py <lane>/<request> <ids>` (sacct finds the
   log; `-o` only when it does not, with the .out/.txt log path under out/), then `--meaning "..." --append`.
3. Watcher, as a background Bash task; on each exit read its output, act, restart it:
   `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-' bash
   swarm/ORCH/watch_cluster_local.sh`. Its queue snapshot persists (`swarm/.state/watch_queue.txt`), so jobs that ended
   while the session was closed or ssh was down are reported at its first good poll.
4. Codex lanes are launched detached (`setsid nohup ... & disown`); a PAUSED Codex lane is resumed with CODEX_THREAD.

## Policies in force (details in the rules)

- Lanes: at most 4 at once; no time limit, no checkpoints, effort xhigh for every agent (max only on the user's go
  after repeated walls); a prior-art check and brief before a new lane (ORCH.md, A lane's life, 2); the referee at the
  end; an unfinished lane is resumed or followed up on the referee's word. Usage of every lane and referee into LANES.md.
- Cluster: free; lanes request freely and pause for the answers; submit their ASK lines at once (16-32 cores, up to
  380 GB, 48 h; msolve: rules/CLUSTER.md; DMTCP for long runs). Exclude node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1 (the drivers do). A decisive OUT row
  gets its cluster-result check promptly (round 10's lesson: the chart AN plane waited 1.5 days). A script that ends
  without its answer exits 3 (COMMON.md); older pinned worktrees (e.g. mhd_m85a at 44f643d) still exit 0 on NO
  ANSWER: read the log, not the Slurm state.
- IDEAS: ideas only, never results or assessments; carried entries bear on the goals and have a concrete first test;
  an entry set aside gets a clear reason. Next free numbers in R11: I75, U32.
- The user values decisions taken and explained afterwards (memory: orchestrator-agency); still ask for big rule
  changes, money (AWS only when asked), destructive actions. Cancelling cluster jobs: only on the user's go or a lane's
  request for its own jobs.
- Privacy: never commit cluster user names, cluster home paths or e-mail addresses; strip every copied log with
  `sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g; s#[a-z0-9]+@orcd-login#USER@orcd-login#g'`;
  `ls -l` on the cluster prints the user name as owner: use `ls -lgG`. `reports/notes.md` is the user's: never commit it.
- Times in files: always from `date`, never written by hand (several wrong times in round 10).

## Round 11: what we want to do now

Round 11 opened 24 Nov 17:24. Round 10's close, the clean-ups and M90 are DONE. The aim stays (AX)(i), the open core
(container theorem 30948700 ACCEPTED; E_T open); (ii-a)'s first target f55883cb is now decided mod p in every piece at
two primes (checked 25 Nov), missing only over Q. New fact 4fdfb117 (M89): Theorem 1 holds off pi(E_T(R)) u
(pi(E_A(R)) x {0}) with no open input, so the first target matters only over pi(E_A(R)) (E_A never computed: M92).
**Running (25 Nov):** (at 08:55 a global OOM on the workstation, 15 GB, stopped the session and all agents; all
five resumed by SendMessage at 09:10; fix d38977e: sw runs share swarm.slice, 9 GB in total; COMMON.md: every
computation through `swarm/sw run`. The cluster is at its per-user memory limit (about 4 TB running): 380G jobs wait
on QOSMaxMemoryPerUser; X41's six jobs cancelled on the user's go at 09:09, OUT rows written.)

1. **M86** PAUSED (Fable; resume by SendMessage): item 3 open only at FRECON nr2wt 30367048, FRECON2 nr3wt 30370912,
   Z2 30370917 (read as `swarm/M86/NOTES.md` RESUME HERE says); cut, cvt closed at t = 3 by its Proposition K, so
   CERTP and RADP are cross-checks only: five cancelled on the user's go (11:2x; OUT rows 11:32); CERTP and RADP at
   65521 (30458358/59, 30376050/53) keep running as the independent check of Proposition K.
2. **M88** running (Opus): T1 DONE: the plane h0 = 3 UNIT at both primes in 3-6 min (OUT 11:38; cluster-result check
   due; 65519's v3 build counts after the v3 suite pass). T2: ET0GEN done (e24, e32 UNIT both primes), ET0P 30476305-08
   and ET0L 30476309-14 released, ET0P2 2B 30478082 running, 2A 30478081 queued. **T3 added (the user): the
   three-parameter run** (plane s0 = 2, then all (h0, g0, s0), both primes); M88 writes the generator and requests.
3. **M92** DONE (no lane, the user): a real E_A jet in D_ell,0 certified (fact 5b284e96), E_A = E_T's trace on s = 0
   (K88); the first target stays needed at real points. Committed 1febe84.
4. **M91** PAUSED (Opus): SUITE PASS on the workstation, spr (30468449) and znver4 (30468450); v3 30472968 on node2312
   queued. Then resume it with the three registry lines (`out/M91/passes_<T>.jsonl`), it ends; referee; the orchestrator
   merges its diff (now uncommitted in the working tree; side branch m91-suite = d6a08dc for the cluster runs, without
   the later PASSIVE change) and pulls it on the cluster between jobs.
5. M61's referee and M89: DONE and committed (e131d7d). M61's referee told M86 that g0 = 2h0 (t = 3) has stage-9
   count 332, not 338 (U31).
6. **M87 dropped** (the user): its short referee runs (Opus xhigh, cores 12-15, launched 08:38): `swarm/M87/REVIEW.md`,
   the attempts-ledger line (Route C walled at the edges), the B3/B2 exploration as an IDEAS entry. Review, commit.

## Cluster jobs still running (20 jobs at 07:30 on 25 Nov; rows in `rounds/R11/JOBS.md`)

- **M61/IIA10W 30237132 COMPLETED 25 Nov 06:06: UNIT at 65519 with 0.11.0** (input 276258d6, 219-byte answer; OUT
  row 07:26). Its cluster-result check (Opus xhigh) is running (launched right after the OUT row): addendum to `swarm/M84/REVIEW.md`, b9112a7a's
  65519 entry -> 0.11.0, f55883cb's `missing`. Review its diff, commit; then M61's end and its referee.
- node5800-c1 kills jobs within 1 s (exit 0:53, no log): four 380G jobs died there on 24 Nov; excluded in the
  drivers and rules/CLUSTER.md (e711bee), the four resubmitted (b73f00e).
- **M77/Q2PLANE** 30273740 (65521, checkpointed, 33 h on 25 Nov 07:30) and 30458361 (65519, master under DMTCP,
  resubmitted 25 Nov): cluster-result check, then fact bb4140b9; delete the checkpoint images after.
- **M85's jobs for M86**: above. Resubmission recipe: `rounds/R11/JOBS.md` SUB row 11-25 (shell_job.sbatch from
  worktree mhd_m85a, `M85_SCRATCH=../out/M85/CERTP/<scr> swarm/M85/cluster/job.sh cert <p> <unit> 1 32 160000
  "<theta>"`, 380G, --requeue, --exclude with node5800-c1).
- **X41**: no jobs left (the last six cancelled on the user's go, 25 Nov 09:09).
- Cluster clean-up: mhd_m85a-d when their jobs are done. out/M83 (7.4 GB) and out/M85 (2.3 GB) kept until M86 says
  whether it reuses the families and bases there. Locally: `swarm/M90/scratch/` (git-ignored) can go.

## Next free IDs

M91, X42, S2 (M86-M89 are reserved for the planned lanes above).

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Git-ignored by explicit paths (`.gitignore`): M31's exports
`runs/i3_L10.json` (sha256 d098f96d...), `runs/iia_L10.json` (589e1d85...; both regenerated by qexp, hashes recorded in
M41 NOTES, M52 REVIEW, M57 `rerun.sh`) and eliminations `runs/i3_L10_elimA.txt` (08072f6e...), `runs/i_h0_L9_elimA_nr2.txt`
(95f4754d...); `runs/cert_iib_*.slp` (written by `verify_iib.sh` from the committed `cert/*.xz.part*`). X41's regular_plane Q answer
(`rounds/R10/cluster_out/X41_sigma11_regular_plane/regular11_p0.ms.answer.gz`, 0.6 GB; the 1.2 GB original in the cluster
checkout; regenerable by the 3 h job of `JOBS.md`).
