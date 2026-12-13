# A periodic jet argument at a zero primitive Hessian

**CLAIM. Written proof, internally checked.** Assume the hypotheses of
[the brief](BRIEF.md), including flat agreement with the rotation.
Suppose the transverse Hessian of $\Psi$ vanishes, and the first
nonconstant normal Taylor term is a nonzero homogeneous polynomial
$Q(x,y)$ of degree $d$, using physical radial and vertical coordinates
in a meridional plane. The result in this file is
$$
             Q_{yy}\not\equiv0
       \quad\Longrightarrow\quad K=R\text{ near the core}.     \tag{18}
$$
In particular this allows a leading round power of any even degree.
The argument permits a sequence of rational plateaus. It needs only
a sequence of thin open shells on which the full-profile equation
holds. The comparison is made on one circle on each such shell.
The main issue is uniformity as the coefficients of a first-order
system for jets grow at the core.

## 1. A suitable ray and a sequence of circles

Write $R=\partial_\phi$ in cylindrical coordinates $(\rho,\phi,z)$,
using the orientation of the rotation. Normalize the major radius to
one and take $x=\rho-1,y=z$. All jets of $B$ and $\Psi$ at the
circle are rotational by the hypotheses and $[B,K]=0$, $K\Psi=0$.
One may differentiate the pullback by the rotation flow to see this.
By the two-ray argument applied to the same shrinking leaf $Q$ is
semidefinite, hence $d$ is even, $d\ge4$. On a ray with $Q\ne0$,
$\Psi$ is strictly monotone with nonzero derivative near zero, away
from the endpoint. Every small torus meets the ray, so $d\Psi$ is
nonzero on the punctured tube after shrinking. In particular $B$ and
$K$ are transverse on each regular leaf.

The action-disk period conclusion of
[S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L766)
([Q5 §2](../../rounds/R22/strategy/REVIEW.md)) implies that the
relative transform tends to zero. It never vanishes here. There are
therefore open intervals of nonzero derivative in the regular label
arbitrarily close to zero. On each, irrational leaves are dense, so
the angular equations give $\mathcal L_K B^\flat=0$. In these open
shells every $v=K-R_*$, $R_*$ any affine Euclidean Killing field,
satisfies
$$
          \operatorname{div}v=0,\qquad
               (\nabla v+\nabla v^\top)B=0.                   \tag{19}
$$

Use the curvature $k$ of magnetic lines, $T=B/|B|$, their Frenet normal
$N$ and binormal $L$. Write
$$
 \lambda=(N+iL)\cdot\nabla_{N+iL}T,\qquad
 \gamma=k(\tau+N\cdot\nabla_L T)
$$
where $\tau$ is the torsion. We choose a ray $P(r)$ with $Q\ne0$ so
that uniformly along the circles $X(r,t)=\Phi_t(P(r))$, $\Phi$ the
$K$ flow,
$$
       |\lambda|\asymp |\gamma|\asymp r^{d-2},\qquad
       |B\times K|=O(r^{d-1}),\qquad k\asymp1.                \tag{20}
$$
To check this, $X$ agrees to every order with the rotating ray.
The meridional components of $B$ have first possible degree $d-1$
given by $R\times\nabla Q/|R|^2$ at leading order, since
$B=(AK+K\times\nabla\Psi)/|K|^2$. Thus $T$ is the signed
azimuthal unit vector plus $O(r^{d-1})$ in the rotating frame.
The field-direction derivative preserves this order, so $N,L$ are
the circular frame up to $O(r^{d-1})$ and $\tau=O(r^{d-1})$.
The leading transverse derivative of $T$ is a nonzero multiple of
the quarter turn applied to $\operatorname{Hess}Q$. The leading
term of $\gamma$ is thus a nonzero multiple of $Q_{yy}$ and the shear
vanishes in that degree precisely where the Hessian is scalar.
A homogeneous polynomial of degree $d>2$ with scalar Hessian everywhere
is zero. Hence one ray works by (18). Write $r_j\downarrow0$ for
radii on the chosen ray belonging to the open shells of (19).

