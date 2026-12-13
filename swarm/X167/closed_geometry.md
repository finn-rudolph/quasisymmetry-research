# Geometry and the rates of the closed-line system

This is part of the proof in [closed.md](closed.md). Use its signs and its equations (1)–(8). We compute the two scalar coefficients in the linearized evolution, first in the embedding and then by converting two radial jets to Eulerian variables. The last section constructs meridian data with the required signs.

## 1. The first scalar coefficient

On the rotational reference surface put
$$
 a=\rho^2 u^2,\qquad w=2\kappa u.
$$
Use a bar in this section for magnetic-time angle average. Then $g^{tt}=b^2 a$, $K^t=b w$, $D=b\bar w$. The reference shift is only in $t$ and obeys
$$
 \partial_t\gamma_0^t=-b'/b-P a-w,\qquad b'/b=-P\bar a-\bar w .
$$
Under outward normal flow of speed $u$, write $n_\rho$ for the radial component of the meridian normal. Equation (5) of [closed.md](closed.md) gives
$$
 u_s=u^2(\kappa-n_\rho/\rho)+P\rho^2u^3,\qquad
 a_s=a(w+2P a)                                               \tag{9}
$$
where these derivatives follow the normal. Indeed $s_{nn}+\kappa/u-n_\rho/(\rho u)=-P\rho^2$, $u_s=-u^3 s_{nn}$. At fixed time angle one must add $\gamma_0^t\partial_t$ to these derivatives. Thus
$$
 (\bar a)'=\overline{2aw+3P a^2+(b'/b)a}.
$$

The variation of the speed in (4) with respect to $H$ at fixed surface is
$$
 G=b (X_0)_s+\xi (X_0)_t,\qquad
 \partial_t \xi=P b(a-\bar a).
$$
Indeed its normal component is $bu$, and the change in the shift has $t$ derivative $-K^t+D$. To compute $\ell_k G$, vary the surface by this vector times $e^{ik\alpha}$. All linear contributions with an $\alpha$ derivative vanish here: the displacement is meridional, $g_{t\alpha}=0$, $K^\alpha=0$, and variations of mixed terms in the Schur complements $D,E$ have zero coefficient. In particular the first variation of $g_{\alpha\alpha}$ ignores the derivative of the scalar harmonic since $G\perp (X_0)_\alpha$. Consequently the meridian calculation suffices. The variation of $g^{tt}$ is its derivative $b\partial_s+\xi\partial_t$ minus $2g^{tt}\xi_t$, and the variation of $K^t=2\kappa/J_s$ is the same directional derivative minus $K^t\xi_t$. Holding the profiles fixed when taking $\partial_X$, we obtain
$$
 \begin{split}
 \ell_k G&=-P b\big((\bar a)'+2(b'/b)\bar a\big)-D'
              +\overline{(3P a+2w)\xi_t}\\
          &=-D'+P\bar a D .                                 \tag{10}
 \end{split}
$$
This proves the required uniform bound when $D$ has a cubic zero.

## 2. The second scalar coefficient

For this section suppose $D=D'=D''=0$ at $s=0$. Write $k$ for the integer toroidal frequency and $v=i k$. We derive the formula for $k\ne0$. At the end it extends polynomially to $k=0$.

