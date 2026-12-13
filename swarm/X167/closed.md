# Loss of rotational symmetry in a smooth Euclidean MHS collar

**CLAIM, written proof.** There is a smooth nonvanishing scalar-pressure equilibrium in an open Euclidean **toroidal collar**, with regular nested pressure tori, which is rotational on the entire inner half of the collar and is nonrotational arbitrarily close on the outer side. The inner half is angular QA with nonconstant strength. Pressure has nonzero derivative and all field lines are closed, of poloidal homology, throughout the collar. The construction is nonlinear. Both the field and the surfaces match smoothly. The [filling argument](filling.md) supplies the solid core and an additional QA interval with finite, nonconstant rotational transform.

We first give an evolution of embedded surfaces with closed field lines. A scalar coefficient in this evolution can have a cubic zero at the joining torus. Its linearization has a pair of singular radial rates for each toroidal Fourier mode. A strictly positive constant in the square of the rates makes it possible to sum all nonlinear orders on a common collar, without crossing further resonances. The [geometric calculation](rates.md) and [convergence argument](closed_convergence.md) are parts of the proof.

## 1. An exact system with two scalar averages

Use a $2\pi$-periodic angle $t$ along each field line and an angle $\alpha$ labeling the lines on each torus. Let $X(s,t,\alpha)$ be the embedding, oriented by $H=\det(X_s,X_t,X_\alpha)>0$. Prescribe analytic profiles $b(s)>0$ and $P(s)=p'(s)$ and set
$$
 B\circ X=b(s)X_t,\qquad H=H(s,\alpha).
$$
This volume condition gives $\operatorname{div}B=0$. All surface geometry below refers to a fixed $s$. For $i,j\in\{t,\alpha\}$ put
$$
 g_{ij}=X_i\cdot X_j,\quad J_s=|X_t\times X_\alpha|,\quad
 n=(X_t\times X_\alpha)/J_s,\quad
 W_i{}^j=g^{jk}(\partial_i n\cdot X_k).
$$
Here $J_s$ denotes area density only. Use the normal speed fixed by volume and two shifts,
$$
 X_s=H n/J_s+\gamma^i X_i.                                  \tag{1}
$$
We seek the curl with coordinate components $(0,b C/H,-P/(bH))$, where $C=C(s,\alpha)$ is a free scalar. This curl would give the required force exactly since $\Omega(\operatorname{curl}B,B,\partial_s)=P$ in these coordinates. Write $\beta=B^\flat$ pulled back. The two equations
$$
 \partial_s\beta_t-\partial_t\beta_s=-P/b,\qquad
 \partial_s\beta_\alpha-\partial_\alpha\beta_s=-b C           \tag{2}
