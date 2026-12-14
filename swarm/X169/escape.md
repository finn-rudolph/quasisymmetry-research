# What an asymmetric pressure pair would need at fourth-root size

**CLAIM for review**, under exactly the hypotheses of
[fourth.md](fourth.md). This sharpens the remaining possibility
$D_3$ inside, $D_1$ outside, with no shape assumption. Keep the
normalizations of fourth §1. Write
$$
  \eta=\sigma^{1/4},\qquad b=s_1,\quad c=s_2,\quad a=s_3 ,
  \qquad \Delta=1-\xi_{\rm inner}.
$$
Take $A$ to be the actual outer true $F$ with its mean removed.
Then in any asymmetric sequence
$$
 \begin{gathered}
       b=o(\eta),\qquad a/\eta^2\longrightarrow\infty,\qquad
       c^2=O(ab),\qquad \sigma=O(ab^2),\\
       \boxed{\quad
       \frac{\|A_{M>c_0\log(1/\sigma)/\Delta}\|_{C^{1000}}}{b}
                    \longrightarrow\infty ,\quad M=|j|+|n| \quad}    \tag{1}
 \end{gathered}
$$
for some fixed $c_0>0$ on each subsequence with fixed positive
limiting inner radius. Moreover one of the mixed tests of
[reverse §1](reverse.md) is necessary independently of that
tail. Here the new test restriction uses the two-trace mixed
equations only. The signed stress equality needed to get the
contradiction in reverse.md is the part an escaping waveform
could still defeat.

## 1. The third amplitude and the mixed conditions

From fourth §§3–4 already
$$
       b\gtrsim\eta^{3/2},\qquad a\gtrsim\eta^2,\qquad
       ab\gtrsim\eta^3 .
$$
In index $2D_2=D_1+D_3$, the same argument as in fourth §3
item 2 gives a global bound
$$
                  O(c^2+ab)+o(\eta^3).
$$
Indeed it is an off-outer index. In addition to the pure square
there is just the indicated mixed product among the six, and
the first-mode errors $o(\eta^2)$ produce $o(\eta^3)$ in those
products. If $c^2/(ab)\to\infty$, the limit after division
by $c^2$ is the pure square. The $D_2$ and doubled traces
vanish at both levels, contradicting pair §4. Hence $c^2=O(ab)$.
If $c^2=o(ab)$ the same limit with divisor $ab$ gives exactly
the first mixed test $(1,3)$. In particular the moving gauges
give no correction to this positive time-two limit.

Suppose instead $c^2\asymp ab$ along a subsequence. Then $D_2$
survives after division by $c$ and its regular signal has both
Robin zeros. Write $\ell=-j-n$ for the outer weight. In this
weight $D_1,D_2,D_3$ have values $0,1,2$ and the bending
vector has values $\pm2$. In the full disk the odd part is
$O(c)$ by the projected one-circle estimate since only the
$D_2$ anchor is odd. This is lattice §1 for the even subgroup,
with bending retained. The even part **off the line** is
$O(a)$ by fourth §§2–3 and $a\gtrsim\eta^2$. Its limit upon
division by $a$ has just the $D_3$ pair. For detail, expand
in the even off-line and odd parts at the on-line background,
treating explicit bending separately. The even nonlinear sources
are $O(a^2+c^2+\sigma)=o(a)$ there. Thus the even normalized
limit solves the seed homogeneous equations with just its stated
anchor. The odd limit divided by $c$ has just the $D_2$ pair
by the same projection. These assertions also hold with
subsequences and the usual lower smooth orders.

