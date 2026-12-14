# Pair rigidity near the rapidly rotating pressure cylinder

**CLAIM for review.** This is a neighborhood theorem. No expansion
in an amplitude, convergence to first order after rescaling, or
lower bound on a symmetry-breaking amplitude is assumed. It includes
arbitrary smooth radial profiles in a range containing the QA pressure
crossing of X148, even if the regular homogeneous solution has many
Robin zeros. It does not include all pressure equilibria.

Read [estimate.md](estimate.md) for the one-circle estimate,
[rotating.md](rotating.md) for the scalar reduction and
[radial.md](radial.md) for the signed incompatibility. The proof below
explains how two true traces yield the two scalar conditions.

## Statement

Use the periodic product chart of [spin.md](spin.md), with
$\sigma,\kappa>0$ both small, $m$ a positive integer,
$\epsilon=\sigma\kappa$, $m^2\epsilon^2=\kappa$ and $t=m\tau$. On
the closed unit disk take smooth data near
$$
 U=R(t)y,\qquad Z=0 .
$$
Here the actual field is $B\circ X=a(S)V/h$, $a>0$, and we use
**the pressure strength variable**
$$
 F=(h-1)/(2\kappa),\qquad S=\Pi F .
$$
Assume the pressure bulk equations of §1 and the section and time
mean gauges there. The pressure surfaces are the $S$ levels, with
the corresponding flux spacing. For example take $a'>0$ so these are
forced. Let $a$ be close to a fixed smooth positive $a_0$ on a
neighborhood of $[0,1/2]$, where
$$
 \rho(r)=a_0(r^2/2)^2,\qquad
 0\le \lambda(r)=r\partial_r\log\rho(r)\le1/2 \quad (0\le r\le1).
                                                                    \tag{1}
$$
Closeness in this statement can be taken in $C^{220}$, including
ordinary Cartesian derivatives through the core and fast-angle
derivatives in the scaled fields. The constants may depend on $a_0$.
The outer selected regular level is represented by $|y|=1$, with
$S=S_b$. Use normalized radius
$$
 \xi=\sqrt{(S-S_{\min})/(S_b-S_{\min})}.
$$

* For each fixed $c_0>0$, in a sufficiently small neighborhood, two
  angular QS levels, the outer and any other with $c_0\le\xi<1$,
  force vertical rotation symmetry on the enclosed solid. **Both
  helicities are free** and may vary with the fields. There is no
  lower bound on the separation of the tori.
* Without a lower bound on $\xi>0$ the same is true provided the inner
  helicity is not $(1,2m)$ up to sign. In particular it holds for
  two QA tori and also in version (C) at any helicity. The helicity
  $(1,2m)$ is already impossible for one outer level under (1).
* If additionally $\|U-R(t)y,Z\|_{C^{10}}=o(\sqrt\sigma)$ along a
  sequence (or $\le c\sqrt\sigma$ for sufficiently small $c$), every
  angular QS level has QA for sufficiently small parameters, at every
  positive normalized radius. Thus there is no exception for arbitrary
  helicities in this size regime. See §6.

The conclusion includes the field and every regular pressure level
enclosed by the outer torus. The chart can be restricted to that
solid even when the supplied equilibrium extends outside. For a
connected analytic filling the infinitesimal rotation commutes with
the field everywhere by analytic continuation; if pressure is
nonconstant in the filling it preserves the other supplied tori too.
Indeed $Kp$ is constant by force balance for a commuting Euclidean
rotation $K$, hence zero by any enclosed rotation orbit. Since $p$ is
analytic from the analytic force and constant on the supplied levels,
the tori with nonzero pressure gradient are dense and $K$ is tangent
on all by continuity. For globally constant pressure this last
inference about the other given tori is not made.

## 1. Exact equations, charts and angular target

Use $T=\partial_t$, $\Pi$ fast mean, $Q=1-\Pi$, $b,\mu,V,h,X$ as in
[spin.md](spin.md). The regular formulas of X148 become
$$
 \begin{split}
 D&=TU-\sigma\kappa Z e_1,\quad L=1+\kappa(\sigma U_1+TZ),\quad
 h=L^2+\kappa |D|^2,\\
 F&=\sigma U_1+TZ+\tfrac12|D|^2+
                         \tfrac\kappa2(\sigma U_1+TZ)^2,\\
 b_i&=(D\cdot U_{y_i}+L Z_{y_i})/h,\qquad
 \mu=\log\left(\det\begin{pmatrix} U_y&D\\
                         \kappa Z_y&L\end{pmatrix}/h\right).
 \end{split}
