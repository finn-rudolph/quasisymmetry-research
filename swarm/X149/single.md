# No filled QP surface for a single reversible harmonic

**CLAIM, written proof, internal checks only.** This concerns the field
on the entire inner solid. No smallness, thinness, convexity or sign
condition on the harmonic coefficient is used.

Let $\Omega$ be a smooth compact solid torus in $R>0$. Let $B$ be
smooth, nonvanishing, tangent to $S=\partial\Omega$, and have vacuum
potential
$$
   \chi=\phi+\frac{1}{n}U(R,z)\sin(n\phi),\qquad n\in\mathbb Z_{>0}.
$$
Rigid motions, a constant phase, an additive constant in $\chi$ and a
constant rescaling of $B$ are harmless. Assume $U$ is smooth on a
neighborhood of the projection of the solid and
$$
   U_{RR}+R^{-1}U_R+U_{zz}-n^2R^{-2}U=0
$$
there (the equation also follows on the projected interior by
harmonicity). Then $F=|B|^2$ **cannot** equal $f(\chi)$ on $S$ for any
smooth periodic $f$. In particular this excludes the scaled family in
[the brief notes](BRIEF_NOTES.md) for every amplitude and every finite
$n$, including all the regimes that have closed contours of equal period.

## 1. Comparison of sections

Use magnetic time, so $\dot\chi=F>0$. Every trajectory is complete in
the compact solid, and a lift of $\phi$ tends to $+\infty$ forward and
$-\infty$ backward since $\chi-\phi$ is bounded. At the planes
$\phi_j=j\pi/n$ (meridional half-planes), $B$ is purely azimuthal, so
every intersection is transverse, on $S$ as well. Write $u=(-1)^j U$
and $t=n(\phi-\phi_j)$ locally, so
$$
   \dot u=\frac{\sin t}{n}|\nabla_{R,z}u|^2,\qquad
   \dot\phi=R^{-2}(1+u\cos t).
$$
A negative crossing of plane $j$ would start with $u<-1$. While
$-\pi<t<0$ the function $u$ could only decrease. The next crossing
would have to be either back through $t=0$ with $u>-1$, or through
$t=-\pi$ with $u>1$, both impossible. This proves positivity at
every crossing. Between consecutive crossings $u$ is nondecreasing
and $-1<u_{\rm start}\le u_{\rm end}<1$. In particular $|U|<1$
and $\dot\phi>0$ in the whole solid.

Suppose the QP trace holds. On section $S_j=S\cap\{\phi=\phi_j\}$
the quantity
$$
 b_j=\sqrt{f(\phi_j)}=\frac{1+u}{R}
$$
is a positive constant. Take $l$ to be the minimum of $b_jR$ over
these $2n$ compact sections. Along any boundary trajectory going from
$j$ to $j+1$,
$$
  b_j R_{\rm start}+ b_{j+1} R_{\rm end}
    =2+u_{\rm start}-u_{\rm end}\le2 .
$$
Thus $0<l\le 1$ and $l\le b_j R\le 2-l$ on every section. Equality
$l=1$ is impossible because a closed embedded meridional curve cannot
have constant $R$. Put $e=1-l\in(0,1)$.

## 2. Two boundary conditions on a planar domain

Use a section attaining $l$. Write $b=b_j$, $h=bR$, $y=bz$, and let
$D$ be the section of the filled solid in these dimensionless
coordinates. It is a bounded smooth planar domain. Its closure lies in
$l\le h\le1+e$, since $h$ is linear. All planar derivatives below are in
$(h,y)$. Set
$$
   \eta=n^{-2},\quad p=1-\eta,\quad g=u-h+1,\qquad
   L=\Delta+h^{-1}\partial_h-n^2h^{-2}.
$$
Then
$$
   g|_{\partial D}=0,\qquad Lg=n^2(ph-1)/h^2.                 \tag{1}
$$
The maximum principle for $Lu=0$ and $u|_{\partial D}=h-1$ gives
$-e\le u\le e$. Also $g<1$ since $L(g-1)=n^2p/h\ge0$ and the
boundary value is $-1$. If $g<0$ at a point, we have both
$$
   -g\le h-l,\qquad -g\le e.                                \tag{2}
$$
The first bound uses $u\ge-e$, the second $L(g+e)\le0$ by
$h\le1+e$.

Let $\nu$ be the outward planar unit normal, $d=\partial_\nu g$.
The common second derivative of the waveform gives a constant $K$
such that
$$
    K h^2 = 2\eta d^2+3\eta d\nu_h - p+ 1/h
        \quad\text{on }\partial D.                          \tag{3}
