# Parallel planes, a rigidity theorem without a perturbation assumption

**CLAIM, written proof for review.** Assume the analytic MHD filling
of the brief, allowing Euclidean symmetries. Suppose there is a fixed
nonzero constant vector $e$ with $B\cdot e=0$ on some nonempty open
set. Then $B$ is a planar vacuum field independent of the $e$ coordinate
everywhere in the connected domain. If **even one** regular torus has
angular QS, then in a rigid frame
$$
                       B=c\nabla\phi,\qquad c\ne0 .
$$
The selected torus is resonant. The field and all supplied levels
are invariant under the rotation, since its generator is pointwise
parallel to $B$. Thus both (I) and (C) have negative answers in this
class. The first assertion involves the field lines themselves,
not an assumption about where the strength contours or a symmetry
generator lie. No pressure slope, nondegeneracy of the axis label,
choice of transverse spacing or smallness is required.

## 1. Common acceleration and the pressure-critical curve

By analytic continuation and a rotation take $e$ vertical and
$B=(X,0)$, $X=X(q,z)$ planar and $q=(x,y)$. Put $H=p+|B|^2/2$.
Pressure is analytic by the force equation. On each product
neighborhood the equilibrium equations are
$$
 H=H(q),\qquad \operatorname{div}_q X=0,\qquad
                        (X\cdot\nabla_q)X=a=\nabla_q H .             \tag{1}
$$
All planar fields above this neighborhood have the same acceleration.
The closed axis is horizontal, say at $z=0$, and projects to a smooth
embedded closed curve $C$. Indeed the axis is invariant by continuity
of the filled tori and $B$ never vanishes. Take a connected thin planar
annulus about $C$ times a small interval of heights, with closure in
the domain. On $C$ at zero height $dp=0$. For example every nearby
small torus intersects both short transverse half-arcs from a point
of the axis, and equal pressure on its two intersections precludes
a nonzero directional derivative at that point. Write $X_0=X(\cdot,0)$
and $\omega=\partial_x X_y-\partial_y X_x$. Since the horizontal
pressure gradient equals $\omega JX$ for the positive quarter-turn $J$,
$$
                  \omega_0=0\quad\text{on } C .                    \tag{2}
$$

For all sufficiently small $z$ the flux of $X(\cdot,z)$ across the
fixed planar curve $C$ is zero. To see this, take a supplied torus
close enough to the axis to lie inside the product and to enclose the
axis. Its heights contain an open interval around zero. For each
regular value in that interval its intersection with the plane is
a union of smooth closed curves tangent to $X$. Each is essential in
the annulus, since otherwise the nonzero planar field on its disk
would have boundary direction of degree $\pm1$. Its flux is zero
and by divergence freeness the same holds on $C$. Density of regular
values and continuity suffice. Shrink the interval accordingly.

## 2. A planar differential identity

All derivatives from now through §4 are planar unless specified.
Set
$$
 A=DX,\quad d=\Delta H,\quad S=D^2H,\quad
 h=S(a,Ja),\quad w=|X|^2/2 .
$$
Here $S$ is a symmetric matrix and $S(v,u)=v^t S u$.
We use a patch where $a\ne0,d>0$ below. Such a patch exists along
$C$, since a closed regular plane curve has nonzero curvature somewhere
and then by (2), $A_0$ is symmetric and nonzero. Indeed
$$
  \operatorname{tr} A=0,\quad d=\operatorname{tr}(A^2),\quad
  A^2=(d/2)I,\quad A X=a,\quad A-A^t=\omega J .
$$
The second identity follows by taking divergence in (1).
As $A a=(d/2)X$ and $A J=-J A^t$, one gets
$$
   A a=(d/2)X,\qquad A Ja=-(d/2)JX-\omega a.                        \tag{3}
$$
Also $\nabla w=A^t X=a-\omega JX$, so
$$
        \omega(a\cdot JX)=|a|^2-wd.                                \tag{4}
$$
For example $a\cdot\nabla w=X\cdot Aa=wd$.

The vorticity satisfies $X\cdot\nabla\omega=0$ by taking the curl of
(1). Thus differentiation of (4) along $X$ gives
$$
          \omega S(X,JX)=[(2S-d I)a-w\nabla d]\cdot X .             \tag{5}
$$
Multiply by $a\cdot JX$, substitute (4), and use the two-dimensional
identity
$$
 |a|^2 S(X,JX)-(a\cdot JX)((2S-dI)a\cdot X)=h|X|^2 ,
$$
checked by taking the first coordinate along $a$. Division by $w>0$
gives the promised conic condition
$$
          d S(X,JX)-(a\cdot JX)(\nabla d\cdot X)=2 h .              \tag{6}
