STATUS 11:35 | now: slices r2 = c kappa^2 (c fixed): mod p the slice ideal contains kappa^15 at PURE degree 15 on the line h0 = 0 (c = 3, -1/8, -1/32), so a fixed slice is one small exact computation; testing the family over F_p(c) (Groebner basis over the function field, exceptional c explicit) | since last: raw targets (r2^n, r2 t2 ..) have pure degree > 17, Rabinowitsch > 17, blow-up chart > 18; full exact chain too tall (round 1 at D = 11: > 6700 bits); leaf mode added to exact_chain.py; leaf (t2 = t3 = 0 => r2 = 0) under exact verification | next: the c-family over Q(c) with its exceptional set; cluster requests rewritten accordingly

# M120 notes

(started 2026-11-29 07:20; limit 17:20)

## Findings so far (CLAIM unless marked exact)

1. **Weighted homogeneity (exact, `lane/hom.py`).** With kappa = d_x d_y chi(0) restored (normalised to 1 by (N2)),
   the 29 selected stage-15 equations at a = 0 are weighted-homogeneous: kappa, b, g of weight 1; r_k, i_k, b_k, t_k1
   of weight k. Degrees 4..12 (the step k of Delta P_k). Reason: chi_lambda(p) = chi(lambda p)/lambda keeps (N1) and
   multiplies degree-k data by lambda^k. Each equation also has a z-parity (b, g, i_k, b_k, t_k odd).
   So the (h0, g0)-plane at kappa = 1 is the chart kappa != 0 of P^2 = {(kappa : b : g)}; lines through the origin
   of the (b, g)-plane are the cheap direction (the line coordinate is a grading variable). Write I^h for the
   homogeneous ideal in Q[kappa, b, g, 19 unknowns].
2. **No guard is needed (CLAIM, msolve mod 65521 and 65519, `lane/ms_raw.py`, `scratch/lane/pt_test*.py`).** On the
   raw 29 equations, Rabinowitsch target r2 gives `[1]` at (kappa, b, g) = (1,1,0), (1,0,0), (1,0,1), (1,1,1), (1,1,8),
   (1,-1,4), (0,1,1), (0,1,0), (0,0,1), (0,1,-3), (0,2,7), (0,1,8), (0,1,-1), (0,0,0): also at g = 0 and at infinity
   (kappa = 0). t2j1 is `[1]` at all of these except (0,0,1). At (1,1,1) all 15 deviations r_k, i_k, t_k are in the
   radical. Conjecture: r2 lies in the radical of I^h outright.
3. **Weights make lines trivial for F4.** Raw line b = 0 (kappa = 1, g an unknown, no guard), target r2: unweighted
   msolve is killed at 3 GB; with the Kummer substitution v -> v^weight it is `[1]` in 0.7 s and 0.05 GB (F4 matrices
   at most 4318 x 5635). Lines b = g and b = -g/3: `[1]` in 2.9 s and 1.6 s. The whole plane (b and g unknowns)
   with weights: killed at 3.5 GB after 150 s: not a result.
4. Linearisation along the symmetric family S = {r = i = t = 0}: the 29 x 15 Jacobian has rank 15 at generic points
   of S (rank 12 = full for levels <= 5 from groups <= 5) (`scratch/lane/lin_rank.py`).
5. At infinity (kappa = 0, b and g free): r2^4 is in the ideal already in weighted degree 8 (Singular mod 32003,
   `lane/radprobe.py --fix k=0`).
6. **M = 5 (stage 13) is not enough everywhere:** with the 16 equations of groups <= 5, r2 is `[1]` at (1,1,1),
   (1,0,1), (0,1,1) and on the line b = 0, but NOT on the line g = 0, and generic lines are much slower than with
   M = 6. M = 4: not `[1]` at finite points.
