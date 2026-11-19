Last updated 2026-11-19 09:31 by M52 (Claude Opus 5.5)

# M52 cluster requests

All commands from the repository root of a checkout of branch `swarm` (project Python with python-flint, msolve on
PATH; `swarm/ORCH/cluster/shell_job.sbatch` sets both). Everything decided mod p is a CLAIM (`rules/COMMON.md`).

## IIA10 (draft, not registered)

**What.** (AX)(ii-a), first target, at stage 10 for ALL (h0, g0) with h0 g0 (8h0 + g0) != 0, mod p: no stage-10 jet
with s0 = 0 and nr2 != 0 over the algebraic closure of F_p. The guard loci are decided elsewhere at two primes:
h0 = 0 (M41 CEN3), 8h0 + g0 = 0 (M27 AXP2b); g0 = 0 is outside (AX). With X37's second target (all (h0, g0), two
primes) this is (ii-a) at stage 10 mod p for all (h0, g0 != 0).

**Formulation** (`swarm/M52/result.md`, `NOTES.md`):
1. `swarm/M52/core.py`: M31's exporter `qexp` (s0 = 0), top-down linear elimination over Q with pivots
   const x h0^a g0^b (8h0 + g0)^c (15 pivots, guards g0, h0, 8h0 + g0): 27 rows c0..c26 in a2v..a6v, s1v, nr2, nr3
   (JSON sha256 f45b0a4a...; 45 s, 0.5 GB). Rows c0..c11 are the stage-9 core.
2. `swarm/M52/chart.py --ratio 1`, mod p: the a6v row (c17) dropped (a6v occurs only there, linearly: necessary
   subsystem); a4v, a5v eliminated through c2, c12 (pivots const x nr2^k x guard monomials, units on nr2 != 0);
   s1v -> nr2 s1v, nr3 -> nr2 nr3 (invertible on nr2 != 0); split on L, the non-unit factor of the a3v-coefficient
   of c4: d(c4)/d(a3v) = -192 g0 h0 (8h0 + g0)^2 L, L = nr2 L' after the rescaling, L' linear in s1v with
   coefficient -h0 g0.
   - chart B: L' = 0 (s1v eliminated through it), inverse zt nr2 h0 g0 (8h0 + g0) - 1;
   - chart AN: nothing substituted, inverse zt nr2 h0 g0 (8h0 + g0) L' - 1.
   Together they cover nr2 h0 g0 (8h0 + g0) != 0.
3. Rows kept (a subset of the generators is sound for a `[1]`):
   - chart AN: c1, c3, c4, c5, c6, c15, c18, c25 (8 rows, degrees 12-23 in 8 variables; the full chart has 23 rows
     up to degree 25 and is highly redundant: on a line most F4 pairs reduce to zero). This is the 2-robust subset at
     sample points (`swarm/M52/robust.py`): still `[1]` at the points after removing ANY two rows, the heuristic for
     two parameters; it contains the three informative stage-10 rows c6, c15, c18 (rows that do not vanish on the
     stage-9 variety V9, fibre degree 338 over the plane).
   - chart B: c0, c1, c3, c4, c5, c6, c8, c15, c18, c25 (10 rows, degrees 12-25).

**Commands.** TBD after the local gate.

**Answers and meaning.** TBD.

**Local evidence.** TBD.
