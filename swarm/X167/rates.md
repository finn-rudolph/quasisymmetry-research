# Direct computation of the two radial rates

This is the geometric step in [closed.md](closed.md). We use only the surface maps in its §1. An alternative check via fixed-space curl equations is in [closed_geometry.md](closed_geometry.md).

## 1. Meridians and derivatives of the averages

All quantities in this section are evaluated on the rotational reference solution. A bar means time-angle average $\int dt/(2\pi)$, and arclength integrals below include $1/(2\pi)$. Use the following scalar notation on the meridian:
$$
 \sigma=|X_t|,\quad d=1/(\rho\sigma)=b u,\quad
 a=1/(b^2\sigma^2)=\rho^2 u^2,\quad K=K^t=2d\kappa,\quad H=H_0=1/b .
$$
In these formulas $X=X_0$. Then $g_{t\alpha}=0$, $g_{\alpha\alpha}=\rho^2$, $L^t=F^\alpha=K^\alpha=0$, $D=\bar K$, and $\bar F^t=-b'/b-P\bar a=H D$. The two vectors defining the radial evolution on meridional embeddings take the form
$$
 \mathcal A=v X_t,\qquad G=\mathcal G=d n+\xi X_t,\qquad
 v_t=-P(a-\bar a),\quad \xi_t=-K+D .                          \tag{1}
$$
Here $\bar v$ is the fixed gauge in [closed (3)](closed.md#1-an-exact-system-with-two-scalar-averages) and $\bar\xi=0$.

The normal flow in the meridian, with speed $u$, satisfies
$$
 \begin{split}
 u_s&=u^2(\kappa-n_\rho/\rho)+P\rho^2 u^3,\qquad
 \rho_s=u n_\rho,\qquad (d\ell)_s=\kappa u\,d\ell,\\
 \kappa_s&=-u_{\ell\ell}-\kappa^2 u,\qquad
 a_s=2a(\kappa u+P a).
 \end{split}                                                  \tag{2}
$$
The $s$ derivatives in (2) follow the normal, and $\ell$ subscripts denote arclength differentiation. Indeed $s_{nn}+\kappa/u-n_\rho/(\rho u)=-\rho^2 P$ and $u_s=-u^3 s_{nn}$. Differentiating the unit tangent along normal motion gives $u_\ell n$ and the curvature formula. The two integrals used for prescribing the reference surface are
$$
 \begin{split}
 D_E&=2\oint\rho\kappa u^2\,d\ell,\qquad D=b^2 D_E,\\
 D_E'/4&=\oint\left\{\rho(u u_\ell^2+\kappa^2 u^3)
     -\tfrac13\kappa n_\rho u^3+P\rho^3\kappa u^4\right\}d\ell .
 \end{split}                                                  \tag{3}
$$
The first uses $dt=b\rho u\,d\ell$, the second follows by (2) and integration by parts with $\rho_{\ell\ell}=-\kappa n_\rho$.

For a fixed-profile meridian displacement $Y=\varphi n+\eta X_t$ the variations are
$$
 \begin{split}
 \delta a&=-2a\kappa\varphi+\eta a_t-2a\eta_t,\\
 \delta d&=-d(\kappa+n_\rho/\rho)\varphi+\eta d_t-d\eta_t,\\
 \delta K&=-2d\big(\varphi_{\ell\ell}
                +(2\kappa^2+\kappa n_\rho/\rho)\varphi\big)
                      +\eta K_t-K\eta_t .
 \end{split}                                                  \tag{4}
$$
Indeed $\delta\sigma/\sigma=\kappa\varphi+\eta\sigma_t/\sigma+\eta_t$, $\delta\rho=n_\rho\varphi+\eta\rho_t$, and use (2) for the normal variation of curvature with speed $\varphi$. The scalar row of [closed (7)](closed.md#2-a-reference-solution-and-the-singular-linearization) is $\ell_0 Y=-P\,\overline{\delta a}-H\overline{\delta K}$, or
$$
 \ell_0 Y=\overline{
 2P a\kappa\varphi+
 2H d\big(\varphi_{\ell\ell}+(2\kappa^2+\kappa n_\rho/\rho)\varphi\big)
 +(3P a+2H K)\eta_t}.                                        \tag{5}
$$
For a meridional $Y$ times a toroidal harmonic this remains $\ell_k Y=\ell_0 Y$ after suppressing the harmonic. The additional $\alpha$ derivative changes only mixed terms at first order, which do not contribute to $D,E$ since $\bar L^t=\bar K^\alpha=\bar F^\alpha=0$. For a displacement $\eta X_\alpha$ times the same harmonic,
$$
 \ell_k(\eta X_\alpha)=ik H\overline{K\eta}.                  \tag{6}
$$
This tangential reparametrization leaves $g^{tt}$ and $W_t{}^t$ unchanged to first order and changes the area density by the factor $ik\eta$. Equivalently differentiate the two tangent vectors in the formulas defining $D,E$.

## 2. The first scalar coefficient

We compute $\nu_k=\ell_k G$ on the reference collar, not just at the joining torus. Since $(X_0)_s=\mathcal A+H G$, one has $G=b(X_0)_s-b v X_t$. In varying $g^{tt}=b^2 a$ and $K$ along this vector the radial part uses the full derivative of the geometry. The other part is the tangential term of (4). Thus
$$
 \nu_k=-P b\left((\bar a)'+2(b'/b)\bar a\right)-D'
                     +P b\,\overline{(3P a+2H K)(a-\bar a)}.
