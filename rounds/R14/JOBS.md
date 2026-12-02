# Round 14: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-02 00:48 | - | NOTE | - | Round 14 log opened. Jobs of earlier rounds still running: one NOTE row each below (squeue at 12-02 00:48; add what an answer means and what follows where a row lacks it) |
| 12-02 00:48 | M122/CERT21D | NOTE | 31130767 | RUNNING at the opening (job M120-cert21d). Submitted in R13, SUB row 11-30 19:41: Resubmission of CERT21D after 31040320 failed on the full quota: the same command (swarm/M122/cluster/README.md CERT21D) from the same pinned worktree ../mhd_m122_cert21d at 812916f, with the wrapper of ../mhd at fa40bf6 (no core dumps); it reads the LU file and continues the lifting from the 500-st... |
| 12-02 08:19 | M128/JOBS | REQ | - | Job S (stellarator-symmetric (R4), W free): stage 1 inputs+controls (4 cores, 8 GB, 1 h), then rab -l 44 at 2 points x 2 primes in the new quotient chart + 2 cross-checks in the referee's chart (6 jobs, 32 cores, 256 GB, 48 h, ckpt driver); expected  (swarm/M128/cluster/README.md) |
