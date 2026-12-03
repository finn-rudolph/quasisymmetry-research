# What the contracted Bianchi identities propagate

Evidence for all propositions below is **CLAIM**, with proofs here, internally checked, pending referee review. These are implications between curvature equations. Even where a subsystem forces flatness, the passage from flatness to rigidity of the fibre loop is still the open vacuum or pressure problem. All arguments are intrinsic and allow a curved ambient metric.

Use the bundle of X76, §4. Write \(E=g(B,B)>0\), \(\alpha=B^\flat\), \(n=B/\sqrt E\), \(A=\alpha(K)\), and \(p=P(\Psi)\). Both vector fields and \(\alpha,E,p\) are invariant under the circle generator \(K\). Use \(\operatorname{div} B=0\) and the force equation \(\nabla_BB=\nabla(p+E/2)\). Write \(C\) for the two mixed equations \(\operatorname{Ric}(n,n^\perp)=0\), and \(D\) for the two equations \((\operatorname{Ric}|_{n^\perp})^\circ=0\). The remaining scalars have three useful representatives. These are \(\rho=\operatorname{Ric}(n,n)\), the transverse trace \(t=\operatorname{tr}_{n^\perp}\operatorname{Ric}\), and \(R=\rho+t\). The intrinsic Gauss curvature defect of an equipotential leaf equals the sectional curvature of its tangent plane and hence equals \(-\mathsf G(n,n)\), where \(\mathsf G=\operatorname{Ric}-(R/2)g\) is the Einstein tensor. Thus \(\mathsf G(n,n)=(\rho-t)/2\). The three choices \(t,R,\mathsf G(n,n)\) have equivalent vanishing when \(\rho=0\); they are different choices when \(\rho\) is free.

## Four block equations and one exact one-form

Under \(C,D\) there are scalar functions \(\lambda,f\) with
\[
 \operatorname{Ric}=\lambda g+f\alpha^2,\qquad
 \rho=\lambda+fE,\qquad R=3\rho-2fE.
\]
There is no invariance assumption on \(\rho\) or \(f\). The contracted Bianchi identity \(\operatorname{div}\operatorname{Ric}=dR/2\) gives
\[
 \boxed{\quad d\rho=f\,dH+2B(f)\alpha,\qquad H=E+2p. \quad} \tag{1}
\]
Indeed \(\operatorname{div}(f\alpha^2)=B(f)\alpha+f\,d(p+E/2)\). Substitution cancels \(d\lambda\) and gives (1). Equation (1) accounts for all three contracted Bianchi equations under \(C,D\).

**Vacuum classification.** On the rank-two chart of (N), choose \(s=\chi,\alpha=ds\) and \(G=B(E)\). Since \(d(s,E,G)\) is a coframe, (1) gives \(\rho=\rho(s,E)\), \(f=\rho_E\). Its \(ds\) coefficient reads
\[
 \rho_s=2E\rho_{Es}+2G\rho_{EE}.
\]
Independence of \(G\) gives \(\rho_{EE}=0\). If \(\rho=h(s)E+c(s)\), the last equation gives \(c'=h'E\), hence \(c'=h'=0\). Consequently
\[
             \operatorname{Ric}=c g+h\,d\chi^2.                         \tag{2}
\]
The two constants agree on overlapping charts on connected rank-two regions. The converse algebraic implication is immediate. In particular \(C,D\) leave at most a two-constant Ricci defect on the vacuum chart. This statement does not construct QS metrics realizing the two constants.

