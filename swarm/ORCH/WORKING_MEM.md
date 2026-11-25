Last updated 2026-11-24 22:40 by the orchestrator (Claude Opus 5.5), at the end of a session; the next starts 25 Nov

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
  380 GB, 48 h; master + DMTCP for long runs; a master `[1]` is a CLAIM until 0.11.0 agrees: the user chose to keep
  this rule). Exclude node1305, node4802, node4803, node4100-c1, node5702-c1 (the drivers do). A decisive OUT row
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

Round 11 opened 24 Nov 17:24; **no lane is running**. Round 10's close, the IDEAS clean-up, the rules clean-up and the
qslib review (M90, refereed; qslib bd4beeb, gen_solve.sh 97a2522, pulled on the cluster) are DONE. The aim stays
(AX)(i), the open core (container theorem 30948700 ACCEPTED; E_T open); (ii-a)'s first target f55883cb is the other
open front. The user said on 24 Nov: **WAIT with M86, M87, M88** (launch only on the user's go). Proposal for 25 Nov,
to put to the user:

1. **M86** (follow-up of M85, target lane; brief from `swarm/M85/result.md` Sec. 6 and `swarm/M85/REVIEW.md` Open
   ends 1-2; no separate prior-art check needed, as for M85). It decides the class t = 3 on the line g0 = 6 at 65521
   from nine cluster answers; **1 of 9 is in** (FRECON3 utT HOLDS at both primes, OUT row 22:26). Waiting: CERTP utP,
   vtP at 65521 (380G reruns 30416214, 30397118, both PENDING in the 380G queue since 18:33/22:26); RADP utP, vtP
   (30376050, 30376053); FRECON nr2wt (30367048); FRECON2 nr3wt, Z2, a2vwt (30370912, 30370917, 30372107). 65519 twins:
   CERTP 30365378 (128G, at its limit, will likely OOM), 30365379, and the 380G twins 30416215, 30416216; RADP
   30376059, 30376063. M86 can start before all are in: meanwhile Lemma R with lengths (R10 IDEAS I66), the fallback
   if RADP answers 0. The D_ell shortcut (I69) does not work within a one-prime method (the user asked to remember it;
   it is recorded in LANES.md). Model Fable or Opus, my choice.
2. **Prior-art checks for M87 and M88** (both need one before a brief): M87 = Route C for (i), is the failure set Z
   finite (`rounds/R10/STRATEGY_i.md`); M88 = (i) on planes by weighted F4 on the cluster (K63, R11 I39). Details in
   LANES.md. They can run in parallel with M86 (limit 4 lanes).
3. **M89**: a one-hour referee reading of `swarm/M64/review/ref_u2jet_sym.py` (grades e78f3c05's s0 != 0 case). Cheap;
   can go any time on the user's go.

## Cluster jobs still running (25 jobs at 22:30; rows in `rounds/R11/JOBS.md`)

- **M61/IIA10W 30237132** ((ii-a) chart AN plane at 65519, msolve 0.11.0; answer expected ~11-25 15:30, Slurm limit
  16:45). When it ends: OUT row, then its own short cluster-result check (needs COMPLETED, answer UNIT, input hash
  276258d6, a 219-byte answer at 65519; the M84/REVIEW.md addendum of 24 Nov covers the rest). Then b9112a7a's 65519
  entry becomes 0.11.0, f55883cb loses "mod p" from `missing`, then M61's end and its referee. This is the most
  important result due tomorrow: check it promptly.
- **M77/Q2PLANE** 30273740 (65521, checkpointed) and 30397121 (65519, master under DMTCP, PENDING at 380G; the first
  master run under DMTCP): cluster-result check, then fact bb4140b9; delete the checkpoint images after.
- **M85's jobs for M86**: above. Resubmission recipe (if another CERTP OOMs): `rounds/R11/JOBS.md` SUB row 22:26
  (shell_job.sbatch from worktree mhd_m85a, `M85_SCRATCH=../out/M85/CERTP/<scr> swarm/M85/cluster/job.sh cert <p>
  <unit> 1 32 160000 "<theta>"`, 380G, --requeue).
- **X41** (closed lane; nothing in round 11 waits on them): s11plane-65521 30118761, aff10Q 30118763, guard lines
  30118772, 30262799, 30266837, 30397122, Qc-RS64 30192149. OUT rows as they end; no resubmissions (the user: stage-11
  work only if taken up again).
- Cluster clean-up: worktrees mhd_m83, mhd_m83b, mhd_m83c, mhd_m85e removed 24 Nov 22:30. Left: mhd_m85a-d (running
  jobs). out/M83 (7.4 GB) and out/M85 (2.3 GB) kept until M86 says whether it reuses the families and bases there.
  Locally: `swarm/M90/scratch/` (git-ignored) can go.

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
