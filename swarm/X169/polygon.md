# Additional pressure rigidity for branches at arbitrary bending order

**CLAIM for review.** In [pair.md](pair.md) assume also full smooth
asymptotic expansions in powers of $u\downarrow0$ in the stated
gauges of the scaled problem, in every fixed smooth norm. The
expansions include the profile and parameters, with
$\sigma\sim c u^s$, $c>0$ and $s$ a finite positive integer.
As before the bulk equations and pair assumptions need only hold
along a physical sequence. No expansion of the inner radius is
assumed. These are hypotheses on a branch going to the cylinder,
stronger than analyticity of a field at one parameter.

**An asymmetric pair is impossible** unless, on a subsequence,

1. the limiting inner radius is positive,
2. the two lines are **distinct** $D_l=(-l,1)$ and $D_h=(-h,1)$,
   $1\le l<h\le3$, or in the linking marking the primitive
   reductions of $(l,m(l+1)),(h,m(h+1))$,
3. the regular Robin signal for each of $D_l,D_h$ has a zero
   at the limiting radius of the *other* level,
4. for positive integers $k_l,k_h$ specified below,
   $$
                       s\ \ge\
            \frac{h+1}{h-l} k_l+\frac{l+1}{h-l} k_h .              \tag{1}
   $$

Thus an outer QA level in this class cannot coexist with any other
angular level without true rotation. In particular **version I**
holds with all size relations and moving radii when at most one
of the three indices has a Robin crossing *anywhere* on the disk.
It also holds through $s\le2$ generally. The same reasoning works
in the smaller range $\lambda\le1/2$ without monotonicity of
pressure.md, with only one possible exceptional index, so **all
pairs** in such branches force actual rotation. No deduction from
vanishing jets to actual symmetry is needed for these statements,
as [pair.md](pair.md) or pressure.md already resolves the
common-helicity case and identifies the only possible inner lines.

The integers in (1) are the first orders with nonzero variation
in the indicated actual Fourier mode of $Y,Z$ in pressure (3).
In particular the minimum bending orders for the three unordered
pairs $\{1,2\},\{1,3\},\{2,3\}$ are $5,3,7$ respectively. These
are necessary conditions, without a claim that the surviving
pairs can solve further equations.

## 1. The polygon of first orders

By pair.md, in any asymmetric sequence pass to the inner line
$D_p$ with $1\le p\le3$, outer line different, and limiting inner
normalized radius $R\in[0,1]$. Use polarization under the two
independent shifts of label angle and fast time at the cylinder,
as in pressure §2 and stress §1. The frequencies below are the
integer pairs $(j,n)$, with vectors expressed in polar components.
Write $B_+=(1,1)$. Make the centrally symmetric convex polygon
(possibly a segment)
$$
       \mathcal P=\operatorname{conv}
       \{\pm B_+/s,\ \pm D_j/k_j:\ 1\le j\le3,\ k_j<\infty\}.
$$
An absent mode has order infinity and is omitted. Include only
$j=1$ for the smaller profile range mentioned above.

We claim that any nonzero coefficient of the variations $Y,Z,q$
in order $k\ge1$ at frequency $\beta$ has $\beta/k\in\mathcal P$.
The same holds for all the resulting oscillatory strength
coefficients in normalized coordinates. These are the Cartesian
coordinates and true angles of pressure §4. Their $u$ expansions
in every fixed smooth norm follow from the stated expansions
by Taylor's formula for the change of variables. The seed strength
has no oscillatory time coefficients.

Here are details of the induction. At zero bending all maps for the
bulk and the actual signal commute with the two shifts. The profile
changes and $\kappa$ have frequency zero. Explicit bending can be
regarded as a vector input in the rotating frame
$\sigma R(-t)e_1$, with frequencies $\pm B_+$ in polar components.
The constant shift only enters via the scalar $\sigma d_1$.
Thus at order $k$ all nonlinear contributions from lower orders
have normalized frequencies in $\mathcal P$, by the addition of
frequencies under products and the convex combination with weights
their orders. This rule extends to Taylor differentials of the
normalizations by equivariance as in pair §1, including the centre
shift. The seed terms without small factors have frequency zero.
The explicit linear bending term obeys the claim by definition.

