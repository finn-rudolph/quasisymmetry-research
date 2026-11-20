Last updated 2026-11-20 08:31 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R8).
Lanes, their state and the promising directions: `rounds/R8/LANES.md`. Results: `rounds/R8/STATUS.md`.

## Fresh session: first steps

1. `git log --oneline -20`; read this file, `rounds/R8/LANES.md` (incl. "Promising directions"), `rounds/R8/STATUS.md`,
   the tail of `rounds/R8/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S 2026-11-20T08:00 -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes in JOBS.md.
3. Start the watcher: `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-|
   M47-G4solve| M37-' bash swarm/ORCH/watch_cluster_local.sh` (background; restart after every notification; since
   20 Nov it also fires when the last job leaves the queue).

## State (20 Nov 08:31)

- No lane is running. M52 (IIA10) stopped, waiting for the cluster. All other R8 lanes ended and are refereed.
- The user's plan: wrap up round 8 (below). Running: the drafter of `rounds/R8/RESULTS.md` (Opus xhigh, started
  08:31; the user chose "start now"). When it returns: read its reply (disagreements STATUS vs REVIEWs, untraced
  statements, points to check), then launch a fresh Opus xhigh referee on RESULTS.md that writes
  `rounds/R8/RESULTS_REVIEW.md`; apply its corrections; commit; tell the user.
- Models: Fable usage limit until 22 Nov 04:00 (America/New_York); Claude lanes on Opus max until then. Referees and
  prior-art checks: Opus xhigh. The structural lane on (AX)(i) (decide planes, K63/K70) is for Fable or Astra after
  the reset (LANES.md, Promising directions 1).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go.

## Cluster jobs running and what to do when they answer (outcomes in `rounds/R8/JOBS.md`)

All on mit_preemptable (a preemption restarts from scratch). msolve's log stays empty while it runs (buffered).
- M52 IIA10 plane chart AN: 65521 (29648037, msolve cap about 19:00 on 20 Nov) and 65519 (29771257, submitted 08:30
  in parallel on the user's go). Chart B is `[1]` on the plane at both primes, chart AN `[1]` on h0 = 1 at both. Both
  plane AN `[1]` = (ii-a) first target mod p for all (h0, g0) with h0 g0 (8h0 + g0) != 0: copy outputs to
  `rounds/R8/cluster_out/M52_IIA10/`, a fresh Opus max agent finishes M52 per its `NOTES.md`, then the referee, then
  STATUS row (AX)(ii-a) and an addendum to RESULTS.md. Exactness over Q would follow by M57's method (LANES.md,
  directions 2). If AN gives no answer at 65521: tell the user (the 65519 job is then likely wasted; cancelling needs
  the user's go).
- M48 C10SYM chart AN 29629338 ((AX0)(i), 65521; msolve cap about 13:30 on 20 Nov). If `[1]`: submit AN at 65519
  (`gen10.sh 65519`, target C10_65519_AN.ms) and apply the conditional STATUS text of `swarm/M48/REVIEW.md`
  (addendum there).
- Copy every answer's small logs into `rounds/R8/cluster_out/<lane>_<request>/` (tracked; K69), strip cluster paths and
  user names with `sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g'`.

## Wrap-up of round 8 (with the user)

1. Cluster answers: X37 AX11R no answer (logged 20 Nov; X37 REVIEW addendum); M52, M48 pending (above).
2. `rounds/R8/RESULTS.md`: drafter running, then referee (above). Main items: Theorem 1 ((AX) parts), Theorem A0,
   A0^(2), (AX_p), side results, tools (K65, K67, K70), dead ends, open items.
3. Close the round per `rules/ORCH.md` ("A round's life") when the user decides; carry the open items into R9's
   `LANES.md`.
4. Large outputs over 2 MB (M31, M37 runs; certificates in `swarm/M5x/work/`; M55's link-1 certificates on the
   cluster in `~/orcd/scratch/orch/out/M55/L1CERT`) stay out of git on purpose.
