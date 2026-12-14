# Pressure pairs with controlled outer waveforms, at arbitrary relative amplitudes

**CLAIM for review.** This gives the exclusions of
[polygon.md](polygon.md) and [cubic.md](cubic.md) for actual smooth
sequences under a hypothesis on the **outer trace only** in addition
to [pair.md](pair.md). It includes trigonometric polynomials with
bounded frequencies and arbitrary amplitudes, but the outer waveform
may also have infinite spectrum. The geometry can converge at any
rate, even arbitrarily slowly compared with the bending, and distinct
modes may have arbitrarily different orders of smallness. No expansion
in a parameter, initial variation or closeness of the inner radii to
one fixed positive radius is assumed.

## 1. Statement

Consider any asymmetric sequence as in pair.md, passing to an inner
line $D_p=(-p,1)$ with $p=1,2,3$ as required there. The true-angle
outer waveform $A$ is that of $F=(h-1)/(2\kappa)$ in pressure §1,
equivalently an affine function of the inverse squared strength on
the selected torus. Its nonconstant part is on a different line.
Split it into four pieces $A_k$ by indices $(j,n)$ with
$$
                    \min(4,|j+pn|)=k,\qquad k=1,2,3,4 .
$$
Assume for every fixed $l$ that
$$
       \|A_k\|_{C^l}\le C_l
           (\|A_k\|_\infty+\sigma^{\,4/(p+1)}),\qquad 1\le k\le4 .    \tag{1}
$$
Derivatives are in both true angles. In particular (1) holds
for any fixed smooth waveform up to a varying amplitude and phase
at fixed cell indices, and for arbitrary waveforms in any fixed
finite frequency range. For bounded outer indices of the generator
only the fourth block can require a condition, since each of the
others contains at most one conjugate pair in a fixed range.
An arbitrary tail of size $O_l(\sigma^{4/(p+1)})$ at each fixed
order is permitted as well. If a hypothesis independent of the
inner line is desired, impose (1) for $p=1,2,3$.

Then, along a further subsequence, the following are necessary.

1. The outer line is $D_q$ with $q\in\{1,2,3\}$ different from $p$.
   The inner limiting radius $R$ is positive. The regular Robin
   signals of $p,q$ vanish at $1,R$ respectively.
2. Put $r_0=|q-p|$. Let $\delta_i=|[y\cdot Y]_{-i,1}|_{r=1}$ in
   the original outer gauge, and put
   $$
        a=\delta_p,\qquad
        b=|[A]_{-q,1}|+
           \mathbf 1_{\{W_q(1)=0\}}\delta_q .
   $$
   Here $W_i$ is the regular Robin signal with a nonzero normalization.
   Both $a,b$ are positive eventually and tend to zero. We have
   $$
     \boxed{\ \sigma\le C a^{(q+1)/r_0} b^{(p+1)/r_0}\ } .          \tag{2}
   $$
   The outer waveform after removing its mean and first harmonic
   is $O(b^2)$ in every fixed smooth norm. If $W_q(1)\ne0$ its
   leading normalized shape must therefore be a **single sinusoid**.
   If $W_q(1)=0$ the second harmonic must have magnitude comparable
   to $b^2$. Both statements have inner analogues with $p,a,R$.
3. In the pair $\{1,3\}$, **$p=1,q=3$ is excluded**. In reverse
   order one must have $\sigma\asymp a b^2$, with a fixed limiting
   relative phase as in cubic §1, $R<e^{-4}$, and a further
   $D_3$ Robin zero strictly between $R$ and one.

Consequently in the range of pair.md every pair satisfying (1)
forces rotation unless **both** lines are distinct members of the
three listed and their profile, size and shape meet these restrictions.
For example all pairs with an outer QA torus of controlled waveform
are covered, and so are all pairs in the smaller range
$0\le\lambda\le1/2$ of pressure.md without monotonicity. The proof
works in that range with only the $D_1$ negative kernel. This
includes a second way of excluding pairs with X148's particular
two-harmonic QH design as the outer torus when its line has a
nonzero regular outer signal. The statements concern a class of
fields, independent of X148's own isolation result.

