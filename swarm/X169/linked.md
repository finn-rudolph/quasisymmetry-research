# A transverse angular torus among planar field lines

**CLAIM for review.** In the analytic MHD filling of [planar.md](planar.md)
with individually planar field lines, a transverse angular QS torus
is impossible in **vacuum**. Together with the resonant theorem there,
this gives rotation $B=c\nabla\phi$ from just one QS level for the
whole planar-line vacuum class. In general MHD the following proof
also gives restrictions without assuming pressure monotone or current
parallel. The only transverse possibility has linking transform
$\iota=\pm1$ and QA helicity. The two-dimensional map of oriented
orbit planes to their unit normals must have rank two throughout the
enclosed solid. Moreover there is no such torus if the current
**vanishes on it**. For the latter statement only the torus, not the
whole volume, needs to be current free.

## 1. Line coordinates and a winding

By [planar §1](planar.md) all the orbits are closed and form smooth
circle families on regular tori. Their primitive homology class is
constant along the nested levels and they make one turn around the
axis. To check the last point near the axis, project to its plane.
The planes of nearby lines tend uniformly to the axis plane:
along any converging sequence of initial points one can follow
the flow to three noncollinear points of the axis, and the three
corresponding nearby points determine the orbit plane. Thus the
projection of a nearby line is a simple closed curve in a thin
plane annulus about the axis. It goes forward there in the longitudinal
coordinate by continuity of $B$ and nonvanishing on the axis.
An essential embedded circle in an annulus has degree one up to sign.

Use a disk of section labels $y$ for all lines in the enclosed
solid, with periodic line angle $\tau$ increasing once around
each orbit in the field direction. Here is a construction. Near the
axis projection to the preceding longitude is a submersion along
the field, with one-turn identity return. Thus the period is smooth
there as well as on regular collars. The period-normalized field
generates a free circle action. A local section disk at the axis
cuts a nearby small supplied solid in a disk bounded by a smooth
section circle, by the product along the action and the connected
orbit family on that boundary. One can choose the section angle
using normalized flow time. Extend the disk through the regular
collar by a vector field lifting the level direction, averaged over
the circle action, matching the existing product on a short overlap.
For example first average any outward lift, then use a cutoff in the
level to join it to the lift keeping $\tau$ fixed in the existing
chart, also invariant under the circle action. This gives the product
$x=x(y,\tau)$ through the closed solid and a small margin.

Orient the disk by $(T,x_1,x_2)$ positive, where $T=B/|B|$ and
subscripts $1,2$ are Cartesian disk derivatives. Orient the normal
$n(y)$ of each plane by the signed area vector of the trajectory.
Let $N=n\times T$ and define two rows
$$
   v=(N\cdot x_1,N\cdot x_2),\qquad h=(n\cdot x_1,n\cdot x_2).
$$
These are independent with $\det(v,h)>0$. They do not depend on
the time origin correction in a label derivative, since adding
a multiple of the tangent leaves both rows unchanged. The row
$h$ defines a nowhere-zero planar covector on the product. On
each individual line it is affine in the two plane coordinates
$q$ by (1) of planar.md. Denote its degree around zero along the
line by $d$. This is independent of the label by continuity.
It is $0,1$ or $-1$ since an affine image of a simple plane curve
is either simple or contained in a line. If $d\ne0$, the affine
linear part is invertible and the origin lies inside that simple
image. In particular $D_y n$ has rank two there, since
$h_i=\partial_i l-\partial_i n\cdot x$ with $n\cdot x=l$ on
the plane. This holds for **all** labels if it holds for one.

