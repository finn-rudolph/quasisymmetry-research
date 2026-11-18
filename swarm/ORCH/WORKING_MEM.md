Last updated 2026-11-18 11:24 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R8).

## Fresh session: first steps

1. `git log --oneline -15`; read this file, `rounds/R8/LANES.md`, `rounds/R8/STATUS.md`, the tail of
   `rounds/R8/BULLETIN.md` and `rounds/R8/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S <time of the last JOBS.md row> -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes.
3. Start the watcher (`rules/CLUSTER.md`).

## State (18 Nov 10:16)

- Round 8 not started; no lane running. Repository restructured today (rules/, rounds/, INDEX.md, KNOWLEDGE.md with
  38 entries); M35 refereed (`swarm/M35/REVIEW.md`).
- The user asked to ignore M35 and the cluster watcher until the restructuring is finished: the watcher fired at
  ~08:35 and was NOT read or restarted; read its last output (task output file) and sweep when resuming cluster work.

## Running or queued cluster jobs (submitted in round 7; rows in `rounds/R1-R7/JOBS.md`)

- (AX), top priority, all 32 cores / 380G / -m 2000: M25 AX 65521 (29399646, 24 h limit ends ~11:15 today; 48 h
  replacement 29532598 starts if it fails); M27 AXP1 32009 (29399641 -> 29532599), AXm2h 32009 / 65521 (29399644 /
  29399637 -> 29532600 / 29532601), AXP2 32009 (29399645 -> 29532602, target nr2 only), AXP2 65521 (29430034, on nr2),
  AXP2h 65521 (29415900, on s1v), AXh0 65521 (29399636). Pending with 48 h limits: M25 AX 32009 (29460128), M27 AXP1
  65521 (29399632), AXh0 32009 (29399643), AXP2h 32009 (29415901).
- M31 LD orders C/D/E (29530689-91): `GCD_IS_H0_POWER` would close (AX)(ii-b) on 16 h0 + g0 = 0 (then still a
  straight-line certificate of the reduction, referee M31).
- M35 S1 stage-11 slices (29533621-33) and AXPiia2 (29430055): log, then append to `swarm/M35/REVIEW.md`.
- M37 TS9e (29443285 running), TS10e/TS10h/BS10 (29443282-84, 86 pending): (AXG_10) on slices meeting Y'.
- M38 MS10u/MS10w (29456729-30), CALb (29462094): analysis as in `swarm/M38/cluster/README.md`; append to the cluster
  addendum of M38 in `swarm/ORCH/referee_round3.md`.
- M34 AX0P2 65521 stage 9 (29430035): superseded by the stage-10 result; cancel it.
- M25 Z1h0 re (resubmitted 29532577, 320G) / im (29300402), G1g0 (29300413) and about 40 older low-priority jobs
  (M22, M24, M25, M26, X32, X33).

## Pending tasks

1. Cluster: read the watcher's last output (fired ~08:35, unread), sweep, log in `rounds/R8/JOBS.md`; (AX) 24 h limits
   ended ~11:15 (48 h replacements queued); then the jobs above.
2. Round-8 planning with the user (candidates in `rounds/R8/LANES.md`); the user's decision on (W) (`KNOWLEDGE.md` K12).
3. Untracked lane outputs (`swarm/M31/runs/cert_iib_A.slp` 7.6 MB, `i3_L10.json` 12 MB, `swarm/M37/runs/*.ms` 3.5 MB
   and others) are over the 2 MB limit or uncommitted on purpose: leave them.
