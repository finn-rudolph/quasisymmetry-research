# Binormal kernel at constant energy

**CLAIM, internal exact identities.** Use the smooth assumptions of
[the brief](BRIEF.md) and [the disk equations](disk.md). In the
binormal kernel normalize $h=1$ and take $j=0$ in $H_3$ by the
minimum. I prove that **if $e=H_{xyy}(0)=0$ then the axis is circular**,
including a flat remaining minimum. Only the first part is a jet
argument. The last part uses exact identities in the smooth tube.

## 1. Reduction to a curve of travelling-wave type

In this note the letters $x,y$ denote scalar jets along the curve
when used with the following variables. Disk coordinates are indicated
explicitly where necessary. Put
$$
 w=k^2,\quad \nu=1/w,\quad x=(\log k)',\quad y=\tau-I,\quad
 m=-s,\quad r=x^2+y^2,\quad E=r+w/4 .
$$
By (1) in disk.md and the coefficient of $z$ in $R_2$,
$$
 w'=2wx,\qquad m'=1+2\nu y,\qquad
              4E'=-w(d_3+2e m).                              \tag{1}
$$
Thus when $e=0$ periodicity gives $d_3=0$ and constant $E>0$.
If $w$ is constant, $y$ and $\tau$ are constant. The fixed vector
$\tau\mathbf T+k\mathbf L$ has dot product $\tau$ with the tangent,
so closure forces zero torsion and the curve is a circle.

Assume $w$ is nonconstant. Define
$$
 \begin{split}
 S&=xy'-yx'+(E+r)y,\qquad a=S',\\
 g&=2E^2-2I^2 E,\qquad \lambda=2I,\quad C=2I-P,\\
 G&=g+w^2/16-(x'-2y^2)^2-(y'+2xy)^2-\lambda S,\\
 \mathcal P(t)&=p_0+3p_1t+3p_2 t^2+p_3 t^3\\
 &=3H_{31}/4+3H_{22}t/2+9H_{13}t^2/4+3H_{04}t^3 .
 \end{split}
$$
Here $P=p_H(0)$ and $a$ in this proof is a moment derivative.
Where $r>0$ write
$$
 x'=(2y-v)y-w/4,\qquad y'=(v-2y)x .
$$
This follows by perpendicularity using constant $E$.
Then $S=rv+wy/2$, $a=rv'$, $G=g-(v+\lambda)S$.
The coefficients of $z^2$ and $x_{\rm disk}z$ in $R_3$ give
$$
 \begin{aligned}
 \Phi:=a'&=w\mathcal P_t(m)/3+p_3\nu,\\
 \Xi:=(\nu G-Cy)'-2\nu y\,a
     &=w\mathcal P(m)+\nu\mathcal P_{tt}(m)/6 .                 \tag{2}
 \end{aligned}
$$
Specifically the residuals are respectively $4$ and $8$ times
right minus left. [momcheck.py](momcheck.py) uses [lmom.py](lmom.py)
and [disk.py](disk.py) to verify the identities in free $w,x,y,v,v',v''$
with $\nu w=1$, without solving for any free embedding coefficient.
It also checks the full cubic version of (1) used below.
Reproduce [momcheck.txt](momcheck.txt) from the root with

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/momcheck.py
~~~

### Why the drift does not invalidate the two-moment argument

I use the [accepted X156 rigidity proof](../X156/rigidity.md)
§§2–4 as a lemma with the following changes spelled out. Its
$h,P(t),\alpha,\beta$ become $v,\mathcal P(t),0,0$. The change
is $m'=1+2\nu y$, **keeping** $2\nu y$ as written in (2).
Writing $\mathcal T=\nu G-Cy-ma$, we now have
$$
 \mathcal T'=\Xi-m\Phi-a=w\{p_0+2p_1m+p_2(m^2+\nu^2)\}-a.    \tag{3}
$$
Suppose $n=\deg\mathcal P\ge1$, on an open arc with $xy\ne0$.

