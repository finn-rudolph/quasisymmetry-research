# An intrinsic test for the last core-accumulation problem

X140, R21. CLAIM pending review. This identifies a problem about vacuum
fields with closed lines, relevant to both §2.b and the weak condition
(W) of the [problem statement](../../PROBLEM_STATEMENT.md). It gives no
existence assertion. Even for a field passing the test, the supplied
foliation matters.

Work locally about an embedded closed orbit $\Gamma$ of a nonzero
Euclidean vacuum field $B$. Normalize the period of $B^\flat$ to $2\pi$.
Use $Y=B/F$, $F=|B|^2$, $G=B(F)$, $H=B(G)$, $W=B\cdot(\nabla F\times\nabla G)$.
Let $P$ be the analytic germ of the potential return on the transverse
section, and set
$$
        \mathcal T=\det(\nabla F,\nabla G,\nabla H).
$$
The following **four assertions are equivalent**, after shrinking the tube
if necessary.

1. There exists a smooth nested filling with infinitely many **transverse**
   Boozer QS leaves tending to $\Gamma$. One may choose a single pair.
2. $P$ has finite order and the rotating analytic waveform
   [(54)](flat.md) holds, with its homeomorphism condition.
3. $P$ has finite order, $F$ is constant on $\Gamma$,
   $\mathcal T=0$ on the tube and $W$ is nowhere zero off $\Gamma$.
4. There is a weak symmetry $U$ of class $C^1$ on the tube such that
   $$
   \operatorname{div}U=0,\qquad [B,U]=0,\qquad U(F)=0,\qquad
        d\Psi=(B\times U)^\flat,
   $$
   $\Psi$ has a strict transverse extremum at $\Gamma$ and
   $c=B\cdot U$ is **nowhere zero off** $\Gamma$. No assumption is made
   that $c$ be a flux function or that the nearby lines close.

The implication to finite return from 1 or 4 uses the optional strict
primitive exclusion of [result.md](result.md). **With finite return
assumed throughout, the equivalence is independent of that exclusion,
of (N) and of the level-five calculation.** In 4 the pairing can also
be taken nonzero on the axis exactly in the rank-two case of (54).
The test does not classify weak solutions for which $c$ vanishes on
sets off the axis. The field in 3 would automatically lack continuous
rotational symmetry. Indeed its invariant surfaces for (54) are compact,
and a rotational symmetry of the field on a tube would annihilate
$F,G$. On $W\ne0$ the normalized symmetry would then be the rotation
divided by its pairing with $B$, a nonzero constant by Cartan's formula.
One can also exclude such a symmetry by the axis tests in [flat.md](flat.md):
the local symmetry flow preserves $\Gamma$ because it is the only nearby
constant-strength orbit by (54). An axis preserved by rotations is a
circle, which is excluded there.

## 1. From a waveform to a field and a weak witness

The equivalence of 1 and 2 for periodic return is [flat.md §1](flat.md).
If the irrational radii of the filling are dense, [continuation.md](continuation.md)
gives a normalized pair with a strict primitive extremum. This is excluded
by the optional theorem. Otherwise the return has finite order by analyticity.

For 2 to 3, in $\xi=e^{i\nu t}z$ the plane map from $\xi$ to $(F,G)$ has
invertible derivative at zero, since its linear parts are proportional to
the real and imaginary coordinates, respectively. The derivative along
$B$ on functions of $\xi$ is $F$ times an infinitesimal rotation. Thus
$H=h(F,G)$ analytically and $W$ is the product of $F$, the plane Jacobian
and the Jacobian $J_z$ of $z$ with respect to $\omega$. These facts use
no Jacobian condition at the central point.

For 2 to 4 let $I=|z|^2$ on the disk, transported by $Y$. Define
$V_0$ by $\iota_{V_0}\omega=dI$. On the punctured disk
$$
        V_0 z=-2i J_z z,\qquad
        c=2J_z/\nu,\qquad U=c\partial_t+V_0.
