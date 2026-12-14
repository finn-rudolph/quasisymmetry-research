# Magnetic shear from one rational torus

**CLAIM, internal proof.** Here are shape tests for both branches, in a smooth scalar-pressure equilibrium. In the transverse case there is a linear combination of four line averages which must be constant (equation (8)). They require at most the embedded trace, its phase spacing and two scalar parameters, pressure derivative and shear. The resonant case has a separate formula (5). This is a reduction of the transport conditions, not a claim that a finite surface test excludes every trace. Compare [X144, shear §1](../X144/shear.md) and [X144, radial-shear §3](../X144/radial-shear.md).

## 1. Adapted coordinates and geometry

Work about a regular torus of rational transform $m/n$ in lowest terms. Use angles $(x,t)$ of an integral change of the Boozer basis with $x=n\theta_B-m\phi_B$ the line label and $t$ a period-$2\pi$ angle increasing along each orbit on this torus. Use the regular local flux parameter $s$, shifted to zero, so that
$$
 dV=H\,ds\,dx\,dt,\qquad
 B=H^{-1}(\partial_t+\omega(s)\partial_x),\qquad
 B^\flat=K\,ds+I(s)\,dx+g(s)\,dt,\qquad H=(g+\omega I)/F,
$$
where $F=|B|^2$, $H>0$, $g(0)>0$ and $\omega(0)=0$. This follows by using the closed coframe at each regular level. For example in the usual positive toroidal orientation $t=a\theta_B+b\phi_B$, $nb+ma=1$, $ds=(a\iota+b)d\psi$ in normalized toroidal flux, $\omega=(n\iota-m)/(a\iota+b)$. Thus $\omega'(0)=n^3\iota_\psi$ and nonvanishing is independent of regular relabeling. Write an overbar for the mean in $t$ at fixed $x$, and $\langle\cdot\rangle$ for the additional average in $x$. In formulas solely on the selected torus omit zero subscripts and put $P=p'(0)$, $m_* = \omega'(0)/g(0)$.

Let $N=\nabla s/|\nabla s|$ point to increasing label, $T=B/\sqrt F$, $e=T\times N$, $\ell=1/|\nabla s|$. Use
$$
 a=\langle\nabla_T T,N\rangle_{\rm Eucl},\qquad
 d=\langle\nabla_T e,N\rangle_{\rm Eucl},\qquad
 \lambda=J\cdot B/F .
$$
Here $a$ is normal curvature and $d$ is the mixed second fundamental form in this frame. The first of these symbols reuses the integer of the example only after the angle choice. In the embedding $X$ on the selected leaf, $X_t=H B$, $X_x=(I T+e/\ell)/\sqrt F$. Thus $\ell=H/|X_x\times X_t|$ is available from the angular embedding. If only the unparametrized surface and tangent field are given, this need not fix the spacing.

The first return identity, without QS, is
$$
 \boxed{m_*=\overline{\ell^2(\lambda+2d)}.}                       \tag{1}
