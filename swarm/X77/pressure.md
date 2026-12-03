# Pressure models for curvature subsystems

These are intrinsic analytic metrics. The results below are CLAIMs pending referee review. Write \(h=|B|^2\), \(F= g(B,K)\), and \(p=P(\Psi)\) in X76's bundle convention.

## A pressure tube with \(\operatorname{Ric}(B,B)=R=0\)

Let \(t\) have period \(2\pi\), \(w\ne0\), \(c<0\), and take
\[
 \omega=w^{-1}dx\wedge dy,\qquad
 b=y\partial_x+cx\partial_y,\qquad
 \Psi=(cx^2-y^2)/(2w),\qquad h=1+x.
\]
Take \(F=1+\delta\Psi,\ P=\epsilon\Psi,\ a=L(x,y)dy\) and put
\[
 v=(h-cxL)/F,\qquad
 L_x=-(\epsilon+\delta(h-cxL)/F)/w,\qquad L(0,y)=0 .
\]
This linear ODE gives an analytic \(L\), even in \(y\), depending analytically on \(\epsilon,\delta\). Restrict the disk so \(h,F>0\). Then \(i_b\omega=-d\Psi,\ da=-(P'+F'v)\omega\). Set \(K=\partial_t,\ B=b+vK,\ \alpha=Fdt+a,\ \mu=dt\wedge\omega\). In particular \(\alpha(B)=h\).

Use the invariant transverse frame \(E_i=\partial_i-a_iK/F\) of \(\ker\alpha\), \(i=x,y\). Define \(g(B,B)=h,\ g(B,E_i)=0\). Prescribe its inverse transverse block by
\[
 (g(E_i,E_j))^{-1}=
 \begin{pmatrix}A&C\\ C&(C^2+F^2 w^2/h)/A\end{pmatrix},\qquad A>0 .
\]
Since \(\mu(B,E_x,E_y)=h/(Fw)\), the determinant gives the prescribed volume in the orientation of \(\mu\). Also \(B^\flat=\alpha\). These are precisely X76 (6)–(7), so the full profile and equilibrium equations hold for every such \(A,C\). At \(\epsilon=\delta=0\) this is the metric in X65 (9).

The same two-equation Cauchy problem as in the vacuum gives analytic models with both curvatures zero. Specifically,
\[
 \operatorname{Ric}(B,B)=\Delta_g(p+h/2)-\operatorname{tr}((\nabla B)^2).
\]
This follows by taking the divergence of \(\nabla_B B=\nabla(p+h/2)\), commuting a pair of covariant derivatives and using \(\operatorname{div} B=0\). The right hand side uses only first derivatives of \(A,C\). All metric coefficients and both PDE are analytic in the parameters. At zero parameters the coefficient of \(C_y\) in the first equation is \(1/2\) on the core, and the coupled normal determinant for this equation and \(R\) at \(dy\) is \(-(C^2+w^2)/(2A^2)\). First solve the first-order equation for \(C_y\). Its derivative in \(y\) eliminates \(C_{yy}\) from the scalar equation, whose coefficient for \(A_{yy}\) is nonzero by this determinant. The reduced analytic Cauchy system, with data \(A,A_y,C\) on \(y=0\), thus persists for sufficiently small \(|\epsilon|+|\delta|\). The differentiated tangential derivatives that arise after substitution have the same Cauchy orders as in the vacuum proof. One can use the first-order reduction in the vacuum argument in this lane. Compactness of the initial core gives uniform parameter and tube neighborhoods; uniqueness makes the solution periodic. Solutions are analytic in the parameters, also treating the parameters as passive Cauchy variables.

Choose Cauchy data with \(A(t,0,0)\) nonconstant, and a nonzero omitted curvature component in the vacuum model as in the vacuum construction. The loop on the pressure axis remains nonconstant by the Cauchy values, and nonzero curvature persists at the witness point by parameter continuity, after keeping that point in the common solution domain. Alternatively the same pointwise free-data curvature witness used on the vacuum Cauchy surface persists at small parameters. Both \(\epsilon,\delta\) may be nonzero. Every nearby punctured flux torus has varying \(h\), with \(Bh=y\) and \(B^2h=cx\). Taking \(1/\sqrt{-c}\) irrational also gives irrational magnetic transform on a dense set of tori: the rotation angle is the integral of \(v\) over the unperturbed base oscillator (the base vector field is unchanged). The angle is analytic in the ellipse radius, and its ratio to \(2\pi\) tends to \(1/\sqrt{-c}\) at radius zero. It therefore cannot equal a single rational on any interval; a continuous nonconstant function takes irrational values on every interval where it is nonconstant.

