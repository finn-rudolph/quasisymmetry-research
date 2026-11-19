Last updated 2026-11-19 03:46 by M46 (Claude Fable 5.2)

# M46 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (03:46, FINAL): theorem.md and result.md are final. Gate A done, Gate B passed (exact, all (h0,g0) on the plane); over p0 only O* is uncleared; remaining condition (O): L(O*(p)) >= 17 generic (CLAIM: p0 + 46 sample points). (b10) NOT proved.

## Plan (brief order; my additions marked +)
- Gate A: persistence of C2, C4, C6 (interpolate at rational p, verify on the 19 symbolic B-tops); rank-4 variant of
  Lemma 3 at C3, C4; stage-10 first residual along C1; exact list of uncleared points over p0.
- + Idea "Lemma M" (multiplicity criterion, to be written in theorem.md if it survives the tests): at a boundary point z
  over p0 slice by a hypersurface l(S) = l(z) + c. If mu0 := dim O_{(0,z)}/(Phi_1..19(p0), l - l(z)) is finite and for
  generic (p, c) near (p0, 0) the persistent boundary curves meet the slice in >= mu0 points near z, then no point of X
  is near (p0, z). Proof: upper semicontinuity of the fibre length of a finite map. Uniformity in p is then free; the
  whole content is ONE local computation at p0 per special point (Singular, local ordering) + persistence of curves.
  It contains Lemma 3 (mu0 = 1) and the rank-4 variant (no slice, mu0 = 1). It FAILS (inconclusive) where the fibre
  scheme V(Phi(p0)) has an embedded point at z (then sigma not in I + (l)); M42's rounds suggest this at O*, C1 n C5.
- Gate B: z5 on the line (1,-2,s0): the local equations must show the escape sigma ~ (s0-h0)^2 at s0 = h0.
- Then O*, z_axis, z6, C1 n C5.

## Facts read off the prior-art outputs (scratch, to be re-verified here)
- Joint homogeneity conjecture: the B-tops look homogeneous of total degree in ALL 8 variables (weights 1); then chart
  coordinates (S1,S2,N3,I2) of boundary components are homogeneous in p of degrees (-1,-3,-2,-1). To verify.
- C4 guess from 5 points: S1 + I2 = 4/(2 h0 - g0), N3 = (S1+I2)^2/3; at h0=1,g0=-2: (S1,S2,N3,I2) =
  (10-4 s0, 8 s0-15, 1/3, 4 s0-9); C4 = C3 at (1,-2,2) (collision explains the "C4 anomaly").
- C2 depends on (h0,g0) only; its chart curve is a CUSPIDAL cubic with cusp at z5 (checked by hand at h0=1,g0=-2).
- Through O* (chart nr2=1): C5, C6, C2, one smooth branch each (hand check at p0).

## Log
- 02:40 `m46lib.py` (loader of the cluster core; compact cache runs/core10_compact.pkl.out, not in git), `basic.py`:
  EXACT: all 19 B-tops are jointly homogeneous in (h0,g0,s0,s1,s2,nr2,nr3,ni2) (weights 1; joint degrees 8,10,6,8,12,
  12,14,9,10,12,11,11,12,8,7,14,12,15,12); layer k has joint degrees top-k, top-k+2, ..., top+k. All 19 x-supports at
  p0 equal the generic ones (no coefficient polynomial vanishes at p0); B-degrees 7,9,6,8,10,9,11,8,8,10,10,9,9,7,6,11,10,12,10.
