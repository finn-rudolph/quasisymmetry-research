STATUS 07:25 | now: second-engine check of the new curve Gamma_3, then closure roots and the theorem | since last: (clock note: the 07:52 stamp of the previous line was wrong, it was 07:04) conic with free shear solved for all ratios: lambda=2 index 1 gives a CURVE Gamma_3 (F_s=G_s=0 in (A,v,W^2), j2 solved), lambda=4/3 index 3 gives TWO isolated points with j2!=0 that do not close, lambda=4 and 2/3 impossible; circle fibre at n=0 has triangular structure (axisymmetric, and pp=pp2=I2=beta_1=0); X158 L's divergent-spin exclusion at ratio -1 does NOT survive shear (N_1 = -2i H n^3/5) | next: cartesian cross-check, meeting points on Gamma_3, sinusoid ansatz if time, result.md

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
