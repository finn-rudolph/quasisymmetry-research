# Flux-torus Codazzi and preservation of torus area force a Killing field

**Evidence.** CLAIM with analytic derivation, internally checked. The result is smooth and applies to the full pressure bundle or the vacuum bundle. Its curvature equations use the **normal to a flux torus**, which usually differs from the magnetic direction. The area assumption is required on a shell.

**Theorem.** On a shell of regular compact flux tori assume \([K,B]=0\), \(\mathcal L_K\mu=\mathcal L_B\mu=0\), \(K\) generates a free circle of period \(2\pi\), \(B,K\) span the tangent planes to the tori, and \(\alpha=g(B,\cdot)\) is invariant under \(K\), with \(F=\alpha(K)\) a flux function. Suppose the \(K\)-action preserves the induced area on each torus. Let \(\nu\) be its unit normal and require
\[
                   \operatorname{Ric}(\nu,T)=0
       \quad\text{for every vector }T\text{ tangent to the torus}.       \tag{1}
\]
On each varying-strength torus with \(F\ne0\), \(\mathcal L_Kg=0\). Hence \(K\) is Killing on a shell where such tori are dense. This uses neither a magnetic shear assumption nor an axis nor an embedding. For \(F=0\) the same conclusion holds if the ambient sectional curvature of the torus tangent plane also vanishes on the shell.

For an embedded Euclidean pressure equilibrium with \(F\ne0\) and varying strength on a dense set of tori, this proves that area preservation is **equivalent** to the normalized generator being Killing. Equivalently it suffices that \(|K|\) be constant on each of its orbits. In an analytic elliptic tube it also suffices to have this area property on a sequence of distinct flux tori shrinking to the axis: on analytic transverse rays the strain component has accumulating zeros, hence vanishes on the punctured tube. The conditional conclusion concerns analytic equilibria, independently of any finite-stage assertion about formal data.

