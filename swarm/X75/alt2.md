# Alternative 2 is impossible at all profile constants

**Theorem (exact, internally checked).** Suppose levels through five hold on an algebraic moving orbit in the frame quotient, with \(w_0\ne0\). Its squared curvature \(k\) has no pole of alternative 2 in [X73's classification](../X73/curvature_ends.md). The result holds over the complex numbers. More generally, it excludes the principal balance on every meromorphic or convergent Puiseux leaf satisfying the level equations.

## A local coordinate and explicit jets

At this pole, \(x=(g/K+\bar g/\bar K)/2\) and the torsion are bounded, and \((Dk)^2/k^3\to-1\). The [arclength argument](arclength.md) proves that all quotient state variables are Laurent in complex arclength, with \(k\sim-4/\sigma^2\); this also holds on a Puiseux leaf before the last normalization argument. Choose the sign of \(t=\sqrt{-4/k}\) so \(v=Dt\to1\). It is an analytic coordinate in \(\sigma\), and \(\ell=Dk/k=-2v/t\). Define
\[
 \beta=\tfrac12 k(g/K-\bar g/\bar K)\ne0,\quad
 z=\beta/k-2i\tau,\quad X=x(0).
\]
Then \(v=1+\sum_{n\ge1}v_nt^n\), \(z=\sum_{n\ge0}z_nt^n\), and level two gives
\[
 v x'=h_F-x^2-\beta z t^2/4 .
\]
Its coefficients determine the coefficients of \(x\) with divisors \(1,2,3,\ldots\). Here and below primes in this coordinate mean \(d/dt\).

Use the moving normal frame \(K=1/t,\ \bar K=-4/t\). The slope coordinates are \(a=x+\beta/k,b=x-\beta/k\), with \(g=Ka,\bar g=\bar Kb\). The section quadrupoles and all their Bishop jets are
\[
 Q_0=-\tfrac1{16}(2x+2v/t+\beta/k+z),\qquad
 \bar Q_0=-(2x+2v/t-\beta/k-z),\qquad
 Q_{j+1}=(v\partial_t+\beta/k-z)Q_j,\quad
 \bar Q_{j+1}=(v\partial_t-\beta/k+z)\bar Q_j.
\]
Indeed the Frenet quadrupoles are \((2x-\ell\pm(\beta/k+z))/4\). The unbarred change of frame multiplies the Frenet component by \(K/\bar K=-1/4\), and the difference between the Bishop logarithmic curvature derivative and its moving-frame value is \(i\tau\).

Use the unreduced \(\mathcal C_3,W_{11},W_{12},W_{21},H_{03},H_{30},H_{22}\) at their respective levels, setting every profile coefficient constant. Strip a common factor \(i\) from each \(W\) row. The two mixed level-five rows have the relative frame factor \(-4\), so the coefficients of \(W_{12}\mp W_{21}/4\) are the rows denoted common and difference in the checker. The following four coefficient identities hold before any case split:
\[
 [t^{-5}]W_{12}=-60v_1,\quad
 [t^{-3}]W_{11}=8(3v_1z_0+z_1),\quad
 [t^{-4}]W_{12}|_{v_1=z_1=0}=12(h_F-2X^2),
\]
\[
 [t^{-4}]\mathcal C_3|_{v_1=z_1=0,\ h_F=2X^2}
 =16\{X^2(29/2-\omega_F-4X\omega_G)-h_{FF}\}.
\]
Thus these rows eliminate four variables without division by any unknown.

The [coefficient generator](pole_series.py) uses the rational monomial lists from [X73](../X73/pole_symbols.py). For a nominal exponent \(e\) it stores the polynomial multiplying \(t^e\), truncated through relative order \(N\). Applying the jet derivative multiplies its \(i\)-th coefficient by \(e+i\) and convolves with \(v\). The frame correction has strictly higher nominal exponent. Each raw monomial therefore contributes its correct coefficients through \(N\) above that row's least nominal exponent, including when leading terms cancel. No inferred cubic or inverse slope derivative enters.

## The finite certificate

Spatial dilation multiplies \(X\) by \(\lambda\) and \(\beta\) by \(\lambda^3\), preserving the hierarchy with its transformed parameters. Thus \(X=0\) permits \(\beta=1\); when \(X\ne0\) take \(X=1\) while allowing every \(\beta\ne0\). In the latter chart write each spin coefficient as \(\beta Z_j\), put \(B=\beta^2\), and use the even and odd parts in \(\beta\). Reflection interchanges barred and unbarred components and changes the signs of \(\beta,z\). For the pure cubic \(H\) rows the checker verifies coefficient by coefficient \(H_{30}(\beta)=-64H_{03}(-\beta)\); hence both parity pieces vanish. The remaining rows have fixed parity. Odd rows can be divided by \(\beta\).

Whenever a jet equation is linear in a variable with nonzero *rational* slope, substitute its unique value in every other equation. These are the [unit-pivot substitutions](triangular.py) in the [jet system](jet_ideal.py). At \(X=0\), relative order ten leaves 21 equations in six variables. Singular constructs a representation of 1 in their ideal, and the checker multiplies it back over \(\mathbb Q\). At \(X=1\), order seven leaves eleven equations in \(B,Z=Z_0,Z_2,\omega_F,\omega_G\). Adding \(Z=0\) and the inverse of \(B\) gives a second verified representation of 1.

For the remaining chart put
\[
 U=\omega_F+\omega_G-Z/2,\qquad V=\omega_G+Z/2.
\]
The reduced common row at \(t^{-2}\) has constant nonzero coefficient on \(BZ^2\) and gives
\[
 S=BZ^2=40U^3+40U^2V-\tfrac{1111}{2}U^2-\tfrac{631}{2}UV
      +\tfrac{30289}{12}U+\tfrac{2491}{4}V-\tfrac{30079}{8}.
\]
Here \(S\ne0\). Set \(w=1/Z,\ j=Z_2/Z\). Substituting \(B=Sw^2\) and removing powers of \(w,S\) gives six rows linear in \(j\), and the difference row at \(t^{-1}\) is a quadratic in \(w\) independent of \(j\). A common solution annihilates all fifteen two-by-two minors of the linear rows, whether or not a leading coefficient vanishes. Take the Sylvester resultant of each minor with that quadratic in \(w\). Keep the squarefree factors outside \(S=0\); this gives fifteen necessary bivariate equations in \(U,V\). Taking three pairs of their resultants in \(V\) gives degrees 386, 419 and 556 in \(U\). The monic gcd is proportional to
\[
 (160U^2-1262U+2491)(12U-53)^3
 (224U^2-1738U+3393)^7(2184U^2-17876U+36297)^8.
\]
For each of these four factors, reduce the bivariate equations modulo the factor and append \(i_S S-1\). Four further verified rational identities \(1=\sum A_i f_i\) exclude all roots, including multiple roots and specialization drops of the intermediate leading coefficients. This exhausts the chart. The [projection](project_pole.py) specifies the minors, and the [checker](alt2_certificate.py) specifies the exact pairings, compares the gcd, and verifies all six identities. Its [completed transcript](alt2_certificate.txt) is reproducible with `swarm/sw run X75 swarm/X75/alt2_certificate.py`.

A preliminary unsplit rational standard-basis attempt reached a 180-second limit. It contributed no evidence. The two successive projections above remove that computational obstacle.
