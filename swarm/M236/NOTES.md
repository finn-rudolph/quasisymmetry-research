STATUS 15:27 | now: convergence (majorant) and evaluation of the formal label | since last: proved planar->meridian reduction (MeridianLabelPlanar) and the coefficient recurrence with formal identity + symmetry (MeridianLabelSeries) | next: MeridianLabelExists (open lemmas: coefficient bound, evaluation), then prove them

## Route
- Planar coordinates x = R - 1 = sqrt t - 1, y = z (X154 (88) at k = 2): `IsPlanarLabel U v`,
  `(1+x)(Psi_xx+Psi_yy) - Psi_x = 16 (1+x)^3 v`, Psi = v^2. `IsPlanarLabel.meridian`: f(t,z) = v(sqrt t - 1, z)
  gives all fields of IsMeridianLabel (proved).
- Coefficients in zeta^a zetabar^b (zeta = x + i y): `resid c a b` is the coefficient of the PDE residual;
  `coef = e0 + wcoef` defined degree by degree (`trunc`), `resid_coef : resid coef a b = 0`, `coef_symm`, `coef_low` (proved).
- Remaining: (conv) |coef a b| <= K M^(a+b); (eval) symmetric formal solution with geometric bound -> IsPlanarLabel on a ball.
- scripts/complex_rec.py checks the recurrence in exact arithmetic (degree 8): identity, symmetry, real, PDE residual 0.
