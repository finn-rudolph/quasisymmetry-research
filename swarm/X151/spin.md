# No algebraic poles of bounded tilt and divergent spin

**Theorem J.** On a real moving algebraic germ through level 6 of
[the brief](BRIEF.md), no place of its complex continuation over
$k=\infty$ has both bounded tilt and divergent spin. This is a local
exclusion of the resulting algebraic germ. It requires neither
periodicity nor a symmetry. In particular, it applies to any
intrinsically periodic solution on such a germ. The only use of level
6 is to exclude simultaneous bounded tilt, speed and spin by
[X87](../X87/result.md). The new calculation uses just levels through 5.

Evidence is a written argument with exact internal checks.
The proof forces a quadratic in a sinusoid by comparing two simple
poles and then uses small polynomial resultants. It does not assume that arclength
differentiation is regular on the compact normalization.

## Local restrictions

Use the notation of [Theorem H](infinity.md) and
[Theorem I](affine.md), with $D=d/ds$, $n=\nu$, $I=I_2$,
$K=k^2$, $x=-n\sigma$, $L=Dk/k$, $p=x+L$, $T=\tau-I+n/K$,
$G=p^2+T^2$, $\Delta=b_{02}-b_{20}$, $B=b_{11}$,
$d=2-4b_{20}+2b_{02}-\mathrm{pp}$. Also set
$W=In$, $H=j_2/n$.
At a pole in the title the leading values from Theorem H are
$$
 x\to Jn,\qquad L\to Jnr,\qquad T\sim t_0 k,\qquad
 J^2=-1,\quad g=t_0^2\ne0,\quad
 \Delta=\tfrac12+r+JB+(1+4r)g.
$$
Use $z=t_0/(nk)$, $x=Jn X$, $p=Jn V$, $T=g U/(nz)$,
so $X_0=U_0=1$, $V_0=1+r$. The exact recursions are
$$
 D=-Jn(V-X)z\,d/dz,\qquad
 -(V-X)zX'=X^2-1+n^4z^4/g^2-2zU .
$$
The rows $Q,C,M,N$ of Theorems E and H and the residual obtained
from $C_{42}$ like $N$ by [these multipliers](drop42.txt), here
called $A_{42}$, have maximum weights $2,3,2,4,6$ for $k$ of
weight one, $1/k$ minus one, all $T$ jets one, and all $p$ jets
and $x$ zero. We count orders after multiplication by $z$ to
these respective powers.

Here is the indicial check, including the exceptional exponents
needed for the argument. A first noninteger power $z^R$ contributes
to that order by the variation of the maximum weight terms.
Riccati gives $(2+rR)X_R=0$ and this coefficient is nonzero in
the ranges used below. For the two remaining columns $V_R,U_R$,
use the $2\times2$ minors pairing $Q$ with each of $C,M,N$.
One can work at $k=1$ with $T$ amplitude $t_0$, perturbing by
$Jn V_R k^{-R}$ and $t_0 U_R k^{1-R}$ respectively. A further
derivative of a leading monomial $a k^j$ with variation
$b k^{j-R}$ gives amplitudes $Jnrja$ and
$Jn(r(j-R)b+j a V_R)$.

For the minor calculation write $I=W/n$. At $X_R=0$ the rows
$Q,C,M,N$ have overall scales $n^2,n^2t_0,n^2,n^3$ respectively.
The minors with $Q$ lose all dependence on $W$ and the other
profiles after these scales are removed. This justifies setting
the scale factors to one while retaining $g$ symbolically after
reducing $t_0^2=g$. See [the chart check](series_check.txt).

* For $(r,g)=(-2/3,-1),(-7/16,1/32)$ respectively, the first
  two minors have gcd $2R-9,7R-48$ up to nonzero scalars. Thus
  integer lifts through order 2, respectively 3, suffice.