$$
In particular with $P=H-|a|^2/d$, multiplying (6) by $\omega$ and
using (4)–(5) yields
$$
                      2h\omega=-d^2\nabla P\cdot X .              \tag{7}
$$
No division by $a\cdot JX$ has been made.

## 3. Why the velocity cannot move around the conic

Suppose $X$ depends on height. Then on a dense open subset of the
patch the direction of $X(q,z)$ varies as $z$ varies. Otherwise on
an open set $X(q,z)=f(q,z)X_0(q)$ for all small $z$, and divergence
freeness gives $X_0\cdot\nabla f=0$. Acceleration gives $f^2=1$,
so analyticity forces height independence. Equivalently take the
complement of the common closed set on which all determinants
$\det(X_0(q),X(q,z))$ vanish.

First suppose $h$ is not identically zero on the patch. At a point
$q_*$ with $h\ne0$ and varying directions, take $X_1=X(\cdot,z_1)$
independent of $X_0$ there. By (7) the vorticity is linear in
$X$ with coefficients independent of $z$. Hence (3) expresses
**both planar derivatives of $X$ linearly in $X$**, since $a,Ja$
form a basis. The solution of this common system is determined by its
value at $q_*$ by integration along short paths. Thus
$$
              X(\cdot,z)=s(z) X_0+t(z) X_1
$$
on an open neighborhood, and then on the whole planar annulus
by analyticity. The coefficients are the ordinary components of
$X(q_*,z)$ in the basis there.

Define a real quadratic form $Q$ on this two-dimensional space by
the left side of (6) evaluated at $q_*$ divided by $2h(q_*)$.
It equals one on all the fields in this family. In fact
$$
             (V\cdot\nabla)V=Q(V) a                                 \tag{8}
$$
on the annulus for every constant linear combination $V$ of the two
fields. For each evaluation point the difference is a vector of
homogeneous quadratic polynomials in the two coefficients. It
vanishes on infinitely many distinct projective directions by (1)
and (6), so both polynomials vanish identically.

Let $Y$ be a nonzero member of this space $Q$-orthogonal to $X_0$.
They are independent at $q_*$ since $Q(X_0)=1$. Then
$$
 (X_0\cdot\nabla)Y+(Y\cdot\nabla)X_0=0 .
$$
On $C$ this gives $X_0\cdot\nabla(X_0\cdot Y)=0$, since $DX_0$ is
symmetric there by (2). Thus $X_0\cdot Y$ is constant on $C$.
Both fields have zero flux across $C$ by §1.

A useful observation, valid also over the complex numbers, is that
a nonzero analytic divergence-free planar field $N$ with
$(N\cdot\nabla)N=0$ has a fixed direction. Wherever $N\ne0$,
$DN$ has trace zero and annihilates $N$, so its image is contained
in the span of $N$. The ratio of components is locally constant where
defined, and the resulting linear relation continues analytically.
This requires no division by a complex squared norm.

* If $Q(Y)>0$, rescale to one. Then $N=X_0+iY$ has zero acceleration
  by complexification of (8). Its fixed complex direction has linearly
  independent real and imaginary parts by independence at $q_*$.
  Thus $\det(X_0,Y)$ has one strict sign everywhere on $C$, since
  $X_0$ is nonvanishing and multiplication by a nonzero complex scalar
  multiplies that determinant by its squared modulus. This contradicts
  the zero flux of $Y$ across $C$.
* If $Q(Y)<0$, rescale to minus one. The real fields $X_0+Y,X_0-Y$
  have two independent fixed directions. The tangent $X_0$ to a
  closed plane curve is parallel to each of these directions somewhere
  (use an extremum of the corresponding normal coordinate). At the
  first point $X_0-Y=0$, so $X_0\cdot Y>0$, and at the second
  $X_0+Y=0$, so $X_0\cdot Y<0$. This contradicts constancy.
* If $Q(Y)=0$, then $Y=f v$ for a fixed real nonzero vector $v$.
  At a point of $C$ with $X_0$ perpendicular to $v$ one has
  $X_0\cdot Y=0$. Therefore $Y$ vanishes on every arc where
  $X_0$ is not perpendicular to $v$. Take an arc where $X_0$ is
  also not parallel to $v$, which exists by continuity of the tangent.
  Since $v\cdot\nabla f=0$, vanishing on that arc extends to an
  open set, contradicting independence at $q_*$.

This excludes all the conics in this case.

## 4. The exceptional total pressure

There remains the case $h=0$ identically on the patch. By (7) and
the varying directions, $P=c$ is constant there. By (4) on $C$,
$c$ is the pressure on the axis (take the patch to meet $C$).
Then
$$
     H-c=|a|^2/d>0,\qquad \Delta\log(H-c)=0 .
