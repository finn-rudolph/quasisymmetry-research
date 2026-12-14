# No pair on any separated thin cable about the circle

**CLAIM for review.** This is an actual neighborhood exclusion,
independent of the rapid-spin theorems. It covers the fixed finite
multiplicity, no leading cross-section rotation geometry of
[X144's resonant cable](../X144/construction.md). No parameter
expansion, first-variation rate, restriction to a prescribed
boundary or limiting shape of the tori is required.

## 1. Statement

Take a sequence of embedded periodic products with a fixed action
parameter period $2\pi m$, $m$ a fixed positive integer, $\epsilon$
positive tending to zero, and
$$
 X=e_R+\epsilon E U(y,\tau)+\epsilon e_\phi W(y,\tau),
 \qquad E=(e_R,-e_z),\qquad B\circ X=a(y)X_\tau/h,\quad h=|X_\tau|^2 .
                                                                    \tag{1}
$$
Here $a>0$, the frame is evaluated at $\tau$, and $y$ ranges over
a fixed closed round disk in $\mathbb R^2$. Suppose in smooth
norms
$$
            U\longrightarrow y+c(\tau),\qquad
            W\longrightarrow W_0(\tau).                           \tag{2}
$$
Smooth convergence on the closed chart suffices. It is enough to
have it through order 120. A stationary relabeling/different
action origin giving (2) is allowed. Assume the MHD hypotheses of
the brief with the full nested filling in this product. Alternatively
assume directly constant pressure and the force-free bulk equations
of §2 below. Allow any two selected angular QS tori with smooth
nested Jordan section curves on this disk. In particular the
selection may vary with the field, and the curves may approach
each other, the edge, or a point anywhere on the disk.

**Necessary condition for a sequence of pairs.** The radial
component $c_1$ of the leading section translation, after removing
its mean, satisfies
$$
                         c_1''+c_1=0 .                            \tag{3}
$$
Primes here and below denote $\tau$ derivatives. Both levels
must be resonant. In particular if $m>1$ **no such sequence
exists**. This excludes the entire multiple-cover class (2)
for both versions (I),(C). For $m=1$ the theorem still gives
the obstruction (3), with no assertion of symmetry in the
remaining case.

Indeed embedding with $m>1$ requires $c(\tau+2\pi)\ne c(\tau)$
at every $\tau$. At fixed physical azimuth the two corresponding
scaled section maps converge in $C^1$ to $y+c(\tau)$ and
$y+c(\tau+2\pi)$, since physical azimuth differs from $\tau$
by a small smooth periodic correction with small first derivatives.
If the translations agreed, their images would overlap, by the
inverse theorem on an interior subdisk. By (3) their first
components always agree. The continuous difference of the second
components has integral zero on one full period and hence a zero.
This proves the implication. The label disk can be of any fixed
positive radius.

For the hypotheses involving a supplied pressure, put $\Pi$ for
time mean and $Q=1-\Pi$. In (1) the tangential covector on the
product is $a(d\tau+\epsilon^2 b)$ with
$b_i=X_\tau\cdot X_i/(\epsilon^2 h)$. Force balance
$i_B dB^\flat=d\pi$ for pressure $\pi$ gives on averaging
$$
                   -a\,d a=(\Pi h)d\pi .
$$
In particular $d(\Pi h)\wedge d\pi=0$ on the disk.
But $\Pi h=1+2\epsilon(y_1+\Pi c_1)+o(\epsilon)$ in $C^1$
by (2), a submersion. No simple closed curve bounding a
disk there can have $\Pi h$ constant, by the extreme value
theorem. A regular level torus with nonzero pressure derivative
would give such a curve. Indeed pressure is a function of the
supplied regular label and every invariant torus in the product
is a circle family of whole lines by connectedness. This proves
constant pressure and hence constant $a$, which we can normalize
to one. A transverse angular level also requires $\Pi h$ constant
along its circle, by the common magnetic return time or the
translated profiles in action time. Thus only resonant levels
need be considered. If a chart is only part of the equilibrium,
the pressure argument requires a full pressure-varying level
there or the independent force-free assumption above.

## 2. Exact equations and gauge

Use the force-free equations of [X144 §1](../X144/construction.md),
$Q b=0$ and $Q(\mathcal J/h)=0$ for the Jacobian
$\mathcal J=\det(X_\tau,X_1,X_2)/\epsilon^2$. Define
$$
        F=(\log h)/(2\epsilon),\qquad f=Q F,\qquad T=\partial_\tau.
$$
Every resonant section has $f=0$ identically in time.

Take $\Pi W=0$ and $\Pi U=y$. For the first, change the origin
on each line by $\tau_{\rm old}=\tau+\epsilon k(y)$.
In the new frame the $W$ component is
$\epsilon^{-1}\sin(\epsilon k)(1+\epsilon U_1)+\cos(\epsilon k)W$
at shifted time. The mean is zero for a bounded smooth $k$
approaching $-\Pi W_0$ by the scalar implicit function theorem.
The leading planar component is unchanged. Relabel by $\Pi U$,
a translation plus a small smooth change, subtracting the mean
of $c$. These product changes preserve the bulk equations.
The new domain is a smooth perturbation of a fixed translated
disk. Time shifts do not change a vanishing oscillation.
We assume these gauges from now on.

With $q=\left.W\right|_{y=y_*}$ at a fixed interior reference
label, write $W=q+\epsilon P$, $\Pi P=0$.
In fact $P$ is uniformly bounded with sufficiently many derivatives.
To check this put $D=TU-W e_1$, $l=1+\epsilon U_1+\epsilon TW$.
Then $h=l^2+\epsilon^2 |D|^2$ and
$hb=(\nabla U)^t D+(l/\epsilon)\nabla W$. Hence
$$
 \nabla W/\epsilon=-Q\left[(\nabla U)^t D/h+
                                 \frac{l/h-1}{\epsilon}\nabla W\right].
$$
The right hand side is bounded since $l/h-1$ is $O(\epsilon)$
with derivatives, and integration gives the assertion. The
reference label can be any point in a fixed interior ball.
Our bounds use at most four spatial derivatives of the fluctuating
factors in products, a few further derivatives of unscaled
functions, and time interpolation through order 80.

Before taking the following coordinates, observe from (2) and
the formula for $h$ that $f\to c_1+W_0'$ (after the mean
changes). Thus one resonant level already requires $c_1=-W_0'$.
On the sequence put
$$
 U=y+\hat c+\eta,\qquad
 \hat c_1=-q',\quad \hat c_2=U_2(y_*,\tau)-(y_*)_2,\quad
 d=T\hat c-q e_1,\quad A=\nabla\eta ,
