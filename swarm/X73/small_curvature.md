# Every zero of squared curvature is constrained

**Theorem.** Let \(k=K\bar K\) be nonconstant on an algebraic orbit satisfying the levels through five at \(w_0\ne0\). Set \(x=(g/K+\bar g/\bar K)/2,\ \ell=Dk/k,\ \beta=k(g/K-\bar g/\bar K)/2\). At **every** zero of \(k\) on its compact normalization, the limits
\[
 A=\lim kx/\beta,\qquad B=\lim k\ell/\beta=\lim Dk/\beta
\]
are finite and obey
\[
 (A^2-1)((B-A)^2-1)=0.
\]
Both \(k\,i\tau\) and the two \(k\)-scaled Frenet quadrupoles have finite limits. At least one of the latter limits vanishes. This is an intrinsic boundary condition even when the original real arc has no real zero of curvature.

Use the coordinates of [the infinite-curvature proof](curvature_ends.md), with \(\beta=1,\ \rho=1/k\). The inverse units are restored by dividing the scaled rates by \(\beta\). Write \(E=\rho\,d/d\rho\), so \(D=-\ell E\), and
\[
 \rho z=x^2-h_F-\ell Ex.
\]
Pole orders below are in \(\rho\). The largest-order coefficients and their supporting regions have a single [rational checking program](small_curvature_certificate.py) and [transcript](small_curvature_certificate.txt).

## The slope and speed have at most a simple pole in \(\rho\)

Let \(p\) be the maximum of \(1\) and the orders \(m,d\) of \(x,\ell\), taking bounded \(x\) at upper order zero if necessary. For \(p>1\) the identity above gives \(q=\operatorname{ord}_\rho z\le2p-1\). If \(q>p\), put \(X=\lim x/\rho^p,\ L=\lim\ell/\rho^p,\ V=\lim z/\rho^{2p-1}\). Then \(V=X^2-mXL\) for unbounded \(x\), and \(X=V=0\) for bounded \(x\). The two leading equations are
\[
 U-10LXq+LX-2X^2+3V=0,\qquad U+3LXq+LX+3X^2-2V=0,\qquad
 U=4L^2q(d+2q+1).
\]
Subtraction forces \((13q+5m)LX=0\) for unbounded \(x\). If \(L=0\) then \(X=0\). If \(X=0\) then \(d=p>1,\ L\ne0\) and \(U\ne0\). This excludes \(q>p\).

If \(m>1\), the identity for \(\rho z\) now forces \(d=m,\ \ell/x\to1/m\) and \(Dx/x^2\to-1\). Put \(s=-1/m\in(-1,0)\), so \(k\sim k_0^2x^s\). The leading \(\mathcal C_3\) equation gives a small Frenet quadrupole, by the same coefficient \(5k_0^2s(s+2z_0+2)(-s+2z_0-2)/4\) as at an infinite-curvature pole. Use the barred small component \(Vb^t,\ t<1,\ b\sim x\), exchanging the two components if necessary. The \(\omega_G\) term now enters at \(t=-1\).

* For \(t>-1\), \(\mathcal C_3\) requires \(t=s+1\), and then the trace is proportional to \(s^2+4s-3\ne0\).
* For \(t=-1\), \(\mathcal C_3\) requires \(\beta\omega_G=-V(s+2)\). The trace then has coefficient \(-112iV(s+2)(s+3)\ne0\).
* For \(t<-1\), \(\mathcal C_3\) forces \(\omega_G=0\). With this substitution the dividing line is \(t=s-1\). Above it the trace excludes the only possible \(\mathcal C_3\) root \(t=-3/2\), with coefficient \(-18iV(s+2)(4s+13)\). Below it the mixed cubic \(W_{21}\) has coefficient \(-3ik_0(s-7)(s+2)(s+3)(2s+5)/4\ne0\). This includes a component identically zero. On the dividing line the resultant from the [infinite-curvature proof](curvature_ends.md) still applies. Its quartic is positive for \(s>-1\), as all its coefficients in \(s+1\) are positive.

Thus \(x=O(\rho)\). If \(d>1\), then \(q\le d\). For \(q<d\), \(\mathcal C_3\) has coefficient \(L^4d(3d+1)\ne0\). For \(q=d\), its coefficient is \(L^2d(3d+1)(L^2-Z^2)\), where \(\ell\sim L\rho^d,\ z\sim Z\rho^d\). Kinematics gives \(Z=-L\lim(x/\rho)\), hence \(\lim x/\rho=\pm1\). Exchanging components and renormalizing \(\beta\) if necessary, use the sign for which \(b=x-\rho=o(\rho)\) and the barred quadrupole is small. The unbarred component is asymptotic to \(-\ell/2\), with Frenet twist asymptotic to \(\ell\).

Write the small component as \(V\rho^t,\ t<d\). If \(b\sim b_0\rho^n,\ 0<n<1\), its Riccati equation \(4\rho\,\bar Q_{\rm Frenet}=h_F-b^2+\ell Eb\) gives \(t=n+d-1,\ V=Lnb_0/4\). Then \(\mathcal C_3\) has coefficient \(-b_0L^4n(3d+n)(2d+n-1)\ne0\). This leaves bounded \(b\). For \(t>-1-d\), \(\mathcal C_3\) has coefficient \(-4L^3V(d+t)(2d+t+1)\). Its only possible root is \(t=-d\), where the trace has coefficient \(32iL^4Vd^2(d-1)\ne0\). For \(t<-1-d\), including an identically vanishing quadrupole, \(\mathcal C_3\) has coefficient \(-L^2d/2\). At equality \(\mathcal C_3\) gives \(8LV=1\) and the trace then gives \(2iL^3d(d-1)(2d-1)\ne0\). Therefore \(d\le1\) also.

## The finite normalized equations

It follows that \(A=\lim x/\rho,\ B=\lim\ell/\rho,\ Z=\lim z/\rho=A^2-AB\) all exist. The two Frenet quadrupoles divided by \(\rho\) tend to
\[
 (A+1)(A+1-B)/4,\qquad -(A-1)(A-1-B)/4.
\]
Their product is \(-H/16\), where \(H=(A^2-1)((B-A)^2-1)\). At these normalized values the three initial equations \(\mathcal C_3,W_{11},H_{03}\) are each divisible by \(H\). After division their lexicographic Gröbner basis over \(\mathbb Q\), in decreasing variable order \(B,A\), is
\[
 B+2A^5/27-25A^3/108+17A/108,\qquad (A^2-1)^3.
\]
In particular \(H\ne0\) is incompatible with the equations. The calculation retains all profile parameters before taking leading parts. If a normalized value vanishes, the Euler derivative of the corresponding quantity can have a different limit. Every such term contains that normalized value as a factor, which is checked before specializing. This completes the proof. \(\square\)
