# Rigidity of quasisymmetric equilibria with nested flux surfaces

**Exact source.** The user's paper, Theorem `thm:main` with its definitions, as excerpted in
[`swarm/M274/paper_main.tex`](../../swarm/M274/paper_main.tex) (commit ac2ac2b of the paper):

> Let $U \subset \mathbb R^3$ be a solid torus. [Footnote: A *solid torus* is the image of a
> smooth embedding $S^1 \times D^2 \to \mathbb R^3$, where $S^1$ is the circle and $D^2$ the
> open unit disk.] The ideal MHD equilibrium equations on $U$ are
> $(\nabla \times B) \times B = \nabla p$, $\nabla \cdot B = 0$ in $U$. […]
> The magnetic axis $\Gamma \subset U$ is a closed field line of $B$. […]
>
> **Theorem.** Let $B \in C^\infty(U; \mathbb R^3)$ and $p \in C^\infty(U)$ solve the ideal
> MHD equilibrium equations. If $B$ has nested flux surfaces and is quasisymmetric, then
> $\Gamma$ is a circle and the rotation around its center preserves $B$ and every flux
> surface.
>
> A *regular flux surface label* is a bounded, smooth function
> $s : U \setminus \Gamma \to (0, \infty)$ such that (1) $B \cdot \nabla s = 0$ in $U$,
> (2) $\nabla s \ne 0$ in $U \setminus \Gamma$, (3) every level set of $s$ is an embedded
> torus surrounding $\Gamma$, (4) these tori shrink to $\Gamma$ as $s \to 0$. We say that $B$
> has *nested flux surfaces* if there exists a regular flux surface label for $B$.
>
> Let $S_s$ be a flux surface and define the 1-forms
> $\beta := B \cdot dx\,|_{S_s}$,
> $\gamma := \frac{\nabla s \times B}{|\nabla s|^2} \cdot dx\,|_{S_s}$.
>
> **Definition (Boozer angles).** A $C^1$-diffeomorphism
> $(\vartheta, \varphi) : S_s \to \mathbb T^2$ is a system of Boozer angles on $S_s$ if
> $\beta = I \, d\vartheta + G \, d\varphi$ and $\gamma = O \, d\varphi - R \, d\vartheta$
> for some constants $I, G, O, R \in \mathbb R$.
>
> **Definition (Quasisymmetry).** Assume that $(\vartheta, \varphi)$ are Boozer angles on
> $S_s$. The field $B$ is *quasisymmetric* on $S_s$ if there are coprime integers $M, N$ and
> a smooth, $2\pi$-periodic function $b$ such that
> $|B(s, \vartheta, \varphi)| = b(M\vartheta - N\varphi)$ on $S_s$. We say $B$ is
> quasisymmetric on $U$ if $B$ is quasisymmetric on every flux surface.
>
> […] $M, N$ and the Boozer angles may be chosen independently on each flux surface. Even
> isodynamic surfaces are allowed, on which the helicity is undetermined. […] To distinguish
> toroidal and poloidal directions, we adopt the convention that $\vartheta$ is a meridian of
> $S_s$ and $\varphi$ is a longitude of $S_s$, and curves of constant $\vartheta$ have zero
> linking number with the magnetic axis.

