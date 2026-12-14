STATUS 15:55 | now: evaluation of the formal label (MeridianLabelCalculus: series calculus) | since last: proved convergence (Catalan majorant, MeridianLabelBound), assembled exists_meridianLabel from one open lemma isPlanarLabel_of_formal, proved termwise differentiation + smoothness of double series | next: Cauchy product, reality, shifts, then prove isPlanarLabel_of_formal

## Route
- Planar coordinates x = R - 1 = sqrt t - 1, y = z (X154 (88) at k = 2): `IsPlanarLabel U v`,
  `(1+x)(Psi_xx+Psi_yy) - Psi_x = 16 (1+x)^3 v`, Psi = v^2. `IsPlanarLabel.meridian`: f(t,z) = v(sqrt t - 1, z)
  gives all fields of IsMeridianLabel (proved).
- Coefficients in zeta^a zetabar^b (zeta = x + i y): `resid c a b` is the coefficient of the PDE residual;
  `coef = e0 + wcoef` defined degree by degree (`trunc`), `resid_coef : resid coef a b = 0`, `coef_symm`, `coef_low` (proved).
- Convergence (proved, MeridianLabelBound): |w a b| <= A B^(a+b) Cat_a Cat_b, B = 10^5, A = 40/B^3,
  by strong induction using the Catalan convolution; hence |coef a b| <= (1+A)(4B)^(a+b).
- Evaluation (in progress, MeridianLabelCalculus): complex arrays d, ser d p = sum d a b zeta^a zetabar^b;
  IsGeo R d (|d a b| <= K (a+1)^k R^a (b+1)^k R^b) is closed under d/dzeta, d/dzetabar; termwise
  derivative (hasFDerivAt_tsum_of_isPreconnected), fderiv (ser d) p u = ser (dser u d) p, contDiffOn_ser.
- scripts/complex_rec.py checks the recurrence in exact arithmetic (degree 8): identity, symmetry, real, PDE residual 0.