* X156 §2 goes through. In fact its (4) is unchanged because
  the geometric left side of $\Xi$ is unchanged. The analytic flow
  has one extra constant component in $m'$. In (5) this adds just
  $\partial_m$ to $X_0$, which cannot increase the leading weight or
  the upper degree. Thus (6), the case $D_*=0$ and the contradiction
  at algebraically independent $w,p,m$ are unchanged. The
  transcendence degree is at most two.
* For §3, suppose $m,w$ independent. Use its $Y,N,\zeta$ and
  $\dot f=-4 f'/N$. Write $e_0=-4(Y/N+i)/w^2$. Now
  $\dot\zeta=e_0-4/N$. The bounded-$Y$ argument still works since
  $m'$ remains bounded and (2) still holds. With
  $Y\sim D\zeta^\ell$, $\ell>0$, the dot derivation acts by ordinary
  coefficient differentiation in top degree, since
  $\deg\dot\zeta\le-\ell$. In the second equation of (8) one still
  uses **$e_0$** on the right. Indeed differentiating
  $J/(16w)=\mathcal T+\zeta a$ gives an extra $4a/N$ from (3)
  and $-4a/N$ from $\dot\zeta a$. They cancel. Both (7) and (8)
  hold literally with this convention. In particular
  $e_0\sim8ir/Y^2$. For clarity, in (9)–(11) only top coefficient
  differentiation and $\deg(e_0 A)\le0$ are used. In (12)
  differentiation of the shifted product is exact for any dot
  derivation with $\dot r=1$, and $\deg(e_0 A)\le\deg B-2\ell$.
  In (13)–(15) use the exact identity $\dot{(Z^2)}=2B$ before
  taking any coefficients. All differentiated remainders have
  degree no higher than before, and $ie_0 A\to2$ in that chart.
  These are exactly the bounds and coefficients needed in each
  contradiction of §3. Hence $m,w$ are algebraically dependent.
* For §4 the energy identity reads
  $$(m_\nu\nu'-1)^2+(\nu')^2=4E\nu^2-\nu.$$
  The leading coefficient is positive on the real arc, so $\nu'$
  is algebraic over $\mathbb C(\nu,m)$ and $y=(m'-1)/(2\nu)$ is
  meromorphic on the same compact curve after adjoining $\nu'$.
  At holomorphic time differential, a bounded nonzero $w$ or a pole
  of $w$ gives the same bounds on $m,\Phi$ as before. If
  $w\sim Wt^j\to0$ in local time $t$, then
  $m\sim-\epsilon i\nu$ as before. For $j\le2$ only the bound on
  $\Phi$ is needed. For $j>2$ the leading terms of $v,S,G,\mathcal T$
  in X156 are unchanged, so $\mathcal T'$ has order $t^{-j-3}$
  against $O(t^{-j})+O(t^{-2})$ in (3). At poles of the time
  differential bounded $w$ bounds $S$ as before. For a pole of $w$,
  $m'\to1$, impossible at a simple pole of the differential. At a
  higher pole use X156's large time variable $u$ with $u'\to1$.
  Then $m\sim u$ and $w\sim W u^j$ for $j>0$.
  Its (16) remains $\Xi/w\sim-3j/(8u)$ since the multiplier of
  $S'$ on the left in (2) remains $2\nu y$. But
  $\mathcal P(m)+\nu^2\mathcal P_{tt}(m)/6$ diverges.
  Thus $S$ has no pole and is constant.

On the mixed arc this gives constant $v$ and $2y=v+c\nu$ for
a constant $c$, since $(2wy)'=v w'$. If $p_3\ne0$, $\Phi=0$
requires $(m-b)^2+\nu^2=R^2$ for real $b$ and $R>0$.
The tangent ratio gives
$$
 R^2(1+v\nu+c\nu^2)^2
      =\nu^2\{4E\nu^2-\nu+2(1+v\nu+c\nu^2)-1\}.
$$
This polynomial identity fails at zero. If $p_3=0$ and $p_2\ne0$,
$m$ must be constant, impossible since $m'=1+v\nu+c\nu^2$.
For $p_3=p_2=0$ the equation $\Phi=0$ also forces $p_1=0$.
These contradictions exclude the arc.
If there is no mixed arc then on any interval where $x\ne0$ we have
$y=0$, $S=0$, $m'=1$ and $(\nu')^2=4E\nu^2-\nu$. The very same
argument for $\Phi=0$ works with $v=c=0$.

