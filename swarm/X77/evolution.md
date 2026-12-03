# A closed elliptic tube with zero traceless transverse Ricci

**Evidence: CLAIM, analytic construction, internally checked.** The metric is positive definite on a solid torus, both the magnetic lines and the symmetry fibres close there, and the traceless part of Ricci on the planes orthogonal to the magnetic field vanishes. The symmetry generator has nonzero strain on the core. On suitable finite longitudinal covers, selected by two scalar closure conditions below, the metric and its Levi-Civita connection on the core agree with those of an embedded closed Euclidean curve.

Take a noncircular area-preserving linear circle action on a disk with elliptical boundary in the plane. Explicitly, let

\[
 L=\begin{pmatrix}0&-r\\1/r&0\end{pmatrix},\quad
 D_s=e^{sL},\quad r>0,\quad r\ne1,
\]

and take the disk \(q_1^2+r^2q_2^2<\epsilon^2\). Write \(s\) modulo \(2\pi\), choose a nonzero row vector \(\ell\), and set

\[
 f(s,q)=\ell D_{-s}q,\quad N=e^f,\quad
 g=N^2ds^2+N\,(dq_1^2+dq_2^2),\qquad
 K=\partial_s+(Lq)\cdot\partial_q,\quad B=N^{-2}\partial_s.
\]

The circle flow is \((s,q)\mapsto(s+t,D_tq)\). It is free, has period \(2\pi\) and preserves \(f\) and the volume \(N^2ds\wedge dq_1\wedge dq_2\). The field \(B=\nabla s\) is divergence free, \([K,B]=0\), and \(g(K,B)=1\). The form \(i_Ki_B\operatorname{vol}=i_{Lq}(dq_1\wedge dq_2)=-d(q_1^2/r+rq_2^2)/2\) is a global flux differential with a definite critical point. All magnetic lines have fixed \(q\); hence they also close. The period in \(B\)-time is \(\int_0^{2\pi}e^{2f(s,q)}ds\). On each regular projected base circle the magnetic return brings the fibre back to its starting angle. In section coordinates \(p=D_{-s}q\), \(K=\partial_s\), and at \(p=0\) the transverse metric on \(ds=0\) is \(D_s^{\mathsf T}D_s\). It is nonconstant because \(L+L^{\mathsf T}\ne0\).

The rank and the elliptic sign follow directly on the tube. With \(F=N^{-2}\), \(G=B(F)=-2F^2f_s\), and \(f_{ss}=-f\), one has

\[
 H=B(G)=2G^2/F-F^3\log F,\qquad h_F(1,0)=-1.
\]

The covectors \(d_q f=\ell D_{-s}\) and \(d_q f_s=-\ell L D_{-s}\) are independent since \(L\) has no real eigenvalue. Thus \((F,G)\) are base coordinates. The nonzero determinant \(W=\det_g(\nabla F,\nabla G,B)\) is a base function. In fact using the inverse metric and volume gives \(W=N^{-2}\det(\partial_q(F,G))=4F^4\det(\ell,-\ell L)\) for the displayed orientation.

For the curvature computation use \(n=B/\sqrt F=N^{-1}\partial_s\) and the slice metric \(k=N\delta\) induced on \(s=\mathrm{const}\). Adopt \(S=(2N)^{-1}k^{-1}\partial_s k\), so that \(S=H_m I/2\) with \(H_m=f_s/N=\operatorname{div}n\). In the tangential Ricci formula the intrinsic two-dimensional Ricci curvature, the normal derivative of the second fundamental form, and its quadratic terms are all pure trace for this umbilic foliation. The remaining traceless term is

\[
 (\mathrm{Ric}|_{n^\perp})^\circ
 =-N^{-1}(\operatorname{Hess}_{N\delta}N)^\circ
 =-(\operatorname{Hess}_\delta f)^\circ=0.
\]