$$
To verify it, write $X_s=\ell N+V^x X_x+V^t X_t$. The $x$ component of $[\ell N,B]$ on the torus is $(\omega'+V^x_t)/H$, since $\ell N=\partial_s-V^x\partial_x-V^t\partial_t$ and $B^x=0$ there. The bracket is tangent. In the positively oriented frame $(N,e,T)$,
$\langle\nabla_N B,e\rangle=\sqrt F(\lambda+d)$ by the curl, and
$\langle\nabla_B N,e\rangle=-\sqrt F d$. Hence its $x$ component is $F\ell^2(\lambda+2d)$. Thus
$$
 V^x_t=g\ell^2(\lambda+2d)-\omega',\qquad K=I V^x+g V^t              \tag{2}
$$
on the selected torus, proving (1). The normal derivative of the direction has been eliminated, with the current retained.

## 2. Resonant trace

On every nearby torus define $L=H J^t=I'-K_x$. Force balance gives
$$
 K_t+\omega K_x=g'+\omega I'+p'H,\quad
 J=L B+p'\partial_x,\quad
 (\partial_t+\omega\partial_x)L=-p'H_x .
$$
In particular
$$
 -\omega(\bar L-I')=p'(\bar H-\langle H\rangle).                \tag{3}
$$
If the trace is resonant, $F=F(x)$ nonconstant and $H=g/F$ there. Then $P=0$ by (3), $\lambda=L$ is linewise constant and for nonzero shear
$$
 \boxed{\lambda(x)=I'(0)-\frac{p''(0)}{\omega'(0)}
           \left(\frac{g}{F(x)}-\left\langle\frac{g}{F}\right\rangle\right).} \tag{4}
$$
This is obtained by differentiating (3) once. Thus $p''(0)=0$ forces constant multiplier on the leaf even if $p$ is not constant in a neighbourhood. Conversely constant multiplier implies $p''(0)=0$ when there is shear.

In particular introduce any smooth period-$2\pi$ line label $y$ with the same orientation as $x$, put $C=|X_y-(T\cdot X_y)T|$, and retain $t$ as the angle of the magnetic action. Translating $t$ by a line-dependent origin does not change these averages. Equations (1) and (4) give
$$
 m_*=(dx/dy)^2\,\mathcal S(y),\qquad
 \mathcal S(y)=\frac1{F(y)}
     \overline{\frac{\lambda(y)+2d}{C^2}} .                          \tag{5}
$$
Therefore nonzero shear is possible only if $\mathcal S$ has one strict sign. Then the spacing and magnitude are fixed by the trace and multiplier,
$$
 |m_*|^{1/2}=\frac{2\pi}{\int_0^{2\pi}|\mathcal S|^{-1/2}dy},\qquad
 x'(y)=\sqrt{|m_*|/|\mathcal S(y)|}.
$$
In vacuum or when $J|_S=0$ this is a test of the embedded closed-line family alone.

**Mirror consequence.** Suppose a Euclidean reflection preserves the one torus as a set and reverses its primitive line class. The [intrinsic uniqueness theorem](intrinsic.md) gives reversal of the tangent field. The reflection induces an orientation-preserving involution of the label circle (the outward normal to the enclosed solid is preserved as a field). Since there is a fixed point on the torus, the induced circle action is identity. On each line it reverses $t$ up to a shift. The vector $e=T\times N$ transforms without a sign, so $d$ changes sign and $C$ is unchanged. Thus $\mathcal S=\lambda\,\overline{C^{-2}}/F$. Nonzero shear now requires the line multiplier to have **one strict sign on the entire torus**, without symmetry of nearby surfaces. In particular one zero of the current there forces zero shear. For a mirror fixing the meridian class, its disk carries zero net current as in intrinsic.md. This distinguishes the required sign on the trace from the possible current reversal inside.

## 3. Transverse trace

Write $F=F(hx+j t)$ with $j\ne0$, and define
$$
 f=1/F,\qquad c=g h/j-I,\qquad
 W=\overline{\ell^2},\qquad E_w(v)=\overline{\ell^2 v}/W.
$$
The constant $c$ is unchanged by the choice $t\mapsto t+k x$ and can be zero. Define weighted variance and covariance using $E_w$. Then
$$
 \lambda=L+P I H/g=L_*(x)-P c f                                \tag{6}
$$
for a line function $L_*$, since $L_t=-P(h/j)H_t$. The mean $\bar H$ and all means of powers of $H$ are constant. Differentiating (3) at zero gives
$\omega'\bar L+P\overline{H_s}=\mathrm{const}$, also when $\omega'=0$.

Eliminate the last radial derivative. The normal momentum equation and tangential derivative along $V$ give
$$
 F_s=2 F\ell a-2P+V^x F_x+V^t F_t,\qquad
 H_s=\frac{g'+\omega'I}{g}H-2H\ell a+\frac{2P}g H^2+
                 (K/g+(c/g)V^x)H_t .
$$
Since $K_t=g'+P H$ on this leaf, averaging the $K$ contribution gives a constant. Use (2) to integrate the $V^x$ term by parts. Substitution into the differentiated (3), using $\bar L$ equal to $L_*$ up to a constant and $\omega'=g m_*$, yields
$$
 m_* L_*-P\big[2\overline{f\ell a}
          + c\overline{f\ell^2(\lambda+2d)}\big]=\mathrm{const}.
$$
By (1) and (6) this is just
$$
 \boxed{\overline{\ell^2\lambda(\lambda+2d)-2P f\ell a}
                           =\mathrm{const}.}                    \tag{7}
$$
Finally solve (1) for $L_*=m_*/W-2E_w(d)+P c E_w(f)$. Expanding (7) gives a trace criterion with **no current data**,
$$
 \boxed{\frac{m_*^2}{W}-2m_* E_w(d)+P^2 c^2 W\operatorname{Var}_w(f)
      -2P\left[c W\operatorname{Cov}_w(f,d)+\overline{f\ell a}\right]
                           =\mathrm{const}.}                    \tag{8}
$$
Thus for example independence modulo constants of the four coefficient functions of $m_*^2,m_*,P^2,P$ excludes every nonzero shear for that trace, even before specifying $p'$. For $P=0$ and $m_*\ne0$, $m_*/W-2E_w(d)$ must be constant and is then $\lambda$. This reproduces constancy of the multiplier in this branch directly. With vacuum both (1) and (6) apply with $\lambda=0$ and (7) is automatic.

When $c\ne0$, the embedded transverse trace fixes even the line spacing via
$d(hx+jt)-(j/g)B^\flat=(j/g)c\,dx$ on the torus. The phase differential is recoverable from the given profile along $B/F$ by translating a common periodic waveform, whose shift is locally unique up to discrete periods. If $c=0$ one must retain the actual angular spacing. Neither (5) nor (8) is a sufficiency statement for a filled equilibrium. They use no analytic growth assumption. In particular the sheared jets from X144 meet the relevant local conditions.
