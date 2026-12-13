# X156 referee report · 13 December 2026

**ACCEPTED.** In the smooth Euclidean angular filling of Question 1 with
pressure, a zero normal Hessian of the action primitive forces a
**circular magnetic axis and global axisymmetry of the field and the
given tori**. This settles the nonzero quartic case in the brief, for
either sign, including initially semidefinite quartics. Every nonzero
quartic is in fact round in physical normal coordinates.

**Important.** Close the rank-zero primitive case of R22. Retain the
corrected factor 24 and both means. X155 already removes the possible
loss of rotation at a regular pairing zero mentioned in the brief. I
found no accepted graph fact requiring reversal. Rank one and the
remaining definite resonances are separate.

I reviewed the repository lane at `916283d`, including the
[brief](BRIEF.md), [brief notes](BRIEF_NOTES.md), [pilot](brief/pilot.md),
[notes](NOTES.md), [result](result.md), both proofs and all three
programs. The statement uses the project variables directly. No
independent-lane dictionary applies.

## Verdicts

Use real smooth data, a nonvanishing divergence-free Euclidean field
with $(\operatorname{curl}B)\times B=\nabla p$ on a solid torus, one
closed magnetic axis and a smooth first integral whose nested compact
regular tori fill the punctured tube. Pressure is a function of that
label and globally nonconstant, with plateaus allowed. Strength is
nonconstant and angularly quasisymmetric on **every** regular torus in
one marking with one fixed primitive helicity. Write $K$ for its
primitive angular generator, $A=B\cdot K$ and $\nabla\Psi=B\times K$.
The rank here always concerns the normal Hessian of $\Psi$ on the core.
Use $J=\operatorname{curl}B$, $\lambda=J\cdot B/|B|^2$ and
arclength prime on the core.
No analyticity, definite supplied label, current profile or arithmetic
hypothesis is imposed.

