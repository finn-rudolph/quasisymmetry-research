# Individual tori, and fitting one analytic label to finitely many of them

X140, R21. CLAIM pending review. This extends [individual.md](individual.md)
and [weak.md §4](weak.md) for the vacuum versions of Questions 2 and 2.b.

Work on a compact invariant solid with smooth boundary in a connected
open region of nonvanishing vacuum field. Use the potential disk $D$
and return $P$ of (1). A candidate is a **geometric torus** cut in a
single smooth invariant section circle, satisfying the nonconstant
profile in continuation.md §1 for some smooth section angle making
$P$ a rotation there. Thus we include individual selections made with
different invariant labels. For finite return the definition is
realized by actual Boozer angles for the filling constructed below.
In this file exclude the azimuthal field.

**Results.**

* All candidates are real analytic. Any two distinct ones are
  disjoint unless both are resonant. Even allowing intersections and
  arbitrary changes of label, there are only finitely many candidates
  in the compact solid unless $\mathcal T\equiv0$ and there is a
  transverse candidate. In this exceptional case $P$ has finite
  order at most three, and every transverse candidate belongs to
  an open annulus of candidates, with one helicity on the annulus.
* For finite return, **any finite nested collection of candidates**
  can be made simultaneously QS by a single real analytic definite
  invariant label, retaining the prescribed section angles on the
  transverse candidates up to origins and orientation. The central orbit
  may be specified by any fixed
  point of $P$ inside the innermost circle. In particular this step
  allows embedded noncircular sections and arbitrary finite selections
  from the exceptional annulus. A possibly smaller solid suffices,
  still containing the whole selection in its interior.
* With a supplied smooth filling and infinite return, every invariant
  section circle in the interior is a supplied one. Any actual
  selection using another smooth invariant label is a selection for
  the original filling too.

In particular in the exceptional annulus there would be arbitrarily
many same-helicity selections even with analytic definite labels.
Each such label selects only finitely many in any compact inner
region by the definite-label theorem. The simultaneous construction
is a **finite** one. There is no existence assertion for a field
giving this annulus.

## 1. Analyticity and intersections

For transverse selection there is, at each point on the section
circle, a time $t_*$ with $W\ne0$ by the one-line Hopf argument of
[continuation.md §2](continuation.md). The disk component of
$X/W$ at that time is analytic in a section neighbourhood and equals
$\lambda\partial_\theta$ on the circle, with $\lambda\ne0$. Thus
the circle is an analytic integral curve, and **its prescribed angle
is analytic** by integrating the time of the field. This needs no
ambient triple-product identity. Two transverse candidates intersecting
there coincide locally by uniqueness, hence globally by connectedness
and compactness.

For $M=0$ the profiles on the circle are identical. At a common
maximizing time $t_*$ the differential of $f(\cdot,t_*)$ is nonzero
all along the circle by Hopf. The circle is an analytic regular level,
and two such intersecting circles would use the same maximal value
and time and hence coincide. All disk differentials of $f$ are
proportional along a given orbit of this kind, precluding intersection
with a transverse selection by $W\ne0$ at some time there.

Resonance cannot intersect either of the other types since it has
constant strength on each magnetic line. In the presence of a
resonant candidate $G$ is nontrivial in the solid, since otherwise
condition 1 of [resonance.md](resonance.md) would force the azimuthal
field. Choose a time $t_*$ with nontrivial analytic disk function
$G(\cdot,t_*)$. A smooth embedded circle in its zero set is analytic.
Indeed, in coordinates making the circle a smooth graph over the
first variable, choose the other coordinate direction generically
so that Weierstrass preparation applies. By the classical convergent
Puiseux theorem, on either punctured half-interval each branch of
the square-free polynomial is a convergent series in a finite root
of the absolute base variable. The graph follows a single branch
on each side, by disjointness of the roots there after shrinking.
Smoothness rules out a first fractional exponent and matches the
ordinary Taylor series on the two sides.

All these analytic circles give analytic tori by transport of the
analytic nonvanishing field. For resonance and $M=0$ the section
angle used originally need not itself be analytic. It carries no
additional information in those two cases. In resonance any angle
making $P$ a rotation works, since $F$ is independent of time and
its angular function is invariant under that rotation. In detail,
if the rotation number is $p/q$ in lowest terms, it has an angular
profile of $q\theta$ because it is invariant under $2\pi/q$.
For $M=0$ the profile is independent of the section angle.
Consequently the assertion about prescribed angles in the analytic
construction means the angle on each **transverse** candidate.
On the other two types any analytic rotation angle can be prescribed,
or one may just retain the helicity and the selection.

