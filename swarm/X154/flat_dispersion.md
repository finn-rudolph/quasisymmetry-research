# A scalar angular-frequency equation with a lower-order remainder

**CLAIM, internally checked.** Use the frame and equations of
[flat_frame.md](flat_frame.md). The small quantity here is
$s=|\nabla\Psi|+|\nabla^2\Psi|$. We will take a Fourier coefficient
of the four **scalar** unknowns $Z$ with respect to $K$. For now
take a complex solution of those equations satisfying
$KZ=i n Z$, $n$ any integer. Errors from taking this coefficient in
the actual system are addressed below and in
[flat_modes.md](flat_modes.md).

For a fixed integer $l\ge 2$ and $m$ sufficiently large depending
on $l$, there are two scalar linear differential expressions $V_m^\pm$
of order $m$, and smooth bounded complex coefficients $A_\pm,B_\pm$
with all fixed derivatives bounded, independent of $n$, such that
$$
 \boxed{\quad
   (i n\lambda_\pm^2-A_\pm\lambda_\pm-B_\pm P_\pm) V_m^\pm
              =\mathcal R_\pm(\mathcal Y_{m-l}) .\quad}       \tag{60}
$$
Here $P_+=g+i h$, $P_-=g-i h$, $\lambda_+=\lambda$,
$\lambda_-=\bar\lambda$. The rows on the right are smooth and
independent of $n$. In the unit circular limit
$$
                   A_\pm\longrightarrow 1/2,\qquad
                   B_\pm\longrightarrow -1/4.                \tag{61}
$$
The coefficients $V_m^\pm$ agree with the respective $v_m^\pm$
in (55) up to smooth lower terms of order $\le m-1$. Only finitely
many jets enter. More precisely (60) is an identity modulo linear
combinations, with smooth bounded coefficients, of the equations used
and their derivatives, through order $m+1$ on the unknown. The
equation $KZ=i n Z$ is used just once, for $v$, after the other
eliminations. Thus taking up to two more derivatives in (60) costs
at most order $m+3$ on the unknown in the original equations, with
no small denominator other than the ones already cleared in (60).

## Why the two signs decouple to arbitrary fixed depth

Use rectangular Taylor polynomials at the point, in the plane
spanned by $N,L$ there with coordinates $\xi,\eta$. They differ
from the ordered derivatives of [flat_frame.md](flat_frame.md) by
smooth lower terms. Use the corresponding polynomials of $u,z,v,w$,
always as scalars. At homogeneous degree $j$ we distinguish three
spaces of polynomials, spanned respectively by
$$
 \zeta^{j-b}\bar\zeta^{b},\qquad
 \bar\zeta^{j-b}\zeta^{b},\qquad
 \xi^{j-b}\eta^b,\qquad 0\le b\le B,\qquad \zeta=\xi+i\eta .
                                                               \tag{62}
$$
For any fixed width $B$ the sum is direct when $j$ is sufficiently
large. For example under the nondegenerate pairing with homogeneous
constant-coefficient differential operators of degree $j$, the
annihilator of one such space consists of polynomials vanishing to
multiplicity $B+1$ at its corresponding projective direction. This
follows by changing the two linear forms to coordinates and testing
the first $B+1$ monomials. The three linear factors are distinct,
so the intersection of the annihilators is the space divisible by
their product to that multiplicity. Dimension gives the assertion
for $j\ge3(B+1)-1$. Fix linear projections onto these three spaces
in their sum, extended arbitrarily on a fixed complement.

Here are details on the widths used in the calculation. In a fixed
number of neighboring degrees of a prolonged differential equation,
an input in one of (62) contributes to the same type with width
increased by at most a fixed number, independent of the large degree.
Indeed a constant-coefficient derivative does not increase $b$ and
a multiplication by a polynomial increases it by at most that
polynomial's degree. Only bounded degrees of coefficient Taylor
polynomials can occur when the differential order and the drop in
the degree of the unknown are fixed. This applies also on restricting
to the transverse plane. In the rectangular coordinates at the
point, (49) expresses the first longitudinal derivative of the scalars
by a transverse differential operator of order one with smooth
coefficients in a whole neighborhood. To see this solve for the
four longitudinal derivatives. The matrix is invertible at the
center, where $X,Y$ are transverse and $D$ is longitudinal.
Differentiation then expresses the fixed number of longitudinal
slots in the original equation by operators of no larger order on
the plane. The high prolongations are taken in constant transverse
slots after this step.

