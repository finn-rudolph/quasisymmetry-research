# Projecting both transported pairs

Continue the [zero-shift calculation](zero_shift.md). Use the
notation of [Proposition I](early.md). In particular
$\delta=rD,\ \lambda=a-bt,\ Y=K/G,\ r=1/p,\ \ell=1/K$,
$r^2=\ell Y(1-t^2)$ and $h=1/\xi$. Put
$\Lambda=X/n+I$. We need coordinates which remain regular at
$\Lambda=0$ even if $C_+=rY A_+/h$ and $J_{2,+}=r^3Y D_+/h^2$
have poles. Retain only
$$
 F=j\Lambda C_+,\quad B=\ell C_+,\quad
 U=\Lambda J_{2,+},\quad V=j\ell J_{2,+}
$$
besides $X,h,r,\ell,Y,t,a,b,s$. The decaying terms are regular
without any projection. The field on the four products is
$$
\begin{aligned}
 \delta F&=(2-rX-2a-\lambda)F+(2t-jnr\ell)B,\\
 \delta B&=(-2a-\lambda+Inr)B,\\
 \delta U&=(2-rX-2a-3\lambda+Inr)U-(2t-jnr\ell)V,\\
 \delta V&=(-2a-3\lambda+2Inr)V .
\end{aligned}
$$
These follow by [the regular Riccati](../X159/chart.md).
Use the exact common-clock equations
$$
 BU+FV=0,\qquad rV=j(D_+/A_+^2)(1-t^2)B^2.
