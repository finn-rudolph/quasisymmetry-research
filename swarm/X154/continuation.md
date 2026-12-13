# Smooth continuation from a circular core, including the angular defect

**CLAIM. Written proof, internally checked.** No current profile, shear
bound, phase arithmetic, analyticity or pressure gradient is assumed.
The variables below use Euclidean derivatives throughout. For the
extension of the angular data see [S6 Appendix C](../../rounds/R22/strategy/strategy.tex#L732)
and [Q5](../../rounds/R22/strategy/REVIEW.md).

## Statement

In the setting of [the brief](BRIEF.md), let the smooth angular action
$K$ agree to infinite order with the Euclidean rotation $R$ along its
circular core $\Gamma$. Let $T=B/|B|$, $N$ the inward unit normal of
the circle, and $L=T\times N$ there. If
$$
                   \operatorname{Hess}\Psi(L,L)\ne0
                 \quad\text{on }\Gamma,                 \tag{1}
$$
then $K=R$ in a whole neighborhood of $\Gamma$. In particular this
answers the definite-primitive question for every ellipse and tilt.
Condition (1) also allows rank one with kernel different from the
binormal. It is enough to check (1) at one core point because
$[R,B]=[R-K,B]$ vanishes to infinite order along the core, so the
first jet of $B$ there is transported by rotations. For example,
differentiate the pullback by the rotation flow in its time and
take its first jet along the core.

The argument uses only
$$
 [K,B]=0,\quad \operatorname{div}K=0,\quad
 KF=Kp=KA=DA=0,\quad A=B\cdot K\ne0,\quad F=B\cdot B
$$
besides force, solenoidality, the action, and the first jet interpretation
of (1). These are consequences of angular QS in the question. No equation
sets $\mathcal L_K B^\flat$ to zero.

## 1. The two variations

Use $D=B\cdot\nabla$ on Cartesian components, $M=\nabla B$ with
$M_{ij}=\partial_j B_i$, $H=p+F/2$, $c=\nabla H=DB$. Define
$$
 a=\frac{B\cdot R}{A},\quad U=aK-R,\quad V=[R,B],
 \qquad u=UH=-RH,\quad d=Du.
$$
Here a vector acting on a scalar denotes the directional derivative.
Both $U$ and $V$ are flat on the core. The advantage of retaining $V$
is that it is solenoidal and satisfies the exact linearized force
equation. Since $R$ is Killing, $D a=-u/A$ by differentiating
$B\cdot R$ and using $DA=0$ (the pairing is a flux function).
We have
$$
\begin{split}
 DU&=M U+V-(u/A)K, & DV&=-M V-\nabla u,\\
 B\cdot U&=0, & B\cdot V&=-UF/2,\\
 A\operatorname{div}U&=K\cdot V+UA-(\mathcal L_K B^\flat)(U),
 & \operatorname{div}V&=0.                                  \tag{2}
\end{split}
$$
Indeed the first row follows from $[B,U]=V-(u/A)K$ and the Lie
derivative of $\nabla_B B=\nabla H$ by the Euclidean rotation.
The second row uses $RF=2B\cdot V$. For the third row,
$RA=-UA=V\cdot K+B\cdot [R,K]$, $[R,K]=[K,U]-(Ka)K$,
and $\operatorname{div}U=Ka$. The defect is just a smooth coefficient.
In fact the divergence equation for $U$ only needs to have a smooth
right side of order zero.

Since $K$ kills $H$ and all its $D$ derivatives,
$$
 d=U(DH)+V H,\qquad
 Dd=G\cdot U+P\cdot V-c\cdot\nabla u,
 \qquad G=\nabla(D^2 H),\quad P=2D c .                        \tag{3}
$$
For instance $D(U(DH))=U(D^2H)+V(DH)$,
$\nabla(DH)=Dc+M^\top c$, and $D(VH)=c\cdot DV+(Dc)\cdot V$.

## 2. Three differentiations of the pressure equation

Write $O_j$ for a linear differential expression in $(U,V)$ of order
at most $j$ with smooth coefficients. Differentiating an $O_j$ by an
ordinary derivative gives an $O_{j+1}$. Applying $D$ to a derivative of
$U$ of order $j$ gives $O_j$ by (2) and commutation. For $V$ the only
extra order is the same derivative of $-\nabla u$.

Let $S b=M:\nabla^2 b$ and $T_V=\operatorname{tr}(M\nabla V)$.
Taking the divergence in $DV=-MV-\nabla u$ and using both zero
divergences gives
$$
                        \Delta u + 2 T_V=0.                   \tag{4}
$$
In particular $\Delta u=O_1$. Apply $D$, using
$[D,\Delta]b=-2S b-(\Delta B)\cdot\nabla b$ and
$D T_V=-S u+O_1$. This gives
$$
                       \Delta d-4 S u=O_1.                    \tag{5}
$$
Apply $D$ again. The commutator on $\Delta d$ contributes $-2 S d$
and $D(Su)=S d+$ a second order expression in $u$ alone. Further,
$D O_1$ is $O_1$ plus second derivatives of $u$. Substitute (3)
in $\Delta Dd$, replacing $-c\cdot\nabla\Delta u$ by
$2c\cdot\nabla T_V$ via (4). With some smooth matrix $Q$ we get
$$
 G\cdot\Delta U + P\cdot\Delta V + 2c\cdot\nabla T_V
             -6 S d + Q:\nabla^2 u=O_1.                      \tag{6}
$$
For clarity, differentiating $-c\cdot\nabla u$ twice in the product
rule also gives only second derivatives of $u$ and $O_1$ after the
displayed replacement.

A third $D$ now yields the essential identity
$$
                       4 c\cdot\nabla (S u)=O_2 .              \tag{7}
$$
The $\Delta V$ term costs $-P\cdot\nabla\Delta u=O_2$ by (4).
The $T_V$ term contributes $-2c\cdot\nabla(Su)$ and $-6S d$
contributes $+6c\cdot\nabla(Su)$ by (3), modulo $O_2$. All commutators
and the $Q$ term cost at most $O_2$. No differentiation of an
unspecified order estimate is needed. These are identities with
smooth coefficients.

## 3. Uniform estimate for the traces of fifth derivatives

We claim in a neighborhood of each core point satisfying (1) that
$$
            |\nabla^3\Delta(U,V)|\le C |j^4(U,V)|.            \tag{8}
$$
To detail the uniformity, fix a point in a small neighborhood and
use homogeneous Taylor polynomials in an auxiliary variable $X$ with
the usual factorial denominators. All coefficients without a jet
subscript in this step are frozen at that point. For $b$ let $b_m$
denote its degree-$m$ polynomial. In particular
$u_5=c\cdot U_5$ and
$d_5=\nabla(DH)\cdot U_5+c\cdot V_5$ modulo errors bounded in coefficient
norm by $C|j^4(U,V)|$. Denote equality up to such errors by $\simeq$.
Polynomial derivatives in $X$ preserve this error bound, with another
uniform constant. We write $\nabla,\Delta,S$ also for the frozen
operators in $X$.

First (2), (4), (7) give
$$
 B\cdot\nabla u_5\simeq0,\qquad \Delta u_5\simeq0,\qquad
                 c\cdot\nabla S u_5\simeq0 .
$$
Thus $S u_5$ is a homogeneous cubic with derivatives along $B,c$
and Laplacian all $\simeq0$. The vectors $B,c$ are independent near
the core. The linear map taking a cubic to those three outputs is
injective since a cubic in one remaining coordinate cannot be harmonic
unless zero. A bounded left inverse persists near the core point.
Consequently
$$
                  S u_5\simeq0,\qquad \Delta d_5\simeq0       \tag{9}
$$
by (5). This step never inverts the transverse shear.

Put $W=\Delta U_5$, $Z=\Delta V_5$, two vector cubics. Taking traces
of (2) and using the preceding estimates gives
$$
\begin{split}
 B\cdot W&\simeq0, & B\cdot Z&\simeq -\tfrac12 W\cdot\nabla F,\\
 B\cdot\nabla W&\simeq0, & B\cdot\nabla Z&\simeq0,\\
 \nabla\cdot W&\simeq0, & \nabla\cdot Z&\simeq0,\\
 c\cdot W&\simeq0, & \nabla(DH)\cdot W+c\cdot Z&\simeq0.
                                                               \tag{10}
\end{split}
$$
Here the second row uses $B\cdot\nabla V_5\simeq-\nabla u_5$ and
$\Delta u_5\simeq0$. In the last row use (4), (9). Apply the polynomial
Laplacian to the degree-three part of (6). The last two second-order
terms disappear by (9) and (4). We obtain
$$
      G\cdot\Delta W+P\cdot\Delta Z
       +2(c\cdot\nabla)\operatorname{tr}(M\nabla Z)\simeq0.   \tag{11}
$$

It suffices to verify injectivity of this last system (10)–(11)
on cubics at the core point. All matrices depend smoothly on position,
so an ordinary bounded left inverse then persists on a neighborhood.
At the core use a fixed orthonormal frame $(N,L,T)$ and transverse
coordinates $x,y$. Write $B=bT$, $c=c_0N$ with $c_0=b^2\kappa>0$
since $b$ is constant along the circle. Then $Dc$ is tangent to the
circle, hence so is $P$. Put $\beta=N\cdot M L$. The hypotheses give
$$
 \operatorname{Hess}\Psi(L,L)=-(A/b)\beta,\qquad
              L(DH)=c_0\beta.
$$
For the first identity differentiate $\nabla\Psi=B\times K$ along
$L$ using $K=(A/b)T$ and $\nabla_L K=\nabla_L R=0$ there. The
second follows from $\nabla(DH)=Dc+M^\top c$.

For an exact kernel of (10) all terms are independent of the third
variable. Also $W_T=W_N=0$ and
$$
 W_L=e x^3,\qquad Z_N=-\beta e x^3,\qquad
 Z_L=3\beta e x^2 y+f x^3,\qquad
 Z_T=-W\cdot\nabla F/(2b).
$$
In particular $Z_T$ is a multiple of $x^3$. In (11) the coefficient
of $y$ can come only from
$2 c_0 \beta\,\partial_x^2 Z_L$. Indeed $P_L=0$ and the other second
derivatives of $Z_L$ have no $y$ term. This gives
$12 c_0\beta^2 e=0$. Since $\beta\ne0$, now $e=0$, and the coefficient
of $x$ gives $12 c_0\beta f=0$. Thus $W=Z=0$ in the kernel.
This proves (8) by the two bounded inverses above.

## 4. From traces to actual rotation

For completeness here is the point estimate needed for unique
continuation. The finite array $Y=j^3(U,V)$ satisfies
$|\Delta Y|\le C(|Y|+|\nabla Y|)$ by (8). For any scalar $v$ compactly
supported away from the origin in a punctured ball in three dimensions,
use the norm with measure $dr\,d\omega/r$ about the chosen point.
For large half-integers $t\in\mathbb N+1/2$,
$$
 t\|r^{-t}v\|+\|r^{-t}r\nabla v\|
                \le C_1\|r^{-t} r^2\Delta v\|.                \tag{12}
$$
In $s=\log r$ conjugate $r^2\Delta=\partial_s^2+\partial_s+\Delta_{S^2}$
by $e^{-ts}$. On the Fourier frequency $\xi$ of $s$ and spherical degree
$l$ the multiplier is $(i\xi+t-l)(i\xi+t+l+1)$. Its modulus controls
$t+|\xi|+l$ uniformly since $|t-l|\ge1/2$. Parseval proves (12),
including the conjugated radial derivative $\partial_s+t$ and the
angular gradient. Sum in squares for arrays. For a flat function with
outer cutoff the estimate follows by removing an inner cutoff for each
fixed $t$, using flatness of all derivatives.

Use (12) on $Y$ times an outer cutoff supported in a sufficiently
small ball. The first-order and order-zero terms absorb via factors
$r$ and $r^2$. The cutoff errors have norm bounded by $C_2 r_1^{-t}$
if the cutoff varies only at $r\ge r_1>0$. Letting $t$ increase forces
$Y=0$ for $r<r_1$. By compactness we have $U=V=0$ on a neighborhood of
the whole core. Restrict to a smaller saturated neighborhood for $K$,
possible by compactness of its circle action. There $R=aK$ with
$Ka=0$ by divergence. The least periods of both are $2\pi$ and
$a$ is near one, hence $a=1$. This proves the assertion. In particular
the original given tori and the field are invariant even on pressure
plateaus. Continuation over the connected regular interval with
$A\ne0$ then follows from [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L111).
