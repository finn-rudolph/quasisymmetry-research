# A degree bound in the algebraic exception

**CLAIM for review.** In [algebraic.md](algebraic.md) the remaining
profile must have irreducible plane degree at most **16**. If the
gradient of pressure is zero on the torus the bound is **11**.
Moreover, above degrees **4** and **3**, respectively, all the
nontrivially varying families of zero-normal-displacement lines
are confined to a finite union of pencils on any interval as
specified below. A pencil consists of lines through one point,
allowing a point at infinity (parallel lines).

## 1. A small rank

Use the notation of pivot §§1–2 and algebraic §1. Choose a
connected interval of $g\ne0$ with nonconstant projective $h$
as justified in algebraic §1. Let $k$ be the dimension of the
real span of $(\lambda,b_1,b_2,d)$ over that interval. Then
$$
          1\le k\le3,\qquad k\le2\ \text{if }d=0 .
$$
Indeed at a maximum of $r$ use the two equations (3) of
pivot.md. Their left sides are independent linear functionals,
also on the subspace $d=0$, as $\mu>0$ there. Their values
are proportional to $1/h$ with coefficients independent of
the line. This gives at least one linear restriction, two if the
maximum is degenerate. Also $b\ne0$ on the interval. Other
stationary points can give additional restrictions in the
same way.

A noncircular analytic profile in this problem is contained
in an irreducible algebraic curve by algebraic.md if no true
symmetry occurs. Take its real irreducible equation $F$ of
degree $n$. It is irreducible also over the complex numbers,
since a decomposition into complex conjugate factors would
give two relatively prime polynomials vanishing on the
real analytic arc. We use the elementary fact that relatively
prime plane polynomials have only finitely many common zeros.
For instance the Euclidean algorithm over $\mathbb C(x)$
after clearing denominators gives a nonzero polynomial of $x$
in the ideal. On each exceptional vertical line some restriction
is nonzero or there would be a common factor. Thus any polynomial
of degree less than $n$ vanishing on the profile must vanish
identically.

Suppose $n>k+1$. Choose any $k+1$ distinct projective $h_i$.
A nontrivial linear dependence with coefficients $c_i$ of the
corresponding four-tuples gives $\sum c_i\Phi_i=c_*$ constant,
by (2) in pivot.md on any regular arc and meromorphic continuation.
Hence $Z=P/Q$ along the curve, with
$$
 Q=\sum_i c_i\prod_{j\ne i}h_j,\qquad
 P=c_*\prod_j h_j+\sum_i c_i G_i\prod_{j\ne i}h_j .                 \tag{1}
$$
Here $\deg Q\le k,\ \deg P\le k+1$. The denominator is nonzero
by the distinct lines, and by degree cannot vanish on the curve.
The function $Z$ has poles at the stationary radii so it is
not polynomial on the curve.

## 2. Forcing a pencil

Initially reduce $P,Q$ by their common factors. On the curve
we have
$$
                     P-QG=Qh\Phi .                               \tag{2}
$$
All the $\Phi$ extend to rational functions on the complex
curve, by their formula in $Z,h,G$. There is a **fixed finite**
set of exceptional points outside which all are regular. Indeed
they lie in the span of $1$ and at most $k$ of them by (2) in
pivot.md. Equalities first obtained on the real arc hold in the
function field by the common-zero observation above. Use the
denominator zeros for a basis, and include the finitely many
singular points and the points at infinity. Finiteness at
singular points follows by intersecting with a nonzero partial
derivative of $F$.

Take a line $h=0$ avoiding those points. On it $F$ has degree
$n$ and (2) makes the restriction of $P-QG$ vanish at every
root with at least the same multiplicity. At a simple intersection
this is immediate. At a smooth tangent intersection choose
coordinates with $h$ the second coordinate. Locally the curve
is an analytic graph $h=f(x)$, and the order of $f$ is the
multiplicity of the root on the line, by factoring the local
defining equation by $h-f(x)$ with a unit quotient. Equation
(2) makes the restriction of $P-QG$ to the graph divisible
by $f$. Replacing the second argument by zero preserves that
divisibility. Thus by degree $h$ divides $P-QG$ in the plane
polynomial ring.

But the reduced $Q$ is nonconstant. Unless the direction of
the line is one of the finitely many zeros of its highest
homogeneous part, the restriction of $Q$ has a root there.
That point is common to $P,Q$. These common points give only
finitely many more pencils. Including all exceptional points
and directions above proves the pencil assertion.

We may now take a smaller interval on which the projective
class of $h$ varies in a single pencil. Indeed the smooth
nonconstant path has a point with nonzero derivative and on
such an arc we can avoid the finitely many pairwise intersections
of distinct pencils in the projective plane of lines.
Keep the bound $k$ from the original interval.

## 3. Divisibility in a pencil

Use (1) again with all $h_i$ in this pencil and **without**
reduction. For every member $h$ of our family, $h$ divides
$P-QG$ as a plane polynomial. To see this in a parallel
pencil, choose coordinates with lines $x=\mathrm{const}$.
The restriction of $P-QG$ to each line is at most linear in
$y$. It vanishes at two distinct points there by (2), since
$h$ has at least two zeros on the real orbit by linked §1.
The meromorphic functions $\Phi$ are regular at those points
by pivot (1), which gives $r'\ne0$ there.

For a pencil through a finite point $q_*$, all $h_i$ are
homogeneous linear about that point. On $h=0$ in a linear
coordinate $t$ centred there, $P-QG$ has only terms in
$t^k,t^{k+1}$. If $q_*$ is off the real profile there are two
distinct nonzero roots as before. If $q_*$ is on the real
profile, all $G_i(q_*)=G(q_*)=Z(q_*)$ by pivot (1), since
$r'\ne0$. Thus the $t^k$ term is already zero. A second point
of the real orbit gives a nonzero root and again the restriction
vanishes. This proves divisibility, including for members whose
lines were used in constructing $P,Q$.

## 4. The final bound

We have obtained
$$
              Z=P/Q,\qquad \Phi=P_h/Q,\quad
              P_h=(P-QG)/h,\qquad \deg P_h\le k .
$$
Insert these into (1) of algebraic.md on the real orbit and
multiply by $r^2 Q^3$ (here $r^2=x^2+y^2$). The left side
is the polynomial
$$
     r^2 (Qq+P Jq)\cdot(Q\nabla P_h-P_h\nabla Q)
$$
of degree at most $3k+3$. The right is
$$
 -(Q^2+P^2)\big[\lambda P r^2+b\cdot(P q-QJq)\big]-d r^4 P^3
$$
of degree at most $3k+7$, or $3k+5$ if $d=0$. If $n$ exceeds
this bound all these equations are identities in the full
plane function field. But §§2–4 of algebraic.md rule this out.
The same rational $Z$ agrees with the profile value, and the
finite-dimensionality in §4 there holds in the plane as well
by the polynomials $P_h$ of bounded degree with one denominator.

This proves the bounds. For instance a further rank restriction
to $k=1$ at $d=0$ gives $n\le8$, with a pencil necessary above
degree two. These degree tests alone do not exclude low-degree
profiles.