The entire weight $3$ is $O(ca)$. In the same Taylor expansion
only a product with an odd input can contribute. The first
differential in that input at the on-line background preserves
its weight. After it is put on the left, the remaining terms
cost $O(c(a+\sigma+c^2))$ by oddness under the shift of order
two. For example expand first in the odd input through degree
two and then in the even off-line input and bending to first
order. There is no anchor in the projection. The one-circle
estimate proves the bound. Dividing by $ca$, the only leading
source comes from weights $1,2$ of the two divided limits,
since $\sigma+c^2=o(a)$. The argument also applies to the
true signals by Taylor expansion. In actual index $D_2+D_3$
this gives exactly the $(2,3)$ mixed problem. Its traces both
vanish. This proves the alternative asserted in §1 of reverse.md
without any stress match assumption. These projections need
only the orders in fourth §1, for example $C^{200}$ on the
first projected inputs, $C^{60}$ on the next, and $C^{16}$
on the final divided terms.

## 2. A relative bound that suffices for the stress

Suppose on a subsequence that
$$
                       \|A\|_{C^{1000}}=O(b).                      \tag{2}
$$
We show that the signed cubic comparison is then required.
The whole on-line variation is $O(b)$ in $C^{200}$ and is
$o(b)$ in $C^{180}$ outside the first pair. Indeed linearize
at the current unbent seed with constant target, the other
target terms entering on the right. The errors are $O(\eta^2)$
by fourth §1, the on-line first anchor is at most $b$ and
$\eta^2=o(b)$. Thus the linear estimate proves the bound.
Each fixed index except the first pair is $O(\eta^2)$ by
fourth §2, including the normalized stationary mean.
Compactness proves the little-oh claim. The true signals,
stress geometry after removing the initial frame factor and
seed, and the true oscillatory displacement satisfy the same
statements. The even off-line and odd estimates of §1 apply
for $c^2=O(ab)$ as well, including when $c=0$.

The part of weight $2$ outside $D_3$ is $O(ab)$, globally
in $C^{60}$. To see this, expand the equations through
quadratic order at the current unbent seed, with oscillatory
waveform also an input. The cubic error is $O(\eta^3)=O(ab)$.
The quadratic terms on the line paired with weight two are
$O(ba)$, odd products are $O(c^2)$, and two even off-line
factors need one outside $\pm D_3$ so cost $O(a\eta^2)$
by fourth §2. The projection has no anchors. This proves
the assertion by the linear estimate, and the same expansion
applies to the true stress factors.

For the actual $2D_1$ coefficient we need its **global**
$O(b^2)$ bound and pure-square limit although the outer
trace is allowed. In products of two on-line oscillations the
leading term is the pure square by (2) and the compactness
above. Among two off-line factors both first modes cannot
give this index. If one is a first mode the other must be
a fixed odd frequency outside the six, hence $o(\eta^2)$
by fourth §2. If neither is first the bound is $O(\eta^4)$.
Cubic products are $o(\eta^3)$ by time parity. Thus all
errors are $o(b^2)$ since $b^2\gtrsim\eta^3$. This comparison
applies to the bulk equations, the conversion of the oscillatory
signal at the two rims, and the stress factors. The linear
estimate now gives a bound by $O(b^2)$ plus the magnitude
of the actual outer coefficient. If the latter dominates
$b^2$ unboundedly, divide by it. This gives a nonzero regular
homogeneous time-two mode with zero inner strength, impossible
by stress §1. Thus the global bound holds. In every divided
limit the pure square is uniquely fixed by the forbidden inner
trace. In particular the leading terms are the ones used
in cubic §1.

In the stress product on the whole positive annulus omit the
scalar $-B_+$ times the seed geometry as in fourth §4.
A pairing with one on-line factor outside the first pair
and one weight-two factor outside $D_3$ costs $o(b)\,O(ab)$.
Pairings with $D_3$ use just the fixed $-2D_1$ already
controlled. Pairings using either first $D_1$ index use (5)
of fourth §3 or the ungenerated even-frequency estimate
$o(\eta^3)$ there. Among two off-line factors the two
remainders give $o(\eta^4)$ by time parity exactly as
in fourth §5. A first mode and off-line partner again
use the sharpened fixed even estimate, with no generated
sum of three of the six giving $-B_+$ except the triple
$-D_1,-D_1,D_3$. These estimates are in $C^1$, so after
division by $ab^2$ the comparison in cubic §§1–3,5 holds
even for merging levels. With the alternatives of §1 this
contradicts reverse §§1–6. Thus (2) is impossible along
any subsequence.

