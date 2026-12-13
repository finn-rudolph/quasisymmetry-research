# A non-strict transverse extremum, and the field-only rank-one case

X140, R21. CLAIM pending review. This strengthens the optional result and
explains the role of strictness in [b43e3abd]. The proof for **strict**
extrema in the earlier files does not depend on this addendum.

**Theorem.** Let $(B,u)$ be a normalized vacuum pair along an embedded closed
curve as in [N](../../lean/statements/N.md). If the primitive
$d\Psi=(B\times u)^\flat$ has a local minimum or maximum along that curve,
allowing equality elsewhere in a tube, the curve is a circle and in
cylindrical coordinates near it
$$
       B=c\nabla\phi,\qquad u=\partial_\phi/c+L(R)\partial_z,\qquad
       d\Psi=\frac{cL(R)}{R}\,dR,\qquad L(R_0)=0.                  \tag{57}
$$
Here $c\ne0$, $R_0$ is the circle radius and $L$ is of class $C^1$.
Conversely (57) gives pairs, with the extremum condition exactly when
$\int_{R_0}^R c L(s)\,ds/s$ has one weak sign. In particular **no extremum
can be strict transversely**. The axial shear can be non-Killing as in
[moment.md §7](moment.md).

We first record the following field-only consequence of the moments.
The term rank one in this section means dependence of $dF,dG$, distinct
from the rank of a flux Hessian or of the waveform coordinate in (54).

## 1. Dependent strength differentials with zero first derivative

Let $B$ be vacuum, with an embedded closed unit-speed orbit. Suppose near it
$$
       G=g(F),\qquad g(1)=g'(1)=0,
$$
with $g$ analytic. Then $B$ is the unit-axis-speed azimuthal field.
This includes $G=0$ without any foliation assumption, giving another
closed-orbit proof in place of C7 for that special case. It does not assert
anything here for $g'(1)\ne0$.

Because $dG=0$ along the orbit, the curvature equation of
[moment.md §2](moment.md) gives $k>0$ everywhere. Use the notation there.
The on-axis trace $\Delta G=8E'$ does not require $D^2G=0$, only the
matrix $A$ from $dG=0$. On the other hand
$\Delta G=4k^2 g''(1)$ there. Thus $g''(1)=0$ by periodicity and $E$
is constant. In particular $G=O(\delta^3)$ and the only possible normal
cubic is $A_3(ka)^3$ for a constant $A_3$.

The binormal identity (14) gives $S''=0$, hence $S$ constant. In
[degenerate.md §2](degenerate.md) use **any local** solution of
$m'=2y/w$ to form $J_1$ and (20). The derivation uses $G=O(\delta^3)$
and this equation alone. Since $S'=0$, the expression $T_0=H/w$ in
that identity is periodic regardless of the choice of $m$. The companion
trace of the pure normal cubic, or (21) with $B_3=C_3=D_3=0$, yields
$$
                  (H/w)'=-3 A_3 w/8 .
$$
Hence $A_3=0$ and $G=O(\delta^4)$.

If $w$ varies, $h$ is constant on a moving arc since $S'=r h'$, and the
constant-$h$ equations extend around the whole orbit by analyticity. Thus
$H=2E^2-hS$ is constant as well, and $(H/w)'=0$ forces $H=0$. These are
exactly the hypotheses of (26),(27) in
[constant_energy.md §4](constant_energy.md). The fourth-order identity
(27) was derived for the harmonic potential using only these axis
equations and $G=O(\delta^4)$. Here the only possible normal quartic of
$G$ is $b_0(ka)^4$ with $b_0$ constant. Thus
$$
          6b_0 w^2=\Delta^2 G/4=-4E x(3h^2-14E).
$$
At a turning point $x=0$ one obtains $b_0=0$. Since $w$ varies,
$h^2=14E/3$. The spatial-closure contradiction at the end of that
section applies unchanged. This part needs neither a shear hypothesis
nor the transcendence argument used there for a general quartic.

**Alternative in the varying-$w$ case with C7.** One can even omit
(27) if using [edee85c6], proved ACCEPTED. Use the constant-$h$
Killing field $K$ and $Q$ of [constant_energy.md §4](constant_energy.md).
The argument there up to the leading degree of $KG$ needs only the
field, $dG=0$ on the unit-speed orbit and the constant-$h$ equations.
If $Q$ had first degree $j$ then $KG$ would have first degree $j-1$,
whereas $KG=g'(F)KF=2g'(F)B(Q)$ has order at least $j$.
So $Q=0$, $[K,B]=0$ and $KF=0$.

