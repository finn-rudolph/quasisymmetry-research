# 37. Rotation from a nonzero binormal Hessian entry

**Exact source.** [Companion 37](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests),
[809fb40f](../../knowledge/graph/809fb40f.md),
[X154, continuation, statement and §§1–4](../../swarm/X154/continuation.md)
and [review §2](../../swarm/X154/REVIEW.md#2-independent-derivation-of-the-trace-test).
See also [X164, audit §4](../../swarm/X164/audit.md#4-equality-with-the-actual-rotation).

> It is enough to check (1) at one core point because
> $[R,B]=[R-K,B]$ vanishes to infinite order along the core, so the
> first jet of $B$ there is transported by rotations.

## Theorem

Take any [circular core data of 36](FormalRotation.md#circular-core-data).
Fix the normal $e$ of the given circle and put $R(x)=e\times(x-o)$.
Assume agreement to all orders,
$$
 D^m(K-R)(x)=0\qquad(x\in\Gamma,\ m=0,1,2,\ldots),
$$
including the value and all spatial derivatives. In particular, on the
circle the field tangent $T=B/|B|$ points along $K=R$. The inward
normal is $N=(o-x)/r$ and the binormal is $L=T\times N=e$.
For the [Hessian of 06](PrimitiveRanks.md#setting) put
$H_x=D(\nabla\Psi)(x)$.

Suppose there exists **one** $x\in\Gamma$ with
$$
 D^2\Psi(x)[L,L]=L\cdot H_xL\ne0.
$$
Then there is an open set $W$ with $\Gamma\subseteq W\subseteq U$ such
that $K=R$ everywhere on $W$. This includes either sign of a definite
transverse form and rank one with kernel different from the binormal
line. No separate condition on the phase speed or the defect is required.
Pressure may be constant.

The trace argument concerns the variations
$(B\cdot R)/(B\cdot K)\,K-R$ and $[R,B]=DB\,R-DR\,B$
near the axis, where $B\cdot K>0$. Their differential estimates are
steps of the proof.

## Witnesses

For every $p_0$ use two [fillings of 06](PrimitiveRanks.md#witnesses),
both with the horizontal unit circle, $o=0$, $e=e_z=(0,0,1)$ and
generator $K(x)=e_z\times x$. In each case all orders agree.

* The varying-pressure example of 41 has $\Psi=-s$, transverse rank
  two and $e_z\cdot H_x e_z=-2$ everywhere on the circle.
* In the example with primitive $\Psi_v$ the Hessian has rank one
  and is orthogonal projection onto $\mathbb R e_z$. Thus the entry
  is $1$ everywhere on the circle, although the radial direction
  belongs to the kernel.
