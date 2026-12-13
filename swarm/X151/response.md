# The response to new constants at every order

**Theorem T (CLAIM, written proof with exact checks).** On the real
particular branch of [the brief](BRIEF.md), consider the $m-1$
compatibility equations of [X28 H6](../X28/higher_order_reduction.md)
for the degree-$m$ shape, $m\ge4$. Hold all earlier inputs fixed.
The dependence on the following new scalar inputs is affine.

| $m$ | Inputs | Identically invisible direction among them |
|---|---|---|
| even | $B_m$ and $[r^{m-2}]p_\psi$ | none |
| odd | $B_m,\ \iota_{m-1},\ I_{m+1}$ | $B_m\mapsto B_m+c\,v(u^2+v^2)^{(m-1)/2}$ |

Here the last column records directions invisible on **all**
geometries. The even transform coefficient $\iota_m$ for even
$m$ and $[r^{m-1}]p_\psi$ for odd $m$ do not yet enter. Uses of
the same coefficients at later orders are a separate matter.
There are $m+2$ effective coordinates after the indicated quotient.

* At a point the response has rank $m-1$.
* On any real arc where $k$ varies it has rank **$m+2$ over the
  constants**. At every point where $k'\ne0$ the original rows
  together with just the first **two** derivatives of the $C$
  rows have that rank. No derivatives of $Q_m$ are necessary.
* For $m\ge7$, the first derivatives of the $C$ rows suffice at
  any point where $(k',\sigma')\ne(0,0)$.
* At $m=4,5,6$ the first derivatives can leave one undetermined
  effective coefficient. The exact exceptional sets are given
  below. For $m\ge5$ even at $k'=0$ two derivatives suffice if
  $\sigma'\ne0$.
* For $m=5$ on either moving geometry in [Theorem P](level5.md),
  take just $C_{52},C_{53},C_{54}$, their first derivatives and
  $Q_5$. These seven rows are nonsingular on the seven effective
  columns wherever $k'\ne0$.

The rank calculations assume the basic equations for the first
shape. They do not need the lower residuals to vanish. Thus they
apply to the affine response even at an order where an obstruction
has already been found. The cases $m=4,5$ recover the real moving
ranks of [X85](../X85/level5_structure.md) and
[X87](../X87/level6.md), with a uniform derivative bound. The
argument below also deals with constant data at every order.

## A scalar potential for the shape difference

Write $w=(u,v)^\mathsf T$, $q=u^2+v^2$,
$Jw=(-v,u)^\mathsf T$, $T=\partial_\theta=(Jw)\cdot\nabla_w$,
$D=\partial_s$, $n=\nu\ne0$. The first transverse map is $M w$ with
$$
 M=\begin{pmatrix}1/k&0\\k\sigma&k\end{pmatrix},\qquad
 G=M^\mathsf T M,\qquad
 G^{-1}=\begin{pmatrix}A&B\\B&C\end{pmatrix}
       =\begin{pmatrix}k^2&-k^2\sigma\\-k^2\sigma&k^{-2}+k^2\sigma^2\end{pmatrix}.
$$
The letters $G,T$ are local notation for the metric matrix and
angular derivative here. Put
$$
 \mathcal L=A\partial_u^2+2B\partial_{uv}+C\partial_v^2,\qquad d=m+1.
$$
Let $\delta$ denote a difference of inputs in the table. Set
$r_*=\delta[r^{m-2}]p_\psi$ for even $m$, and
$j=\delta\iota_{m-1},\ i=\delta I_{m+1}$ for odd $m$. Take the
unused quantities in each parity to be zero. The terms below with
zero prefactors are omitted, including the corresponding powers of $q$.

The new data leave $\delta Z_m=0$. The transverse shape difference
is $M V$, where $V=J\nabla_w f$ for a homogeneous form $f$ of degree $d$,
$$
  -f_v=\delta B_m+(r_*/m)q^{m/2}.
  \tag{T1}
