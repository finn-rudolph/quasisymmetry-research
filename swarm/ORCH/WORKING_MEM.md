Last updated 2026-11-18 16:18 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R8).

## Fresh session: first steps

1. `git log --oneline -15`; read this file, `rounds/R8/LANES.md`, `rounds/R8/STATUS.md`, the tail of
   `rounds/R8/BULLETIN.md` and `rounds/R8/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S <time of the last JOBS.md row> -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes.
3. Start the watcher (`rules/CLUSTER.md`).

## State (18 Nov 10:16)

- Round 8 started 18 Nov 14:31: M39 (qslib) ended ~16:15; referee running (-> `swarm/M39/REVIEW.md`); then the
  follow-ups of `swarm/M39/result.md` Sec. 6 (move to `qslib/`, drivers' PYTHONPATH, remove `src/`, rules pointers). Repository restructured today (rules/, rounds/, INDEX.md, KNOWLEDGE.md with
  38 entries); M35 refereed (`swarm/M35/REVIEW.md`).
- The user asked to ignore M35 and the cluster watcher until the restructuring is finished: the watcher fired at
  ~08:35 and was NOT read or restarted; read its last output (task output file) and sweep when resuming cluster work.

## Running or queued cluster jobs (outcomes so far: `rounds/R1-R7/JOBS.md`, then `rounds/R8/JOBS.md`)

- (AX), top priority, 32 cores / 380G / -m 2000 / 48 h unless said: M25 AX 65521 (29399646, 24 h ends now; 48 h
  replacement 29532598 starts on failure); M27 AXP1 32009 (replacement 29532599 pending), AXP1 65521 (29399632
  running), AXm2h 32009 / 65521 (29549114-15, resubmitted), AXP2 32009 nr2 (29549116, resubmitted), AXP2 65521
  (29430034, 24 h, on nr2), AXP2h 65521 / 32009 (29570940-41, nr2 only, 48 h), AXh0 65521 (29399636, 24 h) /
  32009 (29399643). Drivers' internal timeouts make a "COMPLETED" job without answer: afternotok does not fire then.
- M31 LD orders C/D/E (29530689-91): `GCD_IS_H0_POWER` would close (AX)(ii-b) on 16 h0 + g0 = 0.
- M35: AXPiia3 (29533625, 29533631), AXPiia2b (29533633); append outcomes to `swarm/M35/REVIEW.md`.
- M37: TS9e (29443285), TS10e 65521 (29443282) running; TS10h, TS10e 32003, BS10 (29443283-84, 86) pending.
- M38: all searches and the calibration analysed (18 Nov 13:45); nothing left on the cluster. Archive: the M38 cluster addendum in
  `swarm/ORCH/referee_round3.md`.
- M25: Z1h0 re (29532577) / im (29549125), 320G; G1g0 (29300413); about 40 older low-priority jobs (M22, M24, M25,
  M26, X32, X33).

## Pending tasks

1. Cluster: read the watcher's last output (fired ~08:35, unread), sweep, log in `rounds/R8/JOBS.md`; (AX) 24 h limits
   ended ~11:15 (48 h replacements queued); then the jobs above.
2. Round-8 planning with the user (candidates in `rounds/R8/LANES.md`).
   M39 (qslib) brief revised after its prior-art check (`swarm/M39/PRIOR_ART.md`: launch with changes); waiting
   for the user's go. Follow-ups when qslib moves to the top level: repository root on PYTHONPATH in
   `shell_job.sbatch` / `gen_then_solve.sbatch` (sbatch copies the script at submission, so editing is safe), `src` out
   of PYTHONPATH there and in `swarm/sw`.
3. Untracked lane outputs (`swarm/M31/runs/cert_iib_A.slp` 7.6 MB, `i3_L10.json` 12 MB, `swarm/M37/runs/*.ms` 3.5 MB
   and others) are over the 2 MB limit or uncommitted on purpose: leave them.
