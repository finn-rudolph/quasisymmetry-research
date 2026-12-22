# B2. Variation of strength near the axis

**Exact source.** [P1, B2](../../rounds/R25/rigidity_formalization/plan.md),
the two-ray argument in [X186 §1](../../swarm/X186/proof.md#1-statement-and-reduction-to-a-regular-torus)
and [its check §1](../../swarm/X186/review/check.md#1-the-first-possible-failure),
[graph df0ad718](../../knowledge/graph/df0ad718.md) and
[conclusion 3 of `QS.Rigidity`](Rigidity.md). We give the form of the argument using only
the enclosing levels of the flux label.

**Theorem.** Let $U$ be open in Euclidean three-space. Let $B$ be a smooth
nowhere-zero field and $p$ a smooth real function on $U$ with
$$
 \operatorname{div}B=0,\qquad (\operatorname{curl}B)\times B=\nabla p.
$$
Take a magnetic axis $\Gamma$ and a regular flux label $s$ as in the
[axis and label conditions of `QS.Rigidity`](Rigidity.md#quasisymmetric-fillings).
Thus $\Gamma$ is an embedded periodic orbit of $B$ and the label includes
the compact enclosing neighbourhood and shrinking conditions. Put
$V=U\setminus\Gamma$, $J=s(V)$ and $S_t=\{x\in V:s(x)=t\}$.
Suppose $p$ is constant on each $S_t$, $t\in J$. No solid parametrization,
angles or phase condition is required.

Then there exists $t_0\in J$ such that for every $t\in J$ with $t\le t_0$
there are $x,y\in S_t$ with $|B(x)|\ne |B(y)|$.

## Witness

For every $p_0\in\mathbb R$ the [example of B1](FillingBand.md#witness)
satisfies these hypotheses, including leafwise pressure, and has
$\nabla p\ne0$ everywhere off the axis in $U$.
