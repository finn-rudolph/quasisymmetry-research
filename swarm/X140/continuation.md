# From selected tori to a normalized pair

X140, R21. Written proofs, CLAIM pending review. The question and the final implications are in
[result.md](result.md). The source of the proposed route is [S5, shell section](../../rounds/R21/strategy/strategy.tex).
Here the witness is recovered from one fixed potential section. The maximum principle removes
its radial component. No normal derivative of an isolated torus's QS equation is prescribed.

## 1. Geometry and the meaning of a selected leaf

Use a connected smooth vacuum filling as in the brief. Write $\rho$ for the original label,
$\rho=0$ on the closed embedded field line $\Gamma$. We use the usual meaning of nested tori
filling the punctured tube. The inner solids are compact up to each regular boundary,
the tori shrink to $\Gamma$, and $d\rho\ne0$ on the positive levels. In particular any two
positive levels bound a product by the flow of $\nabla\rho/|\nabla\rho|^2$. We need only smooth
leaves and a smooth submersion on this punctured region for most of the proof. When a
**definite label** is assumed, some smooth first integral defining the same leaves near the
core has a critical minimum on $\Gamma$ with positive definite normal Hessian, after changing
sign and adding a constant if needed. The original label itself can be flat. All smoothness
here means $C^\infty$. The field $B$ is nonzero, curl free and divergence free, hence
real analytic by local harmonicity.

Fix a compact inner solid containing the leaves in question in its interior. Arguments on its
open interior suffice. The axis generates its fundamental group. Indeed, a small ordinary
tubular neighbourhood of the axis contains a smaller inner solid whose inclusion into the
fixed solid is a homotopy equivalence by the product collars. Thus the axis generates, and
its period for $B^\flat$ is positive in the field orientation, so the group is infinite
cyclic. The boundary torus maps onto this group, by pushing the axis slightly off itself
and then out through the product. The same argument works for every regular torus.

Scale $B$ by a positive constant to give $B^\flat$ period $2\pi$ on the oriented axis. Set
$$
 B^\flat=d\chi,\quad F=|B|^2,\quad G=B(F),\qquad Y=B/F.
$$
The potential $\chi$ is circle valued. The $Y$-flow increases $\chi$ at rate one and
preserves all the compact tori, so it exists for all time here. It trivializes the
submersion to the potential circle on arcs, also on each boundary. The section
$D=\{\chi=0\}$ is a disk with the axis meeting it once at a point $o$. Indeed the map to
the potential circle induces an isomorphism on fundamental groups, so the fibre is
connected and simply connected by the fibration sequence. Its boundary is one circle by
surjectivity on the boundary, giving the disk by the classification of compact surfaces.
On each positive level the same argument gives one section circle enclosing $o$. Denote
these circles by $C_s$ with the action coordinate below.

Use $Y$-flow coordinates $(a,t)$ from $D$ on the cover, with $t=\chi$, and write
$f(a,t)=F$. The return $P$ to $D$ and $f$ are analytic in the original charts. With $dV$
Euclidean volume and $\omega=\iota_B dV|_D$, we have
$$
 B=f\partial_t,\qquad FdV=dt\wedge\omega,\qquad P^*\omega=\omega,
 \qquad f(a,t+2\pi)=f(Pa,t).                                      \tag{1}
$$
In fact $\iota_B dV$ is closed and annihilates $Y$, hence is preserved by its flow.
At **every** disk point there is a time $t_*$ with $d_D f(a,t_*)\ne0$. Otherwise
$\nabla F$ is parallel to $B$ along the entire orbit, since the transported section is
orthogonal to $B$. But $D_B B=\nabla F/2$ in vacuum, so this orbit would be straight.
Its speed in potential time is bounded below on the compact invariant set, impossible.

Take for $s$ the enclosed $\omega$-area divided by $2\pi$. On the regular annulus choose
$\theta$ modulo $2\pi$ with $\omega=ds\wedge d\theta$. To construct it, use a smooth
product chart with angle $v$ and write $\omega=h(\rho,v)d\rho\wedge dv$, $h>0$.
Then $ds/d\rho$ is the angular mean of $h$, and integrate $\partial_v\theta=h/(ds/d\rho)$.
Preservation of $s,\omega$ implies
$$
 P(s,\theta)=(s,\theta+2\pi\iota(s))
