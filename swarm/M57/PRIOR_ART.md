Last updated 2026-11-19 14:10 by the prior-art checker of M57 (Claude Opus 5.5)

# M57 prior-art check: chart B of (AX)(ii-a), stage 10, exact over Q on the (h0, g0)-plane

All numbers are my measurements unless a lane is named (cores 16-17; every run under 2 min and 0.6 GB; scripts in the
session scratchpad `prior_M57/`, not in git).
- System: M53 `runs/planeB_Q.json` (sha256 9630d264...), i.e. X37's chart B: 21 rows plus h g (16h+g) s1v tt - 1.
  Support from one Singular lift mod p (295 unknowns, as M53); pivots by `cert_line.py struct`.
- Bivariate engine (`biv.py`, 160 lines): series in g0 on vertical lines h0 = a_j, one horizontal line to fix each
  line's scale, Pade per line, interpolation in h0. Checks: on the line (3,-7) + t(2,5) its D equals `cert_line.py`'s;
  the degasc certificate satisfies the identity mod p on every row (1.8 s); a +1 fault changes 22 rows.

## Closest earlier attempts

- **M53 PRIOR_ART** (order nat, lines only): estimated 1.8e6 coefficients, 30-60 core-h, a finite set of <= 7e4
  points; "the plane needs a structural idea first". **M53/M54/M55**: the one-parameter tool (K65); M55's L1CERT is
  the cluster pipeline for 1.4-1.9e6 coefficients (pending). **X37**: the plane mod two primes; exact on h0 = 0.
- **M49 OCERT**: 3-parameter interpolation with KNOWN guard denominators; a dual-space lower bound, not emptiness.
  **M42-M49**: generic validity of (i) by properness; four lanes, because of the analysis at infinity.
- No exact two-parameter emptiness certificate for a nonlinear fibre exists (M31 Thm 1 had a linear fibre).

## Measurements (one prime, 2147483587)

| order | D: bidegree, total, lowest order | guard part | rest of D (mod p) | unknowns | coefficients (N + D) | s/prime |
|---|---|---|---|---|---|---|
| degasc | (165, 131), 174, 50 | h^4 g^9 | irreducible, degree 161 | 55 | 273,613 + 5,473 | 36 |
| nat | (227, 177), 237, 71 | h^4 g^10 | 215 + 8 | 69 | 647,576 + 10,102 | 62 |
| degasc_rev | (221, 171), 229, 69 | h^4 g^8 | 214 + 3 lines (one 2h0 = 3g0) | 102 | 916,374 + 9,581 | 59 |
| rev | (293, 223), 301, 83 | h^4 g^8 | 287 + conic 10h^2 - 5hg - 1 | 137 | 2,170,141 + 16,707 | 96 |

- Numerators: h0-degree <= deg_h D + 6, g0-degree <= deg_g D; 11-14 spare lines confirm the degrees. Each D has one
  parity, D(-h, -g) = +-D(h, g). 16h0 + g0 divides no D. The non-guard parts are pairwise coprime.
- Heights (degasc): D mod 28 primes has the same support and degrees at every prime; at 27 primes (837 bits) 4001 of
  5473 coefficients reconstruct (<= 418 bits). The exact canonical solution at (1, 1), (1, -1), (2, 1) has 462-618
  bits (degasc), 645-862 (nat). Estimate: 40-50 primes (degasc), 60-80 (nat), with M55's `recon_fast.py`.
- Two orders: Res_h(D_degasc', D_nat') mod p = g^2425 x (squarefree, degree 29,110), so {D_1 = D_2 = 0} has 29,110
  points off g0 = 0 ((degasc, degasc_rev): 28,336).
- Three orders (degasc, nat, degasc_rev): gcd(Res_h(D_1', D_2'), Res_h(D_1', D_3')) mod p = g^2389. Mod p the three D
  have NO common affine zero with g0 != 0. Shared zeros: the origin (orders 37, 57, 57 without the guard monomial),
  four points on g0 = 0, and [0:1:0] at infinity (deg_g D < total degree). Each resultant: 10-16 s, 0.6 GB.

## Answers to the brief's questions

- **One certificate.** D(h, g) = sum C_i F_i is an identity in Q[h, g, x], so it specialises at every complex
  (h0, g0). Where D != 0 (hence h0 g0 != 0) and 16h0 + g0 != 0 chart B is empty; 16h0 + g0 = 0 is the stage-5 row and
  h0 = 0 is X37, as in M53 Thm 1. So one certificate gives exact generic validity with the explicit curve D' = 0
  (degasc: degree 161, irreducible mod p, hence over Q).