$$
Indeed the variation in the degree-$m$ longitudinal pairing H3
gives the first component. In even degree H0 changes the flux
coefficient of the helical covariant field by $-r_*/m$,
so the variation of $[G_b S]_m$ in arclength units is
$-2\delta B_m-2(r_*/m)q^{m/2}$. The shear term for odd $m$ in
that pairing would act on $Z_1=0$. H4 is precisely
$\operatorname{div}_w V=0$ by $\det M=1$.
The undetermined coefficient of $u^d$ in $f$ is a function of
$s$ and represents the free binormal shape. All other coefficients
are constants by (T1). H1 gives
$\delta\beta_{m-1}=-2r_*v q^{(m-2)/2}/n$ since the linear strength
is $u$. In odd degree the new current affects the terminal scalar
$-[IS]_{m+1}/q$ by $-i q^{(m-1)/2}$. The new shear coefficient
has no lower-shape effect and no scalar effect here. These facts
also follow by counting degrees in H0–H5 using $I_0=0$ and
$\beta_0=0$.

**Identity before eliminating the binormal coefficient.**
For $R_{m+1}$ in H5 including the free shape, one has
$$
 d\,\delta R_{m+1}=
 \mathcal L\left((D+nT)f+\frac j d q^{d/2}\right)
 -\frac{2r_*}{n}u q^{(m-2)/2}-d\,i q^{(m-1)/2}.
 \tag{T2}
$$
This also holds for $m=2,3$.

To prove it, write the disk pairing as a one-form
$$
 P=(D_b X)\cdot d_w X -
     S\{\beta\,w\cdot d_w w+(I/q)Jw\cdot d_w w\},
 \qquad D_b=D+\iota T
$$
in physical space. By Euler's identity the projection in H5 is the
Cartesian curl of the homogeneous degree-$m$ pair divided by $d$.
Indeed applying $P$ to $Jw$ and subtracting $T(P(w))/d$ produces
$q(\partial_u P_v-\partial_v P_u)/d$. See also
[Q5's calculation](../../rounds/R22/strategy/REVIEW.md#L79).
The next longitudinal displacement adds an exact differential.

Only the first shape pairs with the new degree-$m$ shape in
this difference. Put $H=M^\mathsf T(DM+\tau JM)$. Suppress exact
differentials in the disk. Using the Euclidean pairing of
coefficient vectors with $d_w w$, the shape terms give
$$
 \begin{aligned}
 &HV+G DV+nG TV
   +(\nabla_w V)^\mathsf T (H w+nGJw)\\
 &\hspace{10mm}\equiv (H-H^\mathsf T)V+G DV+n(G TV+JG V).
 \end{aligned}
$$
The tangential Frenet terms pair with zero first-order tangential
displacement. Since $V=J\nabla f$, the skew term is a gradient.
Also $TV=J\nabla(Tf)+JV$ and $GJ+JG=(\operatorname{tr}G)J$,
so the only term left modulo gradients is
$GJ\nabla((D+nT)f)$. Its curl is $\mathcal L((D+nT)f)$.
The new shear contributes $j q^{(m-1)/2}GJw$, with curl
$\mathcal L(j q^{d/2}/d)$. The scalar terms just computed now
give (T2). This proves the cancellation of the derivatives of $M$
as well as the torsion. All differences are exact because two
new shapes cannot pair at this order.

## Coordinates and the last two equations

For even $m$ the angular operator $T$ on degree $d$ is invertible.
For odd $m$ its image is the subspace of zero angular mean,
with kernel the radial form $q^{d/2}$. The $j$ term in (T2) fills
the missing radial direction. The kernel corresponds via (T1)
to the single invisible strength direction in the table. These
facts follow immediately from the finite angular Fourier expansion.
Thus for the constant part of $f$, $nTf+j q^{d/2}/d$ can be
any degree-$d$ form. The freedom to add a constant times $u^d$
to $f$ changes precisely the coefficient of $u^{d-1}v$ in this
form. Choose this coefficient zero and denote the remaining
variable multiple in $f$ by $\phi(s)u^d$.

In the basis $\binom{d}{l}u^{d-l}v^l$, the coefficients inside
$\mathcal L$ in (T2) are now
$$
 z_0=a_0+D\phi,\qquad z_1=-n\phi,\qquad z_l=a_l\quad(2\le l\le d)
$$
for arbitrary constants $a_0,a_2,\ldots,a_d$. Put $t=\lfloor(m-1)/2\rfloor$
and $c=(2r_*/n+di)/(dm)$. This is one further free constant.
Vanishing of (T2) is equivalent to
$$
 A z_l+2B z_{l+1}+C z_{l+2}=c b_l,\qquad 0\le l\le m-1,
 \quad b_l=
 \begin{cases}
 \displaystyle\binom{t}{l/2}/\binom{m-1}{l},&l\text{ even},\\
 0,&l\text{ odd}.
 \end{cases}
 \tag{T3}
$$
The omitted binomial factors and numerical scalings are nonzero.
The equations with $l\ge2$ are the differences of the $C$ rows.
The $l=1$ equation determines $\phi$ pointwise since $An\ne0$.
After substitution and differentiation of this solution the $l=0$
equation is equivalent to the $Q_m$ difference, with a nonzero
coefficient on $a_0$. In particular there is no hidden unknown
derivative. This is H6 in the new coordinates.
At a single point all rows have independent pivots, by solving
$l=m-1,\ldots,2$ downwards with coefficient $A$ and using
the last pivot $A$ on $a_0$.

## Uniform rank from derivatives of the high coefficients

Suppose a vector of constants is in the kernel of the indicated
stack. Put $v=(A,2B,C)$ and $U=G^{-1}$, so $U$ is positive definite
and $\det U=1$. At a point with $U'\ne0$, $\det U'<0$ since
$U^{-1/2}U'U^{-1/2}$ is a nonzero real symmetric traceless matrix.
For $c=0$, the equations for $l=2,3$ and their first derivatives
form a Sylvester matrix in $a_2,\ldots,a_5$. Its determinant up to
sign is
$$
 (AC'+CA'-2BB')^2-4(AC-B^2)(A'C'-(B')^2)=-4\det U'>0 .