$$
where $A_{ij}=\partial_j\eta_i$. Then $\eta=o(1)$ smoothly,
$\Pi\eta=0$, $\hat c\to c$. Write $x=y_1$. In these variables
$$
\begin{split}
 D &=d+T\eta-\epsilon P e_1,\qquad
 L=x+\eta_1+\epsilon TP,\quad l=1+\epsilon L,\quad h=l^2+\epsilon^2 D^2,\\
 hb &=(I+A)^t D+l\nabla P,\qquad
 \mathcal J=l\det(I+A)-\epsilon^2\nabla P\cdot\operatorname{adj}(I+A)D .
                                                                    \tag{4}
\end{split}
$$
In particular $\nabla P=-d+o(1)$ and $b=o(1)$ with derivatives,
by $Qb=0$ and the mean gauges. No rate on $\eta$ has been
assumed. We use two exact consequences of (4):
$$
\begin{split}
 \operatorname{div}\eta
 &= -Q\det A-\epsilon Q[L\det(I+A)]
     +\epsilon^2 Q[\nabla P\cdot\operatorname{adj}(I+A)D]
     +(\Pi(\mathcal J/h)) Q h,\\
 T\operatorname{curl}\eta
 &= Q\operatorname{curl}(hb)-Q\operatorname{curl}(A^t T\eta)\\
 &\hspace{8mm}+\epsilon Q\operatorname{curl}
             [P(e_1+\nabla\eta_1)-L\nabla P] .                    \tag{5}
\end{split}
$$
The curl of $A^t d$ is zero. Our curl of a vector $v$ is
$\partial_1 v_2-\partial_2 v_1$.

## 3. A bound that does not see the shape of the disks

Let $\mathcal B$ be the closed disk bounded by the outer
resonant section. Use suprema on $\mathcal B$ and all times.
We prove, for every sufficiently small member with a pair,
$$
                \|\nabla^j f\|_\infty\le
                       \epsilon^{(9/25)(5-j)},\quad 0\le j\le4 .
                                                                    \tag{6}