A convenient test of the linearized maps in [closed (7)](closed.md#2-a-reference-solution-and-the-singular-linearization) is to prescribe $h=1$ in that frequency, solve $y'=L_k y+G$ with $y(0)=0$, and leave the scalar equation unmet. Only a finite Taylor jet of $y$ is used. The mean residual $r=D-\ell_k y$ then satisfies
$$
 r(0)=r'(0)=0,\qquad r''(0)=-\omega_k(0).                    \tag{11}
$$
Indeed $(\ell_k y)'=T_k y+\nu_k$ and (10) gives $\nu_k(0)=\nu_k'(0)=0$. All variations in what follows are Fourier coefficients with the factor $e^{ik\alpha}$ suppressed.

Here are the force errors for this test. In the first equation of [closed (4)](closed.md#1-an-exact-system-with-two-scalar-averages) the primitive projects off the mean. Hence in (3) its actual derivative differs from the prescribed right hand side by $r e_t$ at first order. If $Z$ is the variation of $\partial_t\beta_\alpha-\partial_\alpha\beta_t$, then
$$
 Z_s=\partial_t(\gamma_0^t Z)-v b g_{tt} r,\qquad Z(0)=0 .
$$
Indeed the $s,t$ and $s,\alpha$ exterior derivatives have added terms $b g_{tt}r$ and $\gamma_0^t Z$ respectively, and $\delta C$ is independent of $t$. Thus $Z=O(s^3)$ in these jets. The linearized residual one-form $(J\times B)^\flat-dp$ has $s,\alpha$ components $-r/a,b Z$ and zero $t$ component. Its pullback variation equals the Eulerian variation in base coordinates since the original residual vanishes.

Now use **orthogonal** meridian coordinates $(s,\theta)$ carried by the normal flow and fixed physical angle $\alpha$. In these coordinates the metric and densities are
$$
 \operatorname{diag}(u^2,\sigma^2,\rho^2),\quad
 H_E=\rho u\sigma,\qquad m=H_E/\sigma^2,\quad
 l=H_E/\rho^2,\quad L=u^2/H_E,\quad a=H_E m .
$$
Here $d\ell=\sigma d\theta$ and $t_\theta=b H_E$. Averages $\langle\,\cdot\,\rangle$ below are in $\theta$. Put
$$
 d=H_E'-P H_E a=2H_E\kappa u,\qquad D_E=\langle d\rangle .
$$
The formula follows from (9) and $\sigma_s=\kappa u\sigma$. The two Eulerian sources in [pressure (1)](pressure.md#1-exact-reduction), with the signs for an actual residual in the **linear** equation, are
$$
 S=H_E b Z,\qquad R=H_E r/a .
$$
In particular $\langle S\rangle'=-v\langle R\rangle$ by the time-average equation for $Z$ and $t_\theta=b H_E$. The field perturbation has zero divergence since its embedding determinant is $t$-independent, and it is tangent to the moving label since the magnetic lines have fixed labels.

For clarity we give the Eulerian elimination. Write the label perturbation as $e+z$ where $\langle e\rangle=0$ and $z$ is independent of $\theta$. Write $U,V$ for the variation of the magnetic field in contravariant components times $H_E$, and $\beta$ below for the varied field one-form in fixed coordinates. Set
$$
 w_1=\beta_\theta+P H_E(e+z),\qquad
 U=-\partial_\theta e,\quad
 V^\theta=m w_1-P a(e+z),\quad V^\alpha=l\beta_\alpha .
$$
Tangency gives the $U$ formula, and divergence gives $\langle V^\alpha\rangle=0$. The angular curl constraint is $\partial_\theta\beta_\alpha=v w_1+S$. The other field equations give
$$
 \begin{split}
 \partial_\theta e'&=\partial_\theta V^\theta+v V^\alpha,\\
 w_1'&=-\partial_\theta(L\partial_\theta e)+P a w_1+P d(e+z)+R,\\
 0&=\langle d e+a w_1\rangle + D_E z .
 \end{split}                                                 \tag{12}
$$
In fact these are divergence, the $s,\theta$ curl equation and the mean of [pressure (2)](pressure.md#1-exact-reduction) with $I=q=0$. The mean uses $\langle S'+v R\rangle=0$ and $P\ne0$. They can also be obtained by differentiating the angular curl constraint, using the prescribed radial force and integrating in $\theta$.

Let $\Pi$ remove the $\theta$ mean and $\mathcal I$ now denote the mean-zero $\theta$ primitive. Define
$$
 \mathcal C h=-\mathcal I\left(l\left[\mathcal I h-
                    \frac{\langle l\mathcal I h\rangle}{\langle l\rangle}\right]\right).
$$
Then $\langle h\mathcal C h\rangle$ for real $h$ is the integral average of $l$ times the square of the bracket, by integration by parts. It is strictly positive for nonconstant $h$. For $X=(e,w_1)^t$, equations (12) become
$$
 X'=\mathcal M_k X+f z+ (O(S),R)^t,\qquad \mathcal L X+D_E z=0,
$$
where $O(S)$ denotes the regular linear primitive term from $S$, vanishing through order two, and
$$
 \begin{split}
 \mathcal M_k X&=\binom{\Pi(m w_1-P a e)+k^2\mathcal C w_1}
 {-\partial_\theta(L\partial_\theta e)+P a w_1+P d e},\\
 f&=P(-\Pi a,d)^t,\qquad \mathcal L X=\langle d e+a w_1\rangle .
 \end{split}                                                 \tag{13}
$$
One has $\mathcal L f=P\langle a\rangle D_E$. Initial field and label variations are zero at $s=0$ since $y(0)=0$ on the whole torus and the base field is tangent. Also $z'(0)=-b(0)$ by $y'(0)=G$ and $ds(G)=b$.

Differentiate the constraint three times, using $D_E=D_E'=D_E''=0$. At zero $X'=0$, $X''=f z'$ and $X'''=(\mathcal M_k f+2 f')z'+f z''+(0,R'')^t$. Using $(\mathcal L f)'=0$ there gives
$$
 0=(\mathcal L'+\mathcal L\mathcal M_k) f\,z'
                       +\langle H_E\rangle r''.
$$
Since $\langle H_E\rangle=1/b$, (11) proves
$$
 \omega_k(0)=-b^2(\mathcal L'+\mathcal L\mathcal M_k) f
             =-b^2 P\big(C_0+k^2 C_2\big),                  \tag{14}
$$
where
$$
 \begin{split}
 C_2&=\langle d\mathcal C d\rangle,\\
 C_0&=\langle -a d'+a' d + m d^2 - L(\partial_\theta a)^2+P a^2 d\rangle .
 \end{split}                                                 \tag{15}
$$
To see (15), insert $f$ in (13), use $\langle d\rangle=\langle d'\rangle=0$ and integrate the second derivative of $a$ by parts. Terms with $P a d\Pi a$ cancel. The left side of (14) is a polynomial in $ik$ of degree at most two by the original linearization: both the angular coefficients and the differential terms depend on at most one $\alpha$ derivative, and the primitives are only in $t$. Thus the equality for all nonzero integers gives it also at zero. In particular no extra assumption on the zero toroidal mode was made.

## 3. Producing the cubic degeneracy and the signs

All arclength integrals hereafter include $1/(2\pi)$. Choose analytic Cauchy data on an embedded meridian closed curve at $s=0$: the curve itself and the outward derivative $1/u>0$. At any analytic choice of pressure derivative $P(s)$, equation (5) of [closed.md](closed.md#2-a-reference-solution-and-the-singular-linearization) is solvable on a small collar by analytic Cauchy–Kowalevski in signed normal distance. Its normal second derivative has nonzero coefficient. Local solutions agree on overlaps by uniqueness of their analytic Cauchy germs, and compactness gives a common width.

Write $u_\ell$ for an arclength derivative. Normal flow has $\kappa_s=-u_{\ell\ell}-\kappa^2 u$ (differentiate the unit tangent and normal along the flow) and $(d\ell)_s=\kappa u\,d\ell$. Together with (9) this yields
$$
 \frac{D_E'}4=
 \oint \left\{\rho(u u_\ell^2+\kappa^2 u^3)
    -\tfrac13\kappa n_\rho u^3+P\rho^3\kappa u^4\right\}d\ell . \tag{16}
$$
In the integration by parts use $\rho_{\ell\ell}=-\kappa n_\rho$. Thus $D_E=0$ specifies a weighted signed curvature integral. If $\oint\rho^3\kappa u^4\,d\ell\ne0$, set $P(0)$ to kill $D_E'$, then $P'(0)$ to kill $D_E''$, and $P''(0)$ to give $D_E'''<0$. Indeed the coefficient of each highest pressure derivative persists by (9) and (16). A polynomial $P$ suffices.

We give explicit limiting choices ensuring $P(0)>0$ and $C_0>0$. First translate a bounded meridian by a large distance $R_*$ so $\rho/R_*\to1$. Write $F_j=\oint\kappa u^j\,d\ell$ and $J_j=\oint\kappa^2 u^j\,d\ell$. At the planar limit require $F_2=0$, $F_4<0$, with a simple root of $F_2$ in a parameter of $u$. For large finite $R_*$ adjust that parameter to obtain exactly $D_E=0$. From (16) and (15),
$$
 \begin{split}
 \lim R_*^2 P(0)&=p_*=-\frac{J_3+\oint u u_\ell^2\,d\ell}{F_4},\\
 \lim C_0/R_*^3&=4J_5-12\oint u^3 u_\ell^2\,d\ell +2p_* F_6 . \tag{17}
 \end{split}
$$
For the second line use (9) and $d=2H_E\kappa u$. In detail
$$
 -a d'+a'd=2a H_E (u u_{\ell\ell}+\kappa u^2 n_\rho/\rho),\quad
 m d^2=4 a H_E \kappa^2 u^2,\quad
 L(\partial_\theta a)^2=H_E a_\ell^2/\rho^2 .
$$
After replacing $H_E d\theta$ by $\rho u\,d\ell$, the first term $2u^4 u_{\ell\ell}$ in the scaled limit contributes $-8u^3u_\ell^2$ on integration, and the third formula contributes another $-4u^3u_\ell^2$.

Here are smooth data with strict inequalities, to be approximated analytically. Use arclength modulo $2\pi$. Fix a sufficiently small $\delta>0$ and take
$$
 \kappa=1+\delta-\delta f_\epsilon(\ell)
$$
where $f_\epsilon\ge0$ is smooth, $\pi$-periodic, of average one, supported near $0\bmod\pi$ on intervals of width $\epsilon$, with $\oint f_\epsilon^2\,d\ell\to\infty$. The tangent angle obtained by integrating $\kappa$ differs from the circular one by $O(\delta)$ independently of $\epsilon$. Its increment in a half turn is $\pi$, so integrating the unit tangent gives a closed curve, embedded by $C^1$ closeness to the circle. Choose $u=1+(\zeta-1)w$ where $w$ is a fixed smooth $\pi$-periodic cutoff equal to one near the two spikes, supported in a fixed small width $r$, with $0\le w\le1$. First choose $r$ small, then $\epsilon$ so the spikes lie inside $w=1$.

The moments $F_j=(1+\delta)\oint u^j\,d\ell-\delta\zeta^j$ are independent of $\epsilon$. As $r\to0$ the equation $F_2=0$ has a simple root approaching $\zeta_*=\sqrt{(1+\delta)/\delta}>1$. At this limiting root $F_4<0$ and $F_6/F_4=1+\zeta_*^2<2\zeta_*^2$. Thus for a small fixed $r$ use the nearby root $\zeta$ with the same strict inequalities. Now send $\epsilon$ to zero with $r$ fixed. $J_3\to\infty$ and $J_5/J_3\to\zeta^2$ since the diverging part is on the spikes. The derivative integrals of $u$ are fixed. Consequently the last line of (17) divided by $J_3$ tends to $4\zeta^2-2 F_6/F_4>0$.

Fix such a smooth example. Trigonometric polynomial approximations of $\kappa$ preserving the mean and half-period, and of $w$, retain embeddedness, positivity of $u$, the simple root and the strict signs after readjustment of $\zeta$. These give analytic data. Finally use large finite $R_*$ and the adjustment above. Since $\kappa$ changes sign, $d$ is nonconstant and $C_2>0$. Now (6), (10), (14) and (16) prove all of [closed (8)](closed.md#2-a-reference-solution-and-the-singular-linearization). The limiting $u$ is nonconstant with distinct values on the spikes and away from them. Hence $1/(\rho u)$ is nonconstant for the final finite choices.
