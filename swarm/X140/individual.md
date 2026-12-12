# One transverse torus with the triple product, or many individual tori

X140, R21. CLAIM pending review. This separates two kinds of data in the
accumulation problem. The triple product is a property of the field.
Which individual tori satisfy the Boozer condition also depends on
the transverse derivatives of the supplied label.

## Statement

Take a compact invariant solid torus in an open region of nonvanishing
vacuum field. Use (1) of [continuation.md](continuation.md) on its disk
as in [solid.md §1](solid.md), with return $P$. No interior foliation
is required here. A selected torus cuts the disk in a smooth invariant
circle and is assumed to satisfy the profile condition of
[continuation.md §1](continuation.md) for some angular coordinate in which
$P$ restricts to a rotation. In particular this applies to a Boozer torus
with the coframe of its own smooth invariant label. Individual labels
need not agree. Set $H=B(G)$ and
$$
                 \mathcal T=\det(\nabla F,\nabla G,\nabla H).
$$

* A **single transverse** selected torus and $\mathcal T\equiv0$ in the
  solid imply that $P$ has finite order. This is a field obstruction even
  to Question 2 on the triple-product stratum.
* Infinitely many pairwise disjoint selected tori imply either the
  azimuthal field or finite return with $\mathcal T\equiv0$ and a
  transverse selected torus. In particular a nonperiodic vacuum return
  admits only finitely many disjoint QS tori in such a compact solid,
  even when the tori are picked individually. The field has to extend
  across the compact solid. A missing outer edge is still outside this
  assertion.
* In the remaining finite-return alternative, if there is a smooth
  filling making the one transverse torus selected, the **same field**
  admits a filling with any prescribed finite number of QS tori, with
  a single common helicity. The change of label can be confined to
  an arbitrarily thin collar of that torus, preserving the selected
  torus itself. This conditional implication for §2.b requires the
  ambient identity $\mathcal T\equiv0$.
* Finite return with a transverse torus and that identity forces the
  existence of an enclosed closed orbit with the waveform of (54),
  with one possible relaxation. In rank one the phase map can have
  critical points off that orbit. It has local degree $\pm1$ and
  $|z|^2$ has a strict extremum with regular punctured levels. The
  orbit has the obstructions of [flat.md §2](flat.md) with respect
  to its own period. In particular return around this orbit has order
  at most three. In fact this bound holds on the whole disk by §5. A weak symmetry with a strict primitive exists there.

These conclusions do not construct an example. Neither one QS torus nor
two, without an extra hypothesis, give the ambient triple product used
in this theorem.

## 1. Continuation with only individual tori

For infinitely many disjoint tori pass to a subsequence of one type.
Their section circles are a uniqueness set for analytic functions,
even without a joint chart. In fact, if a nonzero analytic function
vanished on all of them, take an accumulation point of points on
distinct circles. Locally the real zero set, apart from this point, is
a union of finitely many connected regular arcs. To see the fact needed
here, use Weierstrass preparation in a generic direction and the
square-free part over the field of meromorphic germs in the other
coordinate, as in [flat.md §1](flat.md). On each small punctured
half-interval in the base the real roots are disjoint analytic graphs
and tend to the point. The remaining central fibre has only that point.
A smooth embedded circle in the zero set meeting one such open arc
contains that entire arc, by relative openness and closedness. Thus
infinitely many disjoint circles cannot approach the point. This
argument applies also at points of the outer boundary since the field
and the flows at any fixed finite time are analytic across it locally.

The $M=0$ case is impossible by the line-field proof in continuation.md.
In the resonant case $G=0$ by uniqueness. In fact $P$ then has finite
order. It preserves $f(\cdot,0)$, nonconstant on a selected circle,
on which some $P^k$ is identity by resonance. At a point where the
tangential derivative is nonzero, choose analytic area coordinates
$x=f(\cdot,0),y$. The germ of $P^k$ there fixes $x$ and hence takes
$y$ to $y+g(x)$. Fixing the circle forces $g=0$ on an interval, so
analyticity gives $P^k=1$ throughout. Now the proof in solid.md §1
gives the azimuthal field.

For a transverse sequence the vector field on each torus annihilating
$F,G$ in the symmetry direction also gives $u_s H=0$, by commutation
along that torus. More explicitly, $u_s=\partial_t+\lambda\partial_\theta$
commutes with $B=f\partial_t$ there. Hence $\mathcal T=0$ on each
torus and throughout the solid by uniqueness. For the single-torus
version we assume this ambient identity from the start.

