# 18. Centering and transport on the flux disk

**Exact source.** [Companion 18](../../rounds/R24/formalization/companions.md#the-definite-disk),
[75fd8d98](../../knowledge/graph/75fd8d98.md),
[b29712d1](../../knowledge/graph/b29712d1.md),
[X162, disk §§1–2](../../swarm/X162/disk.md#1-the-equations-in-one-gauge),
[X162, force-free supplement, item 3](../../swarm/X162/force_free.md),
[X164, audit §3](../../swarm/X164/audit.md#3-the-definite-case-and-all-rational-plateaus)
and [X164, review](../../swarm/X164/REVIEW.md#verdicts).

> A nonzero finite jet forces fixed rational $w=p_*/q\ne0$ on a whole small interval.

## Force and gauges

Take any [normalized Boozer disk of 17](DefiniteBoozerDisk.md#normalized-boozer-disk).
Write $T_t$ for the positive plane rotation through $t$ and use
$$
 \langle f\rangle(l,z)=\frac1{2\pi}\int_0^{2\pi} f(l,T_t z)\,dt .
$$
The following identities hold everywhere, with right derivatives in
$\psi$ at the center. A subscript $\psi$ denotes this profile derivative.
$$
 (D+\omega R)\beta=G_\psi+\omega I_\psi+p_{{\rm phys},\psi} S,\qquad
 G_\psi+\omega I_\psi=-p_{{\rm phys},\psi}\langle S\rangle,\qquad
 (G+\omega I)_\psi=-p_{{\rm phys},\psi}\langle S\rangle+\omega_\psi I.
$$
The mean $\langle\beta\rangle$ is a single smooth function of $\psi$.

Let $c_{03}$ denote the ordinary coefficient of $v^3$ in the expansion
of $b$ at zero. One can impose $c_{03}=0$ and $\langle\beta\rangle=0$
together, possibly shrinking $\delta$. Specifically there is a second
normalized disk for the same equilibrium, with the same $g$ and the
same profiles, obtained by
$$
 \widetilde\theta=\theta+cq,\qquad \widetilde l=l+V(\psi),
 \qquad c=-c_{03},\qquad V(0)=0 ,
$$
with $V$ smooth. At $(\widetilde l,T_{cq}z)$ the new position and
strength are the old ones at $(l,z)$ and the new radial coefficient
is $\beta-2cI-GV_\psi$. The two gauges above hold in the new disk.

## The centered difference

For **every** disk already in these two gauges set
$$
 P(l,z)=\frac1{2\pi}\int_0^{2\pi}t\,(S-\langle S\rangle)(l,T_t z)\,dt,
 \qquad \beta_{\rm part}=\frac{p_{{\rm phys},\psi}}{\omega}P,\qquad
 H=\beta-\beta_{\rm part}.
$$
Then $\beta_{\rm part}$ is smooth, independent of $l$, has zero angular
mean and satisfies $\omega R\beta_{\rm part}
=p_{{\rm phys},\psi}(S-\langle S\rangle)$. In particular $H=\beta$
wherever the pressure slope is zero. The smooth $2\pi g$-periodic $H$
satisfies
$$
 (D+\omega R)H=0,\qquad \langle H\rangle=0,\qquad
 \int_0^{2\pi g}H(l,z)\,dl=0 .
$$

For $j\ge0$ write $H_j(l,\theta)$ for the ordinary coefficient of $r^j$
in $H(l,r\cos\theta,r\sin\theta)$ at $r=0$. There is one family of real
smooth $2\pi g$-periodic pairs for all degrees with
$$
 H_j(l,\theta)=\sum_{m=1}^j
    \big(a_{jm}(l)\cos(m\theta)+b_{jm}(l)\sin(m\theta)\big),\qquad
 (Da_{jm},Db_{jm})=mn(-b_{jm},a_{jm}).
$$
Take pairs zero outside $1\le m\le j$ with $j-m$ even. Each pair
vanishes identically or has constant strictly positive squared length.
Thus any present pair is active at every real center.

Either all the $H_j$ and all the pairs vanish, or some $H_j$ is nonzero
and there are coprime integers $p_*\ne0,\ h>0$ with $w=p_*/h$ on
$[0,\delta_0)$ for some $0<\delta_0\le\delta$. In that case only
multiples of $h$ occur as $m$. The first alternative permits a nonzero
flat function. No restriction on the sign of $w$ or the pressure
slope enters the result.

## Witnesses

There is a normalized disk with negative $n$, nonzero pressure slope
at zero, $c_{03}\ne0$ and nonzero mean of $\beta$ at the center.
Use the negative-sign example of 17 with flux translations.
There is also such a disk in the two gauges (with the last two
quantities now zero). To test the homogeneous equation separately take
$g=1,\ \omega=-1/2$ and
$H=(u^2-v^2)\cos l-2uv\sin l$ on $\psi<1$.
This periodic centered solution has a nonzero degree-two jet at
denominator two. It tests transport alone, without asserting a physical
disk realizing that mode.
