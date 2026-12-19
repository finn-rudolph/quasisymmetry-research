# New objects behind the rigidity of quasisymmetric equilibria

## The task

The theorem below is proved. Its known proof is a long expansion in the distance from the magnetic axis: large case
distinctions and explicit calculations, with few structural insights. We think this should not be needed. There may
be new objects or definitions attached to a quasisymmetric field, with its equilibrium and its flux surfaces, whose
properties make the rigidity follow from geometric considerations. This is speculative. Look for such objects.

The theorem is true, so look for a better proof, not for a counterexample.

**What we want.** Candidate objects or definitions, each with:

- (a) a precise definition;
- (b) its properties, with proofs;
- (c) how the rigidity would follow: conclusions 1 and 2 of the theorem (circular axis, rotation), or a substantial
  part of them, with every gap named. Conclusions 3 to 6 are welcome but not the aim;
- (d) where it uses force balance, quasisymmetry on every flux surface down to the axis, the closed axis, and
  smoothness or analyticity;
- (e) a check against the known results below, showing that it does not prove something false.

An honest negative result is useful: an object that looked promising, and the test it fails.

**Not wanted:** another expansion near the axis as the main method; numerical searches for examples.

**Side question, not the aim:** natural operations on quasisymmetric solutions (a section below).

## The theorem

A magnetic field in force balance whose strength is, on every flux surface, a function of one combination of two
straight-field-line angles is expected to have a continuous symmetry; the theorem below states this for a solid torus
filled by flux surfaces around a closed field line.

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

The point, the vector and the radius are the same in all six conclusions.

### Quasisymmetric fillings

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
flux surface of a quasisymmetric filling is an embedded torus. With boundedness, the values
of the label form an interval $(0,c)$.

### Boozer angles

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
In the usual notation $I=b_\theta$ and $G=b_\phi$. No condition is put on which of the two
angles is a meridian or a longitude.

### Quasisymmetry on a flux surface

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

### Primitive representations

Conclusion 4 quantifies over a literally wider class than the hypothesis. A *primitive
representation* on $S_t$ consists of Boozer angles $X$ on $S_t$, integers $M,N$ with
$\gcd(|M|,|N|)=1$ and a $2\pi$-periodic function $b$ that is not constant, with
$|B(X(\theta,\phi))|=b(M\theta-N\phi)$ everywhere. Smoothness of $b$ is not required. In a
quasisymmetric filling this adds no example: every system of Boozer angles is smooth, and
$b(z)=|B(X(Mz/d,-Nz/d))|$ with $d=M^2+N^2$, so every such $b$ is smooth. If the strength is
not constant on $S_t$, the data of the hypothesis on $S_t$ form a primitive representation.

### The rotation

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

### Windings and the preferred marking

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

### Remarks

* On surfaces of constant strength every coprime pair represents the constant profile in
  all Boozer angles, so the hypothesis singles out no helicity there and conclusion 4 is not
  asserted; conclusion 5 states what remains. The theorem does not assert that a
  quasisymmetric filling with a surface of constant strength exists. By conclusion 3 such
  surfaces stay away from the axis.
* Conclusions 1 and 2 are the main content. Conclusions 3 to 6 are further consequences.

### Example

In cylindrical coordinates $(R,\varphi,z)$ put $q=R^2$. Let
$$
 s=(q-1)^2+qz^2,\qquad U=\{s<1/4\},\qquad \Gamma=\{q=1,\ z=0\},\qquad B=e_\varphi/R,
$$
and $p=p_0$ for any real $p_0$. This is a quasisymmetric filling, and
$s(U\setminus\Gamma)=(0,1/4)$. Conclusions 1 and 2 hold with $(o,e,r)=(0,e_z,1)$. No flux
surface has constant strength, and every flux surface has Boozer angles in the preferred
marking in which $|B|$ is a periodic function of the first angle.

## Known results: tests every proposal must pass

The results below are proved, unless marked otherwise. A principle that would contradict one of them is false. In this
section:

- a *filled equilibrium* consists of $U,\Gamma,B,p,s$ with all properties of a quasisymmetric filling except the
  last one (quasisymmetry), with $p$ constant on each flux surface; in the examples below the pressure is a smooth
  function of the label;