It implies (2) without transport from a sequence. On $W\ne0$ we have
$H=h(F,G)$ locally and
$$
              [B,X]=h_G X,\qquad B(W)=h_G W,
              \qquad X=\nabla F\times\nabla G.
$$
See the direct derivation in [weak.md §2](weak.md), using only
$\mathcal T=0$ and $W\ne0$ locally. Thus $X/W$ commutes with $B/F$
and annihilates $F$. Choose a section with $W_0\not\equiv0$ by the
one-line Hopf argument in [continuation.md §2](continuation.md).
On a local patch the quotient is $\partial_t+N_0/W_0$. Clearing the
denominators gives $W_0 X=W(W_0\partial_t+N_0)$ in the lifted chart.
Analytic continuation in $t$ gives the identity for every $t$, and the
seam gives (2). In particular $V=N_0/W_0$ is analytic near the selected
circle $C$ and equals $\lambda\partial_\theta$ on it, by
[solid.md §2](solid.md). We have **not** assumed (5).

## 2. An invariant area form near one circle

Write $\varphi_s$ for the local $V$-flow and $Q=P\varphi_{2\pi}$.
This is defined near $C$, as are all required bounded times and finite
iterates after shrinking the neighbourhood, since $C$ itself is invariant.
Equation (2) gives $P_*V=V$, $f(\varphi_s a,t)=f(a,t-s)$, so $Q$
preserves $f(\cdot,t)$ and $G(\cdot,t)$ for all $t$. On $C$, $Q$ acts
by rotation through $2\pi N/M$. Put $d=|M|$. At every point of $C$
the pair of functions $f(\cdot,t_*),G(\cdot,t_*)$ gives local coordinates
for some $t_*$, by the one-line Hopf argument. Since $Q^d$ fixes the point,
it must be identity on a neighbourhood by injectivity. Consequently
$$
             \varphi_{2\pi d}=P^{-d}\quad\text{near } C .          \tag{62}
$$
The area form
$$
             \widehat\omega=\frac1{2\pi d}\int_0^{2\pi d}
                                      \varphi_s^*\omega\,ds
$$
is positive and analytic there. It is preserved by $V$ since its Lie
derivative is the endpoint difference divided by $2\pi d$, zero by (62).
It is preserved by $P$ by commutation and preservation of $\omega$.
The closed form $\iota_V\widehat\omega$ has zero period on $C$ by
tangency. Therefore it is exact on a collar, with analytic primitive
constant on $C$ and regular there. The primitive is $P$-invariant since
$P$ preserves its differential and $C$. Thus its small level circles
are invariant under both flows (under $P$ and the $V$-flow).

Take analytic area coordinates $s,\theta$ on this annulus for
$\widehat\omega$, with $s=0$ on $C$ increasing outward. They can be
built by transporting a parametrization along the normalized gradient
of the primitive and integrating the angular density, as in
continuation.md §1. Here $C$ itself is an analytic regular level and
can be parametrized by the nonzero $V$-flow. In these coordinates
$$
       V=\lambda(s)\partial_\theta,\quad
       P(s,\theta)=(s,\theta+2\pi\iota(s)),\quad
       d(\lambda(s)+\iota(s))\in\mathbb Z
$$
where $d=|M|$ is the integer multiplier in (62). Orient the original
angle consistently. On $C$ the two angles differ at most by an origin,
as both have constant velocity for the same nonzero field $V$. Thus
the lift of $\iota$ can be chosen to give the original ratio
$\lambda+\iota=N/M$ on $C$ and hence throughout this annulus.

If $P$ does not have finite order on the disk, the irrational radii in
this annulus must be dense, by continuity and analyticity of $P$ as
before. Write $\omega=D(s,\theta)\widehat\omega$. Since $P$ fixes
$D$, density implies $D$ depends only on $s$. Thus $V$ preserves
$\omega$ and (5) holds on the annulus, hence on the disk after clearing
denominators. Now [solid.md §§2–4](solid.md) excludes the transverse
torus. This proves the first two assertions.

## 3. Tuning finitely many tori

Suppose $P$ has finite order. Both $\iota$ and $\lambda$ are constant on
the new annulus. Since $f_t+\lambda f_\theta=0$, the profile condition
holds with one helicity in these new angles, with nonconstant profile
on every nearby circle by continuity. The possible failure of the
Boozer condition in the actual magnetic area is exactly the angular
variation of the factor $D$.

