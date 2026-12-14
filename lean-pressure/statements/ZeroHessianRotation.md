# 39. Rotation at a circular core with zero primitive Hessian

**Exact source.** [Companion 39](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests),
[809fb40f](../../knowledge/graph/809fb40f.md),
[X154, zero Hessian, conclusion](../../swarm/X154/zero_hessian.md#conclusion)
and [review, verdict 7](../../swarm/X154/REVIEW.md#verdicts).

> Thus the same contradiction proves local rotation at every zero-Hessian core with formal
> rotation, regardless of the quartic or higher jets.

For the shorter argument specialized to smooth data, see
[b8cd0d0d, alternative evidence](../../knowledge/graph/b8cd0d0d.md),
[X168, orbit](../../swarm/X168/orbit.md),
[amplitude](../../swarm/X168/amplitude.md) and
[rotation §§1–3](../../swarm/X168/rotation.md), checked in
[the review](../../swarm/X168/REVIEW.md#separate-proofs-and-limitations)
and [the audit of variants](../../swarm/X168/review/variants.md).
The underlying selection and differential identities are in
[X154, flat primitive](../../swarm/X154/flat.md),
[the supporting calculations](../../swarm/X154/review/flat_audit.md)
and [the changes for a nonzero quartic](../../swarm/X154/zero_hessian.md).
See [X164, audit §4](../../swarm/X164/audit.md#4-equality-with-the-actual-rotation)
for constant pressure.

## Theorem

Take any [circular core data of 36](FormalRotation.md#circular-core-data).
Thus we have a smooth angular filling, its oriented primitive action
with generator $K$, and a circle $\Gamma$ of center $o$, unit normal $e$
and radius $r>0$. Let $R(x)=e\times(x-o)$.
Assume agreement to every order along the circle,
$$
 D^m(K-R)(x)=0 \qquad (x\in\Gamma,\ m=0,1,2,\ldots).
$$
These are all spatial derivatives, including equality in value at order zero.

For the primitive $\Psi$ defined by $\nabla\Psi=B\times K$, suppose the
[transverse Hessian of 06](PrimitiveRanks.md#setting) has rank zero at
every $x\in\Gamma$.
Equivalently $D(\nabla\Psi)(x)=0$ there, since this operator is symmetric
and kills the tangent to the critical circle.

Then there exists an open set $W$ with $\Gamma\subseteq W\subseteq U$
such that $K(x)=R(x)$ for every $x\in W$.

A nonzero quartic, higher order of vanishing, flatness of $\Psi-\Psi_0$
and a locally constant primitive are all allowed. Pressure may be constant
throughout. There is no condition on the phase speed, the shear or the
current profile on closed magnetic lines.

## Witnesses

In both cases take the horizontal unit circle, $o=0$ and $e=e_z=(0,0,1)$,
with rotation through angle $\theta$ at time $\theta$ and $K(x)=e_z\times x$.
These give agreement to every order. Write $R_c$ for cylindrical radius.

* **Zero speed.** For every $b>0$ and $p_0,c\in\mathbb R$, take
  [the example of 11](ZeroHessianCircle.md#witnesses) on the solid and
  label of [41](AngularRigidity.md#witnesses). The field is
  $b e_\varphi/R_c$, $p=p_0$, $\Psi=c$, $A=b$ and $a=0$.
  The core values are $(F_0,A_0,\Psi_0)=(b^2,b,c)$, with zero Hessian.
* **Nonzero quartic.** For each $p_0\in\mathbb R$ and $\epsilon=\pm1$,
  use [the signed examples of 09](ZeroHessianMoments.md#witnesses).
  There exist a solid $W$ in $R_c>0$, a number $b>0$ and a smooth label
  $v$ on $W$ with regular interval $(0,b)$ off the core, giving an angular
  filling and the oriented core data above with
  $$
    \Psi=\epsilon v^2,\quad B=\frac{K\times\nabla\Psi+K}{R_c^2},
    \quad p=p_0-32v^3/3,\quad A(t)=1,\quad a(t)=2\epsilon t,
    \qquad (F_0,A_0,\Psi_0)=(1,1,0).
  $$
  At every $x\in\Gamma$ the Hessian vanishes and there is a direction
  $w\in\mathbb R^3$ with $D^4\Psi(x)[w,w,w,w]=24\epsilon$.
  Here the speed is nonzero on every regular torus and tends to zero at the core.
