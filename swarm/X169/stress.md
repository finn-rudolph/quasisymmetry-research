# Beyond the QA crossing: stress on two pressure levels

**CLAIM for review.** In the pressure chart of [pressure §1](pressure.md)
take $\sigma,\kappa\to0$, $a\to a_0>0$ smoothly (through 20 derivatives
suffices here) and suppose
$$
     0\le\lambda=r\partial_r\log a_0(r^2/2)^2\le2/3 .
$$
Take $\lambda$ nondecreasing for the last step at $p=3$ below.
Assume deviations $U-R(t)y,Z=O(\delta)$ with $\delta=\sqrt\sigma$,
in $C^{20}$ on the full section. Use the given pressure spacing,
with an actual selected outer circle at normalized radius one
(or an outer level converging to a positive radius, by constant
rescaling). No relation between $\kappa$ and $\sigma$ beyond the
geometric scaling is needed. For sufficiently small parameters,
**a pair of angular QS levels must both be QA**. The levels need
not stay apart or avoid the axis uniformly. This includes the
QH size and profiles of [X148](../X148/helical.md), also at
higher radial crossings, without prescribing the waveform or
imposing reflection. It does not exclude a *single* QH torus.

Without monotonicity a pair involving a non-QA level would have
to consist of two $(1,2m)$ levels using a common $(-3,1)$ Robin
solution and satisfying (5) below. A single non-QA level in this
regime can only have $(1,2m)$ or $(1,3m)$; the latter uses a
signal with cell indices $(-1,2)$.

## 1. Linear signals on the entire disk

Use the gauge $\Pi R(-t)U=y$, $\Pi Z=0$ as in spin §2; the outer
section can now be a small perturbation of the unit circle. Pass to
subsequences with the divided first variations converging in
$C^{12}$. Bending is $O(\delta^2)$; with $\sigma=0$ all seed
quantities are stationary at every $\kappa$ and pressure profile,
and the linearization preserves time modes in the rotating frame.
Consequently $S=|y|^2/2+O(\delta^2)$, the mean flux density is
radial up to $O(\delta^2)$, and so is the time mean of the covector
in polar components, with the same estimates in smooth Cartesian
tensor norms (say through eight derivatives). Indeed the unbent
linear parts of these means vanish by gauge.

Use the normalized Cartesian coordinates from pressure §4, centered
at $\min S$, with polar section angle $\alpha$ and time $t_B$.
To avoid a constant dilation one can use
$r=\sqrt{2(S-S_{\min})}$, in which case the actual outer radius
tends to one. In either version any constant dilation tending to
one can be absorbed by a constant rescaling of the chart at the
outset. In normalized coordinates the changes of Cartesian labels,
section angle correction and time shift are $O(\delta^2)$ in
$C^5$ after this dilation. The estimates hold to the boundary
by the same extension as in pressure §4. Denote the limiting
rotating-frame variation by $Y$, so
$U=R(t)(y+\delta Y+o(\delta))$, and the limiting oscillatory
signal by $f=\lim(F-S)/\delta$ in the actual angles.
It equals the uncorrected first variation. It is also the limit of
$(F-S)/(\delta h(1+2\kappa S))$.