* For $r=-1$, remove $R-3$ from all three minors. Pair the first
  with each of the other two by resultant in $g$. The gcd in $R$
  is proportional to
  $R(R-4)^2(R-2)(R-1)(2R-3)^2(5R-3)(4R^2-8R+7)$.
  For $0<R<2$ the only possible nonintegers are $3/5$ at $g=-1$
  and $3/2$ at $g=-1/4$, by the minor gcds in $g$ at these values.
  At $3/5$ the two perturbations are proportional to $(6,5)$.
  There is no intermediate noninteger power below $6/5$, by
  the same test since interactions start at $6/5$. Normalize the
  nonzero perturbation to $(6,5)$ when computing its quadratic
  contribution at $6/5$. There is no source at this order other
  than this contribution and the linear variation at $6/5$.
  $B=0$ follows from $\Delta$ and $c_{03}=c_{21}$ from $M_0$
  by reality. With unknowns $V_{6/5},U_{6/5}$ divided by the
  corresponding squared perturbation scale, $Q,C$ give
  $2U_{6/5}-5V_{6/5}=255$ and $U_{6/5}=-585/4$. Now $M$ at
  this order is $224$, impossible.

In particular all cases have integer order one. At $r=-1$,
Riccati gives $X_1=2$ and at order two $V_1=U_1=:P$.
A possible $3/2$ correction does not affect this, since $X_{3/2}=0$.
The order-zero $M$ equation is
$$
 c_{30}=J(c_{03}-c_{21})+c_{12}+(58g^2+8g+1)/6.
$$
Use this value in $Q,C,M,N$ at order one. Successive equations give
$$
\begin{aligned}
 d&=3JB+(g+1/2)P-(19g+1)/2,\\
 4H&=(2g+1)(2Pg-P-g+1),\\
 72 b_{20}&=-36JB-162Pg^2-111Pg-3P-72Wg-72W+59g^2+70g+35,\\
 0&=(2g+1)(2Pg-P-g+1).
\end{aligned}
$$
Thus $H=0$. If $g\ne-1/2$, then $g\ne1/2$ and
$P=(g-1)/(2g-1)$. The expression for $d$ is
$3JB-9g-1/2-1/(2(2g-1))$. Writing $g=a+Jb$ with real $a,b$,
$\Delta$ gives $B=3b$ and the imaginary coefficient of $d$ is
$b/|2g-1|^2$. Hence $b=B=0$. At $g=-1/2$ we also have $B=0$
and the equation for $b_{20}$ fixes $P$ uniquely over the reals.
In all cases $c_{03}=c_{21}$.

For the two other speed ratios, $\Delta$ already implies $B=0$,
and reality of $c_{30}$ again gives $c_{03}=c_{21}$.
For $r=-7/16$, $c_{30}-c_{12}=1849/16384$. The first three
rows Riccati, $Q,C$ determine $X_1,V_1,U_1$, after which $M,N$
fix $b_{20},H$. At order two use Riccati, $Q,C$ for the jets.
At order three the combination
$$
 [z^3]\big(z^6 A_{42}+(2g^2/n)z^2 Q\big)
       =10395/(16777216 n)
$$
is already nonzero, independently of the third jets. This excludes
$r=-7/16$. At $r=-2/3$ the same order-one procedure gives
$$
\begin{aligned}
 c_{30}-c_{12}&=7/2,\qquad H=0,\qquad
 b_{20}=-(70W+160d-932)/196,\\
 X_1&=3/2,\quad U_1=(28W+35d-172)/56,\quad
 V_1=(28U_1-63d+459)/126 .
\end{aligned}
$$
The order-two jets are unique and real by the Riccati, $Q,C$ pivots.
Here and throughout, real coefficients in the $z$ chart do not
assert a real place.


Return to $r=-1$. The first fractional power $3/2$, possible
only at $g=-1/4$, now has $P=5/6$. At order $3/2$ the rows $M,N$
are proportional to $U_{3/2}-2V_{3/2}$. Normalize a nonzero variation
to $U_{3/2}=1$, $V_{3/2}=1/2$ and divide the equations at $5/2$
by the same scale. Only the integer order-one terms can interact
with this variation there, so no order-two solution is needed.
Riccati, $Q,C$ successively give
$$
 X_{5/2}=-2,\qquad U_{5/2}=-9/4,\qquad V_{5/2}=(288W+19)/72 .
$$
But $M,N$ give $144W-59=432W+623=0$, impossible. Thus in the two
surviving cases all three series have only integer powers through
order two.

## Why every infinity now has the same type

Use X87's bounded-pole exclusion. Two different bounded-tilt,
divergent-spin types cannot coexist. Indeed the formulas for $\Delta$
would give $g=-2/3$ at $r=-1$, where $c_{30}-c_{12}$ differs
from $7/2$ by $2/27$. For each fixed $r$ the profiles fix $g$.

