# Two tori and different expansion rates

**Theorem F. CLAIM for review.** In [the brief](BRIEF.md), allowing a symmetric field, let a nonzero local affine motion preserve the field-line directions as in [lines (1)](lines.md). Suppose in some orthogonal coordinates its infinitesimal form is
$$
          K_h=c x_h+\omega_0 J x_h+a_h,\qquad K_z=d z+a_z ,
                                                                       \tag{1}
$$
where $x_h$ denotes the two horizontal coordinates and $J$ is the quarter turn. The translation is arbitrary. No condition on the signs or relative sizes of $c,d$ is imposed. Then two angular QS tori of **independent** helicities force a rotation commuting with the field, preserving both selected tori and, for nonconstant pressure, all supplied levels. In fact for $c\ne d$ the only possibility is the azimuthal vacuum in a rigid frame, with all levels preserved.

[Theorem E](lines.md) covers $c=d$, constant pressure, any nonclosed trajectory or tangency to one selected torus. Thus below assume $c\ne d$, all lines closed, pressure nonconstant, and $K$ transverse somewhere on each selected torus. We prove that these assumptions are inconsistent. The two-torus comparison enters in §5. No dependence on an equilibrium parameter or prescribed Fourier support is used.

## 1. Period, action and two quadratic moments

Use
$$
    D=B\cdot\nabla,\qquad F=|B|^2,\qquad w=B_z,\qquad Q=p+F/2,\qquad
    [K,B]=u B,\qquad \delta=d-c\ne0 .
$$
Here $u$ is a scalar with $Du=0$ by divergence. The identities extend through the connected analytic domain. Assume $DF$ is not identically zero by [lines §1](lines.md). Also $w$ is not identically zero, by the parallel-plane observation there.

On the regular part the primitive period $T$ in magnetic time is smooth and analytic, by the common primitive class and local analytic return as in [finite §1](finite.md). The action $S=\int_0^T F\,dt$ satisfies $dS=-T\,dp$ by varying closed lines using $i_B d(B^\flat)=dp$. Thus $S$ is a flux function, meaning constant on each supplied torus. So is $T$ where the pressure derivative is nonzero and then everywhere by continuity and density. Write bars for time averages along the primitive line. Define
$$
      I=T^2\bar F=TS,\qquad Y=\overline{w^2}/\bar F .
$$
These are analytic on the regular part. $I$ is a flux function and $0\le Y<1$ since a wholly vertical regular bounded line is impossible. The region $Y>0$ is dense by analyticity. For the flow $\varphi_t$ of $K$, write $\varphi_t^*B=f_t B$, so $D f_t=0$, $f_t=T/(T\circ\varphi_t)$ on the regular part for small times. The linear part of $\varphi_t$ is a horizontal rotation with factors $e^{ct},e^{dt}$ in the two blocks. Thus
$$
     K\log T=-u,\qquad K\log I=2(c+\delta Y),\qquad
                      K Y=2\delta Y(1-Y).                          \tag{2}
$$
Indeed in $T^2\overline{w^2}$ and $T^2\overline{F-w^2}$ the speed reparametrization cancels and the squared geometric factors remain. At some point of each supplied torus $K$ is tangent by [tangent §1](tangent.md). There $u=0$ and $c+\delta Y=0$. In particular $d\ne0$. Either $c=0$ or $c,d$ have opposite signs.

## 2. A variable time change is impossible

Suppose $u$ nonconstant. Set $E=e_z e_z^T$, $\lambda=e^{2\delta t}-1$ and $\eta=i_B d(w\,dz)$. Use $d$ for exterior derivative in differential-form expressions. The pullback calculation of [affine §1](affine.md), now with pressure, gives
$$
 dp+\lambda\eta=e^{-2ct}f_t^{-2}\,d(p\circ\varphi_t)
                 +(F+\lambda w^2)A_t,\qquad A_t=d\log f_t .
$$
All one-forms on the right except the scalar speed factors are invariant under $B$. Taking a Lie derivative along $B$, then using the time derivative at zero, gives
$$
  \lambda\mathcal L_B\eta=(DF+\lambda D(w^2))A_t,\qquad
                     2\delta\mathcal L_B\eta=DF\,du .