Consequently for nonconstant $w$ the polynomial is constant.
By (2), $S''=0$ on $r>0$, and also on the interior of $r=0$ by
definition. Thus $S$ is constant by smoothness and periodicity.
On each component $r>0$ we have constants $v,c$ as above. At an
endpoint $x'\to-w/4\ne0$, so it is an isolated zero of $r$.
The two constants $c$ match by $y''=-c x'/w$ there and hence $v$
also matches. Such endpoints cannot accumulate because $x'$ would
have a nonzero limit at an accumulation of zeros. As $w$ is
nonconstant there is therefore a single pair of constants, with
$$
 x'=c y/w-w/4,\qquad y'=-c x/w,\qquad 2y=v+c/w .               \tag{4}
$$

### A reference motion for the closed curve

Let $A_*=I+v/2$, $U=E-v^2/4$, $C_*=U+A_*^2$. Equation (4) gives
$\tau=A_*+c/(2w)$ and $k''/k=U-w/2+c^2/(4w^2)$. By the Frenet
equations
$$
 \mathbf f=(w/2-C_*)\mathbf T+k'\mathbf N+
                     k(\tau-2A_*)\mathbf L
$$
is constant. Also $(k\mathbf L+2A_*\mathbf T)'=-\mathbf f\times
\mathbf T$. Choose the Euclidean Killing field $R$ with linear
part $-\mathbf f\times$ by matching $R(\gamma)=k\mathbf L+2A_*\mathbf T$
at one point. The equality then holds along the entire curve.
Writing $\mathcal R_t$ for its flow,
$$
              X^0(l,t)=\mathcal R_t\gamma(l-2A_*t)             \tag{5}
$$
is periodic in $l$, has unit speed in $l$, and satisfies
$X^0_t=k^0\mathbf L^0$ for its own curvature and binormal. Its
energy $E^0$ remains constant in $l$. This step makes **no**
assumption that the actual field has a screw symmetry.

## 2. Recentering on the actual strength slice

Here $x,y$ are the **disk coordinates**. We compare closed action
curves over $(x,y)=(0,t)$ to (5). Put
$$
 u(t)=H_y(0,t),\qquad b(t)=H_x(0,t),\qquad h(t)=H_{xx}(0,t),
 \qquad
 \delta_0=|H(0,t)|+|u|+|b|,\quad
 \delta_1=\delta_0+|u'|+|b'| .
$$
Primes on functions of $t$ now indicate $t$ derivatives.
We have $u(0)=b(0)=u'(0)=b'(0)=0$ by the rank-one hypothesis.
In error bounds $O(\delta_i)$ the bound holds also after any fixed
finite number of $l$ derivatives, with constants depending on that
number. No bounds on $t$ derivatives of these errors are inferred.

Use the original radial angular gauge on the averaged covector,
so $\bar\beta_y=\Lambda x=0$ along $x=0$.
The actual covector has the form
$$
 B^\flat=a\,dl+\bar\beta+\rho\,dH,\qquad
 Y=q\partial_l-H_y\partial_x+H_x\partial_y,\qquad
 \oint \rho\,dl=0,\qquad Y\rho=0 .
$$
The scalar $\rho$ is **smooth** here. In fact
$\beta-\bar\beta$ annihilates $(-H_y,H_x)$, and its $dx$ coefficient
vanishes on $H_x=0$ by regularity off zero and continuity.
Divide smoothly by the submersion $H_x$ and use the relation to get
the other component. Averaging gives zero mean. The equation for
$\rho$ follows by subtracting averaged force
$\mathcal L_Y B^\flat=dp/F$ and using $YH=0$.

At the center $(0,t)$ of each calculation we have
$$
             \rho=O(\delta_0),\qquad \rho_x,\rho_y=O(\delta_1).
                                                                    \tag{6}