**A fifth scalar in vacuum or pressure.** Assume \(A\ne0\) and \(BE\ne0\) on a dense subset of a connected shell; equivalently one can use analyticity to continue vanishing from one nonempty open set. Regular tori with varying strength have points with \(BE\ne0\) since the projected field travels around the entire base circle. Suppose the additional equation says \(\rho=\kappa fE\), where \(\kappa\) is a real constant. Evaluating (1) on \(B\) and \(K\) gives
\[
 (\kappa-2)E Bf=(1-\kappa) f BE,\qquad
              \kappa E Kf=2A Bf.                                        \tag{3}
\]
For \(\kappa\ne0,1,2\) these give \(Kf=c_\kappa A(BE)f/E^2\) with \(c_\kappa=2(1-\kappa)/(\kappa(\kappa-2))\ne0\). The real coefficient is constant around each closed fibre. Periodicity gives \(f=0\) on any fibre where the coefficient is nonzero. Thus \(\operatorname{Ric}=0\). At \(\kappa=2\), (3) directly gives \(f BE=0\). At \(\kappa=0\), (1) on \(K\) gives \(Bf=0\), and its remaining part gives \(f dH=0\), again forcing \(f=0\).

The exceptional value \(\kappa=1\) means \(\lambda=0\), or \(t=0\). Here (3) and (1) give \(Bf=0,\;df=2f\,dp/E\). The latter is a linear transport equation along every path. If \(dE\wedge dp\ne0\) anywhere, taking its exterior derivative gives \(f=0\) there, hence everywhere on the connected region. This applies on a nonisodynamic regular pressure shell with \(P'\ne0\). In vacuum it gives only \(f=\mathrm{const}\), the allowed residual \(f d\chi^2\) of (2).

Thus, in addition to \(C,D\), each of \(\rho=0\), \(R=0\), and \(\mathsf G(n,n)=0\) suffices for full flatness under these assumptions. They correspond to \(\kappa=0,2/3,2\) respectively. The transverse trace \(t=0\) suffices in nonisodynamic pressure. In vacuum it leaves the one constant just described. On the normalized vacuum axis rank-two chart, classification (2) also proves each listed implication directly without the periodicity assumption.

## Field-line return criterion in pressure

First, averaging (1) over the circle gives \(B\langle f\rangle=0\) by evaluating on \(K\), and \(d\langle\rho\rangle=\langle f\rangle dH\). Where \(BE\ne0\), \(dH\ne0\); exterior differentiation forces \(d\langle f\rangle\) to be proportional to \(dH\), and contraction with \(B\) forces this proportionality to vanish. With the preceding density or analyticity assumption, \(\langle f\rangle=c\) and \(\langle\rho\rangle=cH+d\) for constants \(c,d\).

Fix a compact regular torus, assume \(A\ne0\), and choose a \(2\pi\)-angle \(\theta\) with \(b=a\,\partial_\theta\) for constant \(a\ne0\) on this torus. Since \(d\alpha|_T=0\) by the full profile equation (equivalently \(d\alpha(B,K)=0\)), there is an angle \(x\) on the cover with \(\alpha|_T=A\,dx\) and \(Kx=1\). Increasing \(\theta\) once at fixed original bundle angle increases \(x\) by \(\eta\). Here \(\eta\) is defined modulo \(2\pi\), which causes no ambiguity below. In \((\theta,x)\) coordinates,
\[
 B=a\partial_\theta+(E/A)\partial_x,\quad
 \rho_\theta=E' f,\qquad \rho_x=2Aa f_\theta+2E f_x .
\]
For the mode \(e^{ikx}\), \(k\in\mathbb Z\setminus\{0\}\), eliminate \(\rho_k\) by differentiating the second equation in \(\theta\). With \(Q=E/(2Aa)\) one obtains
\[
 f_k''+2ikQf_k'+ikQ'f_k=0,\qquad
 y_k''+k^2 Q^2 y_k=0,\qquad y_k=e^{ik\int_0^\theta Q}f_k .
\]
Periodicity in the original angles requires \(f_k(\theta+2\pi)=e^{-ik\eta}f_k(\theta)\) and the same for \(f'_k\). The monodromy of the real Hill equation for \(y_k\) has determinant one, by its constant Wronskian. A necessary condition for a nonzero \(k\)-th mode is thus
\[
 \operatorname{tr}M_k
       =2\cos\left(k\left[\int_0^{2\pi}Q\,d\theta-\eta\right]\right).   \tag{4}
\]
For eigenvalues \(1\) or \(-1\) this condition still gives an eigenvector, even if there is a Jordan block. It is a test of the tangential Bianchi equations, and leaves the transverse equation to be imposed. If for every \(k\ne0\) the test fails on some open subinterval of an analytic connected shell, analyticity kills each mode throughout the shell. The averaged formula then becomes pointwise and gives \(\operatorname{Ric}=(2cp+d)g+c\alpha^2\). A normalized vacuum or pressure metric being flat passes (4) vacuously for its zero residual. The test concerns variation of curvature around fibres; it cannot test variation of a flat metric itself.

## If the mixed components are the only free ones

Assume vacuum, \(\rho=t=0\), and \(D\), allowing both equations \(C\) to fail. Then
\[
       \operatorname{Ric}=\alpha\otimes\zeta+\zeta\otimes\alpha,
           \qquad \zeta(B)=0 .
\]
Set \(V=\zeta^\sharp\). Here \(R=0\), so \(\operatorname{div}\operatorname{Ric}=0\). The identities \(d\alpha=0,\operatorname{div}B=0\) turn this into \(\mathcal L_B\zeta+(\operatorname{div} V)\alpha=0\). Evaluating on \(B\) yields \(\operatorname{div} V=0\) and then \(\mathcal L_B\zeta=0\).

**Sheared filled tube.** Assume the tori fill a tube about a regular elliptic magnetic axis and the rotation number of \(B\) varies analytically with the flux \(I\) on the regular interval. Straight angles give \(B=a(I)\partial_\theta+c(I)\partial_\phi\), \(a\ne0\). Such angles follow directly by choosing action-angle coordinates for the planar Hamiltonian field and changing the fibre angle by a periodic primitive to make its vertical drift constant on each torus. The irrational tori are dense. Invariance of \(\zeta\) implies its angular coefficients are constant along \(B\) and hence are flux functions by density. For the radial coefficient, average the \(dI\) component of \(\mathcal L_B\zeta=0\) on each torus with its straight angular measure. This gives \(a'\zeta_\theta+c'\zeta_\phi=0\), while \(\zeta(B)=0\) gives \(a\zeta_\theta+c\zeta_\phi=0\). Where \((c/a)'\ne0\) both coefficients vanish. By analyticity of nonconstant \(c/a\) such tori are dense, and both vanish throughout. Thus \(\zeta=h(I)dI\), using density once more for its radial coefficient. By the divergence theorem on the solid tube inside \(T_I\),
\[
    0=\int_{T_I}g(V,\nu)\,dA
       =\pm h(I)\int_{T_I}|\nabla I|\,dA .
\]
Positivity gives \(h(I)=0\). Hence this four-component subsystem implies full flatness on the sheared vacuum tube. The zero-flux step also works on a shell if zero flux through one torus is imposed. Without filling or a boundary condition the two algebraic implications give only a constant flux, which can be nonzero. For constant rotation number the argument to eliminate the angular coefficients fails. Neither constant shear nor any prescribed sign of shear was assumed in (1)–(4); the variation assumption here is separate.

**One mixed equation on a filled tube, also with pressure.** Continue to impose \(\rho=t=0,D\), and add just \(\operatorname{Ric}(B,K)=0\), with no assumption on the rotation number. Then the other mixed equation propagates throughout any filled regular elliptic tube. Assume the condition holds throughout the tube, not only on the axis where \(B,K\) are collinear. Write again \(\operatorname{Ric}=\alpha\otimes\zeta+\zeta\otimes\alpha,\ \zeta(B)=0,\ V=\zeta^\sharp\). In general
\[
   \mathcal L_B\zeta+i_Vd\alpha+(\operatorname{div}V)\alpha=0 .
\]
Indeed \(\operatorname{div}\operatorname{Ric}
=\nabla_B\zeta+\nabla_V\alpha+(\operatorname{div} V)\alpha\), and the identity follows from torsion freeness. Evaluating on \(B\) and using \(i_Bd\alpha=dp\) gives \(E\operatorname{div}V=V(p)\). The imposed mixed equation is \(E\zeta(K)=0\). Since the tangent space to a regular torus is spanned by \(B,K\), this leaves only \(\zeta=h\,dI\), where \(I\) is a smooth outward-increasing flux, for instance a signed \(\Psi\) that is zero on the elliptic core. The scalar \(h\) is smooth on the regular shell. It need not be bounded at the axis. Put \(V_+=|h|\nabla I\), which has norm \(|V|\). On each compact subannulus the weak derivative chain rule for the absolute value yields
\[
     \operatorname{div}V_+
             =\frac{p'(I)}{E}|h|\,|\nabla I|^2 .
\]
At \(h=0\) this equality holds almost everywhere by the Lipschitz chain rule; equivalently one may regularize \(|h|\) on a compact annulus. The outward flux \(\Phi(I)=\int_{T_I}|h|\,|\nabla I|\,dA\) is nonnegative. The divergence theorem between two regular values and the coarea formula give for almost every \(I>0\)
\[
  |\Phi'(I)|\leq\sup_{T_I}|p'(I)/E|\,\Phi(I).
\]
On a regular elliptic filling with \(E>0\) smooth through the axis and \(p\) a smooth profile of this flux, the multiplier is locally bounded down to \(I=0\). The torus areas shrink to zero in Morse–Bott disk coordinates. As \(V\) is bounded through the core, \(\Phi(I)\le\sup|V|\,\operatorname{area}(T_I)\to0\). Gronwall on \([\epsilon,I]\), followed by \(\epsilon\downarrow0\), gives \(\Phi=0\). Thus \(V=0\), and all Ricci components vanish. In vacuum \(\Phi\) is simply constant on the regular interval, with zero core limit. This uses definiteness and the filling, and does not answer whether the pair \(\{\rho,\operatorname{Ric}(B,K)\}\) alone suffices.

On the common branch \(A\ne0\), the fifth equation can instead be \(\operatorname{Ric}(K,K)=0\), since here \(\operatorname{Ric}(K,K)=2A\zeta(K)\). This addresses both original X65 component choices at the five-equation level.

There is also a local pressure version, requiring the full profiles and no filling. Evaluate the one-form equation on \(K\) using \([B,K]=0,\ i_Kd\alpha=-A'(\Psi)d\Psi\). It reads
\[
    B(\zeta(K))=-\big(A'(\Psi)+A(\Psi)P'(\Psi)/E\big)\,V(\Psi).
\]
With \(\zeta(K)=0\) and \(\zeta=h\,d\Psi\), the coefficient times \(h|\nabla\Psi|^2\) vanishes. If \(A P'\ne0\) and \(E\) varies on a regular torus, this coefficient is nonzero somewhere on the torus. On a connected analytic shell it then forces \(h=0\) by analytic continuation. In the smooth setting the same conclusion follows if the nonvanishing set of the coefficient is dense.

## If only transverse trace-free components are free

In vacuum impose \(\rho=t=0\) and \(C\). The remaining Ricci tensor \(T\) is transverse to \(n\) and trace-free. Work on any local equipotential surface \(Q_s\), normal \(n\), lapse \(N=E^{-1/2}\), second fundamental form \(L(X,Y)=g(\nabla_Xn,Y)\). The contracted Bianchi identity gives \(\operatorname{div}_g T=0\). In its normal component this is \(T:L=0\). In tangential components it is \(\operatorname{div}_{Q_s}T=T(\nabla_n n,\cdot)\). The vacuum force equation gives \((\nabla_n n)^\flat=-d_{Q_s}\log N\), hence
\[
    T:L^\circ=0,\qquad \operatorname{tr}_{Q_s}(NT)=0,\qquad
                    \operatorname{div}_{Q_s}(NT)=0.                    \tag{5}
\]
In isothermal coordinates \(z=u+iv\) on a leaf, a trace-free tensor is \(\Re(q\,dz^2)\); the two divergence equations reduce to the Cauchy–Riemann equations for \(q\). Thus \(NT\) is the real part of a holomorphic quadratic differential. Off its zeros choose a conformal coordinate with that differential \(dz^2\), by integrating a local holomorphic square root. Orthogonality in (5) makes \(L^\circ\) purely off-diagonal there. Rotating the conformal coordinates by \(\pi/4\) then diagonalizes \(L\). In particular wherever \(T\ne0\) and \(L^\circ\ne0\), the leaf has local conformal curvature-line coordinates, i.e. it is isothermic there. If a leaf contains an open set violating this condition, holomorphic uniqueness forces \(T\) to vanish throughout its connected leaf. A family of such leaves with an accumulation point in an analytic tube forces flatness by analytic continuation. A single disk can support many holomorphic quadratic differentials, so the topology alone supplies no vanishing theorem. Umbilics impose no pointwise restriction in the first part of (5).

## A closed-fibre identity for the actual strain at an elliptic vacuum core

This argument uses the traceless evolution equations and the curvature of the space of fixed-area metrics. It gives a sign criterion, with a remaining source term even in Euclidean space. Work on the cover in the vacuum gauge \(s=\chi,\ K=\partial_s,\ \alpha=ds\), allowing the period to be \(L\). The normal time field is \(Z=B/E\); put \(N=E^{-1/2}\). Moving the transverse labels by \(Z\) gives \(g=N^2ds^2+q_s\) in material coordinates, with no shift. In this section \(\mathcal L=(2N)^{-1}q^{-1}q'\) denotes the shape endomorphism, prime denotes material \(s\)-derivative, and \(\theta=\operatorname{tr}\mathcal L\). The harmonic equation for \(s\) gives \((\log\sqrt{\det q})'=N\theta=(\log N)'\).

Let \(H=(\det q)^{-1/2}q\) in a fixed initial frame. The target of \(H\) is the positive symmetric \(2\times2\) determinant-one matrices, with metric \(\langle X,Y\rangle_H=\frac12\operatorname{tr}(H^{-1}XH^{-1}Y)\), of curvature \(-1\). In fact writing \(H\) with eigenvalues \(e^r,e^{-r}\) and eigenvectors at angles \(\phi/2,\phi/2+\pi/2\) gives the polar metric \(dr^2+\sinh^2r\,d\phi^2\). The material velocity is \(H^{-1}H'=2N\mathcal L^\circ\).

With ambient curvature convention \(\operatorname{Ric}_{ij}=R^k{}_{ikj}\) giving the round sphere positive Ricci curvature, normal evolution gives
\[
  \mathcal L'=-N\mathcal L^2
       -(\operatorname{Hess}_{q}N)^\sharp
       -N\big[g(R(\cdot,n)n,\cdot)|_{n^\perp}\big]^\sharp .
\]
For instance, differentiating \(\nabla_X n\) using \([\partial_s,X]=0\) and \(\nabla_{\partial_s}n=-\nabla_q N\) gives this formula after differentiating the inverse metric. In dimension two \((\mathcal L^2)^\circ=\theta\mathcal L^\circ\); in ambient dimension three the last endomorphism has the same transverse trace-free part as \(\operatorname{Ric}|_{n^\perp}\). Consequently
\[
 (H^{-1}H')'=-2N\,U,\qquad
 U=\big[q^{-1}(\operatorname{Hess}_{q}N+
                          N\operatorname{Ric}|_{n^\perp})\big]^\circ .   \tag{6}
\]
All transverse quantities on the right are pulled back in the same material labels. The left side, multiplied on the left by \(H\), is hyperbolic covariant acceleration. Thus the traceless evolution equations set precisely the Ricci term in \(U\) to zero. The equipotential Hessian remains.

On the entire axis use the fixed disk trivialization of X65. Write \(P\) for the derivative at the disk center of the projected vector field \(b/E\), \(H_{\rm ph}(s)\) for its area-normalized physical core metric, and \(D_\tau=e^{\tau P}\). The center is fixed and the variational equation of the autonomous projected flow has constant coefficient \(P\). The center is elliptic, hence \(P\) is conjugate to a nonzero skew matrix and \(\det D_\tau=1\). Starting the material motion at fibre phase \(c\) gives
\[
       H(\tau,c)=D_\tau^{\mathsf T}\,H_{\rm ph}(c+\tau)\,D_\tau .
\]
Here \(H(\tau+L,c)=D_L^{\mathsf T}H(\tau,c)D_L\); every vector field obtained by phase or time differentiation has the corresponding isometric endpoint identification. Write \(Y=\partial_cH,\ V=\partial_\tau H,\ \mathcal F=\nabla_\tau V=-2NHU\). The field \(Y\) is the actual fibre derivative of the normalized metric transported to the initial labels. Covariantly differentiating \(\mathcal F\) in \(c\) gives the inhomogeneous Jacobi equation. Pairing with \(Y\) and integrating by parts with the endpoint identification gives
\[
 \boxed{\quad
 \int_0^L
 \left(|\nabla_\tau Y|^2+|Y|^2|V|^2-\langle Y,V\rangle^2\right)\,d\tau
     =-\int_0^L\langle\nabla_c\mathcal F,Y\rangle\,d\tau .
 \quad}                                                               \tag{7}
\]
The second nonnegative term on the left is exactly the contribution of sectional curvature \(-1\).

**Sign criterion.** Suppose \(D_L\ne\pm I\). If the right side of (7) is nonpositive for one starting phase, the physical core loop is constant. Indeed equality gives a parallel \(Y\), collinear with \(V\) whenever \(V\ne0\). If \(Y\) is nonzero anywhere then it has constant nonzero norm. The difference \(V-Y\) is the vector field of the elliptic rotation generated by \(P\) on the hyperbolic plane. Away from its unique center \(O\) this vector is nonzero. Both \(Y\) and \(V\) there must be tangent to the rotation circles about \(O\). Consequently the distance to \(O\) is constant on each component away from \(O\), and an orbit meeting \(O\) must stay at \(O\) or stay at a positive fixed distance on an entire connected interval of definition. A nonzero parallel tangent to a fixed positive-radius circle cannot move along that circle with \(V\ne0\), since the geodesic curvature is \(\coth r\ne0\). Thus \(V=0\) on such a circle. A constant material \(H\) must be fixed by \(D_L\); by the noncentral-return hypothesis its only fixed point is \(O\). The resulting \(H=O\) also gives \(Y=V-P^\#=0\), where \(P^\#\) is the elliptic rotation field. This excludes nonzero \(Y\) and proves the criterion. At central return a constant material \(H\ne O\) can correspond to a rotating physical loop, which explains the exception.

In particular (7) is strictly positive for every nonconstant physical core loop with noncentral elliptic return. Such data occur among X65's Euclidean-matched examples. On its fixed-length near-planar axes admitting elliptic level-2 data, X65, §1, equation (4), gives \(|b|+\overline{p_1^2}+w^2\overline{y^2}=2w\overline{y\tau_{\rm Fr}}\), in its notation with \(b=h_F<0,\ y=\kappa^{-2}\), level-2 coefficient \(p_1\), and Frenet torsion \(\tau_{\rm Fr}\). Here \(y\) stays bounded above and away from zero and \(\tau_{\rm Fr}\) tends uniformly to zero. Consequently \(w\to0,\ |b|\to0\), and the core angle \(L\sqrt{-b}\) lies strictly between \(0\) and \(\pi\) for sufficiently close axes. X65's Euclidean-matched core loop is nonconstant. Thus the combined source \(\mathcal F\) in (7) has the asserted strictly positive integrated effect on both the X65 and the two-scalar curved models realizing those data, regardless of the free off-axis data. In a flat model only the \(\operatorname{Hess}_{q}N\) source would remain. No sign for its phase derivative follows here. Setting that source to zero, or assuming its required sign, would be an additional hypothesis beyond the Ricci equations. Neither (7) nor (4) proves (N).

The resonant exception occurs in this lane's [explicit evolution model](evolution.md). Its material slice metric is \(N\delta\) in the fixed spatial labels transported by \(Z=\partial_s\). It has \(U=0\) everywhere, hence both sides of (7) vanish, even though its physical transverse metric varies around the core. In the section with \(K=\partial_s\) the linearized projected flow has identity return over the longitudinal period. This example prevents dropping the noncentral-return assumption from the sign criterion.
