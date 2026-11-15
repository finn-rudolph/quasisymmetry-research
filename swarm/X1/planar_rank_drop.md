# The reflection stratum is necessarily a Jacobian rank-drop stratum

## Proposition

For the generic-point S4 residual map with the validity conventions of M7/X1
and Taylor degree K=75, the full general Jacobian has rank at most634 at every
reflection-planar input point where its denominators are units. This holds in
characteristic zero and in the finite fields used by X1. The exact general
off-stratum witness rank648 therefore cannot persist on this whole stratum.
No assertion about the sharp planar-stratum rank is needed for this bound.

## Proof

The reflection in `planar_embedding.md` acts on the input data by changing the
signs of tau,q,f2,f3,f4 and all nonzero-harmonic cosine integration constants.
It fixes sig,kap,g2,g4, sine constants and the profile/Jacobian constants.
On Phi it fixes sine coefficients and negates cosine coefficients. The tower
is equivariant under this reflection. Thus, at a fixed input point, its
Jacobian splits into the sine block on reflection-even inputs and the cosine
block on reflection-odd inputs; both off-diagonal blocks vanish.

At K75 the sine block has268 rows and314 input columns. The remaining cosine
block has409 rows and385 columns: five input functions with76 coefficients
each, plus five cosine integration constants. The first block has rank<=268.

Nineteen columns of the second block vanish identically, for degree reasons.
Indeed f_m first enters X_m undifferentiated. Each subsequent radial step
raises its differential order by at most2. Consequently F_n=d_s Phi_n has
differential order at most2(n-m) in f_m, for n>=m+1. A coefficient of F_n of
degree j can involve an input f_m coefficient only through degree j+2(n-m).
The highest retained F_n degrees are

    F3: K-6,   F4: K-8,   F5: K-11.

It follows that no retained equation uses f2 coefficients above K-4, f3 above
K-6, or f4 above K-9. These supply4+6+9=19 identically zero columns, all in
the reflection-odd block. Its rank is therefore at most385-19=366. Adding
the block ranks gives268+366=634, proving the proposition.

The degree argument uses only differentiation and multiplication by unit
formal series, so it also applies in the stated positive characteristics.
Other identities can lower this bound further; the proposition does not
claim sharpness.

## Consequence

The general off-solution ranks and kernels cannot be applied unchanged to
the reflection-planar positive control. This is an algebraically exceptional
stratum even before imposing its remaining sine equations. Any nonlinear
exclusion based on a generic Jacobian hypothesis must state that hypothesis
and address this stratum separately.
