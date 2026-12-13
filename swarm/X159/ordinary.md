# Forcing a norm pole at a clock endpoint

**Lemma O (CLAIM, with dependencies).** Assume the moving case left
by [X152](../X152/REVIEW.md), [bounded tilt](bounded.md) and
[Lemma P](large.md). Then some place over generic $k$ has both a
pole of $G$ and a clock endpoint. The clock can be inverted as in
[the chart](chart.md).

We are in transcendence degree two, finite over $\mathbb C(k,\xi)$,
with $G\ne0$. Work over the algebraic closure of $\mathbb C(k)$
on a complete nonsingular model of this one-variable function field.
We use the accepted arguments of [X153](../X153/REVIEW.md), stating
the changes because the transported equations are different.

## An algebraic norm would contradict the quadratic

Assume first that $G$ is algebraic over $k$. At any clock endpoint
[Lemma M](moments.md) with $\gamma=0$ gives the exact identity
$$
 G=H-d_{\rm prof} k^2/12 ,
$$
since one is reducing elements of the coefficient field. Here $H$ is
real on returning to the initial real germ. If $p$ is algebraic over
$k$, so is $T$, and now one of the two signed factors $p\pm iT$ is
constant by that same lemma. Both are constant by reality. But $X$
has a pole over generic $k$ and hence is transcendental over $k$.
As at the end of [X153 G](../X153/G_algebraic.md), the coefficient
independent of $X$ of the unchanged $3Q_2$ has an uncancellable
$8n^2G/k^4$ term.

Take $p$ transcendental. Use $A=4EG+2k^2$ and
$\Gamma=4E^2G-2EG+d_{\rm prof}k^2=0$, $E=k\partial_k$.
Equations (1) and (2) of X153 G are unchanged. A pole of $p$ at
a clock endpoint would have $p=o(X)$ and
$W=\lim Dp/(pX)$ equal to $0$ or $-E\log G$ by Lemma M, using
the larger signed factor. For $A\ne0$ the coefficient of $x^2$ in
(1) of X153 G is exactly zero even before taking limits, since
$\Gamma=0$. Thus $W$ is the displayed coefficient of $x$ there,
tending to 3 at infinity, impossible. For $A=0$ we have
$d_{\rm prof}=3$. Since $\beta=O(X)$ by signed logarithmic
differentiation, (2) there and $T/p\to-j$ give
$I_2^2-H-3j b_{11}=0$. Reality implies $b_{11}=0,H=I_2^2$.
Now $\beta/X\to0$, giving $W=-(E\log G)/2$, again impossible.

Hence some pole of $p$ is at an ordinary clock value
$\xi\ne0,\infty$. Apply the signed leading comparison of X153 G
there through its table at $k=\infty$. All the extra transport
coefficients are bounded together with their arclength derivatives.
In the two signed weight bounds $2,3,4,5$ the additions in
[transfer.txt](../X152/transfer.txt) are strictly below the relevant
top bounds (for the $X\gg p$ comparison only the simultaneous top
is used). In particular the $pX$ term in the quartic has weight at
most two, and the direct cubic has weight zero. The preliminary test
in $C$ for $Dp\gg p^2$ when $X=O(p)$ is unchanged too. Thus the
exclusion of $X\gg p$ and the base table for $X=O(p)$ apply
verbatim, forcing $G/k^2\to-1/4$ at infinity. This gives
$d_{\rm prof}=3$ without any unforced lower-row comparison at a
clock endpoint.

Return to the clock endpoint. Here $p,T$ have finite residues
$p_0,T_0$, $G=H-k^2/4$. By Lemma M choose $j^2=-1$ so that
$F=p_0+jT_0$ is a nonzero constant. Then
$p_0-jT_0=G/F$ and $\lim\beta/X=j k^2/(4G)$. Equation (2) of
X153 G, after division by $X$, gives
$$
 D_0 p_0+3 B T_0+3n k^2 B/2= jn/4,\qquad
 D_0=I_2^2-H,\quad B=b_{11}.
$$
The $k^2$ coefficient requires $D_0+3jB=12nBF$.
If $B=0$ this is impossible in the constant term. Otherwise the
constant term on the left is
$(D_0^2+9B^2)/(24nB)+6nBH$, real. This excludes algebraic $G$.

## Ordinary clock values at a norm pole

