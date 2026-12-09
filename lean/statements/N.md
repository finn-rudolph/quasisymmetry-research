# (N): no quasisymmetric vacuum field has a closed elliptic axis

**Exact source.** M156's composition, §0: the setting, the paragraph "Ellipticity without $\psi$" and Corollary 2. [M156, composition.tex §0](../../swarm/M156/composition.tex)

> Let $\Gamma\subset\mathbb R^3$ be an embedded closed $C^1$ curve and $N$ an open neighbourhood of $\Gamma$. For $k\ge2$, a *$C^k$ pair along $\Gamma$* is a pair $(\mathbf B,\mathbf u)$ of real vector fields on $N$, with $\mathbf B\in C^k$ and $\mathbf u\in C^1$, such that
>
> $$\operatorname{curl}\mathbf B=0,\quad \operatorname{div}\mathbf B=0,\quad \operatorname{div}\mathbf u=0,\quad [\mathbf u,\mathbf B]=0,\quad \mathbf u\cdot\mathbf B=1\ \text{on }N;\qquad \mathbf B\neq0\ \text{and tangent to }\Gamma,\quad \mathbf u\parallel\mathbf B\ \text{on }\Gamma .$$
>
> [...] For $p\in\Gamma$ put $\beta_p(v,w)=\big\langle D_v(\mathbf B\times\mathbf u)(p),w\big\rangle$. [...] $\Gamma$ is *elliptic at $p$* if $\beta_p$ restricted to the normal plane $\Pi_p$ is definite, and *elliptic* if it is elliptic at every point.
>
> **Corollary 2** ((N) for $C^6$ pairs). Assume (T) at $h_F\neq0$. No $C^6$ pair along a closed curve is elliptic at a point of the curve.

The statement below differs from the corollary in two ways, both decided beforehand (the user, 8 Dec; [the brief](../../swarm/M168/BRIEF.md)). $\mathbf B$ is $C^\infty$ in place of $C^6$. The assumption (T) is dropped: it is an input of the proof of the corollary, with its own record [a282cf5c], and not a hypothesis of (N). The graph entry [2f15dd88] and the original problem state (N) for $C^2$ fields, with ellipticity at every point of the curve and through the Hessian of a primitive $\psi$; the relation is at the end of the next section. [Graph entry 2f15dd88](../../knowledge/graph/2f15dd88.md) · [The original (N)](../../swarm/M126/BRIEF.md)

**Statement ((N), `QS.N`).** Let $\Gamma$ be a closed embedded $C^1$ curve in $\mathbb R^3$ and let $(\mathbf B,\mathbf u)$ be a $C^\infty$ pair along $\Gamma$. Then $\Gamma$ is not elliptic at any of its points.

## Definitions

$\mathbb R^3$ carries the standard inner product $\langle\cdot,\cdot\rangle$, also written with a dot, and the cross product with $e_1\times e_2=e_3$ for the standard basis. A vector field on an open set $N\subset\mathbb R^3$ is a map $N\to\mathbb R^3$.

**Closed curves.** A *closed embedded $C^1$ curve* is a set $\Gamma=\gamma(\mathbb R)\subset\mathbb R^3$, where $\gamma:\mathbb R\to\mathbb R^3$ is $C^1$, has a period $L>0$ (so $\gamma(t+L)=\gamma(t)$ for all $t$), is injective on $[0,L)$, and has $\gamma'(t)\neq0$ for all $t$. At the point $p=\gamma(t)$ of $\Gamma$, the *tangent line* is $T_p\Gamma=\mathbb R\,\gamma'(t)$ and the *normal plane* is its orthogonal complement,

