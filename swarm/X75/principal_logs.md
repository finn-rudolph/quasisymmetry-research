# The principal balance also excludes polynomial-log series

**Theorem (exact, internally checked).** In the coordinate \(t=\sqrt{-4/k}\), there is no formal solution of levels through five on the principal balance with Puiseux series having polynomial coefficients in \(L=\log t\). Here the leading state satisfies \(v=Dt\to1,\ x\to X,\ tz\to0\) in the sense of the expansion (corrections have positive exponent). A finite Puiseux denominator is allowed. This covers the usual arclength psi-series with leading \(k\sim-4/\sigma^2\), since \(t/\sigma=1+o(1)\) admits formal compositional inversion and \(\log(t/\sigma)\) has positive order. No algebraic-closure or convergence hypothesis is used.

Use the definitions and rows of [the Laurent proof](alt2.md) and normalize \(\beta=1\). For a trial perturbation \(\delta v=A t^r,\ \delta(tz)=B t^r\), the constant-weight tangent operators of the third-order scalar and fourth-order trace are diagonal:
\[
 I_C(r)A=-16(r-2)(r-1)A,\qquad I_W(r)B=4(r-4)(r-3)(r-1)B.
\]
The common factor \(i\) is removed in \(W\). These polynomials follow by differentiating the least-weight monomials of the original rows. The scaled quadrupole perturbations have initial value \(c(A\pm B/2)\), with \(c=-1/8,-2\). Each next jet has variation \((r-j-1)h-(j+1)A c_j\mp B c_j\), with \(c_{j+1}=-(j+1)c_j\). This gives the [indicial matrix](psi_indicial.py). A slope perturbation of positive order has no independent homogeneous coefficient because its equation is \(v\partial_t x=h_F-x^2-zt^2/4\).

For a polynomial-log coefficient replace \(r\) by \(r+\partial_L\). A first fractional exponent has zero forcing and its top power of \(L\) sees the displayed diagonal matrix, invertible at any noninteger. Thus all exponents are integral. At order one the trace forcing is zero and its root is simple; the leading coefficient \(z_0\) is constant in \(L\). The mixed difference has nonzero velocity symbol at 1 and zero forcing, so \(v_1=0\). At order \(n\ge2\) the right sides depend only on earlier jets. The trace determines \(z_{n-1}\), and the scalar determines \(v_n\), up to an additive constant at each positive resonance. Inverting a factor \(a+\partial_L\) on polynomials is unique for \(a\ne0\), by the terminating derivative expansion. At \(a=0\) integrate in \(L\). These are all of the possible polynomial solutions and justify the [recursion](psi_series.py).

At order two \(z_1=0\) and \(v_2=v_{2,0}+A L\). The coefficient of \(t^{-1}L^2\) in the unbarred cubic \(H_{03}\) equals \(-A^2\) after the two diagonal recursions, forcing \(A=0\). The coefficient of \(t^{-4}\) in \(W_{12}\) is \(12(h_F-2X^2+A)\). The formula for \(A\) from the scalar is \(-X^2\omega_F+6X^2-2Xh_F\omega_G+17h_F/4-h_{FF}\). This gives both lower relations from the Laurent computation. The same two recursions to order four give
\[
 z_2=z_{2,0}+C L,\qquad z_3=z_{3,0}+E L.
\]
In particular the potential resonant forcing does not introduce a quadratic logarithm at either of these orders. In the next tests \(C,E\) can be left independent, which enlarges the system.

Write \([n,j]\) for the coefficient of \(t^nL^j\). Three necessary coefficients are
\[
 H_{03}[-1,1]=C z_0/8,\qquad
 H_{03}[2,2]=C(3CX-E)/8,\qquad
 (W_{12}+W_{21}/4)[1,2]=-6C(2CX-E).
\]
If \(C\ne0\) they force \(X=z_0=E=0\). Put \(f=\omega_F\), \(P=\ell_{FF}+f^2\). On this chart, \(H_{03}[-2,0],H_{03}[1,1],H_{22}[0,1]\), scaled by \(48,-96/C,-1/C\), respectively, become
\[
 a=2C+4P-31f+76,\quad b=10C-12P+157f-532,\quad d=50C-4P+263f-1178.
\]
They give \(48C=29(b+3a)-8(d+a)=0\), a contradiction.

Finally suppose \(C=0\), \(E\ne0\). The first logarithm is then at relative order four in \(tz\); the velocity has no logarithm at that order. At orders five through seven both scalar symbols are nonzero; the forcing and the coefficients have log degree at most one because a product of two log terms requires relative order eight. At order eight they have log degree at most two. Write \(u=Et^4L\) and keep the coefficient on \(u^2\). The only first-log coefficient contributing is the order-four one, so it suffices to put \(v=1+V u^2,\ tz=u+Z u^2,\ x=X\) in the nominal leading rows. Here \(t\partial_t u=4u\) at its highest log degree, and every term of larger nominal order has insufficient log degree to contribute. The scalar and trace give \(V=1/8,Z=0\). Substitution in \(W_{12}\) gives the nonzero coefficient 18. This is the [quadratic diagonal calculation](psi_diagonal.py).

Consequently \(A=C=E=0\). Above order four the scalar symbols are nonzero and their constant forcings have unique constant polynomial solutions. Induction removes every logarithm. The resulting Laurent series are excluded by [the alternative-2 certificate](alt2_certificate.txt). The [log checker](psi_certificate.py) verifies the identities over the rational numbers and has a [completed transcript](psi_certificate.txt). Run it from the repository root with `swarm/sw run X75 swarm/X75/psi_certificate.py`.

A surviving transcendental orbit can have different behavior at infinity, including invariant polar divisors of its closure; this calculation addresses expansions on the specified principal balance.
