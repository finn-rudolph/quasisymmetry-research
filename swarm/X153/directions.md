# Principal directions over generic curvature

**Proposition P (internally checked argument, pending review).**
Use the hypotheses of [the brief](BRIEF.md) on $kG\ne0$ through
level five, allowing arbitrary complex profiles, $n\ne0$.
Write $X=-n\sigma$, $p=P$, $G=p^2+T^2$, $\alpha=DG/(2G)$ and
$\beta=(pDT-TDp)/G$. Let $S$ be the irreducible complex orbit closure.
Suppose $G$ is transcendental over $\mathbb C(k)$. Then
$\dim S=2$. At **every** discrete place of $S$ with $1/G\to0$ and
transcendental residue of $k$, necessarily
$$
 p\to\infty,\quad
 \left(\frac Xp,\frac Tp,\frac\alpha p,\frac\beta p,\frac{D\beta}{p^2}\right)
 \longrightarrow(0,-j,0,2j,-4j),\qquad j=\pm i. \tag{P}
$$
Such a place exists by completing $k,G$ to a transcendence basis,
using the $1/G$-adic valuation and extending to the finite algebraic
extension. In particular $k,p,T$ cannot be algebraically independent,
since then we could prescribe a transcendental residue of $T/p$ by
starting with $k,T/p,p$ in the basis.