At a fast pole the required $d$ and $c_{30}-c_{12}$ are
$$
 12\Delta+7,\qquad -d^2/120-d/10+13/40
$$
because the spin pole requires $H=0$. At a linear tilt pole the
following table gives the corresponding values, with $E=\Delta$.
The second column is from Theorem H, the last from the order-zero
$M$ equation of Theorem I with the appropriate spin.
The pole with divergent spin and linear tilt uses
$U_0^2=(29/16)/Y^2-4$ in that theorem's chart.

| $Y^2$ | $d$ | $c_{30}-c_{12}$ |
|---|---|---|
| $-1/9$ | $8-80/9$ | $(324 E^2+234E+79)/162$ |
| $5/583$ | $8+400/583$ | $(4078668 E^2-6817602 E+7244253)/2039334$ |
| $-3711/57904$ | $177/4$ | $(173712 E^2-1834833 E+10436082)/86856$ |

For $r=-1$, substitute $E=-1/2-3g$, the spin values of $d$
and $c_{30}-c_{12}$, clearing the denominator $2g-1$ in the
generic case. The two numerators for each proposed partner have
constant gcd, including the fast partner. At $g=-1/2$ one has
$d=17/4$, inconsistent already. For $r=-2/3$, $E=3/2$ and
the partner shifts differ from $7/2$ by
$-653/60,296/81,-157136/339889,5180459/57904$, in this order.
Thus every infinity has the same $r,g$ and the same first coefficients.
All are real constants except the choice of $J$ and possibly $t_0$.

## Global pole comparison fixes even the resonant jet

Set
$$
 \delta=D/n,\quad A=Kx/n,\quad f=K(1+x^2/n^2)+1/K,\quad
 R=K\{p-(1+r)x\}/n,\quad E_0=Kxp+nT .
$$
By Theorems H and D all these functions, and $G$, have no poles
at finite curvature. In particular, at $K=0$ one has
$x=Jn/K+s$, $q=p-JT=o(1)$, $s$ regular, so
$$
 f=2Js/n+K(1+s^2/n^2),\qquad E_0=Jn q+Ksp .
$$
The sign here is chosen locally at the zero.

At infinity $X_1=2/(r+2)$ from Riccati. Thus $f=-2g X_1/(n^2 z)+O(1)$.
The two functions $G-gK$ and $E_0+(1+r)n^2K$ have at most simple
poles in $z$. Their ratios of leading coefficients to that of $f$
are common across all poles. Subtract the corresponding multiples of
$f$. The results are constant by compactness. In particular
$$
 G=gK+\lambda f+\mu,\qquad E_0=-(1+r)n^2 K+\alpha f+\beta
 \tag{J1}
$$
for real constants, since the identities hold on a real moving arc.

For $r=-1$, $\lambda=-gP/2$ and $\alpha=n^2(P-1)/4$.
If the order-two coefficients at two poles differ by
$(\Delta X,\Delta V,\Delta U)$, the constant terms of (J1) give
$$
 \Delta V=(P-1)\Delta X/2,\qquad \Delta U=P\Delta X/2 .
$$
Then the order-two $Q,C$ differences are $\Delta X$ times
$$
 g^2(4P-9)/3,\qquad g^2(54Pg+5P-88g-7)/(8n).
$$
They have no common zero for either $P=(g-1)/(2g-1)$ or $g=-1/2$.
So $X_2,V_2,U_2$ are common. They are real by conjugation
of the algebraic continuation of the real arc, using $\bar J,\bar t_0$
at the conjugate place. For $r=-2/3$ this was already established.
In this argument a conjugate pole can be taken on the same
normalization, since the ideal of all relations of a real arc is
stable under conjugation.

Hence the constant term $f_0$ of $f$ in $z$ is real and common,
and the only negative power of $f-f_0$ is the one displayed above.
The first neglected power after the constant is at least one.
Indeed for $r=-1$ there is no noninteger power between 2 and 3
by the same indicial test, and for $r=-2/3$ the minor gcd gives the
same conclusion. Thus
$$
 K=a(f-f_0)^2+b,\qquad a=\frac{n^2(r+2)^2}{16g}
 \tag{J2}
$$
by compactness, for some real $b$.