$$
Indeed $q$ stays away from zero, is independent of $l$, and
$q\rho_l=H_y\rho_x-H_x\rho_y$. Bounded smooth derivatives and
zero mean give the first estimate. Differentiate first in $y$ and
apply the same reasoning. In the $x$ derivative the only large Hessian
entry $H_{xx}$ multiplies $\rho_y$, already bounded by $O(\delta_1)$.
In these estimates integration in $l$ is over the common action
period, so the two disk derivatives of the mean also vanish. For
each positive number of $l$ derivatives use the same equations
differentiated in $l$, as $q$ and $H$ are independent of $l$.
This proves (6). In particular the disk derivatives through order
two of $\rho\,dH$ are $O(\delta_1)$, using mere smooth boundedness for
the second derivatives of $\rho$.

For each $t$ use a new local radial angular gauge centered at $(0,t)$
in $(x,y-t)$. The gauge shift is chosen zero at that center and
depends smoothly on $t$ by the radial integral. Its $y$ derivative
there is zero by the global choice $\bar\beta_y=0$ on the slice.
This leaves the curve and the physical $y$ derivative there unchanged.
The same estimates (6) hold in the local gauge. The local averaged
covector and $q$ use exactly the radial rules of disk.md, with the
radial vector centered at $(0,t)$. Those rules follow from
$\bar\beta(-H_y,H_x)+aq=1$ and averaged force, so there is no
division by a vanishing magnitude of $dH$.

Write $X(l,t)$ for the curve in physical space. In the local chart
denote its embedding off that curve by $\mathscr X$. At the center,
$X_t=\mathscr X_y$, $X_l=\mathscr X_l$. Its physical $Y$ is
$W=q\mathscr X_l-u\mathscr X_x+b\mathscr X_y$ with
$q=1/a=1+O(\delta_0)$. Thus $W=X_l+O(\delta_0)$, $|X_l|=1+O(\delta_0)$.
Write $k,\tau,\mathbf T,\mathbf N,\mathbf L$ for the Frenet data
of $X(\cdot,t)$, differentiating by its own arclength. In particular
$k$ stays bounded away from zero.

At the center $W\cdot\mathscr X_i=O(\delta_0)$ for $i=x,y$ by the
pairing and the centered gauge. Differentiating the norm gives
$W\cdot W_i=-\mathbf 1_{i=x}$. Since $q_i=O(\delta_0)$ there and the
derivatives of the Hamiltonian velocities multiply disk pairings, we
obtain $X_l\cdot\mathscr X_{li}=-\mathbf 1_{i=x}+O(\delta_0)$.
A derivative in $l$ of the pairing now gives
$k\mathbf N\cdot\mathscr X_i=\mathbf 1_{i=x}+O(\delta_0)$.
Finally the determinant is one at the center. Consequently with
$s=\mathbf L\cdot\mathscr X_x/k$ we have
$$
 \mathscr X_x=\mathbf N/k+ks\mathbf L+O(\delta_0),\qquad
 X_t=k\mathbf L+O(\delta_0).                                   \tag{7}
$$
All these estimates are smooth estimates along $l$, in particular
they continue to apply after the indicated $l$ differentiations.

### Recentered scalar row