## 2. Project relative to the inner line using the outer estimate

Use the group shifts annihilating $D_p$, so the signed weight is
$-j-pn$. Apply [lattice §1](lattice.md) with one change. Take the
constant part of $A$ as the reference target and treat its other
four pieces as **additional inputs** at their assigned costs $k$.
The projected background is the part of $X=(Y,Z,q_*)$ on the
inner line, with zero bending. The outer estimate is still the
one on the full disk, with anchors only at the translation
(normalized out) and the $D_i$ with $W_i(1)=0$.

Let $u$ be the maximum of
$$
 \sigma^{1/(p+1)},\qquad
 \delta_i^{1/|i-p|}\ (i\ne p,\ W_i(1)=0),\qquad
 \|A_k\|_\infty^{1/k}\ (1\le k\le4).
$$
It is positive. By (1) the new inputs have size $O(u^k)$ in
all needed norms. For cutoffs $k\le4$ the induction of lattice §1
gives
$$
          \|X_{\{|j+pn|\ge k\}}\|_{C^l}=O_l(u^k) .                  \tag{3}
$$
Indeed the boundary map is linear in the target at fixed geometry.
Its variations have the same addition of weights by shift
equivariance, now treating the target itself as an input.
A fourth-block term costs four even when its actual weight is
higher, which suffices up to cutoff four. Taylor composition
with the target consumes only finitely many derivatives for each
estimate. The initial interpolation absorbs the quadratic error
as in pressure (5). The true-angle signal satisfies the same
estimates. The weight zero background may be arbitrarily larger
than $u$, but tends to the seed in every needed norm.

Take the lowest assigned cost $k_0$ with positive limiting
normalized input size, after a subsequence as in lattice §1.
For the $A_k$ use their sup sizes. The divided pieces
$A_k/u^k$ have convergent subsequences smoothly by (1) and
Arzelà–Ascoli. They have nonzero limits precisely for positive
normalized sizes. The leading projection in (3) at $k_0$
thus solves the seed linear equations with these possible
boundary values in addition to the possible direct bending.
As in lattice §1 the lower normalized tails tend to zero,
and contributions at greater costs disappear.

On the inner torus the signal from **every** surviving
nonzero weight must vanish. For $R=0$ interpret this by division
by radius to the absolute angular index as in polygon §1.
Convergence in every fixed order is available in (3) so this
works for each fixed index separately. For the translation the
forced first signal divided by radius is strictly positive for
positive normalized bending, by pressure (8), also at zero.
Thus bending does not survive at $k_0$. For the other indices
the seed spectrum [stress §1](stress.md) leaves just the $D_i$
and conjugates, with $R>0$ and $W_i(R)=0$. Indeed the
angular-zero homogeneous strength is a spatial constant and
the regular leading coefficient at zero of any other nontrivial
signal is nonzero. A nonzero boundary input must appear in the
linear signal, and a nonzero anchor yields a nonzero mode.
Hence there is a survivor and $k_0\le2$.

Now take either extreme surviving $i$. The doubled weight has
absolute value $2k_0\le4$. The divided doubled signal exists
after subsequences and has just the pure square as nonlinear
source in actual index $2D_i$, by the argument of pair §3.
This statement uses only the bulk equations and the true-angle
signal, so a target input does not enter as an additional bulk
source. If the outer line differs from $D_i$ then both $D_i$
and $2D_i$ must vanish on both selected levels. This contradicts
pair §4. Hence the extremes coincide and the outer line is
exactly the survivor $D_q$. In particular $k_0=r_0$. The
nonzero normalization of this mode says precisely
$b\asymp u^{r_0}$ with the definition in §1. Indeed its
normalized outer signal is nonzero if $W_q(1)\ne0$ and
otherwise its endpoint displacement times radius is nonzero
by simplicity of the Robin zero.

