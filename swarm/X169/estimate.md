# A uniform a priori estimate for smooth variations at a pressure circle

This is a technical part of [pressure.md](pressure.md), **CLAIM**.
I use X148's [pressure inverse](../X148/pressure-inverse.md)
and [collar](../X148/pressure-collar.md) with some changes. The needed
identities and modal estimates are accepted in their original settings
([review](../X148/REVIEW.md), items 1–5). Here the input is an
**already smooth variation** with its actual traces, there are no
profile or amplitude columns, and no assertion of existence of an
inverse for arbitrary smooth data is needed. The angular estimates
below use polynomial weights at width zero.

Take the scaled data and boundary functional $\mathcal F$ as in
[pressure.md §1](pressure.md). The time and label means of the
variations satisfy
$\Pi\dot Y=y\mathcal H\dot q$, $\Pi\dot Z=0$, where $\mathcal H$
is harmonic extension. The background need not solve the equations.
The profile $a$, boundary target $A$, parameters $\sigma,\kappa$ and
constant shift $d$ are fixed in the differential. Let
$L=D_{Y,Z,q}\mathcal F$, and write $\dot U=R(t)\dot Y$,
$\dot X=(\dot Y,\dot Z,\dot q)$ in this file. Use ordinary Cartesian
$C^j$ norms on the section times the fast circle, ordinary angular ones
for boundary data. In a sufficiently small neighborhood of the
specified seed, for $K=10,48$,
$$
 \|\dot X\|_{C^K}\le C\left(\|L\dot X\|_{C^{2K+10}}+
 \sum_{j=\pm1}|[y\cdot\dot Y]_{j,1}|_{r=1}\right).                  \tag{1}
$$
Take real variations or include the conjugate anchors too. The
constant depends on the limiting profile. It is uniform as the two
small parameters go to zero and through Robin crossings of the
$(-1,1)$ mode. The inequality includes all frequencies, with no
dependence on the winding of the boundary waveform.

## 1. The reference estimate

Let $T=\partial_t$, $Q=1-\Pi$, and $\Lambda=\nabla\log
a_0(|y|^2/2)^2=\lambda y/r^2$ with $0\le\lambda\le1/2$.
Use the rotation action on tensors in the disk (polar components for
vectors) for the index $j$, and time index $n$. Set
$$
 N=\max(1,|n|),\quad R_*=(1+|j|/N^2)^{1/2},\quad
 D_* =N/(1+\sqrt\kappa N),\quad M=1+|j|+|n|.
$$
All norms without subscripts in this section are bulk $L^2$, subscript
$b$ denotes boundary $L^2$. For oscillating $z,v$ use
$$
 \begin{split}
 \mathcal X&=\|R_*\nabla v\|+\|R_*N z\|+
 \|R_*(1+\sqrt\kappa N)v\|+\|N R_*^2 v\|_b+\|z\|_b+\|\dot q\|_b,\\
 \mathcal Y&=\|R_*D_* f\|+\|R_*p\|+\|N^{-1}p\|_b+\|k\|_b .
 \end{split}
$$
For $l=0,\ldots,2K+8$ place $M^l$ inside each norm to define
$\mathcal X_l,\mathcal Y_l$. The data are
$$
 \begin{split}
 f&=\operatorname{div}z-\kappa_{hi}T v,\\
 p&=\nabla v+Tz+2Jz+\Lambda(v+T^{-1}y\cdot z),\\
 k&=Tv+y\cdot z+\dot q\quad(r=1),
 \end{split}                                                        \tag{2}
$$
with $\kappa_{hi}=\kappa$ for $|n|\ge n_0$ and zero otherwise,
$n_0$ a sufficiently large fixed integer. Then
$$
 \mathcal X_l\le C_l\left(\mathcal Y_l+
       \sum_{j=\pm1}|[y\cdot z]_{j,1}|_{r=1}\right).                 \tag{3}
$$

