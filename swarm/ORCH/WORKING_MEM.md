Last updated 2026-11-21 11:30 by the orchestrator (Claude Opus 5.5)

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

## State (21 Nov 11:04)

- Lanes (`rounds/R9/LANES.md`): M61 ((ii-a) chart AN by weighted F4, I12; Opus max, cores 0-3) running. M62 and M63
  ended and refereed (committed). X38 ((AX)(i), plane h0 = 3 by stage-11 certificates; Astra ultra, cores 8-11) idle
  since 10:16, waiting for its cluster campaign; to resume it use `codex exec resume <thread>` with a custom message
  (as at 09:46, `swarm/.state/X38.resume_msg.txt`; the launcher exits when result.md exists). Then referee X38.
- Two lane slots free. Candidates told to the user (21 Nov), not yet chosen: (ii-a) first target from the five
  constant functionals (I17); the obstruction count at non-symmetric axis jets (I16; (AXG_10), Theorem G); I14 (exact
  identity for the (AX0) pipelines, Opus, short). The user asked whether the X38 plane decides (i): no (one plane,
  stage 11, mod p; no route to all parameters); recommended letting the running steps finish, no all-parameter
  campaign on this route.
- Cluster: X38/plane_closure (`swarm/X38/cluster/README.md`, five gated steps). Steps 1-3 done: all six reduces
  GLOBAL_POLYNOMIAL_IDENTITY_PASS (11:26; short row in `rounds/R9/JOBS.md`). NEXT: read the recovered total degrees
  in `out/X38/log/red_*.out` (gate: resultant bound B <= 2.6e6, eliminated degrees <= 1150), draft the full OUT rows
  with `cluster_out.py`, then step 4 (`plane_campaign.sh resultant P PAIR`, PAIR 0, 1, both primes: 4 jobs, 1 core,
  4G, 3 h, `X38_SCHEDULER=1` via shell_job.sbatch X38), then step 5 (merge, 2 jobs). No job running; watcher stopped.
- The session hit its usage limit at 11:30 while the user's choice of the two free lane slots was pending (I17 and
  I16 recommended; I14, I18 also offered). M61 (subagent) may have been cut off: check `swarm/M61/NOTES.md` and the
  bulletin; resume it as a fresh Claude lane from NOTES.md if it did not hand back.
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
