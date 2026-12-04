# Pressure strain on an analytic filled tube

Let the metric be oriented, flat and positive definite. All fields are real analytic on a connected tube about a magnetic axis \(\Gamma\), with \(B\ne0\) tangent to \(\Gamma\). Use the full-profile generator \(K\), with
\[
 [K,B]=0,\qquad \operatorname{div}K=\operatorname{div}B=0,\qquad
 \mathcal L_K B^\flat=0,\qquad B\times K=n=\nabla\Psi .
\]
The flux is critical on \(\Gamma\) and its Hessian is definite on the normal plane. Write \(H=|B|^2\), \(F(\Psi)=g(B,K)\), \(p=P(\Psi)\), and
\[
 J=\operatorname{curl}B=-P'(\Psi)K-F'(\Psi)B,\qquad S=\tfrac12\mathcal L_K g .
\]
These are the normalized equations of [X76](../../knowledge/graph/cd3e43ce.md). In particular \(J\times B=\nabla p\). When normalization is given as \(d\Psi=(T/2\pi)\,dp\) with positive finite period \(T\), \(\operatorname{Hess}\Psi=(T/2\pi)\operatorname{Hess}p\) on the critical curve. The analytic hypotheses here concern fields on the filled tube. Equivalently, analytic \(B,\Psi,F\) determine analytic \(K=(FB+n\times B)/H\).

**Off-diagonal theorem.** If \((\mathcal L_Kg)(K,\nabla\Psi)=0\) near an axis arc, then \(K\) is Killing on the tube. This includes flat holonomy, a geodesic axis, and even the local case \(K=0\) on the axis. Closed fibres and the current equation are unnecessary for this implication.

**Axial propagation and the area test.** Suppose \(K\ne0\) on the axis and the axis has a nongeodesic arc. These conditions hold for the full-profile equilibrium about a closed embedded axis in Euclidean space, as shown below. Orient \(T=B/|B|\) on the axis. Let \(N,L=T\times N\) be its Frenet normal and binormal, \(s\) arclength, \(\kappa\) curvature. The following are equivalent on a connected tube. The tests along the axis need only hold on one open arc of positive curvature.

1. \(K\) is Killing.
2. \(S\) vanishes along the axis arc.
3. The transverse quadratic Taylor term of \(K(|K|^2)\) vanishes along the arc.
4. The transverse quadratic Taylor term of \((\mathcal L_K g)(K,\nabla\Psi)\) vanishes along the arc.
5. The two functions \(\kappa\) and \(\operatorname{Hess}\Psi(N,L)\) are constant on the arc.
6. \(K\) preserves the induced area on every sufficiently near regular flux torus.

