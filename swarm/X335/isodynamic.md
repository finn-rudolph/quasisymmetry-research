# Departure on a constant-strength joining torus

**Theorem. CLAIM, internally checked.** A joining torus with constant field strength is possible in the closed-line construction. There is a smooth Euclidean MHS **collar**, with pressure strictly increasing, one turn in each direction per closed line, and rotational symmetry on its inner half. The joining torus has $|B|=1$ everywhere. Every outer torus fails Boozer quasisymmetry of every helicity. The field has no infinitesimal Euclidean symmetry.

The joining meridian is a plain ellipse. Three real parameters are fixed by a unique local root of three explicit quadratures. Only two convergent recursions beyond this are required, one for the Taylor series of the rotational reference in the physical radial variable and the other for the flat exterior. This addresses an exceptional case of [the complex orbit test](complex_orbit.md). It is a different branch from the better shaped [filled example](quartic.md). This branch is local, with no filling claimed. Its pressure increases outwards.

## 1. Two derivatives of the period

Use coordinates $(\rho,z,\phi)$, with $z$ minus physical height. On an oriented meridian in $\rho>0$ denote arclength by $\ell$, signed curvature by $K$ (positive on circles), outward normal by $n$, $L=n_\rho/\rho$, and $T_\rho=\rho_\ell$. Write $\int$ for the meridian integral with measure $d\ell/(2\pi)$. Let $u$ be the normal speed for increasing poloidal flux $s_P$, and $I$ the azimuthal momentum. For the moment take the pressure constant and the azimuthal advance in turns fixed at $q$. The period in units of $2\pi$ and the winding are
$$
          \mathcal T=\int \rho u,\qquad q=I\int u/\rho .
$$
At a torus with $|B|=1$ put
$$
     a=I^2,\quad h=\rho^2-a>0,\quad w=h^{-1/2},\qquad u=w,
$$
$$
     C=\int (K-L)w^2/\rho,\quad E=\int n_\rho w^4,\quad
     V=\int\rho w^3,\quad j=-2a C/V .
$$
Then the following formulas hold, with primes denoting poloidal flux derivatives,
$$
 \begin{split}
 \mathcal T'&=2\int (K+aL/h)/\rho,\\
 \mathcal T''&=2\int\frac{w}{\rho}
 \left[2K^2+\left(-1+\frac{5a}{h}\right)K L
               -\frac{4a}{h}L^2+\frac{\rho^2 T_\rho^2}{h^2}\right]
                      +2j(C+3E).                                    \tag{1}
 \end{split}
$$

