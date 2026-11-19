Last updated 2026-11-19 02:48 by M46 (Claude Fable 5.2)

# M46 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (02:36): started 02:25. Reading done (rules, brief, PRIOR_ART, M42, M43, CORE10, STATUS, K-entries). Gate A next.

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