$$
The first equality follows in the coordinates $\operatorname{Re}z,\operatorname{Im}z$
and extends to the centre. Because $P$ preserves area and acts on $z$
by a rotation, $V_0$ is equivariant and $c$ is invariant. This gives
an analytic field on the tube. It annihilates $f$ by (54), commutes
with $f\partial_t$ and preserves $dt\wedge\omega$, hence physical volume.
Its flux primitive is $I$. Thus it meets 4 with the required nonzero
pairing on the punctured tube. This witness is regular even at a
rank-one point, where the normalized quotient is singular.

The natural weak label $I$ in this proof may be definite. In 1, however,
the label is obtained by tuning the angular density on a sequence of
circles and then flattening it, as in [flat.md](flat.md). In particular
the existence of a definite label for **another** foliation of the same
field gives no contradiction to the definite-label accumulation theorem.

## 2. Recovering the waveform from the field test

Assume 3. Finite order as a germ gives a small invariant neighbourhood
for the section dynamics, by intersecting the domains of the finitely
many iterates. Take $q$ least with $P^q=1$. A time period is $2\pi q$.
On the punctured tube $F,G$ have independent differentials, so
$\mathcal T=0$ gives $H=h(F,G)$ locally by the submersion theorem.
Write $X=\nabla F\times\nabla G$. Direct differentiation gives
$$
              [B,X]=h_G X,\qquad B(W)=h_G W .
$$
Indeed $\iota_X dV=dF\wedge dG$ and $\mathcal L_B dV=0$ give the first
by Lie differentiation. Also $\mathcal L_B B^\flat=dF$ and $dF(X)=0$.
Thus $X/W=\partial_t+V$ commutes with $B$ and annihilates $f$.
The disk field $V$ is independent of $t$ by commutation with $B/F$.
This local calculation, related to L4 [3d5d4760], proved ACCEPTED, does
not assume a global profile $h$ or zero divergence of $X/W$.

Put $F_0=F|_\Gamma$ and
$$
             I_*=\langle(f-F_0)^2\rangle,\qquad R=\langle f_t^2\rangle
$$
with averages over the period. Both are analytic and annihilated by $V$.
The small positive levels of $I_*$ are regular surrounding circles. To see
this, $I_*$ has a positive Hessian direction at the centre since
$d_D f(o,t)$ is nonzero for some $t$, by the straight-line observation
in [continuation.md](continuation.md). Minimize in that direction and
complete a square as in [flat.md §1](flat.md), obtaining
$I_*=x^2+g(y)$ for a nonnegative analytic $g$. If $g$ vanished identically,
$f=F_0$, $f_t=0$ on the corresponding smooth curve in the disk for every
$t$. The two disk differentials would be dependent on it and $W$ would
vanish off the centre. Thus $g$ has finite positive even order and a
change of variable gives $I_*=x^2+y^{2d}$ for some integer $d\ge1$.

On any such circle, $V$ is tangent and nonzero wherever $R>0$, by
$V f=-f_t$. There $R$ is locally constant along the circle. By continuity
either $R$ is a positive constant throughout, or $R$ vanishes identically.
In the latter case $f_t=0$ and $f=F_0\pm\sqrt{I_*}$ there, again contradicting
$W\ne0$. Thus every sufficiently small circle supports a nonzero complete
$V$-flow, and $V f=-f_t$ on it.

We give the remaining short step explicitly to identify which hypotheses
of the waveform proof are needed. The mean $\langle f\rangle$ is constant
on each such circle and so has zero differential at $o$. The axis waveform
is constant. Thus some Fourier mode $z_j$, $j>0$, has nonzero derivative
at $o$. On each circle this mode rotates uniformly in the time of $V$
since $V z_j=-i(j/q)z_j$. Its modulus is constant and cannot be zero on
a sequence shrinking to the centre by analytic uniqueness. Its winding
on every sufficiently small circle is nonzero. The local degree,
invertibility, frequency-divisibility and analytic factorization arguments
of [flat.md §1](flat.md) now give precisely (54). Those arguments use only
the rotation of the modes, the surrounding circles and the seam. They
need no prescribed relation between $V$-time and the area angle. In fact
here invertibility off the centre also follows from $W\ne0$ once the
factorization is established.

## 3. A weak symmetry with a nonzero pairing off the axis