$$
Set $P=T^{-1}QF$ (centered primitive) and
$c(S)=(\log a^2)'(S)/(1+2\kappa S)$. The bulk equations are
$$
        Q\mu=0,\qquad Q(b+c(S)P\,d_y S)=0.                            \tag{2}
$$
As in [X148 §1](../X148/pressure.md), the covector is
$a(d\tau+m\epsilon^2 b)$, flux form $\epsilon^2 a e^\mu dy_1\wedge dy_2$,
and $p'(S)=-aa'/(1+2\kappa S)$. These give exactly the MHD equations.
The mean relation for closed lines is $dp=-a\,da/(1+2\kappa S)$.
The chart is an assumption about the field and its geometry, not an
ansatz for the radial eigenfunction.

Write
$$
 U=d+R(t)(y+Y),\quad \Pi Y=y\mathcal H q,\quad \Pi Z=0,\qquad
 [y\cdot Y]_{1,1}|_{r=1}=0.                                           \tag{3}
$$
Here $d$ is a small constant planar vector in the cylindrical frame,
$\mathcal H$ denotes disk harmonic extension of a real $q(s)$, and
$[\,]_{j,n}$ is the Fourier coefficient in $e^{i(js+nt)}$.
The two real numbers in $d$ absorb the translation coefficient
exactly. The other gauges are available for a chart already close
on a slightly larger disk with the selected torus near its unit
circle. Set the mean of $Z$ to zero as in spin §2, relabel by
$\Pi R(-t)U$, write the new section as a radial graph $1+q(s)$,
and parametrize its enclosed disk by $y\mapsto y(1+\mathcal H q)$.
All operations are near the identity, including in the stated norm
given a few extra initial derivatives. The assumed smallness of
$U,Z$ in gauge implies that of $d,Y,q$.

Let $s$ be the polar section angle and $k=r e^\mu$. On the outer
circle define two angle corrections by
$$
 \alpha'=\frac{\mathcal D^{-1}}{\overline{\mathcal D^{-1}}},\quad
 \zeta'=\kappa(\Pi b_s-\overline{\Pi b_s}\,\alpha'),\qquad
 \overline{\alpha-s}=\bar\zeta=0.
$$
Bars are ordinary means in $s$. On a solution $\mathcal D=S_r/k$.
Use the **tangential** expression
[X148 collar (5)](../X148/pressure-collar.md) even off solutions.
That calculation uses $m^2\epsilon^2=\kappa$, so $u$ there denoting
this quantity is $\kappa$ here. For the frame derivative $1/m$ use
$\sigma\sqrt\kappa$, not $\kappa^{3/2}$. For instance the planar
part of $TV/\sqrt\kappa$ is $TD-\sigma L e_1$, its axial part is
$\sqrt\kappa[T(\sigma U_1+TZ)+\sigma D_1]$. The time and space
derivatives in those formulas are the actual frame derivatives and
all scalar formulas are regular at zero parameters. The denominator
and $\mathcal D$ tend to one.

In the preferred marking $\varphi_B=\tau+\zeta/m$ and
$\vartheta_B=\alpha+m\varphi_B$. This follows from the normalized flux
density $k/S_r$ and the tangential covector as in X148 §2. The
marking follows by the same small-displacement linking comparison.
Set $t_B=m\varphi_B$. On each pressure level $F$ is an invertible
function of strength. Angular QS means its nonconstant target
$A(\alpha,t_B)$ has Fourier support on a line $\mathcal L$ through
zero in the integer $(j,n)$ lattice, with
$$
       (j,n)\parallel(M,(mM-N)/m).
$$
Indeed all signals have cell periodicity and the Boozer change
commutes with a cell shift. Conversely such support gives angular QS.
The target tends to the constant $1/2$ including derivatives through
order 150 on the outer circle, since (3), the scaled formulas and
the near-identity angle map have this property. No norm on a
single-variable waveform with a varying rescaled argument is needed.
Use the residual
$$
       \mathcal F=\left(Q\mu,\ Q(b+cP\,d_yS),\quad
                 F|_{r=1}-A(\alpha,t+\zeta)\right).                  \tag{4}
$$
The target is held fixed in variations at each field. Each row has
ordinary Taylor estimates from $C^{k+3}$ data into $C^k$ for the
orders used below. Indeed it is a smooth combination of products,
primitives, averages and derivatives through order two of the
unknowns, with denominators uniformly separated from zero and
composition with $A$. Derivatives of $A,a$ through $k+5$ suffice
for two variations and the estimates used below.

