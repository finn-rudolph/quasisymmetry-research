# 43. The force-free multiplier is a smooth profile

**Exact source.** [9bf982ee, statement](../../knowledge/graph/9bf982ee.md)
and [public result 43](../../rounds/R24/formalization/companions.md#public-results).

> For J=lambda B, lambda is a smooth flux profile on the regular interval.

See [X162, force-free supplement](../../swarm/X162/force_free.md),
[X164, audit §4](../../swarm/X164/audit.md#4-equality-with-the-actual-rotation)
and [review, filling scope](../../swarm/X164/REVIEW.md#verdicts).
[Contract, item 9](../../rounds/R24/formalization/README.md#contract-for-english-and-lean)
fixes the domain of the profile.

**Theorem.** In any [angular filling](AngularRigidity.md) $U,\Gamma,B,p,s,I$,
let $\lambda:U\to\mathbb R$ be any function satisfying
$$
 \operatorname{curl}B(x)=\lambda(x)B(x)\qquad (x\in U).
$$
Then there exists a single $L\in C^\infty(I,\mathbb R)$ with
$$
 \lambda(x)=L(s(x))\qquad(x\in U\setminus\Gamma).
$$
This includes the case of constant pressure, when the force equation and
$B\ne0$ give such a multiplier. No prior constancy across the closed lines
of a torus is assumed. Smoothness of $L$ is asserted on the open interval
of regular labels only.

## Witnesses

The [resonant example of 41](AngularRigidity.md#witnesses) meets the
hypotheses with $\lambda=0$. There also exists an angular filling with
$p=0$ and $\operatorname{curl}B=\lambda B$ throughout $U$, with $\lambda$
nowhere zero there and taking different values at two points off the core.

For the latter test use cylindrical coordinates $(R,\varphi,z)$, put $q=R^2$
and take
$$
 s=(q-1)^2+4(2-q)z^2,\quad U=\{q<2,\ s<1/4\},\quad
 I=(0,1/4),\quad\Gamma=\{q=1,\ z=0\}.
$$
With $H(t)=4\sqrt{1-2t}$, the proposed field and multiplier are
$$
 B=-\frac{8(2-q)z}{R}e_R+\frac{H(s)}{R}e_\varphi+
       (4(q-1)-8z^2)e_z,\qquad \lambda=-\frac{16}{H(s)}.
$$