Assume 4. As above $B(c)=U(F)=0$. On the punctured tube the normalized
field $U/c=\partial_t+V$ commutes with $B$ and $B/F$, and $Vf=-f_t$.
The $C^2$ function $\Psi$ is a first integral of $U$ and $B$.
Its strict extremum gives a smaller open invariant neighbourhood with
compact closure in the original tube, by taking the component of
$|\Psi-\Psi(\Gamma)|<\epsilon$ containing the orbit for small $\epsilon$.
The potential section there has finite area and the return is an
analytic area-preserving diffeomorphism fixing the centre. Use the
component through the centre.

### Why finite return is automatic

If $U(c)$ is nonzero somewhere arbitrarily close to the axis, the two
first integrals $\Psi,c$ have independent differentials there. Indeed
$U(c)\ne0$ implies $B$ and $U$ independent, and $d\Psi(U)=0$.
Transport to the section by the magnetic flow. On a small open disk
$D_*$ the map $(\Psi,c)$ is then injective. Some positive iterate of
$D_*$ meets $D_*$, since its iterates have the same positive area in a
region of finite area. On $D_*\cap P^{-k}D_*$ for that iterate $k$,
$P^k$ is the identity by injectivity. Analytic continuation proves
finite return.

Otherwise $U(c)=0$ on a tube and the normalized field is divergence
free off the axis. We check extension here because $c$ might vanish
on the axis. Write $x=f(\cdot,t_*)-f(o,t_*)$, $\omega=dx\wedge dy$
as in the continuation proof. One has $V^x=-f_t(\cdot,t_*)$ analytic,
$\partial_y V^y=-\partial_x V^x$, and $d\Psi=c\,\iota_V\omega$.
For some time $t$, $f_y(\cdot,t)$ is not identically zero locally.
Otherwise $V^x$ depends only on $x$. On $x=0$ the derivative
$\Psi_y=c V^x(0)$ would either vanish throughout or have one strict
sign on both sides of $o$, since $c$ has one sign on the punctured
disk. Both alternatives contradict a strict extremum. On a horizontal
line away from the centre where $f_y(\cdot,t)$ is nontrivial,
$V^y=-(f_t+V^x f_x)/f_y$ is analytic by one-variable division. Integrate
its analytic $y$ derivative as before to extend $V$ analytically over
$o$. Its flow fixes $o$ by preservation of $\Psi$. This gives an actual
normalized pair along $\Gamma$.

Its analytic primitive $\Psi_*$ satisfies $d\Psi=c\,d\Psi_*$ also at
the centre. It too has a strict extremum. Otherwise, unless constant
(which is impossible), the zero set on the section of
$\Psi_*-\Psi_*(o)$ has an arc tending to $o$ from off it. This uses
the elementary analytic zero-set argument of [flat.md §1](flat.md)
after choosing a coordinate axis on which the germ is nontrivial.
Along the arc $\Psi$ is constant as well, contradicting strictness.
The optional strict-extremum theorem rules out this branch. This is
the only use of that theorem in the implication from 4.

### Once the return is finite

Take regular values of the $C^2$ function $\Psi$ restricted to a small
closed section disk, tending to its strict extremum and closer to that
extremum than any boundary value. Such values exist by Sard's theorem
in dimension two. The outer boundaries of the central sublevel components
(superlevel for a maximum) are smooth enough regular surrounding circles,
shrinking to $o$. Indeed the levels are compact regular one-manifolds
and the positive gap on each fixed annulus gives shrinkage. On each
circle $V$ is tangent and nonzero, since $d\Psi=c\,\iota_V\omega$.
Thus the mean of $f$ and $R$ are constant on each circle.

If $R$ vanished on a subsequence, analytic uniqueness by rays would give
$G=0$ throughout. In that case $Z=B\times\nabla F$ is nonzero transverse
somewhere on the axis by the straight-line test, and
$Z\Psi=F U(F)-cG=0$. Its integral curve there contradicts a strict
extremum. Thus we may take $R>0$ on the sequence. The phase form of
[periodic.md](periodic.md) is closed where $R>0$ off $o$ by
$V f=-f_t$, and has integral equal, up to orientation, to minus the
nonzero period of $V$ on each circle. If $R(o)>0$ it would be smooth
and closed on a full small disk, contrary to Stokes. Hence $R(o)=0$.
The mode and winding argument at the end of §2 now applies to the
sequence and proves 2. For the case of rank one, the argument that
$dz$ is invertible on a punctured disk in [flat.md](flat.md) uses
only regularity of the selected $|z|^2$ levels and the nonzero angular
derivative along $V$ there, both available here.