$$\Pi_p=\{v\in\mathbb R^3:\ \langle v,\gamma'(t)\rangle=0\}.$$

Both are determined by $\Gamma$ and $p$: they do not depend on the choice of $\gamma$, $L$ and $t$.

**Pairs.** Let $\Gamma$ be a closed embedded $C^1$ curve, and let $k\ge1$ be an integer, $\infty$, or $\omega$ (real-analytic). A *$C^k$ pair along $\Gamma$* consists of an open set $N\subset\mathbb R^3$ containing $\Gamma$ and two vector fields $\mathbf B$ and $\mathbf u$ on $N$, with $\mathbf B$ of class $C^k$ and $\mathbf u$ of class $C^1$, such that

- at every point of $N$: $\ \operatorname{curl}\mathbf B=0$, $\ \operatorname{div}\mathbf B=0$, $\ \operatorname{div}\mathbf u=0$, $\ [\mathbf u,\mathbf B]=0$, $\ \mathbf u\cdot\mathbf B=1$;
- at every point $p$ of $\Gamma$: $\ \mathbf B(p)\neq0$, $\ \mathbf B(p)\in T_p\Gamma$, and $\mathbf u(p)$ is a real multiple of $\mathbf B(p)$.

Here $[\mathbf u,\mathbf B]=(\mathbf u\cdot\nabla)\mathbf B-(\mathbf B\cdot\nabla)\mathbf u$ is the Lie bracket of vector fields. Only its vanishing is used, so the other sign convention gives the same pairs. The source defines pairs for $k\ge2$; the conditions involve first derivatives only, so they make sense for $k\ge1$, and the source's Corollary 3 uses $k=1$.

**Ellipticity.** Let $(\mathbf B,\mathbf u)$ be a pair along $\Gamma$ and $p$ a point of $\Gamma$. The field $\mathbf B\times\mathbf u$ is $C^1$ on $N$. Put

$$\beta_p(v,w)=\big\langle D(\mathbf B\times\mathbf u)(p)\,v,\ w\big\rangle,\qquad v,w\in\mathbb R^3,$$

where $D(\mathbf B\times\mathbf u)(p)\,v$ is the derivative of $\mathbf B\times\mathbf u$ at $p$ in the direction $v$. The curve $\Gamma$ is *elliptic at $p$* (for the pair) if $\beta_p$ is definite on the normal plane $\Pi_p$: either $\beta_p(v,v)>0$ for all nonzero $v\in\Pi_p$, or $\beta_p(v,v)<0$ for all nonzero $v\in\Pi_p$. Exchanging $\mathbf B\times\mathbf u$ for $\mathbf u\times\mathbf B$ exchanges the two cases, so the order of the factors does not matter.

**The meaning of the conditions.** $\mathbf B$ is a vacuum magnetic field near $\Gamma$, and $\Gamma$ is one of its field lines. The conditions on $\mathbf u$ imply $\mathbf u\cdot\nabla|\mathbf B|=0$: $\mathbf u$ is a quasisymmetry of $\mathbf B$. The one-form $(\mathbf B\times\mathbf u)\cdot d\mathbf x$ is closed, because

$$\operatorname{curl}(\mathbf B\times\mathbf u)=[\mathbf u,\mathbf B]+\mathbf B\operatorname{div}\mathbf u-\mathbf u\operatorname{div}\mathbf B=0,$$

and $\mathbf B\times\mathbf u$ vanishes on $\Gamma$. Its integral around $\Gamma$ is zero, since $\mathbf B\times\mathbf u$ vanishes on $\Gamma$, so on a tube around $\Gamma$ it is $d\psi$ for a $C^2$ function $\psi$, the flux function. Then $\mathbf B$ and $\mathbf u$ are tangent to the level sets of $\psi$, every point of $\Gamma$ is a critical point of $\psi$, and $\beta_p$ is the Hessian of $\psi$ at $p$; in particular $\beta_p$ is symmetric. If $\Gamma$ is elliptic at every point, the level sets of $\psi$ near $\Gamma$ are nested tori around the magnetic axis $\Gamma$. (N) says that this never happens, already when ellipticity is asked at one point only.

**Relation to the other forms of (N).** A $C^1$ field with $\operatorname{curl}\mathbf B=0$ and $\operatorname{div}\mathbf B=0$ is $C^\infty$ (Weyl's lemma), so a $C^1$ pair is a $C^\infty$ pair, and (N) as stated here gives (N) for $C^k$ pairs with every $k\ge1$: the $C^6$ form of Corollary 2 and the $C^2$ form of [2f15dd88]. Weyl's lemma is not part of this statement. Ellipticity at one point is a weaker hypothesis than ellipticity at every point, so the statement here is stronger than that of [2f15dd88] in this respect.

## Witnesses

The three examples below share a curve and a neighbourhood: $\Gamma$ is the unit circle in the plane $z=0$, $\gamma(t)=(\cos t,\sin t,0)$ with $L=2\pi$, and $N=\{(x,y,z):x^2+y^2>0\}$ is the complement of the $z$-axis. Write $s=x^2+y^2$ and $\mathbf K=(-y,x,0)$, the rotation field about the $z$-axis.

- **`QS.N_witness_pair`.** There exist a closed embedded $C^1$ curve and a $C^\infty$ pair along it. So the hypotheses of (N) other than ellipticity can be met. Example: $\mathbf B=\mathbf K/s$, the field of a current along the $z$-axis, and $\mathbf u=\mathbf K$. For this pair $\mathbf B\times\mathbf u=0$.
- **`QS.N_witness_elliptic`.** There exist a closed embedded $C^1$ curve $\Gamma$, an open set $N\supset\Gamma$ and fields $\mathbf B\in C^\infty$, $\mathbf u\in C^1$ on $N$ that satisfy every condition of a pair except $\operatorname{curl}\mathbf B=0$, with $\operatorname{curl}\mathbf B\neq0$ at some point of $N$, such that $\Gamma$ is elliptic at every point. So ellipticity can hold, and (N) is false without the vacuum condition. Example: $\mathbf u=\mathbf K$ and $\mathbf B=\big((-y-xz)/s,\ (x-yz)/s,\ s-1\big)$, an axisymmetric field with a current. Here $\mathbf B\times\mathbf u=-\nabla\psi$ with $\psi=\tfrac14(s-1)^2+\tfrac12z^2$, $\operatorname{curl}\mathbf B=(2+1/s)\,(y,-x,0)$, and at $p=(x,y,0)\in\Gamma$, for $v=a\,(x,y,0)+b\,(0,0,1)$ in $\Pi_p$, $\beta_p(v,v)=-2a^2-b^2$.
- **`QS.N_witness_elliptic_vacuum`.** There exist a closed embedded $C^1$ curve $\Gamma$, an open set $N\supset\Gamma$ and fields $\mathbf B\in C^\infty$, $\mathbf u\in C^1$ on $N$ that satisfy every condition of a pair except $[\mathbf u,\mathbf B]=0$, with $[\mathbf u,\mathbf B]\neq0$ at some point of $N$, such that $\Gamma$ is elliptic at some point. So (N) is false without the bracket condition, even for a vacuum field. Example: $\mathbf B=\mathbf K/s$ and $\mathbf u=\mathbf K+(xz,\ yz,\ 1-s-z^2)$. Here $[\mathbf u,\mathbf B]=(2yz/s,\,-2xz/s,\,0)$, which is nonzero at $(1,0,1)$, and at $p=(1,0,0)$, $\beta_p(v,v)=-2v_x^2-v_z^2$ for $v=(v_x,0,v_z)$ in $\Pi_p$.

The three witnesses are proved in Lean, with these examples. The formulas above are also checked in exact arithmetic by a script. [The Lean proofs](../QS/Proofs/) · [The script](../../swarm/M168/check_witnesses.py)
