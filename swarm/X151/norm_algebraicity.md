# Algebraic quadrupole amplitude implies an algebraic orbit

**Theorem M (CLAIM, exact internal checks).** Let a smooth moving
real arc satisfy the equations of the [brief](BRIEF.md) through
level five. If
$$
 G=p^2+T^2,\qquad p=Dk/k+x,\quad x=-n\sigma,\quad T=\tau-I_2+n/k^2
$$
is algebraic over $k$, then on a smaller moving arc the entire
orbit is algebraic over $k$. At level six [Theorem L](algebraic_rigidity.md)
therefore rules out the arc. This includes all smooth real periodic
solutions of the ten rows with a nonzero polynomial relation
between $k$ and $G$ on the period and nonconstant $k$.

Use $n=\nu\ne0$, $K=k^2$, $h=1/K$, $L=p-x$, $D=d/ds$,
$d=2-4b_{20}+2b_{02}-\mathrm{pp}$, $I=I_2$, $B=b_{11}$.
Thus $Dk=kL$ and $Dx=x^2+n^2(1-h^2)+2nhT$.
The rows $Q,C,M,N$ are the algebraic combinations of the equations
in [Lemma E](pole_edges.md) and [Theorem H](infinity.md).
Only $N$ requires level five. This argument is independent of
the classification of algebraic orbits.

If $G$ vanishes identically then $p=T=0$ by reality and
[Theorem A](algebraicity.md) applies. Otherwise pass to a moving
subarc with $G>0$. There the polar equations in [Lemma E](pole_edges.md)
give analyticity, so all field computations can be made in the field
of meromorphic germs. If $p$ is algebraic over $k$, so is $T$, and
Theorem A applies again. Suppose then that $p$ is transcendental
over $\mathbb C(k)$. Let $E=k\,d/dk$ on the algebraic closure of
$\mathbb C(k)$. On this coefficient field $D=L E$. Write
$$
 g=G/K,\qquad A=EG/K,\qquad H=E^2G/K,\qquad e=1+2A.
$$

## A first expansion at generic curvature

The angular velocity $W$ is defined by
$$
 Dp=\frac{A}{2g}L p-WT,\qquad DT=\frac{A}{2g}L T+Wp.
$$
In $3Q$ from [speed.py](speed.py) substitute
$DG=KA L,\ D^2G=K(A(Dp-Dx)+H L^2)$.
The coefficient of $W$ is $-2K e T-4ng$, nonzero since $T$
is transcendental over $k$ and $g\ne0$. Solve for $W$.
Throughout this part suppose **$e\ne0$** as a field element.
The exceptional equation $e=0$ is settled in the
[second part](critical_amplitude.md).

Set $\epsilon=1/p,\ y=x/p,\ \delta=D/p$ and take a place
at $\epsilon=0$ over the coefficient field with $T/p\to-J$,
$J^2=-1$. Initially consider formal bounded $y$. Put $z=(I^2-3JB)/K$.
Then $Dp/p^2$ has regular coefficients in $\epsilon$ with residue $w$,
$$
 2e w=8A-4H+(8H-6A+4g-4z+6)y+(2A-4H-d)y^2.
 \tag{M1}
$$
Also $\delta\epsilon/\epsilon\to-w$, $\delta y\to y(y-w)$, and
$\delta$ acts as $(1-y)E$ on coefficients. The expressions for
$Dp,DT$ are polynomials in $x$ of degree at most two. When
$\Lambda=(4H-2A+d)/(2e)=0$ their degree is at most one
since the full coefficient of $x^2$ in $3Q$ before substituting
for $W$ is $K(4H-2A+d)$.

Write $R=p+JT$ and $q=p-JT$, so $Rq=G$. The normalized
jets at $\epsilon=0$ are given by
$$
 \frac{D^j R}{2p^{j+1}}\to r_j,\qquad
 \frac{2D^j q}{K p^{j-1}}\to f_j,\qquad r_0=1,\quad f_0=g,
$$
$$
 r_{j+1}=\delta_0 r_j+(j+1)w r_j,\qquad
 f_{j+1}=\delta_0 f_j+[2(1-y)+(j-1)w]f_j,\qquad
 \delta_0=(1-y)E+y(y-w)\partial_y.
 \tag{M2}
$$
In the polynomials $Q,C,M,N$ the weights of $x,D^jR,D^jq$
are $1,1+j,j-1$, all other weights zero. The top weights
are respectively $2,3,4,5$. Use the top terms only and substitute
the normalized jets in them, dividing by $K,JK,1,K$ respectively.
Call the results $Q_0,C_0,M_0,N_0$. All four are linear in
$g,f_j,z,d,1$ at fixed $y,r_j$. The computations below use
[the resulting expressions](norm_faces.txt), labeled
$Q,C,M,C43$ there before division. The verifier derives them anew.

### Why the ratio $y$ is bounded

After division by the respective powers of $p$ the rows have regular
coefficients in $\epsilon$. The full $C,M$ have degrees at most $6,8$
in $y$, or $3,4$ when $\Lambda=0$. This follows by giving $D^jR,D^jq$
degree $2j$ or $j$ respectively in $x$. Taking a derivative
raises degree at most two or one. For $\Lambda\ne0$ we have
$[y^6]C_0=-2g\Lambda^3\ne0$.

For $\Lambda=0$ use the identity
$G=c_0+c_1\sqrt{k}-dK/12$ from $4E^2G-2EG=-dK$.
Write $w=w_0+w_1 y$. At $k=\infty$ we have $w_1\to3$
when $d\ne3$, and $w_1\to3/2$ when $d=3$, in which case
$c_1\ne0$ by $e\ne0$. In this calculation $z=O(k^{-2})$.
Let $a$ be the growth exponent of $G$ at this end, so $G\sim c k^a$
for $c\ne0$, and put $m=\lim w_1-1$.

