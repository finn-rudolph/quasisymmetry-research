# B4.4c. Nonzero pairing at a finite-order isodynamic join

**Exact source.** [M280 B4.4 §§2, 4–5](../../swarm/M280/proofs/B4.4.md#2-the-split-of-b44)
with the joining orbit of [M287 §1.3 A1](../../swarm/M287/proof.md)
and [its review, Important 2](../../swarm/M287/REVIEW.md#important),
[M181 Theorem 2](../../swarm/M181/proof.md#statement),
[34](ZeroPairingJoin.md), [f78b2eda](../../knowledge/graph/f78b2eda.md).

Assume the [common setting and isodynamic join condition](IsodynamicZeroPairingJoin.md#common-setting).
Suppose $A(t_0)\ne0$. Let $X_t$ be a smooth joint family on $I$ in which
the given action is [translation by $(N,M)$](FamilyTranslation.md#setting)
for fixed coprime integers $M,N$, including at $t_0$.

Assume that for some finite $j\ge1$ the function
$$
 u\longmapsto
 \left.\partial_t^j |B(X_t(u))|^2\right|_{t=t_0}
$$
is nonconstant on $\mathbb R^2$. No order is prescribed and all
derivatives here keep the lifted angles fixed.

Then for every open interval $D$ with $t_0\in D\subseteq I$ there exists
an open interval $E$ with $t_0\in E\subseteq D$ on whose full leaves
$K=R$. Flat agreement is required only on the joining torus.
There is no speed, shear, resonance or pressure-gradient hypothesis.

## Witness

The [vacuum collar with $m=1$](IsodynamicZeroPairingJoin.md#a-pair-of-vacuum-collars)
has $D=I$, $t_0=0$, $p=0$, $A=a=1$, $\Psi=s$, $K=R$ throughout,
unit squared strength on $S$ and a nonconstant first derivative.
In the indicated joint family take $M=1$, $N=0$.