## 2. The fourth derivatives and a finite system

We use the degree-four calculation of
[S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L505),
[Q5 §5a](../../rounds/R22/strategy/REVIEW.md#L111)
and [X79, second prolongation](../X79/type/two_step.md).
Here is the required quantitative version. Use Euclidean jets, with
the evaluation frame adapted to $(N,L,T)$ at the point. The degree-four
polynomial of a solution of (19) is, modulo linear expressions uniformly
bounded by $C|j^3 v|$,
$$
    v_4=(W-s\nabla H,H),\qquad
    W=W_H+W_{\rm harm}+e L X_1^4.                              \tag{21}
$$
Now $s$ is the polynomial coordinate along $T$, $(X_1,X_2)$ the two
transverse variables, $H$ a transverse harmonic quartic, and
$W_{\rm harm}$ a combination of $(1,\pm i)(X_1\pm i X_2)^4$.
Here $|W_H|\le C|\lambda||H|$, norms being any fixed coefficient
norms. We have
$$
       |\gamma||e|+|\lambda||W_{\rm harm}|
                          \le C(|j^3 v|+|H|),\qquad
       |\lambda||H|\le C |j^3 v| .                            \tag{22}
$$
Indeed S6's bounded projection through degree five uses just $k\ne0$.
Its $R_3$ coefficient gives the last bound. In $R_2$ the real stream
column is $-6\gamma X_1^2$, the harmonic columns
$24 k\lambda(X_1+iX_2)^2$ and its conjugate. The three polynomials
are independent, and the remaining columns have size bounded by
$C|H|$. This proves (22). The projection and coefficient solves can
be taken smooth in the moving frame prior to the divisions by shear
and $\gamma$, by constant rank of the projection step. In particular
$j^4 v$ is determined linearly by $j^3 v$ on the guarded set, with
coefficients smooth in the background jets except for finite powers of
the two denominators. The local matrices can be constructed in the
rotating frame with the same formulas around the circle. Equivalently
one may solve the full prolonged linear system by a fixed nonzero
minor in that frame, using the rank and pivots just described.

Let $Y$ collect $j^3v$ in a Cartesian frame rotated by $t$, for all
tensor slots. Pulling back to $X(r,t)$ gives
$$
                    Y_r=A Y,\qquad Y_t=C Y .                  \tag{23}
$$
Here $A,C$ denote matrices, unrelated to the magnetic pairing.
On a fixed punctured parameter strip they have Laurent expansions
bounded below in powers of $r$, with smooth remainders to arbitrary
order and coefficients independent of $t$. Indeed after rotation all
background jets and the frame have $t$-independent Taylor expansions,
and (20) permits division. The same holds for the coordinate derivatives
in (23), with the constant infinitesimal rotation of tensor slots
included in $C$. Formula (23) is asserted for the unknown only on open
subintervals where (19) holds, though the matrices are defined across
all the gaps.

## 3. Periodicity bounds the angular derivative uniformly

Here is a general argument for (23). Start with the rows of
$$
                   C_r-A_t+C A-A C
$$
and close the list under sending any row $a$ to $a_r+aA$ and to
$a_t+aC$. Every actual row so generated annihilates $Y$ on the
open intervals of solution, by commutation and differentiation.
Take the span $W$ of their Laurent series over $\mathbb R((r))$.
On the quotient of formal row space by $W$, the operators
$$
                 \nabla_r a=a'+aA,\qquad J a=aC
$$
are well-defined and commute, now using the formal matrices.
Commutation holds because the curvature rows were included and
the series have no $t$ dependence. In any basis the first operator
is differentiation plus a matrix. Hence the derivative of the matrix
of $J$ is a commutator with that matrix. All traces of powers are
constant, so the monic characteristic polynomial $P$ of $J$ has
real constant coefficients. Use $P=1$ for the zero quotient.

By Cayley–Hamilton the rows of $P(C)$ lie formally in $W$. Choose
a finite basis from the generated rows. In the actual expression for
$P(\partial_t)Y$, replace derivatives using (23). Its coefficient matrix
has series $P(C)$ since all $t$ derivatives of the coefficients have
zero series. Subtract finite Laurent truncations of the formal row
combinations of the chosen basis, to an arbitrarily high order.
These subtractions do not change the value on $Y$. We conclude,
uniformly in $t$ at the solution radii,
$$
              |P(\partial_t)Y|\le C_b r^b |Y|                 \tag{24}
$$
for every fixed $b$. No convergence of the formal combinations or
uniform width of the solution intervals is needed.

On a $2\pi$-periodic circle this implies
$\|Y_t\|_\infty\le C_0\|Y\|_\infty$ independently of small $r$.
For degree one use (24) directly. For degree at least two, the Fourier
multiplier $P(i n)$ bounds the $H^2$ norm by the $L^2$ norms of $Y$
and $P(\partial_t)Y$, up to a constant accounting for finitely many
small frequencies. Use the one-dimensional $H^2$ bound on the first
derivative. Degree zero forces $Y=0$. Also any uniformly converging
limit of bounded solution circles as $r\to0$ solves
$P(\partial_t)Y=0$ in distributions and is smooth.

## 4. Passing to an axis jet

At each selected radius subtract the unique affine Killing field
$R_*$ matching $K$ and the skew part of its gradient at $X(r,0)$.
Keep it fixed as an ambient field when using (23) on the surrounding
open shell. Suppose $Y$ is nonzero on a sequence of these circles and
divide $v,Y$ by $\|Y\|_\infty$ for each. Take a uniformly converging
subsequence by (24). The limiting array has norm one.

On each normalized circle,
$$
                |H|\le C,\quad |\nabla^4 v|\le C r^{2-d}.      \tag{25}
$$
Indeed $|K\cdot\nabla(\nabla^3 v)|\le C$ by the angular estimate
(the rotating frame has bounded derivative). By (21) the contraction
of the fourth tensor with $T$ controls $\nabla H$ modulo bounded
terms. Since the transverse part of $K$ is $O(r^{d-1})$ with
nonzero limiting tangent part, (21)–(22) give
$|H|\le C+C r^{d-1}r^{2-d}(1+|H|)$. Absorb the last term, then use
(22). This proves (25). We will use in particular the small product
of the meridional magnetic direction ratios with fourth derivatives.

Every nonzero angular Fourier component of the limiting jet has zero
strain through two derivatives, as shown below. The zero mode has this
property as well. In fact for $S=\tfrac12\mathcal L_K g$,
$\int_0^{2\pi}\Phi_t^* S\,dt=0$. Subtracting $R_*$ and normalizing
just divides this identity by the same constant. Differentiate it
through order two in the starting point. The pullback matrices converge
uniformly to those of the rotation and higher derivatives of the
flow to zero, since the agreement is flat all along the core.
Thus the average of the limiting array of the strain and its first
two Cartesian derivatives in rotating slots is zero.

## 5. Fourier calculation at the circle

We give the nonzero-mode check explicitly. Convert the jets to
cylindrical components $(a,b,z_*)$ and derivatives in $\rho,y,\phi$.
In the limit all angular derivative slots are differentiation in the
circle parameter. For derivatives through order three this follows
by differentiating the lower arrays around the orbit and using
$K-\partial_\phi$ flat. When one extra derivative occurs in this
identification use (25), so a flat coefficient still kills the error.
Differentiated equations can equally be passed in distributions in
$t$.

Put $q=-B_z/B_\phi$, $s=B_\rho/B_\phi$ in physical cylindrical
components. Their limiting meridional jets are real, constant in angle
and vanish through degree two. Define
$$
\begin{split}
 T_1&=q(a_y+(z_*)_\rho)-2s a_\rho,\\
 T_2&=-s(a_y+(z_*)_\rho)+2q(z_*)_y,\\
 E&=s^2a_\rho-s q(a_y+(z_*)_\rho)+q^2(z_*)_y .
\end{split}
$$
The four equations (19) read exactly
$$
 a+\partial_\phi b=\rho E,\qquad a_\rho+(z_*)_y=-E,\qquad
 b_\rho-b/\rho+\partial_\phi a/\rho=T_1,\quad
 b_y+\partial_\phi z_*/\rho=T_2.
$$
Use them through meridional degree two, together with the equality
of the crossed derivatives of $b/\rho$ through degree two. In the
latter, the derivatives of $T_1,T_2$ can require fourth derivatives
of $v$. They are multiplied by $q,s=O(r^{d-1})$ and so disappear
by (25). In the limit $E$ vanishes through degree three, and
$T_1,T_2$ vanish through degree two.

For a mode $n\ne0$ write $l=i n$, $Z=z_*$ in that mode. Differentiating
the first relation and eliminating $b$ gives
$$
 a_\rho=(1+l^2)a/\rho,\quad
 a_y=l^2 Z/\rho,\quad Z_y=-a_\rho,\qquad
 Z_\rho=a_y+2Z/\rho+C/l,                                     \tag{26}
$$
through degree two, with
$$
          C=\rho^2\{\partial_\rho(T_2/\rho)-\partial_y(T_1/\rho)\}.
$$
For the first two equations one needs the first relation through
degree three. Its degree-three angular derivative of $b$ is obtained
in distributions from the bounded third jet along the circle, using
(25) as above. The last relation is the crossed derivative identity.
All these operations are linear in the mode because the limiting
background jets are independent of angle.

Let $a_0,Z_0$ denote the values at $\rho=1,y=0$. Equate the crossed
derivatives of $Z$ in (26) through degree one. This gives
$$
             2(1+l^2)a/\rho^2=C_y/l                           \tag{27}
$$
through degree one, since $Z_y=-(1+l^2)a/\rho$ and
$Z_\rho=(l^2+2)Z/\rho+C/l$. Thus $(1+l^2)a_0=0$.
At the origin the only possible meridional strain left is
$w=(a_y+Z_\rho)/2=(1+l^2)Z_0$. The two diagonal entries vanish.
Consequently $C_{yy}(0)$ is a real multiple of $w$, since the cubic
jets of $s,q$ are real and only the degree-zero strains enter.
Differentiating (27) in $y$ gives $2l^2 w=C_{yy}(0)/l$.
Since $l$ is nonzero purely imaginary, $w=0$.

For $|n|>1$ this gives $a_0=Z_0=0$. For $|n|=1$, subtract a complex
Euclidean Killing mode matching those two values. Horizontal translations
supply $a_0$, and rotations about horizontal axes supply $Z_0$ at
$y=0$. All Killing modes have zero strain. Now (26) starting at zero
values gives zero first derivatives. Therefore $C$ also vanishes through
degree two and (26) gives zero second and third derivatives. The first
undifferentiated relation recovers $b$ through degree three. This proves
the asserted strain conclusion in all nonzero modes.

Thus the entire limiting strain jet vanishes. The Cartesian
second-derivative identity
$\partial_i\partial_j v_k=\partial_i S_{jk}+\partial_j S_{ik}
-\partial_k S_{ij}$ for $S=\operatorname{sym}\nabla v$ kills the
second and third derivatives of the limit. In fixed Cartesian components
the limiting gradient is constant around the circle, by differentiation
along the orbit. It vanishes at $t=0$ by our choice of $R_*$ and the
zero strain. The value of the limit vanishes likewise. This contradicts
unit norm.

## 6. Conclusion

There must be a solution circle with $j^3(K-R_*)=0$ there.
The guarded finite system in §2 along arbitrary short segments
gives actual equality on a neighborhood of that circle. The affine
Killing field is a rotation, since on a saturated patch the orbits
have least period $2\pi$. On nearby leaves magnetic transversality
and analyticity in magnetic time propagate equality to a shell as
in [Q5 §5c–d](../../rounds/R22/strategy/REVIEW.md#L111).
By the same shell result equality extends inward while the pairing
stays nonzero. The original first jet on the core identifies this
rotation with $R$, proving (18).