In fact $G=g(F)$ must then vanish in a tube. Use $L$ modulo the
axis length and $v=F-1$ to parametrize an annulus obtained by flowing
the axis along $\nabla F/|\nabla F|^2$. Flow this annulus for small
time $z$ by $K$. These give coordinates $(L,v,z)$ on a tube because
$K=J+h e_0$ has nonzero binormal component on the compact axis and
$K v=0$. Both the positive volume density $D_*(L,v)$ and the
components of $B$ are independent of $z$ by the Killing and commuting
properties. Integrating the divergence equation over $L$ gives
$$
           \partial_v\left(g(1+v)\int D_*(L,v)\,dL\right)=0 .
$$
The parenthesis vanishes at zero, so $g=0$ near 1. C7 and the
closed orbit force the azimuthal field, contradicting varying $w$.

Therefore $w$ is constant. The energy makes the torsion constant, and
closure makes it zero. On this circle the harmonic comparison (17)
finishes the proof. A first nonzero difference of the potentials would
give a nonzero planar harmonic leading term of $G$ of degree at least
two. The relation $G=g(F)$ allows only zero or a pure power of $ka$
at the leading degree, incompatible with harmonicity.

## 2. The pair when $W$ is identically zero

Return to the theorem and scale to unit speed. Always $dF\ne0$ on the
axis by (10) and its proof. If $W$ vanishes identically in a tube,
$\nabla F\times\nabla G=Wu$ gives $dF\wedge dG=0$, since $uF=uG=0$,
$B\cdot u=1$. Hence $G=g(F)$ locally by the analytic submersion theorem.
The germs $g$ at 1 agree along the axis by overlapping charts.
Semidefiniteness of the flux Hessian and (10) give $D^2\Psi(Z,\cdot)=0$
and $dG=0$ there. Thus $g(1)=g'(1)=0$ and §1 applies.

For $B=c\nabla\phi$, $uF=0$ gives $u^R=0$ and the pairing fixes
$u^\phi=1/c$. Commutation makes $u^z$ independent of $\phi$, and zero
divergence then makes it independent of $z$. This proves (57) after
undoing the scaling. The converse follows by direct substitution.

## 3. Why the remaining case needs only the weak sign, not strictness

Suppose now $W$ is not identically zero near the axis. Then $G$ is
nontrivial. We explain the two changes needed in the proof of the strict
primitive exclusion.

First obtain analyticity of $u$ without trapping. Use $u=\partial_t+V$
on a potential section as in [degenerate.md §1](degenerate.md). Choose
the section time so that $W(\cdot,0)$ is not identically zero near the
centre. This is possible because $W$ is analytic and nontrivial on a
tube. With $x=(f(\cdot,0)-1)/2$, $\omega=dx\wedge dy$, $V^x$ and
$\partial_y V^y$ are analytic there. The expression
$Wu=\nabla F\times\nabla G$ gives the remaining component on a horizontal
line with nontrivial denominator, analytically by continuous one-variable
division. Integrating in $y$ and transporting for bounded times proves
analyticity of $u$ and its primitive near the whole axis.

Second, the time-$\mathcal L$ return of $u$ is again
$(x,y)\mapsto(x,y+g_*(x))$, with $g_*(0)=0$, and it preserves the
analytic $\Psi$. If $g_*$ were nontrivial, this would imply
$$
           \int_0^1\Psi_y(x,y+s g_*(x))\,ds=0.
$$
Indeed multiply by $g_*(x)$ and use the fundamental theorem of calculus,
then analytic continuation. The first nonzero coefficient of $\Psi_y$
in powers of $x$, with coefficients analytic in $y$, would be unchanged
by the integral since $g_*(0)=0$. Thus $\Psi_y=0$. Then $V^x=0$ on the
section, so $G=0$ there by transport of $F$ by $u$, and $uG=0$ yields
$G=0$ on a tube, a contradiction. Consequently $g_*=0$ and the periodic
coordinates (18) are available.

All subsequent steps use only the following facts.

* At $W\ne0$ on the axis, the two closed-axis theorems used in
  [degenerate.md](degenerate.md) give a rotation and the elliptic
  maximum principle makes $\Psi$ constant at a local extremum. This
  would give $G=0$, impossible. Thus $W=0$ on the axis. The Hessian
  is semidefinite and annihilates the binormal.
* At zero Hessian the first nonzero term of $\Psi-\Psi(\Gamma)$ exists
  by analyticity and $G\not\equiv0$. It has even degree at least four
  and one weak sign. These are all the sign properties used in the X62
  reduction and the displacement argument of [degenerate.md §§2–4](degenerate.md).
* At rank one the pure $Y^3$ term is absent, and the test along
  $X=(b/\alpha)Y^2$ still gives (29) **including equality**. The
  [constant energy](constant_energy.md) and [mixed](mixed.md) arguments
  impose no stronger sign condition.

Hence the remaining case is impossible by the same proofs. This completes
the classification.