Here \(\operatorname{Hess}_{N\delta}N=N(\operatorname{Hess}_\delta f+|d f|_\delta^2\delta/2)\), using only spatial derivatives. The mixed curvature is computed by the contracted Codazzi equation

\[
 \mathrm{Ric}(n,\cdot)|_{n^\perp}
 =\operatorname{div}_k S-d_qH_m=-\tfrac12d_qH_m.
\]

Its value on the core is nonzero since \(d_q H_m=d_q f_s\) there. This verifies curvature directly. It also gives one additional invariant mixed equation:

\[
 \mathrm{Ric}\big(n,n\times\nabla(G/F^{3/2})\big)=0,
 \qquad H_m=-G/(2F^{3/2}).
\]

In this shear-free construction the full mixed pair would require \(H_m\) spatially constant on each slice. The core would make this constant zero, forcing \(G=0\). This particular route cannot yield both mixed equations in the rank-two case.

For reference, the contracted Gauss equation gives \(\operatorname{Ein}(n,n)=H_m^2/4\), since the intrinsic slice curvature is \(-e^{-f}\Delta_\delta f/2=0\). The normal Ricci equation gives

\[
 \mathrm{Ric}(n,n)=-n(H_m)-|S|^2-N^{-1}\Delta_k N
 =N^{-2}(-f_{ss}+f_s^2/2)-N^{-1}|d_qf|_\delta^2.
\]

This is strictly negative on the core. In particular neither the Raychaudhuri-flat condition nor scalar flatness holds throughout the model. Its two vanishing transverse evolution equations and the periodicity of both flows do not force the fibre loop even on the axis to be constant.

## Closing the core in Euclidean space

Here the metric's core data are realized by an embedded closed curve for a specific choice of the two parameters. The assertion concerns the full metric and connection *on* the core. The curvature just calculated persists there.

Put \(\ell=(-a,0)\), \(r=b/a\) with \(a,b>0\). The vectors \(E_i=\partial_{q_i}\) comprise an orthonormal parallel **normal** frame along the core, since \(f_s=0\) there. The covariant acceleration of its unit tangent is \(-\nabla_q f\), with components

\[
 k_1(s)=a\cos s,\qquad k_2(s)=b\sin s .
\]

Develop its frame and curve in Euclidean space by solving the Bishop equations

\[
 \gamma'=T,\quad T'=k_1 E_1+k_2 E_2,
 \quad E_1'=-k_1T,\quad E_2'=-k_2T ,
\]

from \(\gamma(0)=0\) and \((T,E_1,E_2)(0)=(e_x,e_y,e_z)\). All resulting rigid displacements depend real analytically on \((a,b)\), including the limiting ODE at \(b=0\). At \(b=0\) the frame rotates about \(e_z\) by \(\theta(s)=a\sin s\), and \(\gamma=(x,y,0)\) where

\[
 x'=\cos\theta,\qquad y'=\sin\theta .
\]

There is a unique \(a_0\in(\pi/2,\pi)\) with \(x(\pi/2)=0\). The integral of \(\cos(a\sin s)\) on \([0,\pi/2]\) is strictly decreasing for \(0<a<\pi\), positive at \(\pi/2\), and negative at \(\pi\) by \(\sin s>2s/\pi\) in the interior. The root is simple.

