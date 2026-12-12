# Pressure families at a fixed level

**Theorem (CLAIM, internally checked).** In each family and domain below, every regular pressure torus on the indicated branches contains a point with
$$
            d_S F\wedge d_S G\ne0,\qquad
            F=|\mathbf B|^2,\qquad G=\mathbf B\cdot\nabla F.
$$
Hence none has a one-angle Boozer strength, for any helicity or transform. Even the scalar triple-product identity fails. See [surface.md](surface.md) for the implications on a single leaf. The pressure derivative with respect to the displayed flux is nonzero in all cases. A regular change of flux label cannot affect the obstruction.

All Fourier coefficients use $\widehat f_j=(2\pi)^{-1}\int_0^{2\pi} f(t)e^{-ijt}\,dt$. The closed-line calculations extend the checks of [X72 §6](../X72/lane/result.md#L339) using the single-level idea of [S5](../../rounds/R21/strategy/strategy.tex#L279). The last section gives a stronger one-section test for shear and audits S5's two-section test separately. Selected algebraic identities are checked in [check.py](check.py) with [exact output](check.txt).

## 1. All three arbitrary-period families

Use [Issan et al. §2](../../refs/equilibria_arbitrary_field_periods.tex#L176). The allowed mode triples are

| Family | $(m_1,m_2,m_3)$ | Integer range |
|---|---|---|
| 1 | $(1,1+N,1+2N)$ | $N\ge1$ |
| 2 | $(1-N,1,1+N)$ | $N\ge2$ |
| 3 | $(1-2N,1-N,1)$ | $N\ge3$ |

Take $\rho_0,\rho_a>0$, either sign in $C_2(\rho_a)$, with that constant finite and real (zero allowed). The proof applies to every regular pressure contour giving an embedded torus in the smooth coordinate domain $\rho>0$, $D_\pm\ne0$, $\mathcal J\ne0$ of the paper. Thus it covers all its choices of $\rho_a$ and boundary flux giving such tori, including both transform branches of family 2. We need no sufficiency claim about parameter tests for global embedding.

Write $t=\zeta$, $r=\rho/\rho_0$ and set
$$
 a=m_1 C_1=\frac{\rho_0}{|m_1|}r^{m_1},\qquad
 b=m_3 C_3=\frac{\rho_0}{m_3}r^{-m_3},\qquad
 d=m_2 C_2,\qquad e=m_2\eta C_4 .
$$
All $m_i$ are nonzero and $m_3>0$. Both $a,b$ are strictly positive, also for negative $m_1$. Here
$$
 C_5=\frac{2\rho_0 r^{-N}}{N\sqrt{|m_1|m_3}},\qquad
 D_\pm=(m_1+m_2)a\pm(m_3+m_2)b,\qquad
 C_4=N^2 C_5/D_+ .
$$
In particular $N^2 C_5^2/4=ab$ since $m_1-m_3=-2N$. The formula
$d=m_2 C_2(\rho_a)(\rho_a/\rho)^N D_-(\rho_a)/D_-(\rho)$
is real rational in $r$. The flux and pressure are $2\psi=E-E_a$, $p=p_0-2\psi$, with $E=(a+b)^2+d^2+e^2$ and $E_a=E(\rho_a,0)$.

Differentiate the embedding in $t$ to obtain
$$
 B_x+iB_y=i e^{im_2t}\left(a e^{-iNt}+d+ie-b e^{iNt}\right),
 \qquad B_z=NC_5\cos Nt .
$$
In $F$ the coefficient at $2N$ is $-ab+N^2C_5^2/4=0$. The mean is $E$ and
$$
 \widehat F_N=(a-b)d+i(a+b)e,\qquad
 |\widehat F_N|^2=(a+b)^2 E-(a+b)^4-4ab\,d^2 .                \tag{1}
$$

Here $\mathbf B=\partial_t$ in the line chart. If the rank condition held everywhere, the modulus would be constant around the contour by [the closed-line test](surface.md#3-closed-lines-with-a-common-time-coordinate), including the possibility that it vanishes everywhere. But $\rho$ varies through an interval. For fixed $\rho$, fixing $E$ determines at most two $\eta$ since $m_2 C_4\ne0$. Thus for one **fixed real number** $E$ the rational right side of (1) would have to be constant on an interval and hence identically constant after clearing denominators.

Let $r$ tend to infinity for family 1, to zero for families 2 and 3. Then $a$ tends to $+\infty$. Along the positive real ray away from the finitely many poles, $-4ab\,d^2\le0$ and $(a+b)^2(E-(a+b)^2)$ tends to $-\infty$. This contradicts the identity. Only the rational expression has been extended. No field or real $\eta$ at the continued values is presumed.

## 2. Stretched integer-transform equilibria

In [Landreman §2](../../refs/analytic_3d_equilibrium.tex#L227) and [Issan et al. §2](../../refs/equilibria_without_stellarator_symmetry.tex#L146), take $0<\epsilon<1$, $-1<\tau_0<1$ with Landreman given by $\tau_0=0$. Set $\Omega=\sqrt{1-\tau_0^2}$, $\gamma=\arcsin\tau_0$, $z_c=-\tau_0/(2\Omega^2)$. The chart has $u^2+v^2<1/4$, $p=p_a-2\psi/\Omega^2$, $\mathbf B=\Omega\partial_\zeta$, $x,y$ of pure frequency one in $\zeta$ and
$$
 z=z_c+\Omega^{-2}\left[v\cos(2\zeta+\gamma)-u\sin(2\zeta+\gamma)\right].
$$
Thus only $B_z^2$ contributes at frequency four and
$|\widehat F_4|=(u^2+v^2)/\Omega^2$.
On each pressure circle
$$
 u=-\Omega^2\epsilon/2+r\cos\alpha,\qquad v=r\sin\alpha,\qquad
 0<r=\sqrt\psi<(1-\Omega^2\epsilon)/2
$$
the derivative of this modulus is $\epsilon r\sin\alpha$. The same closed-line test gives the contradiction. The limiting case $\epsilon=0$ has rotationally invariant field by the Cartesian formulas, so cannot qualify under the field-only condition.

## 3. Sheared equilibria including arbitrary real phase

### 3.1 Coordinates, signs and domain

Use the Cartesian definitions of [Landreman §3](../../refs/analytic_3d_equilibrium.tex#L466) and [Issan et al. §3](../../refs/equilibria_without_stellarator_symmetry.tex#L373). Here $S$ denotes the positive radial axis parameter. Take $\epsilon,S,\lambda>0$, any $\tau_1\in\mathbb R$, including Landreman's $\tau_1=0$. Write
$$
 \omega=x+iy,\quad K=\bar\omega\sqrt{1+\epsilon/\bar\omega^2},
 \quad \Xi=\omega K+\pi/2-S+i\tau_1,\quad \tau=-\lambda z .
$$
The square root has positive real part. The field and labels are
$$
 B_x+iB_y=\frac{i e^{i\tau}\sin\Xi}{2K},\quad
 X=\lambda B_z=\operatorname{Re}(e^{i\tau}\cos\Xi),\quad
 Y=\sin\tau,\quad s=\psi=(X^2+Y^2)/2,\quad p=p_a-s/\lambda^2.
$$
Here $Y$ is a scalar. For $\sigma>0$ take
$$
 h=\sqrt{4\sigma^2+\epsilon^2},\qquad
 a=\sqrt{(h-\epsilon)/2},\quad b=\sqrt{(h+\epsilon)/2},
 \qquad \omega=a\cos\zeta+i b\sin\zeta .
$$
Since $ab=\sigma$ and $b^2-a^2=\epsilon$, the expression $b\cos\zeta-i a\sin\zeta$ squares to $\bar\omega^2+\epsilon$ and its ratio to $\bar\omega$ has real part $\sigma/|\omega|^2>0$. Hence it is precisely $K$. Put
$$
 \xi=\sigma-S,\qquad
 \nu=\tau_1+\tfrac\epsilon2\sin 2\zeta,\qquad
 D=|K|^2=\tfrac12(h+\epsilon\cos2\zeta).
$$
Then $\Xi=\pi/2+\xi+i\nu$ and
$$
 X=-\sin\xi\cosh\nu\cos\tau+\cos\xi\sinh\nu\sin\tau,\qquad
 F=\frac{\cos^2\xi+\sinh^2\nu}{4D}+\frac{X^2}{\lambda^2}.      \tag{2}
$$

Use the displayed branch through $\xi=\tau=0$. Put
$$
 0<k=\sqrt{2s}<1,\qquad \alpha=\arcsin k<S,\qquad
 X=-k\cos\chi,\quad Y=k\sin\chi,\quad L=\cos\tau=\sqrt{1-Y^2}.
$$
Indeed
$$
 2s=\sin^2\xi+
   (\cos\xi\cosh\nu\sin\tau-\sin\xi\sinh\nu\cos\tau)^2.
$$
Thus $|\xi|,|\tau|\le\alpha$ on the branch. The inverse there is
$$
 \xi=\arctan(Y\tanh\nu/L)
     -\arcsin(X/\sqrt{\cosh^2\nu-Y^2}),\qquad \tau=\arcsin Y .
$$
The inverse follows by combining the two terms of $X$ into a shifted sine and taking the branch from zero. Its arguments stay regular since $k<1$. In particular $\sigma>0$ and $D>0$.

The strict cutoffs also have a geometric check. At fixed $\zeta$, vary $\xi$ from zero and make the squared term vanish by setting $(\cos\tau,\sin\tau)$ proportional to $(\cos\xi\cosh\nu,\sin\xi\sinh\nu)$, starting at $\tau=0$. If $\nu=0$ take $\tau=0$ throughout. Increasing $\xi$ gives a path from the axis to unbounded $\sigma$ with $2s=\sin^2\xi\le1$, meeting $2s=1$ only at critical points of $s$. This excludes an enclosing regular torus at or above that value. If $S<\pi/2$, decreasing $\xi$ to $-S$ reaches the excluded focal segment with $2s<\sin^2 S$ until the endpoint. An enclosing torus with filled interior in the chart must therefore have $k<\sin S$ in that case. At $\epsilon=0$ the Cartesian formulas have $K=\bar\omega$ and $\Xi$ depends only on $|\omega|^2$, so the field is rotationally symmetric even with real phase shift $\tau_1$.

### 3.2 Field derivatives on the leaf

At fixed $Y,\zeta$ one has
$$
 -X_\sigma=\cos\xi\cosh\nu\,L+\sin\xi\sinh\nu\,Y
 =T,\qquad T=\sqrt{\cosh^2\nu-k^2}.
$$
The square follows by adding $X^2$ to $X_\sigma^2$, and the sign follows from the branch at the axis. The horizontal coordinate tangents are orthogonal with lengths $\sqrt D/h,\sqrt D$ in order $\sigma,\zeta$, with positive determinant $D/h$, since $a'=b/h$, $b'=a/h$. In particular
$$
 \mathbf B\zeta=\frac{\operatorname{Im}((B_x+iB_y)K)}{D}
 =\frac{\operatorname{Re}(e^{i\tau}\sin\Xi)}{2D}=\frac{T}{2D},
 \qquad \mathbf B\chi=L .
$$
For a direct check of tangency and the latter formula put $Z=e^{i\tau}\cos\Xi$ and $W=e^{i\tau}\sin\Xi$. Then $\mathbf B\tau=-X$. From $K^2=\bar\omega^2+\epsilon$ and $\mathbf B\omega=iW/(2K)$ we get
$$
 \mathbf B\Xi=\tfrac i2(W-|\omega|^2\bar W/D),\qquad
 \mathbf B Z=-i X Z-\tfrac i2 W^2+\tfrac{i|\omega|^2}{2D}|W|^2.
$$
Taking the real part gives $\mathbf B X=\tfrac12\operatorname{Im}(Z^2+W^2)=Y L$. Together with $\mathbf B Y=-X L$ this gives $\mathbf B s=0$ and $\mathbf B\chi=L$ everywhere at $k>0$. Thus on this torus
$$
                       G=L F_\chi+\frac{T}{2D}F_\zeta .          \tag{3}
$$
The field is nonvanishing. For later use the signed volume density in $(s,\chi,\zeta)$ is
$$
 j=\frac{D}{\lambda h T L}>0 .
$$
Indeed $(X,Y)$ has determinant $-1$ in $(s,\chi)$, $\sigma_X=-1/T$ at fixed $Y,\zeta$ and $z_Y=-1/(\lambda L)$. In $(X,Y,\zeta)$ the physical determinant is $-D/(\lambda h T L)$, with the minus from exchanging $Y$ and $\zeta$. With the orientation of [surface.md](surface.md), $c_\chi=-j\mathbf B\zeta$.

### 3.3 Continuing identities without a choice of metric sheet

Take all surface derivatives in (2), (3) **before** restricting to $\chi=0$ or $\pi$. Write $\delta=\cos\chi=\pm1$ on these sections. There
$$
 Y=0,\quad X=-\delta k,\quad
 \sigma=S+\delta\arcsin(k/\cosh\nu),\qquad
 T=\cosh\nu\sqrt{1-k^2/\cosh^2\nu}.                         \tag{4}
$$
Define $v=\epsilon\sin 2\zeta=2(\nu-\tau_1)$ and $w=\epsilon\cos2\zeta$, so $\nu_\zeta=w$, $w_\zeta=-2v$. In particular $w^2=\epsilon^2-v^2$.

Suppose $F_\chi G_\zeta-F_\zeta G_\chi=0$ identically. After restriction and multiplication by a sufficiently large power of $D$ this is polynomial in $w$ with analytic coefficients in $\nu$ on the real phase interval. Indeed all $\chi,\zeta$ derivatives of $\sigma$ used here follow by implicit differentiation with divisor $-T$ in (2). The remaining divisors besides $D$ are nonzero constants or powers of $h,T,L$ with $L=1$ on the sections. Reduce by $w^2=\epsilon^2-v^2$ to $A(\nu)+w B(\nu)$. Both signs of $w$ occur at every $\nu$ in the open interval $(\tau_1-\epsilon/2,\tau_1+\epsilon/2)$ on each section. Thus $A=B=0$ there.

For each positive integer $\ell$, continue these zero identities to $\nu=2\pi i\ell$. From a real interior point go along the real axis to $R\gg1$, vertically to $R+2\pi i\ell$, then horizontally to $2\pi i\ell$. On both horizontal segments $\cosh\nu$ is real and at least one, so $|k/\cosh\nu|<1$ and $\sigma\ge S-\alpha>0$. On the vertical segment $|\cosh\nu|\ge\sinh R$, so $\sigma$ stays arbitrarily close to the positive $S$ as $R$ grows. Formula (4) with the principal arcsine and square root is analytic all along this path, and $h$ stays on the branch positive at positive $\sigma$. In particular $T$ and $h$ do not vanish. The reduction to $A,B$ removed any need to choose a branch of $w$ or divide by $D$ during continuation. At the endpoint either square root for $w$ has $|w|\to\infty$ as $\ell\to\infty$, so $D=(h+w)/2$ is nonzero there for large $\ell$. The original identity must hold there for both signs. These are complex evaluations of real analytic formulas, without conjugating continued variables.

### 3.4 One-section contradiction for the scalar test

At such an endpoint set $r=\sqrt{1-k^2}>0$. Then $\cosh\nu=1$, $\sinh\nu=0$, $\xi=\delta\alpha$, $\sigma=S+\delta\alpha$, $L=1$, $T=r$. The implicit derivatives are
$$
 \sigma_\chi=\sigma_\zeta=0,\qquad
 \sigma_{\chi\chi}=-\delta k r,\qquad
 \sigma_{\chi\zeta}=\delta k w .
$$
In detail, (4) gives $\sigma_\zeta=0$ there. Differentiating the forward $X$ equation in $\chi$ at $Y=0$ gives $\sigma_\chi=\delta k\tanh\nu$ along the section, hence the mixed derivative. At the endpoint the second derivative equation is $\delta k=-r\sigma_{\chi\chi}+\delta k^3$.

Write $P=(\cos^2\xi+\sinh^2\nu)/(4D)$, with $P_\sigma$ at fixed $\zeta$. At the endpoint
$$
 P_\sigma=-\frac{\delta k r}{2D}-\frac{r^2\sigma}{2hD^2},\qquad
 F_\chi=0,\qquad F_\zeta=\frac{r^2 v}{4D^2}\ne0 .
$$
Here $D_\zeta=-v$ along the leaf, with $v=2(2\pi i\ell-\tau_1)\ne0$. Since $(T/(2D))_\chi=0$ and the vertical part $X^2/\lambda^2=k^2\cos^2\chi/\lambda^2$ has second derivative $-2k^2/\lambda^2$, equation (3) gives
$$
 \begin{aligned}
 G_\chi
 &=P_\sigma\left(-\delta k r+\frac{r}{2D}\delta k w\right)
                  -\frac{2k^2}{\lambda^2}\\
 &=\frac{k^2 r^2 h}{4D^2}+\frac{\delta k r^3\sigma}{4D^3}
                  -\frac{2k^2}{\lambda^2} .
 \end{aligned}                                                  \tag{5}
$$
For fixed parameters the limit as $\ell\to\infty$ is $-2k^2/\lambda^2\ne0$. Thus the determinant is $-F_\zeta G_\chi\ne0$ for large $\ell$, contradicting its assumed identical vanishing. Either section suffices. Small $k$, large $\lambda$ or an extreme phase can change the required $\ell$, which is free in this argument.

### 3.5 Check of the two-section proposal

For completeness the same continuation applies to [S5's coframe identity](../../rounds/R21/strategy/strategy.tex#L310). In the horizontal metric the diagonal entries are $D/h^2,D$. Thus for $i=\chi,\zeta$ the tangential magnetic covector has
$$
 b_i=\frac{D}{h^2}(\mathbf B\sigma)\sigma_i
       +D(\mathbf B\zeta)\partial_i\zeta+B_z z_i,\qquad
 \mathbf B\sigma=L\sigma_\chi+\frac{T}{2D}\sigma_\zeta .
$$
Also $c_\chi=-j\mathbf B\zeta$ and $c_\zeta=j\mathbf B\chi$. These expressions have precisely the allowed divisors in §3.3. At the endpoint $b_\chi=B_z z_\chi=k^2/\lambda^2$ and $c_\chi=-1/(2\lambda h)$. Since $F_\chi=0$ and $F_\zeta\ne0$, the transverse equation $(b-Cc)\wedge dF=0$ forces
$$
                  C=-2k^2 h(S+\delta\alpha)/\lambda .
$$
The two values differ since $h(S+\alpha)^2-h(S-\alpha)^2=16 S\alpha>0$. This verifies the proposed sign and incompatibility. The resonance case is separately impossible by [surface.md §2](surface.md#2-resonance-at-active-pressure), or directly by (5). Neither argument uses irrational transform, a hypothesis about shear size, or a radial derivative of QS.
