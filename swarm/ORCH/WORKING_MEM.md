Last updated 2026-11-19 16:50 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R8). Lanes, their state
and the promising directions: `rounds/R8/LANES.md`. Results: `rounds/R8/STATUS.md`.

## Fresh session: first steps

1. `git log --oneline -15`; read this file, `rounds/R8/LANES.md` (incl. "Promising directions"), `rounds/R8/STATUS.md`,
   the tail of `rounds/R8/BULLETIN.md` and `rounds/R8/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S <time of the last JOBS.md row> -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes.
3. Start the watcher: `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-L1-pp|
   M47-G4solve' bash swarm/ORCH/watch_cluster_local.sh` (background; restart after every notification).

## State (19 Nov 17:00)

- Models: the Fable usage limit was hit 19 Nov ~05:00 and resets 22 Nov 04:00 (America/New_York); Claude lanes run on
  Opus max until then (referees and prior-art checks: Opus xhigh as always). The user may get more Astra (GPT-6.2)
  usage, also around 22 Nov; the structural lane on (AX)(i) waits for that (see LANES.md, Promising directions); do not
  brief it on Opus.
- Lanes running: M59 ((AX0_2)(i) exact over Q, Opus, cores 8-11); M60 ((AX)(i) all parameters: stage 11 + structure, Opus max, cores 0-3, no time limit; the user asked for an Opus try before 22 Nov). Stopped and waiting for the cluster: M52 (IIA10),
  M55 (L1CERT). When their jobs answer: copy outputs to `rounds/R8/cluster_out/<lane>_<request>/`, then a fresh Opus agent
  finishes the lane per its `NOTES.md`, then the Opus xhigh referee. All other R8 lanes have ended and are refereed
  (M39-M57; M58 not launched: the user declined after its prior-art check).
- Practice used this round (the user was told; not objected to): for a short follow-up that a fresh referee review has
  just scoped (M49, M50, M54, M55), that review stands in for the prior-art check.
- When a lane ends: Opus xhigh referee -> `swarm/<ID>/REVIEW.md`; apply its STATUS / KNOWLEDGE text; LANES.md; tell the
  user briefly.
- /tmp is a 7.7 GB tmpfs shared by all agents: delete large scratch of ended lanes (done 19 Nov 15:50).

## Cluster jobs and what to do when they answer (outcomes in `rounds/R8/JOBS.md`)

- M55 L1CERT ((AX0)(ii) link 1): degasc recon 29656206 (48G, 4 h, old recon code) -> verify 29656207 / verify2
  29656208; rev recon 29682330 (500G, 10 h, under /usr/bin/time -v) -> verify 29682331 / verify2 29682333; gcd 29682334
  (afterok both recons). The rev recon died three times (48G, 128G, 128G with the L-cap fix 9cadf2e) inside the
  rational-reconstruction loop of `swarm/M55/recon_fast.py`, after "integers assembled"; degasc sits in the same loop.
  If the 500G run or the degasc recon fails again: have the agent that finishes M55 diagnose that loop (memory per
  entry, the common-denominator Y recomputation) on M53's link first, then resubmit. Outputs on the cluster in
  out/M55/L1CERT; certificates stay there, hashes into `swarm/M55/theorem.md`.
- M52 IIA10 ((ii-a) first target, stage 10): job B at 65521 done (plane chart B [1], line h0 = 1 chart AN [1]); plane
  chart AN 29648037 (65521) running; job B at 65519 29682733 running. Then chart AN at 65519 for a [1] at 65521
  (same command with 65519; README `swarm/M52/cluster/`). Both charts [1] at two primes = (ii-a) first target mod p for
  all (h0, g0) with h0 g0 (8h0 + g0) != 0 (guard loci decided elsewhere): update STATUS row (AX)(ii-a) "Missing".
- X37 AX11R 29607521 ((ii-a) chart r2 != 0, stage 11, 65521): preempted twice; left on mit_preemptable (the user, 19 Nov).
  If unit: `bash swarm/X37/cluster/run.sh 32009` on the cluster.
- M48 C10SYM chart AN 29629338 ((AX0)(i), 65521): restarted after preemption (2 h 40 at 17:00). If [1]: submit AN at
  65519 (`gen10.sh 65519`, target C10_65519_AN.ms) and apply the conditional STATUS text of `swarm/M48/REVIEW.md`. Its
  cost is also the calibration for the Q != 0 wall of (AX)(i) (K63).
- Round 7 leftovers: M37 BS10, TS10e 32003, TS10h (driver `swarm/ORCH/cluster/m37_ts_job.sh`; delete it and its mention
  in `rules/CLUSTER.md` when they end). No other round-7 jobs.

## Pending tasks

1. Watch the jobs above; log every outcome in JOBS.md; post answers for stopped lanes on the bulletin.
2. M59 ends -> referee; then STATUS rows (AX0_2), Theorem A0.
3. After 22 Nov: propose the structural lane(s) to the user (LANES.md, Promising directions).
4. Round-end: a consolidated statement of what is proved (with hypotheses and evidence levels) is worth a lane once the
   pending answers are in (the user's guide.tex stays the user's; this would be a separate document).
5. Untracked lane outputs over the 2 MB limit (M31, M37 runs, certificates in swarm/M5x/work/) stay out of git on purpose.
