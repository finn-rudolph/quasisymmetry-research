# A vacuum solid with vanishing triple product has periodic return

X140, R21. CLAIM pending review. This strengthens [weak_all.md §1](weak_all.md).
There the proof is much shorter under the supplied nested filling.
No magnetic axis, filling, QS torus, or weak symmetry is assumed here.

**Theorem.** Let a smooth nonvanishing vacuum field $B$ be given on a
connected open neighbourhood of a compact solid torus in Euclidean
space. Its smooth boundary is tangent to $B$. Set
$$
 F=|B|^2,\quad G=B(F),\quad H=B(G),\quad
 W=B\cdot(\nabla F\times\nabla G),\quad
 \mathcal T=\det(\nabla F,\nabla G,\nabla H).
$$
If $\mathcal T$ vanishes on a nonempty open set, every field line
in the solid closes. More precisely, on the potential disk of (1)
the return has order $q\le3$. If $q=3$, the central closed orbit
has the regular rank-two waveform (54), hence a local analytic weak
symmetry with a definite primitive and no zeros of its pairing with
$B$. In particular such a field would allow any finite number of
individual Boozer selections near that orbit as in weak.md §4.

The triple product here contains **only the field**, no label.
The periodic conclusion uses the unrefereed strict and non-strict
extremum results of this lane. The bound three uses the accepted
level-five results as in flat.md §2. The statement does not assert
that any non-azimuthal example exists, even of order one.

We use the compact disk $D$, area form $\omega$, analytic return $P$,
and analytic $f(a,t)$ of (1), obtained as in [solid.md §1](solid.md).
All maps at fixed finite times extend to open neighbourhoods of the
closed disk, possibly depending on the times. Analyticity refers to
the original section of the potential, irrespective of the smoothness
of the boundary. The hypothesis gives $\mathcal T\equiv0$ throughout.
Suppose for contradiction that $P$ has infinite order.

## 1. A boundary observation for invariant lines

Suppose a smooth nonsingular oriented line field on an invariant
relatively open part of $D$ is preserved with its orientation by $P$.
A full line field without a fixed orientation on the disk can be
oriented by simple connectivity and we can use $P^2$ to preserve
that orientation. Assume also that if the field is regular everywhere
on the boundary it has a tangency there. We claim it cannot be
transverse at **any** regular boundary point.

In fact take a thin open strip of short integral segments entering
from a transverse boundary interval $I$. Choose a sign of the field
pointing inward here. Area recurrence for $P$ gives recurrent points
dense in the strip. The boundary foot of any such point is recurrent
under the boundary map. To see this, when an iterate of the point
returns to the strip, the image of its original segment, from its
boundary foot up to the point, is an oriented integral segment from
the boundary whose interior lies in the interior. The returned point
has a unique first boundary hit in the backward direction within
the strip, so that hit is exactly the iterated foot. Taking a sequence
of returns to the original point and using the smooth projection on
the strip proves the assertion. In particular recurrent points of
the orientation-preserving boundary circle map are dense in $I$.

If the circle map has a periodic point, take a positive power fixing
that point. Its non-fixed points are not recurrent even for the original
map. Indeed each complementary interval of the fixed set is traversed
monotonically towards an endpoint under this power, and the possible
limits under all iterates are fixed by the power. Thus the power fixes
$I$ pointwise. It fixes the interior of a smaller strip as well. In
area coordinates on the strip with one coordinate the boundary foot,
a map preserving the foot and the area translates the other coordinate
by a function of the foot, zero by boundary fixation. This holds on
a smaller strip by continuity for the fixed power. Analyticity of
$P$ then gives finite order, impossible.

If there is no periodic boundary point, take a minimal nonempty
closed invariant subset of the circle, which exists by compactness.
If proper, this subset has empty interior by minimality applied to
its boundary. Each complementary interval has distinct disjoint
iterates, since a return to itself would make its endpoints periodic.
This contradicts density of recurrent points in $I$. Thus the circle
map is minimal. The invariant open set of regular transverse points
of the boundary must be the whole circle, again impossible. The
same proof works for $P^2$ when using that power.

In applications here a point of maximum $F$ on the boundary gives
the required tangency whenever the line field is regular there.
In fact $\Delta F=2|DB|^2\ge0$ and $F$ cannot be constant on an open
set, as that would make $B$ constant and the solid could not trap its
orbits. The Hopf lemma on the solid gives nonzero outward derivative
at a maximum. Write the point as $(a,t)$ on the cover. Then
$f_t=0$ and $d_D f(\cdot,t)$ is nonzero there, normal to the boundary
circle as a covector since the transported section is transverse to $B$.