$$
with a smooth real lift on the regular interval.

On a fixed torus the angles
$$
 \vartheta=\theta+\iota(s)t,\qquad \varphi=t
$$
descend by (1). They are Boozer angles for this marking. More explicitly, the standard
surface coframe is $B^\flat$ and $c=\iota_B(dA/|\nabla s|)$ with $dA$ the surface area
oriented by $\nabla s$. Here $dA/|\nabla s|=d\theta\wedge dt/F$ on the torus, so the
forms are $dt,-d\theta$, both constant in the displayed angles. Conversely in Boozer
angles the covariant angular coefficients of $B$ are constant on the leaf, and so are
the contravariant coefficients multiplied by the volume Jacobian, giving exactly these
two constant forms. Rescaling the label only multiplies the second form by a leaf
constant. Thus any two such angle systems are related on that torus by a constant
invertible integral change of basis and an origin shift, also on a rational torus.
Straightening the field alone would not suffice for this assertion.

Call a QS leaf **selected**. In this transported marking its nonconstant $F$ is a profile
of $M\theta+(M\iota-N)t$, since $F$ and $|B|$ determine one another. There are three
possibilities.
* For $M=0$ we have $f_\theta=0$.
* For $M\ne0$, putting $\lambda=N/M-\iota(s)$ gives
  $f_t+\lambda f_\theta=0$ for every $t$ on its circle. If $\lambda=0$, then $G=0$
  everywhere on this leaf. This resonance is allowed by the angular definition.
* For $M\ne0$ and $\lambda\ne0$, call the leaf transverse. The vector
  $u_s=\partial_t+\lambda\partial_\theta$ on the leaf commutes with $\partial_t$ and
  annihilates both $F$ and $G=f f_t$. Its pairing with $B$ is one.

### Smooth action coordinates for a definite label

This paragraph is needed for the precise formulation in terms of $\iota(0)$, and also
identifies a definite action. On $D$ take oriented Morse coordinates $z=(z_1,z_2)$ for
the definite label, so its circles are $|z|=r$. Write $\omega=h(z)\,dz_1\wedge dz_2$,
$h>0$, and $\bar h(r)$ for its rotation average. The function $g=h/\bar h-1$ is smooth
with zero angular average. For $R_v$ rotation by $v$, the smooth function
$$
 p(z)=\frac1{2\pi}\int_0^{2\pi}(v-\pi)g(R_v z)\,dv
$$
has angular derivative $g$, by integration by parts. Change angle by adding $p$ and
radius to $\sqrt{2s}$, $s=\int_0^r h_{\rm av}(v)v\,dv$, where $h_{\rm av}=\bar h$.
This is a smooth Cartesian change at zero. Indeed $2s/r^2=2\int_0^1\bar h(ur)u\,du$
is smooth positive and radial. Thus the Cartesian change of variables has derivative
at zero an invertible similarity. This gives $\omega=ds\wedge d\theta$ including a smooth Cartesian polar
model there. The angle origin can be matched to any exterior action chart by a smooth
shift depending on $s$ on an overlap.

The smooth return now commutes with ordinary rotations and preserves radius. Its value
on $(r,0)$ divided by the signed $r$ is smooth and even, since the numerator is smooth
and odd. An even smooth function of $r$ is smooth from the right in $r^2$ to all
orders. This follows by repeatedly applying $(2r)^{-1}\partial_r$, which takes smooth
even functions to smooth even functions by division of an odd function by $r$.
Thus $\iota(s)$ has a smooth lift to zero. The action $s$, transported by (1), has
definite transverse Hessian along the entire axis.

## 2. What continues and what does not require differentiating a selected leaf

Each of the following is a uniqueness set for real analytic functions on $D$.

1. A nonempty open annulus.
2. Infinitely many distinct $C_{s_n}$ approaching an interior regular circle.
3. Infinitely many $C_{s_n}$ shrinking to $o$.

