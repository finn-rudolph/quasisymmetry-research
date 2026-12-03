# M135: CERT21D's lifting, and the beta = 1 route to (ii-a)(b)

No brief writer (the user, 2 Dec): the problem in a few lines and pointers.

## Problem

CERT21D, the exact certificate for (ii-a)(b) (M120's LUPROBE21B target k^2 g^17 r2, degree 21), timed out on 2 Dec at
19:57 after 48 h. Its checkpoint stands at 1000 Dixon lifting steps; the plan expected 20000-35000 steps of 1.5-3 s.
Measured: 26 s per step in the first job (31040320, 30 Nov), 255 s per step in the last start (31130767), and about one
of 32 cores busy on average (53 h of CPU over 48 h).

1. **Diagnose the lifting.** Why is it 10-100x slower than estimated, why single-core, why the 10x spread between the
   two nodes, and how many steps are really needed? Fix it if it can be fixed (in your own copy of the code) and say
   what a finishing run would cost.
2. **Try M127's referee's beta = 1 route** (`swarm/M127/REVIEW.md`, Next steps 2 (a)-(d)): a weighting whose universal
   certificate may have a smaller block (226-410 GB predicted, against 578 GB at D = 21).

Wanted: a certificate job that can finish, by either route, with its cost; or a clear statement why neither can.

## Pointers

- What the certificate proves: `swarm/M120/PROOF_B.md`, `swarm/M120/result.md`.
- CERT21D's code and plan: `swarm/M122/cluster/README.md` (CERT21D), `swarm/M122/result.md` (Section 5, the LU file),
  `swarm/M122/lane/` (`lucert_auto.py`, `luprobe.py`), `swarm/M120/lane/` (`maccert.py`, `dixon_abcd.c`),
  `swarm/M120/cluster/README.md` (CERT21, CERT21B: estimates, endings), `swarm/M124/` (resumable LU).
- Logs: `swarm/M135/cluster_in/cert21.log.txt` (the whole log of both jobs, stripped), `rounds/R14/cluster_out/M120_CERT21D/`,
  `rounds/R13/cluster_out/M120_CERT21D/`; OUT rows in `rounds/R14/JOBS.md` (12-02 20:05) and `rounds/R13/JOBS.md` (11-30).
- On the cluster, in `../out/M120/LUPROBE21B/` (relative to the cluster checkout): `work_cert_D21_k_2_g_17_r2/` (the LU
  file, 195 GB; the checkpoint at 1000 steps; the compiled `dixon_abcd`), the probe logs, `cols_D21_p1.txt`. CERT21D
  ran from the pinned worktree `../mhd_m122_cert21d` at 812916f. The LU file and the checkpoint are the only copies of
  days of work: plan nothing that deletes or overwrites them except by continuing the same lifting.
- Beta = 1: `swarm/M127/REVIEW.md` (verdicts 7, 8; Next steps 2), `swarm/M127/result.md` Section 3, its scripts in
  `swarm/M127/`.

## Setup

- In the repository; Opus xhigh; cores 0-3; 4 GB on the workstation; time limit 4 h from the start: 2 Dec 20:10.
- You have the cluster (`rules/LANE.md`, Cluster). Short diagnostic jobs (timing a few lifting steps on a node,
  profiling, copying a file back to you) are requests like any other; the orchestrator submits at once.
- Questions: if you need an answer from the orchestrator or the user before going on, write the question under
  `RESUME HERE` in `NOTES.md`, sync, and return "QUESTION: <the question>". You are resumed with the answer.