$$
The unusual exponent is just to leave room in two strict
inequalities. All Cartesian derivatives of each indicated
order are included. Define
$$
       \delta=\max\left(\epsilon^{9/25},
          \max_{0\le j\le4}\|\nabla^j f\|_\infty^{1/(5-j)}\right).
$$
It tends to zero since $f=o(1)$ smoothly. The following derivative
bounds use $a_j=\epsilon+\delta^{4-j}$ for $0\le j\le3$:
$$
                  \|\nabla^j A\|_\infty\le C a_j .                 \tag{7}
$$
Indeed $\eta_1=f+O(\epsilon)$ with derivatives by (4).
All first derivatives of $\eta_2$ follow from divergence,
curl and the first derivatives of $\eta_1$. In the divergence
equation the only term without $\epsilon$ is quadratic in $A$.
In the curl equation apply the zero-mean primitive $T^{-1}$.
The term with $hb$ has $Q(hb)=b Qh=O(\epsilon)$ and
$\operatorname{curl}(A^t T\eta)$ is a sum of products of $A$
and $T A$, since the spatial Hessian terms cancel by symmetry.
At derivative order $j$, a product with top factor
$T\nabla^j A$ is handled by
$$
 T^{-1}Q[c\,T\nabla^j A]
       =Q[c\nabla^j A]-T^{-1}Q[(Tc)\nabla^j A].
$$
Terms containing $\nabla^j A$ can thus be absorbed by uniform
$o(1)$ of the other factor, using the bounded time primitive.
All lower terms are bounded by $C a_j$ by induction on $j$,
since the other factor with a time derivative is uniformly
bounded. All terms with explicit $\epsilon$ are bounded by
$C\epsilon$ using unscaled smoothness. This proves (7).


We need, for $0\le j\le2$,
$$
               \|\nabla^j\Delta f\|_\infty=o(\delta^{5-j}) .
                                                                    \tag{8}
$$
Here is the power count with derivative losses made explicit.
Time derivatives through order three in (7) are bounded by
$C a_j^{19/20}$ using only interpolation in the periodic time
variable with a bounded 80th derivative. For example use a
Taylor difference formula at 80 equally spaced nodes with step
$a_j^{1/80}$ for positive $a_j$, exact on polynomials through
degree 79, and the Taylor error. The same rule holds for the
bounds defining $\delta$. No spatial interpolation on the
moving domains is needed.

* In $\Delta\eta_1=\partial_1\operatorname{div}\eta-
  \partial_2\operatorname{curl}\eta$, differentiate (5) a
  total of $j+1$ times in space. The resulting bounds consist
  of $C\epsilon^2$, products
  $C(a_l a_m)^{19/20}$ with $l+m\le j+1$, and
  $C\epsilon a_{j+1}^{19/20}$. For the linear terms use
  $QL=\eta_1+\epsilon TP=f+O(\epsilon)$,
  $Qh=2\epsilon QL+O(\epsilon^2)$, also with derivatives.
  In $\operatorname{curl}(hb)$ one more spatial derivative
  can fall on $Qh$, so use the bound on $\nabla^{j+2}f$ there.
  For the last curl in (5) only first derivatives of $P,L$
  occur besides $A$, as the Hessian terms cancel. Its leading
  term $-2\partial_2 P$ receives at least one derivative.
  For $2\le k\le j+2$ use
  $$
            \|\nabla^k P\|_\infty\le
                      C(\epsilon+a_{k-2}^{19/20}+a_{k-1}^{19/20})
  $$
  also with one time derivative. This follows by differentiating
  $$
    \nabla P=-Q\left[d+T\eta+A^t(d+T\eta)
                  -\epsilon P(e_1+\nabla\eta_1)+\epsilon L\nabla P
                  -h b\right]
  $$
  from (4), using $Q(h b)=b Qh$. All nonleading terms in the
  last curl have a factor $\nabla\eta_1$ or $\epsilon$
  before differentiation.
* For $f-\eta_1$ use
  $$
       f=\eta_1+\epsilon Q\left[TP+
                      (|d+T\eta|^2-(x+\eta_1)^2)/2\right]
                           +O(\epsilon^2)
  $$
  with derivatives. After $j+2$ derivatives the same bounds
  apply, since the stationary $x^2$ drops out.

