# B1. The regular band of a quasisymmetric filling

**Exact source.** [P1, B1](../../rounds/R25/rigidity_formalization/plan.md),
[M274 review, items 4, 6 and 7](../../swarm/M274/REVIEW.md#comparison-with-the-proved-results),
[primitive representations in `QS.Rigidity`](Rigidity.md#primitive-representations) and
[01, setting](JointBoozerAtlas.md#setting). This supplies the leafwise pressure
condition in [fc0f10e6](../../knowledge/graph/fc0f10e6.md).

**Theorem.** Let $U,\Gamma,B,p,s$ be a
[quasisymmetric filling](Rigidity.md#quasisymmetric-fillings). Write
$V=U\setminus\Gamma$, $J=s(V)$ and $S_t=\{x\in V:s(x)=t\}$.

1. On the open set $U$, $B,p$ are a smooth equilibrium with $B$ nowhere zero,
   $\operatorname{div}B=0$ and $(\operatorname{curl}B)\times B=\nabla p$.
2. On every $S_t$, $t\in J$, **every** system of
   [Boozer angles](Rigidity.md#boozer-angles) has smooth lifted inverse
   $X:\mathbb R^2\to\mathbb R^3$. The current is tangent to the surfaces,
   $\operatorname{curl}B\cdot\nabla s=0$ throughout $V$.
3. For some real $c>0$ one has $J=(0,c)$.
4. The restricted data $V,B,p,s,J$ form a
   [regular band](JointBoozerAtlas.md#setting) with joint charts on every
   surface. In particular $p(x)=p(y)$ whenever $x,y\in S_t$ for any $t\in J$.

The assertion of smoothness concerns each chart on its own surface. The pressure
may take the same value on different surfaces.

## Witness

Use the [varying-pressure example of 41](AngularRigidity.md#witnesses).
In cylindrical coordinates $(R,\varphi,z)$ put $q=R^2$ and
$$
 s=(q-1)^2+qz^2,\qquad U=\{s<1/4\},\qquad \Gamma=\{q=1,\ z=0\}.
$$
For every real $p_0$, take
$$
 B=-2Rz\,e_R+e_\varphi/R+(4(q-1)+2z^2)e_z,\qquad p=p_0-10s.
$$
This is a quasisymmetric filling in the sense of `QS.Rigidity`, with
$\nabla p\ne0$ everywhere on $V$.