Finally, if $c(o)\ne0$, then $V$ is $C^1$ and zero at the centre.
Differentiating $Vz=-i\nu z$ there shows that the image of $dz$
is invariant under multiplication by $i$. Thus its real rank must
be two. Conversely in rank two the explicit $c=2J_z/\nu$ in §1 is
nonzero also on the axis.

## 4. Any finite selection would admit an analytic definite label

In particular a field satisfying 3 or 4 would answer Questions 2 and 2.b
positively, even with a **real analytic definite** filling and the same
helicity on arbitrarily many prescribed small positive $I=|z|^2$ levels.
The filling can depend on the finite selection. This is conditional on
the field existing.

Fix the finitely many $I_i$, leaving room at the outer edge. On the disk
first use the smooth band construction of [flat.md §1](flat.md), for this
finite set only. The resulting invariant label $S$ equals $I$ near the
centre and the outer boundary. On $I=I_i$ its value is $I_i$ and
$$
      dS=\frac{a_i}{J}\,dI,\qquad J=\pm J_z>0\text{ off }o ,
$$
with $a_i>0$ constant, since $D=1/(2J)$ there. The sign in $J$ is chosen
once. The targets are therefore QS.

Make $S$ definite near the centre if necessary. In rank one, $P=1$
or $P$ is an analytic involution with derivative $-1$ at $o$.
Indeed its derivative preserves area, and an involution tangent to
the identity is the identity by averaging coordinates. Thus in the
latter case use odd coordinates for $P$, obtained from an ordinary
centred chart $a$ by $(a-a\circ P)/2$. In either case the splitting
$I=\xi^2+\eta^{2d}$ in [flat.md](flat.md) may be taken equivariant
for this sign action. For the involution use the odd coordinate
$\operatorname{Re}z$ after the constant rotation and an independent
odd coordinate. The minimizing graph in the first variable is odd,
the minimum is even and the two positive unit factors in the splitting
are invariant. Now add $\epsilon\eta^2\chi_0(I)$ for a smooth nonnegative
cutoff equal to one near zero, supported where $S=I$ inside the innermost
band. For $\epsilon>0$ small, $1+\epsilon\eta^2\chi_0'(I)>0$ and
the derivative in the radial direction $(\xi,\eta)$ is strictly positive
off zero in this region. This gives an invariant smooth definite $S$
with all the target jets unchanged.

For analyticity let
$$
 T(I)=\prod_i(I-I_i),\qquad
 L_i(I)=\prod_{j\ne i}\left(\frac{I-I_j}{I_i-I_j}\right)^2,
 \quad
 A=I+\frac{J}{J^2+T(I)^2}\sum_i L_i(I)(I-I_i)(a_i-J).
$$
The denominator is positive on the whole disk. The invariant analytic
function $A$ has exactly the required first jets on the target levels.
Hence $(S-A)/T(I)^2$ extends smoothly by one-variable division in $I$
there. Approximate this quotient in $C^2$ on a slightly smaller compact
invariant disk by an analytic function $Q$ with the same value and first
derivative at $o$. For instance in a chart convolve a smooth compactly
supported extension with narrowing Gaussians, then correct the small
value and linear errors by an affine function. Averaging over the finite
group of $P$ preserves the matching and the approximation. Thus take $Q$
invariant.

The analytic label $A+T^2Q$ has the exact target first jets, is
arbitrarily $C^2$-close to $S$ and has the same central value and
differential. It is definite near the centre with no other critical
point by positive Hessian there and the lower bound on $|dS|$ outside
a fixed small neighbourhood. Choose an outer regular value larger than
every target and below the boundary values. Between the central Morse
minimum and this value the regular levels are single surrounding circles
by compactness and absence of critical points. Transport by (1) gives the
desired analytic filling. The rotation angle of $P$ is constant in action
coordinates by finite order. On the targets choose its lift as in §1 of
[flat.md](flat.md), so the whole selection uses one pair.
