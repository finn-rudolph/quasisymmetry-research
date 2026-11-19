Last updated 2026-11-19 04:53 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R8).

## Fresh session: first steps

1. `git log --oneline -15`; read this file, `rounds/R8/LANES.md`, `rounds/R8/STATUS.md`, the tail of
   `rounds/R8/BULLETIN.md` and `rounds/R8/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S <time of the last JOBS.md row> -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes.
3. Start the watcher (`rules/CLUSTER.md`).

## State (19 Nov 03:46)

- Round 8. Ended and refereed: M39 (qslib), X37, M40, M42, M43 (exact slice at p0; Lemma 2 conditional; (b9) open),
  M44 (corner obstruction ACCEPTED, scope narrow; no follow-up), M45 (one-torus test: lemmas ACCEPTED, conclusion
  overstated; no follow-up), M46 ((b10) reduced to (O) at O*; Theorem 1 ACCEPTED), M41 (census). Running: M49 ((O) measurement, Fable, 8-11, 1.5 h), M47 ((AX_p) (ii-b) + chart B for all parameters, Opus, 0-3; cluster test T1 29621565), M48 ((AX0)(i) at stage
  10, Fable, 12-15, Gate A 3 h). Prior-art checks of M46-M48 done (corrections folded into the briefs).
- The user's instruction of 18 Nov (before sleeping): B2 when a slot frees (done as M45), or something more valuable
  from new results (M46-M48 chosen on that basis; tell the user).
- Fable usage limit hit 19 Nov ~05:00, resets 22 Nov 04:00 (America/New_York): Claude lanes on Opus max until then
  (M48 continued on Opus from its NOTES at 04:53).
- Planned for after the 22 Nov resets (Fable, and possibly more Astra usage; the user, 19 Nov): a structural lane on
  (AX)(i) at all parameters: a formulation in which the Q != 0 chart of the core is small (M51's identities and rank
  structure, panel idea Astra 4). Not before; do not brief it on Opus.
- When a lane ends: Opus xhigh referee -> `swarm/<ID>/REVIEW.md`, STATUS / KNOWLEDGE, LANES.md, tell the user.
- M41 ended and refereed (no follow-up lane). CEN3 (29605707-10) still in step 1. Its running Python holds the old,
  buggy root extraction (fixed in the repo 08e1c5c): if the stage-9 eliminant on h0 = 0 has an F_p-root, step 1 crashes
  before writing h0e9_*.json. Salvage pollers (srun --overlap, step .1 of each job) copy the msolve output to
  out/M41/cen3/salvage/<job>/ (logs poll_<job>.log there). If a job fails: parse the salvaged .ms.out with the fixed
  code, then resubmit steps 2-3 (command in the job's log line 1). A 10-min local poll (task) waits for h0e9_*.json.
- CEN3 ni2 65521 OOM at 65 GB (step 1); nr2 jobs likely the same: CEN3u (29628270-71, u-chart, 192G) runs in parallel.
- M49 OCERT chain 29628297-300 (cert may say MORE PRIMES NEEDED: then `ocert.py cert 18`, then verify); copy cert/verify
  stdout to rounds/R8/cluster_out/M49_OCERT/. M47 G4 29626527-29 (solve at 32009 after 65521 answers), I11s/I11c.
- X37 AX11R (29607521) preempted twice (restarts from scratch); left on mit_preemptable, revisit if preempted again.
- M48 C10SYM: chart B [1] at 65521; B at 65519 (29635418); AN 65521 (29629338) running; when AN is [1] submit AN at
  65519 (same command, `gen10.sh 65519`, target C10_65519_AN.ms). M48 refereed (eec8c7a). When AN 65521 and both charts at 65519 are [1]: apply the
  conditional STATUS text in swarm/M48/REVIEW.md ((AX0)(i) mod p for all parameters; Theorem A0 row appendix).
- M47 G4 answers: read step 2's generator stdout for "CHECK OK" first (G4G runs afterany); then the conditional
  STATUS lines in swarm/M47/REVIEW.md. G4G at 32009 still to submit after G4 step 2 at 32009.
- M52 IIA10: job B 29648036, job AN 29648037 (afterok); 65519 for [1] targets afterwards (README in swarm/M52/cluster/).
  M52 stopped waiting (19 Nov ~15:50): when IIA10 answers, a fresh Opus agent finishes M52 per its NOTES, then the referee.
- M55 L1CERT: degasc recon 29656206 (48G, old recon code, may OOM) -> verify 29656207 / verify2 29656208; rev recon
  29674648 (128G, recon_fast fixed 9cadf2e) -> verify 29674649 / verify2 29674650; gcd 29674651. When done: copy outputs to
  rounds/R8/cluster_out/M55_L1CERT/, a fresh Opus agent finishes M55 per its NOTES, then the referee.
- One lane slot free (19 Nov ~04:30): no candidate clearly more valuable yet; revisit after M49, M47's T1, AX11R.

## Running or queued cluster jobs (outcomes: `rounds/R1-R7/JOBS.md`, then `rounds/R8/JOBS.md`)

- (AX): M27 AXP2 and AXh0 65521 timed out (no answer). X37 AX11R (29607521, 24 h; if
  unit at 65521 submit 32009 via `bash swarm/X37/cluster/run.sh 32009`). M41 CEN3 (29605707-10, sentinel 29605711). CEN1, CEN2, CEN5
  done (no hits), CEN4 done (control seen at stage 9). M43 CORE10 done.
- (done) M31 LDvD2 (29623469) cancelled 19 Nov: M54 closed the line over Q. Was: verify of lift D and gcd with D_B; `GCD_IS_H0_POWER` closes (AX)(ii-b) on 16 h0 + g0 = 0 over
  Q (still a reduction certificate missing, referee M31).
- M37: TS9e (29443285), TS10e 65521 (29443282) running; TS10h, TS10e 32003, BS10 (29443283-84, 86) pending.
- M25: Z1h0 re (29532577) / im (29549125), 320G; about 40 older low-priority jobs (M22, M24, M25, M26, X32, X33).
- Round-8 lanes: requests arrive through `swarm/sw ask` (REQ rows in `rounds/R8/JOBS.md`, ASK on the bulletin).

## Pending tasks

- The user's instruction (18 Nov, before sleeping): launch M43 (lane A: generic validity of (AX)(i) at O*, Opus max)
  and M44 (B1: a (W)-only example, Fable max) after prior-art checks; when another lane slot frees, start B2 (Boozer QS
  as a circle action; long shot, Fable max) after a prior-art check, OR something more valuable if new results point
  to it. Keep the 4-lane cap.

0. When the last round-7 jobs have ended (M26 S0, M27 AXP2/AXh0 65521, M37 TS*), delete their drivers
   `swarm/ORCH/cluster/m37_ts_job.sh` (the other three deleted 19 Nov) and the list in `rules/CLUSTER.md`.

1. Cluster: read the watcher's last output (fired ~08:35, unread), sweep, log in `rounds/R8/JOBS.md`; (AX) 24 h limits
   ended ~11:15 (48 h replacements queued); then the jobs above.
2. Round-8 planning with the user (candidates in `rounds/R8/LANES.md`).
   Round-8 structural lanes: survey and plan discussed with the user 18 Nov (dossier + model panel pending the user's
   answer on how to call GPT-6.2 Astra and Gemini 4 Argon).
3. Untracked lane outputs (`swarm/M31/runs/cert_iib_A.slp` 7.6 MB, `i3_L10.json` 12 MB, `swarm/M37/runs/*.ms` 3.5 MB
   and others) are over the 2 MB limit or uncommitted on purpose: leave them.
