# Circular axes and isolated trapped magnetic lines

X140, R21. CLAIM pending review. These are further consequences of the
moment and continuation methods. No extremum is assumed in §§1–2.

## 1. Circular axes without a sign hypothesis

**Proposition.** For a normalized [vacuum pair](../../lean/statements/N.md)
on a round circle, the field and witness are invariant under rotations
about the axis of the circle. With $c$ the circulation of $B$ divided by
$2\pi$ and $K=\partial_\phi$ for the corresponding orientation, either
$u=K/c$ or the full shear form (57) of [extremum.md](extremum.md) holds.
In the latter form no sign restriction is imposed on the axial shear.

The case $W\ne0$ somewhere on the circle is already in [f27f23fa],
[568b700f] (exact, ACCEPTED). Here the pair is analytic near that point
by $Wu=\nabla F\times\nabla G$ and analytic on a tube by
[extremum.md §3](extremum.md). The following proof treats $W=0$ on the
circle, including hyperbolic linear returns.

Scale to unit speed and use arclength $L$ with Frenet coordinates $a,b$,
as in [moment.md §4](moment.md). The curvature $k>0$ is constant. On
the circle $dF=2k\,da$, $G=0$, and $W=0$ gives $dG=h\,dF$ for a real
**constant** $h$. Indeed the $u$-flow preserves both covectors along
the circle. The equation
$\nabla G=A\nabla F+D_B\nabla F$, $A=DB$, from the moment proof now gives
$$
               A=\begin{pmatrix}0&k&0\\k&h&0\\0&0&-h\end{pmatrix}.
$$
In particular the linear transverse velocity is $(ha,-hb)$.

Subtract the azimuthal reference potential from $\chi$ to get a
single-valued function. Average this difference over rotations and
add the reference potential back, calling the result $\bar\chi$.
Use bars on $B,F,G,Z$ to denote quantities formed with this new potential.
They are rotationally invariant. If $\chi-\bar\chi$ is nonzero, its first
nonzero term $P(L,a,b)$ in transverse degree is of degree $d\ge3$ by
the displayed matrix. It has zero $L$-mean at every $a,b$ and is planar
harmonic by the lowest Laplace equation. As in (17), with
$\delta=(a^2+b^2)^{1/2}$,
$$
 F-\bar F=O(\delta^d),\qquad
 G-\bar G=2k P_a+O(\delta^d),\qquad
 Z-\bar Z=O(\delta^{d-1}).
$$
Indeed $\bar B$ has linear normal velocity and hence does not lower
degree. Also $\nabla\bar F=2k e_1+O(\delta)$. In particular $P_a$ is
nonzero and has zero mean.

If $W\equiv0$ on a tube, $dF\wedge dG=0$ by the quotient identity,
so $G=g(F)$ there since $dF\ne0$ along the circle. Its non-invariant
part is $O(\delta^d)$, impossible. Otherwise the primitive $\Psi$ is
analytic by [extremum.md §3](extremum.md). Write $Q_j$ for the degree
$j$ term of $\Psi$ with its $L$-mean subtracted. The primitive has no
linear term. From (10), $\Psi_2=A_0(L)a^2/2-hab$ for its full quadratic.
The equation $B\Psi=0$ gives $A_0'+2hA_0=0$ and thus $A_0$ is constant,
zero for $h\ne0$, by periodicity.

The terms $Q_j$ vanish for $j<d$. Indeed at any first such degree
$B\Psi=0$ with its mean removed gives
$$
                    (\partial_L+h(a\partial_a-b\partial_b))Q_j=0.
$$
The contribution of $B-\bar B$ starts at degree $d$, and every lower
term of $\Psi$ is rotationally invariant. Each coefficient of $Q_j$
therefore solves a scalar equation with real constant coefficient,
so periodicity and zero mean force zero. At degree $d-1$ of $G=-Z\Psi$
and degree $d$ of $B\Psi=0$ we obtain
$$
 \partial_b Q_d=-P_a,\qquad
 (\partial_L+h(a\partial_a-b\partial_b))Q_d+
                \nabla_{a,b}P\cdot\nabla_{a,b}\Psi_2=0.          \tag{61}