As $\epsilon\le\delta^{25/9}$, $a_0,a_1=O(\delta^{25/9})$,
$a_2=O(\delta^2),\ a_3=O(\delta)$, the lowest exponents in
these estimates are at least
$(19/20)(25/9+\alpha_j)$ with
$\alpha_0=25/9,\ \alpha_1=2,\ \alpha_2=1$, strictly greater
than $5-j$. This proves (8).

Since $f=0$ on the outer boundary, the first bound of (8)
and a fixed quadratic barrier on the bounded domain yield
$\sup_{\mathcal B}|f|=o(\delta^5)$ uniformly in time.

Suppose now $\delta>\epsilon^{9/25}$ along a subsequence.
Choose a point $y_i$ in the closed outer disk and time $\tau_i$
where one of the defining derivative maxima is attained, with
fixed multi-index after a subsequence. Write $\delta_i$ for
the scales. The real functions
$$
             P_i(Y)=\delta_i^{-5} f(y_i+\delta_i Y,\tau_i)
$$
converge in $C^4$ on fixed balls after a subsequence to a
**nonzero harmonic polynomial of degree at most four**.
Indeed their derivatives through order four at zero are bounded,
one of modulus one, and the fifth derivatives tend to zero
uniformly from $f=o(1)$ in the original chart. The Laplacian
jet through order two tends to zero by (8). If necessary use
a $C^5$ extension of $f$ across the edge of the original
chart with norm $o(1)$, only for this Taylor assertion. For
instance in round disk coordinates just outside the boundary
take a fixed linear combination of values at inward radial
distances $k$ times the exterior distance for $1\le k\le6$,
matching derivatives through order five by the Vandermonde
system, and a fixed cutoff. The near-identity relabeling also
extends by this procedure applied to its small displacement.
The estimates of the equations themselves used only points of
the actual disk.

On the rescaled closed outer disk $P_i=o(1)$ uniformly, and the
limiting polynomial vanishes at zero. The diameter of that
rescaled disk must tend to zero. Otherwise, by connectedness
take points of the disk tending to a regular zero of the
polynomial in a fixed ball, using a small circle centred at
zero avoiding its finitely many critical points. A fixed
small rectangle about that regular zero contains only one
graph of zeros of $P_i$ across it, by $C^1$ convergence.
The outer boundary lies in that zero set. Points of the outer
disk in a smaller rectangle tending to the zero force at
least one side of the graph in the larger rectangle to lie
in the disk. Indeed the two sides are connected open sets
disjoint from its boundary. This contradicts the uniform
$o(1)$ bound at points on both sides away from the graph.

Both nested curves have thus collapsed to zero after this
rescaling. If the harmonic polynomial has order $d_*\le4$
at zero, take any fixed direction off its leading zero rays.
Along a small diameter in this direction through a point
interior to the rescaled inner curve, the $d_*$-th derivative
of $P_i$ is nonzero for all sufficiently large $i$, by
$C^4$ convergence. But there are at least four distinct
zeros from the two curves. Rolle's theorem requires $d_*=4$
with exactly four zeros, all simple. The value at the interior
point has the sign at the positive end of the diameter, since
there are exactly two zeros on each half. Two directions
with opposite signs of the leading harmonic term now give
a contradiction. This proves (6).

## 4. Laplacian at the next order

All the following limits are uniform on $\mathcal B$ and in
time. From (6), the value, gradient and Hessian of $f$ are
$o(\epsilon)$, also after up to three time derivatives by
the preceding interpolation since $(18/25+9/25)(19/20)>1$.
Consequently (4) and $\nabla P=-d+o(1)$ give
$$
  \nabla\eta_1=\epsilon d'+o(\epsilon),\qquad
  \nabla^2\eta_1=o(\epsilon) .
$$
Indeed the quadratic term in $D$ has spatial derivatives
$o(1)$ and that of $x^2$ is stationary. Equations (5) now
give
$$
 \operatorname{div}\eta=o(\epsilon),\qquad
 \operatorname{curl}\eta=2\epsilon \hat c_2+o(\epsilon)
$$
also with one spatial derivative (the main terms are spatially
constant). In the curl equation the first two terms are
$o(\epsilon)$ by (7) with time interpolation, and the last
one divided by $\epsilon$ is $2 d_2+o(1)$, since
$\operatorname{curl}(P e_1-x\nabla P)=-2\partial_2 P$.
These statements for $A$ give
$$
 A=\epsilon
       \begin{pmatrix}d_1'&d_2'\\ d_2'+2\hat c_2&-d_1'\end{pmatrix}
                    +o(\epsilon)
       =:\epsilon M+o(\epsilon),\qquad
                   \nabla A=o(\epsilon).                         \tag{9}
