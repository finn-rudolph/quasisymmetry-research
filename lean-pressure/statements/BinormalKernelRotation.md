# 38. Rotation with a rank-one Hessian and binormal kernel

**Exact source.** [Companion 38](../../rounds/R24/formalization/companions.md#rotation-independently-of-the-circle-tests),
[809fb40f](../../knowledge/graph/809fb40f.md),
[X154, rank one (13)–(17)](../../swarm/X154/rank_one.md),
[the hypothesis of formal agreement](../../swarm/X154/BRIEF.md#local-question)
and [review §3](../../swarm/X154/REVIEW.md#3-the-remaining-rank-one-case).
See also [X164, audit §4](../../swarm/X164/audit.md#4-equality-with-the-actual-rotation).

> Suppose the transverse Hessian of $\Psi$ has rank one and its kernel
> is the binormal $L$ of the circle. We prove $K=R$ near the core.

## Theorem

Take any [circular core data of 36](FormalRotation.md#circular-core-data)
with $R(x)=e\times(x-o)$ and the [agreement of 37](BinormalTraceRotation.md#theorem),
$$
 D^m(K-R)(x)=0\qquad(x\in\Gamma,\ m=0,1,2,\ldots).
$$
Order zero gives equality on the circle and the higher orders include
all spatial derivatives. Write $T=B/|B|$, $N=(o-x)/r$ and $L=T\times N=e$
on $\Gamma$.

Suppose that at **every** $x\in\Gamma$ the Hessian of $\Psi$ on the
normal plane $T^\perp$ has rank one and kernel $\mathbb R L$. Equivalently,
the [symmetric operator of 06](PrimitiveRanks.md#setting)
$H_x=D(\nabla\Psi)(x)$ has rank one and $H_xL=0$, since $H_xT=0$
along the critical circle.

Then there is an open set $W$ with $\Gamma\subseteq W\subseteq U$
on which $K=R$. Either sign of the nonzero eigenvalue is allowed.
There is no restriction on the mixed cubic or the order of the remaining
minimum after choosing the sign and completing the square. The result
allows globally constant pressure and requires no additional condition
on speed or current.

## Witness

For every $p_0$ take the [radial example of 06](PrimitiveRanks.md#witnesses)
with $\Psi=\Psi_r$, $p=p_0-\Psi_r$ and the horizontal unit circle
centered at the origin. The generator $K(x)=e_z\times x$ gives agreement
to every order for $e=e_z=(0,0,1)$. At each core point $x$ the Hessian
is orthogonal projection onto $\mathbb R x$, so it has rank one and
kills $e_z$. The primitive on the unit cylinder is $z^4$.
