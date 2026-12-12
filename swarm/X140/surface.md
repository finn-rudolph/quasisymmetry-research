# Exclusion of a two-dimensional algebraic state

X140, R21. CLAIM pending review. Continue [algebraic.md](algebraic.md) in
the only remaining mixed case [(29)–(31)](mixed.md). The state field must
have transcendence degree at least three. In particular $w,m,E$ are
algebraically independent.

Indeed $w=1/u,m$ are independent by the previous theorem. Suppose the
field were algebraic over them. Take a place at $w=\infty$ over the
algebraic closure of $\mathbb C(m)$ and write $D=d/dL$. In this file a
degree means the leading exponent of a Puiseux expansion, with $-\infty$
for zero. Initially write $X,Y$ for the degrees of $x,y$ in $w$.
The derivation is
$$
           D=2w x\partial_w+(\alpha+2y/w)\partial_m .
$$
All coefficient arguments use differentiation over algebraic extensions as
in [the previous theorem](algebraic.md).

## 1. Fast change of curvature

Suppose $X>\max(0,Y-1)$. Then $D$ raises degree by exactly $X$ on every
nonzero leading power except a constant. This and $E'=bmw$ give $E=o(w)$.
We can use finite-time expansions as in §2 of the previous proof with $m$
generic. Here is the justification that the same residue condition applies.

With $w=\xi^{-N}$ choose a Puiseux denominator $N$ for the state. Pass from
$m$ to the formal solution $m(\xi)$ of
$$
        \frac{dm}{d\xi}=-\frac{N(\alpha+2y/w)}{2\xi x},\qquad
        m(0)=M
$$
with $M$ transcendental. The right side has nonnegative powers of $\xi$
and hence determines successive Taylor coefficients uniquely. Coefficients
algebraic in $m$ are evaluated by their formal Taylor expansion at the generic
point $M$, using the given field of coefficients and its $m$-derivation.
Substitution preserves the nonzero leading terms. Likewise
$dt/d\xi=-N/(2\xi x)$ defines a series vanishing to positive order, and
$D=d/dt$ after substitution. Now $w$ has a pole, $m$ tends to $M\ne0$
and $E=o(w)$. The comparisons beginning with $j>2$ in
[algebraic.md, finite time](algebraic.md) did not need a pole of $E$
until after proving $w\sim-4/t^2$ and bounded $y$. Those give a pole
automatically for $M\ne0$, and (33) gives $2bM^2=\alpha$, impossible.

## 2. Torsion of at most the order of the curvature

Suppose now $X\le\max(0,Y-1)$ and $Y\le1/2$. Then $X\le0$ and $D$
does not raise degree. If $Y<1/2$, then $E\sim w/4$ implies $x\sim2bm$.
In (31) one has $H\sim3w^2/16$, $a=O(w^{1+\max(Y,0)})$, and the constant
coefficients of $\mathcal B$ and $n'$ are respectively
$$
                  -P(m)-7bm/8,\qquad h_0-6bm^2 .
$$
In fact $w^{-1}(H/w)'$ contributes $3x/8$ at this order. Both expressions
are bounded in $w$, and comparison in $\mathcal B'+3bn'/4=0$ at degree
zero in $w$, then degree two in $m$, gives $\alpha g=3b^2$, contradicting
(29).

For $Y=1/2$ write $x=X_0(m)+o(1)$ and $y\sim C(m)\sqrt w$. Differentiation
of $w^j$ times a coefficient acts at that degree by
$L_j=\alpha\partial_m+2j X_0$. The energy equation gives
$$
 L_1(C^2+1/4)=bm.
$$
At degree $3/2$ the coefficients of $S,a$ are $C(2C^2+1/4)$ and
$(\alpha C_m-3X_0 C)/4$, using the energy identity. Thus $a'$ gives
$$
       \alpha^2 C_{mm}+(4b\alpha-3\alpha X_{0,m}-9X_0^2)C=0.
$$
At $m=\infty$ one has $C_{mm}/C=O(m^{-2})$ by algebraicity. It follows
that $X_0$ is bounded and $X_0^2\to4b\alpha/9\ne0$. The energy identity
then gives $C$ degree $1/2$ in $m$. The coefficient of $w^2$ in $H$ is
$-2C^4+C^2+3/16$. Hence $\mathcal B$ is bounded in $w$, and all contributions
to its constant coefficient apart from $-P(m)$ have degree at most two in
$m$. The coefficient of $w^0$ in $n'$ is still $h_0-6bm^2$. The same
comparison gives the same contradiction.

## 3. Torsion larger than the curvature