In a smooth supplied filling take its original label $\rho$. We have
$\rho_s>0$ on $C$ after choosing its sign, hence on a smaller compact
collar. First change the label to $\rho(C)+a s$ near zero, $a>0$
constant, preserving $P$-invariance and positive $s$ derivative. To
do this take the convex combination with cutoff $\eta(s)$ equal to one
near zero and zero outside the collar. The difference of the two labels
is $O(|s|)$, so it suffices that $|s\eta'(s)|$ be arbitrarily small.
This is obtained by stretching a smooth cutoff in $\log |s|$. Next
choose any finite set of radii in the linear part, including zero.
On disjoint small bands use
$$
 s\longmapsto s+\left[\frac{D(s_i,\theta)}
 {2\max_\theta D(s_i,\theta)}-1\right](s-s_i)
                \chi_*((s-s_i)/\epsilon_i)
$$
in the linear label, with the bump of [flat.md §1](flat.md).
It is $P$-invariant, has positive radial derivative, and the new label's
radial derivative at each $s_i$ is proportional to $D(s_i,\theta)$.
Thus $\theta$ is a physical Boozer section angle there, as proved in
flat.md. Transport the change by (1), keeping the original filling
elsewhere. This proves the finite selection assertion. The radial
positions being prescribed are in the analytic collar just constructed,
and may differ from the original filling except for $C$.

## 4. A centre forced by the phase integral

Let $q$ be the order of $P$ on the whole disk. Use the notation of
[periodic.md](periodic.md). We have (2), without assuming (5). On $C$
the period of $\alpha$ is $2\pi\gamma$ by (7). On $R>0$ it is closed,
and $dh\wedge dR=dr\wedge dR=0$ for $r=|z_j|^2$, as in periodic.md §2.
These identities do not require (5). The third equation of (8), involving
the mode Jacobian, is **not** used here.

At a zero of $R$ there are two possibilities.
* If all nonconstant modes have zero derivative, or a rank-one mode
  vanishes on its whole local zero curve of the real part after the
  constant rotation used in periodic.md §3, then $R$ vanishes on a
  smooth curve and $\alpha$ extends analytically as a closed form by
  periodic.md §§3–4.
* Otherwise take a mode $z=z_j$, $j>0$, with nonzero derivative. It
  has an isolated zero, and in local analytic coordinates
  $r=|z|^2=\xi^2+\eta^{2d_*}$ as in [flat.md §1](flat.md), where
  $d_*=1$ in rank two, $d_*\ge2$ in rank one. The point is an
  isolated zero of $R$ as well.

In the second case $\alpha$ has the same local period as
$(q/j)\,d\arg z$. Indeed on the dense patches the two forms agree on
$V$, since $V z=-i(j/q)z$. Both are closed and their difference wedges
to zero with $dr$ by $V r=0$. This holds on the punctured neighbourhood
by density. Thus they have identical integrals on small $r$-circles.
The period is $2\pi(q/j)\epsilon$, where the local degree $\epsilon$
is zero for even $d_*$ and $\pm1$ for odd $d_*$. The latter two signs
refer to the magnetic section orientation. The isolated zeros are finite
on the closed disk inside $C$, since a zero in the first case has a
neighbourhood with no isolated zeros and $R>0$ on $C$. Stokes' theorem
with small disks around isolated zeros removed shows there must be an
isolated zero with nonzero local degree.

Fix such a zero $a_*$. Each $z_k^j/z^k$ for $k>0$ is stationary under
$V$ wherever defined, so its differential wedges to zero with $dr$ by
density. It is a function of $r$ on the punctured disk by connectedness.
As in flat.md §1, restricting to a real analytic line with a simple
zero of $z$ shows it is meromorphic in $r$ at zero. If $z_k$ is not a
zero germ, write
$$
                 z_k^j=z^k r^p D_*(r),\qquad D_*(0)\ne0
$$
with $p$ integral. The distinct smooth complex curves $z=0$,
$\bar z=0$ in the complexification give orders $k+p$ and $p$ on the
right. They must be nonnegative multiples of $j$ by the left side.
Thus $j$ divides $k$. For $k=nj$ the ratios $z_{nj}/z^n$ themselves
are stationary under $V$ and analytic in $r$, by the same proof.
The mean $h$ is analytic in $r$ as well. The coefficient bound in
flat.md §1 now gives
$$
                     f(a,t)=\Phi(e^{ijt/q}z(a))