Solving $Y f=G$ on homogeneous polynomials by a primitive in $\eta$
preserves the three types with bounded increase of width and one free
$\xi^j$. For the first type integrate powers of $\zeta$ times a
polynomial of bounded degree, reducing that degree by integration by
parts, and use the conjugate procedure for the second. For the third
type increase $b$ by one. Solving $\Delta f=G$ similarly has two
free harmonic powers. On the first two types use
$\Delta=4\partial_\zeta\partial_{\bar\zeta}$, increasing the
smaller exponent by one. On the third use two integrations in $\xi$
followed by the finite alternating series correcting the $\eta$
derivatives. The exponent of $\eta$ decreases by two at each correction.
These operations can be made by fixed linear maps on the sum,
extended by any fixed right inverses on a complement.

In the band $m-l+1\le j\le m+1$ solve (51) with its lower terms
retained, in order of increasing $j$. Solve first for $u_j$ by
$\Delta$, then for $z_j$ by $Y$, then for $v_j$ by $\Delta$ using
the known $u_j,z_j$, then for $w_j$ by $Y$. This introduces at
each degree precisely the six scalar coefficients in (55), two for
each type, with the particular solution on $v_j$ chosen to have no
pure harmonic monomial in its own type. The free real-direction
coefficients here need not be taken by traces. All terms from below
the band are kept as smooth linear combinations of $\mathcal Y_{m-l}$.
Induction using the preceding operations shows that, modulo these
lower terms, every contribution from any one type stays in that type
with bounded width through the band, also after applying (52), (53)
or $K$ once. There are only $l+1$ degrees and a fixed number of
operations at each, each with a finite width bound independent of
$m$. Choose a common upper bound $B$ for the intermediate widths first,
then $m$ large enough for the direct sums at all intermediate degrees.
The inverses can for instance be fixed on the width actually needed
at each step. On the unused degrees their choice affects only lower
terms. This proves decoupling to the stated finite depth, with no
asymptotic diagonalization assumption.

One explicit choice is $B=5(l+2)$ and $m=10000$ for $l=500$.
Indeed in an equation of order $r$ taken in degree $j-r$, a term with
$d'\le r$ derivatives on an input of degree $h$ uses a coefficient
of degree $j-r+d'-h\le j-h$. The increments $j-h$ telescope along
each term of the successive substitutions, with total at most $l$.
At most four polynomial inversions per degree in (51) each add at
most one to the width. Homogeneous solutions have width zero before
the subsequent substitutions. The final application of (52), (53)
or $K$ has the same coefficient bound and needs no polynomial
inversion. With the indicated $m$, even $m-l-2$ exceeds
$3(B+1)-1$. The argument uses only finite-dimensional linear maps,
without constructing matrices of this size computationally.

For precision take $V_m^+$ to be the coefficient of $\zeta^m$ in the
first projection of the full transverse polynomial of $v$ at degree
$m$, and likewise for the other sign. At order $m$ this agrees with
the free coefficient of (55) modulo lower terms. Within the band it
differs from that free coefficient only by terms from the same sign in
lower degrees and the below-band remainder. These triangular changes
of coordinates have diagonal one. We make the same convention for
$u_j^\pm,v_j^\pm$ within this proof, so projections of a differentiated
equation can be taken before making any substitutions on the unknown.

## Solving the finite band

We describe the $+$ calculation. After the preceding substitutions,
retain only the coefficient of the pure $\zeta^{j-2}$ in its own
type in (52) at order $j$, and of $\zeta^{j-3}$ in (53) at index
$j-1$. For $m-l+1\le j\le m$ use the former equations, and for
$m-l+2\le j\le m$ the latter. These give a square matrix on
$$
      u_{m-l+1}^+,\ldots,u_m^+,\qquad
      v_{m-l+1}^+,\ldots,v_{m-1}^+
