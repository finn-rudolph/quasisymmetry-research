# 11. Circularity at a zero primitive Hessian

**Exact source.** [Companion 11](../../rounds/R24/formalization/companions.md#the-two-singular-ranks),
the circularity assertion of [fbde3d73](../../knowledge/graph/fbde3d73.md),
[X156, result, items 1–3](../../swarm/X156/result.md#evidence-and-proof)
and [review, verdicts 5–6](../../swarm/X156/REVIEW.md#verdicts).
See [X162, geometry §3](../../swarm/X162/geometry.md#3-all-ranks-and-their-exact-inputs),
[X162, review, item 3](../../swarm/X162/REVIEW.md#verdicts),
[X164, audit §2](../../swarm/X164/audit.md#2-the-core-and-the-two-singular-ranks)
and [review](../../swarm/X164/REVIEW.md#verdicts) for the full pressure range.

> Under the smooth Euclidean [angular filling hypotheses](AngularRigidity.md#angular-fillings), a zero normal Hessian of
> $\Psi$ forces $\Gamma$ to be a Euclidean circle.

## Theorem

Take any [angular filling](AngularRigidity.md#angular-fillings) with the
[oriented core data of 05](CoreActionExtension.md#core-data) in the
original spatial and field units. Thus $F_0=|B|^2$ and $A_0=B\cdot K$
on the axis are arbitrary positive constants subject to these data.
Assume [rank zero in 06](PrimitiveRanks.md#setting) for the primitive
$\nabla\Psi=B\times K$. The transverse Hessian vanishes along the whole
axis. The primitive may have a quartic of either sign, vanish to higher
order, be flat there, or be locally constant. Pressure may be constant
throughout.

Then $\lambda=(\operatorname{curl}B)\cdot B/|B|^2$ vanishes on $\Gamma$.
There are a point $o$, a unit vector $e$ and a constant $\kappa>0$ such
that the axis is the entire circle
$$
 \Gamma=\{X\in\mathbb R^3:(X-o)\cdot e=0,\ |X-o|=1/\kappa\}.
$$
It has a $C^3$ one-turn parametrization $\eta:\mathbb R\to\Gamma$
of period $P>0$, onto $\Gamma$ and injective on $[0,P)$, with
$\eta'=B(\eta)/|B(\eta)|$. In the
[arclength convention of 08](ClosedFrenetCircle.md#theorem) its
curvature is $\kappa$ and its torsion is zero everywhere.

## Witnesses

In the [resonant example of 41](AngularRigidity.md#witnesses), retain
the same solid, unit circle, label and interval. For every $b>0$ take
$B=b e_\phi/R$ in cylindrical coordinates and any constant pressure.
Use positive rotation about the vertical axis, any constant primitive
$\Psi=c$, $A(t)=b$ and $a(t)=0$. These give an angular filling with
the required core data $F_0=b^2$, $A_0=b$, $\Psi_0=c$ and rank zero.
They test arbitrary field units and a completely flat primitive. The
[signed examples of 09](ZeroHessianMoments.md#witnesses) give the
nonzero quartic cases of the same hypotheses.
