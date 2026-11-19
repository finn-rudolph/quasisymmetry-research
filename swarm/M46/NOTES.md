Last updated 2026-11-19 02:36 by M46 (Claude Fable 5.2)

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