We also need that $\delta f$ has no poles over finite curvature.
Over finite nonzero $K$ this follows from Riccati and $DK=2KL$.
Over zero, write $\ell=\lim KT/n$. If $\ell\ne0$, Theorem D gives
$q=O(K)$, hence $Ds=s^2+n^2+2Jn q/K$ is bounded. If $\ell=0$,
then $G=O(K)$ by Theorem D. When $\lambda\ne0$, (J1) gives
$f-f(0)=O(K)$ and $D=L k\,d/dk$ with $L=O(1/K)$ suffices.
When $\lambda=0$ one has $G=gK$ identically. In that case, at
such a zero $p+JT$ has nonzero limit by the bilinear test at
exponent sum two in [Theorem F](norm_cone.md), so again $q=O(K)$.
This proves the required regularity.

The leading coefficients in $z$ now give
$$
 R=\tfrac12 v\,\delta f,\qquad
 v=-\frac{(r+2)V_1-2(1+r)}{2r}.
 \tag{J3}
$$
In fact the difference is constant after matching the pole, and its
constant term at infinity is purely imaginary since $X,V,U$ through
order two are real and $J$ is imaginary. On the real arc it is real,
so it vanishes. This argument allows $v=0$.


## A quadratic in a sinusoid

Since $\delta K/2=r A+R$, (J2) and (J3) yield
$$
 r A=a(f-f_*)\delta f,\qquad f_*=f_0+v/(2a),\qquad
 A^2=K(f-K)-1 .
$$
The right side of the last identity, viewed as a quartic polynomial
in $f$, has a double root at $f_*$. Indeed $f$ takes this finite
value on the compact normalization, $K$ is then finite and
$\delta f$ is regular there. Write $w=K(f_*)$. The root and derivative
conditions give
$$
 w\ne0,\qquad f_*=w+1/w,\qquad v=w^2/(w^2-1).
$$
In particular $w^2=1$ is impossible, and $v<0$ or $v>1$ since
$w$ is real. Set $m=a(1/w-w)\ne0$. Then
$a w=-v m$ and $a^2=m^2 v(v-1)$.
The coordinate $t=a(f-f_*)+v$ is nonconstant. Define
$\zeta=\delta t/r$. Expanding the above quartic gives
$$
 \zeta^2=t(1-t)+m,\qquad
 K=D_0/a,\qquad D_0=t(t-v)-vm=(1-v)t^2-v\zeta^2 .
 \tag{J4}
$$
This is the claimed sinusoid, with $\delta\zeta=r(1-2t)/2$.
In particular $m>-1/4$ on any real moving arc. Since the sign of $a$
is that of $g$, positivity of $K$ implies
$$
 g>0\ \Rightarrow\ v<0,\qquad g<0\ \Rightarrow\ v>1 .
$$

## Rejection on the sinusoid

For explicit verification use
$$
 A=(t-v)\zeta/a,\quad af=t-v+(1-2v)m,\quad
 x/n=A/K,\quad p/n=\{(1+r)(t-v)+rv/2\}\zeta/D_0,
$$
$$
 T/n=(\delta A-f)/2+1/K-A\,\delta K/(2K).
$$
The last formula is Riccati written in terms of $A$.
The table of substitutions follows, with $c=n^2/a=16g/(r+2)^2$
and $\Delta$ as above. Take $I=W/n$, $B=0$,
$\mathrm{pp}=2-2b_{20}+2\Delta-d$.
Use $D=n\delta$ for the jets.

1. $r=-1$, $P=2v$. Use the displayed order-one formulas for
   $b_{20},d$ with $B=0$, for each of
   $g=(2v-1)/(4v-1)$ and $g=-1/2$. In the first case $4v=1$
   contradicts $(2g-1)P=g-1$. Here $2v=1$ is impossible as well.
2. $r=-2/3$, $g=-1$. Here (J3) and $V_1$ give
   $W=(91d+252v-620)/28$. Use the displayed $b_{20}$ for this $r$.

The exact pullback in [spin_pull.py](spin_pull.py) uses the original
$Q_2$ polynomial on free jets. It substitutes $n^2=ac$ and
$a^2=m^2v(v-1)$ and cancels powers of $D_0$. The remaining numerator
is polynomial in $t$, with no odd power of $\zeta$. All coefficients
must vanish. Only nonzero numerical factors and powers of
$m,v,v-1$ and in the first generic branch $2v-1,4v-1$ are removed.

