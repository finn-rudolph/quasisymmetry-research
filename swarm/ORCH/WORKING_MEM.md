Last updated 2026-11-24 17:36 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`. Current round:
`rounds/CURRENT` (R11). Lanes, planned lanes and open items: `rounds/R11/LANES.md`; ideas and the ledger:
`rounds/R11/IDEAS.md`; results: the knowledge graph (`swarm/sw facts render --index`, full `render`); lessons:
`knowledge/INDEX.md`; round 10's record: `rounds/R10/RESULTS.md` (refereed); history of round 10: its frozen files.

## Fresh session: first steps

1. `git log --oneline -30`; read this file, `rounds/R11/LANES.md`, `rounds/R11/IDEAS.md`, the tail of
   `rounds/R11/JOBS.md` and `rounds/R11/BULLETIN.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. If ssh says "Permission denied", ask the user
   for `! ssh engaging true` (Duo). Before every submission: `git push`, then on the cluster `cd ~/orcd/scratch/orch/mhd
   && git pull -q --ff-only origin swarm`; jobs whose code may change run from a pinned worktree (`rules/CLUSTER.md`).
   Outcomes: `swarm/ORCH/cluster_out.py <lane>/<request> <ids> -o <dir or .out under out/>`, then `--meaning "..."
   --append`. Strip user names and cluster paths from anything copied.
3. Watcher, as a background Bash task; on each exit read its output, act, restart it:
   `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-' bash
   swarm/ORCH/watch_cluster_local.sh`.
4. Codex lanes are launched detached (`setsid nohup ... & disown`); a PAUSED Codex lane is resumed with CODEX_THREAD.

## Policies in force (details in the rules)

- Lanes: no time limit, no checkpoints, effort xhigh for every agent (max only on the user's go after repeated walls);
  the referee at the end; an unfinished lane is resumed or followed up on the referee's word. Usage of every lane and
  referee goes into LANES.md.
- Cluster: free; lanes request freely and pause for the answers; submit their ASK lines at once (16-32 cores, up to
  380 GB, 48 h; master + DMTCP for long runs; a master `[1]` is a CLAIM until 0.11.0 agrees). Exclude node1305,
  node4802, node4803, node4100-c1, node5702-c1 (the drivers do). A decisive OUT row gets its cluster-result check
  promptly (round 10's lesson: the chart AN plane waited 1.5 days).
- IDEAS: ideas only, never results; carried entries bear on the goals and have a first test.
- The user values decisions taken and explained afterwards (memory: orchestrator-agency); still ask for big rule
  changes, money, destructive actions.

## State (11-24 17:26)

- Round 10 closed 24 Nov 17:24 (record refereed, STATUS.md, process check in `IDEAS.md` Sec. 4 and G1). Round 11
  opened: no lane running. Planned (`rounds/R11/LANES.md`): **M86** (M85's follow-up: the nine answers that decide
  t = 3 on g0 = 6, I66 fallback), **M87** (Route C for (i): is Z finite?), **M88** ((i) on planes by weighted F4 on
  the cluster; with I39's ET0). Launch on the user's go; M87 and M88 need prior-art checks first.
- RUNNING: the cluster-result check of the (ii-a) chart AN plane (Opus xhigh, cores 12-15, since 17:26): M61/IIA10W
  29972585 (65521, 0.11.0), M84/MPLANE 30256470/72 (master), M84/PCAPCK 30259526; addendum in swarm/M84/REVIEW.md;
  graph b9112a7a. The 0.11.0 run at 65519 (30237132, ~25 h of 48 h) gets its own addendum when it ends; then M61's
  end and its referee.
- Cluster jobs of round 10 still running: `rounds/R11/JOBS.md` NOTE rows (M61, M77/Q2PLANE -> bb4140b9, M85's for M86,
  X41's). Worktrees mhd_m83, mhd_m83b, mhd_m83c, mhd_m85a-e: remove (`git -C mhd worktree remove ../<name>`) with the
  out/M83, out/M85 scratch directories when their jobs are done.
- RUNNING since 17:31 (the user's go): one referee (Opus xhigh, cores 8-11) for the container theorem's second
  reading (30948700's grade), the identification (nr2, ni2) = (q/2, -r/2) as a fact of its own capping b439afee,
  13aaadad, 9ce2c912 (option B), and e6dbe69f's footing. Planned: M89 proves the identification (R11 I71 (a)).
- RUNNING since 17:36 (the user): a qslib assessment (Opus xhigh, cores 4-7; rounds/R11/qslib_check/PROPOSALS.md,
  INVENTORY.md): proposals only; present them to the user BEFORE executing anything.
- The user (24 Nov): WAIT with M86, M87, M88. The X41 ratio run (OOM at 32G) only if stage-11 work is taken up again.
- Next free IDs: M90, X42, S2.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Git-ignored by explicit paths (`.gitignore`): M31's exports
`runs/i3_L10.json` (sha256 d098f96d...), `runs/iia_L10.json` (589e1d85...; both regenerated by qexp, hashes recorded in
M41 NOTES, M52 REVIEW, M57 `rerun.sh`) and eliminations `runs/i3_L10_elimA.txt` (08072f6e...), `runs/i_h0_L9_elimA_nr2.txt`
(95f4754d...); `runs/cert_iib_*.slp` (written by `verify_iib.sh` from the committed `cert/*.xz.part*`). X41's regular_plane Q answer
(`rounds/R10/cluster_out/X41_sigma11_regular_plane/regular11_p0.ms.answer.gz`, 0.6 GB; the 1.2 GB original in the cluster
checkout; regenerable by the 3 h job of `JOBS.md`). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
