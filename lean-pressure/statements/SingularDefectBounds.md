# 07. Defect bounds near a singular critical orbit

**Exact source.** [a2d18233](../../knowledge/graph/a2d18233.md),
[companion 07](../../rounds/R24/formalization/companions.md#from-the-leaves-to-the-core),
[X162, geometry §2, relative flatness](../../swarm/X162/geometry.md#relative-flatness-at-a-singular-hessian)
and [review](../../swarm/X162/REVIEW.md#the-action-the-singular-set-and-the-disk),
[X165, fields](../../swarm/X165/fields.md) and
[X164, audit §2](../../swarm/X164/audit.md#2-the-core-and-the-two-singular-ranks).

> Near any critical orbit of transverse Hessian rank at most one, |grad^m h| + |grad^m r_h| = O(|dPsi|^a) for all nonnegative integers m,a.

## Theorem

Take any [angular filling](AngularRigidity.md#angular-fillings) and any
[extended angular action](CoreActionExtension.md#core-data) on it.
Use the defect $h=\bar\lambda-\lambda$ and the weighted period integral
$r_h$ of [03](AngularDefect.md#given-data-and-averages), including where
$d\Psi=0$. Let $x\in U$ be any critical point of $\Psi$ with
[transverse Hessian](PrimitiveRanks.md#setting) of rank at most one.
Write $\mathcal O_x=\{\Phi_v x:v\in\mathbb R\}$.

For every pair of nonnegative integers $m,n$ there are an open
neighborhood $W$ of $\mathcal O_x$ in $U$ and a constant $C>0$ such that
at **every** $y\in W$
$$
 \|D^m h(y)\|+\|D^m r_h(y)\|\le C\,\|d\Psi(y)\|^n .
$$
The derivatives are full spatial derivatives with their Euclidean
multilinear operator norms. At order zero use absolute values, and
the zeroth power is one everywhere. Both $W$ and $C$ may depend on the
orbit and on both orders. In particular this is a bound by the actual
gradient along nearby strength slices, even for a primitive flat to every
order at the orbit.

There exists an [orbit product](CoreActionExtension.md#local-product-and-one-turn)
based at $x$ in which the [quotient area and Hamiltonian formulas of 06](PrimitiveRanks.md#theorem)
hold with $U_d(0)=0$ and $q$ nowhere zero on the disk. Here $q(0)$ may
have either sign. The derivative at $0$ of the planar field $U_d/q$
has square zero.

This applies on the core when its primitive Hessian has rank zero or one.
It also applies to every point of every regular torus with $a(t)=0$.
Indeed the theorem includes that each such point is critical and has
transverse rank at most one, even at an isolated zero of the speed.

## Witnesses

Take the [resonant filling of 41](AngularRigidity.md#witnesses) and its
[extended action of 03](AngularDefect.md#witnesses). All regular points
have zero speed and on all of $U$ the primitive has zero differential
and zero Hessian. For a critical orbit with regular points arbitrarily
close, use the radial example $\Psi_r$ of [06](PrimitiveRanks.md#witnesses)
with the stated filling, rotation and profiles. Its rank is one on
$\Gamma$, with vertical kernel in the normal plane, and $d\Psi_r\ne0$
everywhere off $\Gamma$ in that solid. Both examples allow any $p_0$.
