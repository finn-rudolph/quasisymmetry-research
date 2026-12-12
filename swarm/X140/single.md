# The other individual selections with an ambient triple product

X140, R21. CLAIM pending review. Use the compact invariant vacuum
solid, potential disk $D$, $f(a,t)$ and return $P$ of
[individual.md](individual.md), which treats the transverse case.
Here $\mathcal T=\det(\nabla F,\nabla G,\nabla B(G))$, with
$F=|B|^2$ and $G=B(F)$. The selected torus has a single invariant
section circle $C$ enclosing a disk. It may be the outer boundary.
Assume $\mathcal T\equiv0$ in the solid, or just on an open set
in the connected vacuum region.

1. One **resonant** selection forces the azimuthal field. This is
   already true for a finite jet by [resonance.md](resonance.md).
2. One **$M=0$** selection forces $P=1$ on the whole solid.
   On a collar there are analytic functions $I,\sigma$ on the disk
   with $dI\ne0$, $I=\sigma=0$ on $C$, such that
   $$
                  f(a,t)=\Phi(I(a),t+\sigma(a)),                  \tag{74}
   $$
   with $\Phi$ analytic and $2\pi$-periodic in time. On every sufficiently
   close other $I$-circle, $\sigma$ is nonconstant. There is an analytic
   weak symmetry in this collar whose pairing with $B$ vanishes along
   the entire selected torus and takes both signs on every nearby one.
   **Every** commuting symmetry preserving $F$ has zero pairing on the
   selected torus. No other sufficiently close torus in the collar
   can be individually selected with any helicity, even after relabelling.
3. There must be a closed orbit **inside** an $M=0$ selection with
   an analytic weak symmetry having a strict transverse flux extremum,
   in one of the two classes of [weak_all.md](weak_all.md). The test
   in §3 below for this conclusion also works for the transverse case
   once finite return is known.

The $M=0$ proofs do not use the long strict-extremum exclusion or
the level-five classification. They give necessary conditions for
existence. A single surface equation alone does not give the ambient
identity assumed here.

## 1. The resonant case with finite return

Here is an elementary alternative to resonance.md in this case.
Use $h=\langle f\rangle$, $R=\langle f_t^2\rangle$ over a common
potential period. We have $dh\wedge dR=0$ on $D$. For $W\not\equiv0$
use the quotient from $\mathcal T=0$ in individual.md §1, which
preserves $h,R$ by averaging and is nonzero on a dense open set.
For $W\equiv0$ all $d_D f(\cdot,t)$ share a common line at each
point by weak_all.md §1, as do the differentials of their averages
and of $R$ by differentiation. On $C$, $R=0$ while $h$ varies.
At a point of nonzero tangential derivative use $h$ as a coordinate.
Then $R$ depends only on $h$, so vanishes on a neighbourhood by
varying $h$ on $C$. Thus $G=0$ throughout by analyticity. At a
closed line apply [moment.md §§2–4](moment.md), using finite
return in (15), to get the azimuthal field.

## 2. An $M=0$ selection

On $C$, $f(a,t)=f_0(t)$ is a common nonconstant $2\pi$-periodic
profile. If $W\equiv0$, the common kernel line from §1 is nonsingular
on the whole disk by the straight-line test, and tangent to $C$.
This contradicts the winding argument of continuation.md §2.
Consequently $\mathcal T=0$ gives (2) as in individual.md §1, in
particular an analytic quotient $V$ on the disk with $V f=-f_t$
on its dense regular set. **No** extension of $V$ at $C$ is assumed.

Choose a time $t_1$ with $f_0'(t_1)\ne0$ and a maximizing time $t_*$.
On a collar of $C$ define the unique small shift $\sigma$ by
$$
         f(a,t_1-\sigma(a))=f_0(t_1),\qquad
         I(a)=f(a,t_*-\sigma(a))-f_0(t_*).