## 3. Frequency escape

Since the original size gives $A=O(\eta)$ through these orders,
$b=o(\eta)$, and fourth (3) gives $a/\eta^2\to\infty$.
We can also discard the low frequencies in (2) except the
first $D_1$ pair. On the inner rim in true coordinates the
geometry outside the six is $O(\eta^2)$ by fourth §2.
Propagate each outer-line harmonic outside the first pair by
[transfer (4)–(5)](transfer.md) from that rim to the outer
one. The sources in those equations are $O(\eta^2)$ in
$C^{1200}$ by the quadratic remainder at the unbent seed
and $\sigma=\eta^4$. For the initial values the same
$O(\eta^2)$ estimates can be used in $C^{1100}$ on the
inner rim. Indeed for those values apply the linear estimate
on the inner disk in the **angular norms** of estimate §1
with $l=1110$, which needs fewer than 1200 smooth data
derivatives. Equivalently, on the outer-line indices the
inner trace is zero, the six are omitted, and the quadratic
errors in the inner chart are $O(\eta^2)$ through these
orders. At the rim the stationary coordinate corrections are
$O(\eta^2)$ there by the mean gauge and the same original
$C^{2000}$ bound, so that the estimate passes to true
coordinates. No radial derivative recovery at order 1100
is needed. In the initial gauges first normalize translations
as in fourth §§1–2. The transformed constant translation
and change of origins have no linear effect on these indices.

For $M\le c_0\log(1/\sigma)/\Delta$ the exponential amplification
in (5) of transfer.md is at most $\eta^{-1/4}$ by choosing
$4C_2 c_0<1/4$. All polynomial costs of the individual equations,
the one time derivative in $F$ and summation with $1000$
angular derivatives are absorbed by the extra angular regularity
just specified, **independently** of how small $\Delta$ is.
Thus the whole indicated lower range outside the first pair
is $O(\eta^{7/4})=o(b)$ in $C^{1000}$. The first pair has
size $O(b)$ by definition. This proves (1).


## 4. A size consequence at finite differentiability order

Use the original chart and put
$$
 D=\sigma+\|U-R(t)y,Z\|_{C^{2000}},\qquad L=\log(1/\sigma).
$$
If $D=O(\sigma^{1/4})$, an asymmetric sequence must satisfy
$$
       \sigma=o\!\left(D^3(\Delta/L)^{1794}\right).                  \tag{3}
$$
In particular **all pairs force rotation** for
$D=O(\sigma^{1/3}L^{598})$, with no waveform assumption.

Indeed the gauge changes of fourth §1 preserve the upper size
bound through 1900 derivatives, with $\sigma$ asymptotically
unchanged, and $F$ on the outer torus after removing its mean
is $O(D)$ in $C^{1900}$. These statements follow from the smooth
formulas of pressure §§1,4, with at most two derivatives used
in the basic functions and ample slack for the inverse maps.
One can also just compose the original oscillatory strength with
the true coordinates, uniformly bounded with their inverses by
smooth convergence. In particular $a=O(D)$. By integration by
parts a coefficient at frequency $M$ is $O(D M^{-1900})$.
Summing even over the entire two-dimensional lattice gives an
upper bound $O(D(\Delta/L)^{897})$ on the tail in (1).
Consequently $b=o(D(\Delta/L)^{897})$. Use $\sigma=O(ab^2)$.

For any fixed $H>0$ one can similarly use
$D_H=\sigma+\|U-R(t)y,Z\|_{C^{2000+\lceil 3H/2\rceil}}$
and obtain rotation for $D_H=O(\sigma^{1/3}L^H)$, increasing
the number of integrations by parts by $\lceil 3H/2\rceil$.
These bounds only enlarge the cubic scale logarithmically.

