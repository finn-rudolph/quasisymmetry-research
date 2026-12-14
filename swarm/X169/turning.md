# A plane foliation near one torus suffices, even with turning planes

**CLAIM for review.** This is a different, shorter rigidity proof than
[planes.md](planes.md). It uses a QS torus, only needs a plane foliation
near it, and does not assume the planes parallel. The classification
in planes.md *without* a QS hypothesis is a separate result.

## 1. Statement

In the analytic MHD filling of the brief allow a continuous symmetry.
Suppose on a neighborhood of one nonconstant angular QS torus there is
a real-valued smooth submersion $z$ constant on field lines, with its
level sheets lying in planes. For precision it suffices that for some
smooth $n(z)$ unit and $l(z)$ the neighborhood satisfies
$$
                       n(z)\cdot x=l(z).                            \tag{1}
$$
The planes need only be locally disjoint at the points used, and the
height has no prescribed relation to the supplied torus label. Then
the torus is resonant and $B=c\nabla\phi$ in a fixed rigid frame on
the whole connected solid, $c\ne0$. All the supplied tori are preserved
by that rotation. In particular no pair in the question exists under
this hypothesis at even one of its levels.

For the resonant part it is enough that (1) hold near **one closed
orbit** of the torus with $dz$ vanishing on both tangent directions
to the torus there. For the transverse part one does not need
foliation of the neighborhood if the lines on the torus are planar
and their planes have zero first variation at one member of the
family, as made precise below. No assumption about torsion on the
other tori is being deduced from angular QS.

## 2. Moving plane coordinates

On the range of the height choose an orthonormal frame $e_1,e_2$
of $n^\perp$ by parallel transport, meaning its derivatives are
parallel to $n$. Choose $c(z)$ in the plane with $c'$ parallel to $n$
by solving $c'=(l'-n'\cdot c)n$. Use
$$
       x=c(z)+e_1(z)q_1+e_2(z)q_2,\qquad
       x_z=b(q,z)n(z),\qquad b=l'-n'\cdot x.
$$
The factor $b$ is affine in $q$ and never zero by differentiating
(1) in space. In these orthogonal coordinates write $B=\sum e_i V_i$
and $H=p+|B|^2/2$. The physical flow time is denoted by $t$.
Since $z$ is constant along trajectories,
$$
    q_t=V,\qquad q_{tt}=\nabla_q H,\qquad
    H_z=0,\qquad \operatorname{div}_q(b V)=0 .                       \tag{2}
$$
Indeed $(B\cdot\nabla)B=\nabla H$ lies in the plane and the
volume Jacobian is $|b|$. These are local identities, so the
projection $q$ need not separate different sheets. In particular
on a family of orbits parameterized by $s$,
$$
            q_{tt}\cdot q_s=\partial_s H .
$$
This last identity also holds for planar curves with their planes
depending on $s$ directly, by transporting a frame as above along
$s$: the omitted part of $x_s$ is perpendicular to the acceleration.

The field orbits on the selected torus are closed. In fact the
Boozer coframe gives a straight direction after change of time.
Density would make $z$ constant there and put a compact torus in a
plane. Equivalently for planar trajectories density by itself is
impossible. Thus the slope is rational and one has a smooth
circle of lines.

## 3. A signed area obstruction in the transverse case

On a transverse angular QS torus take $t$ to be flow time starting
from a fixed value of the Boozer phase $M\vartheta_B-N\varphi_B$,
and $s$ along that initial phase circle. This gives periodic $s,t$
coordinates on a finite cover of the torus. Indeed the phase travels
at a nonzero constant times $|B|^2$ and the direction is rational,
so all lines have the same return time. Along the cover
$$
       |q_t|^2=f(t),\qquad q_t\cdot q_s=K,\qquad
                         q_{tt}\cdot q_s=0                         \tag{3}
$$
with $K$ constant: the first two are the speed and the evaluation
of the constant Boozer covector on the fixed linear $s$ direction.
The change to flow time is the same on every line. The last follows
from (2) since $p$ is constant on the torus. Here $f$ is nonconstant
analytic as a function of time by analyticity of the field.

At an extremal height $s_0$ we have $z'(s_0)=0$, so $q_t,q_s$
are independent for every $t$ there by immersion. In the more
general version with planes depending directly on $s$, the required
hypothesis is $n'(s_0)=0$, $l'(s_0)=0$, with the same consequence.
If $K=0$, (3) at $s_0$ would give $q_{tt}$ parallel to $q_t$
for all time, impossible for a regular closed plane curve.
So $q_s$ is nonzero everywhere.

Whenever $f'(t)\ne0$, we have $q_{tt}\cdot q_t\ne0$, hence
$\det(q_s,q_t)\ne0$ for **all** $s$ by (3). Its sign then agrees
with the sign at $s_0$, which is independent of $t$. By density of
those times the determinant has a single weak sign on the entire
cover, strict on a nonempty open set. But its time integral is
$$
           \frac{d}{ds}\frac12\int\det(q,q_t)\,dt
