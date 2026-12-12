# The triple product in a vacuum filling and the full weak test

X140, R21. CLAIM pending review. This extends [weak.md](weak.md) to
arbitrary zeros of the pairing. It also locates when a weak example
would yield individual Boozer tori. Use $F,G,H,W,\mathcal T$ of that
file, (1) of [continuation.md](continuation.md) and potential period
$2\pi$ on the closed magnetic axis. None of the results below asserts
the existence of a nonsymmetric example.

## 1. A field obstruction on any smooth filling

**Theorem.** In the smooth vacuum filling of the brief, without any
hypothesis on the core Hessian, if $\mathcal T$ vanishes on any open
set, the magnetic return has finite order. In particular if there is
a single irrational leaf, no open set carries even a weak symmetry
nonzero there and the triple product is nonzero on a dense open set.

By analyticity $\mathcal T=0$ throughout. Suppose $P$ does not have
finite order. Then the irrational radii are dense by continuation.md §4.

First suppose $W\not\equiv0$. The argument in [individual.md §1](individual.md)
from $\mathcal T=0$ gives (2), choosing the time origin at any point
where $W\ne0$. It needs no selected leaf. Now continuation.md §3
through (4) uses only (2), a nontrivial denominator, density of
irrational radii and the given smooth regular tori. In particular the
Hopf argument there kills the radial component on **each** nonbad
annulus, without an initial zero on a selected torus. The primitive is
nonconstant since $W\not\equiv0$ implies $G\not\equiv0$. Thus there
is a normalized pair with a strict primitive extremum. This is
excluded by the optional theorem starting in
[degenerate.md](degenerate.md). For a definite filling this step
uses only (N) and [moment.md](moment.md).

If $W\equiv0$, then $d_D f(\cdot,t)\wedge d_D f_t(\cdot,t)=0$
everywhere by (1) and $G=f f_t$. At each disk point the line of the
nonzero covectors $d_D f(\cdot,t)$ is constant in $t$, since its
derivative in projective space vanishes on a nonzero time interval and
analyticity in $t$ extends collinearity to all times. Such an interval
exists by the straight-line test after (1).

