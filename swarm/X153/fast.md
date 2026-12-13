# The fast equilibrium on a surface

**Lemma F (CLAIM, internally checked).** Use the real fixed profiles
through level five in [the brief](BRIEF.md). On an orbit closure of
dimension two with $G\ne0$, use the $p$ chart
$$
 x=X/p,\quad v=T/p,\quad a=\alpha/p,\quad b=\beta/p,\quad
 s=D\beta/p^2,\quad c=1/p,\quad Y=k^2/G,\quad \ell=1/k^2
$$
of [Proposition P](directions.md) and [Lemma H](horizon.md).
Here $X=-n\sigma$ is unscaled, and $\delta=D/p$. Take the image closure
in these variables. At the point
$$
 x=v=b=s=c=\ell=0,\qquad a=1,\qquad Y=-4                    \tag{F}
$$
it cannot contain an invariant curve branch with $c=0$ on which
$v$ is nonconstant and $-\delta v/v$ tends to 1 or 3. The same
conclusion holds after adjoining coordinates that are regular
functions of the chart at (F).

This is a surface version of the fast expansion in
[X151 Theorem I](../X151/affine.md). Resonances here can give
logarithmic terms. The argument tracks their coefficients and
uses a quadratic comparison of two different rows.

## Grading at the fast point

We have $\ell=c^2/(Y(1+v^2))$. The seven variables
$x,v,a,b,s,Y,c$ carry a regular field from [horizon.py](horizon.py)
independent of the extra variable $K$ there. Use
$$
 \Delta=-\delta/(1-x)=-D/(p-X),\qquad
 z=c\sqrt{-4/(Y(1+v^2))},\qquad z^2=-4\ell,\quad \Delta z=z ,
$$
with the unit factor 1 at (F). The linearization of $\Delta$ has
eigenvalues $1,1,1,1,2,3,4$ with semisimple eigenvalue 1, checked
in [verify_fast.py](verify_fast.py).

Work in a formal irreducible branch of the surface containing the
given curve branch. It is invariant, as a derivation in characteristic
zero preserves minimal primes. Write $\mathcal A$ for its completed
local domain. Its dimension is two, and $z\ne0$ there, because
$\ell=0$ cuts the algebraic surface properly and completion preserves
local dimension (the surface is equidimensional also after completion).

Here is the precise grading used below. On each finite quotient by
a maximal ideal power take the generalized eigenspaces of $\Delta$.
They pass surjectively to the previous quotient. Lift a generalized
eigenbasis of the cotangent space compatibly in these spaces, taking
$z$ as one of the degree-one lifts. If its linear class were zero,
the first nonzero maximal-ideal graded part of $z$ would have eigenvalue 1
on a quotient of a symmetric power of degree at least two, impossible.
The possible eigenvalues in that power are sums of the indicated
positive integers. Thus each degree stabilizes in the finite quotients,
and generalized degree $r$ times generalized degree $s$ has degree
$r+s$ by Leibniz. The lifts generate the completion, and projection
onto each degree shows that the ideal of relations is homogeneous.
Indeed the part of any relation of a given weight is a finite
polynomial which vanishes modulo every maximal ideal power. So
$\mathcal A$ is the completion at the vertex of a positively graded
finitely generated domain of dimension two. The same projections
apply to the quotient defining the invariant curve branch.

Write each function as $\sum_{r\ge0} z^r f_r$, with $f_r$ in the
degree-zero subfield $F$ of the graded fraction field. Its elements
are ratios of homogeneous elements of equal degree. The fraction
field is $F(z)$ since one can divide every homogeneous element of
degree $r$ by $z^r$. The independence of distinct degrees after
clearing homogeneous denominators makes $z$ transcendental over
$F$, so $F$ has transcendence degree one. On the graded
ring put $\mathcal N=\Delta-\mathrm{Euler}$, a derivation nilpotent
on each finite degree. It kills $z$ and induces a derivation on
$F$. In particular $f_r$ can be replaced by the polynomial
$$
 \exp(w\mathcal N)f_r
$$
in a formal variable $w$, since $z^r f_r$ has finite degree. The
functional identities still hold, and $\Delta$ acts on order $r$
by $r+\partial_w$. All degree-one coefficients are constant in $w$
by semisimplicity. If $\mathcal N$ is nonzero on $F$ its constants
there are exactly $\mathbb C$, by transcendence degree one and
separability. No convergence of a logarithmic series is needed.

## Jet comparison

