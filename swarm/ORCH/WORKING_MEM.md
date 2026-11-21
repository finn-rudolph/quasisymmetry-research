Last updated 2026-11-20 23:08 by the orchestrator (Claude Opus 5.5)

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
3. The watcher is not running (no job). Start it with the first submission: `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_|
   M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-| M47-G4solve| M37-' bash swarm/ORCH/watch_cluster_local.sh`
   (background; restart after every notification).

## State (20 Nov 23:08)

- No lane running, no cluster job running, no request pending. Governance and round-8 cluster work are finished.
- Next, with the user: plan round 9's lanes from `rounds/R9/LANES.md` (B: candidate lanes; A: small remaining items)
  and `rounds/R9/IDEAS.md` (I1-I6, I11-I13; ledger U1-U5). The orchestrator's proposal so far (not yet decided):
  Fable or Astra for the structural lanes (B1, (AX)(i) at all parameters; the explanation lanes of
  `rounds/R10/IDEAS.md`) after the Fable usage reset (22 Nov 04:00 New York time); Opus meanwhile for concrete
  follow-through: the exact identity of CORE10 with M50's core (B5), the cheap first tests of I1 / I2, a reformulation
  of chart AN (I11, I12). Briefs: question agreed with the user, then one fresh agent writes PRIOR_ART.md and
  MISSION.md together (`rules/ORCH.md`, "A lane's life"). Next free IDs M61, X38.
- Small optional cluster jobs: CEN3's eliminant completeness at 229 and 251 (`swarm/M52/REVIEW.md`, Open ends 2);
  CEN3 at 65519 (one common second prime). M47 G4/G4G still have job-log readings only (R9 LANES A3).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
