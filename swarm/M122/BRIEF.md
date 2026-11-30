Last updated 2026-11-29 by the orchestrator (a tooling task; no brief writer, as for a finishing agent of M120's code)

# M122: make M120's mod-p probe survive preemption

## Problem

M120's probe (`swarm/M120/lane/luprobe.py` with `swarm/M120/lane/dixon_abcd.c`, driven by
`swarm/M120/lane/lucert_auto.py`) cannot resume. On `mit_preemptable` a preempted job restarts from scratch
(`rules/CLUSTER.md`, Partitions), and `mit_normal` (12 h, 386 GB) is too small for these jobs. M120's decisive
pending jobs are long:
- LUCERT20B (degree 20, dense block 444 GB, many hours per parity) has been preempted twice and is pending again;
- LUPROBE21B (degree 21, 32-bit storage, 598 GB, about 10 h per parity) runs and has no protection;
- CERT21B (after LUPROBE21B) already checkpoints its lifting (`maccert.py`, commits 29aaab6 and b52a9c7).
The job logs show what happened (`rounds/R13/JOBS.md`, NOTE of 29 Nov 23:0x; `rounds/R13/cluster_out/M120_*`).

## Wanted

- Checkpoint and resume for the probe elimination: a restarted job continues where it stopped and gives the same
  rank, K_D, pivot columns and, downstream, the same certificate as an uninterrupted run (bit-identical), for both
  the 64-bit and the 32-bit storage. Parities already finished (their `RESULT` lines and files) are not recomputed.
  Logs are appended, not overwritten.
- Storage is a hard constraint: scratch and pool have 1 TB per user each, shared by all jobs (`rules/CLUSTER.md`,
  Storage). A checkpoint of a 444-598 GB block cannot simply be dumped. Find a design that fits (and say what it
  costs in time), or say plainly that it cannot be done.
- Tested on the workstation by killing and restarting runs (small degrees), with the results compared to
  uninterrupted runs.
- Cluster requests in `swarm/M122/cluster/README.md` (registered with `swarm/sw ask M122 ..`, `rules/LANE.md`): one
  that replaces LUCERT20B (pending, so nothing is lost), and a ready command to replace LUPROBE21B if it is
  preempted, with how CERT21B's `--reuse-probe` reads the new outputs. Each with its resources and how to read its
  endings, as in M120's `cluster/README.md`.

M120 has ended and was refereed (`swarm/M120/REVIEW.md`): leave every file in `swarm/M120/` unchanged. Work on
copies in `swarm/M122/`.

## Setup

Opus, effort xhigh. In the repository; the cluster by request. Cores 8-11, 3 GB of workstation memory (another
agent uses cores 0-7 and up to 5 GB). Time limit 3 h: started 29 Nov 23:56, ends 30 Nov 02:56.

## Reading

`swarm/M120/result.md` (Sec. 0 and the pending jobs), `swarm/M120/cluster/README.md` (LUCERT18-20B, LUPROBE21B,
CERT21B, CERT21B's restart rule), `rules/CLUSTER.md`.