$$
These functions are analytic by the implicit function theorem and
uniqueness on overlaps. In particular $I$ has nonzero differential
everywhere on $C$. Indeed there $dI=d_D f(\cdot,t_*)$ is nonzero
by Hopf on the enclosed solid, since the section transports across
the boundary and $f_0'=0$ at the maximum. So $C$ is analytic,
and in a small collar the levels of $I$ are whole regular circles.

On the dense open set of the quotient,
$$
          V\sigma=-1,\quad VI=0,\quad
                    V[f(\cdot,t-\sigma(\cdot))]=0 .
$$
Thus the shifted function is constant on the regular $I$-circles,
by taking the wedge with $dI$ and using continuity. This gives (74),
first for any fixed finite interval of times containing the two chosen
times, enlarged by several periods on both sides. The profile is
analytic by restriction to a transversal. If $C$ is the outer boundary
we work from inside and use local analytic extensions for these finite
times. On the inside this argument already applies to all real times.

The seam implies $I(Pa)$ depends only on $I(a)$ near $C$ and
$\sigma(Pa)-\sigma(a)$ does too. To see this, put
$b=\sigma(Pa)-\sigma(a)$. It is small by $\sigma|_C=0$, and satisfies
$$
 \Phi(I(a),t_1+2\pi-b)=f_0(t_1),\qquad
 I(Pa)=\Phi(I(a),t_*+2\pi-b)-f_0(t_*).
$$
The first equation determines $b$ uniquely for given small $I(a)$,
by $f_0'(t_1)\ne0$. By compactness, $P$ thus takes each sufficiently
close inner $I$-circle onto an $I$-circle. Preservation of the area
of its enclosed disk forces the very same circle, since the areas
are strictly ordered. Iteration on it and boundedness of $\sigma$
give $b=0$. Hence $P$ preserves each $f(\cdot,t)$ on an inner
annulus, and on the whole disk by analytic continuation.

On some open patch the two functions $f(\cdot,t),G(\cdot,t)$ are
locally injective as a pair by $W\not\equiv0$. They are preserved
by $P$. Finite area gives a return of a small injective patch to
itself, hence a positive identity power of $P$ on an open subset
and throughout. The Brouwer fixed point and nonzero covector
argument of [solid.md §4](solid.md) gives $P=1$. Now (74) is
periodic and the collar may be taken on both sides of $C$ by
continuation, since the finite time map $P$ is identity also on
a small extension.

On this collar $dI\wedge d\sigma$ cannot vanish identically,
as otherwise every $d_D f(\cdot,t)$ would be proportional to $dI$
there, forcing $W\equiv0$. Thus $\sigma$ is nonconstant on every
sufficiently close other $I$-circle. Indeed constancy on a sequence
would force the analytic wedge to vanish on the entire collar.
Set
$$
       \iota_{V_0}\omega=dI,\qquad c=-V_0\sigma,\qquad
                         U=c\partial_t+V_0 .
$$
As in weak_all.md §4, $P=1$ and (74) make this an analytic weak
symmetry with pairing $c$, zero on $C$ and of both signs on each
other circle by periodicity there. In fact if any $C^1$ field $U$
commutes with $B$ and annihilates $F$, it commutes with $Y$, so it
has components $c,V_0$ independent of time, with $V_0 f=-c f_t$.
At $t_*$ this makes $V_0$ tangent to $C$, and then $t_1$ gives $c=0$
there.

To see local isolation even among **all** selections, form the
translation invariant
$$
                        A_p(a)=\langle f(a,t)^p\rangle .