Suppose a variation outside the polygon first occurs at order $k$.
Its equations are the homogeneous seed ones in its own index.
Stationary variations at this order are just $y\mathcal H q$
in the mean gauge, with zero $Z$. Constancy of the outer $S$
forces each such nonconstant boundary mean to vanish since the
seed derivative there is one. For $n>0$ use the regular linear
signals of [stress (1)](stress.md) and conjugate for $n<0$.
If $\beta$ is on the inner line, its strength must vanish at the
outer radius since the outer line differs. Otherwise it must vanish
at the limiting inner radius $R$. More precisely in the latter
case use the actual trace coefficient divided by $u^k r^{|j|}$
at the moving radius $r$. It has the stated continuous divided
limit even when $R=0$, by Cartesian Taylor subtraction through
$|j|$ derivatives. The lower-order coefficients in that index
all vanish identically since $\mathcal P$ contains zero. For
$j=0$ the homogeneous signal is spatially constant, with vector
variation zero, hence vanishes by this trace. For $j\ne0$ the
only possibilities for a regular nonzero mode with that zero
trace are the translation (removed by the anchor) and the listed
$D_j$ by stress §1. The latter are inside the polygon by definition
of $k_j$. This proves the induction. It also proves the assertion
for the actual signal and shows each order has finite frequency
support. The shape of the outer waveform need not have been
expanded separately.

## 2. Every vertex is forced to be an allowed line

At any vertex, a contribution from positive orders adding up to
a point on that vertex must use that same vertex in **every**
factor. In particular at a primitive frequency on a vertex ray
there are no nonlinear terms, as no integral frequency is a
strict fraction of the primitive one. Higher-order occurrences
of explicit bending also cannot contribute at the vertex.
Any contribution of a positive order with frequency zero would
put the result strictly away from the vertex.

The point $B_+/s$ is **not a vertex**. Otherwise in the index
$B_+$ at order $s$ the system would just be the linear one with
the explicit direct bending source. The translation test
[pressure (8)](pressure.md) gives a strictly positive real strength
coefficient divided by radius everywhere, including at zero,
since $c>0$. This contradicts the inner $D_p$ trace with the same
Taylor subtraction as above.

Now take any vertex $D_j/k_j$. The corresponding first coefficient
is a nonzero homogeneous solution in that index. At its double
$2D_j$ at order $2k_j$ the only nonlinear source is the square
of that first coefficient. This holds also in true-angle signals.
In this positive-time pair of coefficients the means have no
variation and conversion to true angles gives exactly the same
two coefficients, as in pressure §4. There is no need to discard
any possible homogeneous solution at the second order.

If both selected lines exclude $D_j$, the same trace argument
as in pair §4 now gives a contradiction. The regular first
signal divided by $r^j$ is nonzero at zero. If $R=1$, the two
values of the first coefficient at the two radii give a double
zero in the limit by $C^1$ convergence of the actual coefficient
divided by $u^{k_j}$. Every positive Robin zero is simple.
For $0<R<1$ the two vanishing first and doubled signals give
precisely the impossible two-trace equations of [wide.md](wide.md),
or of [radial.md](radial.md) in the smaller profile range.
Thus for each vertex, eventually one of the two selected lines
must be that vertex line. This includes varying outer lines, by
taking a contradictory subsequence otherwise.

A polygon containing $B_+/s$ but without any vertex there or
in the opposite direction needs at least two distinct vertex
lines, since all the $D_j$ have different slopes from $B_+$.
There can be only two. They must therefore be the two actual
selected lines $D_l,D_h$. The one vanishing trace on the other
level gives the asserted Robin zeros and excludes $R=0$ by
the outer vertex tested at the inner level. Finally
$$
       B_+=\frac{h+1}{h-l}D_l-\frac{l+1}{h-l}D_h .
$$
Membership of $B_+/s$ in the convex hull of the four vertices
is exactly (1). This proves the stated restrictions.