With $w=k^2$, $\nu=1/w$ and
$E=(\partial_l\log k)^2+(\tau-I)^2+w/4$ on these curves, we have
$$
 4\partial_l E+w\{h'-2s b''+(s^2+\nu^2)u''\}=O(\delta_1).       \tag{8}
$$
Here are details for using an axis calculation away from the axis.
Take the centered disk jets and work modulo $O(\delta_1)$ with
all needed $l$ derivatives. The value and gradient of $H$ drop
out, as do $H_{xy}=b'$ and $H_{yy}=u'$. Keep $H_{xx}=h$,
the entire cubic with $d_3=h'$, $e=b''$, $j=u''$, and use the
central values of all profile derivatives. The changes to those
values are $O(\delta_0)$ by smoothness. The averaged radial pairing
and longitudinal rules are then the same through degree two, by
their triangular recurrence. The defect drops out by (6).
An extra embedding derivative from the constant Hamiltonian velocity
in $W$ is bounded times $O(\delta_0)$. The frame differentiation
and first displacement agree with disk.md by speed control and (7).
Thus the constant curl gives the same equation for $\partial_l s$
modulo the errors, including after differentiations in $l$.
All steps through degree two are algebraic and differentiations in
$l$ with denominators bounded away from zero. In particular the
free $f_2$ and its derivative are bounded, and affect only the
coefficient of $x$ of the curl to this accuracy. Finally the exact
free-cubic coefficient of $z$ is
$4\partial_l E+w(d_3-2s e+s^2j)+\nu j$ by
[momcheck.py](momcheck.py). Equivalently the pure cubic term
$j(y-t)^3/6$ adds $(ws^2+\nu)j$ from the disk curl of its
Hamiltonian velocity in the first displacement. This yields (8).

## 3. Propagation in the slice parameter

The three functions $1,s,s^2+\nu^2$ are linearly independent over
the reals at $t=0$. Indeed constant $s$ would give $m'=0$ and
$y_{\rm jet}=-w/2$, so at every extremum of $w$ we would have
$E=w^2/4+w/4$. This permits only one positive extremal value.
The other possible dependence would give
$(m-b_0)^2+\nu^2=R_0^2$ with $R_0>0$. By (4), on an arc of
varying $\nu$ the same polynomial tangent identity used after (3)
holds with $R_0$ in place of $R$, impossible at zero.

The effect of (7) on $E$ can be estimated in weak form without
losing derivatives in $l$. Let $T=\mathbf T$ and $T^0=X^0_l$
from (5). Since $k\mathbf L=T\times T_l/|X_l|$, (7) and
$|X_l|=1+O(\delta_0)$ give
$$
 T_t=T\times T_{ll}+O(\delta_0),\qquad T^0_t=T^0\times T^0_{ll}.
$$
Indeed differentiate $X_t$ in $l$ and project perpendicular to $T$.
For $D=T-T^0$,
$$
 D_t=T\times D_{ll}+D\times T^0_{ll}+O(\delta_0).
$$
In the derivative of $\int |D_l|^2\,dl$ the first term contributes
zero by integration by parts. For the others move one derivative
onto $D\times T^0_{ll}$ and the smooth error. In the derivative
of $\int|D|^2\,dl$, integration by parts on the first term costs
only a bounded $T_l$. Hence with $Z=\int(|D|^2+|D_l|^2)\,dl$,
$$
          |Z'|\le C(Z+\delta_0^2),\qquad Z(0)=0.               \tag{9}
$$
For every fixed smooth periodic test function $\chi$,
$$
            \left|\int\chi\,\partial_l E\,dl\right|
                        \le C_\chi(Z^{1/2}+\delta_0).          \tag{10}
$$
In fact $\partial_l E^0=0$. Subtract it, integrating the outer
derivative onto $\chi$. Both energies are smooth functions of a
finite number of derivatives in $l$ of the tangent and speed,
with curvature and speed bounded below. The difference is a sum
of such jet differences with smooth uniformly bounded coefficients
and derivatives, by the mean value formula on jets close to their
common initial data. Move derivatives of the tangent differences
onto the other factors. All speed differences from one are
$O(\delta_0)$.

Use as tests the three functions $w,-2ws,w(s^2+\nu^2)$ at $t=0$.
Their Gram matrix is invertible by independence, so the matrix
against the moving coefficients of (8) has bounded inverse for
small $|t|$. From (8)–(10)
$$
              |h'|+|b''|+|u''|\le C(\delta_1+Z^{1/2}).        \tag{11}
$$
Now $Z+H(0,t)^2+u^2+b^2+(u')^2+(b')^2$ is nonnegative, vanishes
initially, and the absolute value of its derivative is bounded by a
constant times itself. Here $\partial_t H(0,t)=u$. Gronwall in both
directions gives $H(0,t)=0$ on an interval, contradicting the strict
minimum. This excludes the nonconstant case and completes the claim.

The estimate only needs smooth profiles in $H$ and the actual
equations on the slice. It uses no estimate comparing a flat
residual to a power of the distance, and no vanishing theorem for
the defect on the punctured tube.