$$
Thus these coefficients vanish. The other coefficients up to
$a_d$ vanish successively using $C>0$. Then the solution for
$\phi$ vanishes identically, so $a_0=0$ from the undifferentiated
$Q_m$ row.

To obtain $c=0$ at $k'\ne0$, use the second derivatives too.
If $v,v',v''$ are independent, the odd equation $l=3$ and its
derivatives give $a_3=a_4=a_5=0$. Differentiating $l=2$ then gives
$A'a_2=0$, whence $a_2=0$ and $c b_2=0$. If they are dependent,
$U''=\lambda U+\mu U'$ at this point. Differentiating the
determinant twice gives $\lambda=-\det U'\ne0$. Thus the second
derivative of the $l=2$ equation implies $\lambda c b_2=0$.
In both cases $b_2>0$.

For $m\ge7$ one derivative suffices. Apply the three-term
operation with coefficients $v'$ to the high equations and the
operation with coefficients $v$ to their derivatives. At a fixed
point the two operations commute as polynomials in the index
shift. Subtraction gives
$$
 c\,(A'b_l+2B'b_{l+1}+C'b_{l+2})=0,\qquad 2\le l\le m-3 .
$$
At $l=2,3,4$ this would force $A'=B'=C'=0$ if $c\ne0$.
Indeed $b_4/b_2$ and $b_6/b_4$ differ. The second minus the first is
$4t/((2t-5)(2t-3))$ for $m=2t+1$ or
$4(t+1)/((2t-3)(2t-1))$ for $m=2t+2$. This proves the assertion.

For $m=5$ the same operation gives
$c(A'/3+C')=0$. On either geometry of Theorem P, with the
amplitude parameter denoted here by $A_*$,
$$
 \sigma^2=2A_*/k^2-1-k^{-4},\qquad C=2A_*-A .
$$
Thus $A'/3+C'=-2A'/3\ne0$. In fact the $6\times6$ determinant
on $a_2,\ldots,a_6,c$ in (T3), all three equations followed by
their first derivatives, is $(A'/3+C')(-4\det U')$.
This yields the stated seven-row test. The same result holds on
any real geometry where $A'/3+C'\ne0$.

### Exact rank using one derivative

Assume $U'\ne0$. The original $C,Q_m$ rows and the first
derivatives of the $C$ rows have rank $m+2$ except in the
following cases, when it is exactly $m+1$.

| Degree | Condition for one missing direction |
|---|---|
| $4$ | always |
| $5$ | $A'+3C'=0$ |
| $6$ | $A'+C'=B'=0$ |

Indeed when $c=0$ we already have injectivity. For any fixed
$c$, use the Sylvester matrix above to solve $l=2,3$ and their
derivatives, then $l=4,\ldots,m-1$ in order to determine
$a_6,\ldots,a_d$ using $C>0$. The commutation conditions above
are sufficient as well as necessary. The one with index $l$ is
the equation of the derivative with index $l+2$ multiplied by
$-C$ modulo the original rows and the two preceding derivatives,
up to overall sign. Thus the remaining derivatives vanish in
order if the conditions hold. Finally $Q_m$ just determines
$a_0$. For $m=4$ the list of conditions is empty, for $m=5$
it is the single condition already found, and for $m=6$ use
$b_2=b_4=1/5$, $b_3=b_5=0$. [rank6.py](rank6.py) checks
all eight maximal minors of this last high-coefficient matrix
over the polynomial ring. [Transcript](rank6.txt).

To see that two derivatives suffice at $k'=0$ for $m\ge5$,
suppose $\sigma'\ne0$. Then $A'=0$ and $B'\ne0$. Only $m=5$
and $C'=0$ need checking. In the dependent case of $v,v',v''$
the determinant argument above still applies. Otherwise $l=3$
and its derivatives give $a_3=a_4=a_5=0$. A nonzero $c$ would
force $a_2,a_6$ both nonzero in $l=2,4$, hence $A''=C''=0$
by the second derivatives. Then $v'$ and $v''$ are dependent,
a contradiction.

For a nonhomogeneous response, use any nonsingular minor to
recover the effective constants. Check the original rows with
these values and require the recovered functions to be constant
on the arc, just as in [X87's rational recovery](../X87/level6.md).
With $k'\ne0$ the two-derivative stack above always supplies
a minor. This is a test for the compatibility of that level.

## Constant data and formal freedom

For $k,\tau,\sigma$ constant with Riccati, the strength columns
alone suffice at every even $m\ge2$ and at odd $m\ge3$ unless
$G$ is isotropic. At an isotropic section and odd $m$ the new
current $I_{m+1}$ supplies precisely one missing direction. Here
the prescribed earlier profiles, pressure and transform coefficients
may be arbitrary. This is a statement of **formal**, order-by-order
solvability with suitable new strengths.

Indeed, with other inputs fixed and $f$ taken constant in $s$,
the strength plus the binormal coefficient map to
$\mathcal L T f$ up to a unit. The elliptic Laplacian
$\mathcal L$ is onto homogeneous forms of degree $d-2$, by changing
variables to $M w$ and using ordinary harmonic decomposition.
For odd $d$, $T$ is invertible. For even $d$, the range of $T$
is the zero-mean subspace. If $G\ne I$, the $\mathcal L$-harmonic
form $((M w)_1+\mathrm i(Mw)_2)^d$ has mean
$$
 2^{-d}\binom{d}{d/2}
 \left((1/k+\mathrm i k\sigma)^2-k^2\right)^{d/2}\ne0.
$$
Indeed vanishing would require $\sigma=0,k=1$. A real or imaginary
part can therefore remove the mean of any preimage without
changing its image under $\mathcal L$. In the isotropic case
the mean-zero angular sector maps onto the mean-zero sector and
the radial target is missing. By (T2) the mean response there is
$j-i$, so one may solve for the new current. The free binormal
coefficient always has a nonzero pivot on the $l=1$ equation.
Thus after the H6 elimination the strength rank is $m-1$ in the
surjective cases and $m-2$ in the exceptional case. H3–H6 keep
all shapes constant in the Frenet frame, completing the induction.
[Proposition S](circles.md) gives analytic examples on circles for
each choice of the leading data.

## Checks

Run from repository root
~~~sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/moving_lift.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/lift_check.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/rank6.py
~~~
[Moving calculation](moving_lift.py) · [output](moving_lift.txt) ·
[constant calculation](lift_check.py) · [output](lift_check.txt).
The checks vary all new columns simultaneously in E1–E5 through
$m=5$ before using the last binormal pivot, keeping the basic
moving jets in the first script. The higher-degree statements
follow from the argument above. The harmonic means are also checked
through degree fourteen.

