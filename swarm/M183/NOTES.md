STATUS 15:59 | now: result.md is written (outcome 3); using the remaining time on the rational d=1 case of the two-circle conjecture | since last: wrote result.md with Prop A, Theorem B, Lemmas C1-C2, Theorem D, Lemmas E-F, the (3,2) hand exclusion; regraded all own statements as CLAIM | next: final sync by 17:40 at the latest

# M183 notes

Problem: Question 2.b, two distinct angular-QS flux tori in one smooth nonsymmetric MHS field. Angle taken: closed-line
constant-pressure (force-free and vacuum) fields in the line-time chart, where the Boozer angles of a torus are explicit
and the filling is free. Inside it: (i) the harmonic-morphism (Baird-Wood, C7) vacuum class, where 1/|B|^2 is quadratic in
the line label along a level curve; (ii) the first-order problem at the rapid-spin seed of X144, which is the question
whether a complex harmonic function on the disk can have constant modulus on two concentric circles.

Everything is in result.md. All statements are CLAIM (own proofs, not refereed).

## Log
- 13:59 start. Read rules/LANE.md, COMMON.md, BRIEF.md, first_test.md, BRIEF_NOTES.md, OPEN_QUESTIONS.md.
- 14:00-14:20 read X140 REVIEW (verdicts 13-14), M180 REVIEW, X142 REVIEW, X144 transverse.md, X141 proof, X148 REVIEW,
  C7 harmonic_morphism_class.md, facts c88d7cfc fed719ab 91e264cc caa0259d 3c2a0e8c 5a3f3149 edee85c6.
- 14:20-15:10 hand derivations; three badly posed searches (below).
- 15:11 INBOX read (X167 filled QA interval accepted; two isolated tori, in particular vacuum, stay open). Not used.
- 15:13 first sync (bbb4f71). 15:15-15:45 rational two-circle theorem, checks, fixed-radius searches. 15:47 sync (878b165).
- 15:45-15:58 result.md.

## Results (all CLAIM; file result.md, section in brackets)
1. [s1] Prop A: in a one-turn closed-line constant-pressure field, phi_B = 2 pi (tau + f)/T0, theta_B = iota phi_B + alpha,
   f' = beta_sigma - I alpha'.  S_C is angular QS in some filling iff C is a candidate: R-type (F tau-independent,
   nonconstant on C) or T-type (F = b(tau + k(sigma)), helicity (j, j iota - n)/gcd from the period T0/n of b and the
   winding j of k, sign condition nu (k' - beta_sigma)/(M G + N I) > 0).  Any finite nested family of candidates is
   realised by one filling.  Reproduces X144 s5 (hand check).
2. [s2] Lemma C1 (winding l M of the time harmonics on a T-candidate), Lemma C2 (reflection-closed fields: T-candidates
   have M = 0), first_test s4 verified under an added hypothesis (S_eps compared with S_0 in H_1, e.g. C^1 convergence).
3. [s3] Theorem B: harmonic-morphism class, two nested tori with |B| constant on lines force B = a grad(phi).  Proof:
   fibre through a point of S_1 meets S_1 u S_2 three times -> three labels over one level curve -> Vandermonde ->
   B.grad|B| = 0 on an open set -> fact edee85c6.  Stops at the four-point relation (3.2) for mixed and T-T pairs.
4. [s4] First-order reduction at the rapid-spin seed: QS torus at first order <=> |F_1| constant nonzero on a circle,
   F_1 = P + conj(N) harmonic, P'(0) = sigma/(2 nu) != 0; winding w <-> helicity (w, m(w-1))/gcd(w,m).
5. [s5] Two-circle problem.  Theorem D (rational data): d != 0; sign w = sign d; same winding on both circles;
   k = r^|w|; d >= 2 forces P'(0) = 0; e >= d+1.  Hence X144's waveform (d=1, w=-1) has no second circle, and rational
   first-order data give version (C) only.  d = 1: system (5.1) Lam(al_i) = 1, Lam(be_j) = r^(-2w), which implies s_1 = 0.
   (3,2) excluded by hand.  Lemma E: monomials locally rigid (inverse function theorem in exponentially weighted
   Wiener spaces).  Lemma F: sum (j-w)(r^(2|j|) - r^(2w)) |u_j|^2 = 0 when both windings equal w >= 1.
   OPEN: rational d = +-1 in general, and non-rational data.

## Runs (all via swarm/sw run; float64 unless stated)
- checks/rational_reduction_check.py -> .txt : mpmath 40 digits, 12 random rational data, identity checks behind
  Theorem D.  PASS.
- checks/two_circle_real.py 300 -> .txt : d = 0 real class, 10 (a,e), 4 radii: 0 admissible roots (as Theorem D.1 says).
- checks/two_circle_d1_fixed_r.py 300 -> .txt : d = 1 real class, 12 (a,e), 5 radii: 0 admissible roots.
- checks/two_circle_odd.py 300 -> .txt : d = 1 odd real class, 10 (a',e'), 5 radii: 0 admissible roots; X144 waveform
  sanity line.
  These three are exploration: no root found proves nothing.
- Removed, not evidence: two_circle.py 0.6 (STOPPED by the 900 s limit, no output: unfinished); two_circle_rational.py
  300 and two_circle_pole_inf.py 200 (bounded least squares in the complex class with r unknown: no minimiser passed
  the admissibility filter, one spurious near-monomial "root" with spread 4.9e-06); these three are in commit bbb4f71.
  two_circle_d1.py 500 (real d=1 class with r unknown and the redundant equation s_1 = 0: 0 admissible roots in 12
  cases; superseded by the fixed-r version, never committed).

## Dead ends (reason)
- Discrete symmetry mapping a torus to a nested one: isometries (volume), homotheties (length of the core class).
- Congruent-sections ansatz in the line-time chart: forces a one-parameter group.
- Homogeneous degree-0 potentials; Kerr congruence with a perpendicular azimuthal potential: no candidates (hand).
- Maximum-principle or sign arguments on line space: X142's first-order two-trace solutions exist.
- Weak QS at constant pressure: function of three variables, more overdetermined.
- Planar-poloidal class with axisymmetric total pressure: heuristic unique-continuation obstruction, not pursued.
- Two-circle conjecture for d = 1: residue identities are all consistent (they give s_1 = 0); reproducing-kernel
  positivity gives only e >= 1, w >= 1; coefficient comparison works for (3,2) only because one term cancels at a = 3.
- Serrin-type limit r -> 1 (|ell|^2 = w sum P_beta, |ell + w|^2 = w (d + sum P_alpha)): no contradiction found in general.

## Next (if continued)
- Prove or refute system (5.1) for d = 1 (exact elimination for (3,3), (4,2)); non-rational data.
- Second order at the rapid-spin seed; (3.2) with one-harmonic profiles; single resonant torus in the
  harmonic-morphism class via a third fibre intersection.
