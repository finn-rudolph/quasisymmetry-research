# Keeping the change of scale in the derivative

**Lemma 3, CLAIM.** Of the possibilities in [Lemma 2](slow.md), only
$R=1$ with $g=-1$ or $1/2$ can remain. In these cases there must be
a one-variable Puiseux solution at the oriented clock endpoint with
a free leading coefficient of inverse curvature. All profiles and
both clock coefficients of every transported pair stay fixed.

The idea is to follow the relative rates from Lemma 2. In the new
variables $H$ and $t^R$ have the same leading logarithmic derivative.
Their ratio must be retained in the equations. No existence of a
physical arc reaching the endpoint is used.

## The two formal variables

First expand in $H$ with coefficients algebraic over $\mathbb C(t)$,
then expand the coefficients at the place of Lemma 2 over $t=0$.
There are common denominators in both expansions. Indeed a finite
tuple of algebraic Puiseux series in $H$ has all its coefficients
in a single finite extension of $\mathbb C(t)$. Coefficient-wise
automorphisms fixing that field of rational functions give only
finitely many conjugate series, so the degrees of all finite tuples
of coefficients are uniformly bounded. Use a common place of this
finite extension. Derivatives on the series agree with those in
the field by separability.

Set $Z=H/t^R$. Substitute $H=Zt^R$ into each series. We now have
$$
 X,U,T\in\mathbb C((t^{1/b}))[[Z^{1/e}]],\qquad
 \partial=t\partial_t+(X-U-R)Z\partial_Z,                    \tag{2}
$$
for some positive integers $b,e$. The formula for $\partial$ is
exact. At this point no uniform lower bound on the powers of $t$
as $Z$-degree increases is assumed. Write $[Z^a]$ for coefficient
extraction, $a\in\tfrac1e\mathbb Z_{\ge0}$. The $Z$-constant
terms are precisely $X_0,U_0,T_0$ of Lemma 2. They tend to
$1,1-R,T_*$ at $t=0$, with $X_0=1+O(t^2)$.

Use the same scaled equations as in Lemma 2 with all jets as in
(1) there. In particular they are polynomial in $H$ with jet and
oscillator variables as coefficients. The first cosine is
$$
             a_{11}=jn(A_+ t^{-1}+A_- t),\qquad A_+\ne0.
$$
We use $a$ for an exponent below. For every growing exponential
the sine is $j$ times its cosine by transport. The minimum explicit
$H$ powers, before substituting $H=Zt^R$, are as follows. A dash
denotes absence.

|row|linear in the first pair|quadratic in the first pair|second pair|third pairs|
|---|---:|---:|---:|---:|
|$\mathcal Q$|2|–|–|–|
|$\mathcal C$|2|–|3|–|
|$\mathcal M$|1|4|2|–|
|$\mathcal N$|1|4|2|4|

There are no mixed terms. In $\mathcal M,\mathcal N$ the parts
with $H$ power 1 in the first column, and 2 in the second-pair
column, are divisible by $X-1$ on the growing polarization.
These identities hold with free jets. They are checked directly in
[matrix.py](matrix.py), along with the comparisons below
([transcript](matrix.txt)). In particular they already include
the changes to previously solved shapes.

## Linear tests

At $H=0$ evaluate the unforced leading polynomials on the constant
triple $(1,1-R,T_*)$. Their linear equations at a rate $S$ mean
varying each quantity by $\epsilon$ times its variation, with
$\partial\epsilon=S\epsilon$ and $\epsilon^2=0$. The Riccati row
on $X$ has coefficient $S-2$. With zero $X$ variation use the other
two columns, in the order
$$
        \Delta U,\qquad \Delta T/T_*\quad(g\ne0).
$$
For $g\ne0$ divide the $\mathcal C$ row by $T_*$.
Equivalently, in the notation of Lemma 2 the changes in $G,h$ are
$2g\Delta T/T_*, \Delta U+ S\Delta T/T_*$ respectively. For $g=0$
use $\Delta T$ itself, leaving $\mathcal C$ undivided.