This proves (3) with $u$ replaced by $b^{1/r_0}$ and proves
the outer shape bound, since every higher harmonic has absolute
weight at least $2r_0$. In the case $W_q(1)=0$ both limiting
first traces vanish. The radii are then distinct by the
difference quotient and simplicity at one. The doubled limit
must be nonzero at the outer radius by the signed two-trace
obstruction in wide.md. This proves the assertion about the
second harmonic. The same argument relative to the **outer**
line $D_q$ is already in pair §3, using the actual target as a
fixed input there. A least-cost survivor must now be $D_p$.
It gives $a>0$ eventually and
$$
       \|X_{\{|j+qn|\ge k\}}\|_{C^l}=O_l(a^{k/r_0}),
               \qquad k\le4 .                                     \tag{4}
$$
For clarity use the minimum of each absolute weight and four
as the cost in that proof. Bending has cost $q+1$ and each
off-line negative anchor has cost $|i-q|$. The same analysis
of the true-angle signal proves the inner shape claims,
including the nonzero doubled limit if $W_p(R)=0$.


## 3. An estimate with two small numbers

Write the signed integer weights as
$$
     l(j,n)=j+qn,\qquad h(j,n)=-j-pn .
$$
Thus in $(l,h)$ coordinates the modes $D_p,D_q$ are
$(q-p,0),(0,q-p)$ and $B_+$ is $(q+1,-p-1)$.
Use a pair of positive bounds $x,y\to0$ with
$x\ge a^{1/r_0},\ y\ge b^{1/r_0}$. In this section $y$ denotes
a number, not the planar coordinate. Suppose also
$$
 \sigma=O(x^{q+1}y^{p+1}),\qquad
 \delta_i=O(x^{|q-i|}y^{|i-p|})
         \quad(i\ne p,q,\ W_i(1)=0).                              \tag{5}
$$
The hypotheses on the anchors at $p,q$ follow by construction.
Every target frequency has $l=0$, with $|h|$ tails bounded to
cost four by (3) and (1). For integers $0\le i,j\le4$, $i+j>0$,
let $P_{ij}$ keep the frequencies $|l|\ge i$ and $|h|\ge j$.
These are bounded smooth-norm projections by subtracting finitely
many weight projections in each variable. We claim
$$
             \|P_{ij} X\|_{C^k}= O_k(x^i y^j)                       \tag{6}
$$
for every fixed $k$, and similarly for the true-angle maps and
signals in their tensor rotation actions.

Here are details to handle arbitrarily different scales.
Use the background given by the full two-shift average of $X$,
zero bending and constant target. Its differential in $X$
preserves each frequency separately. The remaining inputs are
the nonzero-frequency unknown, bending, and the nonconstant
target. The pure bounds $i=0$ or $j=0$ in (6) have already
been proved. Write $x\ge y$ after a subsequence, interchanging
the roles of the two weights and bounds if needed. This
interchange means only a different ordering of the expansions,
keeping the same reference operator and target. All the
remaining inputs have norm $O_k(x)$ by the pure bounds.
Treat the explicit bending as an input vector in the rotating
frame of weights $\pm(q+1,-p-1)$ and possibly also a scalar
of size $O(\sigma)$ at zero weight coming from the constant
translation. The scalar can be incorporated into the background
or kept as a small zero-weight parameter. The shift rules of
pair §1 apply in either convention.

Prove the mixed cases by induction on $i+j$. Apply the
outer estimate at the averaged background to $P_{ij}X$.
Its anchors have the required bound by hypothesis and the
normalizations. The projected linear terms in the other inputs
have the bound by (5) and the target bounds. We explain why all
nonlinear terms have it too, in every fixed needed data norm,
using only finitely many higher smooth norms at lower steps.

