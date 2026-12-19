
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