$$
Moreover the magnitude of the gradient of $u=\log(H-c)$ is locally
a function of $u$ alone, since $S(a,Ja)=0$. A noncritical harmonic
function with this property is locally affine or a multiple of the
logarithm of distance to a fixed point plus a constant. Indeed
$\log|\nabla u|$ is harmonic by the holomorphic derivative. As it
depends only on $u$, it equals $\alpha u+\beta$. For a holomorphic
function $f$ with real part $u$, either $f'$ has constant modulus or
$(e^{-\alpha f})'$ does, giving the two alternatives.

Thus $H-c$ is a positive exponential of a nonconstant linear function
or equals $C_1 r^k$ with $C_1>0,k\ne0$ and $r$ distance to a fixed
point. These identities continue around the annulus by analyticity,
in the second case off that point. The point cannot lie on $C$ since
$H-c=|X_0|^2/2$ there is finite and positive. The exponential gives
acceleration with a strict sign along a constant direction, impossible
for the periodic motion on $C$. In the radial case on that motion
$$
           \tfrac12\frac{d^2}{dt^2} r^2=|X_0|^2+r H_r
                               =(2+k)C_1 r^k ,
$$
where time is flow time. Hence $k=-2$. Shrink the product around the
axis to avoid the centre. On every nearby invariant torus lying inside
it one now has
$$
                 \tfrac12\frac{d^2}{dt^2} r^2=2(c-p).
$$
This is constant on a trajectory and $r^2$ is bounded, so $p=c$ and
$r$ is constant on each trajectory. Its speed is $\sqrt{2C_1}/r$,
and its sense is fixed by continuity. This gives an azimuthal vacuum
field, contradicting height dependence again.

We have proved height independence first on a product and then
everywhere by analyticity. Thus $\partial_z p=0$ also. A vertical
segment through a point of the axis intersects every sufficiently
small nested torus, so they all have the axis pressure. Analyticity
gives constant pressure throughout. The curl, now vertical, must
vanish since $B$ is horizontal and nonzero. This proves the first
assertion of the theorem.

## 5. One angular torus in a planar translational vacuum

Let $S$ be any such torus. Its projection onto the plane has rank
two near a height extremum. Choose a nearby point still of rank two
on a regular height slice. The horizontal field line through it is
a closed curve in that slice. On a thin product about the curve the
planar field is independent of height and is nonvanishing, irrotational
and divergence free. Use local conformal coordinates $w=\varphi+i\psi$
on the plane with $d\varphi=X\cdot dq$ and $\psi$ a harmonic
conjugate. Shrink to an annulus of closed streamlines. The conjugate
is single valued there since its period on the original curve is
zero, and $\varphi$ has a fixed positive period $L$ on loops oriented
by the field. The inverse conformal map $q=f(w)$, identifying the plane
with the complex plane, is therefore holomorphic and $L$-periodic on
a strip. These are one-turn coordinates by strict increase of
$\varphi$ and the regular streamline foliation. An open interval of
these projected lines occurs on $S$: projection near the chosen
point is open and the nearby horizontal circles through that patch
stay in the product and are the actual trajectories by uniqueness.

On a transverse angular QS torus the flow period of those lines is
constant. In fact in joint Boozer angles the coframe gives
$d(M\vartheta_B-N\varphi_B)/d\varphi=(M\iota-N)/(G+\iota I)$,
a nonzero constant, since $d\varphi(B)=|B|^2$. Integration of the
reciprocal strength squared over $L$ is independent of the starting
phase, as the phase makes an integer number of turns. But that period
would be
$$
         T(\psi)=\int_0^L |f'(\varphi+i\psi)|^2\,d\varphi,
 \qquad T''(\psi)=4\int_0^L |f''(\varphi+i\psi)|^2\,d\varphi>0.
$$
Here periodicity kills the other second derivative, and a nonconstant
affine map could not be periodic. This is a contradiction.

In resonance the speed is constant on each of these lines, so
$\log|f'|$ depends only on $\psi$. It is harmonic and hence affine
in $\psi$. Therefore $f'$ is a constant times $e^{i b w}$ for a
nonzero real $b$, again using periodicity. This is precisely circular
motion with speed a fixed constant divided by radius, hence
$B=c\nabla\phi$ in a product neighborhood. Analytic continuation
gives the asserted identity on the connected filling (multiply by
squared radius first, and approach an alleged point of the rotation
axis to exclude it by boundedness). Since all the supplied tori are
tangent to this nonzero azimuthal field, all are preserved.
