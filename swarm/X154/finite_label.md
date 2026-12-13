# Finite order at a zero-Hessian circular core forces a regular disk

**CLAIM, written proof, internally checked.** Assume the angular
setting of [the brief](BRIEF.md), with a Euclidean circular core.
Suppose the Hessian of the primitive vanishes on the core and the
first nonconstant Taylor degree is finite. Normalize the core radius
to one. After choosing a sign $\sigma$ the primitive has the form
$$
 \boxed{\quad h=\sigma(\Psi-\Psi_0)=v^k,\qquad
 v=\alpha\{(\rho-1)^2+y^2\}+O_3,\quad \alpha>0,\quad k\ge2 .\quad} \tag{84}
$$
Here $y$ is physical height, $\rho$ cylindrical radius and **$v$ is
smooth through the core**. Its regular levels are the given tori.
In particular the leading section is round, a smooth definite label
exists, and there are no open rational plateaus sufficiently close
to the core. This last conclusion is specific to this finite-order
case. In the flux disk the relative speed has a zero of exact order
$k-1$.

The proof below needs only formal rotation from [circle.md](circle.md)
and a bound from the one-circle estimate. We give a second route to
that bound using the actual symmetry result on one branch. No assumption
on the differentiability of the profiles in $\Psi$ at zero is made.

## 1. Leading equation

Put $x=\rho-1$, $r=(x^2+y^2)^{1/2}$. As in
[angular_jet.md §1](angular_jet.md), the leading degree is even
$d=2k\ge4$, the leading homogeneous form $Q(x,y)$ of $h$ is
nonnegative after the sign choice, and $h>0$ and $dh\ne0$ on a
small punctured tube. All its jets along the axis in the cylindrical
frame are independent of longitude by formal rotation. Choose any
unit ray $u$ with $Q(u)>0$, $u_x\ne0$. On the full line the signed
$d$-th root of $h$ is a smooth parameter with positive derivative
at zero. Opposite points with the same $h$ are on the same leaf by
the strictly monotone intersection argument in that reference.

Consequently $A,p$ are smooth even functions of $t=h^{1/d}$ at zero.
By the squeeze in [Q5 §2c](../../rounds/R22/strategy/REVIEW.md)
their $\Psi$ derivatives $A',p'$ are bounded, hence are also smooth
even functions of $t$ by division of their $t$ derivatives by
$\sigma d t^{d-1}$. Use (28) of [angular_jet.md §7](angular_jet.md)
on cones where $Q>0$. Its calculation is local there and uses only
the polynomial lower bound on the gradient, by Euler's identity.
Thus modulo terms flat with all their derivatives on the cones,
$$
 \Delta^*h:=h_{xx}+h_{yy}-h_x/\rho
      =C(t)+(\rho^2-1)E_0(t),\quad
 C=-\sigma(AA'+p'),\qquad E_0=-\sigma p'.
$$
At the two points of the line above the left sides have the same
term of degree $d-2$ in $t$, by even degree and opposite rays.
The values of $\rho^2$ differ to order exactly one. Hence
$$
 E_0=O(t^{d-2}),\qquad C=C_0 t^{d-2}+O(t^d).
$$
The improved remainder uses evenness. Taking the leading term on
every such cone and using continuity gives
$$
               \Delta_{x,y} Q=C_0 Q^{1-1/k}.                  \tag{85}
$$
In fact $C_0>0$ by integrating on the unit circle, since the left
side integrates to $d^2$ times the integral of $Q$.

Raising (85) to the $k$-th power and using coprimality of $k,k-1$
in the polynomial factorization shows $Q=P^k$ for a real homogeneous
quadratic $P$, chosen positive somewhere. It is nonnegative. If $k$
is even, the polynomial identity $\Delta Q=C_0 P^{k-1}$ valid on
$P>0$ would have the wrong sign on $P<0$. If $k$ is odd use $Q\ge0$.
On substituting into (85) we get
$$
 k(k-1)|\nabla P|^2=(C_0-k\Delta P)P.
$$
Every nonzero eigenvalue of the quadratic form is therefore the same.
Either $P=\alpha r^2$ or $P=\alpha \ell^2$ for a unit real linear
form $\ell$ and $\alpha>0$.

## 2. Eliminating the one-direction power, including a tilted one

Suppose $Q=c\ell^d$. On a sequence with
$|\nabla h|=O(a^{d-1})$, $|\nabla^2 h|=O(a^{d-2})$, $a\downarrow0$,
the estimate (39) with [zero_hessian.md §1](zero_hessian.md)
gives $K\cdot\operatorname{curl}K=o(a^{d-2})$ by comparison to each
fitted rotation. This is the only input needed from that file.
Alternatively for $\ell_y\ne0$, (18) of
[angular_jet.md](angular_jet.md) gives actual rotation directly and
this twist is zero. For $\ell_y=0$ use [cylindrical.md](cylindrical.md)
itself, which excludes that case with a lower-order estimate.