$$
They hold also with up to two time derivatives, by the same
estimates (use (5) before the primitive for time derivatives
of the curl). From the differentiated covector equation,
$$
     P_{ij}/\epsilon= -T M_{ij}-d_j\delta_{i1}
                                  +d_i\delta_{j1}+o(1).            \tag{10}
$$
Indeed the terms differentiating $A$ in (4) are $o(\epsilon)$,
$Q(h b)=b Qh=o(\epsilon^2)$, and $\nabla P\to-d$ in the sense
of vanishing difference. In particular $\Delta P=o(\epsilon)$
also after one time derivative, and
$P_{22}/\epsilon=d_1''+o(1)$.

Now $Qh=o(\epsilon^2)$ through the second spatial derivatives,
using $h=\exp(2\epsilon F)$ and (6). Likewise $Q L$ has first
and second spatial derivatives $o(\epsilon)$ by (9)–(10)
and the definition of $L$. Take a spatial derivative of (5).
The derivative of $\det A$ is $o(\epsilon^2)$ by (9).
The order-$\epsilon^2$ determinant correction has spatially
constant leading coefficient, and $Q[L\det(I+A)]$ has spatial
derivative $o(\epsilon)$ by (9). In the curl row the gradient
of $\operatorname{curl}(A^t T\eta)$ is $o(\epsilon^2)$ since
the spatial derivatives of $A,TA$ are $o(\epsilon)$.
In the last term the gradient of the curl is
$-2\nabla\partial_2 P+o(\epsilon)$, by (9),(10) and
$\nabla L=e_1+o(\epsilon)$, $\nabla^2 L=o(\epsilon)$.
It follows that
$$
   \nabla\operatorname{div}\eta=o(\epsilon^2),\qquad
   \partial_2\operatorname{curl}\eta
                       =-2\epsilon^2 d_1'+o(\epsilon^2).
$$
Here the second relation uses $T^{-1}Q$ after (10).

Finally expand with two spatial derivatives
$$
 F=L+\frac{\epsilon}{2}(D^2-L^2)+
               \epsilon^2(L^3/3-L D^2)+O(\epsilon^3).
$$
We have $\nabla D=O(\epsilon)$, $\Delta D=o(\epsilon)$,
$\Delta Q(L^2)=o(\epsilon)$ and $\Delta Q(L^3/3-L D^2)=o(1)$.
These follow from (9),(10) and the constant leading spatial
value of $D$. Therefore
$$
 \boxed{\ \Delta f/\epsilon^2
     =\Delta\eta_1/\epsilon^2+o(1)=2d_1'+o(1)
                        \longrightarrow 2(c_1''+c_1) .\ }         \tag{11}
$$
If the right side is nonzero at any time, $\Delta f$ has
strict sign throughout the outer disk at that time for all
large members. Zero outer boundary data then preclude any
inner zero by the strong maximum principle. This proves (3).

## 5. Specialization

For [X144 construction §2](../X144/construction.md), $m=2$,
$c_1=4\cos(3\tau/2)$, so (11) is $-10\cos(3\tau/2)$.
[The finite check](cable_jet.py) uses X144's exact coefficient
engine with its stated gauges. Its [log](cable_jet.txt) gives
$QF=0$ through first order and the full second-order term
$\tfrac52(1-|y|^2)\cos(3\tau/2)$, confirming (11). Reproduce by
`SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X169 swarm/X169/cable_jet.py`.
This check is **exact** for the finite jet. The theorem does not
use that ansatz or the jet computation.

For X144 this applies on the whole original disk, also after
choosing a sufficiently short positive exterior collar depending
on $\epsilon$ so the uniform estimates persist. More explicitly
one may take the collar width tending to zero with smooth bounds
through the fixed finite orders by continuity, and rescale the
extended disk by its radius, which tends to one. As the design
torus is resonant and the period a submersion, any other angular
level in its given filling would yield the prohibited pair.
The result addresses actual smooth equilibria and hence also
any analytically regular instances. It gives no regularity of
the X144 cable itself beyond what that construction supplies.