Split the remaining inputs into $C$ with second weight zero
and $D$ with second weight nonzero, where second refers to the
smaller number $y$. They have sizes $O(x),O(y)$ respectively.
Expand first in $D$ through degree $i+j$ about the background
plus $C$. The remainder $O(y^{i+j+1})$ is $o(x^i y^j)$.
The term without $D$ vanishes under projection. In each term
split $D$ into its exact second weights below $j$ in absolute
value and the tail at $j$. Assign factors the costs of their
absolute second weights truncated at $j$. The term projects to
zero if the sum is below $j$, since even at the background plus
$C$ the map respects second weights. Otherwise the product
has at least $y^j$ by the pure estimates. Expand the differential
in $C$ through degree $i$. The resulting errors of size
$O(x^{i+1})$ times these products are $o(x^i y^j)$.

In the remaining finite products at the averaged background
also split all inputs into exact first weights below $i$ in
absolute value and the tail at $i$. To contribute, their
truncated first costs must sum to at least $i$. For a factor
with costs $i',j'$ the induction supplies $O(x^{i'}y^{j'})$
unless both equal $i,j$. In that case in any nonlinear product
use the bound $O(x^{i-1}y^j)$ for this factor and $O(x)$ for
one other factor. All split projections are bounded in each
fixed norm, including these weakened estimates. This proves
the asserted bounds on the nonlinear terms. The expansion
uses the regular smooth maps of pressure §§1,4, so an arbitrary
fixed finite loss of derivatives at a step is harmless. At
the first mixed step both required pure estimates hold in
every fixed norm. This proves (6) and, by the same argument
for maps without an inverse estimate, its true-angle version.

A useful consequence concerns the **limits in a single
actual frequency** with absolute weights $i,j\le4$, divided
by $x^i y^j$. Take subsequences with all needed divided
coefficients converging in fixed smooth norms. Then in a
nonlinear product only factors whose signed weights add without
cancellation in **each** coordinate can contribute. A small
zero-weight factor also gives zero in these limits.
To justify this for infinite frequency tails, repeat the two
expansions above with (6) available at the current step too.
A participating factor already in the first tail at $i>0$
precludes any other factor with nonzero first weight, since
that would furnish an extra $x$ by (6). If it is the only such
factor then its first weight must be exactly the output first
weight. The same holds for a second tail at $j>0$. If a desired
output weight is zero, use threshold one to split that coordinate
and discard all products using a nonzero weight there. In this
case one may take the first expansion through degree $i+j+1$
and the second through $i+1$, with no projection requirement in
the zero coordinate. Any extra power tends to zero. This proves
the rule, including on either weight axis. It applies to the
bulk, boundary, true-angle maps and to further smooth products
of these quantities.


## 4. Removing the extra hypotheses on the size of the generators

Set $x_0=a^{1/r_0},\ y_0=b^{1/r_0}$. Let $i_*$ be the third
index, the one different from $p,q$. Put
$$
 C_*=|q-i_*|,\qquad D_*=|i_*-p|.
$$
If $W_{i_*}(1)\ne0$ omit the last entry in the following maximum:
$$
 t=\max\left(1,\
     \left(\frac{\sigma}{x_0^{q+1}y_0^{p+1}}\right)^{1/(p+q+2)},\
     \left(\frac{\delta_{i_*}}{x_0^{C_*}y_0^{D_*}}\right)^{1/(C_*+D_*)}
                                                   \right).
$$
Then $x=tx_0,\ y=ty_0$ satisfy (5) and still tend to zero.
Indeed (3),(4) and their choices of scales give separately
$\sigma=O(\min(x_0^{q+1},y_0^{p+1}))$ and
$\delta_{i_*}=O(\min(x_0^{C_*},y_0^{D_*}))$. For example
the contribution to $t x_0$ from bending is at most
$C x_0^{(p+1)/(p+q+2)}$ by using the $y_0$ bound.

Suppose $t\to\infty$ along a subsequence. In all the divided
limits from §3 the first $p,q$ anchors and all the nonconstant
target coefficients now vanish. The only possible nonzero
normalized generators are the third anchor and direct bending,
and at least one of these survives by the maximum. In the
rectangle of weights $|l|,|h|\le4$ every nonzero limiting
coefficient away from $(0,0)$ must be generated by those
survivors through signed sums without cancellation in either
coordinate. Indeed induct on $|l|+|h|$ using the rule of §3.
An unforced coefficient at any frequency not generated from
lower ones solves the homogeneous linear seed problem with
zero boundary and zero anchors, hence vanishes by estimate §1
and pair §1. This also holds if an assigned generator had
vanishing normalized size, unless products contribute at its
frequency. The true-angle signal has the same support property.

