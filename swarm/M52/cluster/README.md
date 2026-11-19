Last updated 2026-11-19 08:57 by M52 (Claude Opus 5.5)

# M52 cluster requests

All commands from the repository root of a checkout of branch `swarm` (project Python with python-flint, msolve on
PATH; `swarm/ORCH/cluster/shell_job.sbatch` sets both). Everything decided mod p is a CLAIM (`rules/COMMON.md`).

## IIA10 (draft, not registered)

**What.** (AX)(ii-a), first target, at stage 10 for ALL (h0, g0) with h0 g0 (8h0 + g0) != 0, mod p: no stage-10 jet
with s0 = 0 and nr2 != 0 (over the algebraic closure of F_p). The guard loci are decided elsewhere at two primes:
h0 = 0 (M41 CEN3), 8h0 + g0 = 0 (M27 AXP2b); g0 = 0 is outside (AX). With the second target (X37, all (h0, g0), two
primes) this gives (ii-a) at stage 10 mod p for all (h0, g0 != 0).

**Formulation** (`swarm/M52/NOTES.md`, `result.md`):
1. `core.py`: M31's exporter (`qexp`, s0 = 0), top-down linear elimination over Q with pivots const x h0^a g0^b
   (8h0 + g0)^c (the prior-art order; 15 pivots): 27 polynomials in a2v..a6v, s1v, nr2, nr3 (sha256 of the JSON
   f45b0a4a...; 45 s, 0.5 GB).
2. `chart.py`: mod p; the a6v row dropped (a6v occurs in it only, linearly: necessary subsystem); a4v, a5v eliminated
   with pivots const x nr2^k x guard monomials (units on the chart nr2 != 0); ratio rescaling s1v -> nr2 s1v,
   nr3 -> nr2 nr3 (invertible on nr2 != 0); split on L, the non-unit factor of the a3v-coefficient of the core row
   c4: d(c4)/d(a3v) = -192 g0 h0 (8h0 + g0)^2 L, L = 64h0^3 nr2 - 36h0^2 g0 nr2 - 3h0 g0^2 nr2 - h0 g0 s1v
   - 96h0 nr2^2 - 8g0 nr2^2 - 4h0 nr2 (after the rescaling L = nr2 L', L' linear in s1v with coefficient -h0 g0).
   - chart B: L' = 0 (s1v eliminated through it), inverse zt nr2 h0 g0 (8h0 + g0) - 1;
   - chart AN: the system as it is, inverse zt nr2 h0 g0 (8h0 + g0) L' - 1.
   Each chart keeps a subset of its polynomials (a subset is sound for a `[1]`), chosen as below.

**Commands.** TBD.

**Answers and meaning.** TBD.

**Local evidence.** TBD.
