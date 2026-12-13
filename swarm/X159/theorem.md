# Quadratic transport is impossible on the regular disk

**X159, CLAIM with exact internal checks.** In the real Taylor
problem of [the brief](BRIEF.md), the degree-two transported
pair vanishes if the degree-one transported pair vanishes. This
holds for **both $q=2$ and $q=1$**, with the Riccati equation and
all ten disk identities through level six. Neither spatial closure
nor a symmetry assumption is used.

The hypotheses include $k>0$, nonzero constant $n=w/g$ for
$w=p_*/q$ in lowest terms, the normalization
$B_0=\eta=1,\ I_0=0$, zero transform derivatives, and the same
real profiles throughout. In particular $p_\psi(0)$ is free.
We remove the flux mean and work with the difference of the
radial covariant component from the particular solution.
We also use the phase gauge $c_{03}=0$ of
[X152 §1](../X152/axis.md#1-necessary-rows-directly-from-the-embedding).
The flux-dependent translations of the angles preserve each
allowed mode space, the absence of a first pair and nonvanishing
of the second pair. They may shift the free quartic coefficients.
At denominator one the first-degree term is particular by
hypothesis. Both degree-three pairs may occur, simultaneously
and with arbitrary phases. At denominator two they are absent.
Both degree-four pairs are allowed throughout. We use the actual
forced shape recurrence of [X152](../X152/axis.md#1-necessary-rows-directly-from-the-embedding).
For example the change to $C_{32}$ is $-b_{22}/2$. A proof
using the original particular polar flow at every order would
miss this change.

## Proof

Argue by contradiction with $a_{22}^2+b_{22}^2>0$. Use
$$
 D=d/dl,\quad X=-n\sigma,\quad p=D\log k+X,\quad
 T=\tau-I_2+n/k^2,\quad G=p^2+T^2 .
$$
Our only differential in this display is in the Taylor variable.
All identities hold in the fraction field of the series. Put
$\xi=\exp(Inl)$ with $I^2=-1$ and choose its growing direction
at a clock endpoint. A change of origin is absorbed in the
nonzero constants of the degree-two exponentials. An endpoint
means a zero or pole of the clock on a function field model,
with no assertion about large values on the real Taylor arc.
Write $\alpha=DG/(2G),\ \beta=(pDT-TDp)/G$ for the two polar
rates in the proof, keeping the physical transported coefficients
separate from this use of $\beta$.
In the field $G\ne0$, even if it vanishes at the center of the
germ. Indeed $G=0$ would give $p=T=0$ by reality. Then Riccati
gives $D^2k=-n^2k+n^2k^{-3}$, making
$(Dk)^2+n^2(k^2+k^{-2})$ constant, contrary to X152's algebraic
exclusion used in step 1. The $p$
chart is used only when $p$ has a pole, or near a nonzero
normalized $p$ direction. The $X$ chart also allows $p$ identically
zero.

1. [Theorem B](bounded.md) uses
   [X152's reviewed dimension and algebraic results](../X152/REVIEW.md),
   including the exclusions at constant Taylor curvature and when
   $k,Dk$ are algebraically dependent. We are left with dimension
   two or three, with $k,\xi$ independent. At a clock pole over
   generic $k$ with $X$ bounded, or over generic $k,X$ in
   dimension three, the [signed chart](chart.md) gives an
   equilibrium on a curvature section. This includes the shifted
   exceptional residue where the growing coefficient cancels.
   [Lemma S](section.md) forces a positive invariant branch and
   follows it to [the fast point](fast.md). There a compatibility
   at orders five and six fixes the leading clock even on a
   surface. Thus only a surface remains, finite over
   $\mathbb C(k,\xi)$, and $X$ has a pole at every clock endpoint
   over generic $k$.

2. At each such pole [Lemma T](steep.md) rules out $T$ larger than
   both $p,X$. [Lemma P](large.md) then gives, for a positive
   rational power $\rho$ of the growing clock,
   $$
           X\sim B\rho/k,\qquad p,T=o(X),\qquad B\ne0 .
   $$
   It uses [the signed test with infinite tilt](wide.md), where
   keeping $1/X$ changes which branches can reach the fast point.

3. [Lemma M](moments.md) combines four bilinear leading identities
   at these poles. In particular when $G$ has a pole, both
   $p\pm iT$ have constant leading coefficients at their respective
   orders, and $d_2/(G X^3)$ and $(p-In)d_2/(G X^3)$ tend to zero,
   where $d_2=b_{22}$. [Lemma O](ordinary.md) proves that some
   clock endpoint over generic $k$ must indeed have a pole of $G$.
   The argument first excludes algebraic $G$ using the unchanged
   quadratic row. It then transfers the pole and lift tests of
   [X153](../X153/REVIEW.md) at ordinary clock values, checking
   where the new terms enter. This step lets us choose the pole
   on a complete generic curve, even if other clock places have
   vanishing norm.

4. At this pole put $c=1/X,\ m=1/k^2,\ y=k^2/G$ and
   $z=d_2 y c^2/n$. Although $n c m z$ tends to zero, $z$ itself
   has no prior bound. [Lemma I](inverse.md) treats a pole or a
   nonzero residue of $z$ by replacing the amplitude by its
   reciprocal. Subtracting a derivative of the quartic from the
   next equation removes the amplified term. The resulting
   negative branch has a single possible moving norm curve,
   incompatible with the linear and quadratic tests there.

5. Thus $z\to0$. [Lemma H](horizon.md) classifies negative
   branches on the finite section. The pure amplitude line is
   already excluded by Lemma I. The other option is the moving
   curve (H2), now with $z=C y^2/(1+d_{\rm prof}y/12)$.
   [The normal tests](normals.md) exclude its lifts for every
   profile, including $d_{\rm prof}=0,-3/4,-21/11,-3/8$.
   At $-3/4$ the jet column on a reference graph separates two
   successive orders. Projecting off the linear terms uniformly
   in the auxiliary parameters is essential here.

These alternatives are exhaustive. This proves the claim.

The newly analyzed transcendental cases use only the base row
and $Q_2,C_{32},Q_3,C_{43}$ after the dimension reductions.
The level-six hypothesis remains in force for the earlier results.
In particular direct cubic terms are carried in the last of those
four rows, or bounded there before passing to a section. The
quartic oscillators affect later equations and never need to be
set to zero.

## Consequences and limits

Under the smooth filling assumptions of the brief the geometric
interface of [X151](../X151/applications.md) supplies this normalized
regular disk. A nonzero second transported jet has constant positive
squared amplitude along the axis by transport. Its Taylor germ
would contradict the claim. At $q=2$ neither a first-degree nor a
third-degree mode is resonant. The particular-through-three conclusion
of X151 now applies, with arbitrary quartic transport, and gives a
circle. At $q=1$, assuming the first-degree pair absent, use also
the [reviewed cubic exclusion](../X152/REVIEW.md) or the separate
[X158 result](../X158/theorem.md). The circle-to-rotation statements
of [X154](../X154/circle.md) and [X155](../X155/continuation.md)
then apply in their respective hypotheses. A genuine first-degree
pair at $q=1$ remains outside this argument. The conclusion about
the smooth problem uses the specified geometric and continuation
results in addition to the finite obstruction.

## Checking the calculations

From the root run

~~~sh
bash swarm/X159/verify.sh
~~~

The [driver](verify.sh) calls the workstation wrapper sequentially
with the 2 GB limit and one thread. It rebuilds the polynomial
charts and regenerates the linked transcripts. Rational bases
use SymPy or the checked Singular interface. Where primes select matrix
pivots the decisive identities are multiplied out over the
rationals. The script is an internal check of the calculations.
The written arguments, including which valuations and invariant
sections are possible, and the transfers from the reviewed lower
results require a referee.

For a check across engines, [engine.py](engine.py) compares X152's
particular specializations of the four raw reduced rows with the
X87/X151 construction after the same choice of gauge. Then it
checks the forced changes to the field and quartic, the direct
fifth-order correction and its regrouping in the reciprocal chart
([transcript](engine.txt)). The second calculation at the fast
equilibrium in [fastfree.py](fastfree.py) keeps the order-two
integration constant free to allow the new order-three forcing.
