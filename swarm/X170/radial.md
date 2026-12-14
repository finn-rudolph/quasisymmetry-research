# The first radial derivative closes the finite generator test

**CLAIM, internal proof.** This is a one-torus result on the **transverse** branch of the [brief](BRIEF.md), including *all rational orders, all helicities and all pressures*. It supplements the one-torus results of [orbits.md](orbits.md) and [rational.md](rational.md). There is a first-derivative hypothesis. No interval of finite spectra is assumed. In the other direction the bandwidth can be infinite.

Use a smooth joint Boozer collar in any fixed marking, $X$ the Cartesian embedding, $s$ any regular flux label and $K$ the primitive angular QS generator on the selected torus. Extend the **constant angular direction** of $K$ across the collar in these coordinates. The bandwidth below refers to $K$, with any finite value $n$ allowed. A harmonic is **static** if it is invariant under the straight magnetic direction *on the selected torus*. This refers to the harmonic including its character factor, not just its coefficient in arbitrary product coordinates.

**Theorem 1.** Suppose on the selected torus

* $X$ has finite actual generator bandwidth $n$, and $X_s$ at fixed angles has bandwidth at most $n$.
* If the top harmonic of $X$ is static, the harmonic of $X_s$ at that same index is static as well.

If the shear is nonzero, then the generator is a physical rotation and the trace is QA. Thus **transverse QH forces zero shear in this class**. In the nonrotational analytic filling even QA with shear requires rational transform, active pressure and the index $k(k+1)$, integer $k\ge2$, of [indicial.md](indicial.md).

The second hypothesis is automatic if both have finite double Fourier spectra with the support of $X_s$ contained in that of $X$. More generally it suffices to keep just the static top index free of new frequencies. This is unchanged by translations of the angle origins depending on the label, since these add constant angular derivatives of $X$ to $X_s$ on the leaf. The static-top hypothesis can be dispensed with under a simple-root test in §5. The theorem makes no restriction on the spectrum of any second radial derivative.

## 1. Normalizations and a radial identity

At irrational transform [orbits.md](orbits.md) already gives the rotation without $X_s$. Take a rational transform. Use the QS phase $x$ and complementary generator angle $\widetilde u$ in a primitive integral basis with $K=\partial_{\widetilde u}$ up to orientation. Reversing signs and locally normalizing the flux coordinate, take
$$
 B=\mathcal H^{-1}D,\quad
 D=\partial_x+q(s)\partial_{\widetilde u},\qquad
 dV_{\rm phys}=\mathcal H\,ds\,dx\,d\widetilde u,\qquad
 B^\flat=K_s^{\rm cov}\,ds+g(s)dx+I(s)d\widetilde u .
$$
Here $K_s^{\rm cov}$ denotes the radial covector entry, not a derivative of the generator. The normalization is possible by transversality, just as in [return.md](return.md) with the roles of the two angles chosen here. Set
$$
 C=g+q I,\quad a=I/C,\quad E=\partial_{\widetilde u}-a D,\qquad
 U=DX,\quad W=X_{\widetilde u},\quad V=EX=W-a U,\quad H=U^2.
$$
Then $H=C\mathcal H>0$, $U\cdot V=0$, $\det(X_s,U,V)=H/C$. On the selected surface $H$ is a function of $x$ alone. Work there using the **fixed** linear change $t=x,\ u=\widetilde u-q(0)x$. Thus $D=\partial_t$, $E=\partial_u-a\partial_t$ there, and $W=X_u$. This uses the transverse Boozer phase as $t$, a regular change of the time parameter of rational.md. All functions on the torus are periodic in $t$ with a common period $T$ on the cover. We use the same coordinates also for the restrictions of radial coefficients. In particular the leading Fourier coefficient of a static harmonic is constant in $t$.

Decompose
$$
 X_s=\tau V+f U+Y,\qquad Y=\frac{U\times V}{C V^2},\qquad
 f=K_s^{\rm cov}/C .
$$
The radial force equation $D K_s^{\rm cov}=g'+q I'+p'\mathcal H$ implies on this leaf
$$
                        f=f_0(t)+f_1(u).                          \tag{1}
$$
In fact $f=U\cdot X_s/H$ has finite generator spectrum, so $f_1$ is a trigonometric polynomial, with mean taken zero. Let $l\ge0$ be its degree, zero for $f_1=0$.

Write $D_s'=\alpha D+\beta E,\ E_s'=\delta D+\epsilon E$ for the radial derivatives of the two **operators before** restriction, so $\beta=q'(0)\ne0$ under shear. Differentiating $U\cdot V=0$ gives the exact identity
$$
            \boxed{\displaystyle
       \beta+D\tau=\frac{2\det(U,V,DV)}{C(V^2)^2}
                           -\frac{(\delta+E f)H}{V^2}.}          \tag{2}
