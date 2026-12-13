# Selecting a current maximum when the primitive is flat

**CLAIM, internally checked.** This reduction assumes the hypotheses of
[flat_orbit.md](flat_orbit.md), with its conventions. Put
$$
 x=(1/F-1)/2,\qquad J=\langle (\operatorname{curl}B)\cdot B/F\rangle_K .
$$
Here $J$ is a scalar. Use $x$ and another smooth coordinate $y$ on
the action disk, centered at zero. Indeed $\nabla x$ points radially
outward with unit length on the unit core, by force and $\nabla p=0$.
Choose $y$ with vertical differential there, for example by averaging
Euclidean height under the action. We will call the points of maximal
or minimal $x$ on a leaf its support points, allowing multiplicity.

## Statement

If no zero-phase interval occurs, there are support points $P_i$ on
regular leaves with $d_i=|\nabla\Psi(P_i)|>0$, converging to the
core, at which, writing $j_i=|J(P_i)|$, $r_i$ for the width in $x$,
$m_i=d_i+|\nabla^2\Psi(P_i)|$ and $t_i\to\infty$,
$$
  |J|\le 2j_i \text{ on the leaf},\qquad
  0<d_i\le C r_i j_i,\qquad
  |\partial_x J(P_i)|\ge t_i(m_i+j_i/r_i),\quad j_i>0.       \tag{42}
$$
The same bounds with relaxed constants hold on sufficiently close
points of an open arc of critical points of $x$ on their respective
leaves, if such arcs are required. In particular $B H=0$ there,
$H=p+F/2$. The statement makes no smooth shape or bounded eccentricity
assumption on the family at the center.

## Identities for the scalar current

Use a smooth regular leaf parameter $s$ increasing outward off the
center. On each leaf $J$ has the affine form
$$
       J=J_0(s)+J_1(s)x.                                     \tag{43}
$$
Where $d\Psi\ne0$ this is $J=-A'-A p'/F$ by S6 with primes in
$\Psi$. At zero leaves use density. Locally the two coefficients are
smooth in the regular parameter, by evaluating on two smooth transverse
sections with distinct $x$ values. In particular the extremes of
$|J|$ occur among the support points. The ambient identity
$$
 \Delta\Psi=A(J-n)-\nabla p\cdot\nabla\Psi/F
                                  -B\cdot\operatorname{curl}K             \tag{44}
$$
follows by expanding $\operatorname{div}(B\times K)$ and using
$\operatorname{curl} B=(J-n)B+B\times\nabla p/F$. The sign follows
from $(B\times\nabla p)\times B=F\nabla p$.
In particular, for $d=|\nabla\Psi|$, $m=d+|\nabla^2\Psi|$ at a point,
$$
                \Delta\Psi=A J+O(d)+O(m^a)                   \tag{45}
$$
for any fixed $a$, by (39) and $B=(AK+K\times\nabla\Psi)/|K|^2$.
Indeed the fitted rotation has zero pairing with its curl.
The scalar $J$ is flat at the core. The squeeze of S6 gives
$dA,dp$ flat, using $d\Psi$ flat, and the displayed expression
for $B$ then agrees formally with the vacuum circular field.

Write $b_+(s)=\max x$, $b_-(s)=\max(-x)$, $r=b_++b_-$. Both support
distances are positive, continuous and strictly increasing, since the
disk circles enclose the center, are strictly nested and $dx\ne0$.
On compact subintervals of regular labels they and their inverses are
Lipschitz. In a smooth local parameterization of the circles, the
$s$ derivatives of $\pm x$ at their maximizing points are positive
since the gradient there is an outward nonzero multiple of $ds$. They are
uniformly bounded above and below near the compact set of maximizers.
Taking maxima gives the assertion. Denote the maximum of $|J|$ on
the leaf by $j(r)$. Then $j(r)=O(r^a)$ for every fixed $a$. Indeed
the two opposite intersections in the line $y=0$ have $|x|\le r$,
and by flatness the secant of $J(x,0)$ between them has slope
$O(r^a)$ by the mean value theorem. Now use (43) on the whole leaf.

