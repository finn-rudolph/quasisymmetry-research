# Pressure models for curvature subsystems

These are intrinsic analytic metrics. The results below are CLAIMs pending referee review. Write \(h=|B|^2\), \(F= g(B,K)\), and \(p=P(\Psi)\) in X76's bundle convention.

## A pressure tube with \(\operatorname{Ric}(B,B)=R=0\)

Let \(t\) have period \(2\pi\), \(w\ne0\), \(c<0\), and take
\[
 \omega=w^{-1}dx\wedge dy,\qquad
 b=y\partial_x+cx\partial_y,\qquad
 \Psi=(cx^2-y^2)/(2w),\qquad h=1+x.
\]
Take arbitrary real analytic profiles \(F(\Psi),P(\Psi)\) with \(F(0)=1,\ P'(0)\ne0\). Put \(a=L(x,y)dy\) and set
\[
 v=(h-cxL)/F,\qquad
 L_x=-(P'+F'(h-cxL)/F)/w,\qquad L(0,y)=0 .
\]
This linear ODE gives an analytic \(L\), even in \(y\). Restrict the disk so \(h,F>0\). Then \(i_b\omega=-d\Psi,\ da=-(P'+F'v)\omega\). Set \(K=\partial_t,\ B=b+vK,\ \alpha=Fdt+a,\ \mu=dt\wedge\omega\). In particular \(\alpha(B)=h\).

Use the invariant transverse frame \(E_i=\partial_i-a_iK/F\) of \(\ker\alpha\), \(i=x,y\). Define \(g(B,B)=h,\ g(B,E_i)=0\). Prescribe its inverse transverse block by
\[
 (g(E_i,E_j))^{-1}=
 \begin{pmatrix}A&C\\ C&(C^2+F^2 w^2/h)/A\end{pmatrix},\qquad A>0 .
\]
Since \(\mu(B,E_x,E_y)=h/(Fw)\), the determinant gives the prescribed volume in the orientation of \(\mu\). Also \(B^\flat=\alpha\). These are precisely X76 (6)–(7), so the full profile and equilibrium equations hold for every such \(A,C\). For constant \(P,F=1\) this is the metric in X65 (9).

The same two-equation Cauchy problem as in the vacuum gives analytic models with both curvatures zero. Specifically,
\[
 \operatorname{Ric}(B,B)=\Delta_g(p+h/2)-\operatorname{tr}((\nabla B)^2).
\]
This follows by taking the divergence of \(\nabla_B B=\nabla(p+h/2)\), commuting a pair of covariant derivatives and using \(\operatorname{div} B=0\). The right hand side uses only first derivatives of \(A,C\). On the core \(B=K,\ \alpha=dt,\ E_i=\partial_i,\ d(p+h/2)=dx/2\). With constant coordinate volume and inverse metric \(B\otimes B/h+M^{ij}E_i\otimes E_j\), where \(M\) is the displayed block, the spatial derivative terms in \(\Delta_g(p+h/2)\) that differentiate the free metric functions are exactly \((A_x+C_y)/2\) there. The symmetric part of the covariant derivative of \(B^\flat\) is \(\mathcal L_B g/2\), and its skew part is \(d\alpha/2\). Thus the squared-trace term uses only \(t\)-derivatives of the free functions on the core. The normal first-order row for \(dy\) is \((0,1/2)\), regardless of the chosen profiles. The scalar-curvature principal symbol only uses the pointwise metric and its algebraic variations. These are precisely the vacuum ones on the core, since \(F=h=1,\ L=b=0\) there. Thus the mixed-order normal determinant is again \(-(C^2+w^2)/(2A^2)\).

Solve the first equation for the initial \(C_y\), then use its \(y\)-derivative and the scalar-curvature equation as a joint second-order Cauchy system. Its two pure normal accelerations are determined by the displayed determinant, exactly as in `cauchy.md`. This gives the same analytic Cauchy theorem with data \(A,A_y,C\) on \(y=0\). Compactness and uniqueness give a periodic solution on a uniform tube; its radius may depend on the profiles. Choose \(A(t,0,0)\) nonconstant. The same free \(t\)-derivative of \(A_y\) on the Cauchy surface as in the vacuum proof varies a mixed Ricci component at a fixed core point: the mixed second-derivative symbol at that point is unchanged, and tangential differentiation of the first-order equation does not introduce this derivative through \(C_{ty}\), since its coefficient for \(A_y\) on the core is zero. Choosing this free derivative away from the exceptional value makes the metric curved there. For every nearby punctured flux torus \(h\) varies, with \(Bh=y\) and \(B^2h=cx\). Taking \(1/\sqrt{-c}\) irrational also gives irrational magnetic transform on a dense set of tori: the rotation angle is the integral of \(v\) over the unperturbed base oscillator (the base vector field is unchanged). The angle is analytic in the ellipse radius, and its ratio to \(2\pi\) tends to \(1/\sqrt{-c}\) at radius zero. It therefore cannot equal a single rational on any interval; a continuous nonconstant function takes irrational values on every interval where it is nonconstant.

In the notation of (S), set \(u=K/F,\ \psi=\int_0^\Psi d\xi/F(\xi)\). Then \(g(u,B)=1,\ B\times u=\nabla\psi\), the pressure coefficient in (S) is \(P'F\), and \(l=F'\), both composed with \(\Psi(\psi)\). In particular \(P_{(S)}(0)=P'(0)\ne0\), and the flux has a nondegenerate definite normal Hessian on the core. The involution \(\sigma(t,x,y)=(-t,x,-y)\) preserves orientation and \(\Psi,\mu\), and sends \(B,K,\alpha\) to their negatives (pushforward for vectors and pullback for forms). The transverse frame transforms with signs \(+,-\). Thus one may impose the stellarator parities as well: on \(y=0\) prescribe \(A\) even in \(t\), \(A_y,C\) odd in \(t\). Equivariance and Cauchy uniqueness then make \(\sigma\) an isometry. For the curvedness witness one may prescribe a finite list of data derivatives at a pair \(t_0,-t_0\) with \(t_0\notin\pi\mathbb Z\); trigonometric interpolation followed by parity projection leaves the allowed data at \(t_0\) arbitrary. This is a curved-metric counterpart of the analytic system, with no claim about Euclidean stage jets or Euclidean embedding.

There is an optional stronger matching on the profile branch \(P'(0)+F'(0)=0\), with \(P'(0)\ne0\). For a prescribed analytic elliptic vacuum level-2 datum of parameters \(c,w\), use the longitudinal period equal to its arclength period and choose on the core \(A=4|k|^2,\ C=4\langle k,Dk\rangle\) as in X65. The first-order and scalar equations still allow arbitrary such core data. On this core \(J=0,\ dp=0,\ B\) is a unit vector, and \(\nabla_BB=\nabla h/2\). For every scalar \(f\) there \(\nabla_B\nabla f=\nabla(Bf)-(\nabla B)\nabla f\), using symmetry of \(\nabla B\) on the core. Thus, with \(p_1=\nabla h/2,\ p_2=\nabla(Bh)/2\), the same Gram data and normal identities \((\nabla^\perp+M)p_1=p_2,\ (\nabla^\perp+M)p_2=c p_1\) hold along the whole closed curve. The metric/skew and self-adjoint parts of this connection are unique, so the transverse covariant derivatives agree with the prescribed datum under the Gram identification. X65's normal exponential-coordinate identification then matches both the Euclidean metric and connection on the core. The parity option above applies to prescribed data respecting that parity. This matching concerns values on the core alone.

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

## A pressure shell with \(F\ne0\) and three sectional curvature equations

Use \(s\in(1,2)\), a material magnetic angle \(\theta\), and a circle coordinate \(r\), and set \(f(r,s)=r+\epsilon s\sin r\) modulo \(2\pi\). Choose \(0<\epsilon<1/10\). In a Euclidean \((x,y)\)-plane put
\[
 X=(x,y)=\operatorname{Rot}_{f(r,s)}
            (2\sqrt{s}\cos\theta,\sqrt{s}\sin\theta),\qquad
 J_0=\det(X_s,X_\theta)=1+3s f_s\sin\theta\cos\theta.
\]
At each fixed \(r\) these are annular coordinates. Indeed \(J_0>0\), each ellipse is star-shaped about the origin, and the positive Jacobian means its polar radius increases with \(s\) at fixed polar angle. Both \(f_r\) and \(N=f_r/J_0\) are positive. On this shell define
\[
 g=dx^2+dy^2+N^2dr^2 .
\]
In coordinates \((t=f,s,\theta)\) set \(K=\partial_t,\ B=\partial_\theta\). Direct pullback gives
\[
 \mu=dt\wedge ds\wedge d\theta,\quad
 \alpha=B^\flat=s(4\sin^2\theta+\cos^2\theta)d\theta
      -\tfrac32\sin\theta\cos\theta\,ds+2s\,dt.
\]
The planar 1-form \(a=\alpha-2s\,dt\) obeys \(da=\tfrac52ds\wedge d\theta\). Thus \(\Psi=s,\ F=2s,\ P=-5s/2,\ \omega=ds\wedge d\theta,\ v=0\) solve the full bundle, with both profiles having nonzero derivative. Both flows close; \(h=s(4\sin^2\theta+\cos^2\theta)\) varies on every torus, and the pair \(h,Bh\) has rank two on an open dense set (at \(\theta=0\) its Jacobian in \(s,\theta\) is \(6s\)). The normalization \(u=K/F\) from (S) applies.

In physical coordinates \(K=-y\partial_x+x\partial_y+f_r^{-1}\partial_r\). Its mixed strain \((\mathcal L_K g)_{ri}=N^2\partial_i(f_r^{-1})\), \(i=x,y\), is nonzero somewhere, since at \(r=0\) the fibre speed is \(1/(1+\epsilon s)\). The \((x,y)\)-slices are flat and totally geodesic. Their Codazzi equations imply all curvature components with three planar slots and one normal slot vanish. With \(n=B/|B|,\ Y\) the unit planar direction normal to \(n\), and \(Z=\partial_r/N\), these facts give
\[
 \operatorname{Ric}(n,Z)=0,\qquad
 \operatorname{Ric}(Y,Z)=0,\qquad
 g(R(n,Y)Y,n)=0.
\]
The other mixed magnetic Ricci component is generally nonzero. In fact the only curvature block is \(g(R(\partial_i,Z)Z,\partial_j)=-N^{-1}\partial_{ij}N\), which follows directly from the diagonal metric. At \(r=0\) one has \(N=1+\epsilon(x^2/4+y^2)\); its two distinct nonzero Hessian eigenvalues certify curvature and failure of the remaining mixed component at generic angles.

**Why the second mixed equation fails throughout the centered-ellipse construction.** More generally take \(X=\operatorname{Rot}_{f(r,s)}(a(s)\cos\theta,b(s)\sin\theta)\), with \(a,b>0\), \(f_r>0\), positive Jacobian, and an arbitrary positive factor \(A(s)\) in the volume. For the same material curves and normalized circle generator, incompressibility and the circle volume condition give \(N=A(s)f_r/J_0\) (a flux-dependent magnetic period can be absorbed in \(A\)), with
\[
 J_0=a'b\cos^2\theta+ab'\sin^2\theta
             +(a^2-b^2)f_s\sin\theta\cos\theta.
\]
In the displayed metric both mixed equations would require \(\operatorname{Hess}_{\mathbb R^2}N(T,\nu)=0\) along each magnetic ellipse, where \(T,\nu\) are its planar unit tangent and normal. The Frenet formula then gives \(\partial_\theta(\partial_\nu N)=\pm\kappa\,\partial_\theta N\). Periodicity and integration by parts imply \(\int_0^{2\pi}N\partial_\theta\kappa\,d\theta=0\). Here \(\kappa=ab/(a^2\sin^2\theta+b^2\cos^2\theta)^{3/2}\), so its derivative is \(-3ab(a^2-b^2)\sin\theta\cos\theta/(a^2\sin^2\theta+b^2\cos^2\theta)^{5/2}\). Pair the integrands at \(\theta\) and \(-\theta\). The paired expression is \(f_s\) times a positive factor times \((a^2-b^2)^2\sin^2\theta\cos^2\theta\), using \(J_0(\theta)J_0(-\theta)>0\). Hence \(f_s=0\) when \(a\ne b\). On a shell of noncircular ellipses this implies \(f=f(r)\), and in the angle \(t=f(r)\) the induced \(g\) is invariant: simultaneous planar rotation and increase of \(t\) preserve the horizontal metric and the normal term \(N^2dr^2=(A/J_0)^2dt^2\). Thus this whole centered class only solves both mixed equations with a Killing generator.

## A sufficient hypothesis for both Codazzi equations to force a constant loop

Let \(H=|B|\) and \(n=B/H\). Suppose the symmetric traceless part of the optical endomorphism \(D:X\mapsto\nabla_X n\) on \(n^\perp\) vanishes. This additional first-order condition is called zero shear. It permits twisting magnetic lines. On a smooth regular full-profile shell with \(F\ne0\) and varying-strength tori dense, zero shear and \(\operatorname{Ric}(n,n^\perp)=0\) force \(K\) Killing.

Write \(JX=n\times X,\ D=kI+\Omega J,\ a_n=\nabla_n n\). For a 1-form \(\lambda\), let \(\lambda_\perp=\lambda-\lambda(n)n^\flat\); orient the screen \(n^\perp\) by \(J\), with Hodge star \(*\lambda=(J\lambda^\sharp)^\flat\) there. The bundle data determine
\[
 2k=-n(\log H),\qquad
 2\Omega=\frac{\alpha\wedge d\alpha}{h\mu}
        =-\frac{P'F+F'h}{h},\qquad
 a_n^\flat=h^{-1}d(p+h/2)_\perp.
\]
In particular \(k,\Omega\) and the displayed acceleration covector are invariant under \(K\); the projection of an invariant covector is invariant because \(n,n^\flat\) are. In an oriented orthonormal frame, differentiate
\(
 \nabla_i n^j=k(\delta_i^j-n_i n^j)+\Omega J_i^{\ j}+n_i a_n^j
\)
and use \(\operatorname{Ric}(n,\cdot)_i=\nabla_j\nabla_i n^j-\nabla_i\nabla_j n^j\). The projected derivative of \(k(\delta_i^j-n_i n^j)\) contributes \(d_\perp k-k a_n^\flat\). The projected derivative of \(\Omega J_i^{\ j}\) contributes \(-*d_\perp\Omega+\Omega *a_n^\flat\) (differentiate \(J_i^{\ j}=\epsilon_{\ell i j}n^\ell\) at an orthonormal frame point). The projected derivative of \(n_i a_n^j\) contributes \(k a_n^\flat+\Omega *a_n^\flat\), and the final trace derivative is \(-2d_\perp k\). Consequently the two mixed Ricci equations give
\[
               d_\perp k=*(2\Omega a_n^\flat-d_\perp\Omega).
\]
Both covectors in this Hodge pairing are \(K\)-invariant. Where \(d_\perp k\ne0\), they form a transverse coframe, so they determine the star completely by \(*^2=-I\). The transverse area is fixed by \(i_n\mu\), and is invariant under \(K\). Thus the entire transverse metric, and then \(g\), is \(K\)-invariant on that open set. This is a pointwise use of positive definiteness: a nonzero real covector and its Hodge image are independent.

To transport the conclusion set \(G=g-\alpha^2/h\); this is a positive metric on \(TM/\langle B\rangle\). Zero shear is exactly \(\mathcal L_B G=2Hk G\): both sides annihilate \(B\), and they agree on \(n^\perp\) by the symmetric optical derivative. Since \(K(Hk)=0\) and \([K,B]=0\), the same transport equation holds for \(\mathcal L_KG=\mathcal L_K g\). On each varying-strength torus \(k\) cannot be constant. Indeed \(H\) is a positive periodic function of the base-circle parameter, and \(n\log H=-2k\) along its complete lines would otherwise force \(k=0\) and constant \(H\) there. At some base angle \(Bk\ne0\). There \(d_\perp k\ne0\), since \(dk\) parallel to \(n^\flat\), \(Kk=0\), and \(n^\flat(K)=F/H\ne0\) would give \(dk=0\). The whole \(K\)-fibre above that angle therefore has zero strain, and every magnetic line on the torus reaches that fibre. Transport and then density prove the assertion. In vacuum \(\Omega=0\); the paired equation already contradicts the existence of such a base angle. In the umbilic pressure model above \(F=0\); there \(k=-f'/4\) and \(d_\perp k=0\) even though \(k\) varies along the field.

Zero shear also gives a restriction on the magnetic return before any curvature equation is imposed. It implies \(\mathcal L_B(HG)=0\). On a regular shell straighten \(K=\partial_t\), \(B=a(\Psi)\partial_\theta+b_0(\Psi)\partial_t\): normalize the angle by base-flow time, then subtract the zero-mean part of \(B(t)\) with a periodic change of section. For \(Z=\partial_t,\ V=\partial_\Psi\) we have \([B,V]=-(b_0'-a'b_0/a)Z\bmod B\). With \(S=HG\) this gives
\[
 B\!\left(S(Z,Z)\right)=0,\qquad
 B\!\left(S(V,Z)\right)=-(b_0'-a'b_0/a)S(Z,Z).
\]
The left hand scalar in the second equation is the derivative of a bounded periodic function along a complete line, and \(S(Z,Z)>0\) is constant along it. Hence \((b_0/a)'=0\). Now the three entries of \(S\) in the quotient frame \(V,Z\) are all \(B\)-invariant. If the constant pitch is irrational they are constant on each torus and \(K\) is Killing. The mixed curvature argument above also covers the resonant case when \(F\ne0\).

## Five vanishing sectional curvature components on a rank-two vacuum shell

Let \(\chi,\tau\) be angles of period \(2\pi\), \(r>0\), and choose positive nonconstant analytic periodic functions \(y(\tau)\) and \(m(v)\), with \(\int_0^{2\pi}d\tau/y(\tau)=2\pi\). Thus \(\eta(\tau)=\int_0^\tau du/y(u)\) is a circle diffeomorphism. Let
\[
 v=\chi-\eta(\tau),\quad \Psi=r y(\tau),\quad
 H_0={m(v)}/{y(\tau)^2},\quad
 \gamma=H_0^{-1}(d\chi^2+d\tau^2).
\]
Take the shell \(0<c_1<\Psi<c_2\), with the following oriented cone metric and fields:
\[
 g=dr^2+r^2\gamma,\quad \mu=r^2 H_0^{-1}\,d\chi\wedge d\tau\wedge dr,\quad
 B=r^{-2}H_0\partial_\chi,\quad
 K=\partial_\chi+y(\tau)\partial_\tau-r y'(\tau)\partial_r.
\]
Then \(B^\flat=d\chi,\ g(B,K)=1,\ i_B\mu=d\tau\wedge dr,\ i_Ki_B\mu=d\Psi\). In coordinates \((\eta,\Psi,v)\) the symmetry generator is \(\partial_\eta\) and the field is \(h\partial_v\), \(h=m(v)/\Psi^2\). They commute, both preserve volume (for \(K\), its divergence on \(d\tau\wedge dr\) vanishes and \(K h=0\)), and all their trajectories close. In particular this is the full vacuum bundle on compact varying-strength tori. The component \((\mathcal L_Kg)_{rr}=-2y'(\tau)\) is nonzero somewhere, so the fibre loop is nonconstant. Also
\[
 (Bh)/h^2=(\log m)'(v).
\]
The pair \(dh,d(Bh)\) has rank two wherever \((\log m)''\ne0\), an open dense subset. The construction does have rank-drop circles; compare the nowhere-zero \(W\) shell in `codazzi.md`.

Let \(X=\partial_r\), and let \(n=B/|B|\), \(Y\) be orthonormal tangent vectors to the \(r=\mathrm{const}\) slices. These slices have shape \(I/r\), intrinsic Gauss curvature \(K_\gamma/r^2\), and vanishing Codazzi tensor. All radial sectional curvatures vanish, since the warping function \(r\) has zero second derivative. Consequently the ambient curvature operator in the basis \((n\wedge Y,n\wedge X,Y\wedge X)\) is exactly
\[
 \operatorname{diag}\bigl((K_\gamma-1)/r^2,\ 0,\ 0\bigr).
\]
This gives both magnetic mixed Ricci equations, the magnetic sectional Gauss constraint \(G(n,n)=\operatorname{Ric}(n,n)-R/2=0\), and all curvature entries involving the radial bivectors. Five of the six independent curvature entries in this geometric frame vanish. Since \(\gamma\) is a smooth metric on a torus, Gauss–Bonnet precludes \(K_\gamma\equiv1\); every shell in this construction contains points with nonzero curvature. There \(R\) and \(\operatorname{Ric}(n,n)\) are nonzero. The magnetic return angle is zero throughout, and the cone gives no closed elliptic core. The last section's zero-shear criterion fails explicitly here: the unit angular vector \(n\) has \(\nabla_X n=0\) along the radial rays, but \(\operatorname{div}n=-n\log H\ne0\) where \(m'(v)\ne0\). Its symmetric transverse derivative cannot be a scalar multiple of the identity there (the magnetic dual is closed).

**Product rigidity with pressure.** In the special metric \(g=dr^2+\gamma\) with \(B\) tangent to the angular slices, \(P'F\ne0\) and a regular flux, the full profile equations force \(K\) Killing wherever \(Bh\ne0\). If this set is dense, the conclusion holds on the entire shell. Locally write \(q=p+h/2\) and \(K=Y(r,x)+k(r,x)\partial_r\), where \(x\) is in the angular surface. The force equation says \(q_r=0\). Also \(B(k)=0\) by commutation, and \((\mathcal L_Kg)(B,\partial_r)=0\) gives \(\gamma(B,Y_r)=0\). Since \(Yq=0\) and \(Bq=Bh/2\ne0\), the one-dimensional angular kernel of \(dq\) contains both \(Y\) and \(Y_r\). But \(\gamma(B,Y)=F\ne0\), so \(Y_r=0\).

If \(\mathcal L_Y\gamma\) were nonzero anywhere on this open set, it would be nonzero in a neighborhood, where its kernel prescribes the line of \(B\) independently of \(r\). This follows from \((\mathcal L_K g)(B,\cdot)=0\) on angular vectors. Write there \(B=f(r,x)Z(x)\). The component of the force equation normal to \(Z\) inside the angular surface is \(f^2(\nabla_Z Z)_\perp=(\nabla q)_\perp\). Its right side is nonzero, since \(Yq=0,\ \gamma(B,Y)\ne0,\ dq\ne0\). Thus \(f^2\), and then \(B\) and \(p=q-h/2\), are independent of \(r\). Now \(Yp=Yq=0\), but \(dp\) is nonzero and \(Bp=0,\ Bq\ne0\), so the angular covectors \(dp,dq\) are independent. This contradicts \(Y\ne0\). It follows that \(Y\) is Killing. The divergence equation for \(K\) gives \(k_r=0\). If \(d_\Sigma k\ne0\) on any neighborhood, \(Bk=0\) again determines the line of \(B\) independently of \(r\), giving the same contradiction. Hence \(k\) is constant and \(K\) is Killing on the asserted region. The example with nonconstant lapse \(N\) above changes the product assumption.

**Pressure obstruction for this geometry.** More generally let \(g=dr^2+w(r)^2\gamma\) and suppose \(B\) is tangent to the slices of constant \(r\). Give the angular surface the orientation with \(\mu=w^2\operatorname{vol}_\gamma\wedge dr\). Write \(\alpha_r=B^\flat|_{r}\), \(\beta_r=*_\gamma\alpha_r\). Then \(i_B\mu=\beta_r\wedge dr\), so \(d_\Sigma\beta_r=0\). Also
\[
 (\partial_r\beta_r)(B)=(\alpha\wedge d\alpha)/\mu=-(P'F+F'h).
\]
The first equality follows in an oriented \(\gamma\)-orthonormal coframe by rotating both \(\alpha_r,\partial_r\alpha_r\) by the same fixed star. On a smooth family of closed lines \(C_r\) at varying \(r\), differentiation of \(\int_{C_r}\beta_r=0\) yields \(\int_{C_r}\partial_r\beta_r=0\), since the change of the path contributes an exact form. Such families exist locally at compact common levels with independent \(dr,d\Psi\), by regularity of the levels. Consequently
\[
 P'F+F'\frac{\int_{C_r}h\,ds_B}{\int_{C_r}ds_B}=0
\]
on each such line, where \(s_B\) is field-flow time. For \(P'F\ne0\) this excludes \(F'=0\); if \(F'\ne0\), then \(\alpha\wedge d\alpha\) changes sign on every such varying-strength line. It rules out a contact magnetic dual on the whole line in this ansatz. This restriction does not exclude all nonzero pressure profiles.
