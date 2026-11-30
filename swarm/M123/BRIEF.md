Last updated 2026-11-30 01:35 by M123's brief writer (Claude Opus 5.5)

# M123: (AX)(i) at stage 10 on whole lines, by family certificates with an explicit exceptional set

## The problem

(AX)(i) at stage 10 ([73f54d5f]): J_10(h0, g0, s0) is empty for real (h0, g0, s0) with g0 s0 != 0. Work in M119's
presentation, with (h, g, s) = (h0, g0, s0):
- the ten stage-10 residual numerators P_1..P_10 in w = (a40, a41, a42, a30, a31), weights (4, 3, 2, 2, 1). They are
  necessary conditions wherever h g s != 0 (M119 REVIEW, verdicts 1 and 4);
- their degree-18 Macaulay matrix M: rows m P_i with wdeg m <= 18 - wdeg P_i, where wdeg P_i are the generic
  weighted degrees 7, 6, 9, 8, 10, 9, 8, 11, 10, 12; 1560 rows and 1461 columns; e_0 is the column of the constant
  monomial.

On a line l(t) = P + t Q of parameter space, M(l(t)) is a polynomial matrix in t.
- A **family certificate** is y(t) in Q[t]^1560 and d(t) in Q[t] \ {0} with y(t)^T M(l(t)) = d(t) e_0^T.
- It proves J_10(l(t)) empty, complex jets included, at every t where h g s does not vanish at l(t) and d(t) != 0.
- The best possible d is the **line annihilator** d_l, the generator of {d : d e_0 in the Q[t]-row span of
  M(l(t))}. Its roots contain every point of the line where no degree-18 certificate of this multiplier set exists.
- The **price** of a line has two parts: d_l apart from the guard factors h, g, s, and the size of a certificate
  that reaches d_l (its degree in t and its coefficient bits).