## 2. Finiteness

A nontrivial analytic function on a neighbourhood of the closed
disk has only finitely many distinct smooth embedded circles in its
zero set. Use the finite arcs in the Weierstrass argument of
[individual.md §1](individual.md) around each point of the zero set.
A circle meeting one such open arc contains the whole arc, by relative
openness and closedness. Its intersection with that neighbourhood
is determined by a subset of finitely many arcs and possibly the
central point. A finite cover by compactness proves the assertion,
even for intersecting circles.

This already handles resonance. In the $M=0$ case all section
two-forms $d_D f(\cdot,t_1)\wedge d_D f(\cdot,t_2)$ vanish on the
circle. They cannot all be zero identically in the presence of even
one such candidate, by the disk winding contradiction of continuation.md
§2. Use a nonzero one divided by $\omega$. The transverse candidates
are contained in the zero sets of $\mathcal T(\cdot,t)$ for every
$t$ by individual.md §1. This proves finiteness unless there is a
transverse candidate and the ambient triple product vanishes.

In that last case [individual.md §§1–2,4–5](individual.md) give
finite return of order at most three and an analytic annulus with
the required profile and $P$ a rotation in the analytic angle on
each circle. This is the only step here using the longer optional
theory, through finite return. With finite return assumed, the
annulus needs only (62) and its invariant averaged area, and the
order bound is from the mode and level-five arguments.

## 3. A smooth label fitting all the prescribed circles

Assume now that $P$ has finite order $q$. The interior fixed point
exists and is unique for $q>1$ by individual.md §5, and it lies in
each enclosed disk by Brouwer. All its other orbits have length
$q$. For $q=1$ choose any point $o$ in the innermost disk.
If the outer target is the boundary, $P^q=1$ extends across it by
analytic continuation, since the potential and bounded time maps
extend there. A small invariant extension is available by intersecting
the domains of the finitely many iterates. Take an invariant outer
circle beyond all targets, for example using the outer target's collar
in a metric averaged over the finite group. The new disk, including
an open margin, is still a section for a vacuum solid, by (1) and
compactness over one period.

Near $o$ use the squared radius in an analytic chart linearizing
the finite action as rotations. Such a chart is obtained by averaging
an ordinary centred chart after applying the inverse linear action
to its values, and by choosing a group-invariant inner product.
On a target circle $C_i$ choose the angle $\theta_i$ as in §1,
oriented positively, and prescribe a constant value and first differential
for a section label $S$ by
$$
         S|_{C_i}=s_i,\qquad
         dS|_{C_i}=c_i\,\omega(\,\cdot\,,\partial_{\theta_i}),
                     \qquad c_i>0 .                              \tag{75}
$$
Here $0<s_1<\dots<s_n$. If no angle is prescribed on a nontransverse
candidate, take normalized arclength in an analytic invariant metric.
The covector is analytic, positive outwards, annihilates the circle
tangent, and invariant since $P$ rotates the angle and preserves
$\omega$. Use an analytic transverse collar of the circle, extending
the value by the linear part in its normal variable. Average over
the finite group to obtain an analytic invariant regular label
near the circle with exactly (75). Prescribe a regular outward label
similarly at the extra outer boundary, with value larger than $s_n$.

Fill the remaining annuli smoothly. In detail, use regular level
circles in the collars just prescribed and around the centre. The
intervening closed annuli carry a free action of the finite cyclic
group preserving orientation and each boundary. On the quotient
there are two boundary circles and Euler characteristic zero by
the covering, so it too is a smooth annulus by the classification
of surfaces. In its product coordinates $v\in[0,1],\theta$, the
prescribed collars have constant endpoint values and strictly positive
$v$ derivative after shrinking. Interpolate with the linear function
of $v$ between those endpoint values. Near $v=0$ use a convex
combination with cutoff $\eta(v)$ going from one to zero with
$|v\eta'(v)|$ as small as desired, by stretching a cutoff in $\log v$.
The labels differ by $O(v)$, so the derivative stays positive.
Do the same with $1-v$ at the other end. Pull back to get a smooth
invariant $S$ with no other critical points and a definite minimum.

The angle requirement (75) is precisely enough. In the product
coordinates of continuation.md §1 the angular density relative to
$S$ at $C_i$ is $1/c_i$ in $\theta_i$, hence constant. The action
normalization therefore gives $\theta_i$ up to origin.