In the notation of (S), set \(u=K/F,\ \psi=\int_0^\Psi d\xi/F(\xi)\). Then \(g(u,B)=1,\ B\times u=\nabla\psi\), the pressure coefficient in (S) is \(\epsilon F\), and \(l=\delta\). In particular \(P_{(S)}(0)=\epsilon\ne0\), and the flux has a nondegenerate definite normal Hessian on the core. The involution \(\sigma(t,x,y)=(-t,x,-y)\) preserves orientation and \(\Psi,\mu\), and sends \(B,K,\alpha\) to their negatives (pushforward for vectors and pullback for forms). The transverse frame transforms with signs \(+,-\). Thus one may impose the stellarator parities as well: on \(y=0\) prescribe \(A\) even in \(t\), \(A_y,C\) odd in \(t\). Equivariance and Cauchy uniqueness then make \(\sigma\) an isometry. For the curvedness witness one may prescribe a finite list of data derivatives at a pair \(t_0,-t_0\) with \(t_0\notin\pi\mathbb Z\); trigonometric interpolation followed by parity projection leaves the allowed data at \(t_0\) arbitrary. This is a curved-metric counterpart of the analytic system, with no claim about Euclidean stage jets or Euclidean embedding.

## Two Codazzi equations on a pressure shell

On \((\psi_1,\psi_2)\times S^1_\theta\times S^1_t\) choose analytic \(p(\psi)\) with \(p'\ne0\), analytic nonconstant periodic \(f(\theta)\), and \(h=2p(\psi)+f(\theta)>0\). Let \(\gamma=\gamma_{ij}(\psi,t)dq^i dq^j\), \(q=(\psi,t)\), be any positive analytic metric of determinant one, periodic in \(t\). Define
\[
 g=h^{-2}d\theta^2+h^{-1/2}\gamma,\qquad
 K=\partial_t,\quad B=h^{3/2}\partial_\theta,\quad
 \omega=h^{-3/2}d\psi\wedge d\theta .
\]
Then \(B^\flat=h^{-1/2}d\theta,\ |B|^2=h,\ \operatorname{vol}_g=dt\wedge\omega\) with the indicated orientation. Direct differentiation gives \(dB^\flat=-p'\omega\), and \(i_b\omega=-d\psi\). Thus \(F=0,\ P=p,\ J=-p'K\). Both circle angles close; the magnetic strength varies along each projected field line. The \(t\)-circle is non-Killing whenever \(\partial_t\gamma\not\equiv0\). For the leaves \(\theta=\mathrm{const}\) with induced metric \(G=h^{-1/2}\gamma\), the unit normal is \(n=h\partial_\theta\) and the shape operator is
\[
 G^{-1}h\,\partial_\theta G/2 = -f'(\theta)I/4 .
\]
It is parallel on each leaf. The Codazzi equation therefore gives \(\operatorname{Ric}(n,X)=0\) for every \(X\perp n\). Curved examples are explicit: choose \(p(\psi)=\psi,\ f(\theta)=f_0+\cos\theta,\ \gamma=e^{2u(t)}d\psi^2+e^{-2u(t)}dt^2\), where \(u(t)=M(1-\cos t)\). At \(t=0,\theta=0\) the leaf is totally geodesic, so its ambient tangent sectional curvature equals its intrinsic Gauss curvature. Writing \(G=e^{2v}\gamma,\ v=-\tfrac14\log h\), the Gauss curvature is \(h^{1/2}(K_\gamma-\Delta_\gamma v)\). Here \(K_\gamma(0)=-M\) (use arclength \(e^{-u}dt\) and warping function \(e^u\)); \(\Delta_\gamma v(0)=1/h^2\) since \(h_\psi=2\). Any \(M>0\) works.

This shell lies on the \(F=0\) branch and has closed magnetic lines; it does not admit the normalization \(u\cdot B=1\) by rescaling \(K\). It does solve the full profile equation, including on the closed-line plateau. In fact the umbilic construction itself cannot directly yield varying strength for \(F\ne0\). If \(n^\perp\) is integrable, its shape operator is \(kI\), and both Codazzi equations vanish, then \(dk\) is parallel to \(B^\flat\). Since \(2k=\operatorname{div}n=-n\log |B|\) is basic, \(Kk=0\); \(F\ne0\) gives \(dk=0\). Bounded positive strength on a complete magnetic line then forces \(k=0\), and hence \(B|B|=0\).

## Both Codazzi equations and the sectional Gauss equation on a vacuum shell

There is also a varying-strength vacuum shell with \(F=1\). Take \(s,z\) modulo \(2\pi\), \(x\in\mathbb R\), and a positive nonconstant analytic \(V(s)\) with \(\int_0^{2\pi}ds/V=2\pi\). For example \(V(s)=(1+\eta\cos s)^{-1}\) for \(0<\eta<1\). Let \(\lambda'(s)=-1/V(s)\), so \(t=z+\lambda(s)\) is a circle-valued angle. Take a nonconstant periodic analytic \(Q\) and fix the shell by \(\Psi=x-Q(t)\in I\), an open bounded interval. Define
\[
 g=ds^2+V(s)^2dz^2+dx^2,\qquad
 K=\partial_z+Q'(t)\partial_x,\qquad
 B=V^{-1}(\partial_s-\lambda'\partial_z).
\]
In the coordinates \((t,\Psi,s)\) the fields are \(K=\partial_t,\ B=V^{-1}\partial_s\). Use the orientation \(\mu=Vdt\wedge d\Psi\wedge ds\); then \(\omega=Vd\Psi\wedge ds,\ i_b\omega=-d\Psi\). One has \(B^\flat=V^{-1}ds+dz=dt+2V^{-1}ds,\ \operatorname{div}B=0,\ |B|^2=2V^{-2}\). In particular \(dB^\flat=0,\ F=1\), and \(K\) generates a free circle action with \(K(|B|)=0\). In the original product coordinates \(\mathcal L_K g = dx\otimes dQ'(t)+dQ'(t)\otimes dx\); this is nonzero on an open set. Every surface \(\Psi=\mathrm{const}\) is a torus with varying strength, and all magnetic lines close. In bundle coordinates the volume form gives both torus periods with no smoothness or gluing condition at a core.

The metric is a product of the \((s,z)\)-surface of Gauss curvature \(\kappa=-V''/V\) with the \(x\)-line. For \(n=B/|B|\), let \(Y\) be the unit tangent to that surface perpendicular to \(n\), and \(X=\partial_x\). The curvature operator on \((n\wedge Y,n\wedge X,Y\wedge X)\) is \(\operatorname{diag}(\kappa,0,0)\), with the sectional-curvature sign convention. Thus both Codazzi components vanish, and the sectional Gauss constraint \(G(n,n)=\operatorname{Ric}(n,n)-R/2=0\) also holds. Five of the six entries of this curvature operator vanish. This does not give \(R=0\) or \(\operatorname{Ric}(n,n)=0\). Where \(\kappa\ne0\) both of those Ricci scalars are nonzero. The shell has rank one, since \(h\) and \(Bh\) depend only on \(s\). In particular it is outside the rank-two tube in (N). The product has a continuous symmetry preserving \(B\); the flux and the non-Killing normalized generator specified here make no claim about an asymmetric embedded Euclidean equilibrium.

## Both Codazzi equations on a rank-two vacuum shell

Keep the preceding \(s,z,x,t,\Psi,K\), and call the preceding magnetic field and squared strength \(B_0,h_0\). For any nonzero real constant \(a\) put
\[
 g=dx^2+e^{2a\Psi}(ds^2+V^2dz^2),\qquad B=e^{-2a\Psi}B_0 .
\]
The magnetic dual is unchanged, and the volume is \(e^{2a\Psi}\mu_0\), where \(\mu_0\) is the previous oriented volume. Thus the curl is zero, \(i_B\mu=i_{B_0}\mu_0\) gives both divergence and the very same flux, \(F=1\), and \(K\) commutes with \(B\). Its strain is still \(\mathcal L_Kg=dx\otimes dQ'(t)+dQ'(t)\otimes dx\), nonzero on an open set. On every regular torus the squared strength \(h=e^{-2a\Psi}h_0(s)\) varies. Moreover
\[
 \frac{Bh}{h^2}=\frac{B_0h_0}{h_0^2}=-V'(s).
\]
Hence \(dh\wedge d(Bh)=-h^2V''(s)\, dh\wedge ds\ne0\) wherever \(V''(s)\ne0\), since \(h_\Psi=-2ah\). This set is open dense for analytic nonconstant periodic \(V\).

To read the curvature, write this same metric as
\[
 dx^2+e^{2ax}\widehat\gamma,\qquad
 \widehat\gamma=e^{-2aQ(z+\lambda(s))}(ds^2+V^2 dz^2).
\]
For \(X=\partial_x\) and orthonormal \(n,Y\) tangent to \(\widehat\gamma\), with \(n=B/|B|\), the curvature operator in the same ordered basis as above is
\[
 \operatorname{diag}\bigl(e^{-2ax}K_{\widehat\gamma}-a^2,\,-a^2,\,-a^2\bigr).
\]
Indeed the slices of constant \(x\) have shape \(aI\), their intrinsic Gauss curvature is \(e^{-2ax}K_{\widehat\gamma}\), their Codazzi tensor vanishes, and the normal radial sectional curvature is \(- (e^{ax})''/e^{ax}=-a^2\) in every direction. Both magnetic Codazzi components vanish. So does the off-diagonal transverse Ricci component in the indicated geometric frame. The two radial sectional curvatures show that this metric is curved everywhere. This rank-two family has no core, and all magnetic lines close. Its sectional Gauss constraint relative to the magnetic normal has nonzero residual for \(a\ne0\).