| Result and exact scope | Grade and evidence |
|---|---|
| Rank zero gives constant positive axial strength, $k>0$, $A_0\ne0$, cubic absent, identity linear magnetic return, periodic $m$, constant core $\lambda,E$ and the first mean-subtracted moment. | **ACCEPTED**, inherited from [Q5 §§2–3](../../rounds/R22/strategy/REVIEW.md#L30) with the correction at `ddbb475`. I checked the orders and normalization below. |
| With unit axial strength, $\gamma=W\lambda,V^2\lambda,ZV\lambda$ are constant on the core. The two equations (8) hold with exactly the displayed means, even for $Q=0$. | **ACCEPTED**, [moments.md, 50–211](moments.md#L50), independent derivation §1 below. The companion includes both current corrections. |
| The two actual signed exponent-two controls, both means possibly nonzero together, and stationary *moment* data for arbitrary quartics if the means are free. | **ACCEPTED**, [moments.md, 213–233](moments.md#L213), [result.md, 109–119](result.md#L109), §2 below. The last assertion only concerns the ODE. |
| Pilot profile expansion, mean restrictions, exclusion of $e_4=0$, centered tilt test and its limitations, for **nonzero** quartic. | **ACCEPTED**, [pilot §§1–4](brief/pilot.md), §2 below. These are auxiliary necessary tests. The main proof needs no profile argument. |
| For the abstract real system [rigidity.md, 13–48](rigidity.md#L13), any $E>0,w>0$, all real $g,\lambda,C,\alpha,\beta,p_0,\ldots,p_3$, nonconstant $P$ excludes motion even locally. For any $P$, periodicity including $m$ forces $x=y=0$. | **ACCEPTED**, [rigidity §§2–5](rigidity.md#L56), §§3–5 below. Includes the dimension bound, algebraic dependence, all pole orders, exceptional directions and stops. No exceptional parameter set. |
| Circularity, $\tau=\lambda/2=0$ on the closed core, global rotation, and a smooth definite label $\sqrt{\epsilon(\Psi-\Psi_0)}$ and round leading form when the quartic is nonzero, with $\epsilon$ chosen for positivity. | **ACCEPTED**, [result.md, 65–84](result.md#L65), §5 below, [X154 items 1–4](../X154/REVIEW.md#L515) and [X155 items 2,4](../X155/REVIEW.md#L179). |
| Finite symbolic identities in the three scripts. | **ACCEPTED, exact** in their stated domains. See reproduction below. The estimates for series and the passage to a compact curve are written proofs. |

No missing step for these grades. The structural explanation and
rank-one research suggestion in [result.md, 109–133](result.md#L109)
are heuristic. The system is necessary and does not realize arbitrary
stationary data as fields.

## Independent checks

### 1. A material derivative and two variations of curves

[Q5 §2](../../rounds/R22/strategy/REVIEW.md#L30) supplies the smooth
free action and positive curvature. The primitive has no linear term
since $K$ and $B$ are tangent to the core. A first nonzero cubic would
have opposite signs on opposite rays meeting the same shrinking tori.
Thus $d\Psi=O_3$. Here $O_j$ counts transverse degrees. The bounds in
[S6, 773–785](../../rounds/R22/strategy/strategy.tex#L773) and
$A Tf=-(T\times\nabla f)\Psi$, $T=B/|B|$, $f=\log|B|$, give
$\nabla p,\xi=Tf,T\lambda=O_3$.
Also $B/|B|^2-K/A=O_3$, so the linear return on a normal section is
that of the free action, identity. These arguments allow $\Psi$ flat
or locally constant. Normalize $|B|_0=1$.

Here is a way to obtain the trace without any normal derivatives of
the Frenet connection. In Cartesian coordinates put $D_{ij}=\partial_j T_i$,
$b=\nabla_TT=kN$, $L=T\times N$. Force
and divergence give $b=\nabla f+O_3$, $\operatorname{div}T=-\xi$.
Differentiating $Tf$ in the normal plane yields
$D^\top b=-\nabla_T b+O_2$ there, since differentiating the error
costs at most one transverse order. Trace and axial curl now give,
in the ordered Frenet basis,
$$
 D=\begin{pmatrix}0&0&0\\ k&-x&-\tau\\0&\lambda-\tau&x\end{pmatrix}
 +O_2,\qquad x=k'/k,\quad y=\tau-\lambda/2,\quad w=k^2 .
$$
Write $E=x^2+y^2+w/4$, $V=kL$, $W=N/k$. Direct differentiation of
$b=D\,T$ gives $\nabla^2 f=T(D)+D^2+O_2$. Therefore modulo $O_2$,
$$
 \Delta\xi=T\{\operatorname{tr}(D^2)+\|D\|^2\}
                +2D:D^2+b\cdot\Delta T .
$$
The braces give $4E$ and $D:D^2=b\cdot Db=-wx$. Independently,
$\operatorname{curl}T=\lambda T+T\times b$ exactly. Contracting its
curl with $b$ gives $V\lambda+b\cdot Db-T(w)/2$ to this order.
Using $\Delta T=-\operatorname{curl}\operatorname{curl}T+O_2$ gives
$\Delta\xi=4TE-V\lambda+O_2$. A $T$ derivative preserves order
since $T$ is tangent on the core. In particular the remaining error
can be differentiated once normally and then set to zero there.

The normal displacements satisfy $a'=-xa$, $b_1'=xb_1-2ya$ by
removing the frame rotation. Hence $u=ka,v=b_1/k+mu$ are constant
to first order for $m'=2y/w$ and the return supplies periodic $m$.
The matrix gives $[T,V]=O_2$, $[W,T]=T-2yV/w+O_2$. Put $Z=W-mV$.
Then $T(V\lambda)=O_2$, so the core trace and periodicity give
$V\lambda=E'=0$. Commuting $T$ past $W$ acting on $\lambda$ and
past $V,Z$ acting on $V\lambda$ proves the three constancies used in
(4). The commutator $[Z,T]=T$ on the core costs only $TE=0$ when
differentiating the trace.

For an independent computation of both energy derivatives, displace
the core by $U=cZ+dV=aN+b_1L$ for constants $c,d$, so
$a=c/k,\ b_1=k(d-cm)$. The arclength variation satisfies
$[\delta,\partial_l]=c\partial_l$ since $ka=c$. These are variations
through field lines to first order by the normal equations above,
with the tangential parametrization chosen to keep $U$ normal.
Differentiating the displaced unit tangent and then its Frenet frame
gives
$$
 u_*=a'-\tau b_1,\quad v_*=b_1'+\tau a,\quad
 z_*=(v_*'+\tau u_*)/k,\quad
 \delta k=u_*'-\tau v_*+ck,\quad
 \delta\tau=z_*'+kv_*+c\tau .
$$
Indeed $\delta T=u_*N+v_*L$, $\delta N=-u_*T+z_*L$. Insert
$\delta x=(\delta k/k)'+cx$, $\delta\lambda=c\gamma+(d-cm)V\lambda$.
With $S,G,\mathcal T$ of [moments (1),(6)](moments.md#L38) I get
$$
 \delta E=c(7E/2-3\lambda^2/8)-2(c\mathcal T+dS')
   +c(4xE'-E'')/w+(d-cm)((4y-\lambda)E'-yV\lambda).
$$
The final two terms vanish. This derivation remains regular at a stop.

The degree-four term $Q$, possibly zero, is conserved by the
linear flow since $B\Psi=0$ through degree four. For the trace it
suffices by polarization to take $Q=(a_*u+b_*v)^4$. Its linear
factor has physical normal gradient $(k(a_*+mb_*),b_*/k)$.
Only two normal derivatives of $\xi_3=-Q_v/A_0$ contribute in
degree one of $\Delta\xi$. Thus
$$
 U\Delta\xi=-24 b_*(ca_*+db_*)\{w(a_*+mb_*)^2+b_*^2/w\}/A_0 .
$$
Reading coefficients in $a_*,b_*$ gives (7) for every quartic.
Combining with $4(\delta E)'=U(V\lambda)+U\Delta\xi$ proves (8)
including both factors $1/8$ on the current side. Integrating fixes
both means. In S6 signs this gives $4S_{\rm S6}''=-24(D-\langle
D\rangle)/A_0$.

### 2. Controls and the pilot

In [X154 (87)–(88)](../X154/finite_control.md#L14), exponent two,
$A=1$, the meridian operator gives $\Delta^*(v_*^2)=16\rho^2v_*$.
Changing $\Psi$ to $\epsilon v_*^2$ preserves the divergence equation
and gives $J=16\epsilon v_*K$, $J\times B=-16\epsilon v_*\nabla\Psi
=\nabla(-32v_*^3/3)$. Strength, tori and azimuthal generator are
unchanged. The nonconstant angular test is the rotation test in
[X154, 80–99](../X154/finite_control.md#L80). Thus
$\lambda_2=16\epsilon(a^2+b_1^2)$ and the two constants in (8) are
$4\epsilon,-4m\epsilon$. Choosing $m\ne0$ tests both subtractions.
Conversely at $x=y=0,w=4E,m$ constant the left sides vanish, so any
quartic passes (8) with both means chosen accordingly.

For [pilot §3](brief/pilot.md#L114), use a full line with nonzero
quartic. Its signed fourth root is a smooth parameter and the
nonzero derivative off zero makes $\Psi$ regular on every small leaf
by the flux property. Thus equal root magnitudes select the same
leaf since $\Psi$ is then strictly monotone in the regular label.
The even profiles in that parameter still have smooth even
$\Psi$ derivatives by the boundedness in Q5 and division by the
third power. This part of [X154](../X154/finite_label.md#L25) uses
only the line. With $t^4=\epsilon(\Psi-\Psi_0)$,
$\mathcal L_K B^\flat=(\lambda-\bar\lambda)d\Psi$ is flat. A
first nonvanishing Taylor term of the smooth difference would
survive multiplication by the nonzero cubic covector. Expanding
$\bar\lambda=-A_\Psi-Ap_\Psi e^{-2f}$ gives exactly the pilot's
$\gamma(f-f^2)+\ell t^2$ correction through degree two. The ray
limit of $t^2$ divided by squared distance must be quadratic if
$\ell\ne0$. Since $Vf=O_3$, (3) follows.

If $e_4=0$, one sign forces $d_4=0$. A nonnegative quadratic root
then has only a $u^2$ term, or for $\ell=0$ the first mean kills
$c_4$. Q5 and X154 exclude this nonzero quartic. In the centered
gauge the pilot's contraction of the trace of the square gives
$16\beta(\alpha\eta-\beta^2)$, proving the definite tilt restriction.
At $w=1,m=0$ the nonsquare $(v^2-3u^2)^2+u^4$ passes both means
with $\ell=0$, and $(v+zu)^4$ does so with $\ell=12(1+z^2)/A_0$
for constant tilt $z$. The pilot's own example gives $(D_v,D_u)=(0,1)$.
These are distinctions at the level of the tests only.

### 3. Dimension on a mixed arc

I used $w$ as a local parameter where $xy\ne0$, with $Y=2wy$,
$N=w'$, $r=E-w/4$ and $N^2=4w^2r-Y^2$. Here $N$ is a scalar.
Plugging $x=N/(2w),y=Y/(2w)$ into the original expressions and
differentiating the norm gives
$$
 h=Y_w,\qquad S=rY_w+Y/4,\qquad a=NrY_{ww},\qquad G=g-(Y_w+\lambda)S .
$$
In particular $x'=(2y-h)y-w/4$, $y'=(h-2y)x$, $a=rh'$.
The analytic ODE using $a'=\Phi$ applies on this open arc. All
relations below concern its germs. For
$P(t)=p_0+3p_1t+3p_2t^2+p_3t^3$, the rows of
[rigidity (3)](rigidity.md#L77) give
$$
 \Phi=wP_t(m)/3+p_3/w-\alpha,\qquad
 \Xi=\mathcal T'+m\Phi=wP(m)+P_{tt}(m)/(6w)-\beta-\alpha m .
$$
With
$n=\deg P>0$, the leading coefficient of $\Xi$ is
$W_n=w[t^n]P-\mathbf1_{n=1}\alpha$. It has nonzero slope even in
degree one. Differentiating $G/w-Cy$ and subtracting $m'a$ gives
$$
 (rh+d)h'=rxh^2+u_1h+u_0-R,\quad
 d=Ey+\lambda r/2,\quad R=w\Xi/2,
$$
where $u_1h+u_0=x\{(\lambda r+wy/2-Cw/2)h+
 \lambda wy/2-g+Cwy\}$. This checks (4).

Put $p=x+iy$. All coefficients except $R$ are rational in $w,p$
using $x-iy=r/p$. If $rh+d=0$ identically, $h$ is already rational
there, $m$ algebraic and $a$ determined by differentiation.
Otherwise first treat $h$ as an indeterminate. At $h=\infty$ with
$w,p,m$ fixed, $h'=xh+O(1)$. The total derivative of $rh'$ has
leading term $-ryh^2$ since $x'=-yh+O(1)$. Hence $a'=\Phi$ is a
nontrivial algebraic equation for $h$.

Here is a second way to get the leading balance (6), without the
cleared polynomial. Suppose $w,p,m$ independent and expand over
$m=\infty$. A bounded $h$ bounds the base velocities and hence $h'$,
contradicting the $R$ term. Write $h\sim Bm^b$, $b>0$. Then
$\deg h'\le\max(b,n-b)$. Differentiate the last display and use
$r h''=\Phi-r'h'$. The derivative on the left is
$$
 r(h')^2+(d'-dr'/r)h'+(rh+d)\Phi/r .
$$
On the right $x'$ contributes $-ryh^3$. All terms other than this
and $r(h')^2$ have degree at most $\max(2b,n,b+n-1)$, since
$R$ depends only on $m,w$ and both their velocities have degree
zero. This bound is strictly less than $\max(3b,2n-2b)$ for
$n=1,2,3$. When $2n-2b\ge3b$, $h'\sim-R_n m^{n-b}/(rB)$ with
$R_n=wW_n/2$. Consequently both orders must agree, giving
$b=2n/5$, $B^5=-R_n^2/(r^2y)$. But $V=ip\partial_p$ gives
$VB/B=-x/(5y)$, so the term $hV$ of arclength differentiation
gives $\deg h'=2b>\max(b,n-b)$. This contradiction bounds the
state's transcendence degree by two. In the lane's cleared version
the same two terms have weight $10n$ and the rest have weight
at most $\max(9n,11n-5)$.

For both expansions I checked the coefficient-field condition in
[Kedlaya, introduction](https://arxiv.org/pdf/math/9810142#page=1).
Use the **algebraic closure** of the rational coefficient field in
characteristic zero. A finite algebraic extension embeds after
ramification into Laurent series there. Termwise partials give the
correct derivatives by differentiating the minimal polynomial with
nonzero derivative in the dependent variable. Combining them with the
velocities recovers the given derivation. This needs no continuation
of a real trajectory to infinity.

### 4. Dependence of $m,w$ including the current cancellation

If $m,w$ were independent, §3 makes the state algebraic over them.
Expand in $m$ over $\overline{\mathbb C(r)}$. Bounded $Y$ bounds
$N,p,r/p$ and the velocities of $w,m$. Thus $p$ is a unit and
$p'=i(h-2y)p-w/4$ bounds $h$. Differentiating bounded quantities
then bounds $\Xi$, impossible. Choose $i$ so $N/Y\to i$, and put
$Y\sim D(r)m^\ell$, $\ell>0$. A dot denotes $d/dr$ along the germ.
Here $\dot m=-4Y/(w^2N)$ is bounded, so a dot acts at the highest
degree by coefficient differentiation. Put
$$
 A_*=-16ia=-iNr\ddot Y,\quad
 J_*=16G-8CY+A_*,\quad e=\dot m-4i/w^2\sim 8ir/Y^2 .
$$
Keeping the unshifted variable gives directly
$$
 \dot A_*=64i\Phi/N,\qquad
 \frac{d}{dr}(J_*/w)=-64(\Xi-i\Phi/w)/N+ieA_* .
$$
The polynomial still has degree $n$ and leading coefficient $W_n$.
Expanding at $m=\zeta+i/w$ also gives the lane's (8), since the
second and third Taylor corrections cancel.

Both $A_*,J_*$ have degree at most $2\ell$, while $ieA_*$ is
bounded, so $3\ell\ge n$. Since $\deg(\Phi/N)\le n-1-\ell<2\ell$,
the first equation forces $rDD_{rr}$ constant. If nonzero, there
is no finite pole of $D$ by order comparison. At zero and infinity
the balance for a leading power $r^b$ gives $b=1/2$. A nonzero
constant leading term at zero or a linear one at infinity would
require an impossible $r^{-1}$ or $r^{-2}$ term in $D_{rr}$,
respectively. The other two constant or linear alternatives have
too small a second derivative. Thus $D^2/r$ is regular on the
complete curve and constant. Otherwise $D=s+tr$. The degree
$2\ell$ coefficient of $J_*$ is zero or $st$, respectively. Equality
$3\ell=n$ would give $(J_{*,2\ell}/w)_r=-64W_n/(iD)$, impossible
at $r=\infty$ since only the left side tends to zero. Thus $3\ell>n$
and $st=0$ in the affine case.

* **Affine shapes.** Write $\sigma=-4\lambda-8C,\ \mu=-8C$.
  Completing the product gives
  $B=(\dot Y+\sigma)(Y-r\dot Y+\mu E)+16g-\sigma\mu E$.
  Then $J_*=A_*+B-\mu w\dot Y/4$ and
  $\dot B=(Y-2r\dot Y+\mu E-\sigma r)\ddot Y$.
  The multiplier is asymptotic to $\pm Y$. Thus $B=0$ would
  annihilate $A_*,\ddot Y$ against a nonzero forcing. For
  $s=\deg B$, $A_*$ has degree at most $s$ with coefficient
  $\pm r(B_s)_r$. The $\ddot Y$ and $eA_*$ errors have degrees
  at most $s-\ell,s-2\ell$. The second equation needs $s\ge n-\ell$,
  so the first forces $(r(B_s)_r)_r=0$. There is no algebraic
  primitive of $1/r$ by its residue. Hence $B_s$ is a nonzero
  constant. The second equation requires $s=n-\ell$ and the same
  impossible comparison at infinity. This works also for $s\le0$.
* **Square root.** Take $U=Y^2/r$, $b=\dot U$, $j=N/(iY)$. Then
  $\deg b<2\ell$, $j^2=1-4w^2/U$ and $j\to1$. Direct logarithmic
  differentiation yields
  $$
  A_*=j\left(-U/4+(rb+r^2\dot b)/2-r^2b^2/(4U)\right),\qquad
  \dot Y(Y-r\dot Y)=U/4-r^2b^2/(4U).
  $$
  At positive top degree of $b$, $\dot A_*$ therefore acts by
  $\tfrac12[(r\partial_r+1)^2-1/2]$ on that coefficient.
  It has no rational indicial root at zero. Thus
  $\deg b\le\max(0,n-1-\ell)$. In $J_*$ only
  $(\sigma+\mu)Y/2$ could then supply a positive forcing degree
  $n-\ell$. Matching would need $\ell=n-\ell$ and
  $(\sqrt r/w)_r$ proportional to $W_n/\sqrt r$, impossible at
  infinity. A positive unmatched $Y$ term is likewise impossible.
  Hence $\ell\ge n$, $\sigma+\mu=0$.
  At degree zero $(1-j)U/4$ contributes $w^2/2$ and the unique
  algebraic solution for $b_0$ is $64E-64r/7$ by the same operator
  with right side $4w$. Thus
  $J_{*,0}=16g+w^2/2+32Er-64r^2/7$.
  Its quotient by $w$ has derivative tending to $2/7$, whereas
  $ieA_*\to2$ in the series and the other degree-zero term is absent
  or grows as $\sqrt r$. In particular $16g=-160E^2/7$ cancels
  the double pole at $E$ but cannot affect this contradiction.

This proves algebraic dependence throughout the claimed parameter
range.

### 5. Poles, real directions and closure

On the real mixed arc, $\nu=1/w$ varies and
$(\nu')^2=(4E\nu^2-\nu)/(1+m_\nu^2)$. The denominator is positive.
Adjoin $\nu'$ to $\mathbb C(\nu,m)$ and use the smooth projective
model of this one-variable field
([Stacks, Theorem 53.2.6 and Lemma 53.2.8](https://stacks.math.columbia.edu/tag/0BXX)).
Every state variable is meromorphic there since differentiation is
$d/\omega$ with $\omega=d\nu/\nu'$. I checked [rigidity §4](rigidity.md#L388)
at all orders of this differential.

* Where $\omega$ is regular, take $t=\int\omega$ centered there,
  allowing fractional powers. A pole of $S$ requires order greater
  than two in $\Phi$. For finite nonzero $w$, the logarithmic
  derivative $2x$ has order less than one and energy bounds $y$
  likewise, so $m$ and $\Phi$ are bounded. For $w\sim Wt^{-j}$,
  $j>0$, $m'$ has order at most $\max(1,j/2)-j<1$ and
  $\Phi=O(t^{-j})$. If $j>2$, $S\sim-wy/4$ of order $3j/2$
  violates this bound after two derivatives. For $w\sim Wt^j$,
  $y\sim\delta i j/(2t)$, $m\sim-\delta i\nu$, $\delta=\pm1$.
  Both right sides of (1) are $O(t^{-j})$. For $j>2$,
  $h\sim\delta i(j-1)/t,\ S\sim Eh$ give
  $\mathcal T\sim E[(j-1)^2+(j-1)]\nu/t^2$ including the $-ma$
  term, again impossible after differentiation.
* At a pole of $\omega$, $x$ is bounded and bounded $w$ gives
  bounded $S$. For unbounded $w$, $y^2\sim-w/4,\ S\sim-wy/4$.
  At a simple pole, differentiation preserves positive pole order,
  so $m'\to0$ bounds $m$ and $S''$ exceeds $O(w)$.
* At a pole of order $k>1$, scale a local parameter to power $1-k$
  to get $v'\to1$ at infinity. For $w\sim Wv^j$, $j>0$, one gets
  $h\sim3y$, $G\sim-3w^2/16$. Thus $(G/w)'/w$ and $m'S'/w$
  contribute $-3j/(16v)$ and $+3j/(16v)$ before subtraction,
  respectively, while $Cy'/w=o(1/v)$. This proves (16).
  An unbounded $m$ would force $P(m)$ to dominate $\Xi/w$.
  Bounded $m$ gives $m'=o(v^{-1})$, hence $j>2$.
  Now $\Xi/w=P(m)+O(v^{-j})$ and $3\Phi/w=P_t(m)+O(v^{-j})$.
  The derivative of the first error is $O(v^{-j-1})$ by the
  local expansion, so $(\Xi/w)'-3m'\Phi/w=o(v^{-2})$ regardless
  of root multiplicity. The two coefficients of $v^{-2}$ are
  $3j/8$ and $3(3j/2)(3j/2-1)/8$. Equality requires $j=10/9$.

Thus $S$ has no pole and is constant by compactness. On the mixed
arc $h$ is constant and $2y=h+c\nu$. I get (18) with speed squared
$\nu(4E\nu-1)$. For $p_3\ne0$, $\Phi=0$ puts $(m,\nu)$ on a
circle. Its squared unit tangent component along $m$ is
$(\nu-d)^2/R^2$, where $d$ is the center height. The resulting
polynomial identity at $\nu=0$ forces $d=0$, then a square equal to
a polynomial with a simple zero. For $p_3=0,p_2\ne0$ the tangent
component squared is constant positive and evaluation at zero already
contradicts it. For $p_3=p_2=0$ one would have $p_1=\alpha\nu$
with $p_1\ne0$.

On an interval with $x\ne0$ this leaves $y=0$. Then $\Phi=0$
gives $p_3=\alpha=p_1+2p_2m=0$ and $\mathcal T=g\nu$.
The square in [rigidity, 509–521](rigidity.md#L509) would have
order three at zero for $g\ne0$, while $g=0$ forces $p_2=p_1=0$.
Thus $x=0$ everywhere. A nonzero constant $y$ would make $m$
affine and both polynomial rows identically zero, forcing $P$
constant. This proves local rigidity when $P$ varies.

For constant $P$ periodicity gives $\alpha=S'=0$. On each component
$r>0$, $h$ is constant and $c=w(2y-h)$ is constant. The equations
$x'=-w/4+cy/w,\ y'=-cx/w$ extend through stops since every endpoint
has $x'=-w/4\ne0$ and $y''=-cx'/w$ fixes the next $c$. Endpoints
cannot accumulate by continuity of $x'$ and isolation of a simple
zero. A moving component would therefore give one $c$ around the
period, contradicting the integral of $x'$ since $2y/w=m'$.
The periodic qualification matters. For instance with $E=1$,
$P=g=\alpha=\beta=0$, $w=4\operatorname{sech}^2 l$,
$x=-\tanh l,\ y=0,\ m$ constant solves the abstract system locally.

In the filling, $x=y=0$ means constant positive curvature and constant
torsion $\lambda/2$. The constant vector $\tau T+kL$ paired with the
displacement over the actual circuit gives $\tau$ times its length,
so $\tau=\lambda/2=0$. Now $L$ and $\Gamma+N/k$ are constant, proving
circularity with the given embedded orbit. [X154](../X154/REVIEW.md#L515)
gives actual rotation near the core and the finite-order root theorem
after a uniform rescaling of radius. [X155](../X155/REVIEW.md#L174)
continues the same rotation over the connected regular interval.
These implications do not use numerical closure or a sign test.

## Reproduction and evidence

From the repository root I used the following commands with a fresh
copy of each script. All three outputs matched the tracked transcripts
byte for byte. Elapsed times in order were **1.284 s, 2.279 s, 1.230 s**.

~~~sh
set -eo pipefail
export SW_CORES=8-11 SW_MEM_GB=2 SW_THREADS=1
dir=swarm/X156/review
for file in check_geometry check_rigidity brief/companion; do
  f=$(mktemp "$dir"/rerun.XXXXXXXX.py)
  cp "swarm/X156/$file.py" "$f"
  time swarm/sw run X156 "$f" | cmp - "swarm/X156/$file.txt"
  rm "$f"
done
~~~

I read [check_geometry.py](check_geometry.py),
[check_rigidity.py](check_rigidity.py) and
[brief/companion.py](brief/companion.py). They check polynomial
and rational identities and leading coefficients. The finite controls
check the needed jets. Existence uses X154. The written order
arguments above supply the comparisons that the scripts assume.
A separate [referee calculation](review/independent.py) from displaced
curves, physical covectors and $Y(w)$ passed in **1.931 s** with
[output](review/independent.txt), using the same environment.

~~~sh
time swarm/sw run X156 swarm/X156/review/independent.py | tee swarm/X156/review/independent.txt
~~~

I checked the lane evidence and cited repository inputs with
`git ls-files`. The review and its two supplemental files are left
uncommitted for collection. The proposed entries below rely on the
tracked proofs. No cluster computation is needed.

## Errors and overstatements

* [BRIEF.md, 59–63](BRIEF.md#L59) predates the X155 handoff. A
  regular $A=0$ transition no longer offers a separate escape.
  [result.md, 7–11](result.md#L7) uses the updated conclusion.
* [BRIEF_NOTES.md, 22–24](BRIEF_NOTES.md#L22) and
  [pilot, 6–7](brief/pilot.md#L6) and [104–107](brief/pilot.md#L104) refer to line 909 for the
  trace coefficient. In the reviewed checkout it is
  [strategy.tex, 908](../../rounds/R22/strategy/strategy.tex#L908).
  The value 24 is correct. The old X140 error in (18) described in
  [its review](../X140/REVIEW.md#L157) is also absent from this
  derivation.
* No mathematical correction is needed in the final result or proofs.
  In [rigidity, 382](rigidity.md#L382) cancellation is a possibility
  in the freely parametrized ODE. No equilibrium realizing that
  putative moving balance is asserted.

## Relation to the graph

Proposed text for the merge follows. The R22 inputs are identified by
their reviewed item numbers pending graph IDs.

1. **Two current-dependent moments at zero primitive Hessian. New
   lemma, proved, ACCEPTED.** In the angular filling of Verdicts with
   rank zero and unit core strength, use $w=k^2,x=k'/k$,
   $y=\tau-\lambda/2$, $m=-s_c$, $r=x^2+y^2$, $E=r+w/4$.
   Then $E,\lambda,\gamma=(N/k)\lambda$ are constant on the core
   and $m'=2y/w$ with periodic $m$. In $u=ka_1,v=b_1/k+mu$ write
   $Q=a_4u^4+4b_4u^3v+6c_4u^2v^2+4d_4uv^3+e_4v^4$ for the
   transported quartic, possibly zero. Put
   $(p_0,p_1,p_2,p_3)=3(b_4,c_4,d_4,e_4)/A_0$.
   With $g=2E^2-\lambda^2E/2$, $C=\lambda-\gamma/2$ and
   $S,G,\mathcal T$ as in item 2, both equations there hold with
   $\alpha=V^2\lambda/8,\ \beta=ZV\lambda/8$, the respective
   arclength means of the forcing terms, $V=kL,\ Z=N/k-mV$.
   Evidence [moments (1)–(8)](moments.md), [geometry check](check_geometry.py)
   and [output](check_geometry.txt), Q5 §§2–3. The first equation is
   Q5's corrected item 6. The companion extends the vacuum calculation
   associated with [c6388bb6] and [53423269].
2. **Real rigidity of the two moments. New theorem, proved, ACCEPTED.**
   For smooth real $w>0,x,y,m$ with $w'=2wx,\ m'=2y/w$ and
   $r=x^2+y^2=E-w/4$, $E>0$ constant, let $g,\lambda,C,\alpha,\beta$
   and $p_0,\dots,p_3$ be arbitrary real constants. Set
   $S=xy'-yx'+(E+r)y$,
   $G=g+w^2/16-(x'-2y^2)^2-(y'+2xy)^2-\lambda S$,
   $\mathcal T=G/w-Cy-mS'$. Assume
   $$
   S''=w[p_1+2p_2m+p_3(m^2+w^{-2})]-\alpha,\qquad
   \mathcal T'=w[p_0+2p_1m+p_2(m^2+w^{-2})]-\beta .
   $$
   Then $x=y=0$ on any interval if $(p_1,p_2,p_3)\ne0$, and for
   any coefficients if all data including $m$ are periodic.
   Evidence [rigidity §§1–5](rigidity.md), [algebra check](check_rigidity.py)
   and [output](check_rigidity.txt). This extends the nonconstant
   polynomial and periodic arguments of [379126e2], [409e2084].
   Their fixed-moment specialization takes $g=2E^2$,
   $\lambda=C=\alpha=\beta=0$ and
   $(p_0,p_1,p_2,p_3)=(K_{\rm X62},C_{\rm X62},-d_{FG}/2,-d_{GG}/2)$.
   Other branches of [7e947c5b] stay separate.
3. **Zero primitive Hessian settles the angular filling. New consequence,
   proved, ACCEPTED.** Under Verdicts, vanishing normal Hessian of
   $\Psi$ forces a Euclidean circle and zero axial parallel current.
   One rotation group about the line normal to the circle through its center preserves
   $B$ and every given torus throughout the filling. If the degree-four
   term is nonzero it is $q(a_1^2+b_1^2)^2$, $q\ne0$, in physical
   orthonormal Frenet coordinates, and $\sqrt{\operatorname{sgn}(q)
   (\Psi-\Psi_0)}$ is a smooth definite local label. Evidence items
   1–2, [result.md, 65–84](result.md#L65), X154 items 1–4, X155
   items 2 and 4. The new case beyond Q5 §3c and X154 item 3 is
   $(c_4,d_4,e_4)\ne0$. Include this precise angular case in the
   discussion of [06d4c149]. The Hessian of a supplied label and
   the rank of $(F,B(F))$ in [f362d280] are different tests.

The signed examples are additional checks on X154 item 5 and the
subtractions in item 1. The [pilot](brief/pilot.md) and its
[check](brief/companion.py) and [output](brief/companion.txt)
supply additional necessary tests for item 1, superseded for the
shape question by item 3. No separate graph entries needed.
There is no conflict with [53423269] or [ff4c5d30] in vacuum.
The new theorem does not settle the general area question [5c4e1065],
the crossing test [5120c321] or the shell question [3899a3d5].

## What it answers

The [round aim](../../rounds/R22/aim.md) is [Question 1 with pressure](../../OPEN_QUESTIONS.md#L25).
The brief isolated exactly the missing rank-zero case. It is enough
to force the circle, because X154 supplies a rotational shell and X155
requires only that shell. The previously covered zero quartic includes
higher orders and flat primitives. The present proof includes them
without assuming a finite vanishing order. In particular the simple zero
of relative phase speed with a definite disk is covered.

By [X151 §10](../X151/REVIEW.md#L111) with X153, Q5 and X154–X155,
a definite primitive is also covered if the transported departures
in the polar $\beta$ vanish through degree three. Against these
accepted results, a counterexample needs either rank one or a definite
primitive with a first such departure in degrees one to three on an
initial constant rational plateau of reduced denominator 1, 2 or 3.
A plateau alone is insufficient. This leaves Question 1 open.

## Open questions

* For rank one, can a noncircular closed axis satisfy the disk
  compatibility equations with kernel equal to the Frenet binormal,
  or with kernel transverse to it, allowing a flat residual minimum?
* In the definite case can any of the first three transported degrees
  on those rational plateaus support a noncircular embedded axis
  compatible with the full equations?

## Tools and techniques

The derivative of the shifted product in (12) avoids dividing by a
potentially vanishing constant. Comparing at infinity in (15) keeps
the obstruction when the finite double pole disappears. Differentiating
the polynomial combination in (17) works uniformly at repeated roots.
The displaced-curve calculation in §1 also computes both directional
derivatives at once without off-axis torsion formulas.

## Next steps

Keep the current split between [X157](../X157/BRIEF.md) on rank one
and [X152](../X152/BRIEF.md), [X158](../X158/BRIEF.md) on the
transported modes. No rank-zero numerical closure search is needed.
For the binormal kernel first check whether a combination of the two
next disk rows has its leading shear polynomial paired with its
derivative, as in §5. Test the degree of the remainder after
differentiating that combination. This requires rederiving the trace,
the evolution of $E$ and the shear drift before applying any pole
estimate. The rank-zero $O_3$ orders and unshifted shear equation
have no general rank-one justification.
