# Varying the pivot forces an algebraic plane profile

**CLAIM for review.** In the setting of [pivot §1](pivot.md) take
an arbitrary congruent trace on the transverse angular torus of a
planar-line filling. If its common profile is **not contained in
any real algebraic plane curve**, the trace and the analytic field
have a rotation symmetry preserving that torus. Thus this includes
an arbitrary translated pivot and arbitrary varying body rate in
that profile class.

Here is a proof using the first normal jet and the proportional
case already proved. If the pivot is fixed, [pivot.md](pivot.md)
applies even to algebraic curves. Also [tilt.md](tilt.md) covers
proportional normal displacements. Thus we can assume that there
is an interval with $g\ne0$ and infinitely many distinct projective
classes of the affine function $h=g+\beta\cdot q$. Indeed if
each connected component with $g\ne0$ had fixed class, none could
meet a boundary point with $g=0$ by continuity and $\beta\ne0$.
Throughout that interval $b=J(g\delta-w\beta)\ne0$, since
$\delta,\beta$ are independent by the rank of the normal map.

## 1. A rational identity

Use [pivot (1)–(2)](pivot.md). On a real arc of $r'\ne0$ put
$$
        q=r e,\qquad Z=r/r',\qquad \Phi=v/r'=(Z-G)/h .
$$
All $\Phi$ span a space of dimension at most five there.
A nontrivial constant linear dependence among six with distinct
classes of $h$ gives a rational expression for $Z$ in $q$.
In fact $\sum c_j/h_j$ cannot vanish identically as a rational
function of two variables, since each line $h_j=0$ has a private
pole. By the hypothesis on the profile the same is true along
any open arc of the orbit after meromorphic continuation on the
real circle. Write this rational function as $Z=P/Q$ with relatively
prime real polynomials. We use $Z$ for the rational extension too.

Write $q=(x,y)$ for independent plane variables and $r^2=x^2+y^2$
in rational formulas. The vector $V$ of pivot.md is
$(q-Jq/Z)/r^2$. Along the curve differentiation in $\theta$
multiplied by $Z$ is
$$
        {\cal D}=q\cdot\nabla+Z\,Jq\cdot\nabla .
$$
Equation (2) of pivot.md therefore gives the rational identity
$$
 {\cal D}\left(\frac{Z-G}{h}\right)=
 -(1+Z^2)\left[\lambda Z+\frac{b\cdot(q Z-Jq)}{r^2}\right]
                    -d r^2 Z^3 .                                  \tag{1}
$$
It holds in the full plane function field, by nonalgebraicity
and equality on the given arc.

## 2. A real direction and a line of zeros

Consider the order of the rational function $Z$ at the origin
in a generic radial direction. If this order $m$ is negative,
the left side of (1) has order at least $2m$ since $h(0)\ne0$
and the differential operators $q\cdot\nabla,Jq\cdot\nabla$
preserve the order bound. But on the right the leading term
$-Z^3 b\cdot q/r^2$ has order $3m-1$. If $m>0$ the left side
is bounded whereas $b\cdot Jq/r^2$ is of order $-1$.
Consequently $m=0$. Denote the leading homogeneous part by $Z_0$.
Cancellation of order $-1$ on the right requires
$$
                         Z_0=b\cdot Jq/(b\cdot q)
$$
as $1+Z_0^2$ does not vanish identically over the reals. Thus
all $b$ on the interval have the same direction. Choose axes so
$b=(B,0)$, $B\ne0$, and write $h=g+a x+c y$. Now $Z_0=-y/x$ and
$G=(w/g)h-B y/g$. Thus the left side of (1) is
$\mathcal D((Z+B y/g)/h)$.

In fact $Z(x,0)=0$ as a univariate rational identity. For details
expand $Z$ as a power series in $x$ with coefficients rational
in $u=y/x$. Its constant term is $-u$. All the coefficients are
regular at $u=0$ and vanish there. To check this, multiply (1)
by $x$ and use
$$
 q\cdot\nabla=x\partial_x,\qquad
 Jq\cdot\nabla=-u x\partial_x+(1+u^2)\partial_u .
$$
The only term without a factor $x$ is
$-(1+Z^2)B(Z+u)/(1+u^2)$. Its derivative in $Z$ at $Z=-u$
is $-B$. This determines every next coefficient from earlier
ones by operations regular at $u=0$. With the earlier coefficients
vanishing there, evaluation gives zero for the next one as well:
the $u$ derivative in $\mathcal D$ is multiplied by $Z$ and
$(Z+B y/g)/h$ vanishes there to the known orders.
Evaluating $Q Z=P$ in this formal expansion at $u=0$ now gives
$P(x,0)=0$ and $Q(x,0)$ is not identically zero by coprimality.

## 3. Two real base points

The profile crosses this axis at two distinct points
$(x_i,0)$, $x_i\ne0$, by strict star-shapedness. At both
$P=Q=0$. Indeed otherwise $Z$ would vanish there along the
curve while $r/r'$ is nonzero or has a pole. And all our $h$
are nonzero there by (1) of pivot.md, since if $h=0$ then
$G=(w/g)h-B y/g$ would vanish too.

Any polynomial relation in $Z$ with coefficients regular rational
functions of $x,y$ at either point has every coefficient zero at
that point. To see this clear denominators nonzero there. In the
polynomial ring in three variables $x,y,z$ the resulting polynomial
is divisible by $Q z-P$, by division over the fraction field and
primitivity (Gauss's lemma). This proves the assertion.

Solve (1) for $\mathcal D Z$. The right side is polynomial in
$Z$ with coefficients regular at both points. Subtract the
polynomials from two choices of the line parameter. By the
preceding observation their coefficients at each point must agree.
In detail, on $y=0$ the polynomial for $\mathcal D Z$ evaluated
at a formal $z$ is
$$
    - (B/g)x z + z\frac{a x+c x z}{h}
       -h(1+z^2)(\lambda+B/x)z-h d x^2 z^3 .
$$
In particular $c x_i/(g+a x_i)$ is independent of the parameter
for both $i$. If any $c\ne0$, these two values determine $g/c,a/c$,
contrary to the varying projective class. So $c=0$ throughout.

## 4. Parallel affine lines cannot vary either

Now $h=g+a x$ ranges over infinitely many classes, and
$$
                  \Phi+w/g=(Z+B y/g)/h .
$$
These rational functions span a finite-dimensional space, by
nonalgebraicity and the corresponding statement on the curve.
Thus their denominators after reduction all divide one common
polynomial, by taking a basis. For all but finitely many of the
distinct $h$, this forces $P+B y Q/g$ to vanish identically
on $x=-g/a$. Hence $Z/y$ is independent of $y$ on infinitely
many vertical lines where it is defined. Taking its $y$ derivative
and clearing denominators proves that $Z=F(x)y$ for a rational $F$.

In (1) the left side is now polynomial in $y$ over the field of
rational functions of $x$, since $(Z+B y/g)/h$ is linear in $y$.
The term with denominator $x^2+y^2$ on the right must cancel,
so
$$
                 (1-x^2 F^2)(1+x F)=0
$$
by evaluation at $y^2=-x^2$. The leading term at the origin
gives $F=-1/x$. But $Z=-y/x$ has no base points on the nonzero
$x$ axis. This contradiction proves the claim.

In this proof the algebraic exception refers only to the common
**shape** in its Euclidean plane. No algebraicity in time, section
labels or spatial field components was assumed.