$$
Here $b$ is held fixed in the map $\partial_X E$, explaining the derivative of $b^2 a$ in the first term. To convert the normal derivative of $a$ in (2) to one at fixed time angle, add $(v+H\xi)a_t$. Since $(v+H\xi)_t=-b'/b-Pa-HK$, averaging gives
$$
 (\bar a)'=\overline{2H K a+3P a^2+(b'/b)a}.
$$
Using $-b'/b=P\bar a+H D$ proves
$$
 \nu_k=-D'+P\bar a D .                                       \tag{7}
$$

## 3. The second scalar coefficient

Now suppose $D=D'=D''=0$ on the joining torus. At this point $\nu_k=\nu_k'=0$, so
$$
 \omega_k=T_k G=\ell_k Z_k,\qquad Z_k=L_k G-G'.
 \tag{8}
$$
Here $G'$ is the ordinary derivative along the reference solution in the rotating frame. We calculate both the meridional and the azimuthal part of $Z_k$.

**Meridional part.** Because $\mathcal G$ has no explicit $s$ dependence, the zero-frequency commutator in (8) is
$$
 Z_0=\partial_X\mathcal A[G]-\partial_X\mathcal G[\mathcal A] .
$$
Differentiate (1) using (4). For the displacement $v X_t$ the variations of $d,n$ are $v d_t-d v_t,v n_t$. Consequently
$$
 Z_0=d v_t n+\eta X_t,\qquad
 \eta=\delta_G v-\delta_{\mathcal A}\xi+v\xi_t-\xi v_t .
$$
At $D=0$, $\delta_G a=aK+\xi a_t$ and $\delta_{\mathcal A}K=v K_t-K v_t$. Differentiating $\eta$ in $t$ therefore gives, modulo its constant term,
$$
 \eta_t=-P(aK+\xi a_t)+v K_t-K v_t-v K_t+P\xi a_t=-P\bar a K.
$$
The right side already has zero mean. Since $\xi_t=-K$, $Z_0$ differs from $-P d a\,n+P\bar a\,G$ by a constant times $X_t$. This constant is killed by (5) and $\ell_0 G=0$ by (7). Hence
$$
 \omega_0=-b^2 P C_0,\qquad
 C_0=\oint\rho u\big\{2P a^2\kappa u
       +2u\big((u a)_{\ell\ell}+(2\kappa^2+\kappa n_\rho/\rho)u a\big)\big\}\,d\ell .
 \tag{9}
$$
This is (5) with $\varphi=-P d a$, using $d=bu$ and converting the mean to arclength. In particular at $u=1$ integration by parts yields
$$
 C_0=4\oint \rho^3\kappa^2\,d\ell +2P\oint\rho^5\kappa\,d\ell .
 \tag{10}
$$
Indeed $a=\rho^2$, and the extra integral is $\oint(4\rho\rho_\ell^2-2\rho^2\kappa n_\rho)d\ell=0$.

**Azimuthal part.** The only additional input in $L_k G$ relative to $L_0 G$ is the increment $ikG$ of the varied $X_\alpha$, and its $t$ derivative. In the next formulas $\delta$ denotes only this additional variation. From orthogonality
$$
 \delta g^{\alpha t}=-ik\xi/\rho^2,\quad
 \delta n=-ik d X_\alpha/\rho^2,\quad
 \delta K^\alpha=-2ik d(d_t-d\rho_t/\rho)/\rho^2 .
$$
For the last identity use $K^\alpha=2d g^{\alpha j}(\partial_t n\cdot X_j)$: the terms from $\delta g^{\alpha t}$ and $\partial_t n\cdot ikG$ cancel. The remaining contribution is from $\partial_t\delta n\cdot X_\alpha$. No meridional component is altered. In the primitive for the shift,
$$
 (\delta\gamma^\alpha)_t=\frac{ik}{\rho^2}
       \left(P\xi/b^2+2H d(d_t-d\rho_t/\rho)-c_*\right),
$$
where $ik c_*=\delta C$ removes the mean. The normal-speed term $H d\,\delta n$ adds $-ik H d^2/\rho^2$ to the coefficient along $X_\alpha$. Thus
$$
 Z_k=Z_0+ik\eta_* X_\alpha,\qquad
 (\eta_*)_t=\frac{P}{b^2\rho^2}(\xi-\xi_*),\qquad
 \xi_*=\frac{\overline{\rho^{-2}\xi}}{\overline{\rho^{-2}}}.
$$
The derivative of $-H d^2/\rho^2$ has canceled the second term in the shift. Equations (6) and (8) give
$$
 \omega_k=-b^2P C_0-k^2\frac{P}{b^3}
                  \overline{\rho^{-2}(\xi-\xi_*)^2}.         \tag{11}
$$
Here $\overline{K\eta_*}=\overline{\xi(\eta_*)_t}$ since $\xi_t=-K$. The last square is strictly positive when the curvature changes sign. With $P>0$, $C_0>0$ and a negative cubic leading coefficient of $D_E$, (3), (7), (11) verify [closed (8)](closed.md#2-a-reference-solution-and-the-singular-linearization) for every integer $k$ at once.