$$
preserve $\partial_t\beta_\alpha-\partial_\alpha\beta_t=0$ from the initial torus, since $C$ is independent of $t$. For the evolution we use the formula
$$
 \partial_t\gamma^i=F^i-H K^i-C L^i,\qquad
 F^i=-\frac{b'}b\delta^i_t-\frac P{b^2}g^{it},\quad
 K^i=2 W_t{}^i/J_s,\quad L^i=g^{i\alpha}.                    \tag{3}
$$
Indeed, differentiating $g$ by (1) gives the normal part $2(H/J_s)(\partial_i n\cdot X_j)$ plus the tangential Lie derivative. Hence $\partial_s\beta_i-\partial_i\beta_s$ equals $b'g_{ti}+2b(H/J_s)\partial_t n\cdot X_i+b g_{ij}\partial_t\gamma^j$ plus $\gamma^j(\partial_j\beta_i-\partial_i\beta_j)$. The last term vanishes when the tangential equation holds. To justify propagation without assuming this, substitute (3) into the formula and take the exterior derivative on the surface. The residual two-form $d_\parallel\beta$ obeys $\partial_s d_\parallel\beta=\mathcal L_\gamma d_\parallel\beta$. Zero initial data thus stay zero along the flow of $-\gamma$. This also works for smooth data at the join.

Denote $t$ average by a bar, and let $\mathcal I$ be the periodic, mean-zero primitive of the oscillatory part in $t$. Prescribe the mean of $\gamma$ to equal that of the reference rotational solution, a known pair of functions of $s$. Resolve the two averages of (3) by
$$
 C=\frac{\bar F^\alpha-H\bar K^\alpha}{\bar L^\alpha},\quad
 D=\bar K^t-\bar L^t\bar K^\alpha/\bar L^\alpha,\quad
 E=\bar F^t-\bar L^t\bar F^\alpha/\bar L^\alpha .
$$
Here $\bar L^\alpha>0$. Take $\gamma=\bar\gamma+\mathcal I(F-HK-CL)$. Substitution into (1) gives the exact system
$$
 X_s=\mathcal A(X,s)+H\mathcal G(X),\qquad D(X) H=E(X,s).   \tag{4}
$$
The first right side is defined by (1) and these primitive formulas. It is affine in $H$ because $H$ is independent of $t$. The second equation is an equation of functions of $(s,\alpha)$ only. Equations (1)–(3), hence MHS, follow from (4) with the initial constraint. No vector field is discarded when $D=0$.

## 2. A reference solution and the singular linearization

Use right-handed cylindrical coordinates $(\rho,z,\alpha)$ with Cartesian embedding $(\rho\cos\alpha,\rho\sin\alpha,-z)$. Take a meridian level function $s(\rho,z)$ on a planar annulus in $\rho>0$ with outward gradient and
$$
 \Delta^*s=s_{\rho\rho}+s_{zz}-s_\rho/\rho=-\rho^2 P(s).
 \tag{5}
$$
Then $B_0=\rho^{-1}(-s_z\partial_\rho+s_\rho\partial_z)$ has curl $-P\partial_\alpha$ and satisfies MHS. Write $u=1/|\nabla s|$, let $d\ell$ be arclength along a level curve and use signed curvature $\kappa$ positive on the outward-oriented normal of a circular level. Choose $t$ increasing along $B_0$ by $dt=b(s)\rho u\,d\ell$ where $b^{-1}=\oint \rho u\,d\ell/(2\pi)$. Then $H_0=1/b$, the reference value of the current coefficient $C$ is zero, and the rotational embedding $X_0$ solves (4). For analytic data these coordinates are analytic, by analytic normal flow and integration around the meridian. In particular
$$
 D(s):=D(X_0)=b(s)^2 D_E(s),\qquad
 D_E(s)=2\oint \rho\kappa u^2\,\frac{d\ell}{2\pi}.           \tag{6}
$$
This follows since $J_s=1/(bu)$ and $W_t{}^t=\kappa$.

Work in the cylindrical orthonormal frame rotating with the *label* $\alpha$, including its derivative when taking $\partial_\alpha$. Thus the linearization about $X_0$ is diagonal in label frequencies $k\in\mathbb Z$. Let $y$ and $h$ vary $X$ and $H$. With forcing for later use it has the form
$$
 y'=L_k y+G h+f,\qquad D h=\ell_k y+e,                       \tag{7}
$$
where $L_k=\partial_X(\mathcal A+H_0\mathcal G)$, $G=\mathcal G(X_0)$, $\ell_k=\partial_X(E-H_0 D)$. $G$ is meridional and independent of $k$. Here $\ell_k$ is a scalar functional and primes denote $s$ derivatives. Define
$$
 T_k=\ell_k'+\ell_k L_k,\qquad \nu_k=\ell_k G,\qquad
 \omega_k=T_k G .
$$
The key data used for the construction are
$$
 \begin{split}
 D(s)&=-c s^3+O(s^4),\quad c>0,\qquad \nu_k=O(s^2),\\
 \omega_k(0)&=-c_0-c_2 k^2,\qquad c_0,c_2>0 .
 \end{split}                                                \tag{8}
$$
The bound for $\nu_k$ is uniform. In fact it is independent of $k$. The [direct geometric calculation](rates.md) derives (8) from sign and derivative conditions on the meridian. The [filling construction](filling.md) realizes them with $P(0)>0$ and $|B_0|$ nonconstant around the joining meridian. The [alternative computation](closed_geometry.md) gives another check and a separate local choice of data.

## 3. From the linearization to exact loss of symmetry

For data (8) the [convergence proof](closed_convergence.md) supplies a real family analytic in a small parameter $\epsilon$, solving (4) on a common positive interval and matching $X_0,H_0$ to infinite order at zero. Its linear coefficient has frequencies $\pm1$ in the rotating frame, nonzero as a germ. Glue to $X_0,H_0$ on $s\le0$. For small parameter the image of any shorter closed collar is an embedded collar by $C^1$ closeness to an embedding on a compact set. More explicitly immersion and local injectivity hold in fixed small charts by the inverse function theorem and uniform first-derivative closeness. Pairs outside the chart neighbourhood of the diagonal have a positive initial separation by compactness. The prescribed determinant and $B$ stay nonzero. Pressure is monotone on a small interval. Equations (1)–(4) give a smooth solution with all the claimed field-line properties.

We check that the perturbation changes the field. On a common smaller image collar let $Y=y\circ X_0^{-1}$ at first order. The Eulerian field variation is $-[Y,B_0]$ since $B$ is transported from $b(s)\partial_t$. If this variation were zero on a positive germ, the pressure variation would be constant by force balance, hence zero by the match. Since $P\ne0$, $Y$ would be tangent. In base coordinates $Y=y^t\partial_t+y^\alpha\partial_\alpha$ commuting with $b\partial_t$ then has $t$-independent coefficients. For this infinitesimal relabeling the variation of the shift is
$$
 \delta\gamma^i=Y^j\partial_j\gamma_0^i+\partial_s y^i-
                          \gamma_0^j\partial_j y^i .
$$
Its $t$ average is $\partial_s y^i$ since $\gamma_0$ is rotational and $\gamma_0^\alpha=0$. The fixed means in (3) give $\partial_s y^i=0$, and the match implies $y=0$. The determinant then gives $h=0$, a contradiction. Hence the first variation changes $B$ in a nonzero toroidal harmonic arbitrarily close to the join.

For the actual family let $R$ be the **physical** rotation about the cylindrical axis. Suppose $[R,B]=0$ on a positive initial interval. Then $d(Rp)=0$ there by force balance and invariance of curl under Euclidean rotations. The constant is zero by continuity at the join. Thus $R s=0$ since $P\ne0$. Pull back $R$ to $Z=Z^t\partial_t+Z^\alpha\partial_\alpha$. Commutation with $b\partial_t$ gives $t$-independent components. A Killing field preserving $s$ also commutes with $\nabla s/|\nabla s|^2$, which pulls back to $\partial_s-\gamma^i\partial_i$ by (1). Averaging this commutator gives
$$
 \partial_s Z=-[Z,\bar\gamma]=0 ,
$$
since $\bar\gamma$ has only a $t$ component depending on $s$ alone and $Z$ is independent of $t$. Its value on the initial torus gives $Z=\partial_\alpha$. Thus $X_\alpha=R(X)$ and the embedding in the rotating frame has only the zero harmonic, as does its determinant. This contradicts the final paragraph of [the convergence proof](closed_convergence.md#3-nonlinear-summation-and-smooth-matching) for **every** sufficiently small nonzero parameter.

Another Euclidean symmetry cannot account for the departure. On the negative side a commuting Killing field $Q$ has $Qp$ constant by force balance. The flux of $Q$ through a compact leaf is zero by the divergence theorem, hence $Qs=Qp/P=0$ there. The flow is complete on each such compact torus. A translation or a nontrivial screw has unbounded orbits. Two different rotation axes are also impossible. They would both fix the area centroid of the torus and therefore intersect. Their infinitesimal generators and bracket would generate all rotations about the common point, forcing the torus to be a sphere.

On the inner collar $|B_0|=1/(\rho u)$ is nonconstant on each torus after shrinking. The rotation preserves the two closed leaf forms in [continuation §1](continuation.md#1-statements-and-geometry), hence has constant components in the corresponding joint Boozer angles. Its period gives the same primitive direction throughout. This proves angular QS on the inner half. The construction has no field-free layer, no sheet and no second symmetric outer piece.