$$
Indeed along a boundary field line let $q=(h,y)$, and use $t$ as
time with origin at this section. Then
$$
 q'=\frac{\eta h^2\nabla u\sin t}{1+u\cos t},\qquad
 A=\frac{F}{b^2}=\frac{(1+u\cos t)^2}{h^2}
                    +\eta|\nabla u|^2\sin^2t .
$$
At the crossing $q'=0$, $q''=\eta h\nabla u$,
$\nabla_q A=2(\nabla u-e_h)/h$ for the horizontal unit vector $e_h$,
and $\tau=n(\chi-\phi_j)=t+u\sin t$ has $\tau'=h$.
Thus $A'=0$ and
$$
 \tfrac12 A''=-u/h+\eta(2|\nabla u|^2-u_h).
$$
Since $A=f(\phi_j+\tau/n)/b^2$, the left side is $K h^2$ with
$K=f''(\phi_j)/(2n^2 b^2)$. Substitution of
$\nabla u=e_h+d\nu$ proves (3).

## 3. Translation identity

Multiply (3) by $h\nu_h$ and integrate over $\partial D$. The
divergence of $h(g_h\nabla g-\tfrac12|\nabla g|^2 e_h)$ is
$$
 n^2 g_h(p-1/h+g/h)-\tfrac12|\nabla g|^2 .
$$
The normal flux is $h d^2\nu_h/2$. Integrating by parts with zero
trace of $g$ gives
$$
 \eta\int_{\partial D} h d^2\nu_h
   =\int_D \left(\frac{g^2-2g}{h^2}-\eta|\nabla g|^2\right).
$$
Consequently
$$
 0=\int_D\left(\frac{2g^2-4g}{h^2}-2\eta|\nabla g|^2
                   -p-3Kh^2\right)
      +3\eta\int_{\partial D} h d\nu_h^2.                  \tag{4}
$$
For the last term we will use
$$
 \eta\int_{\partial D} h d\nu_h^2
      \le \eta\int_{\partial D} h d_+
      \le \int_D(p-1/h)_+.                                \tag{5}
$$
To see the second inequality solve (1) with the right hand side
replaced by its positive part and zero boundary data, calling the
solution $v$. Then $v\le0$, $g-v\ge0$ by comparison, hence
$0\le\partial_\nu v$ and $d\le\partial_\nu v$. Integrating
$\eta\,\mathrm{div}(h\nabla v)=(p-1/h)_++v/h$ gives (5).

## 4. Strict sign

If $p(1+e)\le1$, (1) implies $g\ge0$, $d\le0$. At a leftmost
point $h=l,\ \nu_h=-1$, (3) gives $K>0$. Now $0\le g<1$ and
every contribution in (4) is nonpositive with one strictly negative.

Otherwise $n\ge2$, $p\ge3/4$ and $\eta<e/(1+e)$. Evaluate (3) at
a leftmost point and use $2d^2-3d\ge-9/8$ to get
$$
 K\ge\frac{e}{l^3}-\frac{\eta}{8l^2}
        \ge\frac{7e}{8l^3}.
$$
By (5) the right hand side of (4) is bounded above by the integral of
$$
 H=\frac{2g^2-4g}{h^2}
       -p+3(p-1/h)_+-\frac{21e h^2}{8l^3}.
$$
We show $H<0$ pointwise. The numerator $2g^2-4g$ is nonpositive for
$g\ge0$ here.

* For $h\ge1$, (2) gives the upper bound $2e^2+4e$ for the first
  term. Also
  $-p+3(p-1/h)_+\le\max(-3/4,2-3/(1+e))\le-3/4+2e$.
  The latter inequality follows from $(11/4-2e)(1+e)<3$.
  Use $l^{-3}\ge1+3e$ to obtain
  $8H\le-6+27e-47e^2<0$.
* For $h\le1$, let $a=1-l/h$, so $0\le a\le e$ and
  $h-l=ha$. Using (2) and $p\ge3/4$ gives
  $$
  hH\le 2ha^2+4a-3h/4-\frac{21(1-h+ha)}{8(1-a)^3}.
  $$
  For fixed $a$ the right side is increasing in $h$ (slope
  $2a^2-3/4+21/[8(1-a)^2]>0$). At $h=1$ use
  $(1-a)^{-3}\ge1+3a$ to bound it by
  $(-6+11a-47a^2)/8<0$.

This contradicts (4) and completes the exclusion. Only the values and
second potential derivatives at the reflection planes were needed,
together with vacuum filling and the comparison between adjacent
sections. The proof does not apply unchanged to sums of harmonics.
