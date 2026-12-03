# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R15 (`rounds/R15/LANES.md`), opened 2 Dec 21:33 after R14's
close (79a77b6). Aim: not yet agreed. The user's critic test (`rounds/R14/critic.md`) is now in `rules/BRIEF_REPO.md`.

## Now (2 Dec 21:40; session from 19:15)

- R14 CLOSED 21:33 (79a77b6): 392 -> 422 facts; record `rounds/R14/RESULTS.md`. R15 opened (da55cdd).
- **M135 ENDED** 20:45 and refereed (REVIEW.md; in this close).
- **CERT21F** (31411073, job M120-cert21f, submitted 20:50): CERT21D continued with M135's code from the pinned
  worktree ../mhd_m135_cert21f (b3679a3), in ../out/M120/LUPROBE21B (cert21.log); node4901, 1.87 s/step, expect about
  26-33 h (M135 REVIEW.md top: a requeue after CERTIFICATE VERIFIED restarts from 0: cancel, run certcheck alone). Preempted or
  timed out: resubmit the same command from the same worktree (JOBS.md SUB row 12-02 20:50); never M122's code again.
  On CERTIFICATE OK: tell the user first; then refcheck.py (about 3x the file in memory), a referee batched with the
  ILINE6 and UNIVPURE7 addenda, PROOF_B.md; then remove the LU file (195 GB) with cluster_rm.sh.
- **M132 not running.** M132 is PAUSED (1 h 53 of 4 h used, 2 h 07 left; cores 4-7). Its notes have
  "RESUME HERE"; its INBOX has every cluster answer so far. Plan (proposed to the user): resume it when its census
  jobs are in, as an Opus xhigh Agent with the standard lane prompt ("You are lane M132 ... Read rules/LANE.md.
  Cores 4-7. Time limit 2 h 07 from <now>"), telling it to resume from NOTES.md and INBOX.md. Its first and second
  referees are done (`swarm/M132/REVIEW.md` with addendum); when it ends, a referee addendum for the cluster results.
- **M132's cluster jobs** (answers into `swarm/M132/INBOX.md` plus an OUT row via `swarm/ORCH/cluster_out.py`):
  - done: C29, C29t, C37, C37t (0 survivors each), C41 (exactly 4 helical), C53 (exactly 2 helical), R1 ([1] both
    primes), R2 at 65521 ([1], 5.2 h, 268 GB);
  - running at 20:05: C41t (31361197, 31361199; expect 0), C53t (31364221; expect 2 helical), C61 (31364222,
    31364223) and C61t (31364224, 31364226; expect 0), R2 at 65537 (31363490; preempted twice, last start 19:59,
    needs about 5 h; expect [1]);
  - held: R3, R4. The orchestrator's view: do not submit (R3 would not fit 380G; level 4 is overtaken by (R5)).
    Any new census survivor: test it at level 5 first (`swarm/M132/review/` engines, minutes).
- CERT21D timed out (19:57, no certificate); continued as CERT21F (above).
- **Watcher:** a background task of this session (restarted 21:40 for R15); restart it after every exit:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`

## Results of 2 Dec

All merged in R14's close (79a77b6).

## Open decisions for the user

- Next lanes, none agreed (LANES.md "Next lanes"): curvature poles and zeros at level 5 (X73 referee); the exceptional
  tokamaks Q6 (X74 brief writer); D5, theory of the cokernel at infinity (held; decide after CERT21D); smaller items:
  X72 Section 12 write-up to ACCEPTED, X72's aspect-ratio uniformity, the symmetric pressure census (M134 referee).
- A one-page list of known theorems for bare-question exploration lanes (X72 referee).
- R15's aim. Rule proposals (R15 LANES.md, open items). The 30-min OMP spin-count benchmark (msolve on AMD v3 and the
  lifting) to find one wrapper setting for both: offered, not decided.

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M136, X75. Astra lanes in the repository: `swarm/ORCH/codex_lane.sh`; independent: `independent_lane.sh`.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint).