## 4. Analytic interpolation on the section

We give the upgrade explicitly to handle multiple curves of arbitrary
shape. First make an analytic chart on a large disk which takes
concentric circles to the $C_i$, without needing equivariance of
the chart.

Start with a smooth parametrization of the closed disk of §3 by
a round disk in a complex coordinate $\zeta$, taking the origin
to $o$ and the circles $|\zeta|=r_i$ to $C_i$. Use the Morse
chart near $o$ and the outward flow with $dS/dv=1$ elsewhere,
matching the radial flow on a small overlap by a convex combination
of vector fields. The parametrization can extend slightly past
the disk. Make its restriction to each target an analytic
parametrization, by changing the angle on that circle and interpolating
back to identity on disjoint bands. Indeed a positive circle
diffeomorphism has a lift $\theta+p(\theta)$ with $p$ periodic
and $1+p'>0$, so a cutoff factor between zero and one multiplying
$p$ preserves positivity.

For any analytic periodic function $\gamma(\theta)$ on a target,
write its Fourier series $\sum c_k e^{ik\theta}$. The expression
$$
 b_i(\zeta)=\frac{2r_i\zeta}{r_i^2+|\zeta|^2},\qquad
 E_i\gamma=\sum_{k\ge0}c_k b_i^k+
                  \sum_{k<0}c_k\bar b_i^{-k}                      \tag{76}
$$
is real analytic on the whole plane, componentwise for vector data.
Indeed $|b_i|\le1$ and the two power series have radius larger than
one by exponential decay. It has the desired trace and zero radial
derivative there. Lagrange polynomials in $v=|\zeta|^2$ now allow
arbitrary simultaneous analytic **values** on the targets. With
Hermite polynomials in $v$ and a second copy of (76) for the
$v$ derivatives they allow arbitrary simultaneous analytic **first
jets**, with tangential derivative of course fixed by the trace.

View the smooth chart as a map into Euclidean three-space. Subtract
an analytic interpolant of its target values. Divide the difference
by $\prod_i(v-r_i^2)$, which gives a smooth function by ordinary
one-variable division in each collar. Approximate this quotient in
$C^2$ on the closed disk by analytic functions, matching its value at
zero. For example convolve a smooth compactly supported extension with
shrinking Gaussians, then correct the small constant error. Multiply
back and restore the interpolant. Project the result analytically
to the section using the short $Y$-flow to $\chi=0$. This is defined
on a neighbourhood of the original compact disk and fixes the
section. The resulting map has the exact target traces and centre,
and is arbitrarily $C^1$-close to the starting embedding. It is an
embedding for a close enough approximation, by local invertibility
on uniform small charts and compact separation of pairs outside
those charts. Its image contains any preassigned slightly smaller
closed $S$-disk around all targets, by closeness of the boundary
and the fixed centre.

In this analytic chart the original smooth invariant $S$ has analytic
first jets on the prescribed circles by (75). Work on a slightly
smaller round disk if needed so $S$ is defined on its whole image,
leaving an outer margin around all targets. Apply exactly the same
construction to this scalar using **first** jets and division by
$\prod_i(v-r_i^2)^2$ instead. Match the value and differential at
zero by an affine correction to the approximation of the quotient.
This gives an analytic section function arbitrarily $C^2$-close to
$S$ on a compact invariant $S$-disk with a margin. Average it over
the finite group of $P$. All target jets and the central critical
point are retained because those jets were invariant.

For a close enough approximation the Hessian stays positive on a
small central disk and the gradient stays nonzero outside it. Use
an outer regular value between the largest target and the new
boundary values. All intervening levels are single circles by
the central minimum and regular product flow. Transport as in (1)
to get the analytic invariant definite label on the physical solid,
with all selections by (75). The same real lift of the rotation
number can be used on all these tori since the rotation number is
constant modulo integers by finite order. A common change of lift
just changes the marking of the helicities.

## 5. Infinite return with a supplied filling

Here the irrational radii are dense by continuation.md §4. If an
invariant circle took more than one value of the supplied action it
would meet an irrational circle between these values. By invariance
and closedness it would contain that whole circle, hence coincide
with it, a contradiction. And any other invariant label defined in
a collar is constant on each of the supplied circles there, by
density of the irrational orbits and continuity. If regular, it
therefore induces the same coframe angles up to the usual constant
changes on the torus. This proves the last assertion.