The same equations apply at a new positive $Z$-degree $a$ to the
lowest $t$ coefficient at that degree, after including any source
from lower $Z$-degrees. Indeed on a new term $Z^a t^S$ the part
$a(X_0-U_0-R)$ has zero limit, even after any number of Euler
derivatives. A change in $X-U$ at degree $a$ acting on degree zero
gives zero by $Z\partial_Z$. Thus the rate is $S$ in (2). Terms
linear in the new degree with coefficients of positive $t$ order
cannot affect its first coefficient. This uses triangularity in
$Z$ before comparing powers of $t$.

Here are the needed ranks after using the value of $E$ from Lemma 2.

* At $(2/3,-1)$ and $(7/16,1/32)$ the two minors $\mathcal Q,\mathcal C$
  and $\mathcal Q,\mathcal M$ have monic gcd $S-3$ in $S$.
* When $g=0$ the $\mathcal Q,\mathcal C$ matrix is diagonal, with entries
  $2(S-3)/3$ and either $-(2S-1)^2/16$ at $R=1/2$ or
  $-S(S-1)/4$ at $R=1$. This follows also from the linear spin jets
  $(S-R)^i\Delta T$ at zero spin.
* At $R=1$, $g\ne0$, the resultant in $g$ of those two minors is
  $$
   \tfrac{32}{81}S(S-4)^2(S-3)^5(S-2)(S-1)(2S-3)^2(5S-3)
                     (4S^2-8S+7).
  $$
  At $S=0$ the gcd in $g$ is just $g$. Hence there is no
  nonpositive rational rate and the first possible positive rate
  is at least $3/5$. At $g=-1$ the first minor alone is
  $(S-3)(S-2)(5S-3)/2$.

### The first harmonic column

The target coefficient is $Z^2 t^{2R-1}$. Define a column for the
amplitude $A_+$ as follows. With $a_{11}=jn$, $b_{11}^{\rm osc}=-n$
in the terms linear in that pair, extract the explicit $H$ and $H^2$
coefficients $L_1,L_2$ of each scaled equation. Evaluate at the
constant triple, using
$$
 D^i p=(jn)^{i+1}(1-R)\,\mathbf1_{i=0},\qquad
 H D^iY=(jn)^i(-R)^i T_* .
$$
Use the column
$$
          L_2+\frac{2T_*}{n(2-R)}\frac{\partial L_1}{\partial X} .       \tag{3}
$$
The partial derivative is at fixed jets. The second term accounts
for the change of $X$ at $Z t^R$ and is justified below. Divide
the $\mathcal C$ entry by $T_*$ when using that row at $g\ne0$.

Append (3) to the two linear columns at $S=2R-1$ for $g\ne0$,
or just to the $U$ column for $g=0$, using the indicated rows.
The determinants are

| $R$ | $g$ | rows | determinant |
|---|---|---|---:|
| $7/16$ | $1/32$ | $\mathcal Q,\mathcal C,\mathcal M$ | $3848229/8388608$ |
| $2/3$ | $-1$ | same | $308/9$ |
| $1/2$ | $0$ | $\mathcal Q,\mathcal M$ | $6$ |
| $1$ | $0$ | same | $2$ |
| $1$ | $\ne0$ | $\mathcal Q,\mathcal C,\mathcal M$ | $3g(g+1)(2g-1)$ |

At $g=0$ the $T$ column vanishes in the chosen rows. All five
determinants are independent of the unused profiles.

### Direct check with the physical spin

