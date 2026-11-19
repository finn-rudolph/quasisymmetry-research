Last updated 2026-11-19 00:34 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R8).

## Fresh session: first steps

1. `git log --oneline -15`; read this file, `rounds/R8/LANES.md`, `rounds/R8/STATUS.md`, the tail of
   `rounds/R8/BULLETIN.md` and `rounds/R8/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S <time of the last JOBS.md row> -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes.
3. Start the watcher (`rules/CLUSTER.md`).

## State (19 Nov 00:34)

- Round 8. Ended and refereed: M39 (qslib), M42 (generic validity of (AX)(i): reduction lemma, blocked at O*), X37
  ((ii-a) chart r2 = 0 at stage 10 mod two primes; exact on h0 = 0), M40 (re-centring mechanism, Theorems 2-3 ACCEPTED;
  (R) fails at exceptional parameters). Running (the cap): M41 (census, Opus, 4-7), M43 (generic validity of (i)
  continued, Opus, 8-11), M44 ((W)-only example, narrowed to L2's branch, Fable, 12-15), M45 (one-torus test G7 with a
  one-hour gate, Fable, 0-3). The user's instruction of 18 Nov: B2 when a slot frees (done, re-targeted as M45), or
  something more valuable from new results.
- When a lane ends: Opus xhigh referee -> `swarm/<ID>/REVIEW.md`, STATUS / KNOWLEDGE, LANES.md, tell the user.

## Running or queued cluster jobs (outcomes: `rounds/R1-R7/JOBS.md`, then `rounds/R8/JOBS.md`)

- (AX): the 48 h runs were cancelled (user, 18 Nov). Left to finish: M27 AXP2 65521 (29430034) and AXh0 65521
  (29399636), 24 h limits ending in the night.
- M31 LDvD2 (29623193, 24 h; first try 29596214 timed out at 6 h): verify of lift D and gcd with D_B; `GCD_IS_H0_POWER` closes (AX)(ii-b) on 16 h0 + g0 = 0 over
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
   `swarm/ORCH/cluster/{m26_s0_job.sh,m27_axp_job2.sh,axguard_job2.sh,m37_ts_job.sh}` and the list in `rules/CLUSTER.md`.

1. Cluster: read the watcher's last output (fired ~08:35, unread), sweep, log in `rounds/R8/JOBS.md`; (AX) 24 h limits
   ended ~11:15 (48 h replacements queued); then the jobs above.
2. Round-8 planning with the user (candidates in `rounds/R8/LANES.md`).
   Round-8 structural lanes: survey and plan discussed with the user 18 Nov (dossier + model panel pending the user's
   answer on how to call GPT-6.2 Astra and Gemini 4 Argon).
3. Untracked lane outputs (`swarm/M31/runs/cert_iib_A.slp` 7.6 MB, `i3_L10.json` 12 MB, `swarm/M37/runs/*.ms` 3.5 MB
   and others) are over the 2 MB limit or uncommitted on purpose: leave them.