For the relation to the preferred marking, the matrix with rows
$v,h$ has positive determinant. Its first column turns $-d$ times
as a normal displacement in the frame $(N,n)$ on the line.
Indeed deform the matrix through positive-determinant matrices to
a rotation by orthonormalization. The second row and the first
column of a rotation have opposite winding. The plane framing has
zero linking, as pushing a planar simple orbit along its constant
normal separates it into a parallel plane. Thus the linking of
the orbit with a nearby orbit is $m=-d$: in a small tube the
nearby line is its graph with normal displacement given to first
order by such a column. Its meridional degree in this framing is
the linking. This is also the linking with the axis for any
regular orbit, by moving the inner orbit continuously inward to
the axis while keeping it disjoint from the outer one. Therefore
the transform in the linking marking is $m$. A positive section
circle and a positive field line represent respectively the
meridian and the class $(m,1)$ in that marking.

## 2. Transverse selection forces linking and QA

Use the periodic cover by a phase circle $s$ and flow time $t$
as in [turning §3](turning.md). Choose $s$ a linear parameter on
the initial Boozer phase circle. In particular at fixed time its
curve has class $(N_B,M_B)$ up to orientation for the primitive
helicity $(M_B,N_B)$. Its degree over the label circle is nonzero
since the phase is transverse. Transport an orthonormal frame of
the orbit planes along $s$ with derivatives perpendicular to the
plane, and choose a plane origin with derivative also perpendicular,
as in turning §2. There is no need for the planes to form a
foliation. After an $s$ period the plane coordinates return up to
a direct rigid motion. Put $u(t)=|B|$ and, in that moving frame,
write
$$
     q_t=u T,\qquad q_s=a T+b N,\qquad T=(\cos\theta,\sin\theta),
     \quad N=(-\sin\theta,\cos\theta).
$$
Equations (3) of turning.md give $u a=K$ constant and
$q_{tt}\cdot q_s=0$. At any time
$$
      h\cdot y_s=n\cdot x_s,\qquad
      \det(q_s,q_t)=-ub .
$$
If $K=0$, the second identity of orthogonality forces $b=0$
at all curved points, hence everywhere by density on each line.
If $K\ne0$, at each regular time $u_t\ne0$ the determinant
does not vanish for any $s$, since $q_{tt}\cdot q_t=u u_t$ but
$q_{tt}\cdot q_s=0$ and $q_s\ne0$. Its integral over the whole
periodic cover is zero by the signed area formula of turning §3.
Consequently it has both signs on regular times, and at some
intervening time it vanishes for **every** $s$. In detail, the
nonconstant analytic $u$ has finitely many critical times in one
period, and a sign change between adjacent regular intervals forces
a common zero by continuity.

In both cases at a fixed time $b=0$ on the whole phase circle,
so $h\cdot y_s$ is nowhere zero there by immersion. Thus $h$
and $y_s$ have the same winding on that circle. If its product
homology in section and line directions is $(j,k)$, their windings
are respectively $d k$ and $j$, since $h$ extends without zeros
through the disk and the section boundary tangent turns once.
Hence $j=d k$ with $j\ne0$. This proves $d=\pm1$ and the
meridional component in the preferred marking is $j+mk=0$.
It follows that $N_B=0$ and the phase is QA. Also $K\ne0$:
otherwise $n\cdot x_s$ never vanishes anywhere, but at fixed
$s$ the row $h$ winds about zero and must annihilate the fixed
nonzero vector $y_s$ somewhere.

## 3. Curvature zeros at zero current

Assume $\operatorname{curl}B=0$ on the selected torus, without
assuming it off the torus. Take the orientation of $s$ so $K>0$.
Define $k=\theta_t$ in the moving plane frame, the signed turning
rate, positive on a counterclockwise circle. Commuting partial
derivatives of $q$ gives
$$
                k b=a_t,\qquad u\theta_s=b_t+a k,
                          \qquad a=K/u.                            \tag{1}