7. **Blow-up chart (`lane/blowup.py`).** Every f_j lies in the ideal of S, so F_j = f_j(r2, r2 v')/r2 are polynomials
   (v' = the other deviations divided by r2). Zeros of the f_j with r2 != 0 = zeros of the F_j with r2 != 0; at r2 = 0
   the F_j are the linearisation applied to (1, v'). The ideal (F_j) is `[1]` mod p WITHOUT a Rabinowitsch variable at
   (1,1,1), (1,0,1), (1,1,0), (1,0,0), (1,2,0), (0,1,1), (0,1,0) and on the lines b = 0 and b = g; not `[1]` at
   (0,0,1) and (0,0,0) (there: r2 = 0 and b2 = .. = 0, all v' free: the linearisation degenerates) and on the line
   g = 0 at isolated b.
8. **The saturation chain reaches 1 (mod p).** Homogeneous line b = 0 (variables k, s = g, 19 unknowns), rounds of
   [reduced Groebner basis up to degree D; divide every element by the powers of k, (s,) r2 dividing it]
   (`lane/chain_modp.py`): D = 13, sat (k, s, r2): 1 after 4 rounds (bases 470, 1540, 1998, 1317 elements);
   D = 13, sat (k, r2): 1 after 6 rounds; D = 14, sat (k, s, r2): 3 rounds; D = 12: stops without 1.
   Dehomogenised (kappa = 1) Singular run with r2-divisions only: 1 at degBound 14 (`lane/r2sat.py`), the quotients
   are monomials: g t2, g t3, t2^2, i2 t2, ... then t2, t3, g^3, t4, t5, r2, then 1: so r2^3 in I on that line.

## The exact method that works (`lane/exact_chain.py`)

Per round: reduced truncated Groebner bases mod many 31-bit primes (Singular), CRT and rational reconstruction in
Python, then exact checks in characteristic 0: (a) generators reduce to 0 mod G, (b) Buchberger criterion up to
degree D (std(G) under degBound, every element reduces to 0), (c) leading monomials = those mod p. For a
weighted-homogeneous ideal with integer generators this proves <G>_d = J_d for d <= D (dimension count:
dim_Q J_d >= rank mod p = dim <G>_d >= dim J_d). Then divide by k, s, r2 and repeat. If 1 appears, (k s r2)^N is in
I^h(line): r2 = 0 on every jet over every point of the line with g != 0.
Tested: line b = 0, D = 12, round 0: 100 primes, 255 elements, coefficients up to 1368 bits, mod p and lift 48 s,
verification 47 s, VERIFIED (`scratch/lane/ec4_0_1_D12/`). D = 12 does not reach 1; D = 13 does (mod p).
Why not Singular over Q directly: std over Q with degBound 11 on the dehomogenised line did not finish in 5 min
(mod p: 1 s); the reduced basis has coefficients of 1400 bits already at D = 12.

## Dead ends (with scope)
- Homogeneous truncated std (raw system, saturation by kappa and g only): nothing divisible up to degree 14.
- Singular `lift` mod p (cofactor supports), in the brief's chart (dp) and in the weighted ring with a Rabinowitsch
  row: more than 1.4 GB / 2 GB, killed. So no pure Macaulay certificate (M112's shape) for a line was built.
- Filtered Macaulay matrix at degree 14 on the line b = 0 (`lane/mac.py`, `lane/chain.py`): 3844 x 9276 per parity,
  rank 3620; r2 g t2 etc. are NOT in its row space: Singular's inhomogeneous degBound uses degree drops (mutants),
  the pure degree is higher (not found up to 17: `scratch/lane/pure_deg_b0.log`).
- Transfer from one prime by properness ("a projective scheme empty mod p is empty over Q", equivalently: a
  homogeneous Macaulay matrix of full column rank mod p has full column rank over Q): needs a projective
  formulation. The blow-up chart removes S, but the weighted compactification has solutions at "deep infinity"
  kappa = b = g = 0 (b4, b5 and the v' free), so emptiness mod p fails there. Not pursued further.
- Rank-drop / minors by interpolation mod p for one-parameter families of line certificates: needs a single explicit
  matrix (pure certificate), which is too large here (see above).