$$
Here $Z=2k e_2$ on the axis. Differentiating the first equation in $a$
and using harmonicity gives $\partial_b(\partial_a Q_d-P_b)=0$.
If $h=0$, the last term in (61) is $A_0 a P_a$. For $h\ne0$, combining
the last term with the $h$-terms gives $ha(\partial_a Q_d-P_b)$.
Thus in either case taking $\partial_b$ in the second equation yields
$$
                       \partial_L P_a = h_* a\partial_b P_a,
          \qquad h_*=\begin{cases}A_0,&h=0,\\0,&h\ne0.\end{cases}
$$
The operator $a\partial_b$ is nilpotent on each homogeneous degree.
Consequently $P_a$ is polynomial in $L$ and periodic, hence constant
in $L$. This contradicts zero mean and nonvanishing. The field is
rotationally invariant.

Where $W$ is not identically zero, uniqueness from the quotient gives
$u=K/c$, since $K/c$ has pairing one and annihilates $F,G$. For
$W\equiv0$, $h=0$, the matrix $A$ agrees with that of the azimuthal
field. By (17) any first nonzero potential difference from that field
would make the leading term of $G$ planar harmonic of degree at least
two, impossible for $G=g(F)$ with $g(1)=g'(1)=0$. Thus (57) holds as
in [extremum.md §2](extremum.md).

Finally suppose $W\equiv0$, $h\ne0$. Use coordinates transported
by $K/c$, with $t=\chi$ modulo the potential period, $x=F-1$ and
$F dV=dt\wedge dx\wedge dy$. These are constructed as for (18).
In them
$$
 B/F=\partial_t+A_1(x)\partial_x+C(x,y)\partial_y,\qquad
 A_1(x)=g(1+x)/(1+x),\qquad C_y=-A_1'(x).
$$
The difference $u-K/c$ preserves $t,x$ infinitesimally and is divergence
free for $F dV$, so equals $D(t,x)\partial_y$. Commuting with $B/F$
gives $(\partial_t+A_1\partial_x)(A_1 D)=0$. Since $A_1'(0)=h\ne0$,
for small $x$ the scalar trajectory goes to zero in one time direction.
The function $D$ is bounded on a compact subcylinder of $(t,x)$ because
it is independent of $y$. Thus $A_1D=0$, whence $D=0$ by continuity.
This completes the proposition.

## 2. A test on the strength alone

**Corollary.** For a normalized vacuum pair along any closed embedded
axis, if $G=O(\delta^3)$, then the axis is a circle and §1 applies.
If in addition $W$ is not identically zero in a tube, the witness is
the rotation and the transverse Hessian of $\Psi$ is zero.
No hypothesis about the sign of $\Psi$, or even an invariant torus,
is needed here.

For $W\equiv0$ use [extremum.md §§1–2](extremum.md), since $dG=0$
already gives $g'(1)=0$ after unit-speed normalization. Otherwise
[extremum.md §3](extremum.md) gives analytic periodic coordinates
(18). The equation $dG=0$ gives $\Psi_2=\alpha X^2/2$, and order
three of $G$ removes all $Y$-dependent cubics in $\Psi$ by (18).
For $\alpha\ne0$ the [constant-energy proof](constant_energy.md)
is a contradiction. Its hypotheses after (19) are precisely that
equation, $\alpha\ne0$, $G=O(\delta^3)$ and the constant-coefficient
cubic of $G$ in (18). For $\alpha=0$ the two moments (21) apply even
if $\Psi$ has a cubic $X^3$ term. They give a circle directly by
[409e2084] as in [degenerate.md §§2–3](degenerate.md). Apply §1.

This last argument also gives an alternative to the displacement proof
in degenerate.md §4. For a rotation $u$, the primitive satisfies the
elliptic equation there in §1, excluding a local extremum unless the
primitive is constant.

## 3. Isolation of the trapped orbit

**Theorem.** If $B$ of a normalized vacuum pair along $\Gamma$ is
not azimuthal, some compact tubular neighbourhood of $\Gamma$
contains **no other complete magnetic trajectory**. That is, any
field line staying in this neighbourhood for both time directions
is $\Gamma$. In particular the existence of arbitrarily small compact
invariant sets containing even one point off the axis forces (57).
This conclusion also holds if a set of positive volume stays in
each small tube for all *positive* times.

