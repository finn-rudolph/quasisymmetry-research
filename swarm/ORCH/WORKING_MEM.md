Last updated 2026-11-22 09:11 by the orchestrator (Claude Opus 5.5)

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

## State (11-22 09:11 EST)

- Closing round 9 (the user, 22 Nov 09:05). Step 1: drafter of `rounds/R9/RESULTS.md` running; then a fresh referee
  (`RESULTS_REVIEW.md`, grades of the round's facts; after the graph cleanup). Step 2: three cleanup agents running
  (knowledge base; graph + rules + INDEX + templates; R9 IDEAS + carry-over into `rounds/R10/IDEAS.md`); disjoint files.
  Then: STATUS render, closing notes (LANES, JOBS, BULLETIN), open R10 (LANES with M61 carried over, JOBS NOTE rows for
  29972585/29972586, BULLETIN, CURRENT = R10, restart the watcher), process check to the user (data so far: memory
  wall 1 of 9 (M61, 6 GB local cap); slot use about 39 % (21 Nov 09:04 - 22 Nov 02:13; gaps 10:30-14:08, 15:35-20:12
  waiting for lane choices, usage limit 11:30-13:10); briefs repeating earlier work 0 of 9; cluster results in the
  graph without a referee 0; strongest models on non-structural lanes: X38 partly; grade drifts: from the referee).
- Paused: M61 until M61/IIA10W answers (29972585 at 65521, latest about 14:00 EST 22 Nov; 29972586 at 65519, latest
  about 23:30 EST); then resume M61 (SendMessage or a fresh lane from `swarm/M61/NOTES.md`), then its referee. One
  watcher runs (`WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-'`).
- Waiting for the user (after the close): round 10's lanes (candidates: lane 3 singular fibres at s0 = 0, I27; lane 2
  the fifth functional, I26/U11; the IDEAS agent's shortlist).
- Next free IDs: M68, X41 (`swarm/ORCH/codex_lane.sh` accepts X1..X40: extend its list before X41).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