The [second computation](corner.py) starts with the complex disk
through degree three using the longitudinal equation and the explicit
$Q,C,M$ combinations in [the row definitions](rows.md).
It varies $T$ itself, with no division by $T_*$. To see the jet rule,
put $\delta X=d,\ \delta U=u,\ \delta T=v$ at rate $S$.
For $D^l(D\log k)/(jn)^{l+1}$ the variation is $S^l(u-d)$.
The constant and linear parts of $H D^l(\tau-I_2)/(jn)^l$ to
leading explicit order in $H$ follow from
$$
 b_0=T_*,\quad v_0=v,\qquad b_{l+1}=-R b_l,\quad
 v_{l+1}=(S-R)v_l+b_l(u-d).
$$
The shift of the spin is of explicit order three. The check
keeps all three variations in $L_1$ and verifies that only $d$
can contribute.

[The entries](corner.txt) are for $u,v$ and $(2-R)$ times (3),
using $\mathcal C$ itself. When $T_*\ne0$ the column and row
changes cancel in the three-row determinant. Only the last row
depends on $\Lambda=\mathrm{pp}+2b_{20}+j b_{11}$, and its
dependence is affine. Multiplying the coefficient of $\Lambda$
by $S-3$ gives $9/4$ times the $\mathcal Q$ row, using $S=2R-1$
in the third column. This proves the profile cancellation, with
the identity on the first two columns valid polynomially in $S$.
The computation recovers the same minors, resultant and five
augmented tests.

## Exclusion at $R<1$

For $0<a<2$ all three coefficients at $Z^a$ are $O(t^R)$. For
$0<a<1$ the $X$ coefficient is in fact $O(t^2)$. To prove both
claims, induct on the positive $Z$-degrees in the discrete lattice.

For $a<1$ there are no explicit $H$ terms. Products of earlier
positive degrees have order at least $2R$ by induction. Thus any
first exponent below $R$ is ruled out by the linear tests. In the
Riccati equation for $X$ alone the earlier nonlinear terms for
$a<1$ all contain an earlier positive-degree $X$ coefficient,
including the derivative term with $Z\partial_Z$. They are
$O(t^2)$ by the strengthened induction. The pivot $S-2$ proves
the stronger assertion. This reasoning allows zero coefficients.

For $1\le a<2$ the unforced terms with positive explicit $H$ power
are $O(t^R)$. The first oscillator contributes at worst
$t^{R-1}$ times $O(t^2)$, by divisibility by $X-1$ on its growing
part and the just-proved bounds through $Z$-degree $a-1<1$.
The decaying part has positive extra order. There is no second or
third pair yet. Thus the same linear tests prove the required bound.
At $a=1$ the Riccati equation at exponent $R$ in $t$ gives
$$
             [Z t^R]X=2T_*/(n(2-R)).
$$

At $a=2$, products of lower positive degrees have order at least
$2R>2R-1$. The second pair at its earliest order contributes at
worst $t^{2R-2} O(t^2)$ by $X_0-1=O(t^2)$. In the first pair's
$L_1$ term the factor $X-1$ must supply the whole $Z^1$ at rate
$R$ to contribute at the target order. Indeed its coefficients at
smaller $Z$ degrees are $O(t^2)$. Thus (3) is exactly the source.
There can be no unknown coefficient below $2R-1$ at this $Z$
degree, by the linear tests again. The $X$ coefficient there at
$2R-1$ vanishes by Riccati. So the corresponding determinant in
the table forces $A_+=0$. This excludes all three cases, including
the negative target exponent $-1/8$ at $R=7/16$.

## The corner at $R=1$

All explicit terms in the scaled equations are regular in $t,Z$
apart from any poles of the unknowns themselves. This follows from
the table of minimum $H$ powers. At each positive $Z$-degree, if
earlier coefficients are regular in $t$, a pole would have to pass
the linear tests at a negative rate. They exclude it. Thus all
three series belong to $\mathbb C[[t^{1/b},Z^{1/e}]]$.

