# B4.3. Continuation at a varying surface

**Exact source.** [M280 split §§2–3, B4.3](../../swarm/M280/split.md#3-the-companions)
and [its proof](../../swarm/M280/proofs/B4.3.md), from
[X186 §1, local assertion](../../swarm/X186/proof.md#1-statement-and-reduction-to-a-regular-torus),
[22ddbfcd](../../knowledge/graph/22ddbfcd.md) and
[cb833b77](../../knowledge/graph/cb833b77.md).

## Common setting for B4.3 through B4.5

Take a [regular band and a translation](FamilyTranslation.md#setting)
$(\Phi,Z)$ by $(N,M)$ in one smooth joint family $X_t$ over $I$.
Each $S_t$ is [quasisymmetric](Rigidity.md#quasisymmetry-on-a-flux-surface).
Its chart, coprime pair and smooth periodic profile can be chosen separately
on each surface. The profile may be constant.

Fix $o\in\mathbb R^3$, a unit $e$, $R(x)=e\times(x-o)$ and $t_0\in I$.
Assume one of the following holds.

* $Z=R$ on every $S_t$ with $t\in I$ and $t<t_0$.
* $Z=R$ on every $S_t$ with $t\in I$ and $t>t_0$.

For $j\ge 0$ put
$$
 f_j(u)=\left.\frac{d^j}{dt^j}|B(X_t(u))|^2\right|_{t=t_0},
 \qquad u\in\mathbb R^2.
$$
Order zero is the value. The strength jet through $n$ is a **flux jet**
if each $f_j$ for $0\le j\le n$ is independent of $u$.
**Continuation** means there exists a nonempty open interval
$t_0\in E\subseteq I$ such that $Z=R$ everywhere on $S_t$ for every
$t\in E$. It concerns the same oriented generator in the given family.

## Theorem

In this setting, if $f_0$ is nonconstant, continuation holds.

## Witness

Use the [resonant band](FamilyTranslation.md#witness) at any constant
pressure with $o=0$ and $e=e_z$. In a single family with translation
by $(0,1)$ given by positive vertical rotation, every $t_0\in I$ satisfies
the hypotheses, with agreement on both sides and $f_0$ nonconstant.