- **OCERT pipeline.** The outline fits (modular values, interpolation, CRT, exact check); the engine does not. D is
  unknown, not a guard power, and not the pivot-block determinant (degasc's block is singular on 2h0 = 3g0, D is
  not). Use the engine above: deg_h + 10 lines of 2 deg_g + 12 series terms; the same scale at every prime; parity
  halves the lines.
- **Cost.** About 1 min and 0.25-0.37 GB per prime per order; three orders about 4 core-h, 1-2 h on cores 8-11. CRT:
  about 1e6 x 80 x 8 B, chunk by numerator. Exact check: <= 58 rows; mod p 1.8 s, so with 500-900-bit coefficients
  minutes and < 1 GB (estimate). Singular checker with M55's chunking. No cluster job for the certificates.
- **D_1 = D_2 = 0.** Adds little on its own: Galois orbits and real points of 29,110 points are out of reach and not
  needed. It is the step before a third order.
- **Cheaper routes.** None beats one certificate at about 1 core-h. Slice + properness (M42 Lemma 1) needs control
  at infinity (four lanes for (i)); OCERT-type dual certificates bound lengths from below, not emptiness; a
  certificate polynomial in g0 over Q(h0) has a denominator of degree about 3e4.

## Expected failure mode

The exact closure of the finite set, not the certificates. "No common zero off g0 = 0 mod p" does not lift to Q by
itself: a point with g0 != 0 can reduce to g0 = 0 or to infinity mod p. Two exact routes:
- **(a) Flatness.** W = V(D_1^h, D_2^h) is a complete intersection in P^2, finite and flat over Z_(p); D_3 is a unit at
  every point of W mod p except the shared zeros. There the exact local intersection numbers over Q-bar must equal
  those mod p: origin 37 x 57 = 2109 (tangent cones coprime); the four points on g0 = 0, sum 316; [0:1:0], 4368
  (> 39 x 56: needs a Newton-polygon analysis).
- **(b) Exact resultants.** S_1k = Res_h(D_1', D_k') over Z by CRT (degree about 3.1e4, Hadamard about 2.3e5 bits,
  about 7400 primes x 10 s = 20 core-h each; the only cluster job). With S = g^a S*, S*(0) != 0: if p does not divide
  lc(S_12*) and gcd(S_12*, S_13*) mod p = 1, the gcd over Q is 1, so every common zero has g0 = 0.
Smaller risk: the bivariate code is new; the exact check catches its errors (cost: time, not a wrong theorem).

## Cheapest decisive first test (under 1 h, local)

Order degasc at 40-60 primes (36 s each); CRT and reconstruction stable; the exact flint identity in Q[h0, g0, x]
plus a fault. If it verifies, generic validity with an explicit curve is done in the first hour; then nat, degasc_rev.

## Recommendation

**Launch with the changes below.** Retarget to chart B for ALL (h0, g0) with g0 != 0, which makes the second target
of (ii-a) exact over Q; the brief's own goal is reached on the way.

## Corrections to the brief

1. Size and cost: 0.28 / 0.66 / 0.93e6 coefficients (degasc / nat / degasc_rev), not 1.8e6; about 4 core-h. Run
   locally; drop the cluster request for the certificates and the 5e6 / 300 core-h stop rule.
2. Engine: series on lines + Pade + interpolation, not OCERT's point interpolation; the same scale at every prime.
3. Orders: degasc, nat, degasc_rev (pairwise coprime mod p). Avoid rev (2.2e6) and degasc_lex with degasc_rev (a
   shared non-guard factor on a test line).
4. M53's "183, 31, 4, 2, 1, 1, 1" were mod-p factors on one line, not curves; degasc has one curve of degree 161.
5. Step 3: drop Galois orbits and real points; count the set (29,110 mod p), add the third certificate and the exact
   closure ((a) or (b)) as a lemma for the referee.
6. Step 4: conditional, after the closure; it is M52's system: measure its D first.
7. Controls: K64 mod p (on the stage-9 chart-B plane every D must contain E_q); K57 (one second-engine slice). Stop
   rules: degrees differ between primes or spare lines non-zero; no stable reconstruction at 2x the estimated primes;
   the identity fails with a fixed pipeline; the closure lemma not done within the lane.