## 2. The quotient and the divergence

If $W\equiv0$, the common-line argument of
[weak_all.md §1](weak_all.md) gives a nonsingular analytic kernel
line for all $d_D f(\cdot,t)$ everywhere, preserved by $P$ by the seam.
It is tangent at the indicated maximum, so §1 makes it tangent all
around the boundary. This contradicts the disk winding argument in
[continuation.md §2](continuation.md).

Otherwise, by the local differentiation in [individual.md §1](individual.md),
$\mathcal T=0$ gives the analytic quotient $V=N_0/W_0$ with (2)
for all times and all integer powers of $P$, choosing the time origin
with $W_0\not\equiv0$. Recall these consequences on regular patches,
$$
        V f(\cdot,t)=-f_t(\cdot,t),\qquad P_*V=V .
$$
The extension locus of an analytic quotient here means all points
where the quotient agrees with an analytic germ on the nonzero
denominator set. It is open and $P$-invariant for $V$ and for the
scalar quotient
$$
       d_*=\operatorname{div}_\omega V
            =(W_0\operatorname{div}_\omega N_0-N_0(W_0))/W_0^2
$$
individually. This follows by pulling back extensions with (2)
and area preservation, with equality on a dense open set. In
particular $d_*$ is a return invariant as a quotient.

### The divergence must be constant

Otherwise there is a nonempty open patch in the interior with
$W_0\ne0$ and $d d_*\ne0$. Pick a recurrent nonperiodic point there.
Almost every point is recurrent by finite area, and the periodic
points have measure zero since each nontrivial analytic iterate
has a measure-zero fixed set. Let $U$ be the open set in the
interior where $d_*$ extends analytically with nonzero differential.
Let $C$ be the connected component through the point of its $d_*$
level in $U$. On $U$ the smooth nonzero vector field $Z_*$ defined
by $\iota_{Z_*}\omega=d d_*$ commutes with $P$.

The curve $C$ is a **compact circle**. Indeed sufficiently close
returns to the point lie in the same small regular level arc, and
hence those powers of $P$ preserve $C$. The powers preserving it form
a subgroup generated by $P^k$ for some $k>0$. In time of $Z_*$
this map is a translation, since the whole connected component is
one orbit. If the time parameter ran through an interval instead
of a circle, a translation preserving that interval would either
be identity or a nonzero translation of the whole real line, both
inconsistent with nonperiodicity and recurrence to the local arc.

The $k$ distinct images of this circle are disjoint components of
one regular level. The disks they bound are disjoint too, since they
have equal area and cannot be properly nested. Take a small annulus
of regular $d_*$-circles around $C$. It is $P^k$-invariant by compactness
and preservation of $d_*$, shrinking the annulus if needed. Each circle
and its first $k-1$ images still bound disjoint disks and their magnetic
suspension bounds a compact invariant solid. Indeed the preimage
obtained by flowing one closed disk for $2\pi k$ in potential time
is embedded with the two ends identified by $P^k$. Its side is a
torus, and the individual disks are section disks of this solid.

Use magnetic area coordinates $s,\theta$ on this annulus as in
continuation.md §1. The return $P^k$ is rotation on each circle,
with irrational radii dense since otherwise some power of $P$ is
identity on an open annulus. Shrink so that every circle meets a
fixed patch with $W_0\ne0$. The recurrence argument of continuation.md
§3 applies verbatim to $P^k$ and the quotient for its powers.
Thus $V=A(s)\partial_s+D(s)\partial_\theta$ wherever $W_0\ne0$
on this annulus, and $f_t+A f_s+D f_\theta=0$ on it by continuity.
At a maximum on each suspended torus the outward $s$ derivative is
positive by Hopf on its enclosed solid and the two tangential
derivatives vanish. This gives $A=0$ for every radius. Consequently
$d_*=0$ on the patch, contradicting $d d_*\ne0$.

We have proved $d_*=c$ as an identity of quotients for a constant $c$.

## 3. Tangency and removal of poles

With constant divergence, (59) holds with the only change that
$\partial_y g=c-\partial_x V^x$. Thus genuine poles are smooth curves
of locally constant positive integer order, with nonzero leading vector
tangent to the curve. This works across the boundary as well. The
finite-time identities used in each coordinate chart extend locally
by analyticity after clearing denominators.