**Wanted.**
1. **Exact family certificates on lines** with d a product of guard factors, each checked by two programs. Then the
   line holds at stage 10 at every point with h0 g0 s0 != 0, with no exceptional set. The lines:
   - (1, g0, 1). This closes M119's `PARAMETER_LINE.md`, whose exceptional polynomial is not known.
   - s (-1, 2, -1/2), the line of M112's point and of M120's ILINE7 (stage 17, M112's equations). This gives stage
     10 and an independent engine.
   - The graph's (i) lines that have CLAIM (mod p) evidence only: (1, -2, t) [0ffe66e9]; (3, 6, t), (3, -12, t)
     [7773d0ac]; M60's (t, -7, 2), (3, t, 2), (3, -7, t), (3 + 5t, -7 + 2t, 2 + 11t) [1de2d8ff]. An exact family
     certificate makes such a fact exact on all of h0 g0 s0 != 0.
   - Random lines through D_ell = {g s != 0, g (g - 4h + 4s) > 0} ([6394de0d]).
2. **The price of each line, reported:** d_l mod p (two primes), the degree and bits of the exact certificate, and
   its cost in time.
3. **Beyond lines, if lines are cheap: two parameters.** An example is the plane (1, g, s). If d_l is guard-only on
   its generic lines, the plane's exceptional set off h g s = 0 is finite: find it mod p, then decide its points by
   exact point certificates. Then say what this predicts for all three parameters: at most curves off h g s = 0.

**Not in this lane:**
- Part (b) of (ii-a) (What is known, item 5).
- The plane h0 = 0. M119's generic residuals divide by h; the template there is `swarm/M119/lane/ZERO_H_SAMPLE.md`.

**What we learn.**
- If it works: the first exact (i) statements on whole lines, at the lowest stage, in a presentation independent of
  qexp, CORE10 and M112. Several CLAIM facts become exact, and the route to explicit exceptional sets in two and
  three parameters opens.
- If it fails, the obstacle is the size of the certificate, not its exceptional set. That decides whether family
  certificates are a route at all.

## What is known

1. **The residuals and the matrix** (M119; `swarm/M119/REVIEW.md` verdicts 1, 4, 5).
   - `swarm/M119/review/gen_full.py` runs in a copy of `swarm/M119/lane/` (via `swarm/M119/review/incopy.py`). In
     10 s it writes `full_residuals.txt` (sha256 f75c7748...): one line 'sh sg ss : numerator' per residual, in
     A, B, C, Y, Z, h, g, s. Off h g s = 0 the factor h^sh g^sg s^ss is a unit.
   - rank M = 1402 over Q(h, g, s), and e_0 lies in the row span. This is the sandwich of verdict 4: 59 functionals
     at infinity bound rank [M; e_0] by 1402 identically.
   - Exact point certificates: `generic_residuals.py --fiber H G S`, about 10 s.
2. **The brief writer's first test** (`swarm/M123/BRIEF_NOTES.md`).
   - All mod 2^31 - 1, so CLAIM. Code in `swarm/M123/brief/`, data in `swarm/M123/scratch/brief/`.
   - The tools: `line_matrix.py` (M(l(t)) mod p); `price_series.c` (power series of solutions of
     z^T (M_R + G M_rest) = e_0^T at a random point, for random G, checked on all columns); `recon.py` (Pade
     denominators and their gcd, a multiple of d_l); `capped.c` (is there a y of degree <= K?).
   - **d_l divides a product of guard factors on all six lines tried.**
     - (1, t, 1): t^7, also at p = 2^31 - 19.
     - t (-1, 2, -1/2): t^15.
     - (1, -2, t): t^6.
     - Three lines in general position, (1, 3, 2) + t (2, -1, 3), (-2, 5, 1) + t (1, 1, -3) and
       (3 + 5t, -7 + 2t, 2 + 11t): the points of h = 0, g = 0, s = 0, with multiplicities 7, 7, 6.
   - A single particular solution has numerator and denominator of degree 2300-4900, from thousands of spurious
     factors. Only the gcd over independent solutions shows d_l.
   - **The size of a minimal certificate is unknown.** On (1, t, 1) no y of degree <= 6 has y^T M = t^7 e_0.
     Heuristically, the left kernel (rank 158) has a module degree of about 3442, about 22 per generator.
3. **Exact tools.**
   - M120's pure-degree certificates (`swarm/M120/lane/maccert.py`, `dixon_abcd.c`; checkers `certcheck.py` and
     `swarm/M120/review/refcheck.py`) need weighted-homogeneous systems. M119's system has no grading
     (`swarm/M121/BRIEF_NOTES.md`).
   - M119's `alg_linear.c` (FLINT) gives an exact solution from a mod-p row choice, with a full check.
   - M119's `check_parameter_line.py` checks an identity in g by evaluation at enough integers; its 59 kernel vectors
     of the high-weight block have degree <= 13 in g.
4. **Mod-p evidence that these lines hold at stage 10** (any degree): the census [73f54d5f]; T1 of
   `rounds/R13/STRATEGY.md` ([1] on (1, g0, 1)); the CLAIM facts above.
5. **Why part (b) is not in the lane.**
   - In M120's line systems put beta = b/g and s = g, and multiply by g^K. A family certificate at line degree D, of
     beta-degree <= K, becomes an identity phi(kappa, b, g) r2 in M120's universal ideal at degree D + K.
   - M120 found none at degrees 18, 19, 20 (mod p), so K >= 3. Degree 21 is LUPROBE21B, then M122's CERT21D
     (`rounds/R13/JOBS.md`).
   - In the first test's models the beta-annihilator is 1 (model 1) or beta, i.e. h0 = 0 (model 2). So there is no
     exceptional set to make explicit.

## Angle

Assessment D2 (`rounds/R13/astra_ultra_assessment.md` Sec. 4, with S3): price the family mod p, then build exact
family certificates where the price is low. The first test moved the price from the exceptional set to the
certificate's size.

## Setup

Opus, effort max. In the repository, with the cluster by request. Cores 0-7 and 5 GB of workstation memory (M122 uses
cores 8-11 and 3 GB). Time limit 12 h: started 30 Nov 01:40, ends 13:40.

## Reading

- `swarm/M123/BRIEF_NOTES.md` (the first test);
- `swarm/M119/lane/PARAMETER_LINE.md` and `AX_GENERIC_DUALS.md`;
- `swarm/M119/REVIEW.md` verdicts 1, 4, 5;
- `rules/LANE.md`.