For 2, a smooth function vanishing on the sequence has every radial derivative zero
along the limiting circle, by one-variable Taylor expansion or Rolle's theorem. Taking
angle derivatives there gives the whole zero jet in the smooth chart, hence also in
the analytic chart. For 3, every small ray from $o$ in analytic coordinates meets
each sufficiently small surrounding circle. Restriction to the ray shows that every
homogeneous Taylor polynomial vanishes in every direction. This also proves that
**smooth** functions vanishing on such a sequence are flat at $o$. Analyticity then
gives the uniqueness in all three cases. The arguments apply to coefficients of tensors
and at each fixed time. They give no continuation at a missing outer edge.

For an interval use the corresponding open annulus when the type above is fixed,
or take any sequence inside it approaching an interior radius. For an accumulating
sequence pass to a subsequence of one type. In particular no uniform frequency bound
or limiting choice of $(M,N)$ is necessary. Resonance on a uniqueness set gives
$G\equiv0$. This yields the azimuthal field by [the closed-orbit argument](moment.md#6-the-resonant-filling)
or by C7 [edee85c6] with a closed field line.

For $M=0$, all analytic disk forms
$d_D f(\cdot,t_1)\wedge d_D f(\cdot,t_2)$ vanish on the set, hence everywhere.
The differentials therefore have a common kernel line at every point by the
nonvanishing observation after (1). The line is continuous since locally a single
nonzero differential gives it. It is tangent to a selected circle. This is
impossible on the disk it bounds. In a smooth identification with a round disk, the
line lifts to a continuous unit vector field by simple connectivity, whose boundary
degree would be one by tangency and zero by extension. This works for both return
types and uses no regularity at the centre of the foliation.

### Analytic numerator for transverse leaves

Put
$$
 X=\nabla F\times\nabla G,\qquad W=B\cdot X.
$$
On any transverse selected torus, $X=Wu_s$ pointwise, by the two annihilations and
$B\cdot u_s=1$, including where $X=0$. Also $W$ is nonzero somewhere on that torus.
To see this, let $p$ maximize $F$ there. On the enclosed solid, $\Delta F=2|DB|^2\ge0$.
The strong maximum principle and Hopf boundary lemma give positive outward derivative
at every such $p$ since $F$ is nonconstant. If $W$ vanished on the entire torus,
$X=0$ there and, near each maximizer on it, $dG=\ell\,dF$ as ambient covectors for a
smooth $\ell$, since $dF\ne0$. Along the $B$-line on the torus, $B(G)=\ell G$ with
initial $G=0$. Thus $F$ remains maximal there locally, and also under $u_s$. These
two directions span the torus, so its maximum set is open as well as closed, a
contradiction. This is a one-leaf version of the maximum argument of X10.

Choose the section origin in potential time through one point with $W\ne0$.
For $X$ expressed on the cover, its $t$ component is $W$. Denote its disk component
at $t=0$ by $N_0$ and $W(\cdot,0)$ by $W_0$. These are analytic, $W_0\not\equiv0$.
Set $V=N_0/W_0$ wherever defined. On each selected circle
$N_0=\lambda W_0\partial_\theta$. Consequently the following identities hold
**everywhere** on the disk, by uniqueness, for all fixed real $t$ and integers $k$.
$$
 W_0 f_t+N_0(f)=0,\qquad
 W_0(P^k a)D P^k_a N_0(a)=W_0(a)N_0(P^k a).                      \tag{2}
$$
The second uses $D P^k\partial_\theta=\partial_\theta$ on each circle.
In particular the return identity for $V$ holds whenever the two endpoint
denominators are nonzero. No assumption at intermediate iterates is involved.
Where $W_0\ne0$, $\partial_t+V$ annihilates $f$ and $f f_t$ by (2) and time
independence, so $X=W(\partial_t+V)$ wherever this field is defined.

## 3. Dense irrational radii

Assume the radii with irrational $\iota$ are dense in the regular interval. Call a
radius bad when $W_0$ vanishes on the whole circle. Such radii are isolated on regular
annuli by §2. In fact they cannot accumulate at $o$ either. On any other circle use
only its open patches where $W_0\ne0$.

At an irrational such radius write $V=A\partial_s+D\partial_\theta$ in these
patches. The second identity in (2) says the values after $k$ iterates are
$A,D+2\pi k\iota' A$ at any endpoints in the patches. From a given point arbitrarily
large positive $k$ return arbitrarily close to it inside its patch. Boundedness near
the point forces $\iota'A=0$. By density of this orbit, both components are then
constant on the union of all the patches of that circle. At any other nonbad radius,
two points with nonzero denominator stay in such patches on nearby radii. Approach
by irrational radii and use continuity. The two components thus depend smoothly
only on $s$ off the bad radii, by evaluation on local nonzero patches.

Extend those components to the **whole** nonbad annuli by these functions of $s$.
Equation (2) gives $f_t+A f_s+D f_\theta=0$ everywhere there by density of
$W_0\ne0$ in the disk. At a maximum of $F$ on any such torus the two tangential
partials vanish, while the outward partial $f_s$ is positive by Hopf as above.
Indeed the leaf has nonconstant strength, since a constant leaf would have $G=0$
on it, both differentials normal and $W=0$ there. Thus $A=0$. This argument avoids
continuing a radial derivative of the original surface data.

Write $D=\lambda(s)$. The transport identity gives
$f(s,\theta,t)=f(s,\theta-\lambda(s)t,0)$. The initial angular function is
nonconstant for every such $s$, by the preceding paragraph. The seam in (1) says
it is invariant under the shift $2\pi(\lambda+\iota)$, so $\lambda+\iota$ is
rational. It is continuous and hence constant on each nonbad interval.

At an isolated bad circle $s_0$ choose an angle for which $W_0(s,\theta)$ has
finite order in $s-s_0$. If there were none, every $\partial_s^j W_0$ would
vanish on the entire circle, hence all mixed derivatives there would vanish.
That would contradict analyticity in the original charts. On the chosen ray
$N_0^\theta=\lambda W_0$ on both sides, including zeros by continuity. The
one-sided limits of $\lambda$ are finite since they are constants minus $\iota$.
At the first nonzero Taylor order of $W_0$ the coefficient of $N_0^\theta$ is
therefore that of $W_0$ times either limit, so the two limits agree. This gives
one rational number $c$ with
$$
 V=(c-\iota(s))\partial_\theta,\qquad N_0=W_0 V,\qquad
 f_t+V f=0                                                       \tag{3}
$$
smoothly on the punctured disk. It also gives the actual ratio $N/M=c$ on each
transverse selected leaf in the same marking, even a bad one, by comparing the
two transport equations and using nonconstancy. In particular no choice of
different ratios on a sequence can evade this recovery.

### Extension at the centre

For a definite label, (3) is smooth at $o$ since $\partial_\theta$ is the infinitesimal
rotation in the smooth Cartesian chart of §1. More generally, there is an **analytic**
extension even without a definite label. On the punctured disk $V$ is smooth and
$\operatorname{div}_\omega V=0$ by (3). Take $x=f(\cdot,t_*)-f(o,t_*)$ near $o$ using
§1, and complete it to analytic coordinates $x,y$ about $o$ with $\omega=dx\wedge dy$
by integrating an analytic positive density in the second variable. Then
$$
 V^x=-f_t(\cdot,t_*),\qquad \partial_y V^y=-\partial_x V^x .
$$
The first component is analytic. In a coordinate rectangle choose a line $y=y_0\ne0$
on which $W_0$ is not identically zero. On it $V^y$ is a smooth quotient of analytic
functions, hence analytic near $x=0$ by one-variable Taylor division. Integrating
the displayed second equation from that line gives an analytic function near the
centre, agreeing with $V^y$ first for $x\ne0$, then on the punctured rectangle by
continuity. The same argument works on regular circles. The extended field vanishes
at $o$, since its local flow preserves arbitrarily small enclosing circles and hence
fixes their limiting point.

The field $u=\partial_t+V$ now descends by (1),(2). It satisfies
$$
 B\cdot u=1,\qquad uF=0,\qquad [u,B]=0,\qquad \operatorname{div}u=0,
 \qquad (B\times u)^\flat=\iota_V\omega=d\Psi .                    \tag{4}
$$
Indeed it preserves $dt\wedge\omega$ and $F$, so preserves physical volume, and
commutes with $f\partial_t$. The primitive on the disk exists by zero divergence,
is constant on each circle, and descends by $P$-invariance and time independence.
It is analytic locally and on the regular annulus satisfies
$d\Psi=-(c-\iota(s))ds$. The axis is a field line with $u$ parallel to $B$, giving
exactly a pair in [N](../../lean/statements/N.md). In the transverse case $\Psi$
has a strict transverse extremum. Its germ is nonconstant, as otherwise $G$ would
vanish on an open set and hence on every selected leaf. Along a radial segment
where its leading homogeneous term is nonzero, $\Psi-\Psi(o)$ has a strict sign
near $o$. Every sufficiently small enclosing circle meets the segment and is
a level of $\Psi$.

One also gets the precise integer assertion. The map $Q=P\circ\exp(2\pi V)$ on
the disk is rotation by $2\pi c$ on the regular circles. Thus it has finite order,
preserves $\omega$, fixes $o$, and preserves each $f(\cdot,t)$ by (1),(3).
Its derivative at $o$ has determinant one, finite order and a fixed nonzero
covector by §1, hence is the identity. A finite-order map fixing a point with
identity derivative is locally the identity. For example average the coordinate
chart centred there over its finite iterates, obtaining an invariant chart with
invertible derivative. Hence $c\in\mathbb Z$ and $|M|=1$, and $P=\exp(-2\pi V)$.
For a definite label, $c-\iota(0)\ne0$ would make the transverse Hessian of
$\Psi$ definite, contrary to (N) [a221f893]. Thus $\iota(0)=c$. Now
[the integer theorem](moment.md) applies. For an arbitrary degenerate label the
reduction continues in [degenerate.md](degenerate.md).

## 4. The other return type and the divergence needed there

If the irrational radii are not dense, a nonempty regular interval has only rational
$\iota$. By continuity $\iota$ is constant rational there. Some $P^q$ with $q>0$
is the identity on that annulus and hence on the whole disk by analyticity. For
this type we also use the following analytic identity in the transverse case.
$$
 E_0:=W_0\operatorname{div}_\omega N_0-N_0(W_0)=0 .                \tag{5}
$$
On a shell of selected circles it follows directly from the angular expression for
$N_0$. For accumulation we justify the missing derivative carefully. Let $\sigma$
be any smooth defining label on a regular annulus, or one extending smoothly to
the centre when treating accumulation there. Write $A_0=N_0(\sigma)$. On each
selected circle
$$
                  W_0\,d A_0=E_0\,d\sigma .                      \tag{6}
$$
Indeed, $N_0^s=0$, $N_0^\theta=\lambda W_0$ there, and their **tangential**
derivatives have the same relations. Since $\omega=ds\wedge d\theta$, one gets
$E_0=W_0\partial_s N_0^s$ there. Also $d A_0=\sigma'(s)\partial_s N_0^s\,ds$ there.
No derivative of $\lambda$ is used.

On an interior sequence $A_0$ is flat along the limit by §2. The smooth difference
in (6) is also flat there. Thus $E_0\,d\sigma$ is flat, and $d\sigma\ne0$ at the
limit gives (5) by analyticity. On a sequence shrinking to $o$ the same two
flatness statements hold at $o$ by rays. If **some** smooth defining label
$\sigma$ has a nonzero finite-order jet after subtracting its central value, one
component of $d\sigma$ has nonzero Taylor series. A product of two nonzero formal
series cannot vanish, so again $E_0$ is flat and (5) follows. This includes every
definite label. The argument at a regular limit has no core hypothesis.

Consequently $V=N_0/W_0$ is divergence free where defined for periodic return as
well. No assertion of smooth extension of that quotient throughout the periodic
disk is needed. See [periodic.md](periodic.md).