Use $\mathsf X=zX$, $V=z(p-X)$, $U=zT$, regular functions since
$z/c$ is a unit. The constant terms are $0,1,0$. In the notation
of [X151's jet engine](../X151/infty_series.py), this is the fast
case of $k^2=-4/z^2$. Denote order $r$ by subscript $r$ and put
$$
 A=\mathsf X_1,\quad t=U_1,\quad Z=V_2(0),\quad
 R=U_3(0),\quad H=U_4(0).
$$
The argument 0 refers to $w$. In particular $R$ is a free angular
coefficient here, distinct from the quartic residual in Lemma H.
Use the four raw necessary equations $Q,C,M,N$ of
[pole7.py](../X151/pole7.py) as in [Proposition G](G_algebraic.md),
now multiplied by $z^4,z^5,z^5,z^7$, respectively. No negative powers
remain. The Riccati row is
$$
 V(1-\Delta)\mathsf X=\mathsf X^2+n^2z^2(1-z^4/16)-nz^3U/2 .
$$
From $\mathsf X+V,U$ iterate the normalized arclength jets by
$f_{i+1}=V(i+1-\Delta)f_i$. These rules follow directly from
$D=-V\Delta/z$. All orders are therefore triangular.

For Riccati, $Q,C$, the linear terms in the unknown coefficients
of $\mathsf X,V,U$ at order $r$ have matrix
$$
 \begin{pmatrix}
 1-r&0&0\\
 8(r-1)^2/3&8(r-1)(r-2)/3&0\\
 0&0&(r-1)(r-3)(r-4)
 \end{pmatrix}.
$$
The driver derives this by varying the constant jets at a symbolic
exponent. The determinant agrees up to a constant with X151. The
log rule substitutes $r+\partial_w$. Thus off resonance
the polynomial solution is unique without increasing the degree
of the forcing. A simple resonance adds a constant of integration
and increases the possible degree by one. This also follows by
comparing highest powers of $w$ at each single order.

Here are the exact comparisons. Reproduce from the root by

~~~sh
SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_fast.py
~~~

[Transcript](verify_fast.txt) · [solver](fast_space.py) ·
[jet rule](fast_log.py).

1. $N_1=-32V_1$, so $V_1=0$. At order two $\mathsf X_2=-n^2-A^2$,
   $U_2=0$, $V_2=Z+Pw$ with
   $$
   P=n^2(d/2+3b_{20}-3b_{02}-3/4)+3nA b_{11}+(d/2+2)A^2.
   $$
   The remaining $N_2$ equation yields $P=n^2+2A^2$. At order
   three the $w$ coefficient of $N_3$ is $32AP/3$ and the
   quadratic $w$ coefficient of $U_3$ is zero.
2. If $P\ne0$ then $\mathcal N Z=P$ and $A=0$. In particular $t$
   is in $\mathbb C$. Since $\mathcal N^2 R=0$ and $P=n^2$ is
   nonzero, $R$ is affine in $Z$ over $\mathbb C$. Therefore the
   homogeneous functions $zt$ and $z^3R$ both vanish along the
   proposed curve, since $z^2Z$ is regular and $z=0$ there.
3. If $P=0$ then $A=nS$ with $S^2=-1/2$. Reality in the formula
   for $P$ gives $b_{11}=0$ and $b_{02}-b_{20}=(d-7)/12$.
   The order-three $M$ equation gives
   $$
   c_{30}=7S(c_{03}-c_{21})/5+c_{12}-j_2/(5n)-d^2/120-d/10+13/40,
   $$
   hence $c_{03}=c_{21}$. The $C$ equation gives
   $\mathcal N R=n^2t/4+\text{constant}$. If $\mathcal N=0$ this
   fixes $t$, otherwise $t$ is constant because $\mathcal N t=0$.
   The $N_3$ equation then fixes $Z$ uniquely. Thus $t,Z$ lie in
   $\mathbb C$ even when $R$ is a logarithmic coefficient.
4. Continue with Riccati, $Q,C$ through order eight. At order four
   the solution $U_4$ is affine in $w$ with free constant $H$.
   For the higher orders the solver uses degree at most
   $\lfloor r/3\rfloor$ in $w$, sufficient by products and the
   nonresonant pivots. The driver evaluates the solved jets again.
   At $w=0$ the two residuals have these parts of degree at least
   two in $R,H$:
   $$
   \begin{aligned}
   N_7&:\quad (544/5)SnR^2-(192/5)RH,\\
   M_8&:\quad 36SnR^2-12RH .
   \end{aligned}
   $$
   The remainders are affine in $R,H$ over the constants. These
   equations force $R$ constant. Indeed if $R$ were transcendental,
   eliminating $H$ would give a polynomial in $R$ with nonzero
   cubic term by the distinct ratios $17/6$ and $3$ of the
   displayed coefficients after extracting $Sn$. Thus again $zt$
   and $z^3 R$ vanish on the curve.

Finally $U=(z/c)v$ has nonzero leading term on the given curve
and $\Delta U/U$ tends to 1 or 3. The unit $z/c$ has zero
logarithmic derivative at the fixed point. On the curve normalization
the derivation vanishes at the point and the leading term of $U$
has that eigenvalue. Equivalently, modulo functions of order strictly
above that term, the projection of $U$ to generalized degree 1 or
3 is nonzero. These projections are precisely $zt$ and $z^3R$,
both shown to vanish. This contradiction proves Lemma F.
