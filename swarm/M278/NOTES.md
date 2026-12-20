STATUS 08:36 | URGENT (unchanged, M277 has answered it): literal P5 does not contain the degree-4 radial equation; without it quadratic-first transport with shear is a surface Sigma with closed embedded non-circular members | now: waiting for the closure_scan2 rerun (integrity check), then final sync | since last: closed example on Sigma to 40 digits, nondegenerate root; (A'+3JN)_1 = 0 identically at the open ratio -1 place (no order-one obstruction); omega = -n conic with second pair fails level 4 for every shear, so on conics Sigma is the whole literal quadratic-first set (with M277 Theorem F); X85 keeps j2 | next: final sync and return

# M278 notes

Started 2026-12-20 06:56 EST. Deadline 10:56 EST.

## Log

- 07:50 `conic_shear.py`, `conic_solve.py` (X87 engine on X158's conic ring, `Sources(r, dict(j4=0))`): at lambda = n/omega = 2
  with both cubic pairs and free j2 the index-three pair vanishes (C43[6,0], C42[6,0]); after the lower pivots
  Q2[-2,0] = -(16/3) W (j2 - W (H W^2 - 1)/2), H = A v^2 + 5A + 6v, I2 = W (v + A). So j2 is solved and W is free.
  All other P5 Laurent coefficients are multiples of one polynomial F_s (from Q3[-2,0]) except G_s (Q4[-2,0]).
  Exact, internally checked. Conditional on the conic ansatz (X158 Lemma L is proved only at j2 = 0).
- Convention point found while reading X166 Sec. 2: forcing j2 = 0 from a first addition of degree j uses the radial
  force equation at degree j + 2. For j = 2 that is the beta_4 equation (solvability only; its right side reads b
  through 4). The brief's jet has beta through 3. So "quadratic first => j2 = 0" needs the solvability of the
  degree-4 radial equation as part of the notion of a fourth-order jet. To be stated in the theorem.
- 07:10 `curve.py` -> `curve.txt`, `curve_points.json`: Res_y(F_s,G_s) = A^2 (A^2-1)^2 (v^2+1) P(A,v), P irreducible over Q of
  bidegree (7,13). Real points with A>1, y=W^2>0: three branches seen on the grid 1+10^[-4,3]. Along each the
  half-turn separation z changes sign repeatedly (numerical, RK4): meeting points exist, discrete.
- 07:17 `conic_solve43.py`, `res43.py`, `points43.py`: lambda=4/3, index three, free shear. b3C = 4 W^3/243 is forced.
  Three generators F,G,J in (A,v,y). Resultants: exactly two real common points with A>1,y>0 (in a degree-58
  factor): (A,v,y) = (1.00008024386, 0.372188491660, 6.82590857371), (2.09728605032, 0.792792474799,
  0.0828398728826), j2 = 1.797..., 0.0361... Half-turn separation z = -1.2269, -0.2401: skew lines, no closure
  (numerical). The sympy Groebner call in conic_solve43.py did not finish (stopped by the time limit; not a result).
- 07:18 lambda=4 (index 1): C42[4,0], C43[3,1], Q4[4,0] give bC = 36 W^3, 12 W^3, -252 W^3/11: impossible.
  lambda=2/3 (index 3): C42[4,0] = 16 W^3/135 != 0: impossible. Both independent of j2. Other ratios admit no cubic
  pair on the conic (periodicity pi/omega of the particular C43, and degree <= 4 in k).
- 07:20 `audit_log.py`, `audit_lift.py` (X158/logarithmic.py with j2 = H n symbolic): the leading logarithmic faces
  (3), (4) of X158 Lemma L do not see j2. The order-one obstruction (5) at ratio -3/4 is unchanged (93 n^3/320).
  At ratio -1 with divergent spin: C_1 = n^2(-4H + 4P t^4 - P - 2t^4 + t^2 + 1)/(8t) and
  N_1 - 12 J n t C_1/5 = -2 i H n^3/5. With H != 0 this REQUIRES a third harmonic there instead of excluding it.
  So X158 L Sec. 4 (ratio -1) does not transfer: the reduction to the conic is open with shear. Candidate geometry
  to test: X151 J's "quadratic in a sinusoid" (spin.md (J4)) with the third harmonic and shear.
- 07:23 `circle0.py` -> `circle0.txt` (exact): n=0, circle, tau=0. Radial equation: pp=0, beta_1,beta_2,beta_3
  independent of l, j2 B10 = 0, j2 B01 = -2 pp2. Terminal rows: c_0^(m) = (m k/(m+1)) D f_m + rest without f_m,
  c_i^(m) (i>=1) without f_m. Hence all l-independent by induction. Constants: I2 = 0, B10 = 0, B01 = -6 I2 = 0,
  so pp2 = 0; 2 I4 = j2 (k^-2 + k^2 (1+sg^2)); beta_2, beta_3 solved; f_2, f_3, f_4 free constants.
- 07:25 `cross_check.py` -> `cross_check.txt`: X162's Cartesian engine (free shear + cubic kernel, as brief/cubic_shear.py),
  six raw rows evaluated with mpmath at 50 digits on three points of Gamma_3 (one per branch seen): all residuals
  < 1e-45. Second engine, numerical at sample points.
- 07:36 `closure_scan.py` (continuation along Gamma_3): component alpha runs from A->1 (v~0.371, W~1.13) to A->infinity
  (v -> -0.9516, W ~ A^-1/2); pp changes sign on it at A~1.618. The sign changes of z reported for A > 100 are NOT
  reliable (RK4 under-resolved, the bisection does not converge there). Run stopped by its time limit: unfinished.
  Reliable (4000-step RK4, c+d < 10): z(A=1.1996)=-0.298, z(A=1.3548)=+0.233 on alpha; z(1.708)=-0.030,
  z(2.259)=+0.124 on beta. So each component has meeting points.
- 07:38 `quad_shear.py` -> `quad_shear.txt` (exact): quadratic-first with FREE shear on the lambda=1 conic, P5 rows only.
  a2C = 0, V = b2C = n(1 - 2 A I2^2)/4 - j2 (X166 Sec. 4's trade of shear against the pair Q, now at P5);
  C42[0,0] solves j2 (pivot 48 A^2 (3 A W^2 v^2 - 1)); everything else is a multiple of
  F_q = (A^2-1)[4 y^2 v^2 (3 A v^2 + A - 2 v) + 2 y (4 v^2 - 1)] - 3A + 8v, y = n^2, v = I2/n.
  So Sigma = {F_q = 0} is a SURFACE. Gamma_1 = Sigma & {j2 = 0}, Gamma_0 = Sigma & {V = 0}.
- 07:42 `sigma_scan.py` -> `sigma_scan.txt`, `sigma_meets.json` (numerical): on Sigma the meeting locus z = 0 is a curve,
  the meeting angle sweeps (0, pi). It passes V = 0 between A = 1.54 and 1.60 (M185's Gamma_0 meeting, 1.569 < A < 1.570).
- 07:44 `sigma_closed.py 1.92 0.472 2 3` -> `sigma_closed_2_3.txt/.json`: A = 1.920607394135139, v = 0.472017231296819,
  W = n = 0.813577692533716, angle = 2 pi/3 to 1e-15, z = 3e-14. j2 = 0.8036056501, V = -0.7154295112, pp = 0.2516890467.
  Closes after 3 periods (|gamma(L)-gamma(0)| ~ 1e-11, Frenet frame returns; `frenet_check.py`, plain Frenet RK4).
  w_0 = 3/2. Min distance between non-neighbouring points 0.153 (diameter 2.43, min curvature radius 0.530): embedded.
  `cross_check_sigma.py` -> `cross_check_sigma.txt`: X162's six raw rows vanish there to 50 digits; b11 = c21 = e31 = e13 = 0.
  The degree-4 radial equation has resonant source amplitude 2 j2 |V| sqrt(A^2-1) = 1.885 != 0: no beta_4.
- 07:57 `closure_scan2.py` -> `closure_scan2.txt/.json` (A <= 14, 16000 RK4 steps): component alpha 12 meetings, beta 175
  (11 on its first half, the rest on the small-W half, lower accuracy). On beta: j2 = 0 at (2.05147, 1.17004, 0.22313)
  = X158's point; bC = 0 at (1.10478, 0.46401, 0.15037) = X31's a=2 point (A = 1.1047775..., J/omega = 0.4640089...,
  omega^2 = 0.0226128...). pp = 0 on alpha at A ~ 1.610 and on beta at A ~ 1.1074.
- 08:05 `result.md` written: Theorem 1 (strict jets, hypothesis (K) open), Proposition 2 (literal jets, Sigma).

## Open, in order
1. Sinusoid ansatz (X151 spin.md (J4)) with shear and cubic pairs: the only case X158 L does not exclude with shear.
2. (K) itself. 3. Interval certificate of the closed example on Sigma. See result.md Sec. 7.
- 08:06-08:14 sinusoid. `sinusoid.py` (ring T, Z, k, Di; K = (T^2-T-M)/(Mc)); levels 2,3,4 in 5 s (154 equations).
  `sinusoid_solve.py ... 3`: monomial pivots; 2 + 4 constraints in (c, M, n, I2). `sinusoid_p4.py`, `sinusoid_p4_gcd.py`:
  no common zero except c in {0, +-1}, c^2 in {-3, -9/7}; none has a real moving arc (K real quadratic in real f forces
  alpha = (1-c^2)/(cM) and c + 1/c real). `cross_check_sinusoid.py`: PASS (Q2 = 0 to 1e-47, C32/Q3 agree to 1e-44).
  Meaning: the candidate left open by the ratio -1 audit is empty already at P4, independent of cubic pairs. (K) still
  needs: 3/2 exponent exclusion with third harmonic in N, single-type argument with H, X158 L Sec. 5 with H.
- 08:17 `cross_check_43.py`: both lambda = 4/3 points polished to 50 digits; all 9 remaining engine-1 equations < 1e-45;
  X162 rows relative < 1e-49. b3C = 0.2936, 0.000392.
- 08:18 `x31_match.py`: Q3[-2,0] = (W/(3A)) H(2W, W, A, Wv) and = (2W/(15A)) H(4W/3, W, A, Wv), H = X31's third-order
  hypersurface (1c5c866f, M277 components x31). So Gamma_3 = {H = 0 at om = n/2} cut by G_s = 0.
- 08:20 `circle_pairs.py`: on constant data with free shear, 3(Q2 - Q2_0) = 2(xa + nb), C32 = C32_0 - d/2,
  5(C43 - C43_0) = 3c3 - a3, 5(C42 - C42_0) = b3 - 9 d3 (exact, X162 engine). Q2 has no shear.
- 08:21 read M277 components/classification: its list (killing, m23, x31, helical, arc, t_second, t_first) agrees with
  my strata; M277 uses plateau rows (j2 = 0) for pairs. M277's open (*) (periodic P4 particular moving => conic)
  implies my (K) for closed axes. X151 spin.md local equations: C_1 gives 4H = (2g+1)(2Pg-P-g+1), N_1 gives 0 = same on
  the particular branch -> with shear a ratio -1 divergent-spin place needs the third harmonic.
- 08:22-08:27 reproduction pass of every command in result.md Sec. 4: all rc = 0, PASS lines present.
- 08:31 `sigma_closed_hp.py` (mpmath Taylor integrator, 40 digits): Newton quadratic, residual 2e-41, closure defect
  1.6e-40, det J = -0.6156, singular values 6.27, 0.098. A = 1.920607394135041561166478321688787,
  v = 0.4720172312968257813072123537077473, n = 0.8135776925337082721107413930689633.
- 08:33 `audit_lift2.py`: at ratio -1 divergent spin with H: C_1 = 0 <=> 4H = (2g+1)(2Pg-P-g+1); then
  N_1 = -(2i/5) H n^3, A'_1 = -3 J N_1, so (A'+3JN)_1 = 0 identically. The test that kills ratio -3/4 gives nothing here.
- 08:35 `quad_shear_m1.py`: second pair + shear on the omega = -n conic: third order leaves X31's H (pair free, as
  M277 S-); level 4 top coefficients C42[4,0] = 48 om^3/5, C43[3,1] = -16 om^2/5, Q4[4,0] = 48 om^4/5: impossible.
  M277 pairs.md Theorem F: pairs of degree <= 2 on conics at literal P4 only at lambda = 1, -1 (second), -2, 2 (first).