The scalar has a physical expression on the full pressure branch. In the normalization \(B\times K=\nabla\Psi,\ p=P(\Psi),\ J=\operatorname{curl}B=-P'K-F'B\), put \(E=|B|^2\). Both \(E\) and \(F=g(B,K)\) are invariant. Therefore
\[
 K(|J|^2)=(P')^2K(|K|^2),\qquad
 K(|\nabla p|^2)=(P')^2 E\,K(|K|^2).
\]
Since \(E>0\) and \(P'\ne0\), preserving either current magnitude or pressure-gradient magnitude along the normalized circle orbits is equivalent to preserving flux-torus area. These are orbitwise conditions and allow variation across orbits on the same torus.

## The normal shift has a scalar unknown on a fixed torus

Write \(I\) for a smooth flux coordinate, \(q=g|_{T_I}\), and \(N=1/|\nabla I|\). In the invariant frame \(B,K\), the squared magnitude of the area form of \(q\) evaluated on that pair is \(E\,g(K,K)-F^2\), where \(E=g(B,B)>0\). The other two metric entries in this frame are already invariant. Consequently torus area preservation, \(K(g(K,K))=0\), and \(\mathcal L_K q=0\) are equivalent. From \(\mu=N\,dI\wedge\operatorname{vol}_q\) one then gets \(K(N)=0\).

Take an invariant transverse vector \(V\) with \(V(I)=1\) (average any such vector under \(K\)). Split \(V=N\nu+A\) with \(A\) tangent, and choose orientations consistently. The second fundamental form \(L\) of the flux torus satisfies
\[
              2NL=(\mathcal L_Vg)|_{TT}-\mathcal L_A q .
\]
The first term is invariant: on tangential slots it is the transverse derivative of the invariant family \(q\) in the trivialization given by \(V\), where \([K,V]=0\). With \(W=[K,A]\) this gives \(\mathcal L_K L=-N^{-1}\operatorname{sym}\nabla^q W^\flat\). Also \(q(B,A)=\alpha(V)\) is invariant, so \(q(B,W)=0\), and \(W\) has zero circle average. If \(W=0\) on a torus the ambient strain there vanishes: both the normal lapse and the tangential metric are invariant and the remaining tangential shift has zero Lie derivative.

In three dimensions (1) is the full Codazzi equation on the two-dimensional leaf. Lie differentiation by the intrinsic isometry \(K\) preserves its covariant derivative. It follows that
\[
         H=N^{-1}\operatorname{sym}\nabla^qW^\flat
                     \quad\text{is a Codazzi tensor on }(T_I,q).        \tag{2}
\]
In \(\operatorname{sym}\nabla\), symmetrization includes the factor \(1/2\). It suffices to prove that (2) has no nonzero fibre mode perpendicular to \(B\) on a torus of varying strength.

## The two periodic Codazzi equations

On the cover of a fixed torus take the arclength \(u\) of the base circle, using its \(q\)-orthogonal lifts, and an angle \(t\) with \(K=\partial_t\). Then
\[
 q=du^2+l(u)^2dt^2,\qquad B=b(u)\partial_u+F l(u)^{-2}\partial_t .
\]
Here \(l>0,\ b\ne0\), and the identification on going around the meridian can shift \(t\) by a constant. All base scalars are periodic in \(u\). The torus density determined by \(i_V\mu\) is \(Nl\,du\,dt\); the divergence equation for a vector tangent to all tori gives \(Nlb=\mathrm{constant}\ne0\) on this torus. One can obtain this identity in any product chart with \(I\) as its first coordinate and then change coordinates on the single torus.

First suppose \(F\ne0\). For an integer mode \(k\ne0\), write
\[
 W_k=e^{ikt}w(u)(\partial_u-m\partial_t),\quad
 m=b/F,\quad Q=lm,\quad p_1=l'/l,\quad n_1=N'/N,\quad
 d=l(l''-n_1l').
\]
In particular \(Q'/Q=-n_1\). Suppress the common exponential in the components \(H_{ij}\) of (2), with indices \(1=u,\ 2=t\). The formula for the Lie derivative of \(q\) gives
\[
 H_{11}=\frac{w'}{N},\quad
 H_{12}=\frac{ik w-l^2(mw)'}{2N},\quad
 \frac{H_{22}}{l}=\frac{(l'-ikQ)w}{N}.
\]
Using \(\Gamma^t_{tu}=l'/l,\ \Gamma^u_{tt}=-ll'\), the two Codazzi equations are exactly
\[
 (lH_{12})'=ik\,lH_{11},\qquad
 (H_{22}/l)'=ik\,H_{12}/l+l'H_{11}.                                   \tag{3}
\]
The second gives a scalar ODE, regular since \(kQ\ne0\),
\[
 w'=(3n_1-p_1-iM)w,\qquad M=\frac{k^2+2d}{klQ}.
\]
A nontrivial mode is therefore nowhere zero on the meridional cover. Substitution gives \(H_{12}=w(U+iZ)/N\), where \(U=lQ(p_1-n_1)\) and \(Z=k+d/k\). After dividing by \(lw/N\), the first equation of (3) becomes
\[
        (U+iZ)' +(2n_1-iM)(U+iZ)=ik(3n_1-p_1-iM).
\]
All of \(U,Z,M,n_1,p_1,d\) are real. The imaginary part, after multiplication by \(k\), is
\[
           d'+(4n_1-2p_1)d=0,
     \qquad (l'/N)'=\frac{d}{lN}=\frac{c\,l}{N^5}
\]
for a real constant \(c\). Integrate over the meridian. Positivity of \(l,N\) first gives \(c=0\), then \(l'=\mathrm{constant}\cdot N\), hence \(l'=0\). The real part of (3) now reduces to \(U'+2n_1U=0\) with \(U=-lQ n_1\), so \(N''/N=n_1'+n_1^2=0\). Periodicity forces \(N\) constant. It follows that \(b\), and thus \(E=b^2+F^2/l^2\), are constant on that torus. This contradicts varying strength. The argument eliminates every \(k\ne0\), independently of the shift in \(t\) around the meridian. The zero mode of \(W\) vanishes by construction, proving the theorem for \(F\ne0\).

## What changes when \(F=0\)

Now \(W_k=e^{ikt}w(u)\partial_t\). The three entries are \(H_{11}=0,\ H_{12}=l^2 w'/(2N),\ H_{22}=ik l^2 w/N\). The first equation of (3) gives \(w'=\mathrm{constant}\cdot N/l^3\). A nonzero constant would require trivial phase on one meridional circuit because \(w'\) has the same unit phase multiplier as \(w\). But then the positive integral of \(N/l^3\) contradicts periodic \(w\). Therefore \(w'=0\), and the second equation forces \(l/N\) to be constant for any surviving nonzero mode. In particular, for the full tensor \(\mathcal L_K L\) only its \(tt\) entry can survive. If a mode survives, this entry has a nonzero Fourier coefficient at every \(u\); both \(L_{uu}\) and \(L_{ut}\) are \(K\)-invariant.

If the ambient tangent sectional curvature vanishes, the Gauss equation is \(L_{uu}L_{tt}-L_{ut}^2=l^2 K_q\) with \(K_q=-l''/l\). Differentiating in \(t\) forces \(L_{uu}=0\) at every \(u\) when a mode survives. It follows that \(K_q\le0\), i.e. \(l''\ge0\). Periodicity gives \(l\) constant, then \(N\) and \(b\) constant. This contradicts a varying-strength torus and proves the stated extension.

The area assumption controls one of the two fibre functions. The proof solves for the other using only flux-normal curvature and periodicity. Without the area assumption neither \(q\) nor its Levi-Civita derivative is generally \(K\)-invariant. In particular one cannot infer (2) from the two magnetic Codazzi equations or from area preservation on just one isolated torus.

## Each of the two flux-normal equations is necessary for this criterion

Both individual countermodels below have **nonzero pressure, \(F=1\), rank two everywhere**, constant orbit speed on each \(K\)-circle, compact varying-strength tori, and closed magnetic lines. Thus (1) is inclusion-minimal among its two indicated meridional and circle components **under the area hypothesis**. This says nothing about redundancy after adding curvature equations from other blocks.

Use coordinates \((I,u,t)\), \(0<I<1/4\), with both angles of period \(2\pi\). Pick positive periodic \(l,N,b\) as below so \(Nlb=1\). Put
\[
 q=du^2+l^2dt^2,\quad K=\partial_t,\quad B=b\partial_u+l^{-2}\partial_t,\quad
 V=\partial_I,\quad
 g=N^2dI^2+q_{ij}(dx^i+A^i dI)(dx^j+A^j dI),\quad (x^1,x^2)=(u,t).
\]
Let \(P(I)\) be a primitive of
\[
 P'(I)=-\frac{\int_0^{2\pi}\partial_I b\,du}{\int_0^{2\pi}Nl\,du},\quad
 e(I,u)=\int_0^u(\partial_I b+P' Nl)\,du',
\]
where the integrand is evaluated at \(u'\). It has zero period, hence \(e\) is single-valued. Choose a real shift
\[
 A=(e/b)\partial_u+
       \Re\{e^{it}w(I,u)(\partial_u-b\partial_t)\}.
\]
Then \(B^\flat=b\,du+dt+e\,dI,\ dB^\flat=-P' Nl\,dI\wedge du\), and \(\mu=Nl\,dt\wedge dI\wedge du\). These give \(i_Ki_B\mu=dI\), \(\operatorname{curl}B=-P'K\), and the full pressure system with \(p=P(I)\). The last term of \(A\) is perpendicular to \(B\) and has genuine fibre dependence, so \(K\) is not Killing. Its torus area is invariant. The second fundamental form is \(L=(\partial_Iq-\mathcal L_A q)/(2N)\). Its single nonconstant Fourier harmonic solves whichever of (3) is satisfied by the displayed \(w\) (the sign and constant mode factor do not affect these homogeneous equations).

1. **Retain \(\operatorname{Ric}(\nu,\partial_t)=0\).** Take \(b=2+I/4+(1/2+I)\cos u,\ l=N=b^{-1/2},\ w=l^2e^{-iu}\). The first equation in (3) holds since \(H_{12}=i w/N\) and \(l/N=1\). The mean part of \(L\) has zero \(ut\) component, so it satisfies the first equation as well. Here \(E=b^2+b\), and \(B(E)=b(2b+1)b_u\); the pair has rank two because the Jacobian of \(b,b_u\) in \(I,u\) is \(-(1/2+I)(1+\cos u/4)\ne0\). The magnetic advance in \(t\) per circuit in \(u\) is \(2\pi\), and \(P'\ne0\) since the mean of \(b\) has derivative \(1/4\).
2. **Retain \(\operatorname{Ric}(\nu,\partial_u)=0\).** Take \(l=1,\ N=1+(1/2+I)\cos u,\ b=N^{-1}\), and \(w=N^3\exp(-i\int_0^u N(I,v)\,dv)\). This solves the second equation of (3), since \(d=0\) and its ODE here is \(w'=(3N'/N-iN)w\). The mean part of \(L\) has only a \(uu\) component; it satisfies the second equation as \(l'=0\). The advance \(\int_0^{2\pi}N\,du=2\pi\) closes both this mode and the magnetic lines. The integral of \(b\) is \(2\pi/\sqrt{1-(1/2+I)^2}\), hence \(P'\ne0\). Now \(E=b^2+1,\ B(E)=2b^2 b_u\); \(N,N_u\) are translated polar coordinates of radius \(1/2+I\), and changing from \(N,N_u\) to \(b,b_u\) is invertible. The pair again has rank two everywhere.

For the claimed association between (3) and the components, the first equation is \(\nabla_u L_{tu}-\nabla_t L_{uu}=0\); the second is \(\nabla_u L_{tt}-\nabla_t L_{ut}=0\). Contracted Codazzi pairs the first with \(\partial_t\) and the second with \(\partial_u\). Each model has nonzero curvature somewhere because the theorem forbids satisfying both equations. The models are regular shells and do not prescribe a filled axis.

## The mixed pair without the area hypothesis on a shell

Here is a short vacuum counterexample on a varying-strength regular shell; this last construction has magnetic rank one. Take coordinates \((I,\theta,t)\), \(B=\partial_\theta\), \(K=\partial_t\), and \(\alpha=E(\theta)d\theta+dt\) with \(E>0\) nonconstant and periodic. For any positive periodic \(s(\theta,t)\) that varies with \(t\), put
\[
 q=E^{-1}\alpha^2+s^2dt^2,\qquad
 N=(\sqrt E\,s)^{-1},\qquad g=N^2dI^2+q .
\]
Then \(B^\flat=\alpha,\ \operatorname{vol}_g=dt\wedge dI\wedge d\theta,\ i_Ki_B\mu=dI\), and \(d\alpha=0\). The two flux-normal mixed Ricci components both vanish because the \(I\)-tori are totally geodesic. Their area is \(\sqrt E\,s\,d\theta\,dt\) and the \(K\)-loop is nonconstant. For an explicit curved choice take \(s=s(t)>0\) nonconstant. In the orthogonal coordinate \(\chi=t+\int E\,d\theta\) the geometry remains smooth. More directly, if the metric were flat throughout then the totally geodesic torus would be intrinsically flat, and its positive normal lapse would have vanishing intrinsic Hessian by the normal curvature formula for an \(I\)-independent leaf metric. A harmonic function on a compact torus is constant, contradicting the variation of \(N\). Here \(F=\alpha(K)=1\), and \(E,B(E)\) both depend only on \(\theta\). Thus unrestricted torus-area symmetry does not follow from this curvature pair on all regular vacuum shells. Its status on a general rank-two, closed-core, flat Euclidean germ is a separate matter.