## 2. Relative angular modes and the only possible breaking direction

Argue by contradiction along a sequence tending to the seed. All
estimates are uniform along the sequence. Use $\mathcal L$ of the
outer target, saturated to include every lattice point on the line.
A coset is a translate of $\mathcal L$ in $\mathbb Z^2$. The quotient
is infinite cyclic. Denote
$$
             B_+=(1,1),\qquad D_-=(-1,1).
$$
The first line through $B_+$ is QA, the second through $D_-$ is
$(1,2m)$ up to sign. In this proof a letter in brackets denotes
its coset. Fourier modes of vectors are always in the polar frame.
Projection to any coset is a character-weighted average under
simultaneous section and time shifts annihilating $\mathcal L$.
In particular it is uniformly bounded in every fixed Cartesian
$C^k$ norm, independently of the line and of the coset. Write
$\mathcal P$ for the projection to $\mathcal L$ itself.

At $\sigma=0$ the residual (4) is equivariant for these shifts.
In polar components all $R(t)$ rotations cancel, and section
derivatives transform tensorially. Constants of integration of the
two angular corrections were fixed by centered primitives, so their
periodic parts transform by shifts too. The fixed $A$ is invariant.
Consequently the differential at $\mathcal P X_*$ preserves each coset,
where here $X_*=(Y,Z,q)$ denotes the unknown triple; higher
differentials add input cosets. At nonzero $\sigma$ the same is true
for the QA line. For other lines, the first $\sigma$ derivative at
zero evaluated on $\mathcal P X_*$ is supported in
$[0],[B_+],[-B_+]$. To see this, in polar components the physical
planar frame is rotated by $s+t$. Explicit bending enters by the
fixed vector $e_1$ in that frame, hence $e^{\pm i(s+t)}$, or by the
constant $d_1$ in $U_1$. The constant vector $d$ drops out of $TU$
and $U_y$. These observations also apply to the collar quotient
through $TV/\sqrt\kappa$ and $Tw$ in X148's notation. Equivalently,
each extra angular shift $s+t$ rotates the single bending vector
in the formulas. No bound on the number of Fourier modes is used.

Put $E_*=(1-\mathcal P)X_*$ and
$\delta=|[y\cdot E_Y]_{-1,1}|_{r=1}$, using the vector component
of the deviation. Use as reference operator $L$ the differential
of (4) at $\mathcal P X_*$ with bending retained if QA and otherwise
set to zero. Write $b=0$ if QA, $b=\sigma$ otherwise. Taylor's
formula after projection off $\mathcal L$ and
[estimate (1)](estimate.md) give
$$
 \|E_*\|_{C^{48}}\le C(\delta+b+\|E_*\|_{C^{109}}^2)
                   \le C'(\delta+b).                               \tag{5}
$$
The translation anchor is zero by (3). For the last inequality use
ordinary interpolation between 48 and 220 on a fixed smooth disk:
$2(220-109)/(220-48)>1$. The last term can thus be absorbed by
smallness. This is where an arbitrarily small, even flat, asymmetry
is controlled. If QA and $\delta=0$, (5) gives true equivariance,
hence the asserted rotation and preservation of the $S$ levels as
in spin §2. It remains to exclude the other cases with two leaves.

For a non-QA outer line, we first claim $\sigma=o(\delta)$, in
particular $\delta>0$ eventually. To prove this divide the projected
equations by $\delta+\sigma$. By (5) the divided deviations are
precompact in $C^{46}$. The oscillatory boundary target has small
derivatives, so its differential vanishes in the limit. At the
seed the derivative of (4) preserves each mode separately. Explicit
bending introduces just $e=r\cos(s+t)$ in the strength and
$\Lambda T^{-1}e$ in the covector equation, where
$\Lambda=\lambda y/r^2$; the volume row has no bending source.
The time mean of the boundary row sets the limiting mean gauge
to zero. For the mode $(1,1)$, outside $\mathcal L$, the limiting
strength coefficient $W_b$ satisfies
$$
        (r\partial_r+1+\lambda) W_b
                    =r\lim\frac{\sigma}{\delta+\sigma}.
$$
This follows directly from [X148 (9)–(10)](../X148/pressure.md)
or §6 below. With the regular condition at zero the right side must
vanish, since $W_b(1)=0$ and the integrating factor is $r\rho$.
Taking all subsequences proves the claim. This also excludes even
a single outer level with $D_-\in\mathcal L$, since then
$\delta=0$ identically.