$$
On the dense open set where $DF\ne0$ put $y=D(w^2)/DF$. Thus
$$
 A_t=\frac{\lambda}{2\delta(1+\lambda y)}\,du,\qquad
     d(u\circ\varphi_t)=\frac{1+\lambda}{(1+\lambda y)^2}\,du .   \tag{3}
$$
The second formula follows by differentiating in $t$, since $\partial_t\log f_t=u\circ\varphi_t$. Closedness of $A_t$ gives $dy\wedge du=0$. Direct transformation of the two squared velocities gives
$$
       y\circ\varphi_t=\frac{(1+\lambda)y}{1+\lambda y},
               \qquad K y=2\delta y(1-y).                         \tag{4}
$$
If $y$ is constant on an open set it is zero or one by (4). Zero is impossible since $D(w^2)=0$ throughout would make $w=0$ by boundedness. For $y=1$, (3) implies $K u=-2\delta u+\text{constant}$ throughout. Otherwise $du/dy$ on a generic open set is locally a function of $y$ and invariant under $K$ by (3)–(4). Thus it is constant there and
$$
       u=\alpha+\beta y,\quad \beta\ne0,\qquad
         K u=(2\delta/\beta)(u-\alpha)(\alpha+\beta-u) .         \tag{5}
$$
The polynomial identity for $K u$ and $(u-\alpha)DF=\beta D(w^2)$ continue throughout. We now take $y=(u-\alpha)/\beta$ in this case.

Use a band where $(\log T)'\ne0$ in the level label $s$. Such a band exists since $u$ is nonconstant. By (2),
$$
         c+\delta Y=\rho(s)u,\qquad
         \rho=-\frac{(\log I)'}{2(\log T)'} .
$$
We can shrink to a band with $\rho\ne0$ and $u$ nonconstant on every torus in it. Indeed $Y$ cannot be constant on an open set by (2) and $0<Y<1$ somewhere in each band. Also $u$ vanishes somewhere on every torus and cannot vanish on an open band. Differentiating along $K$ gives
$$
     2(\rho u-c)(d-\rho u)=\rho K u-\frac{\rho'}{(\log T)'}u^2 .   \tag{6}
$$
These are polynomial identities in $u$ on each torus. If $y=1$, comparing linear terms gives $c+d=-\delta$, hence $d=0$, impossible. In (5) comparison of linear terms gives $c=\delta\alpha/\beta$. When $c\ne0$ comparison of constants gives $\rho=\delta/\beta$. Thus $Y=y$ throughout the band. In particular $D(w^2)=Y DF$ on each line there and the mean of $w^2-Y F$ is zero. Therefore $w^2=Y F$, impossible for a closed line with $Y>0$.

## 3. The possible zero horizontal expansion

Continue with nonconstant $u$, now $c=0$, so $u=\beta y$, $\delta=d$. Shift height to arrange $Kz=d z$. We give the needed plane argument explicitly.

On the band of (6), the set $Y=0$ is nonempty on each torus by (2), and there $u=0$. It is invariant under $K$ by (2), and $Ks=0$ on it by $(\log T)'\ne0$. Thus the full $K$ orbit of each such point stays on the compact torus. Indeed throughout the band the zero condition is preserved and the label has zero derivative, preventing escape. This forces $z=0$ there by dilation. Each torus in the band contains a horizontal magnetic line in this plane.

In fact there is an open planar patch of $w=0$ containing one entire such closed line. To see it, take an accumulating sequence of distinct such lines tending to an interior level of the band. By compactness, choose points tending to a point on a horizontal limit line. Intersect with a small transverse disk given by a vertical plane through the limit point. All these points of intersection lie on the horizontal segment of the disk, and the lines are distinct. The analytic function $w$ on that segment vanishes identically, as does each of its magnetic time derivatives, since they vanish on those closed lines. Thus flowing the segment sweeps out the required patch by analytic continuation in time. Nearby trajectories with initial $z\ne0$ remain strictly on one side during a full period by continuous dependence, continuity of the period and uniqueness at the invariant patch.