On the open set where $V$ extends and is nonzero it defines an
invariant oriented line field. If regular on the whole boundary it is
tangent at the maximum in §1 by $V f=-f_t$. Therefore §1 forbids
transversality at every regular point. The zero vector at an analytic
zero of $V$ is tangent as well. At a pole write $x=0$ for the pole
in (59), of order $m$. The field $x^m V$ is analytic and nonzero
near it and tangent to the pole. It must be tangent to the boundary
if the two meet. This follows by continuity at limit points of regular
boundary arcs, and by tangency on every boundary interval contained in
the pole. Uniqueness of integral curves at contact then makes the
pole coincide with the boundary locally. By connectedness and closedness
of the pole set, either the entire boundary is a pole or no pole
meets it. Thus any poles in the closed disk form a compact smooth
one-manifold, hence a finite union of circles.

If there are no poles, integration of the constant divergence on the
disk with tangent boundary gives $c=0$. Otherwise take a pole circle
bounding a disk with no further pole inside. Its finite cycle under
$P$ again bounds a compact invariant magnetic solid by the disk
argument of §2. For each $t$, $f(\cdot,t)$ is constant along the pole
circle, since the leading pole vector annihilates it by $Vf=-f_t$.
These common values are periodic in $t$ by the seam and finite cycle.
Fix a maximizing time $t_*$. On the pole circle, $f_t(\cdot,t_*)=0$
and the disk differential of $f(\cdot,t_*)$ is nonzero everywhere
by Hopf on this magnetic solid. Hence
$$
                 x=f(\cdot,t_*)-\max_t f|_{\text{circle}}
$$
is a single regular transverse coordinate on a whole collar of the
pole, negative on its inner side. Importantly, $Vx=-f_t(\cdot,t_*)$
extends analytically with value zero there. On the inner disk cut
off at $x=-\epsilon$, the integral of the divergence is the boundary
flux, which is $O(\epsilon)$ since only $Vx$ enters the flux in
smooth collar coordinates. Taking the limit through pole-free disks
of positive limiting area gives $c=0$.

With divergence zero, [solid.md §3](solid.md) now excludes the pole.
Indeed extreme values of the single-valued primitive inside it give
closed $V$-orbits of periods tending to zero at least as a positive
power of distance. The compact magnetic solid bounds all potential-time
derivatives of $f$. The periodic derivative estimates there make
$f_t$ vanish to infinite order at the pole and hence identically,
inconsistent with $W\not\equiv0$.

Thus $V$ is analytic on the disk, divergence free and tangent to the
boundary. The proof of [solid.md §4](solid.md) applies with the entire
disk. It only needs a nonzero patch of $W_0$ for local injectivity,
plus completeness and area preservation. It gives (60) and a
normalized pair whose flux primitive is constant on the boundary and
nonconstant inside. The latter follows from $Vf=-f_t$ and
$W\not\equiv0$, even if $V$ vanishes all along the boundary. An
interior extremum contradicts [extremum.md §3](extremum.md). This
finishes the finite return proof.

## 4. Bounding the order

Suppose $P$ has least order $q\ge3$. The unique interior fixed point
$o$ exists by the argument of individual.md §5. Its derivative has
this same order by finite group averaging, hence has no real invariant
line. It follows that the covectors $d_D f(o,t)$ span the plane, by
(1) and the seam. Therefore $W(o,t_*)\ne0$ at some time, by the same
projective derivative argument as in §2. In particular the quotient
extends at $o$ by the time change in solid.md §2 and must vanish there
as a disk field by $P$-equivariance. Thus $f(o,t)$ is constant.

Over the time period $2\pi q$, the mean has vanishing disk derivative
at $o$ by $P$-invariance. Pick a positive Fourier mode $z_j$ with
nonzero derivative there. The seam gives
$dz_j\,DP_o=e^{2\pi i j/q}dz_j$. Its real rank is two since otherwise
the kernel would be an invariant real line. Also $\gcd(j,q)=1$ since
$DP_o$ has order $q$. In this analytic coordinate $z=z_j$, the
equation $Vz=-i(j/q)z$ makes $V$ an infinitesimal rotation. Therefore
$f_t+V f=0$ gives (54), with the linear term determined by $z=z_j$.
The obstruction of [flat.md §2](flat.md) forces $q\le3$.
The weak symmetry and the finite selections in the theorem now
follow from [weak.md §§1,4](weak.md).
