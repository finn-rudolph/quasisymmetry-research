Last updated 2026-11-19 10:24 by M53 (Claude Opus 5.5)

# M53 NOTES: one-parameter exactness pilot over Q

**Status (10:24):** calibration g0 = 6, order nat: certificate EXACT (flint + Singular verifier, faults caught):
`runs/g6.nat.cert.json.xz`. Order rev: values running (`runs/g6rev_values.log`), then gcd(D_nat, D_rev).
Step 2: (AX0)(ii) measured too big; measuring (ii-a) first target on h0 = 0 (X37 first chart, t = g0).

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
- 10:00 recon nat with 94 primes (2914 bits): all 16029 coefficients, max height 1277 bits (num + den; the symmetric
  rational reconstruction needs max(bits) < bits(M)/2, so ~1600 bits were not enough at 50 primes). D monic, deg 227;
  cofactor coefficients: 69 non-zero unknowns in 9 cofactors, 15001 non-zero rationals. JSON 4.9 MB, xz 1.6 MB
  (`runs/g6.nat.cert.json.xz`, committed; the .json is regenerable: values + recon, ~10 min).
- 10:02 `cert_line.py verify` (flint fmpq_mpoly): IDENTITY VERIFIED in 0.4 s; control (+1/7 at one coefficient) detected.
- 10:05 `verify2_sing.py` (own parsing, integer scaling, Singular char 0; rows rebuilt via X37 `lift.generators(10,
  imag='plane')` and substituted h0 = t, g0 = 6 in Singular): ROWS_DIFFERING 0, REMAINDER_TERMS 0, all 15001 cofactor
  terms parsed: IDENTITY VERIFIED (0.6 s). Faults at coefficients 0, 7777, 15000: all FAILED (remainders 47-169 terms).
- 10:08 (AX0)(ii) model-J core (M48 `j48.py`, s = 0, g1 promoted; `ax0/probe_j_ii.py`): 24 eqs in 6 unknowns
  (k3v3, k4v0, k4v4, k5v0, k6v0, k7v0), params (h, g1), 22388 terms, deg <= 39, pivots const * h^a g1^b. At h = 3 with
  g1 an unknown (+ g1 T2 - 1, k3v3 T - 1): Singular std [1] in 0.3 s, but lift(I, 1) died at 2.4 GB after 228 s
  (`ax0/probe_j_ii_pt.py`). With g1 a parameter the statement is two-parameter (out of the pilot's scope).
  => (AX0)(ii) does not fit the one-parameter fixed-support method locally (measured reason).
- 10:12 `mkline_x37.py` (generic X37 chart -> line system): first chart (r2 != 0) on h0 = 0, t = g0: 34 rows in 12
  unknowns + guard g0 nr2 tt - 1, t-degree <= 18 (`runs/h0first.json`). Support (lift at a point) running.
