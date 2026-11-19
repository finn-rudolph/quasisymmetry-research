Last updated 2026-11-19 08:24 by M53 (Claude Opus 5.5)

# M53 NOTES: one-parameter exactness pilot over Q

**Status:** started 08:20. Step 1 (calibration on chart B of (ii-a), g0 = 6) in progress.

## Setup facts
- Singular STARTS under `swarm/sw run` (ulimit -v 3 GB): tested 08:23 (`runs/t.sing`). I still run it through
  `singrun.py` (wall-clock limit + RSS guard, kill by process group) called from Python under `swarm/sw run`.
- Prior-art scripts copied to `prior/` (from the checker's scratch dir): `build_q.py` (chart B plane over Q -> JSON),
  `mksing.py`, `supp.py` (Singular lift at a point mod p, support), `canon4.py` (fixed support, pivots at random t*,
  N points mod 2^31-1, rational reconstruction, denominator factors), `canon_q.py` (exact solve at rational points).
  Their outputs `o_nat.txt`, `o_rev.txt` (generic line (3,-7)+t(2,5)).

## Plan
1. Calibration: chart B (X37 plane build over Q, specialised to g0 = 6, t = h0). Support from a lift mod p at one
   point; pivot columns at a random t*; two column orders; modular values at many t, many primes; rational
   reconstruction in t, CRT; exact flint check of D(t) = sum C_i F_i; gcd(D_1, D_2) = guard power; second verifier
   (Singular, own text) + fault injection.
2. Measure the one-parameter candidates: (AX0)(ii) stage 10 h symbolic; (AX0_2)(ii) stage 10 h symbolic.
3. Lift the chosen one; write `cert_line.py` as the reusable tool.

## Log