$$
The unforced part of the chart is unchanged, as is the argument
for [the differentiated quintic](../X159/chart.md#the-second-boundary-row)
once its regularity is checked. Thus on $r=\ell=h=0$ use
$$
 R=0,\qquad H=(\delta+2a+5\lambda)N=0 .
$$
Here $N$ omits the direct cubic source and has the same scaling
as in I. In fact $N=0$ if the third harmonic is absent, since
the direct index-one forcing after scaling is a constant times
$r^4 B$ plus a decaying term. If that harmonic is present,
$r^2 N$ equals a nonzero multiple of $(1-t^2)^2B^3$ plus terms
vanishing on the section. Thus on any curve with $B$ nonzero
and $t$ varying, **both** the quadratic and the index-three
cubic must be absent, so $V=U=N=0$.

## The projected rows

Relative to X153 at $x=W=0$ the changes to the five base equations
on this section are
$$
 \begin{aligned}
 \delta a&\text{ gains } -B/4,\\
 \delta s&\text{ gains } V/2+B(3ta/4-tY/16-b/4).
 \end{aligned}
$$
The quartic gains
$$
\begin{aligned}
 &2U+(8t-2b)V+F(\Omega-tB/4)+(1-2t^2)B^2/4\\
 &\quad+B\{17t^2a+10t^2-6tab+tbY/4-tb-2ts+2a^2+aY/4\\
 &\hspace{105pt}{}-12a+4b^2+10+Y(t^2-1)\Gamma\},\\
 &\Gamma=b_{02}-b_{20}+I b_{11}+13/4,\qquad
 \Omega=t^2 bY/4-ta^2-taY/4+tb^2-2ab+2b-s .
\end{aligned}
$$
The full field, $R,N$ are the eleven lines starting with
**form** in [shift.txt](shift.txt) for the restricted system,
in order $Y,t,a,b,s,U,V,F,B,R,N$, with letters
$y,v,a,b,s,u,z,c,m$ for the coordinates and $H$ for $\Gamma$.
In particular the profile only enters $N$ by adding
$2(\lambda-2)/15$ times the profile term of $R$.
The computation [shift.py](shift.py) verifies both signs
$I=\pm j$, agreement with [X159](../X159/chart.md) at $B=F=0$,
and with I at $B=V=0$.

For regularity of the original terms use the bounded $X$
substitution of I and the signed weight bounds of X153, with
the changed field. For the first changes
[shift_full.py](shift_full.py) uses the same raw lift as
[first_chart.py](first_chart.py), retaining $X=n(\Lambda-I)$
and putting
$$
 C=C_++rY A_-h,\qquad D_*=-I(C_+-rY A_-h).
$$
In each monomial after collection replace as many pairs
$\Lambda C_+$ by $-j F$ as possible. For the remaining $C_+$
factors use $\ell C_+=B$, creating enough powers of $\ell$
from $r^2=\ell Y(1-t^2)$ first. This suffices term by term.
See [full check](shift_full.txt). The quadratic changes are
regular by the explicit formulas in [X159's chart](../X159/chart.md).

For $N$ the contribution omitting all the direct oscillator
terms is recomputed by the normalized derivative jets
$(\delta+i\lambda)$ on the preceding normalized jet, starting
from $1,-jt$. At generic $t$, take the top weight seven with
$k^2/p^2=Y(1-t^2)$ and divide by $1-t^2$ exactly. Near
$t=1$ the same answer holds by regularity from the signed
bounds, which use only the regular field and the norm equation.
The direct quadratic contribution uses (5) of X159 before the
indirect jet changes. For the direct first correction, the
groups of [first_n.txt](first_n.txt) are now interpreted as
coefficients of $C_+^i r^d\ell^l$. The groups with
$(i,d,l)=(1,0,0),(1,1,0)$ have a factor $\Lambda$
already as polynomials in the free jets with the growing phase.
This is checked before substituting the field. In other groups
use $r^2$ as above. The decaying first phase contributes regular
factors $rY A_-h$, including in the two quadratic-in-first
groups which already have two factors of $\ell$. This proves
the required regularity, including for the differentiated row.

## Direct check from the complex disk

There is an alternative check of all four projected rows including
the regularity of $N$. [shift_audit.py](shift_audit.py) uses
[X160's complex exporter](../X160/review/disk.py) and the
certificates there for the four reduced representatives. It
does not use the lift or derivative code of this lane. See
[transcript](shift_audit.txt).

Start with the substitution in [the scale proof](zero_scale.md#coordinates)
but keep its $u$ independent of the growing amplitude. Use
$v=Ku^2$ and $z=K\Lambda/j$, and keep $A=u a_+/K$ free in
place of 2. Substitute the two original velocity jets directly
as $u^{-i-1}(P_i,-j(P_i-vQ_i))$. Form the four normalized rows
as Laurent polynomials in $u,v$. This also checks regularity
at the singular scale. Now omit the direct cubic and put
$u=r$, so $v=Y(1-t^2)$, $A=B/Y$ and $f=-V/Y$ for the
scaled quadratic $f$. Each $Q_i$ has only the denominator
$Y(1+t)$ since $r^{i+1}D^i(p-jT)$ is divisible by $1-t$.
This follows also from $D\log(p-jT)=\alpha-j\beta$.

To count powers correctly use independent decaying terms.
Thus the scaled decaying first term is a constant times
$h r^3/v$, and the decaying quadratic a constant times
$h^2 r^5/v$. In a monomial write $r^i v^k z^d$ for the
remaining powers after this conversion, $g$ for the number
of growing factors $A,f$ and $q$ for the number of $Q_i$.
Multiply all rows by $Y$. For every monomial of every row,
including all 5268 in the last, the check gives
$$
 i\ \ge\ 2\max(0,-k,q+g-1-k,d-g).
$$
Replace that many pairs of $r$ by $\ell v$ where the number
of pairs is the maximum on the right. All exponents of $Y,v$
are now nonnegative and $z$ combines with $B,V,\ell$ as
$-F,U,\Lambda/j$. This proves regularity near $t=1$ without
dividing by $Y$ or either projected amplitude.

On the section at $X=-In$, take generic $z$ and set $u=0$,
$F=-zB,\ U=zV$. Substitution of the field in the eleven
**form** lines, with $\delta z=2(z-t)$, gives exactly $0,0,R,N$
after multiplication by $Y$. This verifies the identities on
the full projected section by regularity. Indeed $BU+FV=0$
defines an irreducible hypersurface with the indicated dense
parametrization, and no other relation between $B,V$ was used.
The pivots of the first two rows for the field are nonzero
by [the original polar solve](first.txt).

## Positive curves on a surface

Use the reduced irreducible algebraic image surface in the
displayed coordinates. The argument of
[the positive quotient](projection.md#a-necessary-positive-series)
requires only the field in a local ring at a fixed point and
a nonzero regular function vanishing there with positive
logarithmic rate. Such a function is $Y$ at $P$ or $D_*$ and
$t-1$ at each of the other starting points below. Use the
argument with all powers of that function. The positive
quotient of the completed local ring has positive dimension,
and after reduction $\ell=0$ by its negative rate. Thus
$r=0$ and $X,h$ are fixed. The section of this surface by
$\ell=0$ has dimension one since $\ell$ is nonzero in the
field. So the positive quotient gives an invariant algebraic
curve with a positive formal branch. This works even at a
point of a family of equilibria.

Here is detail on the last assertion without an integrality
assumption on the eigenvalues. Choose an irreducible branch of
the reduced quotient. It has dimension one, since it is a
quotient of the completed section and that section is a curve.
The derivation preserves each minimal prime by characteristic
zero. On the normalization of the branch its formal vector
field vanishes at the origin. Indeed preservation of the
maximal ideal and a function of least positive order force
that vanishing. On the initial coefficient of an element of
order $j$ it acts by $j$ times its linear coefficient.
The coefficient has positive real part by positivity on the
cotangent space, using the least-order elements. It can be
formally linearized by integrating after subtracting the
logarithmic pole. In particular the branch is nonstationary
and is dense on an invariant algebraic curve of the section.
Any vanishing coordinate with a nonpositive real logarithmic
rate must vanish identically on it. In the cases using power
series tests one can equivalently use the positive grading
in [the proof of I](first_curves.md). The allowed eigenvalues
there are positive integers, and the free entries occur at
the listed resonances.

## Departures with B=0

Write $P,B_\nu,E_*,D_*$ for the points of
[I](early.md#from-u-to-four-fixed-point-types) and
[its angular calculation](first_curves.md#what-remains-on-g)
with $B=V=0$. In this paragraph $B_\nu$ and $B$ are different
objects. Also use $Q_*$ of [the constant-angle argument](zero_stationary.md).
At $B_\nu,E_*,D_*,Q_*$ the rate of $B$ is nonpositive,
so $B=0$ on every positive departure. At $P$ consider just
departures with this property.

Suppose first $V=0$ as well. Then the field and rows are
those of I except that we only have $R,H$ even for $Y\ne0$,
and we do not impose $YU=0$. For $P$ the $Y$ slot zero was
already treated with exactly these assumptions. At nonzero
$Y$ slot, normalized to one, use the notation
$x,v,w,f,u_4,z_0,l$ of [the earlier test](first_curves.md#exact-coefficient-tests).
The following are ideal memberships over $\mathbb Q$ through
order twelve in the residuals with $H$ alone besides $R$.

|condition|members|
|---|---|
|none|$v^3z_0,\ v^3(l+16v),\ u_4^3$|
|$v=0$|$(xz_0)^4,\ (z_0(2f-3z_0))^4,\ u_4^4$|
|$v=0,\ w=-1/16$|$(lf)^3,\ (l(2x+1))^3,\ u_4^3$|

At $B_2$ the defect at order four is now
$-515([z]F)^4/129024$. At $B_3$ the basis at $[z]Y=1$
is again $[z]F-12,[z^3]t$. See [shift_p0.py](shift_p0.py),
[exact output](shift_p0.txt). The spectra were already checked
with $H$ in [first_cert.txt](first_cert.txt).
Consequently the graph and angle arguments of
[first_curves.md](first_curves.md#from-the-slots-to-graphs)
apply without modification until a pole of $F$. In particular
$E_*$ has no positive tangent, and $B_1$ with any $F$ has the
old line to the fast point since the rate of $V$ is negative
there. At $D_*$ both $B,V$ have rate zero. In this surface
case the fast point is impossible by (3) of I itself since
$X=-In$. The [reciprocal arguments](zero_reciprocal.md)
below cover the poles of $F$.

### A nonzero V

If $B=0$ and $V$ is not identically zero, then $F=0$ by
$BU+FV=0$. In addition $N=0$. Indeed if the third harmonic
is present, $BN$ on the section equals a **nonzero** constant
times $V^2$. Both direct products have factor
$\ell^2r^6Y^2\xi^4$, and contributions from lower harmonics
and the decaying sign vanish. Thus this harmonic would be
impossible. Without it $N=0$ as above.

This leaves the seven-variable calculation of
[X159 S](../X159/section.md) with $N$ in place of the
differentiated row. We give a separate check using the
polynomials from the present projection, so no verdict on that
lemma is needed. Coordinates are $Y,t,a,b,s,U,V$ in that order.
The spectra and exact defects are in
[shift_v.py](shift_v.py), [output](shift_v.txt).

* At $Q_*$ the allowed characteristic polynomial is $m+2$.
  At $B_2$ there is just one positive weight, one. Normalizing
  $[z]V=1$ gives the nonzero defect $203/1920$.
  At $B_3$ the positive weights are $2,4,6$ with slots
  $[z]Y,[z^2]V,[z^3]t$ at rate two. Normalizing $[z^2]V=1$
  gives the unit ideal over $\mathbb Q$ through order seven.
  The indicated $V$ slots have to be nonzero by its homogeneous
  equation. At $E_*, B_1$ with $F$ nonzero, the product equation
  already excludes $V$. At $B_1,D_*$ the rate of $V$ is
  nonpositive.
* At $P$ the positive weights are $2,2,4,4,6$. With
  $\delta z=2z$ take $x=[z]s,\ y=[z]Y,\ v=[z^2]t,\
  w=[z^2]a,\ d=[z^3]V$. Use the target suggested by
  [X159](../X159/membership.py). In the unused equations
  through order twelve we have
  $$
                         d^4(y^3+54d)=0 .
  $$
  For this membership form all monomial multiples of weight
  15 with weights $(1,1,2,2,3)$. Each of two pivot primes
  selects 459 columns of a $489\times815$ matrix. The solve is
  over $\mathbb Q$, and in each case the product with the
  original polynomials is checked exactly. Since $d\ne0$,
  normalization gives $y=1,d=-1/54$. The rational basis on
  that patch is $3x+2,v,16w+1$.

The series at $P$ is uniquely realized on
$$
 t=1,\quad a=-Y/4,\quad b=2+Y/12,\quad
 s=\delta b+(a-b)b,\quad U=V=-Y^3/54,\quad
 \delta Y=2(1+Y/4)Y .
$$
These are X159's formulas and the substitution is checked
again in the same script. Since $Y$ varies, at $Y=-4$ this
curve reaches $Q_*$, already excluded.

This proves the required exclusions with $B=0$ and, in
particular, excludes $B_\nu,E_*,D_*,Q_*$ unconditionally.
If $P$ occurs, any remaining positive departure must have
nonzero $B$ and is covered by [the moving-angle proof](zero_angle.md)
or [the constant-angle proof](zero_stationary.md).
