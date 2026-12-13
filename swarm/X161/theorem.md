# The first transported pair is impossible on the dimension-two surface

**X161. CLAIM with exact internal checks.** Use [the brief](BRIEF.md)
and [X152's forced disk](../X152/axis.md#1-necessary-rows-directly-from-the-embedding).
There is no real Taylor germ meeting those hypotheses with a nonzero
first transported pair and even one unbounded tilt over generic
curvature at clock infinity.

**Stronger local formulation.** Suppose $k,\xi$ are algebraically
independent, $D\xi=In\xi$ with $I^2=-1$, $n\in\mathbb R^*$, and
$x,p,Y$ are algebraic over $\mathbb C(k,\xi)$. Use
$$
 Dk=(p-x)k,\qquad Dx=x^2+n^2(1-k^{-4})+2nY/k^2,\qquad
 \sigma=-x/n,\quad \tau=I_2+Y-n/k^2 .
$$
Fix the real profiles, zero transform derivatives, $B_0=\eta=1$,
$I_0=0$, mean gauge and $c_{03}=0$ as there. Allow all the real
pairs in degrees one, two and three on this one clock. Explicitly
for each degree $d$ and index $m$ take a scalar $A_{dm}\in\mathbb C$
and set
$$
 a_{dm}=A_{dm}\xi^m+\overline{A_{dm}}\xi^{-m},\qquad
 b_{dm}=-I(A_{dm}\xi^m-\overline{A_{dm}}\xi^{-m}).
$$
Each nonzero pair has both Laurent coefficients in its cosine and its
sine. Then the four [forced identities](rows.md)
$$
 Q_2=C_{32}=Q_3=C_{43}=0
$$
imply that the first pair is zero. These are identities in a
differential field, with their derivatives. The assertion only
uses level five once algebraic independence and the dimension-two
condition are given. It places no restriction on the tilt at clock
infinity and needs no prior exclusion of bounded tilt.

## Proof chain

By independence there is a place over $k=\infty$ over generic
$\xi$, obtained by Puiseux expansion over
$\overline{\mathbb C(\xi)}$. Suppose the first pair is nonzero.

1. [Lemma 1](growing.md) excludes a pole of $P=D\log k$. A
   transversal formal expansion has an initial clock value
   transcendental over all profiles. The [direct growth tests](slopes.md)
   give four possible slopes, and the actual first harmonic excludes
   each. There is no comparison with another place.
2. [Lemma 2](slow.md) bounds $x$ and $Y/k$ when $P$ is bounded.
   The leading equations on the coefficient curve still contain a
   clock derivative. At one endpoint they give four possible ratios
   $R$ of logarithmic speed to signed frequency.
3. [Lemma 3](matrix.md) sets $Z=(1/k)/t^R$ with $t$ the oriented
   clock approaching zero. In the expansion in $Z$ the first
   harmonic at $Z^2 t^{2R-1}$ excludes all $R<1$. At $R=1$ the
   two-variable expansion is regular and the same test leaves
   two limiting values of $Y^2/k^2$. Following the derivation gives
   a formal trajectory with $1/k\sim w_0 t$ for transcendental $w_0$.
4. [Lemma 4](diagonal.md) excludes both values. At the last one a
   quadratic with nonzero leading coefficient $31/30$ would have
   to hold in the first amplitude multiplied by $w_0$. A separate
   [audit from the norm equations](audit.md) gives the same
   quadratic and a second contradiction with leading coefficient
   $5/32$ at the third order in the clock.

This is a proof by contradiction on the algebraic surface, without
continuing a physical axis. The [growing-speed test](growing.py)
uses the fast comparison from [X158](../X158/first_surface.md)
as a calculation rechecked here. The new argument does **not**
use X158's bounded-tilt exclusion, any assertion of X158 Z, X159's
quadratic result or a first-pair pilot balance.

## Returning to the brief

The accepted results [X152 S](../X152/REVIEW.md#L68) and
[X160](../X160/REVIEW.md#L7) give the field hypotheses at a real
level-six Taylor germ with a nonzero first pair. The replacement
$\xi=u^{|w|}$ is a finite change of clock and $I=i\operatorname{sgn}(w)$.
Indeed the dimension bound and independence make every field element
algebraic over $\mathbb C(k,\xi)$, and $x,p,Y$ are in that field
extension by definition. Therefore the stronger
formulation would exclude the whole first-pair case, in particular
the stipulated pole. This conclusion is conditional on review of
the present proof. Later harmonics including $(4,2),(4,4)$ are
unrestricted, as they cannot affect the four rows used after the
dimension result. Neither reflection symmetry, a vanishing pressure
slope, a flux profile for parallel current, periodicity of the Taylor
germ nor spatial return is used in the new argument. No conclusion
about other core or phase-speed regimes is made here.