For the highest coefficients of degree $j$ in the jets,
(M2) gives $[y^j]r_j\to(1+m)_j$ and
$[y^j]f_j/g\to(-a-1-m)_j$, using rising factorials.
Indeed $E$ kills the finite limit of an algebraic function and
$Eg/g\to a-2$. Substitution gives
$$
 \lim\frac{[y^3]C_0}{g}=\frac{(a-2)(2a-7)(a+2m+2)}4,\qquad
 \lim\frac{[y^4]M_0}{g}\bigg|_{a=2}=-3(m+1)(m+3).
 \tag{M3}
$$
For $d=0$ use the first with $a=0$ or $1/2$ and $m=2$.
Otherwise use the second with $a=2$ and $m=2$ or $1/2$.
In all cases a row has its highest allowed coefficient a unit at
$\epsilon=0$. The row therefore implies that $y$ is algebraic over
$\mathbb C(k,p,T,G)$ and all its Puiseux expansions at this
$\epsilon=0$ are bounded. This argument does not assume that
$x$ is algebraic before evaluating the row as a formal polynomial.

## A second expansion at infinity in the residue field

Write $y,w$ now for the residues. They are algebraic over $k$.
In the Puiseux field $\delta$ is regular on the valuation ring and
preserves the maximal ideal by the formula for $\delta\epsilon$.
This can also be checked by termwise differentiation, with the
unique extension to algebraic elements by separability. Consequently
$$
 (1-y)Ey=y(y-w),\qquad Q_0=C_0=M_0=N_0=0.
 \tag{M4}
$$
In evaluating (M2) on these functions use $\delta_0=(1-y)E$
acting on the whole residue field. Take any place at $k=\infty$
there, and again write $G\sim c k^a$.

### Unbounded $y$

If $y\sim c' k^m$ with $m>0$ then $w/y\to1+m$ by (M4).
The limits of $r_j/y^j,f_j/(g y^j)$ are the same rising
factorials as above. The top terms of $Q_0,C_0,M_0$ linear
in $g,f_j$ have orders at most $g y^2,g y^3,g y^4$.
Their coefficients after division by those quantities have
limits $2a(2a-1)/3$ and the two expressions (M3), the last
quoted there for $a=2$. The independent terms have orders
at most $y^2,y^2,y^3$, with $[y^2]Q_0=d/3$ in that part.
These bounds come directly from the three rows with $r_j=O(y^j)$.

If $a>2$ the first limit is impossible, and if $a=2$ the
last is impossible. If $a<2$ then $d=0$. A pole of $gy$
would now require $a=0,1/2$ by $Q_0$ and is excluded by $C_0$.
When $gy\to0$, $C_0/y^2\to(m+1)(m+3)/4\ne0$.
For $gy\to u\ne0$ finite we have $a=2-m$. The limits of
$Q_0/y,C_0/y^2,M_0/y^3$ are linear in $u$. Taking the
resultants of the second with the first and third in $u$
gives, up to constant units,
$$
 (m-2)(2m^2+6m+3),\qquad
 2m^5+10m^4-10m^3-45m^2+54m+54.
$$
Their gcd is one. This rules out unbounded $y$.

### Bounded $y$

Here $w$ is bounded by $w=y-(1-y)Ey/y$ unless $y$ vanishes
identically. In that case (M1) bounds $w$ unless $g\to-1/4$.
If $g\to-1/4$ and $w$ has a pole, then the top cubic in
$C_0$ with $y=0$ is $2g w^3$, since $E^j w=O(w)$.
This also rules out the pole.

Temporarily denote the limits again by $y,w$. Then $y=0$ or $w=y$,
and
$$
 r_j\to j! w^j,\qquad
 f_j/g\longrightarrow \prod_{i=0}^{j-1}((1-y)a+(i-1)w).
$$
The following are elementary eliminations after these substitutions
and $z=0$.

* If $a>2$ divide by $g$ and take the first three rows. Take the gcd
  of the resultants of the first with the next two. For $w=y$
  eliminate $y$ to get $3a-2$, and for $y=0$ eliminate $w$
  to get $a^3$, up to units. Neither is possible.
* For $a\le2$ write $g$ for its finite limit and use $a=2$
  in the product, which is harmless when $g=0$. For $w=y\ne0$
  eliminate $d$ by taking resultants of the first row with
  the other three, and divide each by $y^2$. The gcd of
  resultants of the first new equation with the next two in
  $g$ is $y^2$ up to units, impossible.
* For $y=0$ the gcd in the same manner eliminating $g$ from
  the original four rows is $w^2(w+1)(w+2)$. The first equation
  is $2w(4g+1)/3=0$, and the second at $w=0$ is $-2(4g+1)=0$.
  Thus $g=-1/4$ and $w=0,-1,-2$.

Return to the functions $y,w$. If $y$ is nonzero but tends to
zero then $w\to-\lim Ey/y>0$, impossible. Hence $y=0$ identically.
Now (M1) reads
$$
 Ee=-we,\qquad e=1+2EG/K.
$$
But $e\to0$ since $g\to-1/4$ at infinity. If $e\ne0$ this again
requires a strictly positive limit of $w$. This proves that
only $e=0$ can remain. For this last case see the
[critical amplitude proof](critical_amplitude.md).

## Reproduction

Run `SW_MEM_GB=2 swarm/sw run X151 swarm/X151/norm_cert.py`.
[Checker](norm_cert.py) · [output](norm_cert.txt) ·
[face conversion](norm_faces.py) · [row construction](pole7.py).
The linear jet degree checks are on full polynomials before taking
top terms. All calculations are in characteristic zero.
