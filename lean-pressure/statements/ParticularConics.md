# 22. Two necessary moving geometries at P5

**Exact source.** [Companion 22](../../rounds/R24/formalization/companions.md#the-definite-disk),
[3a5e47e5](../../knowledge/graph/3a5e47e5.md),
[X151, Theorem P, lines 1–247](../../swarm/X151/level5.md#L1)
and [review §§1 and 5](../../swarm/X151/REVIEW.md#L47).

> All smooth real moving P5 arcs have
> $$
>  K=A+\sqrt{A^2-1}\cos(2\omega(s-s_0)),\quad
>  \sigma=L/\omega,\quad
>  \tau=I_2+(1-a)A\omega-\omega/K,\quad
>  A>1,\quad a=n/\omega\in\{1,2\}.
> $$

## Theorem

Take any smooth [arclength data of 20](ParticularAlgebraicity.md)
on a connected open interval $U$. Suppose $k$ is nonconstant on $U$,
degrees one through three are particular and the six equations and
Riccati of [P5](PressureRows.md#reconstruction-and-equations) hold
throughout $U$.

There are real constants $A>1$, $l_0$, $\omega_*\ne0$ and
$a\in\{1,2\}$ with $n=a\omega_*$ such that for **every** $l\in U$
$$
 \begin{aligned}
 K(l)&=A+\sqrt{A^2-1}\cos(2\omega_*(l-l_0)),\\
 \sigma(l)&=L(l)/\omega_*,\\
 \tau(l)&=I_2+(1-a)A\omega_*-\omega_*/K(l).
 \end{aligned}
$$
Here $K=k^2$, $L=Dk/k$ and the square root is positive. The phase
origin $l_0$ can lie outside $U$. The signed frequency $\omega_*$
is in the same arclength units as $n$. It is the frequency parameter
of the conic. In 19 the letter $\omega$ denotes a function of flux.

The same constants work across all turns. There is no hypothesis
on $G_c$. The first geometry has $G_c=0$ and the second has
$G_c=(A^2-1)\omega_*^2>0$. The assertion is necessary for moving
data. It gives no sufficiency for arbitrary profile coefficients
or spatial closure.

## Witnesses

Both geometries occur in the particular P5 equations on the whole
line with $l_0=0$, so the interval includes a turn.

* For $a=1$ one can take $n<0$, $\mathrm{pp}=0$ and
  $\mathrm{pp2}\ne0$. Use the particular solutions of
  [X164, exact root count](../../swarm/X164/controls.md#exact-root-count-and-lifting)
  with reflection as in [X151 P](../../swarm/X151/level5.md#L216).
* For $a=2$ take $n>0$ and $G_c>0$ everywhere, as in
  [21's example](ParticularPlaces.md#witnesses).
