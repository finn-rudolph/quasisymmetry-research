# Lifting the boundary at large tilt

**Lemma L (internally checked, pending review).** The place of
[Lemma H](horizon.md) is impossible. This uses only the polar flow
and $Q_3$ on the regular chart, with arbitrary complex profile
constants and $n\ne0$. In particular it resolves the remaining
large-tilt case of [X151's projective argument](../X151/projective.md).

The place has a transcendental residue and a nonzero valuation on
$1/G$, so its field has transcendence degree at least two.
By Lemma H the closure $Z$ in that chart is a surface and contains
(H1) or (H2). An algebraic set containing one of their germs contains
the entire parametrized curve where defined. We exclude both.

## Normal equations at a moving boundary point

Use all notation of Lemma H. We use $j=i$ in computations. The
other sign follows by conjugating the identities, which hold for
every choice of constants. Write local variables in the following
table, with the entries on the right denoting the **old** coordinates
in terms of new normal variables denoted by capital letters.
The base coordinates are $u,\ell$ for (H1) and $y,\ell$ for (H2).
In both cases $w,c$ are also normal variables.
$$
\begin{array}{c|cc}
 &\mathrm{H1}&\mathrm{H2}\\ \hline
 a_0&-u/(1+4u)&dy/12\\
 b_0&a_0+2u&a_0\\
 s_0&u/2+a_0/2+2ua_0-2a_0^2-4u^2&-a_0(1+2a_0)\\
 (a,b,s)&(a_0+A,j(b_0+B),j(s_0+S))&(a_0+A,j(b_0+B),j(s_0+S))\\
 (u,v,y)&(u,-j(u+V),Y)&(U,-jV,y)
\end{array}
$$
The normal ideals are invariant for every $\ell$, by substitution.
Thus normal Taylor truncation through order $r$ commutes with taking
any number of Lie derivatives followed by truncation to order $r$.
In the code lower case letters denote the same normal variables,
`m` denotes $\ell$, `K` denotes $w$, and `H` denotes the coefficient
$h$ of Lemma H.

Work at $\ell=0$ and fix $u=1$ or $y=1$ or $2$ where the corresponding
base derivative is nonzero. There are points of the original open
chart of $Z$ arbitrarily close with the base coordinate fixed *exactly*.
Indeed the chart is analytically dense. A small complex flow time,
depending analytically on the nearby point by the implicit function
theorem, fixes its base coordinate and preserves $Z$. The factors
$c,\ell,y$ and $u^2+v^2$ of the original open conditions all obey
multiplicative differential equations. We may use the open conditions
alone, since the necessary equations hold on the whole closure.

Let $F=(R,\delta R,\ldots,\delta^N R)^t$. Let $M(\ell)$ be its normal
linearization at that base value. For points approaching the selected
boundary point, divide normal variables by their largest absolute value
$\epsilon$, and pass to a nonzero limiting vector $q$. The equation
$c^2=\ell y(u^2+v^2)$ gives $q_c=0$ in both cases. Then $M(0)q=0$.
When using quadratics we check the following stronger identity. For a
specified set of $r$ pivot columns $Z_0$ of $M(0)$ with invertible
first $r$ rows $Z_*$, put
$$
  \mathcal P f=f-Z_0 Z_*^{-1}f_{[0,r)} .
$$
The exact test is $\mathcal P M(\ell)=0$ **for all** $\ell$.
Thus applying $\mathcal P$ before dividing by $\epsilon^2$ yields
$\mathcal P F_2(q)=0$, where $F_2$ is the quadratic part at
$\ell=c=0$. This avoids errors from rapidly varying ratios of
$\ell,c$ and the normal size.

To reproduce the exact checks, run from the repository root
```sh
SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_lifts.py
```
[Driver](verify_lifts.py) · [transcript](verify_lifts.txt) ·
[coordinate changes](hnormal.py).

### Family (H1)

Use $N=7$ at $u=1$, with pivots $A,B,S,V,w$. Their determinant is
$178905307269312/390625$. Normalize $q_Y=1$. Then $q_w=0$,
$q_V=25(4d+9)/1216$. The last three entries of $\mathcal P F_2(q)$
are quadratics in $d$ with gcd one over the rationals. This also
proves the local exclusion whenever the closure contains the point
at $u=1$ of (H1), without a dimension assumption.

### Family (H2), initial tests

At $y=t\in\{1,2\}$ take the first five rows and columns $A,B,S,U,V$.
The determinant up to a nonzero rational factor is
$$
 d^5(d+12/t)^2(4d+3)(11d+21)(16td+195).
$$
When nonzero the base derivative is nonzero too. Then $q_w\ne0$,
so $\Pi\ne0$. Normalize $q_w=1$. Solving gives
$$
 q_U^2-q_V^2=
 \frac{-81(d+12/t)(8d+3)}{2t^3 d^2(4d+3)(11d+21)^2}.
$$
Yet $n^2\ell w^2=\Pi^2 y^3(U^2-V^2)$ forces this to vanish.
Using both sections leaves $d=0,-3/4,-21/11,-3/8$.
For all four use $y=1$ below.

For $d=-21/11$ take $N=6$ with pivots $A,B,S,U,w$ and $q_V=1$.
The two projected quadratics require
$12197089553h+154283201818=1164878079728h+15577808038783=0$,
incompatible. At $d=-3/8$ take $N=6$, the first five columns and
$q_w=1$. The first surviving quadratic is $46174621/40320$.

### The zero value of d

At $d=0$ take $N=9$, pivots $A,w$. Then $q_A=-13q_U/10$,
$q_w=0$. The projected quadratics together with $U^2=V^2$ have
no projective solution in $B,S,U,V$, checked by setting each
variable to one in turn and obtaining the unit ideal. Thus $\Pi=0$,
which implies $w=0$ identically. Repeat with the sole pivot $A$,
omitting $w$. The projected quadratics force $q_U\ne0$.
With $q_U=1$ and suppressing $q$ they imply
$$
 B+S=V,\qquad SV=0,\qquad 35S^2+20V^2=47,\qquad
 h(V^2-1)+129/220=0 .
$$
These tests are ordinary rational Gröbner bases with $h$ a variable.

Eliminate $A$ analytically from $R=0$ using its derivative $-45/2$
and denote the solution by $A_*$. Substitute in the vector field,
omitting $A$ as a coordinate and imposing $f=\delta A-\delta A_*=0$.
Retain the base components including $\ell$. By
[the series calculation](h2filter.py) this equation starts in degree
two in the remaining normal variables. Put
$$
 P(z)=\prod_{r\in\{2,4,5,6,7,5/2,9/2,11/2,13/2\}}(z+r).
$$
The quadratic part of $P(\delta)f$ at $y=1$ vanishes identically
for every $\ell$ and all profiles. Consequently we may use its cubic
part at $\ell=c=0$ on the limiting direction. At $B=V-S$ it is
$$
 \frac{63U}{400}
 (63700h(U^2-V^2)+30250SV-1183U^2+53690V^2).
$$
The two possibilities $V=0$ and $S=0$ give respectively
$6266169/1100$ and $225003051/8800$, both nonzero.

### The value $d=-3/4$ with $\Pi\ne0$

Use $N=6$ with pivots $A,B,S,U,w$. The first five equations solve
for the pivot variables as analytic functions of $(V,c,\ell)$ near
zero. Their linearization at $\ell=c=0$ has
$(A,B,S,U,w)=(-5/4,3/4,3/16,1,0)V$.
In particular $V$ is comparable in size to $\epsilon$. We need
the orders of the pure $V$ terms uniformly in $\ell$.

For $c=0,U=V$ consider the auxiliary graph
$$
 A=-Vy/4+\frac{V((I_2^2-3j b_{11})\ell y-1)}{1+4V},
 \qquad B=A+2V .
$$
Choose $S$ by $\delta(B-A-2V)=0$, which has coefficient one on
$S$. By [exact substitution](odd_check.py) the graph is invariant,
$\delta V=-V-2V^2$, and on it
$$
 R=-3(w+16V^3 y)/4,\quad
 \delta(w+16V^3y)=(-5+4V-2A+y/8)(w+16V^3 y)-128V^4 y.
$$
Thus setting $w=-16V^3y$ on the graph solves all the equations
modulo $V^4$ uniformly in $\ell$. This follows by invariance of
the ideal $(w+16V^3y,V^4)$, before fixing $y=1$. By uniqueness of
the implicit expansion the pure terms in $w$ are
$-16V^3+O(V^4)$, and the pure terms of the sixth residual after
implicit substitution start in degree at least four. The coefficient
of $V^4$ at $\ell=0$ is $867195/244$ by [the same check](odd_check.py).
The sixth residual has no linear term in $c$ for any $\ell$
by the column-span identity above, so the terms involving $c$
are $O(cV)+O(c^2)$. Since $c=n\ell w/\Pi$ and
$w=O(V^3)+O(c)$, we have $c=o(V^3)$. The nonzero quartic
coefficient is impossible.

### The value $d=-3/4$ with $\Pi=0$

Here $w=0$. We use a second point $p_*$ on (H2) where $y=16$.
The vector field on the curve is $\delta y=y(y-16)/8$ and this is
a fixed point. We show that (H2) is the **only** invariant reduced
curve germ there in $\ell=c=w=0$, satisfying $R=0$.

In coordinates $(A,B,S,U,V,y-16)$ the linearization has six
distinct eigenvalues $-3,-3/2,-1,0,3/2,2$. The linear part of $R$
is nonzero on the eigendirections $-3,0,3/2$. For an irreducible
invariant curve germ use a uniformizer on its normalization.
The leading vector of the series parametrization must be an
eigenvector annihilated by the linear part of $R$. Indeed the
derivation lifts to the normalization, vanishes at the point
(by comparing orders), and if it has linear coefficient $\lambda$
in the uniformizer then a leading order $r$ has eigenvalue $r\lambda$.
This also excludes $\lambda=0$. A formal uniformizer change thus
linearizes the derivation by successive division by nonzero integer
multiples of $\lambda$.
The positive possibility $r\lambda=2$ gives just (H2), by uniqueness
of the coefficient recurrence after the leading term, since no higher
positive eigenvalue occurs.

In the negative cases write the series in rational powers of $t$
with $\delta t=-t$. Only half-integer powers can occur. The first
exponent outside this lattice would have to correspond to an eigenvalue,
as its nonlinear right hand side vanishes. The only free slots are
$$
 L_1=[t]V,\qquad L_2=[t^{3/2}]S,\qquad L_3=[t^3](U-V).
$$
The recurrence in [edge_series.py](edge_series.py) checks each
pivot and each resonant consistency through exponent five. Write
$r_i=[t^{i/2}]R$. In particular
$$
 r_5=421L_1L_2/20,\quad
 r_6=-24L_2^2-192L_1^3-68L_3/3,\quad
 r_9|_{L_1=0}=-763L_2L_3/36.
$$
These rule out $L_1=0$ for a nonconstant curve. Normalize $L_1=1$,
so $L_2=0,L_3=-144/17$. The next even equations $r_8,r_{10}$ are
$257504/187-73728h/17$ and $442368h/17-6393408/2431$,
with no common root. This proves the assertion on curve germs.

Finally pass to the normalization of the surface $Z$ near $p_*$.
Every prime divisor above $\ell=0$ through this fibre maps onto
(H2). Indeed the corresponding boundary curves are invariant, and
the finite normalization cannot contract a divisor. For each such
divisor $E$, both $\operatorname{ord}_E(c)$ and
$\operatorname{ord}_E(\ell)$ are positive. Let $e/f$ be the minimum
ratio, with $e,f$ positive integers. At a divisor attaining this ratio
the function $b_*=c^f/\ell^e$ has nonzero residue, regular above
$p_*$, since it has no pole at any prime divisor through the fibre
and the surface is normal. It satisfies
$$
 \delta b_*=(-f\lambda-2e(1-u))b_*,
 \qquad \lambda=Dx/x^2 .
$$
On $E$ this is $\delta b_*=(-f-2e)b_*$. A nonzero regular
function on the normalized curve $E$ at a point over $p_*$
cannot satisfy this equation. Indeed if $y-16$ has order $r>0$,
the linear coefficient of $\delta$ in a uniformizer is $2/r$.
A nonzero regular function of order $q$ would require
$2q/r=-f-2e$. This contradiction finishes Lemma L.

For clarity, the normalization facts used here follow also by the
formal flow. If $A$ is an affine coordinate domain and $B$ its
normalization, $\exp(t\delta)$ on the fraction field takes any
$b\in B$ to an element of $\operatorname{Frac}(B[[t]])$ integral
over $B[[t]]$, by writing $b$ as a fraction and applying the flow
to its monic equation. The power series ring over a normal Noetherian
domain is normal. The coefficient of $t$ consequently lies in $B$.
The same argument works locally for a curve branch. The radical of
a differential ideal in characteristic zero is differential (apply
the flow modulo the ideal and its radical), and its minimal primes
are invariant by localization. These facts justify restriction to
each boundary component, including on the normalization.