$$
Indeed the terms with undifferentiated $\tau,f$ cancel using $D V=E U$ and derivatives of $U\cdot V=0$; the terms with $Y$ are $-2Y\cdot DV$. This formula applies even if $p'=0$ only on the chosen leaf.

For degree comparisons use $\zeta=e^{iu}$ and order of growth at infinity. All components of $U,W$ are Laurent polynomials whose coefficients are analytic in $t$ by the analytic field and the reparametrization. The coefficients of $X_s$ need only be smooth. Expansions using its coefficients below have nonzero leading denominators at every real $t$, as verified in the cases where they are used. Thus differentiating their Laurent series in $t$ or integrating over $T$ causes no pole-switching problem.

## 2. The possibilities from the tangential equations

Let $m$ be the generator degree of $U$, and $h=n-m$. The argument in [rational.md, §1](rational.md) gives $m>0$; all cases $h=0$ already give rotation or the translated planar alternative of §4 below. In fact in that alternative $h>0$, as seen there. When $h>0$, the degree $n$ coefficient of $X$ is static. Take generic fixed Cartesian axes and write
$$
 p=U^+,\quad z=U_3,\quad P=W^+,\quad
 \sigma=z/p,\qquad R=P/p,\qquad \Delta=W_3-R z ,
$$
where $+$ is the first component plus $i$ times the second. Here $p$ in these angular computations denotes a component, not the pressure. Write $p_m(t)$ and $P_n$ for the leading coefficients; $P_n$ is a nonzero complex constant. The function $p_m$ is the derivative in $t$ of the corresponding component of $X_m$ and has zero mean over $T$. It is not identically zero, so $p_m'$ is not identically zero either.

Here is the part of the degree argument we need. With $c=m+\deg \sigma_t$ (allow $-\infty$), if $c\le0$ the Gram kernel is invariant and [rational.md, §§2–5](rational.md) give rotation or the translated planar alternative. If $c>0$ and $h>0$ we have
$$
      \deg \Delta\le h-c,\qquad
      \deg\sigma_u=-j,\quad j=m-h-c>0,\qquad
      (\sigma_u)_{-j}=s_*\ne0\text{ constant}.                   \tag{3}
$$
Indeed use (3) there for the unit $U/\sqrt H$ with speed $\sqrt H$, for which $\sigma,\Delta$ are unchanged. The last identity there forces $\deg(p\sigma_u)=h+c$, and the coefficient at $-j$ has zero $t$ derivative since $-j>c-m$. We first analyze this case.

## 3. The case of a varying Gram kernel

From the bilinear dot identities,
$$
 W^2=\Delta^2+2a H R-H R^2,\qquad
 (U_\xi)^2=p^2\sigma_\xi^2+H_\xi\,p_\xi/p-H(p_\xi/p)^2
                   \quad (\xi=t,u).
$$
They follow by substituting $U^-=(H-z^2)/p$. Therefore
$$
       \deg V^2=2h,\qquad (V^2)_{2h}=-H P_n^2/p_m^2 .                \tag{4}
$$
This also proves $p_m$ has **no real zero**, since $V^2$ is a Laurent polynomial with smooth coefficients and $H>0$. Here and below the expressions first computed for generic $t$ then extend on the whole real axis.

Now $DV=U_u-a U_t$ and $(DV)^2$ has degree $2h+2c$, with leading coefficient $p_m^2 s_*^2$. For the mixed product use the polarization of the second dot identity; $p_t/p,p_u/p$ have degree at most zero. Also $U\cdot DV=-a H'/2$ and $V\cdot DV=(V^2)_t/2$. The Gram determinant gives
$$
 \det(U,V,DV)^2=H V^2(DV)^2-V^2(U\cdot DV)^2-H(V\cdot DV)^2 .
$$
The first term strictly dominates since $c>0$. Thus $\det(U,V,DV)$ has degree $2h+c$ and leading coefficient a nonzero constant times $H$ (its square there is $-H^2 P_n^2 s_*^2$). Consequently the first term on the right of (2) has degree $c-2h$ with leading coefficient
$$
                           c_0\,p_m^4/H,\qquad c_0\ne0              \tag{5}
$$
for a complex constant $c_0$. The second term has degree at most $l-2h$.

On the other hand the plus component gives
$$
                 \tau=\frac{X_s^+-Y^+-f p}{V^+}.                 \tag{6}
$$
The numerator of $Y^+$ is proportional to $p\Delta$, so $\deg Y^+\le m+h-c-2h<n$. The denominator in (6) has degree $n$ with fixed nonzero leading coefficient $P_n$.

If $l>h$, (6) shows that $D\tau$ has degree $l-h$ with leading coefficient $-f_l p_m'/P_n$, where $f_l\ne0$ is the constant coefficient at $\zeta^l$ in (1). Equation (2) therefore requires $c-2h=l-h$, and by (5)
$$
                          p_m'=\mathrm{const}\cdot p_m^4/H
