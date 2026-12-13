STATUS 17:07 | now: final state; result.md complete with Theorems A, B, B', B'', B''', R, C, D, E, F | since last: re-checked Theorem R step by step, added checks/rational_data_check (PASS), a remark for data meromorphic on the punctured plane, and a caveat that many-sheeted data (X145 covers with d >= 2) are outside the class as defined | next: nothing is running; a referee should read B''' and R first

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
- 15:45-15:58 result.md.  15:58 sync (c2b2099).
- 16:01 checks/lemma_checks (PASS).  16:02-16:20 Theorem B' (below), checks/mixed_case_check (PASS), result.md s3.1.
  16:19, 16:24 syncs.  16:28-16:33 Theorem B'' (finite spectra), looked up facts c88d7cfc and fed719ab.  16:32 sync.
  16:34-16:46 Theorem B''' (profiles with a pole), checks/pole_check (PASS).
- 16:49-17:00 Theorem R (rational data, result.md s3.3).  16:56 read swarm/X145/review/rational.md (referee's CLAIM
  for one torus with rational h, g; fact fed719ab): it is stronger than R and would imply it; R is another route.
  I had looked at fed719ab at 16:30 but had not opened that file.
- 17:00-17:07 re-read Theorem R and s3.1 (Lemma B1, B'), check rational_data_check (PASS), remark and caveat, syncs.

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
3b. [s3.1] Theorem B' (same class).  Tools: (3.3) d_chi A = -d_u c; Lemma B1: an open set of fibres crosses each of
   the two nested tori at an entering and a leaving point, inside T_2, all four points with the same zeta and the
   same potential; u_sigma has opposite signs at the entering and the leaving line.
   (a) one torus, M = 0 (|B| a function of the potential on the torus): two lines over one level curve with the same
   profile -> A independent of chi -> c = c(chi) -> a = bh(chi)/(D(u)+y(chi)) -> Liouville -> bh constant.  So no QS
   torus with M = 0 in this class (single-torus statement; part of the open fact fed719ab).
   (b) two nested tori, each R-type or T-type with M != 0: third divided difference of (3.1) over the four lines; a
   Fourier frequency present on one torus only forces k+ - k- constant in u, but its u-derivative is
   k'(s+)/u_s(s+) - k'(s-)/u_s(s-) != 0.  So the spectra coincide.
   (c) hence no (R,T) pair at all; with Theorem B: in a nonsymmetric field of the class a QS pair is two T-type tori
   with M1 M2 != 0 and equal spectra.
3c. [s3.1] Theorem B'' (finite spectra).  Two tori give a(u,chi) by Lagrange interpolation in the label as a
   combination of three profile translates.  If the profiles of |B|^-2 are trigonometric polynomials, so is a(u,.);
   Lemma B2: the Liouville equation a Lap a - |grad a|^2 + 2 a^3 = 0 has top coefficient 2 a_N^3, so a = a(u); then
   F = log(zeta)/k after a rotation (C7 s3) and fact c88d7cfc (X145, ACCEPTED, rank test, d = 1) gives the azimuthal
   field.
3d. [s3.2] Theorem B''' (profiles with a pole).  Two T-type tori, M1 M2 != 0, profiles f, h of |B|^-2 meromorphic near
   the real axis, one pole: impossible.  Steps: (0) four lines at every common regular value of u on C_1, C_2;
   (1) poles of the four translates in (3.2) cancel only across the tori: k_2^s = k_1^+ + e, k_2^-s = k_1^- + e';
   (2) principal parts cancel -> lambda ratios constant; (3) labels rigid; (4) h = +-R0 f(. - e) + const and the
   labels are concentric, X = R0 de; (5) a = mu(u) [A(chi+k^+) + A(chi+k^-)], mu = 1/((R0 +- 1) de^2);
   (6) Liouville at a pole: order 2, mu c = -(1 + k'^2), so k^+- = kbar +- K(u); (7) residue terms: K'' = 0;
   (8) separated Liouville equation: kappa^2 = 1; (9) so k_sigma^2 = u_sigma^2 on the closure of {u_sigma != 0},
   which contains a critical point of u on C_1, where k_sigma = 0: contradiction with M1 != 0.
   Corollary: with B, B', B'': no two QS tori with |B|^2 rational in e^(i eta) in a nonsymmetric field of the class.
   OPEN in this class: two T-type tori, M1 M2 != 0, transcendental profiles (entire non-polynomial, or non-polar
   singularities).  Remark: steps 5-8 single out a = A(chi+u) + A(chi-u), A a lemniscatic p-function (sphero-conical
   coordinates); only the turning points kill it.
3e. [s3.3] Theorem R (rational data: zeta = Z(z), g = g~(z), z = exp(2 pi F / T0), Z and g~ rational; the rational
   case of fact fed719ab).  Two nested QS tori of one filling force B = a grad(phi); no hypothesis on the profiles.
   Proof: (al) for real u, a(u,.) is a rational function of t = exp(i c0 chi) of bounded degree; (be) for fixed u,
   Re E, Im E, d_chi kappa are rational in t, so a profile continues along paths off a discrete set and its
   singular points on the boundary of its maximal strip are isolated.  Case I, both profiles entire: a(u,.) is
   entire and rational in t, so a trigonometric polynomial, Lemma B2, rest of B''.  Case II: steps 0-2 of B''' with
   'singular point' for 'pole' (step 2: if the ratio took two values, h and then f would extend), steps 3-5
   unchanged, then A(chi+k^+) = a/mu - A(chi+k^-) is meromorphic by (al), so every singular point is a pole, and
   B''' applies.  By hand only.  NOT new as a statement if the X145 referee's proposal
   (swarm/X145/review/rational.md, CLAIM, single torus, moving pole) is accepted; R does not use it.
   Remark: Case II needs only Z, g~ meromorphic on C minus 0; for such data a QS pair must have entire profiles.
   Caveat: the class as defined has g single-valued in zeta ((zeta,t) a global chart); X145's covers N(z^d).x = g(z),
   d >= 2, g not a function of z^d, are outside it.  The proofs use one fibre segment at a time and should extend;
   not checked.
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
- checks/mixed_case_check.py -> .txt : sympy, exact: eleven identities used in Theorems B', B'' (and in the
  alternative K1 = 0 route for one R-type torus), including (3.3) against C7's closed kappa for F = log zeta and the
  top coefficient of Lemma B2 for N = 1, 2, 3.  PASS.
  Identities only; the geometric Lemma B1 is by hand.
- checks/pole_check.py -> .txt : sympy, exact: six identities for Theorem B''' (weights, pole orders, t^-6 and t^-5
  coefficients at both poles, separated form and its mixed derivatives, symmetric quadratic).  PASS.
- checks/lemma_checks.py -> .txt : (3,2) coefficients exact (sympy) PASS; Lemma F means on the X144 waveform 1e-15;
  Lemma E multiplier by finite differences, relative error <= 2.3e-9.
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

- 17:02 (run) checks/rational_data_check.py -> .txt (sympy, 50 digits at sample points; part 3 exact): formula (alpha) of
  Theorem R for a sample rational Z, Liouville equation for it at real and complex chi, and the special solution
  a = P(chi+u) + P(chi-u), P'^2 = -2 P^3 + 2 c2 P (identity gives -4 c3).  PASS.  Checks formulas, not the argument.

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
- FIRST: have Theorems B''' and R (result.md s3.2, s3.3) refereed; they were written last.  R depends on B'' and
  B'''.  Compare R with swarm/X145/review/rational.md (single torus, stronger, CLAIM).  Then write out the sketch in result.md
  s9.4 for profiles with non-polar isolated singularities (steps 1-5 with 'singular point' for 'pole'; then the
  general solution of the Liouville equation shows that a singularity of a(u,.) moving horizontally with u is a
  pole unless zeta has a curve of singular points).  Then entire transcendental profiles: need a growth argument.
- Prove or refute system (5.1) for d = 1 (exact elimination for (3,3), (4,2)); non-rational data.
- Second order at the rapid-spin seed.
- Harmonic-morphism class: two T-type tori with M1 M2 != 0 (a = three translates of the profiles, Liouville,
  (3.3), Laplace c = -2 a c); one R-type torus (reduction |B|^-2 = K2 + 2 K1 x + a (x^2 - de^2); K1 = 0 is closed
  modulo X145, K1 != 0 open) or via a third fibre intersection; one T-type torus with M != 0.
