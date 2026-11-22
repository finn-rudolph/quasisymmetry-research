Last updated 2026-11-22 00:54 by the orchestrator (Claude Opus 5.5)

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

## State (22 Nov 00:54 EST)

- The user is asleep (since about 00:50); the orchestrator decides lane 1 itself (delegated); lane 3 waits for M61's
  answer and the user; lane 2 held. Report a short summary when the user is back.
- Running: M66 (I16, the obstruction at general axis-type jets; Fable max, cores 8-11; launched 00:46). M65's referee
  (Opus xhigh, cores 12-15, since 00:55): then review its diff and commit; its REVIEW.md ends with an answer on whether
  the quadruple question (I24: do the four constant-coefficient stage-10 functionals vanish together on the cover
  with s != 0?) is still open and its cheapest test.
- Lane 1 (delegated): if the quadruple question is open and informative, brief it (fresh Opus xhigh brief agent; its
  first test is the quadruple check, minutes; model Fable; cores 12-15 after the referee) and launch without waiting
  for the user; if moot, record why in `rounds/R9/IDEAS.md` (I24) via the referee or a short note.
- Paused: M61 ((ii-a) chart AN by weighted F4) until M61/IIA10W answers (29972585 at 65521 since 14:40 on 21 Nov,
  latest about 14:00 EST 22 Nov; 29972586 at 65519 restarted about 23:50, latest about 23:30 EST 22 Nov); then resume
  M61 by SendMessage or as a fresh lane from `swarm/M61/NOTES.md`. Watcher running (`WATCH_IGNORE=' K1-|
  M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-'`); the login drops often: then ask the user for `! ssh engaging true`.
- Done and committed since 21 Nov morning: M62, M63, X38 (plane h0 = 3 at stage 11 CLAIM), X39, M64, X40 (Theorem 1
  at any finite stage: c288533e) refereed; CEN3 / G4 cluster checks. Proposed and still open with the user: lane 2
  (the fifth functional, I26/U11), lane 3 (singular fibres at s0 = 0, I27), alternates I23, U13; closing round 9.
- Next free IDs: M67, X41 (`swarm/ORCH/codex_lane.sh` accepts X1..X40: extend its list before X41).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
