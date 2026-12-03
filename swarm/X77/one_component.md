# One flux-normal Ricci component suffices on an analytic filled tube with invariant torus area

**Evidence.** CLAIM, analytic proof internally checked, pending independent review. The normal in this statement is the normal to the flux torus.

**Theorem.** Take a real analytic full-profile bundle over a disk with a free analytic circle action through a nondegenerate elliptic core. Use the hypotheses on \(B,K,\alpha,\mu\) in [the shell theorem](flux_tori.md). Suppose \(g(B,K)\ne0\) on the core, its unit tangent has nonzero ambient curvature somewhere, and the action preserves the area of each of the regular flux tori. One scalar curvature equation forces \(K\) to be Killing:
\[
                   \operatorname{Ric}(\nabla\Psi,\nabla\Psi\times K)=0.
                                                                    \tag{1}
\]
Equivalently, on each regular torus, \(\operatorname{Ric}(\nu,U)=0\), where \(U\) is its unit meridian perpendicular to \(K\). Neither magnetic-line closure nor any hypothesis on its winding is needed. The other equation \(\operatorname{Ric}(\nu,K)=0\) alone admits [a non-Killing analytic pressure tube with a matched circular Euclidean core](pressure_core.md). Thus (1) is sufficient under the area condition, and retaining no curvature condition is insufficient even for this matched pressure setting. The resulting one-component criterion is sharper on a filled analytic tube than on a shell; both individual equations admit the regular-shell countermodels in [flux_tori.md](flux_tori.md).

**Regular coordinates through the circle.** Use analytic disk coordinates with outward-increasing signed flux \(I=\pm(\Psi-\Psi_{\mathrm{axis}})=(x^2+y^2)/2\), by the analytic Morse lemma, and choose an analytic fibre angle. The product chart follows by flowing a transverse disk around the free analytic circle action. Set \(r=\sqrt{2I}\) and take polar angle \(\theta\) on the disk; \(t\) is the fibre angle. The area condition implies that the entire torus metric and the normal lapse \(N\) are invariant under \(K\), as in the shell theorem. On a fixed torus write
\[
 q=l^2(dt+\eta\,d\theta)^2+J^2d\theta^2,\qquad J=rj,\qquad N=v/r .
\]
The functions \(j,v,l\) are real analytic in \((r,\theta)\) down to \(r=0\), with positive lower bounds there; \(\eta=O(r)\) is analytic there also. Indeed \(\partial_\theta=r(-\sin\theta\,\partial_x+\cos\theta\,\partial_y)\). Its projection orthogonal to \(K\), divided by \(r\), has positive length and is analytic on the polar cylinder. Also \(v=1/|\nabla r|\) with \(dr=\cos\theta\,dx+\sin\theta\,dy\). These statements use the metric in smooth Cartesian disk coordinates. Positive square roots and reciprocals keep analyticity on a smaller disk.

At the center \(B\) and \(K\) are parallel and nonzero. Since \((\mathcal L_Kg)(B,\cdot)=0\), \(\mathcal L_K(K^\flat)=0\) there, whence \(\nabla_KK=-\nabla(l^2)/2\) on the core. Its speed \(l\) is basic. Thus the differential \(dl(0)\) on the base disk is nonzero by the core curvature hypothesis. For a matched embedded Euclidean core the closed curve cannot be a geodesic. For an actual analytic equilibrium using the normalized generator from X76, its analytic period follows locally from analytic flow and transverse return near the smooth positive core period; the theorem above assumes this analytic circle extension.