Let \((R,t)\) be the rigid displacement of the developed frame and position on advancing by \(2\pi\). Near \((a_0,0)\) use the analytic logarithm of \(R\), identified with its axial vector \(v\) by \(w\mapsto v\times w\). At \(b=0\), \(R=I\) for every \(a\) and \(t=(4x(\pi/2),0,0)\). The frame matrix \(Q=(T,E_1,E_2)\) solves \(Q'=Q[\,(0,-b\sin s,a\cos s)\,]_\times\). Variation of constants gives

\[
 \partial_b v(a,0)
 =\int_0^{2\pi}-\sin s\,R_z(a\sin s)e_y\,ds
 =c(a)e_x,\qquad
 c(a)=\int_0^{2\pi}\sin s\sin(a\sin s)\,ds>0
 \quad(0<a<\pi).
\]

Thus \(v=bw\) with analytic \(w\ne0\) near \((a_0,0)\). Define \(e=w/|w|\), continuously oriented toward \(e_x\). On \(b\ne0\) the pitch vanishes exactly when \(e\cdot t=0\); this function extends analytically across \(b=0\), where its simple zero is \(a=a_0\). The implicit function theorem gives \(a=a(b)\) on the zero-pitch branch. Its signed rotation angle is \(b|w(a(b),b)|\), whose derivative at zero is \(c(a_0)>0\). For each sufficiently large even integer \(m\), choose \(b=b_m>0\) so this angle equals \(2\pi/m\). The rigid displacement then has order \(m\), giving a closed frame and position after \(2\pi m\).

To check embeddedness, reflection of the parameter about \(0\) acts on the developed curve by the Euclidean half-turn about the line \(l_0=e_y\mathbb R\). Indeed \(\gamma(-s)\) has matched Bishop frame \((-T(-s),E_1(-s),-E_2(-s))\), so this follows from uniqueness and the parity of \((k_1,k_2)\). Reflection about \(\pi/2\) similarly acts by a half-turn about the line \(l_1=\gamma(\pi/2)+E_2(\pi/2)\mathbb R\), using the opposite parities there. Their product \(S\), in the order that advances the parameter, carries \(\gamma(s)\) to \(\gamma(s+\pi)\); its square is the \(2\pi\)-advance displacement. Near \((a_0,0)\) the lines have independent directions near \(e_y,e_z\). The axis of their product is their common perpendicular; the translation along it is twice the signed distance between the lines. This follows by applying each half-turn to points on that perpendicular, on which they act by reflections in the two feet. The zero-pitch condition on \(S^2\) gives the same condition on \(S\). The lines therefore intersect at \(O\), and the rotation axis of \(S\) is the line \(O+\mathbb R e\), perpendicular to both. The point \(O\) and the axis vary smoothly along the zero-pitch branch, including its limit at \(b=0\). The limit is the line in the \(e_x\) direction through \(y_0 e_y\), where \(y_0=y(\pi/2)\).

Consider the rotation-invariant profile \(s\mapsto (X(s),U(s))\) formed from the axial coordinate \(X=e\cdot(\gamma-O)\) and the **squared** distance \(U\) from the rotation axis. It has period \(\pi\). At \((a_0,0)\) it is the regular embedded plane curve

\[
 (x(s),(y(s)-y_0)^2),\qquad s\bmod\pi .
\]

Indeed \(y\) increases strictly for \(0<s<\pi\), \(y(\pi-s)=2y_0-y(s)\), and \(x(\pi-s)=-x(s)\). Also \(x(s)>0\) for \(0<s<\pi/2\), since \(x'\) changes sign exactly once there and both endpoint values of \(x\) are zero. This proves injectivity modulo the period. For regularity, the derivative of \((y-y_0)^2\) is nonzero except at \(s=0,\pi/2\) modulo \(\pi\); at these points \(x'\) is respectively \(1,\cos a_0\ne0\). The profiles converge in \(C^2\) along the branch, so they remain embeddings for small \(b>0\) by openness of embeddings in \(C^1\).

The perturbed profile also has \(U>0\). In the limit its only zero is at \(s=\pi/2\bmod\pi\), a strict minimum with \(U''=2\sin^2a_0>0\). In a fixed neighborhood of that point \(U''>0\) persists, and the reflection in \(l_1\) preserves the rotation axis, giving \(U'(\pi/2)=0\). It suffices to prove that \(\gamma(\pi/2)\ne O\), since \(l_1\) meets the rotation axis only at \(O\). We show \(\gamma(\pi/2)\notin l_0\). Variation of the preceding frame equation, now up to intermediate time \(s\), gives at \((a_0,0)\)

\[
 \partial_b T_z(s)
 =\int_0^s\sin t\,\cos(\theta(s)-\theta(t))\,dt
 =a_0^{-1}\int_0^s\sec^2 t\,\sin(\theta(s)-\theta(t))\,dt>0,
 \qquad 0<s<\pi/2.
\]

The second equality is integration by parts, using \(\theta'=a_0\cos t\), and positivity uses \(0<\theta(s)-\theta(t)<\pi\) in the interior. Consequently \(\partial_b\gamma_z(\pi/2)>0\). Varying \(a=a(b)\) adds no first-order correction since \(\gamma_z=0\) for all \(a\) at \(b=0\). This proves \(U>0\) for small positive \(b\).

For the selected \(b_m\), the angle of \(S\) is \(\pi\pm\pi/m\) modulo \(2\pi\), since its square has angle \(2\pi/m\) up to sign and \(S\) tends to a half-turn. Its order is \(2m\) for even \(m\). Equal developed positions must have equal profiles, so their parameters agree modulo \(\pi\). The intervening power of \(S\) fixes a point at positive radius, hence is the identity. The parameters agree modulo \(2\pi m\), proving embeddedness. The frame closes since the full-turn displacement has order \(m\).

Take the model above with \(s\) of period \(2\pi m\) and these parameters. The symmetry and magnetic fibres are still closed, and the transverse loop repeats its nonconstant shape. The section coordinates \(p=D_{-s}q\) give a fibre advance of \(2\pi\) modulo \(2\pi m\) after a single projected magnetic circuit, that is a return rotation of order \(m\). The Euclidean development has the core metric and derivatives of the metric frame in the tangent direction by construction. Identify normal bundles by the two frames and use the two normal exponential charts. In the resulting charts the Christoffel symbols with two normal lower indices vanish on the core by polarization of the radial geodesic equation; the rest are determined by the derivatives of the tangent and normal frames along the curve and by torsion freeness. This identifies the full metric and connection on the core, as in X65's matching argument.

## Classification when the equipotential slices are umbilic

**CLAIM.** On a vacuum tube with a regular elliptic rank-two core, suppose the equipotential foliation is umbilic and the traceless transverse Ricci block vanishes. Then either \(K\) is Killing, or, in normal material coordinates near the core, the model is exactly of the affine type above, up to a constant scale and a choice of coordinates and frequency. In the latter case the material return at the core is central (\(\pm I\)), and \(\operatorname{Ric}(n,n)<0\) at every core point. Thus in this class either noncentral return, or the normal Ricci equation at even one core point, suffices for a constant fibre loop. The scalar-flat equation at one core point has the same effect.

Indeed in the material coordinates of [the closed-fibre identity](propagation.md), umbilicity says the determinant-normalized transverse metric is constant along material time. Harmonicity of \(s=\chi\) then gives
\[
       g=N^2ds^2+Nh(q),\qquad K=\partial_s+Y(q),\qquad
       f=\log N,\quad f_s=-Yf .
\]
Here the area of \(h\) is preserved by \(Y\), since \(K\) preserves the volume and \(N\). The time-\(L\) map of \(Y\) is an isometry of \(h\) (up to reversal of the map according to the deck convention). In fact the material label return on going around the physical longitudinal period \(L\) is exactly the map of the projected normal field, the negative of \(Y\) on the starting disk. The reset of the labels must preserve \(h\) since \(q_s/N=h\) is fixed throughout the material motion. The core is a fixed point of \(Y\), and the derivative \(P=dY(0)\) is traceless elliptic because the projected magnetic field has a nondegenerate Hamiltonian center multiplied by a nonzero speed. The equations can be considered on a common smaller invariant disk, or as germs at this point.

The computation of the transverse block above with \(\delta\) replaced by \(h\) gives
\[
                 (\operatorname{Ric}|_{n^\perp})^\circ
                              =-(\operatorname{Hess}_h f)^\circ .
\]
In two dimensions \(X_s=J\operatorname{grad}_h f(s,\cdot)\) is therefore a Killing field of \(h\), where \(J\) rotates by \(\pi/2\). This follows since \(\nabla J=0\) and \(J\operatorname{Hess}^\sharp f\) is skew if the Hessian is a scalar multiple of the identity. The same holds for \(\partial_sX_s\). The rank condition gives independence of \(d_q f,d_q f_s\) on the core, since \(F=N^{-2},G=-2F^2 f_s\). Let \(\mathfrak a\) be the Lie algebra generated by the \(X_s\). This is a subalgebra of the at most three-dimensional algebra of local Killing fields on a Riemannian surface: a Killing field is determined by its value and its skew covariant derivative at one point, by the Jacobi equation on radial geodesics. Differentiating the curve in this finite-dimensional space gives \(\partial_s X_s\in\mathfrak a\). Its evaluation together with \(X_s\) spans the tangent plane, so \(\mathfrak a\) acts locally transitively near the center. The Hamiltonian field of a function depends on the area form alone; preservation of area by \(Y\) gives \([Y,X_s]=-\partial_sX_s\). Hence \(Y\) normalizes \(\mathfrak a\).

If \(\dim\mathfrak a=3\), then \(\mathcal L_Y h\) is invariant under \(\mathfrak a\), since every \([Y,X]\) for \(X\in\mathfrak a\) is Killing. The one-dimensional isotropy at the center acts there by nonzero infinitesimal rotations, so the invariant symmetric form \(\mathcal L_Yh\) is proportional to \(h\). Its trace is zero by area preservation. Local transitivity now gives \(\mathcal L_Yh=0\) everywhere near the center, and \(K\) is Killing.

If \(\dim\mathfrak a=2\), evaluation at the center is an isomorphism. Under evaluation, the derivation \([Y,\cdot]\) acts as \(-P\) since \(Y(0)=0\). A nonabelian two-dimensional Lie algebra has a one-dimensional derived subalgebra preserved by every derivation; ellipticity of \(P\) precludes this invariant real line. Thus the algebra is abelian. Two commuting independent Killing fields give translation coordinates in which \(h\) is constant and all its fields in \(\mathfrak a\) are constant translations. In these coordinates \(Y=Pq\) because it fixes the origin and normalizes translations; \(f(s,\cdot)\) is affine since its Hamiltonian field is constant. After a constant linear change of frame \(h\) is Euclidean and \(f=f(0,0)+\ell e^{-sP}q\). If \(P\) is skew in this metric, \(K\) is Killing. Otherwise the formula \(e^{LP}=\cos(\omega L)I+\sin(\omega L)P/\omega,\ \omega^2=\det P>0\), and the fact that \(e^{LP}\) is an oriented isometry, imply \(\sin(\omega L)=0\). Indeed a noncentral planar rotation has only scalar and skew parts, forcing \(P\) skew if the sine is nonzero. This proves the normal form and central return in the non-Killing case. The normal Ricci formula already calculated then yields \(-N^{-1}|d_q f|_h^2<0\) on the core. The ambient transverse sectional curvature there is zero since the intrinsic slice metric is harmonic-conformal flat for affine \(f\) and its shape vanishes there. Thus \(R=2\operatorname{Ric}(n,n)<0\) on that core as well. Local conclusions extend across a connected analytic tube by uniqueness of analytic continuation.

The central return permits two global identifications of the material disk. It can be the identity, as in the embedded construction, or a half-turn. Since \(Y=Pq\) in the non-Killing branch, its time-\(L\) action is central on the entire smaller disk, so every magnetic line closes within two potential periods. A nearby irrational magnetic torus excludes that branch as well.
