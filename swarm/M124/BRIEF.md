Last updated 2026-11-30 by the orchestrator (a tooling follow-up of M122, recommended by its referee; no brief writer)

# M124: fix the defects M122's referee found, and make the certificate's LU resumable

## Problem

M122 (`swarm/M122/result.md`) made M120's probe and certificate step survive preemption. Its referee
(`swarm/M122/REVIEW.md`, "Errors" and "Next steps") accepted the code but found four defects and one gap:
1. `swarm/M122/lane/lucert_auto.py` reuses a finished parity's `RESULT` lines from its output directory without
   checking that they answer the same question (line, `--raw`, `--zero`, `--mult`, `--prime`, degree). The referee's
   demo printed another line's answer. For a `K_D = 0` result this is a silently wrong CLAIM.
2. `luprobe.py` says "the same command continues" when it refuses a checkpoint of another input.
3. A kill between the `RESULT` lines and the checkpoint removal leaves `E.bin` (up to 240 GB at degree 21) on scratch.
4. `lu_load` has no hash and no range check on the permutation; a damaged LU file makes every restart fail until it is
   deleted by hand.
5. The LU phase of the certificate step (3-7 h at degree 21) still restarts from scratch after a preemption. The
   referee sketches a resumable, append-only LU of only the square pivot system (record which rows give the pivots in
   the chunked probe; about 190 GB instead of about 550 GB at degree 21).

## Wanted

- Items 1-4 fixed, with tests that would have caught each (the referee's `swarm/M122/review/` tests may be reused).
  Outputs and certificates stay byte-identical to M122's on its test suites.
- Item 5 if it fits the time: resumable LU, tested by kills as M122 did; certificates identical. Say how a running or
  pending job could switch to it: CERT21D (job 31040320, M122's code at 812916f, directory `../out/M120/LUPROBE21B`)
  waits on LUPROBE21B (M120's probe, degree 21, still running). Write a cluster request only if switching is safe and
  worth it.
- Storage: scratch and pool have 1 TB per user each (`rules/CLUSTER.md`).

Leave `swarm/M120/` and `swarm/M122/` unchanged (both refereed); work on copies in `swarm/M124/`.

## Setup

Opus, effort xhigh. In the repository; the cluster by request. Cores 8-11, 3 GB of workstation memory (lane M123 uses
cores 0-7 and up to 5 GB). Time limit 3 h: started 30 Nov 01:45, ends 04:45.

## Reading

`swarm/M122/result.md`, `swarm/M122/REVIEW.md`, `swarm/M122/cluster/README.md`, `rules/CLUSTER.md`.
