# 16. A circle in physical units at rank one

**Exact source.** [Companion 16](../../rounds/R24/formalization/companions.md#the-two-singular-ranks),
[59416ee3](../../knowledge/graph/59416ee3.md),
[X157, result steps 1–4](../../swarm/X157/result.md#proof-and-evidence-map),
[review §§1–4](../../swarm/X157/REVIEW.md#verdicts),
[X162, geometry §3](../../swarm/X162/geometry.md#L112) and
[X164, audit §2](../../swarm/X164/audit.md#L45).

> If the transverse Hessian of the action primitive $\Psi$ has rank one on the closed axis, then the axis is a Euclidean circle.

## Theorem

In any [angular filling](AngularRigidity.md) with any
[oriented core data](CoreActionExtension.md), suppose the common
[signature of the Hessian of the primitive](PrimitiveRanks.md)
has rank one, with either sign. Then there is a periodic, once-around
arclength parametrization $\eta$ of $\Gamma$ in the direction
$B/|B|$ with constant positive curvature $\kappa$ and zero torsion
in the [Frenet convention of 08](ClosedFrenetCircle.md). In the
original physical space, for some center $o$ and unit vector $n$,
$$
 \Gamma=\{u:(u-o)\cdot n=0,\quad |u-o|=1/\kappa\}.
$$

All three conclusions on the normalized curve apply before using
closure, according as [12](RankOneDisk.md) gives
[V](TransverseKernelRigidity.md), [L with $e\ne0$](BinormalMixedRigidity.md)
or [L with $e=0$](BinormalSliceRigidity.md).
For the similarity of 12, $\eta(l)=S^{-1}\gamma(dl)$ has curvature
$d k(dl)$ and torsion $\epsilon d\tau(dl)$. Closure in space gives
zero torsion by 08. The claim allows a flat remaining minimum and
arbitrary pressure slope, including globally constant pressure.

## Witnesses

The positive examples are the two fillings of [12](RankOneDisk.md#witnesses).
For a negative signature and different physical units, take **each**
of the [two examples of 06](PrimitiveRanks.md#witnesses) at any $p_0$.
At $u=-2x$ take the field $-2B(x)$, pressure $4(p_0-\Psi(x))$,
label $\Psi(x)$, primitive $-8\Psi(x)$ and generator $e_z\times u$.
There is an angular filling on a small open solid about the horizontal
circle of radius two, with label interval $(0,b)$ for some $b>0$.
The pairing is $4$, the primitive speed is $-8$, $F_0=4$ and
$\Psi_0=0$. The common primitive signature is rank one with sign $-1$.