- 02:50 `locmult.py` (Singular, ds ordering, char 0) and `dualmult.py` (second engine: truncated Macaulay dual spaces,
  ranks mod 2^31-1, rigorous UPPER bounds over Q for the local length). Slice l = y1+2y2+3y3+5y4 through the point,
  chart nr2 = 1, p0, all 19 rows (same numbers with the 5 stage-9 rows unless said):
    z5      : mu0 = 2 (Singular exact; dual u_e = 2 for e = 1..7), boundary slice muB = 2, sigma in I+(l). m = 2 (cusp).
    z_axis  : mu0 = 2 = muB; only C5 passes (m = 1): EMBEDDED point of the boundary scheme, first order (rank[L1|J0] = 3).
    O*      : mu0 = 8 (stage 9 alone: 9), muB = 4, m = 3 (C5, C6, C2): embedded, profile u_e = 1,3,5,7,8,8,8.
  Same slice lengths (8 at O*(p), 2 at z_axis) at p = (3,5,7), (2/3,-7/5,11/4), (1,-2,1), (-5/2,9,1/3): the embedded
  structure looks generic in p (then no escape; proof needs a symbolic lower bound of the length at generic p).
- 02:55 `decomp.py`: minAssGTZ of the stage-9 B-tops at 32 points (1, g0, s0) running in the background (25-30 s each;
  outputs runs/decomp/9_*.txt) for the interpolation of C2, C4, C6.
- 03:25 `reduce3.py` (reduction to the smooth germ cut out by r pivot rows, Hilbert function by dual spaces mod P):
  O* at p0, 19 rows, pivots rows 0,2 / vars y1,y3: h_I = 1,3,5,7,7,6,6,3,3,3,...; reduced curve (3 branches in a smooth
  surface) has 1,2,3,3,...: L(O*; p0) := length(c/I) = 17 (c = ideal of the reduced boundary curve germ).
  Unsliced Singular std (ds) of the 19 rows is too slow even mod 32003 (> 300 s): use reduce3/dualmult instead.
- 03:35 PERSISTENCE, EXACT for all p (`families.py`, `persist.py` flint from the full core, `persist_sing.py`
  Singular from the cluster summary file; negative control fails as it must). Chart nr2 = 1, (S1, S2, N3, I2):
    C2(t) = ( -4(g0 t^2 - g0 + 8 h0 t^2)/(g0 h0), -8 (t-1)^2 (3 g0 t^2 - 2 g0 t - g0 + 16 h0 t^2)/(g0 h0^3),
              4 (t-1)^2 (2t+1)/(3 h0^2), 2 (g0 t^2 - g0 + 16 h0 t^2)/(g0 h0) ): a rational cuspidal cubic, independent
              of s0; cusp z5 at t = 0, O* at t = 1 (C2 is tangent to {S2 = N3 = 0} there).
    C6: N3 = 0, S1 = A + c I2, S2 = D + E I2 + G I2^2 with den = 48 s0 - g0 - 16 h0, A = -32/den,
        c = -2(24 s0 - g0 - 8 h0)/den, D = 102400/(g0 den^2), E = -128(41 g0 + 432 s0 - 144 h0)/(g0 den^2),
        G = 64(g0 + 27 s0 - 9 h0)/den^2 (h0 = 1 normalisation; families.py homogenises). C6 passes through O*(p).
    C4 = ( -8(5 g0 - 10 h0 + 8 s0)/(g0-2h0)^2, 64(15 g0 - 30 h0 + 32 s0)/(g0-2h0)^4, 16/(3 (g0-2h0)^2),
           4(9 g0 - 18 h0 + 16 s0)/(g0-2h0)^2 ); goes to infinity of the chart on the drop plane g0 = 2 h0;
           C4 = C3 exactly on g0 - 2 h0 + 2 s0 = 0 (this is the "C4 anomaly at (1,-2,2)").
    C3 = z5 with h0 -> s0 (prior-art), C5, C1 (M42). Fits from 48 minAssGTZ runs at (1, g0, s0) (`decomp.py`,
    `fitdata.py`, `fit.py`; runs/decomp/).