If \(P'(\Psi_\Gamma)\ne0\), the mixed Hessian in criterion 5 can be taken directly from the physical pressure \(p\). Thus [the pressure area question](../../knowledge/graph/5c4e1065.md) reduces on this branch to constancy of two functions of arclength.

## The off-diagonal equation on a transverse plane

The Lie derivatives of \(B\) and \(B^\flat\) give \(S(B,\cdot)=0\), and \(\operatorname{div}K=0\) gives \(\operatorname{tr}S=0\). Put \(v=K-FB/H=n\times B/H\). The hypothesis is \(S(n,v)=0\).

Use oriented Cartesian coordinates in a flat chart at any core point, with third direction \(T\). On the fixed normal plane \(z=0\), choose principal axes for the transverse Hessian of \(\Psi\). Since \(n=0\) along the core, that Hessian kills \(T\). Write \(b=|B|\) at the point. With \(d_1d_2>0\),
\[
 n=(d_1x,d_2y,0)+O(r^2),\qquad v=(d_2y,-d_1x,0)/b+O(r^2).
\]
Suppose the restriction of the full strain to this plane has a first nonzero homogeneous part of degree \(m\). Its third row and column vanish since \(S(B,\cdot)=0\), and its normal block is \(\left(\begin{smallmatrix}U&V\\V&-U\end{smallmatrix}\right)\). The first possible coefficient in \(S(n,v)=0\) says
\[
 2d_1d_2xy\,U=(d_1^2x^2-d_2^2y^2)V .
\]
The two multipliers are coprime, hence \(U=(d_1^2x^2-d_2^2y^2)q\), \(V=2d_1d_2xy\,q\) for a homogeneous polynomial \(q\). In particular \(m\ge2\).

Every Cartesian symmetric gradient obeys \(\partial_{yy}S_{11}+\partial_{xx}S_{22}-2\partial_{xy}S_{12}=0\) on the plane, by commutation of ordinary derivatives. With \(D_1=\partial_{xx}-\partial_{yy}\), \(D_2=2\partial_{xy}\), its leading term is \(D_1 U+D_2 V=0\).

Give monomials \(x^iy^j\) the positive squared norm \(i!j!/(|d_1|^i|d_2|^j)\) and make distinct monomials orthogonal. The adjoints of \(\partial_x,\partial_y\) are multiplication by \(|d_1|x,|d_2|y\), as follows by pairing adjacent monomials. Thus \(U=D_1^*q,\ V=D_2^*q\), using \(d_1d_2>0\). Pair the compatibility equation with \(q\) to obtain
\[
 0=\|D_1^*q\|^2+\|D_2^*q\|^2 .
\]
This contradicts the choice of the first nonzero term. This positive inner product gives an alternative proof of [X80's polynomial lemma](../X80/lane/result.md).

All normal-plane Taylor coefficients of \(S\) therefore vanish at each point of the arc. In local analytic normal coordinates they vanish identically as functions along the arc, so analyticity gives \(S=0\) on an open set. Analytic continuation gives the stated conclusion on the connected tube.

## What the current contributes on the axis

On the core \(K\) is parallel to \(B\), and \([K,B]=0\) makes the ratio constant along it. On the moving-core branch \(K(H)=0\) then makes \(H\) constant there. Write
\[
 B=bT,\qquad K=aT,\qquad b>0,\quad a\ne0,\quad F_0=ab,
\]
where \(a,b\) are constants. Force balance gives \(\nabla_BB=\nabla(p+H/2)\), hence
\[
 \nabla H=tN,\qquad t=2b^2\kappa .
\]
Since \(dH\) is invariant under the flow of \(K\), transitivity on the core makes \(\kappa\) either everywhere positive or identically zero.

For completeness, consider the Euclidean possibility \(K=0\) on the core. There \(dF=F' d\Psi=0\), and differentiation of \(g(B,K)=F\) puts the image of \(\nabla K\) in \(B^\perp\). Differentiation of \(B\times K=\nabla\Psi\) and nondegeneracy of the Hessian make that image all of \(B^\perp\). Differentiating \(K(H)=0\) gives \(dH|_{B^\perp}=0\) at every core point. The normal projection of force balance now gives \(\nabla_T T=0\), even if \(b\) varies. A closed embedded Euclidean curve cannot be straight. This also rules out the identically geodesic possibility on the moving-core branch in Euclidean space.

On a positive-curvature arc set \(G=B(H)\), let \(\tau\) be signed Frenet torsion (\(N'=-\kappa T+\tau L\)), and put
\[
 A_{ij}=\langle\nabla_{e_j} B,e_i\rangle/b,\qquad (e_1,e_2)=(N,L),\qquad
 \sigma=\kappa'/\kappa+A_{11},\quad \nu=\tau+A_{12}.
\]
Differentiating \(G\) gives \(\nabla G=\nabla_B\nabla H+(\nabla B)^*\nabla H=bt(\sigma N+\nu L)\) on the core. In particular
\[
 \sigma=\frac{\langle\nabla H,\nabla G\rangle}{b|\nabla H|^2},\qquad
 W:=\mu(\nabla H,\nabla G,B)=4b^6\kappa^2\nu. \tag{1}
\]
The curl measures the difference of the two off-diagonal derivatives. Writing \(J_T=\langle J,T\rangle=-P'_0a-F'_0b\), one has
\[
 b(A_{21}-A_{12})=J_T,\qquad
 \nu=\tau+\frac{\langle\nabla_N B,L\rangle-J_T}{b}. \tag{2}
\]
Profile primes here are derivatives in \(\Psi\) evaluated at its core value. Formula (2) specifies the sign of the pressure correction even when \(a\) has either orientation.

There is a direct evaluation of both functions in (1) from the flux Hessian. Put \(q_H=\nabla H\times B\). From \(B\times n=FB-HK\) and \(K(H)=0\),
\[
 F G=\langle n,q_H\rangle .
\]
Both \(n\) and \(G\) vanish on the core. There \(F_0\,dG=\operatorname{Hess}\Psi(\cdot,q_H)\) and \(q_H=-btL\). Consequently
\[
 \boxed{\displaystyle
 \sigma=-\frac{\operatorname{Hess}\Psi(N,L)}{F_0},\qquad
 \nu=-\frac{\operatorname{Hess}\Psi(L,L)}{F_0}\ne0 .} \tag{3}
\]
Equivalently \(F_0 W=-\operatorname{Hess}\Psi(q_H,q_H)\). The rank condition \(W\ne0\) follows from curvature and ellipticity. Also \(W\mu=dH\wedge dG\wedge B^\flat\) is \(K\)-invariant, as is \(\mu\). Hence \(\kappa^2\nu\) is constant on the core. Criterion 5 can equivalently use the two flux Hessian entries \(\operatorname{Hess}\Psi(L,L)\), \(\operatorname{Hess}\Psi(N,L)\).

## Propagation of zero strain

Assume \(S=0\) on a positive-curvature core arc. In a flat chart use the coordinates \(\gamma(s)+xN(s)+yL(s)\) and extend \(e_1=N,e_2=L,e_3=T\) constantly across each plane. On scalar functions
\[
 e_1=\partial_x,\quad e_2=\partial_y,\quad
 e_3=(1-\kappa x)^{-1}(\partial_s+\tau y\partial_x-\tau x\partial_y).
\]
The frame is parallel transversely, and \(\nabla_{e_3}e_i=e_i'(s)/(1-\kappa x)\). Differentiation along \(e_3\) preserves transverse order.

Suppose \(m\ge1\) is the first transverse degree of \(S\) whose coefficients do not vanish identically as functions of \(s\). Write \(O_j\) for transverse order at least \(j\). Since \(B_3=b+O_1\) and \(B_i=O_1\) for \(i=1,2\), the kernel gives \(S_{3i}=O_{m+1}\) and \(S_{33}=O_{m+2}\). The degree-\(m\) normal block \(C\) is trace-free, with entries \(C_{11}=U,C_{12}=V,C_{22}=-U\).

Let \(D_{ij}S_{kl}\) denote the covariant Hessian, with the first two indices the derivative slots. The compatibility identities below hold in every frame. In a parallel chart they follow by substituting \(2S_{ij}=\partial_i K_j+\partial_j K_i\) and commuting derivatives. For \(i,j=1,2\) use
\[
 D_{33}S_{ij}+D_{ij}S_{33}-D_{i3}S_{3j}-D_{j3}S_{3i}=0 .
\]
At degree \(m-1\), the first term is \(-\kappa\partial_x C_{ij}\) from the connection in the second derivative slot. The second term has order at least \(m\). In \((\nabla_{e_3}S)_{3j}\), the degree-\(m\) term is \(-\kappa C_{1j}\) from differentiating \(e_3\) in the tensor slot. Thus the three equations, after division by \(\kappa\), are \(U_x=0,\ U_y=0,\ U_x+2V_y=0\). Homogeneity yields \(U=0,\ V=c(s)x^m\).

The remaining compatibility equation we need is
\[
 D_{12}S_{23}+D_{23}S_{12}-D_{22}S_{13}-D_{13}S_{22}=0 .
\]
The transverse components of \(B/B_3\) begin with \(A_{i1}x+A_{i2}y\). From \(S(B,\cdot)=0\),
\[
 S_{23}=-(A_{11}x+A_{12}y)c x^m+O_{m+2},\quad
 S_{13}=-(A_{21}x+A_{22}y)c x^m+O_{m+2}.
\]
At degree \(m-1\) this gives \(D_{12}S_{23}=-m A_{12} c x^{m-1}\) and \(D_{22}S_{13}=0\). At degree \(m\), \((\nabla_{e_3}S)_{12}=c'x^m+\tau m c yx^{m-1}\) and \((\nabla_{e_3}S)_{22}=2\tau c x^m\). Differentiating these terms in \(y,x\), respectively, gives the last equation at degree \(m-1\),
\[
 -m(\tau+A_{12})c x^{m-1}=-m\nu c x^{m-1}=0 . \tag{4}
\]
By (3), \(c=0\) throughout the arc. This excludes every first degree \(m\), so analyticity gives \(S=0\) in the tube. In particular the current correction appears in exactly the derivative that the Hessian controls.

## Reading the axial strain

The covectors \(dH,dG\) are \(K\)-invariant because \(K(H)=0\) and \([K,B]=0\). Thus \(K|\nabla H|^2=-2S(\nabla H,\nabla H)\), and \(K\langle\nabla H,\nabla G\rangle=-2S(\nabla H,\nabla G)\). Using \(\nabla H=tN,\ \nabla G=bt(\sigma N+\nu L)\) gives
\[
 S(N,N)=-a\kappa'/\kappa,\qquad S(N,L)=-a\sigma'/(2\nu). \tag{5}
\]
For the second identity differentiate \(bt^2\sigma\) and use the first identity to cancel the \((t^2)'\) term. These entries determine the full axial strain by the kernel and trace conditions. Equations (3) and (5) prove the two-function criterion.

For the scalar tests, \(K(|K|^2)=2S(v,v)\), and \((\mathcal L_Kg)(K,n)=2S(v,n)\). On the normal plane at a core point the linear part of \(n\) is an invertible map with value \(w\). The linear part of \(v\) is \(w\times T/b\). The quadratic term of the first scalar evaluates the entire normal quadratic form of \(S\). Vanishing of the second gives \(S(w,w\times T)=0\) for every normal \(w\). Testing on the two frame vectors and their sum forces a scalar normal block, hence a zero block by the trace condition. Each scalar test therefore detects exactly \(S|_\Gamma=0\). Finally on a regular flux torus the commuting frame \(B,K\) spans its tangent plane, with squared area \(H|K|^2-F^2\). As \(K(H)=K(F)=0\), invariance of the area form is equivalent to \(K(|K|^2)=0\). Propagation proves all six equivalences.

The same axial test gives the fixed strain-angle consequence suggested in [M139's review](../M139/REVIEW.md). On the punctured tube let \(e=n/|n|\) and \(j=e\times B/|B|\). If \(u_0 S(e,e)+v_0 S(e,j)=0\) for fixed real \(u_0,v_0\) with \(u_0^2+v_0^2>0\), the limiting \(e\) runs over the whole unit normal circle at each core point. For a trace-free normal block with entries \(U,V\), the two angular coefficients of this relation form a linear system in \(U,V\) with determinant of magnitude \(u_0^2+v_0^2\), by the double-angle formulas. Hence the axial strain vanishes, and (4) gives Killing on the curved-core branch.

## Normalized crossing and scope of the coefficient

In [the AX_p conventions](../../statements/AXp.md), use \(K=c(\psi)u,\ d\Psi=c(\psi)d\psi,\ F=c(\psi)\). At the normalized crossing \(a=b=F_0=\kappa=1,\ T=e_y,\ N=e_x,\ L=-e_z\). Thus \(\operatorname{Hess}\Psi(L,L)=-g_0/2\) and the coefficient in (4), up to its displayed sign, is **\(m g_0/2\)**. In (2) one has \(bA_{21}=h_0,\ J_T=-(p_0+l_0)\), so \(\tau=g_0/2-h_0-p_0-l_0\). Also \(dc(\psi)=0\) at the crossing, giving \(S(N,L)=s_0\) and \(\sigma'=-g_0s_0\). These identities concern actual tube germs and do not assert that finite-stage jets integrate.

An abstract flat quotient can have an everywhere geodesic closed core even with nonconstant strength on every regular torus. For example on \(\mathbb R^2\times(\mathbb R/2\pi\mathbb Z)\), take \(K=\partial_z\), \(\Psi=(d x^2+e y^2)/2\) with \(d,e>0,\ d\ne e\), \(B=(-e y,d x,b)\) with constant \(b>0\), and \(p=-(d+e)\Psi\). Then \(F=b,\ J=(d+e)K,\ B\times K=\nabla\Psi\) and the strength varies on each small ellipse times the circle. Here \(\nabla H=0\) on the core, so \(W=0\) and the division by \(\kappa\) in propagation is unavailable. The off-diagonal theorem applies. This example is Killing and only illustrates why (1) and the Frenet tests require a curved arc.

The present results cover shells whose fields and off-diagonal identity extend analytically to a nondegenerate elliptic core, by analytic continuation. For a general standalone shell an additional argument is needed. The two-function reduction leaves open whether the functions must be constant, and gives no bound on an arclength jet at a single point.
