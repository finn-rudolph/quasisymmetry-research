# A fifth-order test with no waveform assumption

**CLAIM for review.** Under [pair.md](pair.md) or [free.md](free.md)
assume smooth convergence and
$$
        \|U-R(t)y,Z\|_{C^{20}}=O(\sigma^\gamma),\qquad \gamma>1/5.
$$
Then in an asymmetric sequence the inner line $D_p$ and a Robin
zero $W_q(R)=0$ at its positive limiting radius must have
$\{p,q\}=\{1,3\}$. In particular **all pairs force rotation**
in the entire nonmonotone range of free.md. The same is true
under $o(\sigma^{1/5})$ in every fixed smooth norm.

## 1. The actual inner waveform

Set $u=\sigma^{1/5}$. By interpolation with arbitrarily high
bounded derivatives the deviations are $o(u)$ at every fixed
smooth order. Pass to fixed distinct lines, the inner one $D_p$,
and inner radius tending to $R>0$, by pair, inner, tiny and
lattice. Use the gauges of [fourth §1](fourth.md). The arguments
of fourth §2 with $u$ in place of $\eta$ give

* $o(u^2)$ globally outside the outer line and the six indices
  $\pm D_i$,
* $o(u^2)$ globally in **each fixed oscillatory index** outside
  the six, even on the outer line.

Indeed the residuals at the current unbent seed are $o(u^2)$
after subtracting the linear parts, and bending is $u^5$.
For the second assertion a coefficient of magnitude at least
a constant times $u^2$ after taking a subsequence would give
a homogeneous nonzero solution with forbidden inner trace after
normalization, exactly as in fourth §2. The stationary variation
after constant normalization is $o(u^2)$ by the mean equation.
These estimates include the oscillatory outer target as an input,
by taking the trace of the strength in true angles.

Let $A^{\rm in}$ be the oscillatory inner true strength variable
$F$ on the line $kD_p$. Then in every fixed smooth norm
$$
   A^{\rm in}_{|k|\ge2}=o(u^2),\qquad
   A^{\rm in}_{|k|\ge3}=o(u^3).                                  \tag{1}
$$
The first assertion is the off-outer estimate. To see the second,
project the outer equations at the same seed to the entire
indicated subset $|k|\ge3$. Its anchors and linear boundary
target vanish. The cubic remainder is $o(u^3)$. In quadratic
terms any factor outside the outer line and the six already
suffices. Two outer-line factors cannot contribute. Two of
the six have time sum of magnitude at most two. For one of
the six and one outer-line factor, the latter must belong to
a **fixed finite set**, since a translate of the outer line
meets the inner line at most once. Its time index has absolute
value at least two, so the fixed-index bound applies. Thus the
entire projected quadratic term is $o(u^3)$. These projections
are bounded by shift averaging and subtraction of finitely many
indices. The linear estimate of pair §1 proves the assertion
for the unknowns, and the same argument for the true-angle map
proves (1), uniformly at the moving rim.

## 2. Use the inner circle as boundary

Restrict and normalize as in pressure §5 using the actual inner
normalized radius for the dilation. Bending is now comparable
to $u^5$, and the deviations are still $o(u)$ by smooth
regauging. The true boundary waveform keeps (1), since the
change is by angular origins and a bounded scalar multiplier.
Use the following costs in the **actual frequency lattice**.

* For $i\in P(R)$ of [inner.md](inner.md), give $\pm D_i$
  cost one. These are the only negative anchors needed on this
  disk. Translation is normalized out.
* Give each $kD_p$, $k\ne0$, cost $\min(|k|,3)$.
* Give bending cost five. Use minimum summed cost for words
  in the listed frequencies and infinite cost for unreachable
  indices. The origin has cost zero.

The part of the unknowns at cost at least $j$ is $o(u^j)$ for
$j=1,2,3,4$. Indeed use lattice §1 with the trivial subgroup,
and treat the inner target as an input as in wave §2. Projections
to costs below any of these cutoffs are finite unions of points
and translates of the inner line with finitely many points removed,
hence bounded. At $j=1$ use initial smallness. At subsequent
steps the anchors disappear. Expand at the unbent current seed
through degree $j-1$, including the oscillatory target with
bounds (1). Linear target inputs in this tail have the required
size. Nonlinear terms with a previous tail factor have an extra
$o(u)$ factor. Otherwise the summed input costs must reach $j$
by shift equivariance, so induction gives the bound. Zero-index
deviations count as small factors too. The linear estimate proves
the step. The same proof works for the true geometric stress
factor after removing its frame shift and seed as in fourth §4.

The inner scalar stress factor $G$ has only nonzero multiples
$kD_p$ and inherits (1) since $h=1+2\kappa F$ and $S$ is
constant there. The product with the remaining geometric
factor must sum to $-B_+$ in fourth (6). We claim its cost is
at least five unless the stated pair 13 occurs.

For $p=1$ with $3\notin P(R)$ the only generators off the
inner line are $\pm D_2$. In the basis $D_1,D_2$ one needs
$B_+=3D_1-2D_2$, hence at least two off-line and at least
three on-line units of cost, even with truncation at three.
For $p=3$ with $1\notin P(R)$ use
$B_+=4D_2-3D_3$ instead. For $p=2$ a word of cost below five
using a harmonic $|k|\ge3$ cannot reach the required transverse
weight $|j+2n|=3$ with the remaining one unit. Without such
harmonics split doubles into singles. The length must be odd
by time parity. The only word of length at most three giving
$B_+$ is $2D_1-D_3$, which lacks the required scalar $D_2$
factor. This proves the claim.

Split the scalar into costs one, two and three. For each its
partner has cost at least four, three and two respectively.
Thus the whole average is $o(u^5)$, including the explicit
$o(\sigma)$ frame errors. This contradicts fourth (6) since
the inner line is non-QA and the rescaled volume integral is
strictly positive. This proves the result.


## 3. If the first crossing is absent

The same proof gives a stronger necessary condition for the
unordered pair 23 when $1\notin P(R)$.

* For $p=3$ an asymmetric pair is impossible if $\gamma>1/7$.
* For $p=2$ it is impossible if $\gamma>1/6$.

Here $R>0$ is still automatic by inner and tiny. Replace 5 by
$J=7,6$ respectively, $u$ by $\sigma^{1/J}$, and prove the
cost estimates through $J-1$. Nothing changes in (1) or in the
linear and fixed-index arguments. In the finite projections,
words of total cost below $J$ can use at most two factors from the infinite
family of harmonics of cost three, since $J\le7$ and at cost
six two such factors just give a subset of the same line
(in fact the whole line, by taking opposite large indices).
Thus all projections remain bounded as before. In
$B_+=4D_2-3D_3$ the off-inner generator must occur at least
four or three times respectively. In either case the on-inner
contribution costs at least three. Hence the product needs
cost $J$, impossible by the same stress identity. For $p=2$
the fourth and higher inner harmonics have only the cubic bound
(1), accounting for the loss of one order.