Here are the details of the general minimum argument using (39).
Use the lines parallel to $\ell^\sharp$ at transverse distances
tending to zero in a fixed meridian and take interior minima of $h$
along them. As in [cylindrical.md §2](cylindrical.md), at those
points $p_i$ put
$$
              a_i=\max_{0\le j<d}|\nabla^j h(p_i)|^{1/(d-j)} .
$$
The Cartesian rescalings $a_i^{-d}h(p_i+a_i X)$ have on a subsequence
a nonnegative polynomial limit with top $c\ell(X)^d$, at least one
nonzero lower coefficient, and derivative along $\ell^\sharp$ zero
at the origin. The linear form is extended by zero in the longitudinal
direction. At each fixed increment the bounds of the preceding paragraph
hold, $h=O(a_i^d)$, and $n$ is smaller than any fixed power of $a_i$
by (39). In (37) the leading profile coefficient is
$C_0=d(d-1)c^{2/d}$ by (85). Thus the limiting polynomial solves
(38). Its factorization there, in orthonormal coordinates with
$X_1=\ell(X)$, forces exactly $cX_1^d$, a contradiction. This proves
the round alternative without any assumption on the angle of $\ell$.

## 3. The root really is smooth

Now $Q=\alpha^k r^{2k}$, so the cone equation holds in every direction.
The positive root $v=h^{1/k}$ off the core is $r^2$ times a smooth
positive function on the polar cylinder down to $r=0$. It remains
to prove Cartesian smoothness. Evenness in $t$ gives
$$
              \Delta^*h=v^{k-1}\mathcal A(x,v)+O(r^\infty),
            \qquad \mathcal A(0,0)=C_0=4k^2\alpha\ne0,       \tag{86}
$$
where $\mathcal A$ is smooth up to $v=0$ because $v=t^2$.

Here is a formal divisibility argument avoiding any assertion that
an arbitrary positive function with the same leading form has a smooth
root. At a fixed longitude let $H,W$ be the Cartesian Taylor series of
$h,\Delta^*h$ in $S=\mathbb C[[x,y]]$. Embed this ring in
$\mathbb C[z,z^{-1}][[r]]$ by
$x=r(z+z^{-1})/2,\ y=r(z-z^{-1})/(2i)$. This map is injective by
homogeneity. The polar Taylor series $V$ of $v$ belongs to the larger
ring by binomial expansion starting with $\alpha r^2$. Thus
$V^k=H$, and $W=V^{k-1}\widehat{\mathcal A}(x,V)$ there.
The last factor belongs to $S[V]$ since powers of $V$ reduce modulo
$V^k=H$, grouping each residue class into a convergent formal series
in $x,H$. In particular
$$
                  W^k/H^{k-1}=\widehat{\mathcal A}(x,V)^k
$$
lies in the fraction field of $S$ and is integral over $S$. The
power-series ring $S$ is factorial, hence integrally closed, so
this element belongs to $S$ and is a unit by (86). Factorization now
shows $H$ is a $k$-th power in $S$, since every multiplicity is a
multiple of $k$ and units have $k$-th roots by the binomial series.
Choosing the leading coefficient $\alpha$ selects exactly $V$.
In particular each polar Taylor term of $v$ is the restriction of a
homogeneous polynomial in $x,y$.

For the factorization fact here, one can prepare any nonzero series
after extracting the largest power of $x$. Its restriction to $x=0$
is a unit times $y^q$. Recursively in the power of $x$, write the
series as a unit times a monic polynomial of degree $q$ in $y$
reducing to $y^q$ at $x=0$. At each order the new polynomial coefficient
of degree below $q$ is uniquely determined by dividing the residual by
the initial unit modulo $y^q$, then the remaining multiple of $y^q$
gives the new unit coefficient. Uniqueness is multiplicative. Monic
factors over $\mathbb C[[x]]$ also reduce to powers of $y$, so ordinary
polynomial factorization over this discrete valuation ring gives the
assertion. For integral closure, a prime in a reduced denominator
contradicts a monic equation after clearing denominators.

Finally the remainder after polar degree $m$ is $r^{m+1}$ times a
smooth function of $r$, angle and longitude. Each physical transverse
derivative costs at most one power of $r$, uniformly also after any
fixed longitude derivatives. The polynomial Taylor terms thus extend
$v$ smoothly on the original tube. This proves (84).

## 4. Consequences

By [Q5 §4a](../../rounds/R22/strategy/REVIEW.md) the normalized
toroidal flux $\psi$ is a smooth reparametrization of $v$ with
$d\psi/dv>0$ at zero. The speed is
$w=d\Psi/d\psi=\sigma k v^{k-1}/(d\psi/dv)$ in that orientation.
It is strictly monotone on a small punctured interval. Thus the
angular one-form vanishes there by density of irrational leaves.
Both profiles are smooth in $v$ and obey
$$
 p_v,\ A_v=O(v^{2k-2}),\qquad
 A A_v+p_v=-4k^3\alpha v^{2k-2}+O(v^{2k-1})
$$
by (86) and the orders of $C,E_0$. The first implication (84)
applies also when circularity has been obtained from
[Q5 §3c](../../rounds/R22/strategy/REVIEW.md), in particular at finite
order greater than four without assuming a circular core separately.