$$
The order of a zero of $k(s,\cdot)$ at any fixed time is independent
of $s$, counting order zero for nonvanishing. Indeed it can vanish
only at a critical time of $a$. The orders of $k$ and $b$ there
are finite and sum to the fixed order of the zero of $a_t$.
Each can only drop locally under a change of $s$ by persistence
of a nonzero derivative. Thus both are locally constant. Only time
analyticity of $a$ and smoothness of the family are needed for this
argument.

Suppose $k$ vanishes at $t_0$, hence for all $s$ there.
With $H=p+|B|^2/2$ one has $\nabla H=x_{tt}=0$ along the
whole phase circle $x(s,t_0)$ since $u_t=0$ and the acceleration
lies in the plane. In a volume neighborhood the smooth unit
binormal field $n$ satisfies $n\cdot\nabla H=0$ because **all**
orbits are planar. Its flow preserves $H$, hence the critical set,
and flows this curve out to a local smooth critical surface
since $x_s\cdot T=K/u\ne0$. At every point of the curve,
$$
             \Delta H=\operatorname{tr}((DB)^2)=|DB|^2>0 .
$$
The first equality is the divergence of $(B\cdot\nabla)B=\nabla H$,
the second uses zero current **at the point**. Strict positivity
follows by differentiating $n\cdot B=0$ and using full rank of
$D_y n$ from §1: the derivatives of $n$ span the plane containing
the nonzero $B$. The Hessian of $H$ annihilates the critical surface
tangents, so it is positive in the complementary normal direction.
By Taylor expansion normally to that surface, $H$ has a local
minimum there. Therefore $u$ has a local minimum at $t_0$ since
$p$ is constant on the selected torus. This minimum is strict in
time by nonconstant analyticity.

At every local maximum of $u$, $k$ is consequently nonzero and
$a_{tt}\ge0$. From (1)
$$
            \theta_s=\frac1u\left(\frac{a_{tt}}{k}+a k\right)
$$
there, of the strict sign of $k$. The integral of $\theta_s$
over $s$ is independent of $t$: the transported frame returns
after one circuit up to a fixed rotation and the lift ambiguity
is a continuous integer multiple of $2\pi$. Hence $k$ has the
same sign at every local maximum of $u$. Its possible zeros are
only at local minima, and between any two consecutive such zeros
there is a local maximum, also when there is just one zero on
the time circle. Thus $k$ has one weak sign throughout. It is
nonnegative with our orientation since a simple closed plane curve
turns once positively.

## 4. A sign contradiction

Each orbit bounds a convex plane disk by nonnegative signed curvature.
For instance a lifted tangent angle increases through exactly $2\pi$,
so the normal projection from any tangent line starts increasing
and then decreases back to zero. This puts the curve on the inward
side of every tangent. The affine image $h(t)$ is the boundary
of a convex disk containing zero in its interior. Therefore
$\det(h,h_t)$ has one strict sign, since every tangent line avoids
the origin.

Write $A=n\cdot D_N B$, $C=N\cdot D_n B$, and use the rows
$v,h$ of §1 evaluated along one orbit in physical flow time.
As in (4) of planar.md, the normal equations are
$$
          v_t=D v+C h,\qquad h_t=A v+E h,\qquad
          D+E=-u_t/u .
$$
Here $D=N\cdot D_N B$, $E=n\cdot D_n B$. The last equality is
divergence freeness. Time reparametrizations in taking the two
label derivatives only add tangent vectors, which cancel in the
normal variation equations. In particular
$\det(h,h_t)=-A\det(v,h)$, so $A$ has one strict sign. But at
zero current $C=A$. For either fixed column $i$ this gives
$$
             \partial_t(u v_i h_i)=u A(v_i^2+h_i^2).
$$
The left hand side has zero integral over a period. The right has
a strict sign, since $\det(v,h)>0$. This is the contradiction.

The last paragraph alone also excludes a single convex orbit of
zero current in any linked planar filling. The role of transverse
QS above was to force linking and then convexity under the stated
current hypothesis. For nonzero current both the Hessian sign and
the last equality need not hold.