$$
with nonzero constant. This is impossible by integrating $(p_m^{-3})'$ over $T$.

If $l\le h$, the left side of (2) has degree exactly zero, since its constant Laurent coefficient has mean $\beta\ne0$ in $t$. Thus $c=2h$. With $f_h=0$ when $l<h$, (5)–(6) and the static top derivative give
$$
                        \beta-\frac{f_h}{P_n}p_m'
                                      =c_0 p_m^4/H .              \tag{7}
$$
If $f_h=0$, this forces constant argument of the nowhere zero $p_m$, contradicting its zero mean. Otherwise set $Z=f_h p_m/(\beta P_n)$. This is a nowhere zero periodic complex function with zero mean, satisfying
$$
                     Z'=1-c_1 Z^4/H,\qquad c_1\ne0 .
$$
At any ray $\arg Z=\theta$ with $c_1 e^{3i\theta}$ real and $\sin\theta\ne0$, the angular derivative is $-\sin\theta/|Z|$. All crossings of such a ray are therefore transverse with the same sign. There is such a ray in each open half-plane above and below the real axis, with opposite signs. The winding number would have to be both nonnegative and nonpositive, so it is zero and **no** such ray is met. The gaps between these rays have angular length at most $2\pi/3$ (at most the two real rays of a regular hexagon were removed). This confines $Z$ to an open half-plane through zero, again contradicting the mean. This proves the exclusion for $c>0,h>0$.

## 4. Congruent planar magnetic lines

There remains the nonrotational possibility (2) in [rational.md](rational.md). In the present time parametrization this is
$$
  X=Z(u)+R(u)r(t),\qquad R(u)=\operatorname{Rot}_a(k u)R_0,\qquad
                   Z'=v(u)R(u)e_3 ,
$$
with a nonconstant trigonometric $v$ of degree $h_0>0$, planar $r$ in the first two body axes, $k\ne0$ and the axis $a$ oblique to the body plane and its normal. The letter $a$ for this axis is unrelated to the scalar $a$ in (1)–(6). The time change from rational.md depends on $t$ alone. We have $m=|k|$, $n=|k|+h_0$ since $R e_3$ has nonzero harmonics at $\pm |k|$, and the magnetic tangents span the moving plane. Thus $h=h_0>0$.

In the body frame, $U$ has no $u$ dependence and $V$ is $v e_3$ plus a vector depending only on $t$. The same is true of $DV$ without the $v$ term. Hence $\deg V^2=2h$ with constant leading coefficient, $\deg\det(U,V,DV)\le h$, and in the physical frame $\deg Y^+\le m-h<n$. Formula (6) applies as before. If $l>h$, the derivative $D\tau$ has degree $l-h>0$ by the nonconstant $p_m$, whereas the right side of (2) has degree at most $\max(-3h,l-2h)$, impossible. If $l\le h$, the right side is of negative degree, also impossible by the nonzero mean of the constant Laurent coefficient on the left. This case did not use staticity of the top radial harmonic, only its degree bound.

Combining the cases proves Theorem 1. Once the angular action is physical rotation the QA and exceptional-index restrictions follow as in [orbits.md, §4](orbits.md). $\square$

## 5. A weaker radial hypothesis for finite double spectra

Keep the bandwidth bound on $X_s$ in generator time, and allow its top mode to vary. Suppose both $X$ and $X_s$ are finite in **both** angles on the selected torus. In a nonrotational transverse trace with shear, every complex root of the Laurent polynomial $H(t)=|DX|^2$ in $\mathbb C^*$ must have multiplicity at least two. In particular the conclusion of Theorem 1 still holds if this polynomial has just **one simple zero**. Here the conclusion concerns the case in which the generator is not a physical rotation.

Indeed in the only remaining case of §3, (4) and the modified (7) show that
$$
       H/p_m^2,\qquad p_m^4/H
$$
are Laurent polynomials in the magnetic-angle character on the closed line (use its full period $T$). The added term on the left of (7) is the derivative of the top $X_s^+$ coefficient divided by $P_n$, Laurent by hypothesis. At each nonzero root of $H$ this requires $2\operatorname{ord} p_m\le\operatorname{ord}H\le4\operatorname{ord}p_m$. A finite unramified power of the angular character does not change multiplicity. This proves the claim.

Even without finite double spectra a necessary condition in that remaining case is $n=j+4h$ with $j>0$, by (3), and both $j,n$ are multiples of the order of the twist. Thus the possible top harmonic shift is quite restricted. The proof uses actual radial balance through its covector and angular equations. It does not preclude infinite generator spectra, a new higher angular mode in $X_s$, or the specified degeneracies with varying top coefficient.
