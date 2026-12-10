# Kernel replays exceeding the workstation share

## M155 bounded-spin R2 closing

On a fresh export of X106 at or after the data commit containing this file, use the round's Lean 4.36.0 and Mathlib 4.36.0 package cache. From the repository root run

```sh
(cd lean && LEAN_NUM_THREADS=1 lake build QS.Proofs.M155Alt1R2FiniteClosings)
```

Request 1 core, 32 GiB, 1 hour. The data and target statement built on the workstation. The direct proof exhausted the 4 GiB cgroup after 37 seconds. Its one command is the same frozen-checker proof as the small W0p1 closing that passed locally. Return the build log, exit status and maximum resident memory. Exit zero certifies the terminal unit identity. A false checker result is a certificate finding. A resource limit gives no truth value.