- Theory (to be written in theorem.md): Lemma R (full rank): z on a persistent boundary family of dimension d (0 or 1)
  and rank [L1 | J0](p0; z) = 5 - d  =>  no point of X near (p0, z) (IFT).  Lemma E (embedded length): c(p) = ideal
  of the persistent reduced boundary curve germ at a persistent point z(p), L(p) = length(c(p)/I(p)) at z(p). If
  L(p0) < infinity and L(p) >= L(p0) for generic p, then no point of X near (p0, z(p0)). Proof: M = C/I is a finite
  module over the parameters near (p0, z); fibre length upper semicontinuous; an affine point adds >= 1.
  So (b10) needs only: L constant at the finitely many points where rank < 4. z5: L(p0) = 0 (mu0 = 2 = m): cleared.
- 04:05 `survey.py` (EXACT over Q, fmpq_poly; gcd of all 58140 4x4 minors of the 19 x 6 matrix A = [l1 | Jac(tops)]
  in cone coordinates along each parametrised curve): over p0 with all 19 rows rank A < 4 ONLY at
  z_axis (rank A 3, J0 2), O* (2, 2), z5 (3, 2), C1 n C5 (2, 2), z6 (3, 2).  C1 generic, Qinf = [0:1:0:0:0], z2 = C2 n
  {nr2 = 0}: rank 4.  C3, C4: rank A = 5.  (gcds: C5: t (t+16)^6, C6: (t+16)^6, C2: t^3 (t-1)^6, C1: (2t-1)^2.)
  `decomp.py all 1,-2,3/2`: V(19 B-tops at p0) = exactly C1..C6 (Singular minAssGTZ over Q, 1.8 s; same six with 5 rows).
