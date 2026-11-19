Last updated 2026-11-19 09:40 by M53 (Claude Opus 5.5)

# M53 NOTES: one-parameter exactness pilot over Q

**Status (09:40):** tool `cert_line.py` written (support / struct / values / recon / verify / gcd) and second verifier
`verify2_sing.py` (Singular, own parsing). Calibration g0 = 6: values mod 140 primes running; recon needs ~60-70 primes.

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
- 09:00 `runs/planeB_Q.json` (X37 plane build over Q, 21 rows + guard, 0.6 s); `mkline_iia.py` -> `runs/g6.json`
  (line g0 = 6, t = h0; 22 rows incl. 6 t (16 t + 6) s1v tt - 1; sha256 7475868e...).
- 09:10 support at a random t0 mod 2147483629: 295 unknowns in 11 cofactors (same as prior art); struct nat/rev:
  214 equations, rank 210, square 210 x 210, entry t-degree <= 23.
- 09:15 values: 600 points per prime, 5 s per prime (vectorised entry evaluation + flint solve).
- 09:38 recon (nat) per prime: deg D = 227, numerators deg <= 228, 69 non-zero unknowns, 16029 coefficients. With 50
  primes (1550 bits) 462 coefficients still fail; max height so far 1266 bits (num + den).
- 09:30 MEASURED for step 2: (AX0)(ii) stage 10, slice h = 3 mod 65521 (M34 exporter copy `ax0/ax0_par53.py`,
  --elim 1): 61 equations in 13 unknowns + T2 (g1 guard) + T (target), 11519 terms, degree <= 12; Singular std [1]
  in 0.55 s, but lift(I, 1) for target az has 40402 terms in 20 cofactors (61 s, 0.7 GB). A fixed-support certificate
  of that size (40k unknowns) does not fit the method: needs a reduced core first (K59-style) or another candidate.