For $W\equiv0$ write $G=g(F)$ as in §1. Only $h=g'(1)\ne0$
can occur in the nonazimuthal case, by extremum.md §1. The scalar
equation for $F$ makes every two-sided confined orbit have $F=1$,
since the only zero in a small interval is 1. On a potential section
with $x=F-1$ and $\omega=dx\wedge dy$ centred on the axis, the first
coordinate of magnetic return depends only on $x$, with derivative
$e^{h\mathcal L}$ at zero by the scalar equation in potential time.
By area preservation the return on $x=0$ is
$y\mapsto e^{-h\mathcal L}y$. Thus only the centre stays nearby under
all iterates in both directions.

Suppose $W$ is not identically zero near $\Gamma$. In (18) the
projection of $B/F$ to the small $(X,Y)$ disk is the Hamiltonian field
$$
                     Z_*=(-\Psi_Y,\Psi_X).
$$
At **every** critical point of $\Psi$ the corresponding orbit is closed
and embedded, $u$ is parallel to $B$, and the pair theorem of
[extremum.md](extremum.md) excludes a local extremum. Indeed $W$ is
nontrivial on every open subset of this tube. We next show that the
central critical point is isolated.

Otherwise there is a regular analytic arc of critical points arbitrarily
near it. For example apply Weierstrass preparation to
$\Psi_X^2+\Psi_Y^2$ in a generic direction, making it a unit times
a polynomial in one variable over analytic germs in the other. Take
the square-free part over the fraction field. Off the origin of the
base, after shrinking, the coefficients have no poles and the
discriminant is nonzero. The fibre over the origin has an isolated
zero there. Thus a nearby real critical point over a nonzero base
point lies on a real analytic arc, by the implicit function theorem.
At a generic point of the arc,
$\Psi-\Psi_* = H_*\ell^d$ for an analytic unit $H_*$, a defining
submersion $\ell$ for the arc and $d\ge2$. This follows by Taylor
expansion in $\ell$, moving along the arc if necessary so the first
nontrivial coefficient does not vanish.

Re-centre (18) at that orbit, scaling to unit speed on it. This is
just a constant rescaling and translation of the coordinates, since
$F$ is constant on the orbit and the period of $u$ is common. Even
$d$ gives a local extremum, already excluded. For $d\ge5$ one has
$G=O(\delta^3)$. In the remaining case $d=3$, write the leading
cubic as $C(A X+D Y)^3$ in the new coordinates. Then $dG=0$ on
the orbit and
$$
                G_2=-6CD(A X_1+D Y_1)^2.
$$
As in [mixed.md §1](mixed.md), $\Delta G=8E'$ on the orbit since
$dG=0$. If $D\ne0$ the normal trace of this quadratic has constant
strict sign since $X_1,Y_1$ are independent at every point. Integration
is impossible. Thus in this case too $G=O(\delta^3)$.

By §2 the axis is a circle with rotational $u$ and the primitive
satisfies $\Psi_{RR}+\Psi_{zz}-\Psi_R/R=0$ in physical meridional
coordinates. Its first nonzero term there is a nonzero power of a real
linear form, of degree $d\ge3$, by the arc factorization and the
invertible transverse coordinate change. This contradicts the planar
harmonicity of the lowest term. Thus the critical point is isolated.

Choose a closed subdisk with just that critical point in an open
neighbourhood. Any complete noncentral projected orbit confined to
the subdisk lies on a level. If it has a regular accumulation point
in either time direction, it is periodic. Indeed in a small flow
box using $\Psi$ as the transverse coordinate, repeated visits near
this point traverse a common local section at the same point, at
distinct times. If it has no such accumulation point it tends to
the centre at both ends by compactness. In the first case the orbit,
in the second the orbit together with the centre, forms a Jordan
curve, by uniqueness and in the second case the continuous injective
parametrization by the one-point compactification of the real line.
Its bounded interior is in the disk. The primitive is constant on the
curve and nonconstant in the interior by analyticity. It has a local
extremum in the interior, impossible. This proves the isolation.

Finally, within any such compact tube the set of points confined for
all positive times is closed and its forward images at integer times
are nested subsets of the same volume by divergence freedom. Their
intersection has that volume and consists of two-sided confined
points. Positive volume would therefore contradict isolation. The
azimuthal case gives (57) directly with no assumption on the primitive.