- a flux torus is *quasisymmetric* if the field is quasisymmetric on it in the sense above **with $b$ not constant**;
  its *helicity* is the pair $(M,N)$, given in Boozer angles whose first angle runs once around a meridian (linking
  the axis) and whose second runs once along a longitude that does not link the axis;
- $\iota$ is the rotational transform of a torus and $\iota'$ its derivative in the label (the shear);
- a field has *no continuous Euclidean symmetry* if no nontrivial one-parameter group of rigid motions (rotations,
  translations, screw motions) maps $B$ to itself.

### Quasisymmetry on one flux torus forces nothing

1. **Vacuum.** There are filled equilibria with $\operatorname{curl}B=0$ (constant pressure), real-analytic field,
   all field lines closed, and no nonzero Euclidean Killing field preserving $B$, even on an open subset, with one
   interior flux torus that is quasisymmetric with helicity $(1,0)$ and $\iota=0$ on it ($M\iota-N=0$). On that
   torus a tangent vector field that preserves $|B|$ is parallel to $B$ wherever $|B|$ varies, so the symmetry-field
   form of quasisymmetry fails there, while the form of the theorem holds.
2. **Force-free.** For every sufficiently large integer $m$ there are filled equilibria with constant pressure and
   $\operatorname{curl}B=\lambda B$ with nonzero current, all field lines closed, $\iota=m$ on every torus (no
   shear), no continuous Euclidean symmetry, real analytic near a closed solid that contains the axis and the
   quasisymmetric torus, with one interior torus quasisymmetric of helicity $(1,2m)$, so $M\iota-N\ne0$. It can be
   the only quasisymmetric torus.
3. **Pressure.** For every sufficiently large integer $m$ there are filled equilibria, real analytic near a closed
   solid containing the axis, with nonzero pressure gradient off the axis (the axis is a nondegenerate maximum of
   $p$), all field lines closed, $\iota=m$ on every torus, no continuous Euclidean symmetry, and exactly one
   quasisymmetric pressure torus: of helicity $(1,0)$ in one example and $(1,2m)$ in another. Each lies in smooth
   families of such equilibria, with the same helicity and a moving outer boundary, of every finite dimension
   modulo rigid motions and pressure shifts.

So a principle that uses quasisymmetry on a single torus cannot force a symmetry, even for analytic fields with
nonzero pressure gradient, closed field lines and constant transform. **Open:** an isolated quasisymmetric torus with
nonzero shear; two isolated quasisymmetric tori in one filled equilibrium (same or different helicities); two
quasisymmetric tori in a real-analytic filled equilibrium without symmetry.

### Shells: smooth versus analytic, current versus vacuum

4. **A smooth shell, with shear and pressure gradient.** There is a filled equilibrium with smooth $B$ and $p$, a
   circular axis and no continuous Euclidean symmetry of the field on $U$, with an open interval of labels on which
   every torus is quasisymmetric of helicity $(1,0)$, with $\nabla p\ne0$, $\iota>0$ and $\iota'\ne0$. In a version
   of this example all tori from the axis up to and including a torus $S_{t_1}$ outside the interval are
   quasisymmetric, so the solid they fill is a quasisymmetric filling, and there the field is invariant under the
   rotations about one line, as the theorem says. Every torus just outside $S_{t_1}$ fails quasisymmetry for every
   helicity, and there the rotational symmetry is lost: at $S_{t_1}$ all derivatives of the field agree with those
   of a rotationally symmetric field (infinite-order contact). The field is not analytic there. Consequences:
   quasisymmetry on a shell, or on an inner solid, does not force a symmetry of the field on all of $U$ for smooth
   fields; rotation of an inner solid does not propagate outward; all jets at the outermost quasisymmetric torus do
   not decide the symmetry beyond it; quasisymmetric tori can have nonzero shear. We know no smooth example that
   fails to be rotationally symmetric on a quasisymmetric shell itself.
5. **Analytic shells.** In a filled equilibrium with real-analytic $B$, if every torus of an open interval of labels
   is quasisymmetric with one helicity, then the rotations about one fixed line preserve $B$ on all of $U$ (they
   preserve the tori of the interval and each solid bounded by one of them; with constant pressure and all lines
   closed, tori outside the interval need not be preserved). Also, if $B$ is real analytic, some field line is not
   closed, and a compact part of $U$ contains infinitely many distinct quasisymmetric tori (any helicities, possibly
   accumulating only at the axis), then rotations about one line preserve $B$ and every one of these tori.