For $r=-2/3$ it has degree three. Its leading equation is
$-21d+28mv-14m-28v+132=0$. Eliminate $d$ with this equation by
three pairwise resultants. Call them $L_2,L_1,L_0$ in descending
coefficient order. The two resultants of $L_2$ with $L_1,L_0$
in $m$ have constant gcd in $v$.

For $r=-1$ there are three coefficients $Q_2^*,Q_1^*,Q_0^*$.
Here is a rational elimination using two more differential consequences.
Use $C,M$ of [Lemma E](pole_edges.md) with $H=0$ and
$c_{30}=c_{12}+(58g^2+8g+1)/6$. Write the three pullbacks as
$$
 Q=D_0^{-1} Q^*(t),\qquad
 C=\frac{n}{ac D_0^2} C^*(t),\qquad
 M=\frac{1}{c D_0^4} M^*(t).
$$
The powers of $D_0$ are harmless since $K$ is nonconstant. The
degrees in $t$ are $2,5,8$ respectively. Take the equations
$C_5^*=C_4^*=M_8^*=0$, where subscripts extract coefficients.
These are affine linear in $c_{12},n I_4$. Thus their augmented
$3\times 3$ determinant $J_*$ vanishes, even if the rank drops.
Only $m,W,v$ remain. Clear the same invertible factors as above.

Put $[a,b]=\operatorname{Res}_m(a,b)$ and
$F(a,b)=\operatorname{Res}_W([a,Q_0^*],[a,b])$, clearing the
invertible factors at each step. In the order
$$
 F(Q_2^*,Q_1^*),\quad F(Q_2^*,J_*),\quad F(Q_1^*,Q_2^*)
$$
the successive gcd degrees in $v$ are $24,4,0$ for the generic
branch and $20,8,0$ for $g=-1/2$. This is impossible. The four
input polynomials and degrees of the resultants are given in
[the direct check](spin_finish.txt). No leading coefficient of a
polynomial in $m$ or $W$ is assumed nonzero at a solution.
This finishes Theorem J.

### Alternative using $Q$ alone at $r=-1$

Pair the first with each of the other two by resultant in $m$
and take the resultant of these in $W$. Do the same with
$Q_1^*$ as the first polynomial. Take the gcd in $v$. This
construction does not divide by any leading coefficient.

* For $g=(2v-1)/(4v-1)$, necessarily $g>0$ since $v<0$ or $v>1$.
  The gcd has degree 20 and no negative real root by exact root
  count. This contradicts (J4).
* For $g=-1/2$ the gcd is $(192v-95)^2$ times a degree-ten
  polynomial. Its only root $v>1$ lies in
  $(1.03728271198,1.03728271199)$ by exact isolation.
  In the corresponding number field reduce the two resultants
  in $m$ formed from $Q_2^*$. The pseudo-remainder of the quartic
  by the quadratic in $W$ is linear, hence fixes $W$.
  $Q_2^*$ is linear in $m$ and now fixes $m$. Both pivots have
  inverses modulo the degree-ten polynomial. Termwise rational
  bounds on this interval give $-16<m<-15$, contradicting
  $\zeta^2=t(1-t)+m$ on a real arc.

This gives the same contradiction using only $Q$ for this last step.

## Reproduction

Run from the root
```sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/spin_cert.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/spin_finish.py
```
[Script](spin_cert.py) and [transcript](spin_cert.txt). The script
reconstructs all rows from X87 via [pole7.py](pole7.py).
It uses [spin_ind.py](spin_ind.py) and [spin_res.py](spin_res.py)
for initial variations, [spin_series.py](spin_series.py) for the
integer lifts, [spin_frac.py](spin_frac.py) and
[spin_half.py](spin_half.py) for the two fractional branches, and
[spin_three.py](spin_three.py) for the third-order obstruction.
The [mixed checks](spin_mix.py) also print some unused comparisons
with the already excluded $-7/16$ case. The last stage uses
[spin_quad.py](spin_quad.py) for parameters, [spin_pull.py](spin_pull.py)
for actual substitutions, [spin_qc.py](spin_qc.py) and
[spin_kill.py](spin_kill.py) for the resultants and
[spin_real.py](spin_real.py) for the optional real root check.
[spin_finish.py](spin_finish.py) reconstructs $Q,C,M$ and performs
the rational elimination at $r=-1$. Neither uses precomputed data in scratch.