Write $g=Q_z=D w$. Since $Df_t=0$, Newton's equation under the affine motion gives
$$
   d(Q\circ\varphi_t)=e^{2ct}f_t^2(dQ+\lambda g\,dz),
                   \qquad K g=(d+2u)g .
$$
Take the exterior derivative of the first formula and substitute (3). The coefficient linear in $\lambda$ after division by $\lambda$ and clearing $1+\lambda y$ gives
$$
                   (g\,du+\delta y\,dg)\wedge dz=0 .              \tag{7}
$$
Along any nearby line with $Y>0$ and $z\ne0$, one has $y\ne0$ by (6) and $Kz\ne0$. Equations (7) and $K g=(d+2u)g$ therefore give $dg=g\,\xi$ with a smooth one-form along the line: the horizontal derivatives follow from (7), the vertical one from $K g$. Hence $g$ either has strict sign throughout or is identically zero. But $g=D w$ on a closed trajectory. It must vanish, then $w=0$ by boundedness, contrary to $Y>0$. Such nearby lines exist by analyticity and the plane argument. This finishes the exclusion of nonconstant $u$.

## 4. A commuting motion and its two oscillations

We now have constant $u$, hence $u=0$ by tangency on any regular torus in (2). The Newton pullback with $f_t=1$ makes $g=Q_z$ locally a function of height since $d(g\,dz)=0$. Shift height to have $K z=d z$. Then $K g=d g$ implies $g$ is a constant multiple of $z$, first on an open set and then everywhere. Boundedness and $w\not\equiv0$ force
$$
                     D^2 z=-\omega^2 z,\qquad \omega>0 .
$$
If $c=0$, use the plane argument of §3 again. On a $Y=0$ line necessarily $z=0$ now by the oscillator equation. Such a line exists on every torus by (2). Hence nearby trajectories on one side of that plane never cross it, impossible for this oscillator. Thus $cd<0$.

Set $F_h=F-w^2$, $Q_h=Q+\omega^2 z^2/2$, locally a function of horizontal position. Its gradient is the horizontal acceleration. By $K(\nabla Q)=M\nabla Q$ for the commuting affine motion, $K Q_h=2c(Q_h-Q_0)$ for a constant $Q_0$. Along each line the quantity $Q_h-F_h/2$ is constant. Averaging $D(K_h\cdot B_h)=c F_h+K Q_h$ gives $Q_h-F_h/2=Q_0-\bar F_h$. Thus, writing
$$
             A=\bar F_h,\qquad C=\overline{w^2},\qquad m=A+C ,
$$
we have on the regular part
$$
 p=Q_0-m,\quad KA=2cA,\quad KC=2dC,\quad
      K^2 m=4c^2 A+4d^2 C>0 .                                     \tag{8}
$$
These are averages of periodic motion and $C=(w^2+\omega^2 z^2)/2$. The expressions $m=Q_0-p,\ A=m-C$ extend analytically to the axis, where the same physical averages give (8).

The supplied label derivative of $m$ cannot vanish at a regular level. Otherwise $K^2m$ would vanish at a point of tangency on that torus, since $m$ is a function of the level. It increases outwards since $dm=0$ along the axis and $K^2m>0$. Hence each selected torus has nonzero pressure gradient. Both are transverse in the angular sense by [bde114cd](../../knowledge/graph/bde114cd.md).

At a tangency point of $K$ with such a torus the whole magnetic trajectory has that tangency by commutation. On it $K$ is a constant combination of $B$ and the transverse angular generator, which commute in the common phase and time coordinates. Thus for some constant $l$ on that trajectory,
$$
                   l\, D F=K F=2c F+2\delta w^2 .                  \tag{9}
$$
Here $C>0$ by (8) and $K m=0$ there. Since $w$ has zeros and $F>0$, $l\ne0$. The right forcing $w^2$ is a constant plus one harmonic of frequency $2\omega$. The only periodic solution of (9) is also of that form since $c\ne0$. The same time waveform, up to shift, holds on every line of that selected torus by angular QS. In particular
$$
                         (D^3+4\omega^2 D)F_h=0                   \tag{10}