To see this use the normal flow of the meridian and the force-free Grad–Shafranov equation, as in [the scalar chart](constants.md#1-scalar-derivatives-in-a-chart-without-primitives). For general $u$ put $j=I I'$. Then
$$
 u'=(K-L)u^2+j u^3,\quad (d\ell)'=Ku\,d\ell,\quad
 0=q'=2I\int (K-L)u^2/\rho+I'\int u(1+I^2u^2)/\rho .
$$
At the chosen torus this gives the stated $j$. For any $u$,
$$
 \mathcal T'=\mathcal T'-I q'
      =2\int (hK+a L)u^2/\rho+j\int (h u^2-1)u/\rho .
$$
Evaluate once at $u=w$, then differentiate the **general** expression and evaluate again. Use $h'=2\rho^2 w L-2j$, $K'=-w_{\ell\ell}-K^2 w$, $L'=-T_\rho w_\ell/\rho-L^2 w$ and $(h u^2)'=2w(K+aL/h)$. The terms with $j$ combine to $2j(C+3E)$. For the spatial derivatives integrate $-w_{\ell\ell}/\rho$ by parts and use $w_\ell=-\rho T_\rho w^3$, giving (1).

In the volume label $s$ with $ds/ds_P=\mathcal T$, the speed coefficient of the field is $b=1/\mathcal T$. In the notation of [the recursions](series.md), the force-free reference obeys $X_s=G$ and $D=-b_s/b=\mathcal T'/\mathcal T^2$. Thus when $\mathcal T'=0$, one has $GD=\mathcal T''/\mathcal T^3$. For nonzero pressure one instead has $X_s=G+\zeta A$, $\zeta=p_s/b^2$. On a constant-strength meridian $A=0$, since the two scalar products $X_t^2$ and $X_t\cdot X_\alpha$ are constant and $V$ of [the surface formulas](series.md#1-surface-operators) equals $e_1/X_t^2$. So the value of $D_s$ at this torus is unchanged by pressure. These conclusions concern jets of the rotational references with fixed winding.

**Purely poloidal case.** If $I=0$, integrating $K n_\rho=-\rho_{\ell\ell}$ by parts gives
$$
               \mathcal T''=2\int(2K^2/\rho^2+4 T_\rho^2/\rho^4)>0 .
$$
Thus no pure poloidal rotational reference with isodynamic join can achieve a double or higher zero of $D$. This argument by itself does not rule out a mechanism using a simple zero.

## 2. A mixed torus and the next pressure coefficient

Take the meridian and angular coordinate
$$
 \rho=1+e\cos\theta,\quad z=k e\sin\theta,\quad
 t_\theta=\rho w\ell_\theta/\mathcal T,\quad
 \phi=\alpha+\int_0^\theta \sqrt a\,w\,\ell_\theta/\rho\,d\theta,\quad t(0)=0 .
$$
This is an analytic rotational surface $X_*$. Choose $(e,k,a)$ solving
$$
     \sqrt a\int w/\rho=1,\qquad \mathcal T'=\mathcal T''=0
$$
by (1). The root is near
$$
     (0.78255081129,\ 4.26906911752,\ 0.00642685745).
$$
Use the box of radius $10^{-20}$ about the more precise last midpoint in [the interval log](isodynamic_signs.txt). Our [script](isodynamic_signs.py) proves existence and uniqueness in this box. The join has $D=GD=0$. With $Z=[G,A]$ in the convention of [the scalar and rate calculations](constants.md), the same certificate gives
$$
          0.56<ZD<0.57,\qquad -27<GGD<-26,\qquad
             47<\zeta_*=-GGD/ZD<48 .                                \tag{2}
$$

Details of the certificate follow. The functions in (1), their parameter derivatives and the scalar jets of $D$ are evaluated by [complex strip enclosures](constants.md#3-ball-certificate), using 1536 real samples, 384 strip boxes of half-width $1/16$ in the imaginary direction and 200 bits. All square roots have arguments with positive real part on the boxes. For the three quadrature equations $F(y)=0$ the last midpoint $y_*$ and preconditioner $M=F'(y_*)^{-1}$ satisfy $\|M F(y_*)\|_\infty<10^{-21}$ and $\|1-M F'\|_\infty<1/10$ throughout the box. Hence $y\mapsto y-MF(y)$ contracts the box strictly into itself. The mixed jet for $GGD$ uses $X_*+uG+vG+uv\,dG[G]$ with $u^2=v^2=0$. The $ZD$ check uses $Z=dA[G]-dG[A]$. The calculation employs $q=1$ in the normalized meridian chart when computing the surface derivatives at the certified root. The denominator for the azimuthal momentum there agrees with $I=\sqrt a$ at that root. As an additional numerical check [isodynamic.py](isodynamic.py) differentiates the unsimplified period derivative by a complex step. The [output](isodynamic.txt) agrees with (1), to absolute error below $10^{-10}$ on the six cases. Only the ball check is used for the signs.

Run both from repository root with

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/isodynamic_signs.py
    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/isodynamic.py

## 3. Explicit reference and rates

Set $\zeta(s)=\zeta_*+\zeta_1 s+\zeta_2 s^2$. Compute the Taylor series at the joining surface $X_*$ by
$$
 [s^{i+1}]X_0=\frac1{i+1}[s^i](G+\zeta A)(X_0).
$$
Take $b(0)=1/\mathcal T$, $b'/b=-D-\zeta Q$, $p(0)=1$, $p'=b^2\zeta$ by quadrature in $s$. These primes and all subsequent primes use the volume label on the reference. The series converges on a positive disk by the angular estimate and radial integral contraction in [the first-series proof](series_proof.md#3-analytic-angular-estimates), integrating along complex radial segments with the strip width decreasing linearly in the modulus. The tangential constraint holds initially since $X_t\cdot X_\alpha$ and $X_t^2$ are both constant. It propagates by [the same surface equations](series_proof.md).

Here $A_*=0$, so $X_0'(0)=G_*$, $A(X_0)=s Z_*+O(s^2)$ and $D(X_0)''(0)=GGD+\zeta_* ZD=0$. For $i=1,2$ set $\zeta_i$ successively to make $[s^{i+2}]D(X_0)=0,-1$ respectively. This is a linear scalar solve at each step. Changing $\zeta_i$ first changes $X_0$ at order $i+2$ by $Z_*\Delta\zeta_i/(i+2)$, so the coefficient is $ZD/(i+2)\ne0$. Now
$$
                     F(s)=D(X_0)=s^4 d(s),\qquad d(0)=-1 .
$$
The reference has the angle reversal and horizontal half-turn symmetry used in [the rate calculation](constants.md#2-coefficient-of-the-square-of-the-frequency). Use $L_0,\ell,C,\nu,J$ as in [the second series](series.md#3-second-series), independently of the meridian scalars in §1. Then
$$
             \nu=-F'+\zeta Q F=O(s^3),\qquad
           (\ell C)_k(0)=-\zeta_*(ZD+r_2 k^2)_*,\qquad r_2>0.          \tag{3}
$$
In detail $Z_* = dA[G]$ is a tangent variation, and its two coefficients are periodic in $t$. At $g=X_t^2$ constant and $I_t=X_t\cdot X_\alpha$ constant, the differential of $Q$ is $-\overline{\delta g}/g^2$, by differentiating $\lambda^t\bar S\lambda$ and using $\bar V_2=0$. The mean $\overline{\delta g}$ vanishes for this tangent variation by integration in $t$. Thus $ZQ=0$. The same differential vanishes for **any** variation of the column $U=X_\alpha$ alone, so the order-$\zeta^2$ term in (7) of [the rate calculation](constants.md) is exactly zero. Formula (6) there gives $r_2=\overline{S_{22}(\lambda^t\eta)^2}$. Its vanishing would give $\lambda^t K=0$ everywhere by differentiation in $t$ since $D=0$. This would make $X_{tt}$ tangent. It is also normal by the two constant products and rotationality, impossible along a closed regular curve. This proves (3). In particular all modes, including zero, have real nonzero rates $\pm\lambda_k$, with $\lambda_k^2=\zeta_*(ZD+r_2 k^2)_*$.

## 4. Flat series and waveform

Use [the second series (2)–(3)](series.md#3-second-series) on $0<s\le s_+$ with these replacements throughout,
$$
      r=s^2,\quad \tau=-1/s,\quad d=d(s),\qquad
         3\sqrt{s}/2\ \mapsto\ 2s,\qquad
         3\sqrt{s}\ \mapsto\ s^2 F'/F .
$$
Keep $d(0)$ when forming $M_*$. Use both forward integrals at mode zero exactly as before. Take $X=X_0$ for $-s_+\le s\le0$, and $B=b X_t$ everywhere. The series verification in [§§6–8 of the proof](series_proof.md#6-exterior-coordinates-and-the-recursion) carries over as follows.

* The transformed equations there differentiate $x_1=Nu/r$ and $x_2=\ell z/F$ in $\tau$. The two diagonal subtraction terms are $r'$ and $r F'/F$, exactly the replacements above.
* Pick $\max(\lambda_1/2,\lambda_0)<\sigma<\lambda_1$. The zero mode exponential is now allowed to grow in the forward integral, with gap $\sigma-\lambda_0>0$. Use $W=s^5 e^{\sigma(\tau-\tau_+)}$ instead of $s^4 e^{\sigma(\tau-\tau_+)}$. The scalar logarithmic derivative is $\sigma+5s+K_0|k|s^2$. The integration gain in (10) is $K_0^{-1}+s_+^2/\sigma$, while the small diagonal errors in (11) are $O(s_+)$. The factors $W/F$ and $W/r$ are bounded. Hence the same contraction gives convergence at $w=1$ for small $s_+$ and then small nonzero amplitude $\epsilon$. The final denominator is bounded below by $s^4/2$ and the same polynomial losses preserve flatness.
* On the restricted interval in (12)–(13) replace $\sqrt{s}$ by $s$ and $s^{-3}$ by $s^{-4}$. Indeed the undifferentiated integral gains $s^2/\sigma$ and $W/s^4$ is increasing. Choose $\eta>0$ with $\lambda_1+\eta<2\sigma$. The resulting mode-one coefficient satisfies $|a_+|\ge|\epsilon|e^{(\lambda_1+\eta)(\tau-\tau_+)}/4$. For $y=X-X_0$, the conclusion before replacing $G(s)$ by $G(0)$ is
$$
       \frac{y_1}{s^2 a_+}=\tfrac12 G_*+O(s)+O_+(|\epsilon|).
$$
The estimates include one time derivative, and every quadratic error bounded by a fixed power of $s^{-1}$ times $|\epsilon|^2 W^2$ is negligible relative to $s^3|a_+|$ uniformly as $\epsilon\to0$ at fixed sufficiently small endpoint.

It remains to detect the strength variation, since the usual first derivative of the waveform average vanishes here. On the reference write $g=X_{0,t}^2=g_*+s g_1(t)+O(s^2)$. We have $\bar g_1=0$ and $g_1\ne0$. Indeed at the join $X_0'=G$, and the bracket $[T,G]=-D g=0$ in [the surface equations](series_proof.md) gives $g_1=2X_{tt}\cdot G$. This is nonzero somewhere by the normal acceleration argument in §3. Also $g_1=-g_* \lambda^t K$, which has zero mean. Thus the strength still varies in time along **each** outer line by the uniform smallness and flatness of $y$.

On each line take the variance in magnetic time of $|B|^2$. Its first line-label harmonic divided by $b(s)^4 s^3 a_+$ is
$$
                 \overline{g_1^2}+O(s_+)+O_+(|\epsilon|).
$$
Indeed subtracting the mean removes the constant term of $g$, and the linear variation of $X_t^2$ in $G_*$ is $g_1$. The estimates above bound the quadratic errors after this division. Thus the variance depends on the line on every outer leaf. Angular QS would require constant strength along each line or identical time distributions on all lines, as in [the waveform proof](quartic_proof.md#5-a-nonzero-harmonic-even-at-exponentially-small-scales).

Finally the determinant is $1+h>0$ and embedding holds on a short collar by $C^1$ closeness to the analytic reference. Both field projections persist and $p'>0$. A Euclidean symmetry of the field would have constant pressure derivative along its generator, hence zero by integrating its normal flux over the compact joining torus. It would preserve all the tori. A nontrivial translation or screw cannot preserve a compact torus, and the sole rotation allowed by the joining torus would make the outer leaves QA. This proves the theorem.