## Slope bound at either support point

With constants uniform close to the center,
$$
           |\nabla\Psi|\le C\int_0^r j(q)\,dq
                    \quad\text{at every support point}.      \tag{46}
$$
For the proof fix either side and put $b=\pm x$ positive on this
side, $b(s)=\max(\pm x)$, using $r=r(b)$ on this family. On any
component of $d\Psi\ne0$ choose a sign $\sigma$ so that the continuous
function $f(b)=\sigma\Psi(s(b))$ is increasing. Locally at each support
point $(b,y_*)$, $\sigma\Psi(b',y')\ge f(b')$, since the first possible
leaf with that horizontal coordinate has label $s(b')$. Thus the
smooth function of $b'$ with $y'=y_*$ touches from above at $b$.
Its slope is positive and equals $|\partial_x\Psi|$ at the point.

For any smooth test $P$ touching $f$ from below, its slope agrees
with that upper slope, and $\sigma\Psi-P(b)$ has a disk minimum.
If $P''>0$ the disk Hessian of $\sigma\Psi$ is positive semidefinite
and dominates $P'' db^2$. In disk variables the Euclidean Laplacian
is the trace against a uniformly positive matrix plus a bounded
first-order term (one can evaluate at a fixed longitude). The ambient
Hessian norm is bounded by the disk Hessian norm and gradient times
a constant. Hence (45) with $a=2$ and absorption on a small tube give
$$
                    P''\le C j(r(b))+C P'.                  \tag{47}
$$
This holds also if $P''\le0$. It is enough to use $C^2$ tests.

For clarity, subtract a solution $G$ of
$G''-C G'=C j(r(b))$ with derivative zero at the left endpoint $b_0$
of the component. In the coordinate with derivative $e^{C b}$ the
function $f-G$ is concave by (47). Otherwise a chord above it
somewhere, perturbed by a small strictly convex quadratic and shifted
to touch from below at an interior point, contradicts (47).
Its right slope at $b_0$ is zero. At a regular left endpoint the
actual primitive gradient vanishes and the inverse support map is
locally Lipschitz. At the core use $|\Psi-\Psi_0|=O(b^a)$ on the
leaf by its intersection with the corresponding horizontal ray
$0<\pm x\le b$. Thus every touching upper slope of $f$ is at most
$G'$, also at corners by the one-sided slopes of a concave function.
Since $db\le dr$ as positive Stieltjes measures, this proves (46).
On the omitted zero leaves the bound holds directly.

## Integral control even when the trace is small

Let $M_\pm(r)$ be the maximum of $m=d+|\nabla^2\Psi|$ over all
support points on the indicated side of the leaf, including the
longitudinal circles. These functions are measurable by compactness
and upper semicontinuity. For every small $r_*$ we have
$$
       \int_0^{r_*} M_\pm(r)\,db_\pm(r)
                 \le C\int_0^{r_*} j(r)\,dr .                \tag{47a}
$$
Indeed on a component as in (47) the increasing function $f$
is locally semiconcave by the coordinate change above. At almost
every $b$ it has a second-order expansion with coefficient $f''$
(in one dimension the one-sided slopes of a concave function are
monotone, hence differentiable almost everywhere). The quadratic
Taylor polynomial with $f''$ replaced by $f''-\delta$ touches from
below for every $\delta>0$. Consequently the least eigenvalue of
the disk Hessian of $\sigma\Psi$ is at least $-(f'')_-$ at every
such support point. Taking its positive-metric trace as in (47)
and absorbing the quadratic error in (45) gives
$$
           M_\pm\le C\{j+f'+(f'')_-\}.
$$
The integral of $(f'')_-$ on the component, also truncated at $r_*$,
is at most that of $(f'')_+$. The derivative starts at zero, remains
nonnegative, and its singular variation is nonpositive by concavity
in the changed coordinate after the smooth subtraction. Equivalently
integrate the distributional second derivative on compact subintervals
and pass to the endpoint slopes. Bound the positive part by (47) at
almost every point and $f'$ by (46). Sum over components and use
$db_\pm\le dr$. On the zero set of the phase speed the omitted Hessian
vanishes except possibly at isolated zeros, since on the punctured
disk $\Psi$ is a smooth function of the regular label. This proves
(47a). The negative second derivatives matter because at a sharp
support point the trace need not control the full Hessian pointwise.

## The maximizing sequence

The function $j$ cannot vanish on a whole initial interval since
(46) would force $d\Psi=0$ on all those leaves. For each large $t$
maximize $j(r)/r^t$ on a sufficiently short fixed interval, including
the zero limit at the left. Its positive maximum occurs at $r_*$ tending
to zero as $t\to\infty$, by comparison to smaller fixed positive values.
Put $J_*(r)=\max_{q\le r}j(q)$. On $0<r\le r_*$,
$J_*(r)\le j(r_*)(r/r_*)^t$. Thus
$$
 \int_0^{r_*}\left(\frac{J_*(r)}r+
        M_+(r)b_+'(r)+M_-(r)b_-'(r)\right)dr
       \le \left(\frac1t+\frac{C r_*}{t+1}\right) j(r_*)
$$
by (47a). The running maximum is locally Lipschitz on the punctured
interval by (43), and its derivative integrates to $j(r_*)$ by the
zero limit at the left. Hence on a set of positive measure its
derivative exceeds $\sqrt t$ times the integrand. Choose a point
of such increase where all four signed values of $J$ at the two
support distances, both distances and $s(r)$ are differentiable. There
$J_*=j>0$. We can also require $d\Psi\ne0$, since on nonisolated
zero leaves $m=0$ and hence $J=0$ by (45).

Choose an active signed support value. Its derivative equals $J_*'$
by touching. At differentiability the derivative of the support
distance is the parameter derivative of $\pm x$ at every maximizer,
again by touching. At a support point $dJ$ is proportional to $dx$,
by (43) and $ds$ proportional to $dx$. Thus
$J_*'=|\partial_x J|\,db_\pm/dr$ on the chosen side.
Because $0<db_\pm/dr\le1$ we get (42) with $t_i=\sqrt{t}$.
Here (46) gives $d_i\le C r_i j_i$ since $J_*(r_i)=j_i$.

When a smooth critical arc is wanted, a support point on a nonzero
leaf is an isolated extremum of finite order in a leaf circle.
Indeed magnetic time is a local regular parameter on that circle,
and $F$ is analytic in that time by [S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L624)
and nonconstant. In an arbitrarily small interval around the extremum
the derivative along the leaf has opposite endpoint signs, persisting
on an open interval of labels. Locally in that strip the critical
set has a smooth graph over some open subinterval. One elementary
justification is to restrict to a smaller closed strip still with
opposite endpoint signs. Each zero is of finite order in the circle
variable. For each order $k$ the zeros of precisely that order have
countably many implicit-function charts for the $(k-1)$-st derivative
in that variable. Restrict each graph to countably many compact
subintervals and the closed condition that the first $k-1$ lower
derivatives and the function vanish. The projections of these
closed subsets cover the interval, so one contains an open interval
by the Baire theorem. This gives the asserted graph. The bound on
$|J|$ and the inequalities in (42) with relaxed constants persist by
choosing the strip sufficiently small. At such critical points the
tangent plane to the lifted graph excludes $L$ near the
axis because $L H=0$, $dH$ is a nonzero multiple of $dx$ there, and $x$
on the graph has nonzero derivative in the label. In particular
$B H=0$ on the graph because $B$ is tangent to every leaf.