$$
with $\Phi$ analytic and linear part $2\operatorname{Re}$. This proof
requires neither injectivity of $z$ nor absence of zeros of its
Jacobian away from $a_*$. In particular, $d_*$ odd can represent a
map of degree one in absolute value with folds.

The orbit of $a_*$ under $P$ has some length $p_*$ dividing $q$. Use
a local section of this closed magnetic orbit, whose return is
$P^{p_*}$ of order $q_*=q/p_*$. The seam rotates $z$ by $2\pi j/q_*$
under this return. Hence $(j,q_*)=1$. In fact any power acting trivially
on $z$ fixes $a_*$ and a nonzero covector there, so has identity
derivative by finite order and area preservation, and is locally
identity by averaging charts. Analytic continuation then gives the
identity on the full disk. After normalizing the potential period of
this orbit, the waveform agrees with (54) with $q_*$ in place of $q$,
up to the simultaneous constant rescaling of $z,f$. The same argument
in [weak.md §1](weak.md) constructs the analytic weak witness with
strict primitive $|z|^2$. Its pairing with $B$ can vanish on the folds.

In rank two the map is a local diffeomorphism and flat.md §2 gives
$q_*\le3$. In rank one the preserved line gives $q_*\le2$ and the
curvature zeros are simple. The obstructions using a strict sign of
$J_z$ in flat.md §3 are not asserted here on a folded rank-one branch.

There is a useful counting identity. The positive index $j$ is the
same at every isolated zero, including those of degree zero. Indeed
the divisibility argument just given works also for even $d_*$ and
extends the vanishing of every nonmultiple mode to the entire disk
by analyticity. Since $z_j$ itself is nontrivial, $j$ is the global
greatest common divisor of the nonzero frequencies in integer units.
Therefore, for $C$ oriented positively,
$$
                     \frac{j\gamma}{q}=\sum_{a_*}\epsilon(a_*).
                                                                    \tag{63}
$$
In particular, an orbit of length $p_*$ of isolated zeros contributes
a multiple of $p_*$, as $P$ preserves orientation and the modes transform
by rotation. Formula (63) concerns all centres in the disk. It does
not require a centre at a prescribed magnetic axis.

## 5. Global order at most three

In fact $q\le3$ on the **entire** disk, and if $q>1$ the orbit found
above can be chosen at the unique fixed point of $P$. In a supplied
filling this is precisely the prescribed axis. Here is the argument.

If $g=\gcd(j,q)>1$ then $P^{q/g}$ preserves all $f(\cdot,t)$ by the
global frequency divisibility just proved. At a fixed point of this map,
given by Brouwer, there is a nonzero covector $d_D f(\cdot,t_*)$ by (1).
The finite-order argument of solid.md §4 makes $P^{q/g}$ identity, a
contradiction. Thus $\gcd(j,q)=1$.

Let $k=j\gamma/q$ in (63). In the annulus of §2 choose a nearby circle
where $z_j$ is not identically zero, possible by analyticity. It has
angular derivative $i k z_j$ there since $V z_j=-i (j/q) z_j$. Here
$\gamma=-1/\lambda$ is constant on the annulus. Therefore the seam gives
$$
                       k(q\iota)\equiv j\pmod q ,
$$
with $q\iota$ integral. In particular $\gcd(k,q)=1$.

For $q>1$ a nonidentity power of $P$ has exactly one fixed point.
For clarity identify the section with the closed round disk by a
smooth chart. A boundary fixed point would have a derivative with an
invariant tangent line and positive tangential eigenvalue, hence the
identity by finite order and area. This forces the whole map to be
identity as before. Interior fixed points are isolated of index $+1$,
since a nonidentity finite-order orientation-preserving derivative in
two dimensions is conjugate to a nontrivial rotation. The degree of
$a\mapsto a-P^s a$ on the boundary is one for any such power, by the
homotopy $a-\eta P^s a$, $0\le\eta\le1$. The index sum proves
uniqueness. All nontrivial powers consequently have the same fixed
point and every other orbit has length $q$.

All non-fixed orbits of isolated zeros in (63) contribute multiples
of $q$. Since $k$ is prime to $q$, there must be a fixed isolated zero
of degree $\pm1$. Applying §4 to that orbit gives $q\le3$, as claimed.
In particular for $q=3$ this is a regular rank-two centre, so
[weak.md §4](weak.md) applies near the prescribed axis.
