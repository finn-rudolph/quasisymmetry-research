# 25. Curvature algebraic over the clock

**Exact source.** [Companion 25](../../rounds/R24/formalization/companions.md#the-definite-disk),
[aaa773f7](../../knowledge/graph/aaa773f7.md),
[X152, Theorem R and proof](../../swarm/X152/theorem.md),
[review of H–R](../../swarm/X152/REVIEW.md#the-algebraic-exclusion-r).
The local arguments use [A](../../swarm/X152/axis.md),
[D and rates](../../swarm/X152/rates.md),
[B1](../../swarm/X152/fourier.md), [C](../../swarm/X152/spin.md),
[H](../../swarm/X152/vanish.md) and [I](../../swarm/X152/poles.md).
The comparisons on the curve are [J](../../swarm/X152/global.md),
[K](../../swarm/X152/sinusoid.md), [L](../../swarm/X152/mixed.md),
[M](../../swarm/X152/firstplaces.md), [N](../../swarm/X152/ordinaryfirst.md),
[P](../../swarm/X152/branch.md), [Q](../../swarm/X152/exception.md)
and [O](../../swarm/X152/regular.md).

> At P6 an active pair and k algebraic over u are impossible.

## Theorem

Take the [real Taylor data of 24](ActiveClockField.md) at any real
center $s$. Use level six, so Riccati and all ten reconstructed rows
vanish to every order there. If any pair through degree four is
active at $s$, the curvature series $k$ is transcendental over
$\mathbb C(u)$, where $u=\exp(i(s+z)/g)$.

Equivalently, algebraicity of curvature over this clock at just
one center rules out all six pairs there. This includes a constant
curvature series and allows arbitrary torsion. No restriction is
placed on which allowed pairs occur together. In particular the
case of simultaneous $(2,2)$ and $(3,3)$ with $(1,1)$ absent
is included, as are both quartic harmonics when permitted.
There is no condition on ramification or on zeros and poles of
curvature away from the center.

## Witness

At P5 there are analytic data on the whole line with $n>0$,
$gn=1/2$, $\mathrm{pp}=0$, $\mathrm{pp2}\ne0$, moving curvature
algebraic over the clock at every center and an active quadratic
pair everywhere. Both quartic pairs can simultaneously have
squared amplitude one throughout.

Use either quadratic solution of
[X164's zero-slope test](../../swarm/X164/controls.md#exact-root-count-and-lifting).
There $K=k^2=A+\sqrt{A^2-1}\cos(2nl)$ with $A>1$,
$\sigma=Dk/(nk)$, $\tau=I_2-n/K$ and
$(a_{22},b_{22})=n(1-2AI_2^2)(K\sigma,K-A)/4$.
The squared amplitude is positive and $2n=1/g$.
Add $a_{4m}+i b_{4m}=e^{imnl}$ for $m=2,4$.
These additions first enter at P6. The test concerns the local
equations, with no assertion of spatial closure.