$$
with $V_m^+$ and below-band terms as data. This matrix is invertible
in the circular limit. Indeed (52) there involves just $u$ as shown
in (54) and its differentiated scalar equations. The $u$ Laplacian
itself in that model has lower terms in $u$ alone, so the first set
is triangular with diagonal $2c j(j-1)/\rho$. Then (53) gives the
$v$ columns triangularly with diagonal
$2c^2(j-1)(j-2)/\rho$. The term of order $j$ in (53) is zero at the
circular model. The use of rectangular transverse slots is legitimate
in (54), as there they are $-\partial_\rho,\partial_y$ on the
meridian. Thus on a small tube the inverse is smooth bounded, including
fixed derivatives. The only occurrence of $V_m^+$ on the right has
a factor $\lambda$ from (52) at $m$. Consequently all solved variables
are smooth multiples of $\lambda V_m^+$ modulo the below-band terms.

Now put $U=u_{m+1}^+$, $V=v_{m+1}^+$ in the same projection convention.
Modulo the below-band terms the next two equations give
$$
     \lambda U=a_0 V_m^+,\qquad
     \lambda V=a_1 U+a_2 V_m^+,                              \tag{63}
$$
with smooth coefficients. In (53) this is because the principal
term on $U$ is $4c(m+1)m(m-1)\lambda U$. In (52) the only order
$m+1$ column besides $U$ in this type is
$-4c(m+1)m\lambda V$. Include the contribution of the particular
solution proportional to $\lambda U$ in the coefficient on $U$.
In the unit circular limit (54) gives
$$
             a_0\to-1/(2(m+1)),\qquad a_1\to1/2.
$$

Finally project the degree-$m$ equation $Kv=i n v$ onto the same
pure coefficient. The right side is **exactly** $i n V_m^+$ by the
projection convention. Use (49) in $Kv=q Dv+g Xv+h Yv$. At order
$m+1$ the two pure columns are $-(m+1)q U$ and $(m+1)P V$.
The other term of that order in this type is a smooth multiple
of $\lambda U$ from the particular solution. Thus
$$
             i n V_m^+=-(m+1)q U+(m+1)P V+a_3 V_m^+
$$
modulo the below-band terms, with a smooth $a_3$. Multiply by
$\lambda^2$ and use (63), without division. This proves (60) with
$A_+=-(m+1)q a_0+\lambda a_3+(m+1)P a_2$,
$B_+=(m+1)a_1 a_0$. The other sign uses conjugate coefficients, with
the same $i n$ on the unknown.

All changes used smooth matrices of bounded fixed size about each
point, with coefficient derivatives bounded uniformly. In particular
differentiating the below-band terms once or twice gives smooth rows on
$\mathcal Y_{m-l+1}$ or $\mathcal Y_{m-l+2}$. This refers to ambient
derivatives of the identity, not to differentiation of an inequality.

## Use for an actual Fourier coefficient

For $Z_n(P_0)=\langle e^{-i n t} Z(\Phi_t P_0)\rangle$ the scalar
equation $K Z_n=i n Z_n$ is exact. In every fixed differentiated
system through order $j$ on the unknown, substitution of $Z_n$
in the other equations incurs errors at most
$C_a s^a\|\mathcal Y_j\|_{L^2}$ on the original circle, for every
fixed $a$. Indeed compare spatial differentiation under the integral
with the fitted rotation, using (39), its flow consequence and the
rotational jet bounds in [flat_orbit.md](flat_orbit.md). The equations
are geometric scalar or frame-component identities and hold for the
original $Z$ at each orbit point. Integrating the errors uses just
the $L^1$ bound by $L^2$ on the period. No powers of $n$ are needed
in this estimate. Hence (60) and its first two derivatives apply with those
errors when the original circle is normalized through order $m+3$.