We claim that their $t$-constant terms are exactly $(1,0,T_*)$,
with no $Z$ dependence. Denote the $t$-constant terms by
$\bar X,\bar U,\bar T$. The derivation on them is
$\bar\partial=(\bar X-\bar U-1)Z\partial_Z$.
Since its coefficient vanishes at the origin,
$\bar\partial\bar X=\bar X^2-1$ gives $\bar X=1$ by the first
nonconstant term. Consequently all explicit oscillators vanish
at $t=0$ by the two divisibilities, also when $Z$ is retained.
For $g\ne0$ a first positive $Z$-degree in $\bar U,\bar T$
is excluded by the linear tests at $S=0$.

When $g=0$ the zero-rate spin kernel needs a separate argument.
Here $E=B_*-1/2$. If $\bar T$ is zero, $\mathcal Q$ gives
$\bar U=0$ at its first possible nonzero degree. Otherwise let
$\bar T$ start in $Z$-degree $a>0$ and put $G=\bar T^2$.
Use $\bar\partial=-\bar U Z\partial_Z$ and
$$
 h=-1+\bar U+r,\qquad
 r=-\bar U Z\partial_Z\log\bar T=(-a+o(1))\bar U .
$$
Here $Z\partial_Z\log$ means the logarithmic derivative, and $o(1)$
is as $Z\to0$. Both $\bar\partial h,\bar\partial\bar U$ are
$O(\bar U^2)$. With $d$ the smaller order of $\bar U,G$ in $Z$ and
$\epsilon=Z^d$ (the zero series has order $+\infty$),
the equations at $t=0$ give
$$
 \mathcal Q=-2\bar U+6G+o(\epsilon),\qquad
 \mathcal C/\bar T-9\mathcal Q/4=(-5\bar U+r)/4+o(\epsilon).
$$
These are the last two linear terms checked in [slow.py](slow.py).
Thus $\bar U\sim3G$ and $a=-5$, impossible. This proves the claim.

### The first positive order

We may now compare powers of $t$ with coefficients in the series
ring in $Z^{1/e}$. Any first exponent $0<S<1$ has zero $X$ column
by Riccati. The $Z\partial_Z$ part does not contribute at that
order because the $t$-constant triple is constant in $Z$. Explicit
terms of order zero involving the first two oscillators contain
$X-1$, which again gives zero at this rate. The linear tests
therefore apply and give $S\ge3/5$. Products of two positive orders
cannot contribute at order one. Riccati gives $[t]X=2ZT_*/n$.
The unforced explicit terms at order one have $Z$ degree one.
The second pair can contribute at this order only at $Z$ degree
three, including its $Z^2(X-1)$ term. The third pairs have degree
at least four. Thus the $Z^2$ part at $t^1$ involves exactly (3)
and the same linear columns as before. The table leaves only
$g=-1$ and $g=1/2$.

## A free leading coefficient

Take an indeterminate $w_0$ and use the coefficient field
$L=\mathbb C((w_0^{1/e}))$. In $L[[t^{1/b}]]$ solve
$$
 t\frac{dZ}{dt}=(X(Z,t)-U(Z,t)-1)Z,\qquad Z(0)=w_0 .             \tag{4}
$$
The right hand side has strictly positive $t$ order. Substitution
of $Z=w_0(1+O(t^{1/b}))$ into coefficient series in $Z^{1/e}$
uses the binomial expansion with the specified root. Each coefficient
is well defined in $L$ by the $w_0$-adic order, or equivalently
by a finite number of Euler derivatives at $w_0$ at any fixed
$t$ order. The successive pivots in (4) are $m/b$ for positive
integers $m$. The chain rule transports (2) to $t\,d/dt$.
In particular $H=t Z\sim w_0 t$. This supplies a one-variable
formal Puiseux solution with $w_0$ transcendental over the scalar
profiles and oscillator constants. Only a formal trajectory was
constructed. It need not be algebraic over $t$.

Reproduce the linear tests from the repository root.

    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/matrix.py
    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/corner.py