The statement below takes the shape of this theorem, not its wording. By the user's decision
of 19 Dec 2026 it also assumes that $B$ is nowhere zero on $U$, which the excerpt does not
state. Conclusions 3 to 6 are added from the accepted extension
[fc0f10e6](../../knowledge/graph/fc0f10e6.md), which gives all six conclusions with leafwise
pressure explicitly assumed; this pressure property follows here from the chart equations.
See [Relation to what was proved](#relation-to-what-was-proved).

**Theorem.** Let $U,\Gamma,B,p,s$ be a [quasisymmetric filling](#quasisymmetric-fillings):
a smooth scalar-pressure equilibrium with nowhere-zero field on a solid torus $U$ with a
closed field line $\Gamma$ as axis and a regular flux label $s$ on $U\setminus\Gamma$,
such that $B$ is
[quasisymmetric](#quasisymmetry-on-a-flux-surface) on every flux surface $S_t$: in some
Boozer angles $(\theta,\phi)$ of $S_t$ the strength is $|B|=b(M\theta-N\phi)$ for a coprime
pair of integers $M,N$ and a smooth $2\pi$-periodic function $b$, which may be constant.
There exist a point $o$, a unit vector $e$ and a radius $r>0$ for which all the following
hold. Here $t$ ranges over the values $s(U\setminus\Gamma)$ of the label.

1. **Circle.** The axis $\Gamma$ is exactly the circle of radius $r$ about $o$ in the plane
   through $o$ normal to $e$.
2. **Rotation.** At every angle $v$ the [rotation](#the-rotation) $T_v$ about the line
   $o+\mathbb R e$ maps $U$ onto itself, satisfies $B(T_vx)=Q_vB(x)$ for every $x\in U$, and
   maps each flux surface $S_t$ onto itself.
3. **Inner interval.** There is a value $t_0$ of the label such that the strength is not
   constant on $S_t$ for every value $t\le t_0$.
4. **Helicity where the strength varies.** Let $|B|$ be not constant on $S_t$. With this
   same circle and line, $S_t$ has a [primitive representation](#primitive-representations)
   in the [preferred marking](#windings-and-the-preferred-marking). In every primitive
   representation $(X,M,N,b)$ on $S_t$ the two windings of $W_e$ on the ordered coordinate
   cycles of $X$ are $\pm(M,-N)$, with one overall sign. In every primitive representation
   in the preferred marking, $(M,N)=\pm(1,0)$.
5. **The same phase where the strength is constant.** Let $|B|$ be constant on $S_t$. Then
   $S_t$ has Boozer angles $X$ in the preferred marking. In them the strength is a
   $2\pi$-periodic function of the first angle alone, $|B(X(\theta,\phi))|=b(\theta)$, here
   a constant one.
6. **Force-free multiplier.** For every function $\lambda:U\to\mathbb R$ with
   $\operatorname{curl}B(x)=\lambda(x)B(x)$ for all $x\in U$ there is a smooth function $L$
   on $s(U\setminus\Gamma)$ with $\lambda(x)=L(s(x))$ for all $x\in U\setminus\Gamma$.

The point, the vector and the radius are the same in all six conclusions. Conclusions 1 and
2 are the conclusion of the source.

## Quasisymmetric fillings

Use oriented Euclidean three-space with the standard inner product and
$e_1\times e_2=e_3$ in the standard basis. A quasisymmetric filling consists of a set
$U\subset\mathbb R^3$, a subset $\Gamma\subset U$, a vector field $B$ and real functions $p$
and $s$ with the following six properties. Write $V=U\setminus\Gamma$.

**Solid torus.** The set $U$ is the image of a smooth embedding of $S^1\times D^2$, where
$D^2$ is the open unit disk: there is a smooth map on $\mathbb R\times D^2$ onto $U$ with
invertible differential everywhere, and two inputs have the same image exactly when their
disk coordinates agree and their first coordinates differ by an integer multiple of $2\pi$.
The embedding need not follow the axis or the flux surfaces.

**Equilibrium.** The set $U$ is open, and on $U$ the field $B$ and the pressure $p$ are
smooth with
$$
 \operatorname{div}B=0,\qquad (\operatorname{curl}B)\times B=\nabla p .
$$
The pressure is not assumed constant on the flux surfaces.

**Nonzero field.** $B(x)\ne0$ for every $x\in U$.

**Axis.** The set $\Gamma$ is the image of a closed field line that is not a point: of a
$C^1$ curve $\gamma:\mathbb R\to\mathbb R^3$ of some period $L>0$, injective on $[0,L)$,
with $\gamma'(u)=B(\gamma(u))\ne0$ for every $u$. In particular $B\ne0$ on $\Gamma$.

**Regular flux label.** On $V$ the function $s$ is smooth, positive and bounded above, with
$$
 \nabla s\ne0,\qquad B\cdot\nabla s=0\qquad\text{on }V .
$$
For a value $t\in s(V)$ the *flux surface* is the full level $S_t=\{x\in V:s(x)=t\}$. Each
flux surface is compact and connected. It surrounds the axis in the following sense: the set
$$
 D_t=\Gamma\cup\{x\in V:s(x)\le t\}
$$
is compact and contains a neighbourhood of $\Gamma$. The flux surfaces shrink to the axis as
$s\to0$: the label takes values below every $\varepsilon>0$, and for every open set
$W\supset\Gamma$ there is $\varepsilon>0$ such that every $x\in V$ with $s(x)<\varepsilon$
lies in $W$. No extension of $s$ to the axis is required.

**Quasisymmetry.** For every value $t\in s(V)$ the field is
[quasisymmetric on $S_t$](#quasisymmetry-on-a-flux-surface).

Each flux surface is a compact regular level of a smooth function, hence a smooth embedded
surface, and the Boozer angles of the last property identify it with the torus. So every
flux surface of a quasisymmetric filling is an embedded torus.

## Boozer angles

On a flux surface $S_t$, a system of *Boozer angles* is given by its inverse, lifted to the
plane: a $C^1$ map $X:\mathbb R^2\to\mathbb R^3$ with image exactly $S_t$, with independent
partial derivatives everywhere and
$$
 X(u)=X(v)\quad\Longleftrightarrow\quad u-v\in(2\pi\mathbb Z)^2 ,
$$
such that, writing $u=(\theta,\phi)$ and $X_i=\partial_iX$ for $i=\theta,\phi$, the four
functions
$$
 b_i=B(X)\cdot X_i,\qquad
 c_i=\frac{\nabla s(X)\cdot(B(X)\times X_i)}{|\nabla s(X)|^2}
$$
are constant in both angles. With the 1-forms $\beta=B\cdot dx$ and
$\gamma=|\nabla s|^{-2}(\nabla s\times B)\cdot dx$ on $S_t$, these are
$b_i=\beta(X_i)$ and $c_i=\gamma(X_i)$, so that
$$
 \beta=b_\theta\,d\theta+b_\phi\,d\phi,\qquad \gamma=c_\theta\,d\theta+c_\phi\,d\phi .
$$
In the notation of the source, $I=b_\theta$, $G=b_\phi$, $R=-c_\theta$ and $O=c_\phi$. No
condition is put on which of the two angles is a meridian or a longitude.

## Quasisymmetry on a flux surface

The field is *quasisymmetric on $S_t$* if there are Boozer angles $X$ on $S_t$, integers
$M,N$ with $\gcd(|M|,|N|)=1$ and a smooth $2\pi$-periodic function $b:\mathbb R\to\mathbb R$
with
$$
 |B(X(\theta,\phi))|=b(M\theta-N\phi)\qquad\text{for all }(\theta,\phi)\in\mathbb R^2 .
$$
This is one notion for every flux surface. The function $b$ may be constant, so surfaces of
constant strength are included, and then every coprime pair serves. The angles, the pair and
the function are chosen separately on each surface, with no dependence on $t$ assumed. The
period of $b$ need not be least. Closed field lines and a phase constant along field lines
are allowed.

## Primitive representations

Conclusion 4 quantifies over a literally wider class than the hypothesis. A *primitive
representation*
on $S_t$ consists of Boozer angles $X$ on $S_t$, integers $M,N$ with $\gcd(|M|,|N|)=1$ and a
$2\pi$-periodic function $b$ that is not constant, with $|B(X(\theta,\phi))|=b(M\theta-N\phi)$
everywhere. Smoothness of $b$ is not required. In a quasisymmetric filling this adds no
example: the chart equations make every system of Boozer angles smooth, and
$b(z)=|B(X(Mz/d,-Nz/d))|$ with $d=M^2+N^2$, so every such $b$ is smooth. If the strength is
not constant on $S_t$,
the data of the hypothesis on $S_t$ form a primitive representation.

## The rotation

For a point $o$, a unit vector $e$ and $v\in\mathbb R$ form the linear and spatial rotations
$$
 Q_vy=(\cos v)\,y+(\sin v)\,(e\times y)+(1-\cos v)(y\cdot e)\,e,
 \qquad T_vx=o+Q_v(x-o).
$$
Conclusion 1 says $\Gamma=\{x:(x-o)\cdot e=0,\ |x-o|=r\}$, and conclusion 2 says
$$
 T_v(U)=U,\qquad B(T_vx)=Q_vB(x)\quad(x\in U),\qquad T_v(S_t)=S_t\quad(t\in s(V))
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

## Conventions fixed

The source leaves the following open. Each is settled as stated.

* **Closed field line.** A periodic orbit of $B$ that is not a point, embedded as a closed
  curve.
* **Condition (1) of the label.** $B\cdot\nabla s=0$ is asked on $U\setminus\Gamma$, where
  $s$ is defined.
* **Embedded torus surrounding the axis.** Each level is compact and connected, and with
  the axis and the lower levels it forms a compact neighbourhood $D_t$ of the axis. That it
  is a torus comes from the Boozer angles.
* **Shrinking as $s\to0$.** The infimum of $s$ is $0$, and small values of $s$ occur only
  near the axis. With boundedness, the values of the label then form an interval $(0,c)$.
* **Boozer angles.** Given through the inverse map $X$. No meridian or longitude condition
  enters the hypothesis; each system of angles differs from one satisfying the source's
  convention by an integral change of angles, which keeps the form of the hypothesis. The
  convention enters conclusions 4 and 5 as the preferred marking.
* **The rotation around the centre.** The rotations about the line through the centre of
  the circle normal to its plane, at every angle. They preserve $U$ as well.

## Relation to what was proved

* **[fc0f10e6](../../knowledge/graph/fc0f10e6.md) and [44](PressureRigidity.md).** The
  accepted extension fc0f10e6 gives all six conclusions with leafwise pressure explicitly
  assumed. This pressure property follows here from the chart equations. The extension
  requires supplied angles only on varying leaves. Frozen 44 requires varying strength on
  every leaf, so its inner variation is automatic and its constant-leaf case empty. Both
  older formulations permit general open label intervals and require no explicit smoothness
  of the periodic profiles. After smooth relabeling and the chart regularity argument, the
  new theorem implies 44 mathematically. No Lean comparison is supplied.
* **Surfaces of constant strength.** On them every coprime pair represents the constant
  profile in all Boozer angles, so the hypothesis singles out no helicity and conclusion 4
  is not asserted. Conclusion 5 states what remains.
* **What is not claimed.** The theorem does not assert that a quasisymmetric filling with a
  surface of constant strength exists. By conclusion 3 such surfaces stay away from the axis.

## Witness

In cylindrical coordinates $(R,\varphi,z)$ put $q=R^2$. Let
$$
 s=(q-1)^2+qz^2,\qquad U=\{s<1/4\},\qquad \Gamma=\{q=1,\ z=0\},\qquad B=e_\varphi/R,
$$
and $p=p_0$ for any real $p_0$. This is a quasisymmetric filling, and
$s(U\setminus\Gamma)=(0,1/4)$. Conclusions 1 and 2 hold with $(o,e,r)=(0,e_z,1)$. No flux
surface has constant strength, and every flux surface has Boozer angles in the preferred
marking in which $|B|$ is a periodic function of the first angle (automatically smooth
here). No witness has a
surface of constant strength.
