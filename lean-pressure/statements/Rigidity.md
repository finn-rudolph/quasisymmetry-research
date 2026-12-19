# Rigidity of quasisymmetric fillings

**Exact source.** [fc0f10e6, statement](../../knowledge/graph/fc0f10e6.md):

> In the smooth nonvanishing filling of [9bf982ee] allow constant strength on any regular tori. On each remaining torus supply a nonconstant profile in one primitive integral phase of joint Boozer angles, separately if desired. The axis is a circle. One Euclidean rotation group preserves B and all prescribed tori. Strength varies on an inner interval. Every varying torus has helicity ±(1,0) in the positive meridian and zero-linking longitude. Constant profiles admit the same choice. Pressure may be constant throughout. For J = lambda B the multiplier is a smooth flux profile on the regular interval.

See [X186, suggested paper wording](../../swarm/X186/result.md#suggested-paper-wording),
[proof §1](../../swarm/X186/proof.md#1-statement-and-reduction-to-a-regular-torus) and
[review](../../swarm/X186/REVIEW.md#verdicts): the filling scope, the last row of the
verdicts, and the paragraph on the force-free multiplier under
[Relation to the graph](../../swarm/X186/REVIEW.md#relation-to-the-graph). The filling is
that of [9bf982ee](../../knowledge/graph/9bf982ee.md), with the conventions of
[X162, geometry §§1 and 5](../../swarm/X162/geometry.md).

**Theorem.** Let $U,\Gamma,B,p,s,I$ be a [quasisymmetric filling](#quasisymmetric-fillings):
a smooth scalar-pressure equilibrium with nowhere-zero field on a solid torus, whose regular
magnetic tori $S_t$, $t\in I$, fill the complement of a closed magnetic axis $\Gamma$, and
on each torus the strength $|B|$ is either constant or a nonconstant periodic function of one
primitive integral phase of joint Boozer angles. There exist a point $o$, a unit vector $e$
and a radius $r>0$ for which all the following hold.

1. **Circle.** The axis $\Gamma$ is exactly the circle of radius $r$ about $o$ in the plane
   through $o$ normal to $e$.
2. **Rotation.** At every angle $v$ the [rotation](#the-rotation) $T_v$ about the line
   $o+\mathbb R e$ maps $U$ onto itself, satisfies $B(T_vx)=Q_vB(x)$ for every $x\in U$, and
   maps each torus $S_t$, $t\in I$, onto itself, whether its strength is constant or not.
3. **Inner interval.** There is $t_0\in I$ such that the strength is not constant on $S_t$
   for every $t\in I$ with $t\le t_0$.
4. **Helicity where the strength varies.** Let $t\in I$ with $|B|$ not constant on $S_t$.
   With this same circle and line, $S_t$ has a primitive representation in the
   [preferred marking](#windings-and-the-preferred-marking). In every primitive
   representation $(X,M,N,b)$ on $S_t$ the two windings of $W_e$ on the ordered coordinate
   cycles of $X$ are $\pm(M,-N)$, with one overall sign. In every primitive representation
   in the preferred marking, $(M,N)=\pm(1,0)$.
5. **The same phase where the strength is constant.** Let $t\in I$ with $|B|$ constant on
   $S_t$. Then $S_t$ has a joint Boozer chart $X$ in the preferred marking. In it the
   strength is a $2\pi$-periodic function of the first angle alone,
   $|B(X(\theta,\phi))|=b(\theta)$, here a constant one. This is the phase $M\theta-N\phi$
   with $(M,N)=(1,0)$ found on the varying tori.
6. **Force-free multiplier.** For every function $\lambda:U\to\mathbb R$ with
   $\operatorname{curl}B(x)=\lambda(x)B(x)$ for all $x\in U$ there is a smooth
   $L:I\to\mathbb R$ with $\lambda(x)=L(s(x))$ for all $x\in U\setminus\Gamma$.

The point, the vector and the radius are the same in all six conclusions.

## Quasisymmetric fillings

Use oriented Euclidean three-space with the standard inner product and
$e_1\times e_2=e_3$ in the standard basis. A quasisymmetric filling consists of an open set
$U\subset\mathbb R^3$, a subset $\Gamma\subset U$, a vector field $B$, real functions $p$
and $s$, and a set $I\subset\mathbb R$ with the following properties. The first four
paragraphs are those of the angular filling of [9bf982ee](../../knowledge/graph/9bf982ee.md).
Only the last paragraph differs.

**Solid and equilibrium.** The set $U$ is the image of a smooth embedding of
$S^1\times D^2$, where $D^2$ is the open unit disk: there is a smooth map on
$\mathbb R\times D^2$ onto $U$ with invertible differential everywhere, and two inputs have
the same image exactly when their disk coordinates agree and their first coordinates differ
by an integer multiple of $2\pi$. The embedding need not follow the axis or the tori. On
$U$ the field $B$ and the pressure $p$ are smooth and
$$
 B\ne0,\qquad \operatorname{div}B=0,\qquad
 (\operatorname{curl}B)\times B=\nabla p .
$$

**Axis.** The set $\Gamma$ is the image of an embedded closed field line: of a $C^1$ curve
$\gamma:\mathbb R\to\mathbb R^3$ of some period $L>0$, injective on $[0,L)$, with
$\gamma'(u)=B(\gamma(u))$ for every $u$.

**Regular levels.** The set $V=U\setminus\Gamma$ is open. On $V$ the function $s$ is smooth
with
$$
 \nabla s\ne0,\qquad B\cdot\nabla s=0,
$$
and its image $s(V)=I$ is a nonempty open interval, possibly unbounded. For each $t\in I$
the full level $S_t=\{x\in V:s(x)=t\}$ is compact and connected, and any two points of $S_t$
have equal pressure. Each $S_t$ is then an embedded torus, since it is a compact connected
regular level carrying the nowhere-zero tangent field $B$. Pressure can repeat between tori
and can be constant on bands or on all of $U$.

**The label increases outwards.** For every $t\in I$ the set
$$
 D_t=\Gamma\cup\{x\in V:s(x)\le t\}
$$
is compact and contains a neighborhood of $\Gamma$. Every open set containing $\Gamma$
contains some $D_t$, hence all smaller ones. No extension of $s$ to the axis is required.

**Strength on each torus.** For each $t\in I$ at least one of the following holds.

* *Constant strength.* $|B(x)|=|B(y)|$ for all $x,y\in S_t$.
* *Primitive representation.* There are a [joint Boozer chart](#joint-boozer-charts) $X$ of
  $S_t$, integers $M,N$ with $\gcd(|M|,|N|)=1$ and a nonconstant $2\pi$-periodic function
  $b:\mathbb R\to\mathbb R$ with
  $$
   |B(X(\theta,\phi))|=b(M\theta-N\phi)\qquad\text{for all }(\theta,\phi)\in\mathbb R^2 .
  $$

A chart maps onto $S_t$, so the two cases exclude each other. Call $S_t$ a torus of
*constant strength* in the first case and a *varying* torus otherwise. The chart, the pair
and the function can be chosen separately on each varying torus. The period of $b$ need not
be least. Closed magnetic lines and a phase constant along magnetic lines are allowed.
Nothing is assumed about the set of $t$ with $S_t$ of constant strength: it may have
interior, accumulate, and need not be discrete. No chart is assumed on a torus of constant
strength.

## Joint Boozer charts

On $S_t$ a chart is a $C^1$ map $X:\mathbb R^2\to\mathbb R^3$ with image exactly $S_t$,
with independent partial derivatives everywhere and
$$
 X(u)=X(v)\quad\Longleftrightarrow\quad u-v\in(2\pi\mathbb Z)^2 .
$$
Write $u=(\theta,\phi)$ and $X_i=\partial_iX$ for $i=\theta,\phi$. In a *joint Boozer
chart* both pairs of coefficients
$$
 b_i=B(X)\cdot X_i,\qquad
 c_i=\frac{\nabla s(X)\cdot(B(X)\times X_i)}{|\nabla s(X)|^2}
$$
are constant in both angles. The first pair says that the angles are covariant Boozer
angles, the second that they are contravariant ones for the label $s$: its sign and size
correspond to inserting $B$ into the first slot of the oriented area form of the torus
divided by $|\nabla s|$.

## The rotation

For a point $o$, a unit vector $e$ and $v\in\mathbb R$ form the linear and spatial rotations
$$
 Q_vy=(\cos v)\,y+(\sin v)\,(e\times y)+(1-\cos v)(y\cdot e)\,e,
 \qquad T_vx=o+Q_v(x-o).
$$
Conclusion 1 says $\Gamma=\{x:(x-o)\cdot e=0,\ |x-o|=r\}$, and conclusion 2 says
$$
 T_v(U)=U,\qquad B(T_vx)=Q_vB(x)\quad(x\in U),\qquad T_v(S_t)=S_t\quad(t\in I)
$$
for every real $v$.

## Windings and the preferred marking

For a continuous planar loop $h$ on $[0,2\pi]$ with $h(2\pi)=h(0)$ that avoids the origin,
its winding is the integer $k$ for which a continuous real argument $a$ satisfies
$$
 h(u)=\rho(u)(\cos a(u),\sin a(u)),\qquad \rho(u)>0,\qquad a(2\pi)-a(0)=2\pi k .
$$
For a planar map $w$ and a chart $X$ on $S_t$, the *winding pair* consists of the windings
of $w$ along $u\mapsto X(u,0)$ and along $u\mapsto X(0,u)$, in this order.

For a unit normal $f=\pm e$ of the circle put $y=x-o$ and
$$
 W_f(x)=\big(|y-(y\cdot f)f|-r,\ y\cdot f\big).
$$
This vanishes exactly on $\Gamma$. The windings *about the core* in conclusion 4 are those
of $W_e$. Reversing $e$ negates both.

For the *preferred marking* orient the core by $B$: choose $f$ from the two normals and a
unit vector $d\perp f$ with $B(o+rd)\cdot(f\times d)>0$. The azimuthal projection is
$$
 Z_{f,d}(x)=\big(y\cdot d,\ y\cdot(f\times d)\big).
$$
A chart $X$ has the preferred marking if for such a choice its winding pairs are
$$
 W_f:\ (-1,0),\qquad Z_{f,d}:\ (0,1).
$$
Thus the first angle runs once around the positive meridian and makes no turn about the
rotation line. The second runs along a longitude that does not link the core and turns once
about the line in the direction of the field on the core.

## Scope

* **Relation to [44](PressureRigidity.md).** An angular filling is a quasisymmetric filling
  in which every torus is varying. For it, conclusions 1, 2, 4 and 6 are the conclusions of
  44, conclusion 3 holds with any $t_0$ and conclusion 5 is empty. Tori of constant strength
  are the new case. On them no primitive representation exists, so conclusion 4 is not
  asserted and the data single out no line: every primitive pair $(M,N)$ represents a
  constant profile in every joint chart. Conclusion 5 states what remains, the existence of
  joint angles in the preferred marking, in which the constant profile is in particular a
  function of the phase with $(M,N)=(1,0)$.
* **The paper wording.** X186 words the hypothesis as: on each torus $|B|$ is a periodic
  function, possibly constant, of a primitive integral phase in a joint Boozer chart. This
  implies the hypothesis above: if the function is constant then so is the strength on the
  torus, and otherwise it is a primitive representation. The hypothesis above asks for no
  chart on the tori of constant strength. The proof of X186 constructs the joint angles on
  every regular torus from the equilibrium equations.
* **What is not claimed.** The theorem does not assert that a quasisymmetric filling with a
  torus of constant strength exists. By conclusion 3 the tori of constant strength stay away
  from the axis.

## Witnesses

The hypotheses are met by the three fillings used for 41–44. In cylindrical coordinates
$(R,\varphi,z)$ put $q=R^2$.

* **Resonant.** $s=(q-1)^2+qz^2$, $U=\{s<1/4\}$, $\Gamma=\{q=1,\ z=0\}$, $I=(0,1/4)$,
  $B=e_\varphi/R$ and $p=p_0$ for any real $p_0$. The curl vanishes on $U$. Conclusions 1
  and 2 hold with $(o,e,r)=(0,e_z,1)$, and every torus has a joint Boozer chart in the
  preferred marking in which $|B|$ is a periodic function of the first angle.
* **Varying pressure.** The same $s,U,\Gamma,I$ with
  $B=-2Rz\,e_R+e_\varphi/R+(4(q-1)+2z^2)e_z$ and $p=p_0-10s$. Here $\nabla p\ne0$ on
  $U\setminus\Gamma$.
* **Force-free.** There is a quasisymmetric filling with $p=0$ and
  $\operatorname{curl}B=\lambda B$ on $U$, with $\lambda$ nowhere zero and taking different
  values at two points off the axis. It is the
  [example of 43](ForceFreeProfile.md#witnesses).

In the first two fillings every torus is varying. They are angular fillings, and so is the
filling that proves the third item. No witness has a torus of constant strength. The
alternative of constant strength is therefore not shown to occur in any filling.
