Last updated 2026-11-22 08:02 by the orchestrator (Claude Opus 5.5)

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

## State (22 Nov 08:02 EST)

- No lane running. Refereed and committed overnight: M65 (scope D_ell; (R) refuted over R), M66 (general re-centring
  identity; 14 functionals with complex pivots; Y' 6-jets do not extend at stage 10; Theorem G needs (AXG'_10), not
  (AX)(i)). Lane 1 (delegated): the I24 census (M67 prior-art step, no lane): the quadruple of the four
  constant-coefficient functionals has no common zero at p = 29-47.
- Referee decisions taken: G* with odd weight stays a note on d9e8e3c6 / 2a32ce71 (not new in substance); stale lines
  in M66's result.md / NOTES.md stay noted in its REVIEW (lane files are the lane's record).
- Paused: M61 until M61/IIA10W answers (29972585 at 65521, latest about 14:00 EST 22 Nov; 29972586 at 65519, latest
  about 23:30 EST); then resume M61 (SendMessage or a fresh lane from `swarm/M61/NOTES.md`), then its referee. The
  watcher may have died with the login: check `squeue` and restart it (`WATCH_IGNORE=' K1-| M41_(iia|i|iib)_|
  M41-cen3| M41-CEN3| X38-'`).
- Waiting for the user: lane 3 (singular fibres at s0 = 0, I27; after M61's answer), lane 2 (the fifth functional,
  I26/U11), new ideas from the overnight reviews (I28-I33, U14-U17), and closing round 9 (RESULTS.md "what we
  understand now").
- Next free IDs: M68, X41 (`swarm/ORCH/codex_lane.sh` accepts X1..X40: extend its list before X41).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