The proof starts from [X151's projective reduction](../X151/projective.md).
Its modifications here include a single-row degree bound applicable
even when the norm cancels, and arguments for all special ratios,
including singular projective points. We give the details because
a derivative of a subleading term at a place need not be subleading.

## Compact chart

Choose a largest scale $\rho$ among $X,p,T,\alpha,\beta,\sqrt{D\beta}$
in valuation size. Write
$$
 (x,u,v,a,b,s,c)=(X/\rho,p/\rho,T/\rho,\alpha/\rho,
 \beta/\rho,D\beta/\rho^2,1/\rho),\qquad
 m=1/G,\quad y=k^2,\quad z=nc/y .
$$
There is an algebraic relation $c^2=m(u^2+v^2)$.
The inverse scale tends to zero. Initially treat $\rho$ as a fixed
scale when differentiating. In [compact.py](compact.py) the field
$\delta=D/\rho$ and the equation $R=k^2 Q_3/(G\rho^4)$ are polynomial
in these quantities. This is checked monomial by monomial from
[X151's polar elimination](../X151/polar.py), retaining $m$ as a
variable. The restrictions to $m=c=z=0$ are the quartic $R_0$ and
the principal field $D_0$ of X151 (with $p,T$ there replaced by $u,v$).
Explicitly
$$
 D_0x=x^2,\quad D_0u=au-bv,\quad D_0v=av+bu,\quad
 D_0a=x(u+a)/2+2ua-2a^2,\quad D_0b=s,
$$
$$
 -2D_0s=5vx^2+13vxa-4vb^2+5x^2b+9xub+12xab+5xs+20uab+4us+8as .
$$
The ideal $(m,c,z)$ is invariant. Therefore every $D_0^iR_0$ vanishes
at the leading direction, by taking scaled derivatives *before*
evaluation. This step does not differentiate residues.

Once a nonzero weight-one component has been selected we can instead
use that component as $\rho$. Then on the normalized chart subtract
$\lambda$ times the weighted Euler field on $x,u,v,a,b,s,c,z$,
where $\lambda=D\rho/\rho^2$ and $s$ has weight two, the others one.
Here $\delta y=2(u-x)y$, $\delta m=-2a m$. In this chart take the
algebraic image closure $Z$. It has dimension $\dim S$ and the
polynomial flow preserves it, as in [Lemma H](horizon.md).
The same conclusions on principal directions apply to every point
of $Z$ at $m=c=z=0$ with $y$ a unit. For the starting place $y$
is transcendental, hence a unit. Several arguments below move its
residue to a different point of $Z$.

## Which projective directions occur?

Here and below computations are reproducible from the repository root
```sh
SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_directions.py
```
[Driver](verify_directions.py) · [transcript](verify_directions.txt) ·
[degree calculation](directions.py).

Use $R_0$ and its first nine derivatives alone. Substitute $s=q^2$
after differentiation and cut by $2x+u+3v+5a+13b+7q$.
At each of the primes 65521 and 65519 the resulting standard
homogeneous quotient has dimension one and eventual Hilbert function
16. As in X151, this is a rigorous upper bound on the characteristic
zero Hilbert function, degree by degree, since the generator multiples
are defined over integers localized away from the primes, and matrix
ranks can only drop upon reduction. Multiplication by the cut form
then bounds the characteristic zero Hilbert function **before** the
cut by $16r+O(1)$ at degree $r$, by telescoping. Thus no component
has dimension above two and the total degree of two-dimensional
components is at most 16. This reasoning uses the homogeneous
Hilbert functions, not an assumption that a modular basis lifts.

Here are 16 degrees already, using the families in
[X151's principal check](../X151/principal_check.py). The driver
checks their tangency and the quartic identities directly.
$$
\begin{array}{ll}
 \mathrm V&x=u=v=0,\quad s^2+4a^4=0,\\
 \mathrm A&x=a=0,\quad s=-2ub,\quad (b+2v)^2=2(u^2+v^2),\\
 \mathrm I&v=-ju,\quad b=j(a+2u),\quad s=j(D_0a-4u^2),\quad
 4au+ax+ux=0,\quad j=\pm i .
\end{array}
$$
They are invariant and annihilate $R_0$ before introducing $q$.
The first gives four planes. Each of the three remaining sets is
a degree-four complete intersection in the double cover, generically
reduced since $s$ is generically nonzero and the underlying conic
is smooth. Any other direction must be projectively stationary.
Indeed the homogeneous equations of all orders are invariant, so
a nonstationary direction would sweep a projective curve. Equivalently,
in characteristic zero the derivation preserves radicals and minimal
primes, and at an isolated projective point its projective part is zero.

For stationary directions use $D_0z_i=w_i\lambda z_i$ where $w_i$
is the weight of the corresponding principal coordinate.
At $u=1$ the rational basis with $R_0$ implies
$$
 2b+s=(x+2a)s=(a^2-a)s=(vs+2a+4)s=0.
$$
If $s\ne0$ this gives (I), with $v^2=-1$ from the equation for $v$.
Otherwise $b=0$, $\lambda=a$, and the $x,a$ equations give
$(x,a)=(0,0),(0,2/3),(1,1)$. At $(0,0)$ we get $v^2=1$.
For the last two pairs the quartic forces $v^2=-145/117$ or $0$,
respectively. Use X151's necessary [reduction $N$ of
$C_{43}$](../X151/pole7.py). At fixed curvature its largest weight
with $X$ of weight one and $D^m p,D^m T$ of weight $m+1$ is seven.
At these stationary directions the principal scaled jets are
$m!a^m(1,v)$, by the normalized field applied before evaluation.
Indeed $\lambda=a$ and the principal field on the normalized
coordinates is zero, with the jets independent of the curvature
on this face. [raw_fixed.py](raw_fixed.py) evaluates the weight-seven
part as $-4096(1+v^2)/243$ and $-36v^4-420v^2-384$, respectively.
Both contradict the required zero.
At $u=0,v=1$ the basis gives $s,b,a^2,xa,x^2$,
so only $x=a=b=s=0$ survives. At $u=v=0,x=1$ the basis gives
$s,b,a$. This is precisely the large tilt case of [Lemma L](lifts.md)
at the starting place. At $x=u=v=0$ the quartic already requires
(V). In particular the sole largest component cannot be $s$.

## Angular directions (A)

Take $u=1$. Let $t=v$. On the conic $\delta t=b(1+t^2)$.
If this is nonzero we can work at a generic point of the conic.
Indeed either the initial point already varies on it, or the local
flow on $Z$ gives infinitely many such points, retaining $y$ a unit.
At $m=c=z=0$ the five equations $R,\ldots,\delta^4 R$ have an
invertible Jacobian in $x,a,b,s,z$ at the generic conic point, even
after substituting $c=yz/n,m=c^2/(1+t^2)$. In
[angular.py](angular.py) the $c$ column before substitution on the
conic is exactly $I_2$ times the $b$ column minus twice $I_2$ times
the $s$ column. The other five columns are independent of $y$.
Thus the nonzero determinants checked at $t=1/7$, $b=8/7,-12/7$
suffice even if $y$ depends on $t$. Local uniqueness forces
$z=c=0$ on $Z$ there, impossible. This test also works at $y=0$
in the chart with independent $z$. For $u=0$ and a nonstationary
point of (A) the flow reaches $u\ne0$.

At $t=\pm1,b=0$ the starting place puts the entire $y$-axis of
these fixed directions in $Z$. Use $z$ as above and set $y=0$,
which cuts properly with local dimension at least one. At this
section $m=c=0$. In variables $(x,t,a,b,s,z)$ the five-row
Jacobian has rank four with kernel
$$
 (-4,-t/2,1,0,0,0),\qquad (0,1/2,0,-1/2,1,0).
$$
The linearization on it has eigenvalues $0,-2$, respectively.
If the section has dimension at least two it must contain the
angular conic by the implicit function theorem: four rows already
define a smooth surface containing that conic. If it is a curve,
consider an invariant branch. For $z$ nonzero on the branch
$\delta z/z=2(x-1)-\lambda$ has value $-2$ at the fixed point.
For a parameter of the branch with leading vector at order $r$,
the linear coefficient $\gamma$ of the parameter derivation thus
satisfies $\gamma\operatorname{ord}(z)=-2$. But $r\gamma$
must be an eigenvalue on the kernel, hence $-2$, and the entire
kernel has zero $z$ component. This would require
$\operatorname{ord}(z)>r$, a contradiction. If $z=0$ the section
is principal, so the only possible branch is the angular conic
(the point is off (I) and (V)). In either dimension the generic
Jacobian excludes it. The remaining stationary conic points have
$t^2=-1$ and are part of (I).

## The isolated direction $v=1$, $x=u=a=b=s=0$

Work at a unit $y$ and eliminate $c=yz/n$, $m=c^2/(1+u^2)$.
Use the weights
$$
 [x,u,a]=1,\quad [z,c,b]=2,\quad [s]=3,\quad [m]=4.
$$
The first two equations $R,\delta R$ solve analytically for $b,s$.
Here
$$
 R_2=8b-21x^2-20xu-26xa+32u^2-56ua+64a^2,
 \qquad (\delta s)_2=-5x^2/2-13xa/2-5z.
$$
The next terms of both have degree at least four. The other field
components increase weight by at least one when differentiating a
monomial. Hence $\delta R$ starts at weight three with coefficient
8 on $s$, including the contribution $\partial_s R_4\,(\delta s)_2$,
which has no $s$. The ordinary Jacobian is invertible. The solutions
have weights at least two and three respectively, by substitution or
the implicit function theorem on the weighted scaling. In particular
$b=b_2+O_{\rm wt}(4)$ where $b_2=b-R_2/8$.

Use the reduced field in $x,u,a,z,y$ obtained by this substitution.
If $s_*$ is the solved value, the defect
$f=(\delta s)_{\rm field}-\delta s_*$ must vanish along with all
its derivatives. Its leading part is $(\delta s)_2$, with no degree
three. The leading field on $x,u,a,z$ is
$$
 (x^2-xa+2z,\ -b_2,\ x(u+a)/2+2ua-3a^2+3z/2,\ (2x-2u-a)z).
$$
The rational ideal from the leading defect and six leading derivatives
at $x=1$ is the unit ideal. Thus at the largest size among $x,u,a,\sqrt z$
the $x$ component is zero in the limit. The leading defect gives
the same conclusion for $z$ at its weight. This use of leading
derivatives is legitimate after elimination because the reduced
field raises weight by at least one, including on functions of the
unit $y$. One can equivalently work holomorphically in a neighbourhood
of an ordinary complex point of the residue line, or in power series
with coefficients in $\mathbb C(y)$ at the generic point. The pivots
are constants.

A second comparison has to allow $x$ much smaller than $a,u$.
Let $r$ be a constant scaling variable of the size of the larger of
$u,a$ and write $x=rX,u=rU,a=rA,z=r^2 Z$. Thus $X,Z\to0$,
and $U,A$ have a nonzero joint limit. Use $\widehat\delta=\delta/r$
holding $r$ fixed before evaluation. Track the four sizes
$$
 L=X^2,\qquad P=XA,\qquad Z,\qquad M=r^2.
$$
Modulo their ideal times the vanishing ideal $(X,Z,r)$, the scaled
defect $f/r^2$ is
$$
 -5L/2-13P/2-5Z+M\,(480U^4-1680U^3A+3548U^2A^2-3529UA^3+1688A^4).
$$
Indeed only the weight-four defect at $x=z=0$ is needed. There the
solved weight-three $s_*$ is the derivative of $b_2$ plus $ab_2$
under the leading field, since $(\delta s)_2=0$ there. This gives
the displayed quartic by direct substitution. The leading action
on the comparison is
$$
 \begin{aligned}
 &\widehat\delta U=4U^2-7UA+8A^2,\quad
 \widehat\delta A=2UA-3A^2,\\
 &\widehat\delta L=-2AL,\quad
 \widehat\delta P=(2U-4A)P+2AZ+UL/2,\quad
 \widehat\delta Z=-(2U+A)Z,\quad \widehat\delta M=0.
 \end{aligned}
$$
The first line is read modulo $(X,Z,r)$, the second modulo its
product with $(L,P,Z,M)$. Both ideals are preserved, by these
formulas and $\widehat\delta X=X^2-XA+2Z+O(r^2)$.
This proves the comparison for every finite number of derivatives.

Normalize $(L,P,Z,M)$ by its largest size and take the limit.
If $A=0$ set $U=1$. The first four rows have determinant $-880588800$.
Otherwise set $A=1$, so the limiting $L$ is zero since $L/P=X/A$.
The minors on columns $P,Z,M$ using rows $0,1,i$ for $2\le i\le6$
have constant nonzero gcd in $U$. Both cases contradict the nonzero
normalized vector.

## Isotropic directions (I) with $xu\ne0$

Use $x=1$ and now revert to the notation $y=k^2/G$, $\ell=1/k^2$,
$w=\Pi c y/(n\ell)$ of [Lemma H](horizon.md).
At $y=c=w=0$ the leading direction is exactly (H1), with
$\delta u=-u(1+2u)$, $\delta\ell=2(1-u)\ell$. For $u\ne-1/2$
the quantity $\ell u^2/(1+2u)^3$ is constant under this flow.
The image closure contains the point of (H1) at $u=-1/2,\ell=0$:
from any ordinary point with $u$ moving, the flow sweeps a dense
subset of the corresponding rational curve by the displayed first
integral. If $u=-1/2$ already, varying $\ell$ gives the same conclusion.
This argument also works at any ordinary point on (I) with $y=c=w=0$
and $xu\ne0$, without prescribing transcendental curvature.

The intersection of $Z$ by $\ell=0$ there must have positive dimension.
We claim its only possible invariant curve germ is (H1). At the point
use $u=-1/2+U,v=-j(-1/2+V), a=-1/2+A,b=j(-3/2+B),s=j(-3/2+S)$.
The characteristic polynomial on the boundary is
$$
 (q-1)(q+2)(q+3)(q+6)(4q^3+12q^2-q-12)/4.
$$
By the linear tests of [isopoint.py](isopoint.py), on the tangent
kernel of $R$ and its first six derivatives only eigenvalues $1,-3$
can occur at $y=0$ (meaning zero $y$ tangent component). The rank
on the six remaining variables is four and the two directions are
the (H1) tangent and the $-3$ vector with $U-V\ne0$.
A vector with nonzero $y$ component must have eigenvalue $-2$
if it is an eigenvector, and the residual on the $-2$ eigenvector
normalized by $y=1$ is $(4d+9)/4$.

A positive-dimensional invariant germ here always contains an
invariant curve germ. Intersect successively by $y=0$ and by
$U-V=0$ if necessary, skipping a section that contains the germ
and stopping when dimension one is reached. Both functions have
multiplicative derivatives, and imposing both leaves tangent dimension
at most one by the rank test. Use a reduced irreducible branch.
By the parameter argument of [Lemma L](lifts.md) the positive
leading eigenvalue gives just the (H1) curve. In the negative cases
use $\delta t=-t$. All exponents are integers by the recurrence:
the cubic factor has no rational roots. If $d\ne-9/4$ then $y$
is identically zero since a nonzero $y$ would start at order two
and would have to be leading. At $y=0$ the value of $d$ is immaterial,
so we may set it to $-9/4$ throughout this negative test.

The free slots are $Y=[t^2]y,P=[t^3](U-V),W=[t^6]w$.
The first two conditions are
$$
 7393PY/2484=0,\qquad 72P^2/73-3W/4-7655Y^3/112128=0.
$$
With $P=0,Y=1$ the residual at order eight is nonzero, and
with $P=1,Y=0$ that at order nine is nonzero. With $P=Y=0$
all three slots vanish. This proves the claim. Thus the section
would contain (H1), impossible by the local test at $u=1$ of
[Lemma L](lifts.md).

## Pure vertical directions (V)

If $a\ne0$ use $a=1$, so $s=2j$ and $\delta b=2(b+j)$ at the
principal point. For $b\ne-j$ the flow yields the whole vertical
line at that $y$ in the closure, hence also $b=0$. There the
linearizations of $R,\ldots,\delta^6 R$ in $x,u,v,s-2j$
have rank four. All equations vanish identically when these
four variables and $c,z$ vanish, with arbitrary $m,y,b$.
The normal Jacobian estimate would then give
$\max(|x|,|u|,|v|,|s-2j|)=O(|c|+|z|)$ on nearby ordinary points.
This contradicts $c^2=m(u^2+v^2)$ since $m\to0$ and $y$ stays
a unit. This argument does not need a ratio $v/u$.

At $b=-j$ we may use the boundary classification just obtained.
At $m=0$ and $y$ a unit, every point has $c=z=0$. In a neighbourhood
of this vertical point the only remaining possible principal direction
is the point itself. Indeed all other directions through it are (V)
with $b\ne-j$ or (I) with $xu\ne0$, which have been excluded.
The section $m=0$ therefore consists locally of the $y$-axis for
the place under consideration. In particular $Z$ is a surface.
On the normalization choose a prime divisor over this axis. The
induced derivation on its residue field is zero, since it kills $y$
and that field is finite over $\mathbb C(y)$. A uniformizer has
logarithmic derivative with residue $-2/e$, where $e>0$ is the
order of $m$, by $\delta m=-2m$ and preservation of the divisor
as in Lemma L. On the other hand
$$
 \delta(u\pm jv)=(1\pm jb-\lambda)(u\pm jv),
 \qquad \lambda=-2\text{ on the divisor}.
$$
Both factors are nonzero functions vanishing at the divisor, and
their logarithmic derivative residues are 2 and 4. They cannot be
positive integer multiples of $-2/e$.

If $a=0$ use $b=1$, with $s=x=u=v=0$ in the limit. Set
$I=(x,a,s)$. Modulo $(u,v,c,z)$ the residual belongs to $I^2$,
the field on $x,a,s$ belongs to $I^2$ and the derivatives of $m,y$
belong to $I$. Thus the pure part of $\delta^i R$ belongs to
$I^{2+i}$. At the limiting point the linear part in $u,v$, with
$c=z=0$, starts at $4v$ and cycles by $\delta u=-v,\delta v=u$.
This follows by induction since the pure part has vanishing first
derivatives and the projected limiting point is fixed. Here $c,z$
are smaller than the larger of $u,v$ in valuation size. For large
$i$ of the appropriate parity the corresponding linear term is the
unique leading contribution, impossible. This also covers either
of $u,v$ identically zero.

## Dimension at the remaining point

All remaining directions have $u=1$ and are (P). At $m=0$ near that
point with $y=k^2$ a unit, the only projective families meeting it
are (I) and (A). Away from the point they were excluded above using
the flow, including from ordinary points. Thus the local section
$m=0$ is the $y$-axis, present because the residue is transcendental.
Since this is a proper principal section, $\dim S=\dim Z=2$.
This concludes Proposition P.
