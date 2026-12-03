# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R15 (`rounds/R15/LANES.md`), opened 2 Dec 21:33 after R14's
close (79a77b6). Aim: not yet agreed. The user's critic test (`rounds/R14/critic.md`) is now in `rules/BRIEF_REPO.md`.

## Now (3 Dec 08:00; session from 07:45)

- **CERT21F** (31411073, job M120-cert21f, submitted 2 Dec 20:50): CERT21D continued with M135's code from the pinned
  worktree ../mhd_m135_cert21f (b3679a3), in ../out/M120/LUPROBE21B (cert21.log); node4901, about 1.8 s/step; at
  07:45 22,000 steps, no reconstruction yet (expect 20,000-35,000). M135 REVIEW.md top: a requeue after CERTIFICATE
  VERIFIED restarts from 0: cancel, run certcheck alone. Preempted or timed out: resubmit the same command from the
  same worktree (R14 JOBS.md SUB row 12-02 20:50); never M122's code again. On CERTIFICATE OK: tell the user first;
  then refcheck.py (about 3x the file in memory), a referee batched with the ILINE6 and UNIVPURE7 addenda, PROOF_B.md;
  then remove the LU file (195 GB) with cluster_rm.sh.
- **M132 PAUSED** (2 h 07 left; cores 4-7). Its answers are in (INBOX 3 Dec 07:50; OUT rows in R15 JOBS.md): C41t 0,
  C61 0, R2 at 65537 [1] (so R2 [1] at both primes; ladder stops at rung 2). Resuming needs the user's go (asked
  3 Dec 08:00; the auto-mode classifier blocks a lane launch without it). Resume: Opus xhigh Agent, "You are lane
  M132 ... Read rules/LANE.md. Cores 4-7. Time limit 2 h 07 from <now>", continue from NOTES.md RESUME HERE and
  INBOX; set LANES.md State to RESUMED, write swarm/.state/M132.agent. When it ends: a referee addendum for its
  cluster results (C53t/C61t later: a late referee).
- **C53t, C61t reruns** (24 h each, submitted 3 Dec 07:50): 31463542 (C53t, 13 slices left), 31463544/46/48 (C61t
  slices 0-31, 32-63, 96-127). Expected C53t exactly 2 helical, C61t 0. Answers into M132's INBOX and OUT rows.
- **Watcher:** a background task of this session; restart it after every exit:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`

## Open decisions for the user

- Resume M132 (asked 3 Dec 08:00).
- Next lanes, none agreed (LANES.md "Next lanes"): curvature poles and zeros at level 5 (X73 referee); the exceptional
  tokamaks Q6 (X74 brief writer); D5, theory of the cokernel at infinity (held; decide after CERT21D); smaller items:
  X72 Section 12 write-up to ACCEPTED, X72's aspect-ratio uniformity, the symmetric pressure census (M134 referee).
- A one-page list of known theorems for bare-question exploration lanes (X72 referee).
- R15's aim.

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M136, X75. Astra lanes in the repository: `swarm/ORCH/codex_lane.sh`; independent: `independent_lane.sh`.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint).
