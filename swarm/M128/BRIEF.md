# M128: Job S, the stellarator-symmetric form of (R4), as a cluster request

Brief by the orchestrator. The user chose on 2 Dec to prepare this job, without a brief writer. Read `rules/LANE.md`
first.

## Background

(R4) [da2ce361] asks whether the level-4 near-axis system has a non-Killing component. X64's referee
(`swarm/X64/REVIEW.md`: section "Job design", "Important", Next steps 1) found the general form out of reach and
proposed **Job S**:
- Every stellarator-symmetric solution passes through a symmetry point.
- There the state lies in a 4-dimensional set Fix (k, gamma, beta, rho), with W free.
- The odd prolongations vanish on Fix.
- So the question at one symmetric constant point becomes: is every point of
  V_sigma = Fix ∩ {X^(2m) Xi_4 = 0} ∩ {k beta gamma != 0} a symmetric Killing point (m = 0)?

`swarm/X64/review/sym_fix.py` states the reduction in its docstring and writes the msolve input (`--write`). Its
`--only-killing` and `--killing-eq` options give the positive control. `swarm/X64/review/sym_killing_points.txt` lists
the 20 symmetric Killing points at the referee's constants. The referee's workstation runs reached F4 degree 35 and
were killed at 5 GB.

## Task

1. **Inputs.** Generate the msolve inputs at two primes (65537 and 65521) and two random symmetric constant points
   (the referee's design: K = 12). Write them under `swarm/M128/cluster/`. Lint every input. Copy what you need; do
   not change `swarm/X64/`.
2. **Read-out.** Fix how an answer decides the question, with as few runs as answer it. The referee suggests two:
   - the exact Gröbner run (`-l 2 -g 2`), giving the dimension and vdim of V_sigma; it must contain the Killing
     points (the positive control);
   - a run with the Rabinowitsch variable, adjoining 1 - y·m, where the expected answer [1] (`-l 44`) means every
     point is Killing.
   Write a short script that reads the outputs and prints the verdict.
3. **Smoke test** on the workstation, within the limits below:
   - the positive control;
   - the full pipeline at a smaller K, or with `-l 44`, to the point where msolve runs past parsing;
   - the read-out script on a small case with a known answer.
   The cluster run must not fail on a format, a variable order or a sign.
4. **The request.**
   - Write it as a section `JOBS` of `swarm/M128/cluster/README.md`, following `rules/LANE.md` (Cluster) and the
     msolve rules in `rules/CLUSTER.md` (Submitting). Drivers are in `swarm/ORCH/cluster/`.
   - Give the exact commands from the repository root, the resources and the expected answers. The referee's
     estimate is 64-256 GB, 32 threads, at most 24 h; request what you judge right. Over 12 h, use the checkpointing
     driver.
   - Say what each answer means for (N_sigma) [7f470209] and for (R4) [da2ce361], with the scope: K, Q != 0 at a
     symmetry point and W != 0. The case Q = 0 at both symmetry points stays outside.
   - Register the request with `swarm/sw ask M128 JOBS "<one line>"`. **Do not submit anything:** the user approves
     the submission.

## Setup

- Cores 0-7: run with `SW_CORES=0-7 swarm/sw run M128 ...` or `taskset -c 0-7`.
- At most 6 GB for all your processes together.
- About 1 hour; stop by 1.5 hours.
- No cluster access.
- Do not touch `knowledge/graph/`, `reports/`, `rounds/` (except through `swarm/sw ask`), CERT21D, or other lanes'
  files.
- Write a short `result.md`: what was generated and tested, the request, and anything the orchestrator must know
  before it submits.