In the remaining cases $D_-\notin\mathcal L$ and $\delta>0$.
On a subsequence $E_*/\delta$ tends to a smooth enough limit in
$C^{46}$, an element of the homogeneous seed kernel of
[estimate (2)](estimate.md) at $\kappa=0$, in the original
variables (there $z=Q\dot Y$, $v=Q(\dot Z+Jy\cdot\dot Y)$).
Indeed leading terms preserve the cosets, and after projection the
differential converges to the seed one in every required fixed lower
norm. No limit of $\mathcal L$ is needed. Its translation is zero
and its $D_-$ anchor has modulus one. By the spectrum in estimate §1
it consists of a nonzero $D_-$ mode and its conjugate only, with
zero means. In particular its radial component times $r$ has
a nonzero regular shape $H$, up to one complex scalar, solving
$$
 H''-H=-\lambda(H'+3H),\qquad (H'+3H)(1)=0                           \tag{6}
$$
using log-radius derivatives and radius-one evaluation. The tangential
component and $v$ are fixed by the two equations. If there is no such
radial mode the argument has already ended.

## 3. Twice that angular mode remains controlled

Let $E_2$ denote the sum of the projections of $X_*$ onto
$[2D_-],[-2D_-]$. They are distinct, neither the zero coset nor
either first coset. Thus both $D_-$ anchors vanish, and the translation
anchors vanish by (3) even when their cosets coincide with one of
these. Taylor-expand as for (5), now using $K=10$. For the unbent
reference operator the possible terms beyond the homogeneous
linear one are
$$
 O(\delta^2)+O(\sigma\delta+\sigma^2)
       +\sigma\operatorname{proj}_{\pm[2D_-]}
                          \partial_\sigma\mathcal F_0(\mathcal P X_*).
                                                                    \tag{7}
$$
Here $\mathcal F_0$ denotes evaluation at zero bending in the
derivative; all estimates on this line are in $C^{30}$ and the
first term is the quadratic Taylor remainder controlled by (5).
For QA use the bent reference, with only $O(\delta^2)$.
The last term of (7) vanishes unless
$[B_+]=\pm[2D_-]$. In the exceptional case (1) of estimate.md gives
$\|E_2\|_{C^{10}}=O(\delta^2+\sigma)$. Divide by $\delta^2+\sigma$
and use compactness. The only quadratic source in the limit is from
the pure mode $D_-$ twice and its conjugate, since the seed bulk
and constant-target equations respect independent shifts. Thus the
quadratic source has zero $(1,1)$ coefficient. The same forced
translation test as in §2 gives $\sigma=o(\delta^2)$ on this
subsequence. In particular, in all cases
$$
      \|E_2\|_{C^{10}}=O(\delta^2),
$$
and explicit bending outside the QA reference contributes $o(\delta^2)$
in these cosets. The conclusion follows also for sequences alternating
the cases, by passage to subsequences.

Divide by $\delta^2$ and take a limit in $C^8$. For the actual index
$2D_-=(-2,2)$ we obtain the quadratic equations at
$\kappa=\sigma=0$ with profile $a_0$, from the pure $D_-$ mode twice
and the limiting $2D_-$ correction. This statement applies both to
the bulk and to the strength of the outer selected level. In this
mode the prescribed target supplies zero: its constant part has no
derivatives, its oscillatory part tends to zero with derivatives,
and the profile evaluated at the projected background has only
$\mathcal L$ modes (or the bending terms already accounted for).
Thus the doubled strength coefficient is zero there. The same
conclusion follows from §4 applied to the outer level.

## 4. Testing the inner level in its actual angles

Here is one fixed-disk way of comparing the two chosen levels, also
when they merge. For arbitrary nearby data let $y_c$ minimize $S$
and replace $S_b$ by its boundary mean. Taylor's integral formula
gives a near-identity positive matrix $M(y)$ with
$$
 \frac{S-S(y_c)}{S_b-S(y_c)}=(y-y_c)^t M(y)(y-y_c).