Since $G$ is nonconstant on the complete generic curve, it has a
pole. Suppose such a pole occurs where $\xi$ is a finite unit.
Keep $\xi,\xi^{-1}$ in the charts. In the notation of
[X153 P](../X153/directions.md#compact-chart) we have
$\delta\xi=In c\,\xi$. The flow is regular at $c=0$ and the
clock is then stationary. All degree-two amplitudes are regular
Laurent polynomials in the clock. With $y=k^2$ a unit the change
in the scaled angular equation is $O(m c^3)$ and in the scaled
quartic $O(m c^2)$, by [the chart](chart.md), $m=1/G$.
More explicitly, for this paragraph let $\rho=1/c$ be any
projective scale and $(x,u,v,b)=(X,p,T,\beta)/\rho$, where
$\beta$ is the angular rate. The addition in $\delta s$ is
$-d_2 m c^3/2$. That in $R$ is
$$
 2d_2 y m c^2 xu/n
 +2c_2 y m c^3(u-x)+2n d_2 y m c^4
 +d_2 m c^3[-8v-2b+(7n/y-2I_2)c].
$$
Here $c_2,d_2$ are the transported cosine and sine. The
normalization of the field by any weight-one coordinate adds no
further oscillator terms since only the $s$ component changes.
The principal field, residual, and all principal iterates are
unchanged. The weight-seven stationary test is unchanged as well,
since the extra terms in the raw next row have lower weight.
Consequently we have exactly the list in X153 P. Here are details
for the subsequent specializations and lifts.

* For (A) at a moving conic point, eliminate $c=yz/n$,
  $m=c^2/(1+t^2)$. The corrections have zero first jet even at
  $y=0$, since the only negative powers of $y$ in them are absorbed
  by $c/y$ or $m/y$. The generic Jacobian in P applies at fixed
  clock, uniformly for nearby clock values. At $t=\pm1$, $b=0$,
  the flow on the residue line varies $y$ with clock fixed and
  reaches $y=0$ in the closure. Use the [positive quotient
  argument](section.md#why-a-positive-formal-curve-must-exist)
  with signs reversed, using $z$ of logarithmic derivative $-2$.
  The quotient has positive dimension, $y=0$ and constant clock
  there. Its reduced branch is a curve as $y=0$ cuts properly.
  The kernel test in P then applies exactly. The only negative
  direction has eigenvalue $-2$ with zero $z$ component, so $z$
  vanishes on the branch and the principal conic is forced.
* At the isolated $v=1$ point the additions have weighted order
  at least eight in P's weights. Differentiating the clock raises
  weight by two, so the two leading defect comparisons in P
  through weight four are unchanged.
* For (V) the normal test at $b=0$ and the powers of the ideal
  $(x,a,s)$ modulo $(u,v,c,z)$ at $a=0$ are unchanged.
  At $a=1,b=-j$ the divisor argument in P still applies after
  excluding the intersecting directions. The residue field is
  finite over $\mathbb C(y)$ and the derivation kills both $y$
  and $\xi$ there. The opposite signs of the logarithmic rates
  of $m$ and $u\pm jv$ give the same contradiction.

### The two sections at large curvature

With $p$ as scale use the variables of [W'](wide.md) except that
we omit $1/X$ and retain the ordinary clock. The corrections to
the field and the two residuals vanish at $r=\ell=0$, by the
formulas in [the chart](chart.md) with
$U_\epsilon=(x/n+\epsilon I r)d_\epsilon r^2 Y$ and
$V_\epsilon=j\ell d_\epsilon r^3Y$. Even the direct cubic vanishes
there. Thus one may apply W' with $U=0$ and the full vanishing of
$\mathcal N$. Its positive branch test needs no $1/X$ in this
case, since $r^2=\ell Y(1-t^2)$ forces $r=0$ and the clock is
constant on the branch. The $xu\ne0$ part of (I) reaches $J_*$
by the H1 first integral of X153 P, retaining its clock value.
For the residual isotropic point (P), the line with varying
$k^2$ reaches $\ell=0$ with $W=0$ and the same fixed clock:
here $\delta k^2=2k^2$ in the $p$ chart and $Y=r=x=0$.
If the extra branch of W' with $W\ne0$ occurs, the identities
there for $r,\ell$ still hold. They have zero normal first jet,
so the oscillator corrections have zero normal first jet as well.
Use the same normal determinant with an auxiliary $U$ column,
or drop it and use the resulting six independent columns on
$(x,a,b,s,Y,W)$. At zero normals the branch solves the quartic
and its iterates for all nearby ordinary clocks. The rank test
therefore excludes this branch with the clock as a parameter.
Thus the signed recurrence of W' either contradicts the rows or
produces an angular curve through the fast point. In the latter
case we use the argument below.

With $X$ as scale write $c=1/X,\ y=k^2/G,\ \ell=1/k^2$.
At the remaining $x=1,u=v=a=b=s=0$ principal direction we have
$c=y=w=0$ with $w=\Pi c y/(n\ell)$. This gives the whole
$\ell$-axis with fixed clock by the flow. At $\ell=0$ use the
negative quotient with $c$ of logarithmic derivative $-1$.
Then $\ell=c=0$ on its reduced curve, by
$c^2=\ell y(u^2+v^2)$, and the clock is fixed. The field and
quartic there are unchanged. [X153 H](../X153/horizon.md) gives
H1 (just excluded) or H2. In the H2 normal tests of
[X153 L](../X153/lifts.md) all additions to the scaled quartic
and its iterates are in
$$
                 c^2 (u,v,c)
$$
locally at moving H2 points. Indeed the largest term is a multiple
of $c^2 y u$, the field correction in the angular equation is
a multiple of $\ell y c^3$, and the indicated ideal is invariant.
As $c=o(\epsilon)$ in that normal comparison, they are
$o(\epsilon^3)$, even after the analytic elimination and finite
filter in the $d_{\rm prof}=0$ case. The first and second order
tests of L therefore still apply as well. At $d_{\rm prof}=-3/4$,
$\Pi\ne0$ only pure terms at $c=0$ and the linear $c$ column
are needed besides the analytic estimate of L. These are unchanged
for every nearby clock. Finally for $\Pi=0$ at that profile go to
$y=16$ and use the negative quotient again with $c$. On
$\ell=c=w=0$ it gives a nonconstant negative branch with fixed
clock, excluded by the edge recurrence of L.

### Ordinary clock at the fast point

Use the projection and graded completion in [Lemma F](fast.md).
An angular curve through $F$ constructed above still projects to
a nonconstant curve. Its formal germ lies in an invariant minimal
branch of the completion with $z\ne0$ as a function, since
multiplication by $z$ stays injective under completion. The
dimension is at most two. The proof of Lemma F shows that the two
degree-zero leading amplitudes are constants: its argument from a
nonconstant leading amplitude to contradiction uses only the dimension
bound. Thus the clock series has constant leading value up to a choice
of square root, and each higher coefficient is determined by
$D\log\xi=In$.

Now use [X153 F, jet comparison](../X153/fast.md#jet-comparison).
Here the changes start in degrees $5,4,3$ in $C,M,N$, with the
shift of $N_3$ a constant. Thus its first two steps still hold.
When $P\ne0$ in that comparison they already give that $zt$ and
$z^3 R$ vanish along the proposed curve. When $P=0$ the same
$M_3,C_3$ comparisons give $t$ constant and $N_3$ still fixes
$Z$ uniquely up to its new constant shift. The quadratic parts in
$R,H$ of $N_7,M_8$ remain exactly
$$
 (544/5)SnR^2-(192/5)RH,\qquad 36SnR^2-12RH,
 \qquad S^2=-1/2.
$$
Indeed $R,H$ first occur at orders three and four. In any term of
degree at least two in them through order eight there is room for
at most two further orders. The triangular recursion with logarithms
preserves order, so the new terms of cost at least three cannot
participate. Here it matters that the earlier calculation substituted
its own value of $Z$. [fastfree.py](fastfree.py) resets the second
order to arbitrary $Z$, solves from the third order again and
checks the displayed quadratic coefficients without imposing the
old $N_3$ equation ([transcript](fastfree.txt)). The clock recursion
also preserves this order count, and the direct cubic starts at seven.
As in X153 F, the distinct ratios force $R$ constant. The projections
$zt,z^3 R$ therefore vanish on the curve, contrary to the angular
eigenvalue 1 or 3 there. This completes the exclusion at ordinary
clock values and proves Lemma O.