$$
there. This identity continues throughout the solid. Indeed $K$ is transverse somewhere by $K^2 m>0$, and its flow commutes with $B$ and multiplies $F_h$ by a constant factor on each time map. Its images therefore give an open set for analytic continuation.

## 5. Using both sides at both levels

At points with $A,C>0$, in magnetic time $\tau$ from the point, write
$$
        F_h=A\big(1+\Re(H e^{2i\omega\tau})\big),\qquad
        w^2=C\big(1+\Re(Z e^{2i\omega\tau})\big),
               \qquad |H|\le1,\quad |Z|=1 .
$$
The two complex amplitudes $H,Z$ are fixed along the affine flow by commutation and the constant scaling of each squared speed. For $r=A/m$, the relative squared amplitude of $F$ at frequency $2\omega$ is
$$
          |1+r(H/Z-1)|^2 .                                        \tag{11}
$$
This takes a fixed value at each selected level by angular QS. Along a $K$ trajectory, $A,C$ are multiplied by $e^{2ct},e^{2dt}$, respectively. If the starting point is inside the inner selected solid with both positive, that trajectory reaches **both** levels in each time direction, because $m$ grows unboundedly in either limit if followed indefinitely and the outer subsolid is compact. The two hits at each level have distinct $r$, by strict convexity of $m$ along $K$ and monotonicity of $r$. Such starting points form a nonempty open set near the axis, since $K m=0$ there and $cd<0$.

The quadratic in (11) has nonzero leading coefficient, since $H=Z$ would make $F$ vanish at some magnetic time. Equal values at the two hits mean their two $r$ values have a fixed sum determined only by $H/Z$, the same for the inner and outer pair. But each pair also lies on one level of
$$
                        r^{|d|}(1-r)^{|c|},                       \tag{12}
$$
since $A^{|d|}C^{|c|}$ is constant along $K$. Two distinct such pairs with the same midpoint require $|c|=|d|$. Indeed let $s_0$ be the common midpoint. For either positive half-width $x$ equality is equivalent to
$$
    |d|\,\operatorname{arctanh}(x/s_0)
       =|c|\,\operatorname{arctanh}(x/(1-s_0)).
$$
The ratio of the two functions is strictly monotone in $x$ unless $s_0=1/2$. This follows by comparing their derivatives, whose ratio is a strictly monotone fractional linear function of $x^2$ in that case, and integrating from zero. At $s_0=1/2$ the equation gives equal weights. Thus the sum of the two roots is one. In (11) this is exactly $|H|=1$.

## 6. Horizontal turns

It follows that in an open family of magnetic lines $F_h$ has a zero in time on each. At those horizontal stops,
$$
     Q_h=Q_0-A,\qquad
          |\nabla Q_h|^2=2\omega^2 A .                              \tag{13}
$$
The second equality follows by taking two time derivatives of $F_h$ at zero horizontal velocity. The stops project onto an open horizontal patch. Indeed choose a local section through a stop by $D F_h=0$, with $D^2 F_h>0$, in the open set swept out by the lines. The field there is vertical, nonzero and transverse to this section. All nearby points on this section are stops by the preceding amplitude conclusion.

Therefore $|\nabla Q_h|^2=2\omega^2(Q_0-Q_h)$ holds on an open set, since $Q_h$ is independent of height locally, and then globally by analyticity. The normalized horizontal gradient has straight integral lines wherever nonzero, by differentiating this identity. Newton's equation from rest in the horizontal plane stays on such a straight line by uniqueness, and its horizontal acceleration is affine in displacement along that line with slope $-\omega^2$. Thus the horizontal trajectory is a constant plus a sinusoid of frequency $\omega$, locally after the stop and then along the full trajectory by analyticity in time. Height has the same frequency. All trajectories in a nonempty open set are planar ellipses with a single frequency. [Theorem C](finite.md) excludes a transverse angular torus there in the filled setting. This is the contradiction.