$$
by periodic integration by parts. The signed area is periodic in $s$,
a contradiction. In the directly varying plane version, take a
double cover to orient the plane field if necessary. A transported
frame and origin may return up to a direct rigid motion of the
coordinate plane, which leaves this signed area unchanged.

For completeness a smooth family of planes for planar closed regular
orbits is intrinsic locally, since three noncollinear points choose
the plane and remain noncollinear on nearby curves. Orientation may
also be fixed by the signed area vector of a simple closed curve.

## 4. Resonance selects circles

Now let $|B|=u(s)>0$ be constant on each line. Use $s$ varying
transversely to the lines near $s_0$ as above. On each projected
curve with unit normal $N$ and signed curvature $\kappa$ in that
normal direction,
$$
       q_{tt}=u^2\kappa N,\qquad
       u^2\kappa N\cdot q_s=u u'.                                \tag{4}
$$
One can also use a normalized time circle for evaluating the normal
component of $q_s$, since a change of time gauge adds only a tangent
vector. At $s_0$ immersion in the plane gives $N\cdot q_s\ne0$
at every point. Nonzero curvature somewhere in that loop implies
$u'(s_0)\ne0$, so in fact the curvature never vanishes there. The
curve is simple, as a one-turn orbit in one plane.

Use (2) in a collar of that projected loop. There $H$ is a function
of $q$ alone: the height is free in a small interval about its value
on the compact loop. Also $H=p_S+u(s)^2/2$ on the projected curves,
where $p_S$ is the selected pressure, and $\nabla H\ne0$ there.
The family projects diffeomorphically onto a small planar band after
restriction to a short $s$ interval, by immersion and compact
embeddedness of the central loop. Hence on that band the projected
velocity field of the family is
$$
             V_* = \pm \sqrt{2(H-p_S)}\,J\nabla H/|\nabla H| .
$$
At $s_0$ it agrees to **first derivatives in the plane** with
$V(\cdot,z(s_0))$: differentiating $V(q,z(s(q)))$ the extra term
has factor $z'(s_0)=0$. So $\operatorname{div}_q(b V_*)=0$ on that
loop by (2). It follows that $b/|\nabla H|$ is constant along the
loop, since $\operatorname{div}(J\nabla H)=0$. Using (4), the
signed curvature is therefore a nonzero constant times the affine
function $b(q,z(s_0))$.

For a simple closed plane curve with $\kappa=C b$, integrate the
curvature vector over arclength. It has zero integral, whereas
$\int b N\,d\ell$ equals, up to sign, enclosed area times
$\nabla_q b$ by the divergence theorem. Thus $b$ is constant in
$q$ there and the loop is a circle.

Nearby loops must be concentric circles. Here are details since
the height can be stationary only on the original loop. Parametrize
the nearby strictly convex curves by outward normal angle $\theta$,
and let $L(s,\theta)$ be the support function relative to the fixed
coordinate origin. Their radius of curvature is $L+L_{\theta\theta}$,
as follows by differentiating $q=L N+L_\theta JN$ with $N$ the
outward normal. In that convention $\kappa=-1/(L+L_{\theta\theta})$.
Equation (4) gives
$$
                    L_s=-(u'/u)(L+L_{\theta\theta}).
$$
Every Fourier coefficient of order $j$ therefore solves the scalar
ODE $L_j'=(j^2-1)(u'/u)L_j$. At $s_0$ the coefficients of order
$|j|\ge2$ vanish and they stay zero. The first harmonics, giving
the centre, are constant, and radius times speed is constant.
Consequently on an open region in the product
$$
                     H=p_S+C_0/r^2,\qquad C_0>0,
$$
where $r$ is plane distance to that fixed centre.

## 5. From this band to a rotation

At any initial point of the band the physical trajectory at first
lies in the fixed plane of that point. For distance to its fixed
physical centre (at the initial height) we have
$$
             \tfrac12\frac{d^2}{dt^2}r^2
               =|B|^2+q_{\rm rel}\cdot\nabla_q H=2(p_S-p).
$$
Both sides continue to all flow times by real analyticity along the
trajectory, using the ordinary three-dimensional squared distance to
the **fixed** point on the left. No analytic dependence of the height
or the moving frames is needed. The trajectory is complete and bounded
on its supplied invariant torus or the axis. Since pressure is constant
along it, the quadratic expression must be constant. Thus $p=p_S$
and $B$ is tangent to the concentric circles throughout the band.
Its speed is $\sqrt{2 C_0}/r$, hence $V$ is an azimuthal vacuum in
the plane coordinates. Now $\operatorname{div}_q(b V)=0$ forces
the affine function $b$ to be constant in $q$ on an open set at each
nearby height. This makes $n'=0$ and the planes parallel there.
The physical field is $c\nabla\phi$ on a nonempty open set.
Analytic continuation and nonvanishing give the global conclusion
as in [planes §5](planes.md).