In actual index $B_+$ no product of the third mode can contribute
since they are not collinear. A product using bending and
another nonzero factor cannot contribute at $B_+$ either.
The translation test forces the normalized bending to vanish.
So a third anchor survives. In its actual index the limiting
mode is homogeneous and nonzero. At its double, still in
the rectangle since $C_*,D_*\le2$, the only nonlinear term
is its pure square. Both actual indices are forbidden on both
tori. The moving-trace argument of pair §4 gives the same
contradiction as before. This proves $t=O(1)$ and therefore
(2) and (6) with $x=x_0,\ y=y_0$. In particular if only
one negative kernel is possible in the entire range of
radii, §2 alone already rules out any asymmetric pair.

## 5. Applying cubic stress without a parameter

For $\{p,q\}=\{1,3\}$ call the two amplitude bounds $s_1,s_3$
according to their indices, so $s_p=a,\ s_q=b$. By (2)
$\sigma=O(s_1^2s_3)$. Express frequencies as
$c_1 D_1+c_3 D_3$ with half-integer coefficients. The limit
rule of §3 now uses divisors $s_1^{|c_1|}s_3^{|c_3|}$ for
$|c_1|,|c_3|\le2$, and no cancellation in either coordinate.
In particular for $-B_+=-2D_1+D_3$ the possible contributing
frequencies have $-2\le c_1\le0,\ 0\le c_3\le1$.
The third mode $D_2=(D_1+D_3)/2$ and its negative are outside.
In this rectangle every contributing coefficient must be
generated from $-D_1,D_3$ and possibly direct bending at the
endpoint. Indeed repeat the induction of §4 allowing the
given boundary targets on the outer line. They have only
integer multiples of one of the two generators. Thus even
the other lattice points in the rectangle cannot enter.
The first modes after dividing by $s_1,s_3$ are nonzero by §2.

Consequently [cubic §§1–2](cubic.md) apply with the division
by $s_1^2s_3$ in place of the common amplitude power $u^K$,
taking $\lim\sigma/(s_1^2s_3)$ along subsequences as the
leading bending constant, possibly zero. To make the use of
the rule explicit in the stress formula, separate the initial
frame shift $B_+$ or its conjugate from the planar section
vector. At $\sigma=0$ this leaves the product of label tensors
and scalars with the two-shift action, also for the terms
carrying $\kappa$. The same rule applies to them, and their
divided limits vanish by $\kappa\to0$. This follows directly
from $X_i/\epsilon=E U_i+\sqrt\kappa\,e_\phi Z_i$ and
$V=\sqrt\kappa E D+Le_\phi$, at fixed action time as in
stress §2. A stationary translation drops out of $U_i,TU$.
The explicitly bent geometric corrections to the test vector
and frame are $O(\epsilon)=o(\sigma)$ in smooth norms.
The denominators are regular functions of $F,S$ and have
constant limits. The inner angle changes obey (6), so the
same statements hold on the full interval of actual radii.
As in cubic §1 the term using the actual $-B_+$ strength
coefficient against the seed geometry may be removed everywhere
before taking the divided limit, since it vanishes at the two
selected radii. This gives $C^1$ convergence for the difference
quotient even if the radii coalesce.

The remaining limiting stress is exactly cubic (1) with the
first modes normalized as just described. The mean shape and
pure doubled terms used there are determined by the same
pressure spacing and unbent limiting equations. The comparison
of cubic §§3–5 rules out the stated order of the radii, and
in the other order it forces a strictly nonzero normalized
bending limit with the asserted phase and zero restrictions.
As no subsequential limit can vanish we obtain
$\sigma\asymp a b^2$ in that case.

