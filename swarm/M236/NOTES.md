STATUS 16:52 | now: done | since last: check.sh PASS on 15c8675 (check.txt); exists_meridianLabel proved with no sorry, so ZeroHessianMoments_witness is now proved; result.md written | next: none

## Route
- Planar coordinates x = R - 1 = sqrt t - 1, y = z (X154 (88) at k = 2): `IsPlanarLabel U v`,
  `(1+x)(Psi_xx+Psi_yy) - Psi_x = 16 (1+x)^3 v`, Psi = v^2. `IsPlanarLabel.meridian`: f(t,z) = v(sqrt t - 1, z)
  gives all fields of IsMeridianLabel (proved).
- Coefficients in zeta^a zetabar^b (zeta = x + i y): `resid c a b` is the coefficient of the PDE residual;
  `coef = e0 + wcoef` defined degree by degree (`trunc`), `resid_coef : resid coef a b = 0`, `coef_symm`, `coef_low` (proved).
- Convergence (proved, MeridianLabelBound): |w a b| <= A B^(a+b) Cat_a Cat_b, B = 10^5, A = 40/B^3,
  by strong induction using the Catalan convolution; hence |coef a b| <= (1+A)(4B)^(a+b).
- Evaluation (proved, MeridianLabelCalculus + MeridianLabelExists): complex arrays d, ser d p = sum d a b zeta^a zetabar^b;
  IsGeo R d (|d a b| <= K (a+1)^k R^a (b+1)^k R^b) is closed under d/dzeta, d/dzetabar, products (cmulC); termwise
  derivative (hasFDerivAt_tsum_of_isPreconnected), fderiv (ser d) p u = ser (dser u d) p, contDiffOn_ser, ser_mul
  (Cauchy product over the antidiagonal of N x N), hasSum_shC (multiplication by zeta^a zetabar^b), im_ser_real
  (symmetric real arrays give real series), fderiv2_re_ser. `series_identity` turns the vanishing coefficient
  array `Zarr` (= resid, `resid_eq_Zarr`) into the PDE on the ball of radius 1/(4 max M 1).
- scripts/complex_rec.py checks the recurrence in exact arithmetic (degree 8): identity, symmetry, real, PDE residual 0.