The exact identity
$$
      a=-y(x''+2xx'+wx)+x y''+(2x^2+w/4)y'+3bx                  \tag{35}
$$
follows by differentiating $S=xy'-yx'+(2E-w/4)y$ and subtracting
$3 y E'-3 b x$. For $1/2<Y<1$ one still has $X\le0$. Put
$x=X_0(m)+o(1)$, $y\sim C(m) w^Y$. Since $E\sim y^2$ and $E'=bmw$,
$\alpha C_m+2Y X_0 C=0$. Thus $y'=o(w^Y)$, so (35) gives $a$ with
coefficient $-X_0 C$ at degree $1+Y$. The equation for $a'$ gives
$\alpha X_{0,m}+2X_0^2=b\alpha$. But $X_0=O(1/m)$ at $m=\infty$, impossible.

For $Y\ge1$ rescale the degree so $\deg y=1$. In the rest of the proof put
$$
      p=\deg w=1/Y\in(0,1],\quad q=1-p,\quad
      d_*=\max(0,\deg x)\le q.
$$
Here $p,q$ are exponents, unrelated to the real jets in the definition of $H$.
By the formula for $D$, it raises degree by at most $q$. We need sharper
derivative bounds if $d_*<q$.

### A differential estimate

For $d_*\le j\le q$ assign formal weights
$$
 \operatorname{wt}_j(y)=1,\quad
 \operatorname{wt}_j(w)=p,\quad
 \operatorname{wt}_j(m)=q-j,\quad
 \operatorname{wt}_j(x^{(i)})=(i+1)j\quad(i\ge0).
$$
Allow negative powers of $w,y$ only. Use maximum monomial weight as an upper
bound, and expand derivatives by $w'=2wx$, $m'=\alpha+2y/w$ and
$$
                2yy'=bmw-2xx'-wx/2.
$$
Then $D$ costs at most $j$ in these weights. In particular
$\operatorname{wt}_j(y')\le\max(-j,3j-1,p+j-1)<1+j$.

Write $P_j=\max(2j,p)<2$. The last equation after elimination of $n$ in
(31) gives an exact differential relation
$$
    x'=4x^2+K,\qquad \operatorname{wt}_j K\le
            \beta_j=\max(-1,P_j+2j-2)<2j .                        \tag{36}
$$
To see this, $H=-2y^4+$ terms of weight at most $2+P_j$, by expanding
$2E^2+w^2/16-(x'-2y^2)^2-(y'+2xy)^2$. Formula (35) gives $a$ weight at
most $1+P_j+j$. Hence
$$
       w^2\mathcal B=4x y^4+R_*,\quad
       \operatorname{wt}_j R_*\le\max(3-j,2+P_j+j).
$$
In this estimate the derivative of $y^4$ costs at most the displayed bound,
$w^2P(m)$ has weight at most $3-p-3j$, and $mwr$ at most $3-j$.
Also $w^2 n'$ has weight at most three. Apply $D-4x$ to $w^2\mathcal B$,
add $3bw^2 n'/4$, and isolate $4y^4(x'-4x^2)$ to obtain (36).

**Why the weights bound true degrees.** This holds initially for $j=q$
by the degree bound on $D$. To justify it for $j=d_*$, in any monomial
replace each positive-order derivative $x^{(i)}$ by
$D^{i-1}(4x^2+K)$ using (36). Such a replacement does not raise either
weight. In every resulting term using $K$ it lowers the $q$-weight by at
least $2q-\beta_q>0$. Terms using only the $4x^2$ replacement lower the
sum of the derivative orders by one per replacement. Continue on each term
until no positive-order derivative remains or the $q$-weight is already
below the desired $d_*$ bound for the original expression. This is a finite
expansion. Indeed only a bounded number of $K$ substitutions are possible on
a branch before the threshold, and between them the nonnegative sum of
derivative orders decreases. The finite branching then gives a finite tree.
For terms with no derivatives the $d_*$ bound follows directly from the
degrees of $x,y,w,m$. This proves the improved estimate for any fixed
differential expression, including its further derivatives.

### Consequences

Put $j=d_*$ and $T=\max(1,P_j+2j)$. Substitution in the $a'$ equation gives
$$
          480 x^4+6w x^2=b(y/2+\alpha w)+R_{**},\qquad
          \operatorname{wt}_j R_{**}<T.                            \tag{37}
$$
Indeed in $-a'/y$ the derivative of $x''+2xx'+wx$ gives the two displayed
terms by $x'=4x^2$ at leading weight. The errors using $K$ have weight
at most $\beta_j+P_j<T$. Those from $y'$ and the remainder of (35) have
weight at most $\max(P_j+j+\operatorname{wt}_j(y')-1,2j-1)<T$.
On the other side $w(c-dm-g(m^2+w^{-2})/2)/y$ has weight at most
$q-2j<1$ and $x^2/y$ has weight $2j-1$. This proves (37) as an equality
with a strictly lower-weight remainder. It can be differentiated with the
same strict gap.

If $p<1$, the right side has the nonzero degree-one term $b y/2$. Thus
$T=P_j+2j$ and $j>0$. Differentiating (37) once and twice shows that
$$
                  7680x^5+60w x^3,\qquad
                  153600x^6+840w x^4
$$
must vanish at weights $T+j,T+2j$, since both $y'$ and $w'$ are lower
there. These vanishings are incompatible. A single dominant monomial cannot
vanish, and in a tie the two required leading ratios of $w/x^2$ differ.

For $p=1$ we have $q=j=0$. If $x$ has degree zero, the leading terms in
the derivative of (37) give $60w x^3=2b\alpha w x$ at weight one.
The leading coefficient of $x$ is thus a nonzero constant. This contradicts
(36) since $D$ does not raise degree. Consequently $x=o(1)$ and
$y/w\to C=-2\alpha$ by (37). In this case the errors in (36),(37) have
degree at most $-1,0$ respectively. In particular
$$
    y/w+2\alpha=12x^2/b+O(w^{-1}),\qquad y'=O(1).
$$
Differentiating the first equality and using $x'=4x^2+O(w^{-1})$ gives
$x=O(w^{-1})$, because $(y/w)'=-2x y/w+O(w^{-1})$ and $x=o(1)$.

Finally write $w x=X_1(m)+o(1)$, $y-Cw=J(m)+o(1)$ and
$V=\alpha+2C=-3\alpha\ne0$. Here $w'=2X_1+o(1)$ and $m'=V+o(1)$.
At degree zero $y'=bm/(2C)+o(1)$ by the energy. Therefore
$$
  VJ_m=-2C X_1+bm/(2C).
$$
The coefficients of $w$ in $a,\mathcal B,n'$ are respectively
$$
 -C X_1+bm/(8C),\qquad 4C^4 X_1-2bm C^2,\qquad -16 C^3 .
$$
These follow from (35) and (31). In the middle expression
$w^{-2}H'$ contributes $-4 b m C^2 w$ at this order and $2b m r/w$
contributes $2b m C^2 w$. The two remaining equations now give
$$
 \begin{aligned}
    4C^4 V X_{1,m}-2b V C^2-12b C^3&=0,\\
    -C V X_{1,m}+b V/(8C)&=c-dm-gm^2/2-b C J/2.
 \end{aligned}
$$
Thus $X_{1,m}=5b/(8\alpha^2)$, whence $J_{mm}=-3b/(4\alpha^2)$
from the first equation for $J$. The last displayed equation also gives
$J_{mm}=-2g/(b C)$. Together these say $\alpha g=-3b^2/4$, contradicting
(29). This finishes the two-dimensional exclusion.

## 4. Independence of the energy

If $E$ were algebraic over $w,m$, then
$$
       2wx E_w+(\alpha+2y/w)E_m=b m w
$$
would give a nontrivial line in $x,y$ over that algebraic extension. The two
coefficients cannot both be zero by the right side. Its intersection with
$x^2+y^2=E-w/4$ is finite since the latter constant in $x,y$ is nonzero
on the real arc. Hence $x,y$ and their derivatives would also be algebraic
over $w,m$, contrary to what we have just proved.

## 5. Exact internal check of the differential bounds

[surface_audit.py](surface_audit.py) expands (35) and checks the full
polynomial supports for (36),(37) directly from (30),(31). In (36) it uses
$K=x'-4x^2-w^2(\mathcal B'+3bn'/4)/(4y^4)$. For (37) it takes the
right side of the $a'$ equation minus the differentiated definition,
divides by $y$ and inserts $x'=4x^2+K$ and its first two derivatives.
The derivatives of $K$ are treated as formal symbols of weights at most
$\beta_j+j,\beta_j+2j$.

The required weight differences are affine on the cells of
$p,j\ge0$, $p+j\le1$ cut by equality of any two of
$-1,4j-2,p+2j-2$. The maximum of these three is $\beta_j$, and
$T=\beta_j+2$. Checking nonnegativity at all vertices, with strictness
for (37) at vertices with $p>0$, proves the bounds on the whole domain.
The program also verifies the endpoint coefficients of $w$ and the first
formula for $J_{mm}$ by exact rational arithmetic.
[Output](surface_audit.txt). Replay with
`SW_THREADS=1 swarm/sw run X140 swarm/X140/surface_audit.py`.