6. **Vacuum shells, smooth.** Let $B$ be smooth, nonvanishing, with $\operatorname{curl}B=0$ and
   $\operatorname{div}B=0$ on a connected open neighbourhood of a compact solid torus with invariant boundary, and
   let a collar of regular invariant tori carry quasisymmetric strength on every torus of an interval of levels (or
   on distinct tori accumulating at a regular torus of the collar), the helicity allowed to vary from torus to
   torus. Then $B=c\nabla\phi$ throughout, with $\phi$ the azimuth about a line and $c\ne0$ constant. No analyticity
   is assumed. So in vacuum a shell suffices; with current and pressure (item 4) it does not, for smooth fields.

### Local facts

7. **Without force balance, quasisymmetries need not be isometries.** There are real-analytic $B$, $u$, $\psi$ on
   open subsets of $\mathbb R^3$ with $\operatorname{div}B=0$, $\operatorname{div}u=0$, $[u,B]=0$,
   $(\nabla u+\nabla u^{\mathsf T})B=0$, $u\cdot\nabla|B|=0$, $B\cdot\nabla\psi=u\cdot\nabla\psi=0$,
   $\nabla\psi\ne0$, with $|B|$ not constant on the level sets of $\psi$ and $u$ not a Killing field; some of them
   have no continuous Euclidean symmetry. In all known ones $J\cdot B=0$ ($J=\operatorname{curl}B$), the field lines
   are not closed and the level sets of $\psi$ are not compact; force balance would make the field lines straight.
   So an argument must use force balance.
8. **With force balance, the symmetry field need not be Killing locally.** In cylindrical coordinates
   $(r,\varphi,z)$ on an open set with $r>0$ where $\varphi$ is single valued, take constants $A,\alpha,k\ne0$ and
   $\ell$, and
   $$
    L=\varphi+k\log r+\ell,\qquad B=A\,e_\varphi+A\alpha rL\,e_z,\qquad
    p=A^2\big(\alpha z-\log r-\tfrac12\alpha^2r^2L^2\big),\qquad u=-\operatorname{curl}B .
   $$
   Then $\operatorname{div}B=0$, $(\operatorname{curl}B)\times B=\nabla p=B\times u$, $\operatorname{div}u=0$,
   $[u,B]=0$, $(\nabla u+\nabla u^{\mathsf T})B=0$, $u\cdot\nabla|B|=0$, $u\cdot B=A^2\alpha k$, and
   $B\cdot\nabla|B|^2=2A^3\alpha^2rL$; $u$ is not a Killing field, while $B$ is invariant under translations along
   $z$. The level sets of $p$ are not compact. So "the symmetry field is Killing" is not a local consequence of force
   balance and quasisymmetry. On a connected open set where $d|B|^2\wedge d(B\cdot\nabla|B|^2)\ne0$, however, if
   $u$ satisfies $[u,B]=0$, $u\cdot\nabla|B|=0$, $(\nabla u+\nabla u^{\mathsf T})B=0$ and a Euclidean Killing field
   $K$ preserves $B$, then $u$ is a constant multiple of $K$.
   Whether force balance and quasisymmetry on an open set, with no global hypothesis, force a Euclidean symmetry of
   $B$ is open, as far as we know.
9. **Curved metrics.** The rigidity fails for non-flat metrics, even with curvature identities. Given a closed
   embedded curve in $\mathbb R^3$ with suitable second-order data along it, there are a real-analytic
   positive-definite metric $g$ on a solid torus around a closed core curve, a field $B\ne0$ with
   $\operatorname{div}_gB=\operatorname{curl}_gB=0$, and a field $u$ with $\operatorname{div}_gu=0$, $[u,B]=0$,
   $g(u,B)=1$, $u(|B|_g)=0$, nested invariant tori around the core on which $|B|_g$ is not constant, and
   $\operatorname{Ric}_g(B,B)=0$ everywhere, whose metric, connection and curvature agree along the core with those
   of the given Euclidean curve, such that $u$ is not a Killing field of $g$ and no Killing field of $g$ preserves
   $B$. With a proof checked only in outline, the same holds with in addition scalar curvature $0$, with magnetic
   shear, and with pressure profiles of nonzero gradient. So flatness of the Euclidean metric must enter, and not
   only through $\operatorname{Ric}(B,B)=0$ and vanishing scalar curvature.

### A known reformulation, not a proof

