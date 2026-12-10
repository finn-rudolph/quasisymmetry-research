# Kernel replays exceeding the workstation share

## M155 bounded-spin R2 closing

On a fresh export of X106 at or after the data commit containing this file, use the round's Lean 4.36.0 and Mathlib 4.36.0 package cache. From the repository root run

```sh
(cd lean && LEAN_NUM_THREADS=1 lake build QS.Proofs.M155Alt1R2FiniteClosings)
```

Request 1 core, 32 GiB, 1 hour. The data and target statement built on the workstation. The direct proof exhausted the 4 GiB cgroup after 37 seconds. Its one command is the same frozen-checker proof as the small W0p1 closing that passed locally. Return the build log, exit status and maximum resident memory. Exit zero certifies the terminal unit identity. A false checker result is a certificate finding. A resource limit gives no truth value.

## C3 order-560 minors

Run each target individually, first `QS.Proofs.NZeroC3D135N560Accept`, then `QS.Proofs.NZeroC3D123N560Accept`, with the same command and resource request as above. The full 135 row tie built on the workstation in 408 seconds. Its direct form-8a kernel replay then exceeded 4 GiB after 36 seconds. Both cases have the same order and rectangular shape. A successful acceptance includes the independent row equality, homogeneity, dimensions, head and every segment.

The separate step-3 target `QS.Proofs.M164NormsAccept` exhausted the same 4 GiB share after 43 seconds. Run individually with the same initial resource request.
