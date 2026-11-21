Last updated 2026-11-21 08:58 by the orchestrator (Claude Opus 5.5)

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

## State (21 Nov 08:40)

- Round 9's lanes agreed with the user (21 Nov): M61 ((ii-a) chart AN on the plane by reformulation, I11 / I12 / I13;
  Opus max, cores 0-3), M62 (exact identity CORE10 = M50's core, R9 LANES B5; Opus max, cores 4-7), B1 ((AX)(i) at all
  parameters, formulation lane) on Astra ultra (the user: Astra is better at reformulation; little Astra usage left:
  handover after about 1.5 h, successor model chosen then), U1 / I7 (explanation lane) on Fable max. Brief agents (Opus
  xhigh) running since about 08:15, B1's in `swarm/M63/` (cores 8-11), U1's in `swarm/X38/` (cores 12-15); both told of the
  model swap. AFTER they finish, swap the IDs: `swarm/M63` -> `swarm/X38` (B1, Codex), `swarm/X38` -> `swarm/M63` (U1,
  Claude), replace M63 <-> X38 in their texts (and "(Codex)" / "(Claude)" in the start lines), swap the two core files
  (X38 = 8-11, M63 = 12-15). Then read each PRIOR_ART.md + MISSION.md critically, show the user, launch on the user's
  go (LANES rows, commit; Claude lanes: Agent tool; X38: `CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra
  swarm/ORCH/codex_lane.sh X38 8-11`).
- Cluster: M41/CEN3c (completeness at 229, 251, control 223) and M41/CEN3q (65519, three steps) submitted 08:24
  (`rounds/R9/JOBS.md`); 251 PASSED (degree 1316, roots = CEN4's hits); 229, 223, 65519 running; watcher running
  (`WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3'`). When all end: OUT rows via `cluster_out.py` (copy
  each result JSON into `rounds/R9/cluster_out/M41_CEN3c/` or `M41_CEN3q/` as `.json.txt`), then one batched
  cluster-result check (CEN3c + CEN3q, and M47 G4 / G4G from the logs in `rounds/R8/cluster_out/`; R9 LANES A1, A3,
  A4), after the brief agents finish (memory).
- Briefs in: U1 (`swarm/X38/`, to become M63 on Fable; accepted by the orchestrator), M62 (accepted; Part B added by
  the brief writer, time-boxed). Waiting: M61, B1 (`swarm/M63/`, for Astra).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