$$
On the collar this is a function of $I$. Its derivative at zero
is positive for a sufficiently large integer $p$. In fact
$\Phi_I(0,t)$ is positive at **every** maximizing time of $f_0$
by Hopf and outward orientation of $I$. It stays uniformly positive
on a neighbourhood of that compact set of times. Outside this
neighbourhood the maximum of $f_0$ is strictly smaller. Integrating
$p f_0^{p-1}\Phi_I(0,t)$, a smaller interval near a maximizing
time with higher strength than the latter maximum dominates the
possibly negative terms for large $p$. Thus $A_p$ is injective as
a function of $I$ on a smaller collar. Every line there has nonconstant
waveform by continuity from $C$, so resonance is impossible. Either
other selection type has $A_p$ constant on the section circle, forcing
an $I$-circle. At fixed $I$ a nonconstant continuous real shift
cannot give identical profiles, since a nonconstant periodic function
has discrete periods. Nor can it give a transverse selection, since
$\alpha=\langle f_t\,d_D f\rangle/\langle f_t^2\rangle$ restricts
to $d\sigma$ on that circle by (74), contradicting (7). This proves
the isolation assertion.

## 3. A minimizer of peak strength

The following observation uses **only finite return** in a compact
invariant vacuum solid. Put $m(a)=\max_t f(a,t)$, continuous by the
common finite period. Suppose $m$ has an interior minimum strictly
below its boundary minimum, with minimum here meaning a global
minimum on the disk. Then every minimizer is isolated **up to
translation of its waveform** in the sense of weak_all.md §2.
No assertion that $m$ itself has an isolated minimum is needed.

Fix a minimizer $a_*$ and let $K$ be the set of points with its same
profile up to translation. This is a compact subset of the interior
by compactness of the time circle and the strict boundary gap. It is
locally the zero set of a nontrivial real analytic function. At
$a_0\in K$ take its own profile $f_0(t)$ as reference. If constant,
use $\langle(f-f_0)^2\rangle$. Otherwise determine a small shift
$\sigma$ from one regular time as in §2 and use
$$
                  \langle(f(a,t-\sigma(a))-f_0(t))^2\rangle .
$$
Indeed every translate sufficiently close to $a_0$ can be represented
by a small shift. If this failed, a convergent sequence of shifts
would tend to a period of $f_0$, which could be subtracted. The
analytic functions used here cannot vanish on an open set, since
there $F$ would attain the constant peak of this whole open family
at an interior point of its suspension. The strong maximum principle
for $\Delta F=2|DB|^2\ge0$ would give a constant field, impossible
in a compact invariant solid.

A compact such planar zero set is finite unless it contains a Jordan
curve. Here are details. At each point, use Weierstrass preparation
and the square-free polynomial over meromorphic germs as in
individual.md §1. The number of real branches above each small
punctured half-interval of the base is congruent to its degree
modulo two, since the other roots occur in conjugate pairs. Thus
the sum of the two numbers is even. The local picture is an isolated
point or a positive even number of disjoint regular arcs incident
there, with no other singularities nearby. Compactness gives only
finitely many isolated points and exceptional vertices. Cutting out
small disjoint stars of the vertices leaves a compact smooth
one-manifold with boundary, hence finitely many arcs and circles.
Any nonempty graph so obtained without isolated points has all
degrees at least two and contains a cycle.

But a Jordan curve in $K$ is impossible. Take its open inner disk
and the union of all the finitely many images of that disk by $P$.
The boundary of this invariant open union is contained in the union
of the image curves, all with peak $m(a_*)$ by the seam. Its
suspension is a relatively compact open region with boundary strength
at most $m(a_*)$. The strong maximum principle gives strict inequality
inside, contradicting minimality on a complete periodic line there.
No boundary regularity for this region is needed. Therefore $K$ is
finite, as claimed.

For either an $M=0$ or a transverse selection the boundary profiles
of its inner disk are all translates, so every line there has the
same peak. On the inside every periodic line has strictly smaller
peak by the strong maximum principle. Thus this test applies. With
$P=1$ in the $M=0$ case, every minimizing orbit is closed in one
turn. The finite-return direction of [weak_all.md §§2–4](weak_all.md)
constructs the claimed analytic weak symmetry there. If the supplied
solid already had a distinguished axis, this new one need not be
the distinguished axis.
