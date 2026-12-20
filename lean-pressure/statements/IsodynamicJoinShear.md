# J2. Magnetic shear at a rotational join

**Exact source.** [M280 B4.5 §2, J2](../../swarm/M280/proofs/B4.5.md#2-the-sub-companions),
[the shear statement and proof](../../swarm/M280/proofs/B4.5_shear.md),
[M280 review, extension of 0eb11dc3](../../swarm/M280/REVIEW.md#relation-to-the-graph)
and [0eb11dc3](../../knowledge/graph/0eb11dc3.md).

Use the [common frontier setting](VaryingFrontier.md#common-setting-for-b43-through-b45)
with the match given below $t_0$. Suppose the strength jet through
order **two** is a flux jet. Let $c_1(t),c_2(t)$ be the coefficients
of the [second joint form](JointBoozerAtlas.md#setting) on the ordered
coordinate vectors of $X_t$. Explicitly, at $y=X_t(0)$,
$$
 c_i(t)=\frac{\nabla s(y)\cdot (B(y)\times DX_t(0)e_i)}{|\nabla s(y)|^2},
 \qquad e_1=(1,0),\quad e_2=(0,1).
$$
Then the direction of this row changes to first order at the join,
$$
 c_1(t_0)c_2'(t_0)-c_2(t_0)c_1'(t_0)\ne0.
$$
Derivatives are with respect to the given label $t$.

## Witness

Use the [unit-strength shell of B4.5](FlatFrontier.md#witness)
with nonzero pairing, centered at $t_0=0$ and with the match below zero.
Its jet through order two is a flux jet.