For clarity we give the angular variance argument suggested by S5
for this case. For fixed $t$ write $g=f(\cdot,t)$ and
$\delta=2\pi\iota$. The common line and the seam imply
$d g\wedge d(g\circ P^j)=0$. At an irrational radius this gives
$$
 g_s g_\theta^j-g_\theta (g_s^j+j\delta' g_\theta^j)=0,
$$
where the superscript denotes evaluation at the shifted angle, with
no derivative of the shift. At a point with $g_\theta\ne0$, recurrent
$j\to\infty$ imply $\delta'=0$ by division by $j$. Density of the
orbit then gives $g_s=C(s)g_\theta$ around the whole circle. Thus
the radial derivative of the angular variance of $g$ is zero there,
and also on a circle with constant $g$ by differentiating the variance.
It vanishes throughout by continuity. The variance tends to zero
at the centre, so is zero at every radius. Since this holds for all
$t$, a nonzero $d_D f(o,t_*)$ is impossible by testing on opposite
rays meeting the same small circles. This contradicts (1).

Finally a weak field $U$ satisfying $[B,U]=0$, $U(F)=0$ annihilates
$F,G,H$, so a nonzero one on an open set implies the triple product
hypothesis. No divergence or flux label for $U$ is needed in this
last deduction.

## 2. The intrinsic criterion with arbitrary zeros of $B\cdot U$

Now only assume a nonvanishing vacuum field near a closed embedded
field line $\Gamma$. In particular, no supplied filling is needed.
Call the axis waveform **isolated up to translation** if on the section
near $o$ no other point $a$ has $f(a,t)=f(o,t+\delta)$ for all $t$
for some constant $\delta$. We use this test only when $P$ has finite
order, so a common time period exists.

**Theorem.** The following two conditions are equivalent.

* There is a $C^1$ field $U$ with
  $[U,B]=0$, $U(F)=0$, $\operatorname{div}U=0$ and
  $(B\times U)^\flat=d\Psi$, where $\Psi$ has a strict transverse
  extremum along $\Gamma$. No restriction is imposed on $B\cdot U$.
* The return germ $P$ has finite order, $\mathcal T=0$ on a tube,
  and the axis waveform is isolated up to translation.

If these hold, one can choose $U$ and its primitive analytic with
regular surrounding tori off $\Gamma$. The return has order at most
three and there are only the following two possibilities.

* **Constant axis strength.** The representation (54) holds with
  the map condition relaxed. Either $z$ has rank two at $o$, or after
  a constant phase rotation $z=x+iV_1(x,y)$ with $dV_1(o)=0$ and
  $V_1(0,y)$ of finite order $d\ge2$. In particular
  $I=|z|^2$ has the form $\xi^2+\eta^{2d}$ in analytic coordinates
  (take $d=1$ in rank two). Folds of the map are allowed, including
  degree zero in the even case. The return has order at most two in
  rank one.
* **Varying axis strength.** The return is identity. There is an
  analytic submersion $\sigma$ on the disk with $\sigma(o)=0$,
  an analytic $I$ of the same form $\xi^2+\eta^{2d}$, $d\ge1$,
  and a real analytic periodic function $\Phi$ such that
  $$
                     f(a,t)=\Phi(I(a),t+\sigma(a)).                \tag{69}
  $$
  Here $\Phi(0,\cdot)$ is nonconstant, $\Phi_I(0,\cdot)$ is
  nontrivial and $\langle\Phi_t\Phi_I\rangle=0$ in the period
  average. The analytic witness below has pairing of both signs
  on every nearby torus.

In particular these alternatives include cases in which the weak
solution gives no single nearby Boozer torus, as made precise in §5.
The proof uses the optional strict-extremum theorem only for excluding
a nonperiodic return in the first direction. With finite order assumed,
the equivalence itself is elementary. The bound three on the order
uses the level-five input of flat.md.

### Finite order for a weak solution

Given $U$, put $c=B\cdot U$. Then $B(c)=U(F)=0$ by
$\mathcal L_B B^\flat=dF$ and commutation. In the lifted coordinates
$U=c\partial_t+V_0$ with $c,V_0$ independent of $t$, since $U$
commutes with $B/F$. We have
$$
         V_0 f=-c f_t,\qquad \iota_{V_0}\omega=d\Psi
$$
on the disk, with $V_0$ equivariant under return. The strict extremum
gives a small open invariant neighbourhood of compact closure by
taking a sufficiently small central component of
$|\Psi-\Psi(\Gamma)|<\epsilon$, as in weak.md §3. If $U(c)$ is nonzero
arbitrarily near the axis, the two independent first integrals
$c,\Psi$ give finite return by the injective-patch area argument
there. This argument did not require $c$ nonzero.

Otherwise shrink so $U(c)=0$. Take shrinking regular surrounding
section circles of $\Psi$ as in weak.md §3, using Sard's theorem and
the outer boundaries of central components. They are $P$-invariant,
since the return preserves the central component and its outer
boundary, working with levels sufficiently close to the central value.
Here the outer boundary means the boundary facing the exterior of
the disk. The circles and the disks they bound shrink inside the
domains of both $P$ and $P^{-1}$. On each circle $c$ is constant
because $V_0$ is tangent and nonzero. If $c=0$ along a subsequence,
then all $f(\cdot,t)$ are constant on each of those circles. Opposite
rays contradict the straight-line test. If $f_t=0$ for all times on
a subsequence then $G=0$ analytically by rays. The field
$Z=B\times\nabla F$ then has a trajectory transverse to the axis at
some point by (1), and $Z\Psi=F U(F)-cG=0$, contradicting strictness.

Thus there is a regular circle with $c\ne0$ and a nonconstant time
profile. On a collar the field $U/c$ is a normalized divergence-free
symmetry. On the circle its disk component $V=V_0/c$ is nonzero,
so use its time as an angle after constant rescaling. Since $P$
commutes with it, $P$ is a rotation on the circle. The equation
$f_t+Vf=0$ and the seam give a nonconstant transverse profile with
rational combined shift as in (3). The enclosed solid is compact
and invariant and this single circle suffices for the one-line Hopf
argument. In particular $W\ne0$ somewhere there. On the open set
where $W\ne0$ in the collar, $U/c=X/W$ so (2),(5) hold by analytic
continuation from this normalized symmetry. The no-pole proof and
extremum in [solid.md §§2–4](solid.md) exclude this case. The circle
need only be $C^2$ for the Hopf argument and tangency. This proves
finite order. The triple product vanishes by the existence of a regular
open set with $U\ne0$.

## 3. Common analytic integrals

For either direction we now have finite return. Use $q$ least with
$P^q=1$ and a small invariant section disk, available by averaging
a metric over the finite group and taking a small metric ball.
Let $R=\langle f_t^2\rangle$ and use $\alpha$ of periodic.md where
$R>0$.

If starting from the **field criterion**, $W$ is not identically
zero. Otherwise the common-line argument of §1 gives, near $o$,
$f(a,t)$ depending only on $x=f(a,t_*)$ for a time with $d_D f$
nonzero at $o$. This contradicts isolation on the curve $x=x(o)$.
Hence $\mathcal T=0$ gives the quotient $V$ and (2) by individual.md §1.
In particular $Vf=-f_t$ on a dense open set.

The same reasoning about first integrals below works if starting
from the **weak solution**, with $V_0 f=-c f_t$. In this case use
the regular surrounding circles of $\Psi$ from §2, where $V_0$ is
nonzero, without dividing by $c$.

Here is one elementary observation used in both cases. Suppose analytic
functions on a disk are constant on each circle of a sequence of
regular surrounding circles shrinking to the centre. Then each has
zero derivative at the centre by opposite rays. Any nonconstant member
after subtraction of its central value has a strict sign in a small
punctured disk, by the leading Taylor term on a ray and the following
zero-set test. A sequence of zeros off the centre tending to it would
give an analytic arc tending to it by Weierstrass preparation as in
flat.md §1. That arc meets every small circle in the sequence and
hence the function would vanish identically by uniqueness. Further,
a real analytic strict extremum in a plane has isolated critical point
by the same arc argument on the sum of squared partial derivatives.
The small regular levels are single circles by compactness and the
absence of other critical points. Indeed there is an outer boundary
surrounding the centre and any extra component would give a further
extremum in a disk or annulus by the common boundary value. Two such
functions have collinear differentials by analyticity from the sequence.
Thus they are constant on each other's small regular levels.

### Constant axis strength

Let $F_0$ be the axis value and set
$I_*=\langle(f-F_0)^2\rangle$. For the field criterion $I_*$
has a strict minimum by isolation. For the weak solution it is
constant on the regular circles, since differentiation by $V_0$
gives zero after averaging. It is nonconstant by (1), so has a strict
minimum as just proved. This proves waveform isolation in this case.
For the field criterion $V I_*=0$ by (2).
In either case $I_*$ has a positive Hessian direction by (1), so its
levels are regular surrounding circles as above.

The mean of $f$ and the squared absolute values $|z_k|^2$ of all
Fourier modes are constant on the small $I_*$ circles. For the field
criterion take exterior products of their differentials with $dI_*$
on the dense set where $V\ne0$. This set is dense since $G$ is nonzero
somewhere by $W\not\equiv0$. For the weak solution use the regular
circles of $\Psi$ and the analytic observation above, since
$V_0z_k=-i(k/q)c z_k$. Consequently $d_D\langle f\rangle(o)=0$
and some $z=z_j$, $j>0$, has nonzero derivative there.
Its zero is isolated by the same observation for $|z|^2$.
Use the coordinate splitting and the complex-divisor argument in
individual.md §4 to obtain the waveform. In the weak direction
$z_k^j/z^k$ is constant on the same regular circles directly by
$V_0 z_k=-i(k/q)c z_k$, and its differential wedges to zero with
$d|z|^2$ everywhere off $o$ by analyticity after clearing denominators.
The rest of that argument is unchanged, including $(j,q)=1$ by the
finite-order covector test, even if the local degree is zero. The
order bounds follow from flat.md §2. If $q=2$ in rank one then $d$
is odd, since the involution can be made $-1$ in analytic coordinates
and $z$ is odd.

The analytic weak witness with primitive $I=|z|^2$ is obtained as in
weak.md §1, $\iota_{V_0}\omega=dI$, $U=c\partial_t+V_0$,
$c=2J_z/\nu$ with $\nu=j/q$. These identities are valid by direct
differentiation even at folds, without dividing by $J_z$.

## 4. Varying axis strength

Here $R(o)>0$. The form $\alpha$ is analytic and closed in a small
disk. For the field criterion this is the argument of periodic.md §2
using only $Vf=-f_t$. In the weak direction
$$
 \alpha(V_0)=-c,\qquad \mathcal L_{V_0}\alpha=-dc .
$$
For the second identity use $V_0R=0$ and
$\mathcal L_{V_0}\langle f_t\,d_D f\rangle=-R\,dc$ by differentiation
and integration by parts. Thus $\iota_{V_0}d\alpha=0$ on an open set
with $V_0\ne0$, giving closedness by analyticity.

Take $d\sigma=\alpha$, $\sigma(o)=0$. It is analytic and $P$-invariant
by the seam. Put
$$
                g(a,t)=f(a,t-\sigma(a)).
$$
Then $Vg=0$ in the field direction and $V_0g=0$ in the weak direction.
Also $\langle g_t\,d_Dg\rangle=0$. For the field criterion
$\langle(g-f(o,\cdot))^2\rangle$ has a strict minimum by isolation
and is preserved by $V$. Its regular surrounding circles give constant
values for all $g(\cdot,t)$ by the same differential wedge argument
as in §3. For the weak solution we already have such a sequence of
circles. Thus $d_D g(o,t)=0$ for all $t$. It follows that
$$
               d_D f(o,t)=f_t(o,t)\,d\sigma(o).
$$
In particular $d\sigma(o)\ne0$ by (1). Since $P$ preserves this
covector at $o$ and has finite order, $P=1$ near $o$.

Some $g(\cdot,t_*)$ has a nonzero Hessian at $o$. Otherwise write
$\vartheta=\chi+\sigma$ on the lifted tube, with $\sigma$ transported
by $B/F$. All disk first and second derivatives of $g$ would vanish
on the orbit, including the mixed disk-time derivative. Hence along
the orbit with $f_0(t)=f(o,t)$ we would have
$$
 0\le\Delta F=|\nabla\vartheta|^2 f_0''+
                               (\Delta\vartheta) f_0'.
$$
Since $(B/F)\vartheta=1$, the leading coefficient is positive.
A periodic nonconstant function cannot satisfy this inequality,
by multiplying the differential inequality for $f_0'$ by its positive
integrating factor starting from any maximum.

Choose $I=\pm[g(\cdot,t_*)-g(o,t_*)]$ with sign for a strict
minimum as in §3. Its splitting is $I=\xi^2+\eta^{2d}$ by analytic
completion of the square and the strict minimum. All $g(\cdot,t)$
are constant on these levels. Restricting to $\eta=0$ gives an
even analytic function of $\xi$ and hence an analytic $\Phi(I,t)$.
The series is jointly analytic by the same restriction with $t$
varying in analytic charts around each time in the common period.
This proves (69), including $\langle\Phi_t\Phi_I\rangle=0$ and
$\Phi_I(0,t_*)=\pm1$.

For waveform isolation, suppose $\Phi(I_n,t)$ are translates of
$\Phi(0,t)$ on a sequence of distinct $I_n\to0$. Use one nonzero
nonconstant Fourier coefficient to determine the shift modulo finitely
many possibilities. The ratio to its central value is analytic near
1 in value, so a local analytic logarithm gives an analytic shift
by the argument divided by the harmonic number, up to the finitely
many constants modulo $2\pi$. Pass to a subsequence with one choice.
Analyticity gives the translation formula for all small $I$. Then
$\langle\Phi_t\Phi_I\rangle=0$ forces the shift derivative to be
zero, contradicting $\Phi_I(0,t_*)\ne0$. This finishes necessity.

For sufficiency put $\iota_{V_0}\omega=dI$, $c=-V_0\sigma$ and
$U=c\partial_t+V_0$. It descends since $P=1$, and $U(f)=0$ by
(69). It commutes with $B$ and preserves $dt\wedge\omega$ and $F$,
giving all weak conditions. Since $\sigma$ is a submersion in a
small disk it cannot be constant on a surrounding circle, by the
extremum principle for a submersion. Thus $-V_0\sigma$ takes both
signs on each small $I$-circle. This proves the criterion.

## 5. Which weak fields would give individual Boozer tori?

The criterion gives a local dichotomy in the same field, allowing a
choice of regular invariant label for the individual tori.

* In the constant-axis case with $J_z$ nowhere zero off the centre
  after shrinking, [weak.md](weak.md) applies. Indeed the mode is
  then invertible on each small $|z|^2$ circle by degree and the
  angular derivative. The field would give arbitrary finite selections
  with an analytic definite label and core accumulation with a suitable
  smooth flat label.
* In **all other cases** no sufficiently small surrounding torus is
  Boozer QS, even individually. Here we mean tori in the usual marking
  meeting the local potential section in a single surrounding circle.

To prove the second assertion, resonance would need $R=0$ everywhere
on that circle, impossible since $R>0$ near the varying-strength
axis, or $z\ne0$ off the constant-strength axis. In case $M=0$ all
time profiles are constant along the circle. This would make $z$
constant there in the constant-axis case, impossible since some real
component is a submersion. In the other case $\alpha$ vanishes on
the tangent to the circle, impossible since $\alpha=d\sigma$ with
$\sigma$ a submersion. For transverse selection (7) precludes the
varying-strength branch immediately. In the remaining case $|z|^2$
is constant on the circle and its tangential mode derivative is
nonzero by the angular equation, so $J_z$ is nonzero throughout it.
If $J_z$ has zeros arbitrarily close to but off $o$, an arc of such
zeros tending to $o$ would have to meet every sufficiently small
surrounding circle. This contradiction completes the dichotomy.