12. **Killing as one scalar identity.** Let $(B,p)$ be a smooth equilibrium in Euclidean space on a shell of
    regular compact flux tori, and $K$ a vector field with $[K,B]=0$ that preserves the volume and the 1-form
    $B^\flat$ (the metric dual of $B$), generates a free action of the circle with period $2\pi$, spans the tori
    together with $B$, and has $F=B\cdot K$ constant on each torus. Suppose $F\ne0$ and $|B|$ is not constant on a
    dense set of the tori. Then $K$ is a Killing field if and only if $K(|K|^2)=0$ (equivalently, $K$ preserves the
    area of every torus), and, where the pressure gradient is nonzero, if and only if $K(|\nabla p|^2)=0$. Such
    reformulations reduce the rigidity to one scalar identity; proving that identity is the difficulty they leave
    open. A proposal that ends in an identity of this kind should say how it proves it.

### Finite order at the axis

Count orders in the distance from the axis as in the classical near-axis expansion of Garren and Boozer, in which
quasisymmetry first becomes overdetermined at third order.

10. **Third order.** There are closed, embedded, non-planar, real-analytic curves along which the near-axis
    equations of a quasisymmetric equilibrium with pressure have formal solutions through third order. So
    a principle that forces a circular axis from the equations through third order is false.
11. **Fourth order and periodicity** (a statement about necessary conditions: those which the known proof derives
    from the equations through fourth order, in its normal form). There are real-analytic curves on the whole line,
    with curvature and torsion nonconstant periodic functions of arclength, that satisfy these conditions, with zero
    and with nonzero pressure gradient on the axis. With zero pressure gradient on the axis none of them closes in
    space, after any number of periods. With nonzero pressure gradient it is open whether one closes. So periodicity
    of the intrinsic data along the axis carries less information than closure of the axis in space.

## Side question: natural operations on quasisymmetric solutions

Not the aim; take it up only if your objects suggest something. Are there natural algebraic operations that produce
new quasisymmetric equilibria from known ones? Allow tubes about a straight line or a helix as well as a closed axis.
Given two pairs $(B,u)$ and $(B',u')$ on a common region, when can their symmetry fields be combined into one for
$B+B'$? On open tubes one can ask for $\operatorname{div}u=0$, $B\times u=\nabla\psi$, $u\cdot\nabla|B|=0$ and
$B\cdot u=C(\psi)$; on tori ask for the form of the theorem, especially when all field lines close.

Force balance for the sum requires $J\times B'+J'\times B$ to be a gradient. If both fields share $u$, it preserves
the strength of their sum exactly when $u\cdot\nabla(B\cdot B')=0$.

Known: there is no general addition rule, even in vacuum. On a straight tube with $z$ periodic modulo $2\pi$, let
$h(r)=I_3(r)$ (modified Bessel function). The vacuum fields $B_\pm=\nabla\big(z+h(r)\sin(z\pm3\theta)\big)$ have
screw symmetries $u_\pm=\pm\partial_z-\tfrac13\partial_\theta$ with $B_\pm\cdot u_\pm=\pm1$, nested tubes near the
axis and varying strength on each. Their mean $b=\nabla\big(z+h(r)\cos(3\theta)\sin z\big)$ has nested tubes too, but
with $F=|b|^2$, $G=b\cdot\nabla F$, $H=b\cdot\nabla G$ the differentials $dF,dG,dH$ are independent along
$z=0$, $\theta=\pi/6$ for small $r>0$, so no nonzero vector field commutes with $b$ and preserves $|b|$ there (not
even the weak form of quasisymmetry holds), for the mean and hence for the sum.

## Deliverable

`result.md` as in your rules. Put first a list of the candidate objects with a one-line verdict each (promising,
partial, fails test N, ...), then for each the items (a) to (e) above.

## Tools

On this machine: the Python environment `pyenv/` in your directory (run `pyenv/bin/python`; numpy, scipy, sympy,
python-flint), `Singular`, `msolve`, `julia`.

## Setup

Independent lane; Claude Fable, effort xhigh. Time limit 5 hours from the start time below. 4 cores, 3 GB of memory
for all your processes together.

## Setup at the start

- Started: 2026-12-19 15:08 (workstation time; the command date shows it). Time limit: 5 hours, until 2026-12-19 20:08.
- Cores: 4 (4-7). Memory: 3072 MB for all your processes together.