$$
Use $y'=M(y)^{1/2}(y-y_c)$. This is a near-identity diffeomorphism,
onto the unit disk on actual solutions with constant $S$ at the
boundary. Normalize the angle on each $|y'|=\xi$ by the positive
density $e^{\Pi\mu}$ times the label Jacobian from $y'$ to $y$,
divided by its angular average. On solutions this is exactly the
flux spacing because $S$ is radial in $y'$ and $a$ is constant on
each level. Use the same centered primitive for the toroidal correction
$\zeta$ as in §1 with the pulled-back mean covector on the angular
vector of $y'$. Thus we obtain a strength function
$\mathscr F(\xi,\alpha,t_B)$ on the full normalized disk in its
true angles. The angular primitives are smooth in Cartesian
coordinates, being convolutions on rotations with an integrable
kernel. In particular $\alpha-s'$ is a smooth scalar with $s'=\arg y'$.
Rotation by this correction is a smooth Cartesian angle change.
The construction agrees on each actual torus with any marked
Boozer angles up to origins, as the normalized flux form fixes the
first angle and the tangential covector fixes the second.

For the Taylor comparisons one may extend the input a small distance
outside the disk by a fixed linear extension commuting with section
and time shifts. For example use radial reflections with finitely many
dilations and Vandermonde coefficients matching the first 150 radial
derivatives at the rim, extending deviations from the seed. The
extension is bounded separately at every used order up to 150.
All formulas defining $\mathscr F$ are then available on a common
closed disk even for off-solution data. They use only finitely many
derivatives, composition and inversion near the identity. In particular
the first two differentials and Taylor remainders needed into $C^1$
are continuous with $C^{10}$ inputs. To count, $S$ uses one derivative,
$M$ uses two more, the density and pulled-back covector use one more
Jacobian, and two differentiations of inverses and compositions
consume at most two further spatial derivatives. Center choice uses
the invertible Hessian of $S$ at its minimum. These estimates can
equally be obtained by differentiating the identity for each inverse.

This map has the shift properties of §2 (as a map without prescribed
target), with the same single first bending frequency and its conjugate
or zero on a projected input. Therefore
$[\mathscr F]_{-1,1}/\delta$ has a $C^1$ limit in radius, the
linear signal from (6). Indeed at the seed coordinate changes do
not affect nonzero time frequencies, and the other terms are
$o(\delta)$ by (5) and §2. Likewise $[\mathscr F]_{-2,2}/\delta^2$
has the $C^1$ limit given by the first correction in that coset and
the square of the $D_-$ variation, by §3. To compute the two limits
keep just the positive time harmonics from §§2–3 as a formal first
and second variation. The changes of $S,\Pi\mu,\Pi b$ in these
pure terms vanish, since all have positive fast time frequency.
Hence the limiting signals are exactly the **label-coordinate**
coefficients computed from these two variations in the unbent
zero-parameter problem. This argument avoids dividing by any
possibly tiny waveform coefficient.