**The meridional equation at shrinking radius.** Work on a short open interval of \(\theta\) and take the orthogonal angle \(t'=t+\int\eta\,d\theta\), \(du=J\,d\theta\). Then \(U=\partial_u\) in these coordinates. In the notation of the shell proof, \(Nlb=c\), where \(c=\pm1\) by the signed flux normalization and orientation; \(F=g(B,K)\) and \(Q=lb/F=c/(FN)\). The difference between the second fundamental form and its translates is described by the shift variation \(W\). Just (1), differentiated under the intrinsic torus isometry, gives the **second** equation in (3) of [flux_tori.md](flux_tori.md) for every nonzero fibre mode of \(W\). Orthogonality to \(B\) leaves the complex meridional coefficient \(w\). That equation by itself gives \(w'=(3n_1-p_1-iM)w\). In particular, on each fixed radius where the mode is present it is nowhere zero, and
\[
 \partial_\theta\arg w=-JM,\qquad
 JM=\frac{kF}{c}\frac{NJ}{l}
       +\frac{2F}{kc}N^2\partial_\theta
                                  \left(\frac{\partial_\theta l}{JN}\right).
                                                                    \tag{2}
\]
Here \(k\ne0\) is the integer frequency relative to \(t'\). Formula (2) follows by substituting \(d=l(l''-N'l'/N)\) in \(M=(k^2+2d)/(klQ)\) and converting arclength derivatives into angular ones. All quantities multiplying \(i\) were real; the phase equation is an identity for the imaginary part of a logarithmic derivative and requires no choice of a global argument.

The first term of \(JM\) stays bounded. For the second,
\[
 \lim_{r\downarrow0}rJM=
 \frac{2F(0)v(0,\theta)^2}{kc}
 \partial_\theta\!\left(
   \frac{dl(0)(-\sin\theta,\cos\theta)}{j(0,\theta)v(0,\theta)}\right).
                                                                    \tag{3}
\]
This uses the first disk differential of \(l\), with convergence after an angular derivative by smoothness. The quotient inside the derivative is not constant: its numerator changes sign and its denominator is positive. As \(F(0)\ne0\), the right hand side of (3) is nonzero on an open angular arc.

**Analyticity excludes the required angular oscillation.** For every fixed \(k\), \(r w\) in the original fibre trivialization extends analytically to the polar cylinder at \(r=0\). To see the order of the possible pole, take \(V=\partial_I=\partial_r/r\) off the core. The tangential shift \(A=V-N\nu\) and \(W=[K,A]\) have at most a simple pole as ambient vectors in the analytic Cartesian frame on the polar cylinder. The unit \(U=(\partial_\theta-\eta K)/J\) is bounded and analytic there. Thus \(r\,q(W,U)\) extends analytically; integrating it against \(e^{-ikt}\) on the compact fibre preserves analyticity in \(r,\theta\). Passing to \(t'\) multiplies the coefficient by an analytic unit phase with bounded angular derivative. Choosing other invariant transverse coordinate lifts makes no change to the nonzero modes of \(W\).

If this coefficient is not identically zero, factor from \(rw\) its finite order of vanishing along the analytic hypersurface \(r=0\). The resulting analytic function restricts there to a function of \(\theta\) not identically zero. Its nonzero set meets the open arc in (3). On a smaller arc and all sufficiently small positive radii, \(\partial_\theta w/w\) is bounded, since the factored power of \(r\) has no angular derivative. This contradicts the divergent imaginary part required by (2)–(3). Thus each \(k\ne0\) vanishes identically. The zero mode of the shift variation is already zero, and the reconstruction in the shell theorem proves \(\mathcal L_Kg=0\). Analytic continuation on the connected tube gives the same conclusion away from the polar chart. This argument takes the closed angular mode at finite radius and uses only the first differential of the core speed; it does not solve an axis jet hierarchy.

Without analyticity the same contradiction excludes any mode with a nonzero finite transverse order on the offending arc. It does not establish smooth rigidity on the punctured tube. A mode flat in \(r\) can have unbounded angular phase derivative. Without area preservation the intrinsic connection need not commute with the fibre action, so (2) does not follow. For an analytic Euclidean equilibrium the remaining open step is exactly the scalar area condition, as in the shell theorem.

## A scalar obstruction on all small pressure tori

Let \(\bar g\) be the average of the pullbacks of \(g\) by the period-normalized circle action, and put
\[
 {\cal A}(I)=\operatorname{area}_{\bar g}(T_I)/
                        \operatorname{area}_g(T_I)-1 .
\]
This uses whole-torus areas. At fixed base angle the area of the ordered pair \(B,K\) is \(\sqrt{D}\), \(D=E|K|^2-F^2>0\); in the averaged metric it is \(\sqrt{\langle D\rangle_K}\). Both fields are invariant, so the conversion of this pair into a coordinate frame for integrating the torus area is also invariant. Strict concavity of the square root gives \({\cal A}\ge0\), with equality exactly when \(D\), equivalently \(|K|^2\), is constant along every fibre on that torus. This is the same elementary area comparison as in X65, now combined with the pressure rigidity theorem.

On a filled analytic tube take the same polar disk coordinates without presupposing area invariance. The area density in \((\theta,t)\) for both metrics is \(r\) times a strictly positive function analytic on the polar cylinder, by projection of \(\partial_\theta/r\) onto \(K^\perp\). The ratio therefore extends real analytically in \(r\) through zero. A sequence of distinct positive radii with \({\cal A}=0\) approaching the axis forces \({\cal A}\) to vanish on a shell. Consequently any analytic non-Killing **Euclidean** full-profile counterexample with \(F(0)\ne0\) must satisfy \({\cal A}(I)>0\) on every sufficiently small positive torus. The proof does not assert a strictly positive limit in pressure. X65 already established a strictly positive limit for the hypothetical elliptic vacuum germ.
