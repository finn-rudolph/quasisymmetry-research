Last updated 2026-11-19 22:00 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R8).
Lanes, their state and the promising directions: `rounds/R8/LANES.md`. Results: `rounds/R8/STATUS.md`.

## Fresh session: first steps

1. `git log --oneline -20`; read this file, `rounds/R8/LANES.md` (incl. "Promising directions"), `rounds/R8/STATUS.md`,
   the tail of `rounds/R8/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S 2026-11-19T21:00 -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes in JOBS.md.
3. Start the watcher: `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-|
   M47-G4solve| M37-' bash swarm/ORCH/watch_cluster_local.sh` (background; restart after every notification).

## State (19 Nov 22:00)

- No lane is running. Stopped and waiting for the cluster: M52 (IIA10). All other R8 lanes (M39-M60, X37) have ended
  and are refereed; M58 was not launched (the user declined).
- The user's plan (19 Nov 22:00): next session, look at the cluster results and wrap up round 8.
- Models: Fable usage limit until 22 Nov 04:00 (America/New_York); Claude lanes on Opus max until then. Referees and
  prior-art checks: Opus xhigh. The user may get more Astra usage around 22 Nov. The structural lane on (AX)(i)
  (target now: decide planes, K63/K70) is for Fable or Astra after the reset (LANES.md, Promising directions 1).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go (Claude Code's permission classifier
  blocks `scancel` otherwise, 19 Nov).
- Practice this round (the user was told): for a short follow-up that a fresh referee review has just scoped (M49,
  M50, M54, M55), that review stands in for the prior-art check.

## Cluster jobs still running and what to do when they answer (outcomes in `rounds/R8/JOBS.md`)

All on mit_preemptable (preemption restarts from scratch; the user chose to leave them there).
- M52 IIA10 ((ii-a) first target, stage 10): job B at 65521 done (plane chart B `[1]`, line h0 = 1 chart AN `[1]`).
  Running: plane chart AN at 65521 (29648037, restarted after preemption) and job B at 65519 (29682733). Next: chart AN
  at 65519 if AN is `[1]` at 65521 (same command with 65519; `swarm/M52/cluster/README.md`). Both charts `[1]` at two
  primes = (ii-a) first target mod p for all (h0, g0) with h0 g0 (8h0 + g0) != 0: copy outputs to
  `rounds/R8/cluster_out/M52_IIA10/`, a fresh Opus max agent finishes M52 per its `NOTES.md`, then the referee, then
  STATUS row (AX)(ii-a). Exactness over Q would follow by M57's method (LANES.md, directions 2).
- X37 AX11R 29607521 ((ii-a) chart r2 != 0, stage 11, 65521). If unit: `bash swarm/X37/cluster/run.sh 32009` on the
  cluster; addendum to `swarm/X37/REVIEW.md`.
- M48 C10SYM chart AN 29629338 ((AX0)(i), 65521). If `[1]`: submit AN at 65519 (`gen10.sh 65519`, target
  C10_65519_AN.ms) and apply the conditional STATUS text of `swarm/M48/REVIEW.md` (addendum there).
- Copy every answer's small logs into `rounds/R8/cluster_out/<lane>_<request>/` (they are tracked; K69), strip cluster
  paths and user names with `sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g'`.

## Wrap-up of round 8 (pending, with the user)

1. Sweep and log the cluster answers above; finish M52 if IIA10 answered.
2. Consolidated, refereed statement of what round 8 proved (hypotheses, evidence levels, gaps): a separate document,
   not `reports/guide.tex` (the user's). Main items: Theorem 1 ((AX) parts: (ii-b) and the second target of (ii-a)
   exact; (i) generic validity exact, all parameters open; first target of (ii-a) pending), Theorem A0 ((AX0)(ii)
   exact; (AX0)(i) mod p), Theorem A0^(2) ((AX0_2) exact), (AX_p) mod p, the tools (K65, K67, K70).
3. Close the round per `rules/ORCH.md` ("A round's life") when the user decides; carry the open items into R9's
   `LANES.md`.
4. Large outputs over 2 MB (M31, M37 runs; certificates in `swarm/M5x/work/`; M55's link-1 certificates on the
   cluster in `~/orcd/scratch/orch/out/M55/L1CERT`) stay out of git on purpose.
