# (N) along a closed curve

## Source

“Assume (T) at $h_F\neq0$. No $C^6$ pair along a closed curve is elliptic at a point of the curve.”
This is Corollary 2 (`cor:N`) of `swarm/M156/composition.tex`, §0. Its definitions are
`eq:pair` and “Ellipticity without ψ” immediately above the corollary. The target
specified in `swarm/X92/BRIEF.md` takes $B$ smooth, keeps $u$ of class $C^1$, and
states the conclusion unconditionally. The guarded (T) is an input to the composition
proof. The original (N) is in `swarm/M126/BRIEF.md`, “The problem”, items 1–4 and (N),
and in graph entry `knowledge/graph/2f15dd88.md`.

## Statement and definitions

Work in oriented Euclidean three-space over the reals with its usual Cartesian inner
product, right-handed cross product and derivative $D$. The divergence of a field is
the trace of its derivative. The first component of its curl is
$\partial_y B_z-\partial_z B_y$, with the other two obtained by cyclic permutation. The bracket
$[u,B](x)$ is $DB(x)u(x)-Du(x)B(x)$.

Represent a closed embedded $C^1$ curve by a $C^1$ map $\gamma:\mathbb R\to\mathbb R^3$ of period
$L>0$, injective on $[0,L)$, with $\gamma'(t)\ne0$ for every real $t$. Its image is
$\Gamma$. At $p=\gamma(t)$ its tangent line is the real span of $\gamma'(t)$, and its normal
plane $\Pi_p$ is the orthogonal complement of that line. Periodicity identifies the
tangents at repeated parameter values. No choice of speed or orientation is required.

Let $U$ be any open set containing $\Gamma$. For regularity order $k\ge1$, a pair
along $\Gamma$ consists of a field $B$ of class $C^k$ on $U$ and a field $u$ of
class $C^1$ on $U$, satisfying all the following conditions.

- At every $x\in U$, $\operatorname{curl}B(x)=0$, $\operatorname{div}B(x)=0$,
  $\operatorname{div}u(x)=0$, $[u,B](x)=0$, and $u(x)\cdot B(x)=1$.
- At every $p\in\Gamma$, $B(p)$ is a nonzero tangent vector and $u(p)$ is a real
  multiple of $B(p)$.

Fields can be represented by functions on the ambient space. Only their restrictions
to the open set and derivatives at points of that open set enter these conditions.

At $p=\gamma(t)$ set $\beta_p(v,w)=D(B\times u)(p)[v]\cdot w$. The curve is elliptic at $p$ if
$\beta_p(v,v)>0$ for every nonzero $v\in\Pi_p$, or $\beta_p(v,v)<0$ for every such $v$.
One sign must work for the entire punctured plane. For a pair the curl identity in
M156 §0 makes $\beta_p$ symmetric, and wherever $d\psi=(B\times u)\cdot dx$ it is the Hessian
of $\psi$. The definition needs just the first derivative at the specified point.

**(N).** For every such curve, open neighbourhood and pair with $k=\infty$, at every
point of the curve the normal restriction of $\beta_p$ fails to be definite.

## Witnesses

All three existence statements use the unit circle $\gamma(t)=(\cos t,\sin t,0)$ of
period $2\pi$. Write $s=x^2+y^2$, $K=(-y,x,0)$, $A=K/s$ on
$U=\{s>0\}$, and $w=(xz,yz,1-s-z^2)$. The point used for ellipticity is
$p=(1,0,0)$, where the normal plane consists of vectors $(a,0,c)$.

- **N_witness_pair.** There exists a smooth-$B$ pair along a closed curve.
  Take $B=A,\ u=K$. On $U$ these fields commute, both have zero divergence,
  $A$ is curl-free and $K\cdot A=1$. They agree with the tangent on the circle.
- **N_witness_elliptic.** An elliptic example can retain every pair hypothesis
  except the vacuum curl equation, with nonzero curl somewhere on $U$.
  Take $B=A+w,\ u=K$. The perturbation $w$ vanishes on the circle, has zero
  divergence, is perpendicular to $K$, and commutes with rotation. Its curl
  at $p$ is $(0,3,0)$. The normal quadratic form at $p$ is $2a^2+c^2$.
- **N_witness_elliptic_vacuum.** There exist fields satisfying every hypothesis
  of a smooth-$B$ pair except commutation, with nonzero bracket somewhere on
  the same open neighbourhood and ellipticity at some point of the curve.
  Take $B=A,\ u=K+w$. The bracket is $(2yz/s,-2xz/s,0)$ on $U$, hence
  equals $(0,-2,0)$ at $(1,0,1)$. The normal form at $p$ is $-2a^2-c^2$.
