Last updated 2026-11-21 11:04 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`. Current round:
`rounds/CURRENT` (R9). Lanes and open items: `rounds/R9/LANES.md`; ideas and the ledger of unexplained regularities:
`rounds/R9/IDEAS.md` (later: `rounds/R10/IDEAS.md`); results: the knowledge graph (`swarm/sw facts render --index`,
full `render`); lessons: `knowledge/INDEX.md`; round 8's record: `rounds/R8/RESULTS.md`.

## Fresh session: first steps

1. `git log --oneline -20`; read this file, `rounds/R9/LANES.md`, `rounds/R9/IDEAS.md`, `swarm/sw facts render`
   (full), the tail of `rounds/R9/JOBS.md`, `IDEAS.md` Sec. 2 "Decisions" (the process as decided with the user).
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. The login drops often; if denied, ask the user
   for `! ssh engaging true`. Outcomes of finished jobs: `swarm/ORCH/cluster_out.py <lane>/<request> <ids> -o <dir>`
   (drafts the OUT row; then `--meaning "..." --append`).
3. The watcher: restart it after every notification (if jobs run): `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_|
   M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-| M47-G4solve| M37-' bash swarm/ORCH/watch_cluster_local.sh`
   (background; restart after every notification).

## State (21 Nov 09:06)

- M62 (CORE10 = M50's core) ended 09:38, stop criterion met; its referee (Opus xhigh, cores 4-7) running since
  09:39; then review the diff (`git diff knowledge/ rounds/R9/IDEAS.md`), commit, tell the user.
- M63 and M62 ended and refereed (committed). M61 running. Two lane slots free: candidates told to the user (ii-a)
  from the five functionals; the non-symmetric sector (cokernel 14 predicted; (AXG_10)); I14 (exact identity for (AX0)).
X38 ((AX)(i), plane h0 = 3 by stage-11 certificates;
  Astra ultra, cores 8-11) idle since 10:16 after its resumed turn (custom resume message in
  `swarm/.state/X38.resume_msg.txt`; the launcher exits when result.md exists, so resume with `codex exec resume
  <thread>` as done at 09:46). Its request X38/plane_closure runs in five gated steps (`swarm/X38/cluster/README.md`):
  1 bootstrap (submitted), 2 recovery arrays (6 sections x ~178 tasks, waves of <= 64 per prime), 3 reduce, 4 four
  resultants, 5 merge/fibres. Read each gate before the next step; then referee X38 with the answers.
- M61 ((ii-a) chart AN by weighted F4, I12; Opus max, cores 0-3) launched 21 Nov 09:26 (fourth lane).
- U1 and B1 were briefed under swapped IDs; the directories and IDs were swapped after the checks (the user swapped
  the models).
- Cluster: X38/plane_closure step 1 passed all gates (both primes); steps 2-3 running since 10:34: 6 recovery arrays
  (36 tasks each, `swarm/ORCH/cluster/index_wave.sh`), 6 reduces chained afterany, sentinel 29954604
  (X38-recovery-done); watcher watches only the sentinel (`WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3|
  X38-blk-| X38-red-'`). On the sentinel: read the six reduce logs (GLOBAL_POLYNOMIAL_IDENTITY_PASS, D.npz, recovered
  total degrees: B <= 2.6e6, eliminated degrees <= 1150); failed array tasks: resubmit those indices (the sampler
  skips completed lines). Then step 4 (four resultants, 1 core, 4G, 3h; both primes together), step 5 (merge).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