Here is how to use the modal estimates of X148 §§2–3. The mean of
$k$ is $\dot q$. In a high time mode put $v'=\rho v$ with
$\rho=a_0^2$ evaluated at $r^2/2$. The matrix
$\mathcal M=(I+2J/(in)-\Lambda\otimes y/n^2)^{-1}$ is uniformly
positive Hermitian. Elimination gives
$z=(i/n)\mathcal M(\rho^{-1}\nabla v'-p)$ and the conormal of
$\mathcal M(\rho^{-1}\nabla v'-p)$ is $-in k-n^2\rho^{-1}v'$.
The integrated energy controls
$\|\nabla v'\|+(1+\sqrt\kappa N)\|v'\|+N R_*\|v'\|_b$, using
Poincaré with boundary term and the least Dirichlet energy of the
harmonic extension in each $j$. The source pairing costs
$\|p\|+D_*\|f\|+\|k\|_b/R_*$ times that energy norm.
Multiply by $R_*$ and use (2) to control the normal and tangential
traces, with $|j|\|v\|_b/N\le N R_*^2\|v\|_b$.

For bounded time frequencies use exactly the divergence lift
$z_0=\nabla\Delta_{\rm Dir}^{-1} f$ of X148 §3. Its bulk and normal
trace are bounded by the $L^2$ norm of $f$ by energy and Green's
formula against the harmonic extension; the tangential trace is zero.
The solenoidal $j=0$ problem has zero radial component, tangential
component $p_s/(in)$, and a first-order gradient equation for $\rho v$
with prescribed endpoint. For $j\ne0$ put $H=r z_r$,
$z_s=i\partial_{\log r} H/(jr)$ after the lift. The Robin form in
$dx=d\log r$ is
$$
 \int\rho (|H'|^2+(j^2-C\lambda)|H|^2)dx+
       \rho(1) C|H(1)|^2,\qquad C=j(j-2n)/n^2 .
$$
The last values here are at radius one. The weak data are precisely
[X148 (6)](../X148/pressure-inverse.md), without profile or amplitude
columns. If $C<0$, completion to
$\int\rho(|H'+C H|^2+(j^2-C^2)|H|^2)$ leaves only $j=n=\pm1$.
For $C\ge0$, $C/j^2\le2$ except $(-1,1)$ and its conjugate.
Thus outside those exceptions the form has zero kernel, also at the
endpoint $\lambda=1/2$. For large $|j|$ at fixed bounded $n$ it
uniformly controls $E^2=\int (|H'|^2+j^2|H|^2)$ and
$j^2|H(1)|^2$. For pure $p$ data its source costs
$O(|j|\|p\|E)$, for pure $k$ data $O(j^2|k||H(1)|)$; in the
latter case compare the minimizing solution at fixed endpoint with
$r^{|j|}H(1)$ to obtain $E^2\lesssim |j||k|^2$. This gives the required
bulk half derivative since $\|z\|=E/|j|$. The gradient equation, scalar
trace bound $\sqrt{|j|}|v(1)|\le\|\nabla v\|$ and tangential equation
give the remaining bounds. In the finitely many remaining modes
the form is coercive plus compact by decay of $\lambda$ at zero and
the endpoint term. On each exceptional mode the additional endpoint
value $H(1)$ in (3) annihilates its kernel by uniqueness of the ODE
with both endpoint data zero. The Fredholm estimate on the complement
thus gives (3) there too. This step does not need a positive first
eigenfunction or a transverse profile variation. Multiplication by
$M^l$ is modewise throughout the reference problem.

## 2. Small perturbation, including the real angular norms

In X148 (7)–(10) of pressure-inverse.md take $u=\kappa$ wherever
$u=m^2\epsilon^2$ occurs, and use $\epsilon=\sigma\kappa$ in the
frame formulas. Use unscaled variations $\dot U,\dot Z$, no common
factor to divide out. The formulas hold also by differentiation of
the scaled expressions, since they use the material variation
$\eta_i(\partial_i-\kappa b_i T)+\kappa v_0 T$. In particular
$$
 z=Q\eta,\qquad v=Qv_0+cP\dot S,\qquad
 \dot{(cP\,dS)}=d(cP\dot S)+c(\dot P\,dS-\dot S\,dP).              \tag{4}
$$
This removes every spatial derivative of the unknowns from the
bulk equations except $\operatorname{div}z,\nabla v$. In
$\dot S=\Pi\dot F,\dot P=T^{-1}Q\dot F$, integrate
$h T v_0$ by parts in time. The pointwise equations giving
$\Pi\eta,\Pi v_0,\dot S$ from $z,v,\dot q$ are the nonsingular
finite matrix of X148 §4, with mean data $y\mathcal H\dot q,0$.
At the seed these three quantities are respectively
$y\mathcal H\dot q,Jy\cdot(y\mathcal H\dot q),y\cdot(y\mathcal H\dot q)$.
All reconstructions of the original variation use only order zero
operators in time. The estimates of §4 apply with a small coefficient
$o(1)$ where $O(u)$ was used for geometry close to the seed, as follows.

Each polynomial multiplier in §1 including $M^l$ has ratio under
a shift by $(j',n')$ bounded by $(1+|j'|+|n'|)^{l+6}$ uniformly in
$\kappa$, up to a constant. Convolution with a coefficient is therefore
bounded in that norm by its angular $C^{l+12}$ bound, by summing the
weighted absolute Fourier coefficients uniformly in $r$. Tensor
products are taken in the rotation action and the same proof applies.
The mean lift satisfies
$\|M^l R_* y\mathcal H\dot q\|\lesssim\|M^l\dot q\|_b$
by integration of $r^{2|j|}r\,dr$. Its boundary bound needs no
$R_*$ factor. Returning from a mean to oscillations may place two
additional time derivatives on the coefficient. Thus the finite
matrix and its deviations from the seed have the bounds stated in
X148 §4 in these norms. In particular in the bulk, applied to
$z,v,\dot q$, the errors in (2) have the following bounds.

* The divergence tilt $\kappa b\cdot Tz$ costs
  $O(\sqrt\kappa)\mathcal X_l$ by $\kappa D_*\le\sqrt\kappa$.
  The leading term $-\kappa Tv$ is retained at high time. The
  difference $Qv_0-v$ is a small coefficient times a mean. Lower
  terms on $z$ use $D_*\le N$, and the term $\kappa v_0 T\mu$
  uses $\kappa D_*\le\sqrt\kappa$.
* In the covector equation $Q(g-I)Tz$ is small in both the bulk
  $R_*$ and boundary $N^{-1}$ weights. The $v$ tilt
  $\kappa b T v$ uses the scalar mass term $\sqrt\kappa N$ in
  bulk and the scalar boundary bound. After (4) all remaining
  differences from $2Jz+\Lambda(v+T^{-1}y\cdot z)$ have small
  coefficients on order zero operations. In particular $P,dP=o(1)$
  and $c\nabla S\to\Lambda$.
* The trace of $\dot F$ differs from $Tv+y\cdot z+\dot q$ by
  $o(1)\mathcal X_l$ in boundary $M^l L^2$, using the boundary
  norm of $Tv$. The angular variations of the two arguments of
  the boundary waveform are bounded by $C\mathcal X_l$ there.
  Indeed use [the collar quotient (5)](../X148/pressure-collar.md)
  and the centered $s$ primitives from pressure.md. In the
  derivative of either primitive the time derivatives of the
  variation move to smooth coefficients under the final time
  average, commuting through time projections and centered
  primitives. There is at most one $s$ derivative on the variation,
  including in $Tw,P_s$. Commute it to the outside, where the
  centered $s$ primitive absorbs it. Full means use integration
  by parts. This is the proof of X148 collar (6) on the real
  boundary, with $M^l$ allowed by the multiplier bound above.
  Multiplication by the derivatives of the small oscillatory
  waveform makes its contribution $o(1)\mathcal X_l$.
* Replacing the two anchors by those on $\dot Y$ costs
  $o(1)\mathcal X_l$ by reconstruction, since the seed difference
  $\dot Y-z$ is stationary.

All small multipliers here need only finitely many derivatives, through
$l+30$ in the original inputs suffices. These bounds follow from the
same formulas even at off-solution backgrounds. They require no
$\kappa$ rate for the small deviations, since the factors of
$\kappa$ multiplying the time tilts are geometric identities.
Consequently (3) absorbs the errors and bounds $\mathcal X_l$ by
the actual data norm and the indicated anchors.

## 3. Recovering ordinary derivatives

For precision, the following records a real-variable way to use X148
§5 without analyticity in the angles. Only smooth inputs are estimated.
Set $l=2K+8$. The preceding argument controls up to $l$ angular and
time derivatives in ordinary $L^2$, since $R_*,N\ge1$, and controls
the spatial gradient of the scalar as well. The harmonic lift has
ordinary spatial derivatives through $l$ in $L^2$ by its series in
$y_1\pm i y_2$. Apply spatial curl and $T^{-1}Q$ to the covector
equation and replace $\operatorname{curl}Jz=\operatorname{div}z$ by
the first equation. As in X148 (12)–(13), the result is
$$
 \operatorname{curl}[(I+\mathcal K)z]=p_1,\qquad
 \mathcal K=\Lambda\otimes y\,T^{-2}
       +T^{-1}Q(g-I)T+T^{-1}Q\mathcal B_{2,z}.
$$
The last operator inside the projection is the small order zero
error on $z$ from (4) and the mean solve. The expression $p_1$ uses
no spatial derivatives on $z,v$, at most two time derivatives on
them, and at most one spatial derivative of the data and mean lift.
This follows by putting every term acting on $z$ under the displayed
curl except $2Jz$, and replacing spatial derivatives on $v$ using
the covector equation, also in the time tilt. Here $g$ denotes the
scaled metric of X148. The norm of $\mathcal K$ in time $L^2$ at each
point is $\le1/2+o(1)$ by (4) and
$T^{-1}Q(g-I)Tz=Q((g-I)z)-T^{-1}Q((Tg)z)$. Its spatial and commuted
time derivatives of fixed orders are bounded by the corresponding
coefficient bounds. For commutation with time derivatives use the
last identity first so that only derivatives of the coefficients
occur; time projections and primitives commute with $T$.

Recover $k$ spatial derivatives with up to $l-2k$ further angular or
time derivatives for $k\le K+2$. On $r>1/3$ use divergence and the
scalar gradient for $\partial_r z_r,\partial_r v$, then the displayed
curl for $\partial_r z_s$, whose time coefficient
$I+\mathcal K_{ss}$ is invertible. For commuted angular or time
derivatives proceed in increasing order at each spatial order, so a
derivative on a coefficient leaves fewer of those derivatives.
In the interior apply
$\|\nabla z'\|_2^2=\|\operatorname{div}z'\|_2^2+
 \|\operatorname{curl}z'\|_2^2$
to cutoffs of the already differentiated field. The leading term
from $\operatorname{curl}(\mathcal K z')$ is bounded by
$\sqrt2(1/2+o(1))\|\nabla z'\|_2$ and is absorbed. Lower terms are
controlled as on the annulus with nested cutoffs. Rotation derivatives
here are tensor rotation derivatives, so the principal operators
commute with rotations. Spatial derivatives transform as extra tensor
indices. Alternatively only time derivatives need be retained in the
interior, as rotation derivatives there are combinations of Cartesian
ones. This induction costs at most two extra angular or time derivatives
per step on the preceding spatial order by the description of $p_1$;
a spatial derivative falling on data or the lift is charged to that
spatial step. The original data through $l+2$ derivatives suffice,
also for $\mathcal Y_l$ since $R_*D_*\lesssim M$. Coefficients through
$l+30$ suffice by the same product rules. Reconstruction using (4)
and Sobolev embedding from $H^{K+2}$ in three dimensions now give
(1). No step requires a distributional trace for a completed space.
