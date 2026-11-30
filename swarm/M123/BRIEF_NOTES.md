Last updated 2026-11-30 01:35 by M123's brief writer (Claude Opus 5.5)

# M123 brief notes: family certificates with an explicit exceptional set (assessment D2)

**In one line: launch, on (i) only.** On all six lines tested, M119's degree-18 certificate has no exceptional point
off the guards h g s = 0 (mod p). So the price of a line is not an exceptional set but the size of the exact family
certificate, which is unmeasured (on (1, t, 1) none of degree <= 6 has d = t^7). For part (b) of (ii-a), a family certificate *is* a
universal identity of higher degree, and the models show no exceptional set to make explicit.

## Closest earlier work

- **M119** (`swarm/M119/lane/PARAMETER_LINE.md`; `REVIEW.md` verdicts 4, 5).
  - The degree-18 Macaulay matrix of the ten stage-10 residuals: 1560 x 1461, rank 1402, guards h g s.
  - On (1, g0, 1): J_10 is empty for all but finitely many g0; the exceptional polynomial was not computed.
  - Exact point certificates (`generic_residuals.py --fiber`, about 10 s).
- **M120** (`result.md` E7, E8, P1-P4; `REVIEW.md`, next step 2).
  - Exact (i) on three lines at stage 17, in M112's presentation. One of them, (-s, 2s, -s/2), passes through
    M112's point (ILINE7).
  - For (b): line certificates at degree 18. No universal one up to degree 20 (LUCERT18, LUCERT19, LUCERT20B; mod p;
    `rounds/R13/JOBS.md`). Degree 21 is being probed (LUPROBE21B, then M122's CERT21D).
- **The assessment** (`rounds/R13/astra_ultra_assessment.md` Sec. 4 D2, S3).
- **M121's brief writer** (`swarm/M121/BRIEF_NOTES.md`): no pure line identity up to degree 22 for M119's raw Cauchy
  system.
- **The strategy agent's T1** (`rounds/R13/STRATEGY.md` Sec. 5): [1] on (1, g0, 1) with g0 a variable, mod 65521.
- **Graph lines that are open with CLAIM evidence only:** (1, -2, t) [0ffe66e9]; (3, 6, t) and (3, -12, t)
  [7773d0ac]; M60's four lines [1de2d8ff].

## What is new

The price itself. Nobody had measured the denominator of a family certificate on any line, for either use.

## First test

About 1 h on cores 0-7, at most 4 GB, all mod p = 2^31 - 1. Script: `brief/first_test.sh`. Logs: `brief/out/`.
Data: `scratch/brief/` (git-ignored).

**Method** (`brief/line_matrix.py`, `price_series.c`, `recon.py`).
- M119's matrix on a line (h, g, s) = P + t Q is a polynomial matrix M(t). The rows are the residual numerators
  times the generic multiplier sets; the Laurent monomial in h g s is a unit off the guards.
- d_l is the generator of {d : d e_0 in the F_p[t]-row span of M(t)}.
- For random constant G, a solution z of z^T (M_R + G M_rest) = e_0^T is computed as a power series at a random point.
  It is checked on all 1461 columns at every order.
- The denominator of u.z (u random) is reconstructed by Pade with the maximal-quotient rule. A gap of at least 30
  counts as stable; the gaps seen were 2112 to 30274.
- d_l divides the denominator of every solution z, so it divides the gcd over independent G. This holds up to the
  random projection u, whose failure probability is about deg/p, roughly 10^-6.

**(i) on lines: d_l divides a product of guard factors.**

| line (h, g, s) | particular solution: deg num / deg den | gcd over independent G | guards on the line |
|---|---|---|---|
| (1, t, 1) | 3439 / 3449 (3 G; the same at p = 2^31 - 19) | t^7 (also at the second prime) | g = 0 at 0 |
| t (-1, 2, -1/2) (M112's point) | 4055 / 4076 | t^15 | t = 0 |
| (1, 3, 2) + t (2, -1, 3) | 4851 / 4875 | (t + 1/2)^7 (t - 3)^7 (t + 2/3)^6 | h, g, s = 0 at -1/2, 3, -2/3 |
| (-2, 5, 1) + t (1, 1, -3) | 4851 / 4875 | (t - 2)^7 (t + 5)^7 (t - 1/3)^6 | h, g, s = 0 at 2, -5, 1/3 |
| (1, -2, t) [0ffe66e9] | 2950 / 2955 | t^6 | s = 0 at 0 |
| (3 + 5t, -7 + 2t, 2 + 11t) [1de2d8ff] | 4851 / 4875 | (t + 3/5)^7 (t - 7/2)^7 (t + 2/11)^6 | h, g, s = 0 at -3/5, 7/2, -2/11 |

- On each line, mod p, one degree-18 family certificate works at every point with h g s != 0.
- One particular solution carries thousands of spurious factors. Its reconstruction needs 5900-9700 values (deg num
  + deg den).
  - The rows-only solution (G = 0) on (1, t, 1) has a denominator of degree 2332: t^12 times irreducible factors of
    degree 1 to 1701.
  - The decision rule "no stabilisation after a few hundred values: drop", applied to one particular solution,
    would drop a use whose exceptional set is empty.
- **The certificate's size is the open price.** On (1, t, 1) there is no y of degree <= 6 with y^T M = t^7 e_0
  (`capped.c`: a projected linear system; rank 10893 of its 10920 rows).
  - Only 27 polynomial syzygies of degree <= 6 exist, against a kernel of rank 158.
  - Heuristically, the spurious part of a random denominator (3442) is the degree of the kernel module (Cauchy-Binet).
    That averages about 22 per generator.
  - So a minimal certificate probably has degree in the tens or more. Not measured.
- Six lines with guard-only d_l, among them three of general position, suggest that the degree-18 certificate's
  exceptional set off h g s = 0 has no surface component. This is a heuristic.

**(ii-a)(b), models only** (`brief/beta_matrix.py`: M120's line system with beta = b/g as the parameter).
- Model 1 (stage 15, t_{2..6,1} = 0; line degree 14):
  - target kappa^10 s^2 r2: particular denominators of degree 1157, **gcd 1**, so no beta is exceptional;
  - no polynomial family certificate with cofactors of beta-degree <= 3, for this target or for kappa^2 s^10 r2
    (`capped.c`).
- Model 2 (stage 15, t_{2,1} = t_{3,1} = 0; line degree 15; target kappa^9 s^4 r2): **gcd beta**. The only
  exceptional line is b = 0 (h0 = 0), which M120's E1 covers separately.
- **A family certificate of (b) is a universal identity.**
  - Put beta = b/g and s = g, and multiply by g^K. A family certificate at line degree D, with numerators and
    denominator of beta-degree <= K, becomes phi(kappa, b, g) r2 in M120's universal ideal at degree D + K, with
    phi = kappa^a g^(c+K-k) g^k d(b/g) and k = deg d. The substitution turns F_j(s beta, s, .) into F_j(b, g, .).
  - M120 found none at degrees 18, 19, 20, so K >= 3 at D = 18.
  - In model 1, K >= 4 at D = 14, more than the gap of 3 to M120's universal degree 17 (E4). There the family route
    is more expensive than the universal one.

## Likely failure point

The size of the exact family certificate, not its exceptional set.
- A minimal-denominator solution y / t^k exists (mod p). Its numerator degree is unknown. On (1, t, 1) none has
  degree <= 6 with d = t^7.
- In the tens, a line certificate is about as large as that many point certificates: feasible on the workstation.
- In the thousands, an exact certificate over Q runs to gigabytes: 1560 polynomials with coefficients of about
  10^4 bits. The lane then needs another exact form, for example M119's kernel vectors of degree <= 13 for the
  high-weight block plus a separate treatment of the low block, or two multiplier sets whose d_l are coprime.
- Measuring the degree mod p takes an order-basis (kernel-basis) computation or a larger capped system: K = 20 is a
  dense 32760-square matrix, 8.6 GB, a cluster job.

## Recommendation

Launch M123 on (i) with this brief: Opus, effort max, 12 h, cores 0-7, 5 GB, cluster by request.

What the brief changed against the problem as given, and why:
1. **Part (b) is out of the lane.**
   - Its family certificate at degree 18 is a universal identity at degree >= 21.
   - LUPROBE21B and CERT21D test degree 21 directly.
   - In the models the beta-annihilator is 1 or beta (h0 = 0), so there is no exceptional set to make explicit.
   - In model 1 the family route is dearer in degree than the universal one.
2. **The price is the intrinsic d_l together with the certificate's size, not the stabilisation degree of one
   reconstructed solution.** That degree is 5900-9700 here, while d_l is guard-only.
3. **Lines added:** the graph's CLAIM-only (i) lines at stage 10. Exact family certificates would make those facts
   exact, and the first test already shows d_l guard-only on two of them.
4. **The step beyond lines is stated:** a plane whose generic lines have guard-only d_l has finitely many exceptional
   points off the guards.
5. **"Roots of d_l are exactly the failure points" is weakened to "contain".** A root of d_l can be a point where a
   pointwise certificate still exists, when the local torsion has higher order than e_0's component.

## Found outside the task

- **`swarm/sw run` and OOM.** An OOM kill inside a run's scope makes systemd stop the whole scope with SIGTERM. The run
  ends with status 143 ("Terminated"), not 137, so sw's memory hint (written for 137) is not printed. I lost six
  runs before `journalctl --user` showed "oom-kill". The hint could cover 143 when the scope failed with result
  'oom-kill'. FLINT's `nmod_mat_rref` needed two to three times the matrix size here.
- **M119 REVIEW, open question 2** ("Z ∩ R^3: where does rank M_0 drop?") asks for more than (i) needs. The rank-drop
  locus contains the certificate's exceptional set but can be larger. On the six lines the certificate works off the
  guards, wherever ranks of particular square subsystems drop.
- **M120 REVIEW, open question 2** (is the gap of 3 the price of polynomiality in beta?). In model 1, no: there is no
  exceptional beta (d = 1), and the polynomial family at line degree 14 needs beta-degree >= 4. The universal
  identity at 17 is not the homogenised line family at 14.
- `brief/capped.c` and `brief/price_series.c` are small general tools (FLINT, mod p) for any polynomial matrix
  family: the annihilator of a target column, and the existence of a polynomial certificate of bounded degree.