Use indices $(j,n)$ in $(\alpha,t_B)$ and take $n>0$. In $j=0$
the polar vector variation is zero: the solenoidal radial component
vanishes and the tangential equation sets the other one to zero.
For $j\ne0$ write $H=r Y_r$ in the indicated mode and use primes
for log-radius derivatives. The unbent linear system
[X148 (9)–(10)](../X148/pressure.md) gives
$$
 Y_s=\frac{i H'}{jr},\quad
 f_{j,n}=\frac{n^2}{j^2}(H'+C H),\quad
 H''+\lambda H'-(j^2-C\lambda)H=0,\qquad
 C=j(j-2n)/n^2 .                                                     \tag{1}
$$
Here $Y_s$ is the unit tangential component. The regular nonzero
solution is a complex scalar times a real function starting in
$r^{|j|}$, by the Volterra argument of radial §1. Only the following
pairs can have $H\ne0$ and $f_{j,n}=0$ at a positive radius:
$$
           (1,1),\quad (-p,1),\quad p=1,2,3 .
$$
Indeed for $C<0$ use the completed-square form of estimate §1.
For $C\ge0$ other than these negative indices,
$C/j^2\le3/2$ so the original Robin form is strictly positive.
At the origin the coefficient of $r^{|j|}$ in a nontrivial signal
cannot vanish except at $(1,1)$, since $C\ge-1$.

## 2. A normalized stress identity

Use the test field and stress integral of
[X148 helical §2](../X148/helical.md). Write $R_c,z_c$ for physical
cylindrical coordinates here, $\mathcal U=((R_c+1)e_R-z_c e_z)/(2R_c)$,
$$
 D=\epsilon^{-1}\mathcal U(X)\cdot(X_\alpha\times V),\qquad
 I=\frac{1}{4\pi^2\epsilon^2}\int_{\text{enclosed solid}}
 \frac{B_R^2+R_c B_z^2-(R_c+1)B_\phi^2-z_c B_R B_z}{2R_c^2}\,dV .
$$
$X_\alpha$ is taken at constant $t_B$; a time derivative contribution
drops out of the cross product with $V$. The time measure is unchanged
at fixed label. The divergence-free test and stress tensors give
$$
   0=\sigma I+a(S)^2\left\langle\frac{F-S}{h(1+2\kappa S)}D\right\rangle
                                                                     \tag{2}
$$
with normalized angular average. In fact $p$ and
$a(S)^2/[2(1+2\kappa S)]$ are constants on this surface; subtract
both in the normal traction and use $\epsilon=\sigma\kappa$.
By the volume Jacobian and near-identity section coordinates,
with $\rho(r)=a_0(r^2/2)^2$,
$$
        I=-J(r)+o(r^2),\qquad J(r)=\int_0^r s\rho(s)\,ds ,
$$
uniformly down to zero.

At a non-QA level the scalar $(F-S)/(h(1+2\kappa S))$ has no
$(1,1)$ coefficient or its conjugate, exactly. In (2) we can
subtract $D_0=r\cos(\alpha+t_B)$ from $D$. Direct expansion gives
$$
      (D-D_0)/\delta\to D_1=
       \partial_\alpha[Y_r\sin(\alpha+t_B)+Y_s\cos(\alpha+t_B)].
$$
To see uniformity, consider the section **one-form** whose evaluation
on the rotation vector is $D$. At zero bending, its planar part
in the radial projection of the cross product is the differential
of the second component of $U$, up to terms with a factor $\kappa$
from axial components of $X_i/\epsilon$ paired with the transverse
part of $V$, or from $L-1$. Those terms have zero seed value.
In physical components $V=\sqrt\kappa E D_{\rm plane}+L e_\phi$
and $X_i/\epsilon=E U_i+\sqrt\kappa e_\phi Z_i$ at fixed action
time, with $D_{\rm plane}=TU-\epsilon Z e_1$. Also
$\mathcal U=e_R+O(\epsilon)$ in this frame. Thus the one-form
difference divided by $\delta$ converges in Cartesian $C^1$,
and its limit is the differential of $(R(t_B)Y)_2$.
A constant dilation of the leading circle would only add a
multiple of the removable first mode.

Consequently on any sequence of non-QA levels we have
$$
       J(r)/r^2=\rho(r)\langle f D_1\rangle/r^2+o(1).               \tag{3}
$$
The division is valid uniformly: the average in $\alpha$ of a
$C^1$ one-form on the rotation vector is its circulation divided by
$2\pi$, bounded by $r^2$ times its $C^1$ norm by the planar Stokes
formula. Apply this to the product with the converging scalar.
This also handles a nonzero mean or time harmonic on the axis.

## 3. Only two possible stress pairings

Suppose first the limiting radius is positive. By (3) the limiting
$f$ has at least one nonzero Fourier coefficient there, hence the
line $\mathcal L$ supporting the actual target is fixed along a
subsequence. It excludes $B_+=(1,1)$. In a nonzero frequency
$(j,n)\in\mathcal L$, $n>0$, the needed geometric coefficient in
$D_1$ comes from $(j,n)\pm B_+$, outside $\mathcal L$ so their
strength coefficients vanish there. The means of $Y$ are zero.
By §1 only $n=2$, $j=1-p$ can contribute (the possible translation
would give the QA line). For $p=1$ the derivative $\partial_\alpha$
kills the contribution. Thus
$$
    (j,n)=(-1,2)\quad\text{or}\quad (-2,2)
$$
and the mode $(-p,1)$ is nonzero with $H_p'+p(p+2)H_p=0$ there.
The first line gives primitive physical helicity $(1,3m)$, the
second $(1,2m)$ in the linking marking.

In fact no non-QA radius can tend to zero. The limit of the right
side of (3) at zero is determined by the product of the linear terms
of $f$ and $D_1$, since $D_1$ has zero section mean at each time
and is $O(r)$. There must be a common contributing $(j,n)$ with
$|j|=1$, $n>0$ since $J(r)/r^2\to\rho(0)/2>0$. This fixes
$\mathcal L$ by convergence of the actual divided signal in $C^1$
and vanishing of a nonconstant angular coefficient at the center.
The geometric term uses indices $j\pm1=0,\pm2$ in the shifted modes.
The zero angular mode and all time means of $Y$ vanish. At a shifted
mode with $|j'|=2$, the coefficient of $r^2$ in its signal must
vanish, since its actual divided signal is zero at the shrinking
radii, and the $C^2$ error in the Fourier coefficient is $o(r^2)$
in value by Taylor subtraction. This eliminates the vector mode
by (1), also for conjugate indices. The contradiction proves the claim.
If the axis case is extracted first, the common Fourier mode exists
by integrating the product of the actual limiting linear terms in
time. No bounded-helicity assumption was used.

## 4. The second radius

The coefficient $W=f_{1-p,2}$ on the selected line is nonzero at
**every** positive radius by (1) and §1. Uniformly on shrinking
radii the actual signal there, divided by $\delta r^{p-1}$, tends
to a nonzero value by Taylor subtraction as well. Therefore any
second QS torus must use the very same line, including if the
other torus was originally allowed to be QA. Its normalized radius
is bounded away from zero by §3. The two limiting radii cannot
coincide: the unwanted coefficient $f_{-p,1}$ has only simple
zeros at positive radii by
$$
     (H_p'+C H_p)'=(C-\lambda)(H_p'+C H_p)+(p^2-C^2)H_p ,
$$
and uniform $C^1$ convergence of the divided actual coefficients
excludes two merging zeros.

At either limiting radius the needed coefficient of $D_1$ is
$$
  [D_1]_{1-p,2}=\frac{1-p}{2r}(H_p+H_p'/p)
                         =\frac{p^2-1}{2r} H_p .                   \tag{4}
$$
This is the unique pairing on that line: the other shifted
frequencies have zero geometric coefficient as above. Hence
$$
        J(r)=\rho(r)\frac{p^2-1}{r}\Re(\overline W H_p).             \tag{5}
$$
Take $q=p-1$. Both $H_p$ and $W$ are fixed complex constants times
real radial solutions. $W$ has constant phase since its real solution
never vanishes. Its real sign can be chosen positive. Write it as
a positive factor times $G'+C_2 G$,
$C_2=q(q+4)/4$, with $G$ the positive regular solution at
$(-q,2)$. It is increasing by
$(\rho G')'=\rho(q^2-C_2\lambda)G>0$. The logarithmic derivative
$v=G'/G$ is at most $q$ by the upper barrier in its Riccati equation.
Since $C_2>q$,
$$
 \partial_{\log r}\log(\rho |W|)
   = C_2+\frac{q^2-C_2^2}{v+C_2}\le q .
$$
Also $\partial_{\log r}\log J=r^2\rho/J\ge2$. Thus for the two
radii separated by $L=\log(r_2/r_1)>0$, (5) requires the same sign
of the real $H_p$ and
$$
       |H_p(r_2)/H_p(r_1)|\ge e^{(3-q)L}.                           \tag{6}
$$
In fact the inequality is strict since $\lambda$ must be positive
somewhere inward to allow a Robin zero.

For $p=2$ this is impossible without any monotonicity assumption.
The energy $H_p'^2+p^2 H_p^2$ grows at rate at most $2p$ times
itself, by differentiating and using
$|2p^2-C\lambda|\le2p^2$. At the Robin zeros this gives the bound
$e^{p L}$ on the ratio, contradicting strict (6).

For $p=3$, assume $\lambda$ nondecreasing. At the first selected zero
$\lambda>303/500$. Otherwise $H_p'/H_p$ could never pass below
$-3/10$ from the regular value 3, since
$9-v^2-\lambda(v+15)>0$ at that barrier. In particular no zero
of $H_p$ itself could intervene before such passage.
Thus between the two radii $9/100<Q=15\lambda-9\le1$.
The energy $H_p'^2/Q+H_p^2$ is nonincreasing by (1) and $Q'\ge0$.
At two Robin zeros this bounds the ratio in (6) by
$\sqrt{(1+225/(9/100))/(1+225)}<4$.
But the same sign at the two endpoints forces $L\ge3\pi/2$.
Indeed the argument of $(H_p,H_p')$ has speed at most $1+\lambda/2
\le4/3$ in absolute value by the equation, and is strictly decreasing
at every crossing of the ray of the endpoint vectors. It must make
at least one full turn to hit that ray again. This contradicts (6)
for $q=2$. The theorem follows.
