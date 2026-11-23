Last updated 2026-11-22 20:38 by X41 (Codex), independent assistant

# Independent full-incidence chart checks at all constructed lifts

`check_modular_chart.py` independently verifies the stored chart
certificates using Singular arithmetic, with no Groebner calculation.
Both primes passed:65521 in36.13seconds and65519 in43.48seconds,
at less than26MB peak RSS. Manifests and all source/input/log hashes
are in `runs/check_modular_chart_p65521.json` and the corresponding
p65519 JSON. Every generated file is smaller than2MB.

In the already checked degree806 algebra F_p[t]/P, the checker verifies
all four identities defining the weighted coordinates:

    r*H=1,                  z*H^2*t=1,
    A*H^3*t=X,              B*H^5*t^2=Y.

These agree with h=H(t)g, a2=X(t)g, a3=Y(t)g, g^2=t and the exact
weighted chart r=g/h,z=h^-2,A=a2/h^3,B=a3/h^5. Every stored coefficient
inverse has its unreduced identity Element*Inverse+P*Cofactor=1
checked. The elements for H,t and the original scaled guard are
independently matched to their formulas. All691 coefficients of the
source K have p-unit denominators. Direct substitution of that actual
K polynomial matches the certified unit element. A planted constant
discrepancy is rejected.

Consequently all806 sign orbits, hence all1612 constructed geometric
points, have nonzero original guard and K. Each Hensel lift remains
on this characteristic-zero open chart. The independently replayed
C-free K determinant identity in `scaled_offset_short_audit.md`
therefore puts all three low-normal offsets in the localized original
ideal. The other original normal/background eliminations use parameter
units there. Together with the previously established conditional
four-core presentation, this identifies the local full normalized
incidence at each lifted background with the four-core incidence and
its free top-tail coordinate.

The four-core square Jacobian is a unit by `modular_lifts_audit.md`.
Thus after fixing the free a8 coordinate each lifted background is a
reduced isolated point of the full normalized incidence; restoring
a8 gives a smooth affine-line germ. This conclusion is local at the
specified background. It does not exclude another background above
the same parameter pair, does not assert isolation of that pair in
the projection of every full component, and is not a nonlinear-jet
exclusion. The source necessity and both modular chart certificates
have now been independently replayed; referee grading is separate.