Suppose the inner torus does not have helicity $(1,2m)$. Then both
of these coefficients vanish there and at the outer level. Extract
a limit $\xi_*$ of its normalized radius. At $\xi_*=0$ the first
signal divided by radius has a nonzero limit by the regular
$H\sim c\xi$ in (6), since the signal is $H'+3H$.
The uniform claim follows by the $C^1$ convergence and vanishing
at the center of the whole angular coefficient. At $\xi_*=1$
the first signal would have to vanish with its derivative at
radius one by the same $C^1$ convergence and the difference quotient
of two zeros. This contradicts $(H'+3H)'=-8H$ at a zero.
For $0<\xi_*<1$, the two zero-limit signals give precisely (2)
of [radial.md](radial.md) at $\xi_*$ and one, by
[rotating.md](rotating.md). This is impossible by the radial lemma.

## 5. The remaining inner helicity at positive radius

If $\xi\ge c_0>0$, restrict the chart to the inner disk and normalize it.
Along a subsequence its limiting radius $R$ is positive. The unscaled
inner section is a small perturbation of a circle of radius $R$
by regularity of $S$. Replace $\epsilon$ by $R\epsilon$,
$\kappa$ by $R^2\kappa$, $\sigma$ by $\sigma/R$, $U$ by $U/R$
and $Z$ by $Z/R^2$, and rescale and regauge the labels on that disk.
Then $F,S$ become $F/R^2,S/R^2$, the profile becomes $a(R^2\,\cdot)$
and the limiting $\lambda$ is $\lambda(R r)$. All these data still
tend to their seeds; for regularity, the one-circle exclusion uses
only (5) with $K=10$ instead of 48, for which $C^{100}$ closeness of
inputs suffices. The small loss of derivatives in the mean and radial
gauge thus costs nothing here. Equivalently apply §2 to the inner
disk with the smaller norm orders. This excludes the exceptional
inner helicity by the one-circle test. As the outer helicity cannot
be $(1,2m)$, no equal-helicity pair is left at any positive radii.

## 6. Size regime with a direct bending lower bound

Suppose now $\eta=\|U-R(t)y,Z\|_{C^{10}}=o(\sqrt\sigma)$, retaining
the other smallness assumptions. The following estimates do not
require an outer QS condition except to normalize the disk. For
independent small $\kappa,\sigma$ it is convenient to retain the
linearization at **unbent nonzero $\kappa$** when a term
$O(\kappa\eta)$ might exceed $\sigma$. At $\sigma=0$ the cylinder
is exactly invariant under translations of $U$. We explain why the
$(1,1)$ linear signal in the whole disk is zero on a regular
unforced solution, and approximately zero to the size of its bulk
sources, uniformly for small $\kappa$.

Let $X^0$ be the seed. Keep the actual radial profile $a$, and expand
the bulk equations at $X^0,\sigma=0$ through linear order in the
deviation and in $\sigma$; the omitted terms are
$O(\eta^2+\sigma\eta+\sigma^2)$ in $C^4$. The pure bending term differs
from the one at $\kappa=0$ by $O(\kappa\sigma)$. At $\kappa=0$,
$e_{1,1}=r/2$, and with an additive divergence source $f$ and a
covector source $p$ in (2) of estimate.md the strength coefficient
$W_b=i v+H+\sigma r/2$, $H=r z_r$, satisfies
$$
   (\partial_{\log r}+1+\lambda_a)W_b
        =\sigma r+i r p_r+r p_s+r^2 f,\qquad
   \lambda_a=r\partial_r\log a(r^2/2)^2.                             \tag{8}
$$
Here the pressure term in the linearized covector uses the full
$W_b$, including bending. For example $z_s=i(H'-r^2 f)/r$ and
$i v=H'-2H-r^2 f+r p_s$ by the tangential equation. Substitution
in the radial equation gives (8). Consequently $W_b/r$ has a
positive lower bound proportional to $\sigma$ when the sources are
$o(\sigma)$, by the integrating factor $r a^2$.

To justify that bound with independent $\kappa$, apply the
one-mode version of [estimate.md](estimate.md) at the unbent
seed to the $(1,1)$ variation, using **only the bulk sources and
the translation anchor**, with no trace equation. Here is the
minor change to its proof. In this fixed mode the $\kappa=0$
divergence lift still works, and the radial equation for $H$
uses its endpoint value as Dirichlet data. Its form with zero
endpoint is Fredholm and has no kernel, since the regular homogeneous
solution $r$ does not vanish at one. Boundary traces of $v$ follow
from the gradient equation and Poincaré for angular index one.
The tangential equation and $H(1)$ give the other traces. This
proves the fixed-mode estimate without $k$; there is no unknown
mean in this mode. All finite-mode perturbations and derivative
recovery in estimate.md apply unchanged. More explicitly, at the
unbent seed coefficients preserve $(1,1)$, and (4) there is an
algebraic change preserving that mode. In the divergence and covector
rows the only spatial derivatives are still $\operatorname{div}z$,
$\nabla v$. All other coefficient errors tend to zero in the bulk
and boundary norms (the trace of the tangential source suffices).
For ordinary derivatives through $C^1$ use the same annulus and
cutoff recovery through three spatial orders with this one fixed
time and rotation index. The sources through $C^4$ suffice.
Constant shifts of $U$ give the exact unbent translations for all
$\kappa$ and leave the strength unchanged, so the anchor can be
set to zero. This bounds the remaining $(1,1)$ variation in $C^1$
by $O(\sigma+\eta^2)$. Replacing its unbent differential by that
at $\kappa=0$ in the equations therefore costs
$O(\kappa(\sigma+\eta^2))$ in $C^0$ (the linearization at this
seed has $P=0$, so no second derivatives of variations).
In the strength the same error is in $C^1$ since the only
variation derivative there is $T$ on a fixed mode.

Finally, converting the signal to true angles and normalized radius
has the same linear terms at the unbent seed since the seed strength
is stationary. The $C^1$ error on the coefficient is
$O(\eta^2+\sigma\eta+\sigma^2)$ as in §4. A $C^1$ error of angular
index one vanishes at the center and hence costs at most this amount
after division by radius. Formula (8) gives
$\Re[\mathscr F]_{1,1}/\xi\ge c_1\sigma>0$ uniformly, also for
$\eta\le c\sqrt\sigma$ with $c>0$ sufficiently small. Thus a
collinear Fourier support on any positive radius must be QA.