- 04:15 Hilbert functions at p0, 19 rows (`reduce3.py ... auto auto`; rigorous via exact rank A, u_2 mod P in 5
  variables (`dualmult.py --noslice`: u_2 = 4, 4, 6, 5 at z_axis, z6, C1nC5, z5) and Macaulay's bound):
    z_axis 1,2,1,1,.. (L = 1);  z6 1,2,1,1,.. (L = 1);  C1 n C5 1,3,2,2,.. (L = 1);  z5 1,2,2,.. (L = 0);
    O* 1,3,5,7,7,6,6,3,3,.. (L = 17 = 2 boundary + 15 = colength of I : sigma).
- 04:25 `symrank.py` (flint, bordered minors) + `symrank_sing.py` (Singular over Q(h0,g0,s0)): EXACT generic ranks of
  A at the persistent points: z_axis 3, z6 3, C1nC5 2, O* 2, z5 3, C3 5, C4 5 (J0: 2,2,2,2,2,4,4).  Hence rank A <= 3
  (z_axis, z6), <= 2 (C1nC5) for ALL p: L(p) >= 1 there, = L(p0): Lemma E clears z_axis, z6, C1 n C5.
  Non-zero minors (their zero sets are where the local structure can change):
    z5:  (h0 - s0)(2 h0 + s0)(16 h0 + g0) g0^2 s0^5 h0^15      <- the drop planes h0 = s0 and 2h0 + s0 = 0 appear
    C3:  (2h0 - g0 - 2s0)(sextic)(h0 - s0)^3 h0^12 s0^19;   C4: (2h0 - g0 - 2s0)(18h0 - 9g0 - 16s0)(sextic)(2h0 - g0)^4 ...
    z_axis: s0 g0 (3h0 - 52 s0) h0^5;  z6: s0^6 h0^6 g0^8 (16h0 + g0 - 48 s0)^8;  C1nC5: (4h0 - g0) h0^3 g0^4 s0^6;
    O*: (16h0 + g0)(96h0 - 11g0) s0^2 h0^3 g0^7.
- 04:35 GATE B PASSED (`gateB.py`, exact): on p = (1,-2,1+d), sigma = d^2 s, S = z5 + d Y: the leading system of
  the 5 stage-9 rows (rank of the d-linear level = 1; 1 linear + 4 quadratic equations) has exactly: the tangent line
  of the cusp (s = 0), the point C3 (s = 0, Y = (-4,-24,-8/3,2)) and ONE simple point with s != 0:
  s = 11/24, Y = (1,-6,-11/9,-11/6): the escaping branch sigma = (11/24) d^2 + O(d^3) (M43's numerics: 0.458).
  With all 19 rows the escaping part is empty (ideal 1).  Other points of the plane h0 = s0 (h0 = 1):
  s* = (9 g0 - 4)/(24 g0) at g0 = 3, 5, -1, 1/2, -7, 7 (and 37/1920 at (2,5)); fit s* = (9g0 - 4h0)/(24 g0 h0^4).
- 04:40 O*(p) at p = (3,5,7), (2/3,-7/5,11/4), (-5/2,9,1/3), (7/3,-11/5,13/7), (5,3,-4), (1,-2,1): the same Hilbert
  function 1,3,5,7,7,6,6,3,3 (L = 17) as at p0 (mod P): L looks generically constant. A PROOF needs 17 dual
  functionals (or sigma^N u in I) rational in p: not done.
- 05:10 `tk.py`: normal jets along C5 at O*: T_k = length(P5/(I + P5^k)) = 6, 13, 19, 24, 27 (k = 2..6) at p0, (3,5,7),
  (2/3,-7/5,11/4); L >= T_k - 2(k-1) = 4, 9, 13, 16, 17. So (O) <=> T_6(generic) >= 27.
- 05:50 second engines: `survey_sing.py` (Singular) reproduces the survey exactly (after fixing two bugs of MY check
  script: `(1)/2` integer division, and independent content removal of the two layers of a row; the flint survey
  was right). `symrank_sing.py` reproduces the generic ranks.
- 06:10 Gate B at points with h0 != 1: s* = 5/648 at (3,-2), 35/1152 at (-2,3), 14/3 at (1/2,1): fit
  s* = (9 g0 - 4 h0)/(24 g0 h0^4) confirmed at 11 points.
- 06:20 `gradings.py`: the full 19 polynomials have NO scaling symmetry (three genuine parameters); the B-tops have a
  2-dimensional grading space.
- 06:40 `ostar_gen.py`: Singular over Q(h0,g0,s0), local std of the 19 rows at O*(p) truncated at degree 2: no answer
  in 240 s. DEAD locally: the function-field route for (O).
- 06:45 `ostar_census.py 40`: Hilbert function at O*(p) at 40 random rational p (running; runs/ostar_census.txt).

- 07:05 Positive control of Lemma E (`reduce3.py`): stage-9 rows at z5: L = 0 at p0 and (1,-2,101/100); L = 2 at
  (1,-2,1) (C3 + the escaping solution merge); 19 rows at (1,-2,1): L = 1. Singular (char 0) slice lengths: z_axis 2,
  z6 2, C1 n C5 3 (= multiplicity + L).
- 07:20 `gateB_sym.py`: the escape branch s* = (9g - 4h)/(24 g h^4), Y* = (-(5g+16h)/(3gh^2), -(34g+32h)/(3gh^4),
  -11/(9h^3), (5g+32h)/(6gh^2)) solves the leading system identically in (h, g): Gate B exact on the whole plane.
- 07:25 `ostar_census.py`: 40 random rational p: Hilbert function at O*(p) = 1,3,5,7,7,6,6,3,3,3 at every one.

## Dead ends (with reason)
- Slice-multiplicity criterion (mu0 = multiplicity of the reduced curve): fails at embedded points; use Lemma E.
- Unsliced Singular std in ds of the 19 rows (char 0 and mod p): too slow; use dualmult/reduce3.
- (O) by brute force (bordered minors / function field): size (theorem.md Sec. 6, result.md).

## Next steps (for a successor)
- Prove (O): see result.md "Open ends" 1 (three routes). Everything else of (b10) is in theorem.md.
- Optional: Gate B with (h0, g0) symbolic; an engine other than Singular for the completeness of the six components.
