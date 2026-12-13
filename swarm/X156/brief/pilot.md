# Two transverse moments with current

**Brief pilot, CLAIM, internally checked.** This is a necessary system.
The calculation uses [Q5's frame and Cartesian identity](../../../rounds/R22/strategy/review/moments.md)
and the companion direction from [X140 §2](../../X140/degenerate.md).
The new terms are the current corrections and the means. This check
led to the correction in [S6 line 909](../../../rounds/R22/strategy/strategy.tex#L909)
and in Q5's last trace calculation at `ddbb475`.

## 1. Two derivatives

Use unit axial strength, arclength prime, $T=B/|B|$, field-line Frenet
frame $(T,N,L)$ with curvature $k>0$ and torsion $\tau$,
$f=\log|B|$, $\xi=Tf$, $\lambda=(\operatorname{curl}B)\cdot B/|B|^2$.
In the tube put
$$
 w=k^2,\quad \nu=1/w,\quad x=T\log k,\quad y=\tau-\lambda/2,\quad
 r=x^2+y^2,\quad E=r+w/4,\quad W=N/k,\quad V=kL .
$$
Here $w$ is squared curvature. For this calculation use the X140 sign
$S=-S_{\rm S6}/2$ and $m=-s_c$. On the core $m'=2\nu y$ with periodic
$m$. If $a_1,b_1$ are the Frenet displacements the conserved variables
are $u=k a_1$, $v=b_1/k+m u$. Put $Z=W-mV$, extending $m$ smoothly
off the core in any way. Thus $V,Z$ act as $\partial_v,\partial_u$
on linear parts.

Q5 gives $\xi,\nabla p,T\lambda=O_3$, $[T,V]=O_2$ in transverse
orders, and
$$
 4TE=V\lambda+\Delta\xi+O_2 .
$$
On the core $[W,T]=T-2\nu yV$, hence $[Z,T]=T$. There $E',V\lambda$
vanish, $\lambda$ is constant and $VE=-2S'$ with
$$
 S=xy'-yx'+(E+r)y,\qquad
 H=2E^2+w^2/16-(x'-2y^2)^2-(y'+2xy)^2 .
$$
Also $\gamma=W\lambda$ is constant by the $[W,T]$ formula.
Since $T(V\lambda)=O_2$, both $V^2\lambda$ and $ZV\lambda$ are
constant on the core. Applying $V,Z$ to the tube identity gives
$$
 -8S''=V^2\lambda+V\Delta\xi,\qquad
 4(ZE)'=ZV\lambda+Z\Delta\xi .
$$

To evaluate $WE$, Q5 gives on the core
$$
 W\log k=\nu(w-x'+x^2+3\tau^2-2\lambda\tau),\quad
 Lk=-y'-2x\tau,\quad kq=x'+x^2-\tau^2,\qquad
 q=\langle\nabla_LN,L\rangle .
$$
The first derivative of $kN=\nabla f-\xi T+\nabla p/|B|^2$ and
Hessian symmetry give $\langle\nabla_W N,L\rangle=\nu Lk$.
Differentiate $\tau=\langle\nabla_TN,L\rangle$ along $W$.
The three terms from $\nabla_T\nabla_WN$, $\nabla_{[W,T]}N$ and
$\nabla_WL$ are $(\nu Lk)'$, $\tau-2\nu y kq$ and $\lambda-\tau$.
Consequently
$$
 Wx=(W\log k)'+x-2\nu yLk,\qquad
 Wy=(\nu Lk)'+\lambda-2\nu y kq-\gamma/2 .
$$
With $G_*=H-\lambda S-\lambda^2E/2$ and $C=\lambda-\gamma/2$ one gets
$$
 WE=2xWx+2yWy+(w/2)W\log k
    =7E/2-3\lambda^2/8-2\nu G_*+2Cy .
$$
The omitted term before setting $E'=E''=0$ is $\nu(4xE'-E'')$.
Thus $4(ZE)'=-8\mathcal T'$ for
$$
 \mathcal T=\nu G_*-Cy-mS' .
$$
This calculation never divides by $x,y$ or $r$.

## 2. Quartic normalization and the two equations

Write the actual degree-four part of $\Psi-\Psi_0$ as
$Q=a u^4+4b u^3v+6c u^2v^2+4d uv^3+e v^4$. As in Q5,
$\xi_3=-\partial_v Q/A_0$, $A_0=(B\cdot K)_0$. The normal
Laplacian is
$$
 \Delta_\perp=w(\partial_{uu}+2m\partial_{uv}+
                    (m^2+\nu^2)\partial_{vv}) .
$$
Define
$$
 D_v=w(c+2dm+e(m^2+\nu^2)),\qquad
 D_u=w(b+2cm+d(m^2+\nu^2)).
$$
Then $\partial_{vv}\Delta_\perp Q=24D_v$ and
$\partial_{uv}\Delta_\perp Q=24D_u$. In particular,
$\partial_{vv}\partial_{uu}(6c u^2v^2)=24c$.
There is **no factor of one half** when differentiating the linear
term of $\Delta\xi$. With $\langle\cdot\rangle$ the arclength mean,
$$
 \boxed{\quad S''=\frac3{A_0}(D_v-\langle D_v\rangle),\qquad
 \mathcal T'=\frac3{A_0}(D_u-\langle D_u\rangle).\quad} \tag{1}
$$
Integration fixes
$$
 V^2\lambda=24\langle D_v\rangle/A_0,\qquad
 ZV\lambda=24\langle D_u\rangle/A_0 . \tag{2}
$$

In S6 notation (1) gives $4S_{\rm S6}''=-24(D_4^*-\langle D_4^*\rangle)/A_0$.
The original $-12$ at line 909 was half this. For
$Q=g(u^2+v^2)^2/8$ one has $c=g/24$, $e=g/8$,
so $24D_v=g((1+3m^2)w+3/w)$, agreeing with **line 890**.
The vanishing tests in Q5 and X154 are unaffected.
An actual control for the unaveraged (2) is
[X154 (87)](../../X154/finite_control.md) with exponent two.
There $k=A_0=1$, $m=0$, $Q=(u^2+v^2)^2$,
$\lambda=16(u^2+v^2)+O_3$ and $V^2\lambda=32=24(1/3+1)$.

## 3. Restrictions on the means

Choose $\epsilon=\pm1$ so $\epsilon Q\ge0$.
On a line with $\epsilon Q>0$, use the signed fourth root of
$\epsilon(\Psi-\Psi_0)$ as a smooth coordinate. The two rays
meet every small leaf and on each ray $\Psi$ is strictly monotone
with nonzero derivative off zero. Thus $d\Psi\ne0$ in the punctured
tube and equal primitive values there give the same torus.
The profiles $A,p$ are smooth even functions of the signed root.
Their bounded $\Psi$ derivatives from [S6 lines 773–785](../../../rounds/R22/strategy/strategy.tex#L773)
are also smooth even functions by division. This part of
[X154's ray argument](../../X154/finite_label.md#1-leading-equation)
needs no axis shape.

Write $t=(\epsilon(\Psi-\Psi_0))^{1/4}$ off the core. The smooth
circle average is $\bar\lambda=-A_\Psi-Ap_\Psi e^{-2f}$.
The difference $\lambda-\bar\lambda$ is flat because its product
with $d\Psi$ is $\mathcal L_K B^\flat$, flat by Q5, and
$d\Psi$ has a nonzero cubic. The first possible nonzero polynomial
of the difference would have nonzero product with that cubic.
Consequently for some constant $\ell$,
$$
 \lambda=\lambda_0+\gamma(f-f^2)+\ell t^2+O(|(a_1,b_1)|^3),
 \qquad \gamma=2A_0 (p_\Psi)_0 .
$$
This is an expansion in values, sufficient to identify Taylor
coefficients on each ray. If $\ell\ne0$, smoothness makes
$R=\sqrt{\epsilon Q}$ a nonnegative quadratic polynomial by
taking the homogeneous degree-two limit. In all cases
$Vf=O_3$ by the field-line acceleration identity, so
$$
 (ZV\lambda,V^2\lambda)=
 \begin{cases}
   (0,0)&\ell=0,\\
   \ell(R_{uv},R_{vv})&\ell\ne0 .
 \end{cases} \tag{3}
$$

* **$e=0$ is excluded.** Semidefiniteness gives $d=0$.
  If $\ell\ne0$ then $R$ is a multiple of $u^2$, so $c=0$.
  If $\ell=0$, (2) gives $c\langle w\rangle=0$. Now Q5 forces
  a circle and X154 forces a round quartic in the physical normal
  plane, impossible at $e=0$.
* Shift $m$ by a constant to make $\langle wm\rangle=0$, changing
  $v$ and coefficients accordingly, and write
  $\delta=\langle w(m^2+\nu^2)\rangle/\langle w\rangle>0$.
  If $\ell=0$, (2) requires $c=-\delta e$ and $b=-\delta d$.
  If $\ell\ne0$ and $R=\alpha u^2+2\beta uv+\eta v^2$, eliminate
  $\ell$ to obtain $\beta(\alpha\eta-\beta^2)=0$. Indeed apply
  $\eta\partial_{uv}-\beta\partial_{vv}$ to
  $(\partial_{uu}+\delta\partial_{vv})R^2$ to get
  $16\beta(\alpha\eta-\beta^2)$. A definite square has zero tilt
  in this gauge. A fourth power of a tilted linear form still
  passes this restriction.
* The companion mean genuinely adds a test to the scalar moment
  and the profile rule. At the level of those necessary equations
  take a unit circle, $m=\lambda_0=\gamma=\ell=0$ and
  $Q=(v^2-4u^2)^2+2u^2(v+u)^2+u^4$. Then $D_v=0$ and $D_u=1$.
  The first of (2) holds, the second fails. These data do not
  describe an equilibrium.

## 4. A possible use of the second equation

On $r>0$ set $h=(S-wy/2)/r$. As in
[X62, equations (6)–(9)](../../X62/lane/result.md#algebraic-dimension-of-the-fixed-moment-equations),
$x'=(2y-h)y-w/4$, $y'=(h-2y)x$, $S'=rh'$, $H=2E^2-hS$.
Writing $P(t)=b+3ct+3dt^2+et^3$, the second combination in (1) is
$$
 \begin{aligned}
 \nu(\mathcal T'+m S'')&=\frac3{A_0}
 [P(m)+(d+em)\nu^2-\nu(\langle D_u\rangle+m\langle D_v\rangle)]\\
 &=-2\nu^2\left[xG_*+(rh+Ey+\lambda r/2)h'
                +Cx(h-2y)/(2\nu)\right].
 \end{aligned} \tag{4}
$$
After the exclusion in §3 the polynomial is always cubic.
This suggests testing X62's dimension argument. Its pole analysis
would need to retain the lower powers in the first line and the
extra terms in the second. The old theorem alone does not cover (4).

[companion.py](companion.py) checks the algebra from the frame rows
through (4) and the quadratic tilt identity, in exact arithmetic
([output](companion.txt)). Reproduce from the repository root with

~~~sh
SW_CORES=8-11 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X156 swarm/X156/brief/companion.py
~~~
