# Level 2 of the expansion along the axis (`QS.Level2`)

**Exact source.** M156's composition, §1: the paragraphs "Axis data" and "A $C^6$ flow box", and the cited result (C2). [M156, composition.tex §1](../../swarm/M156/composition.tex)

> **Axis data.** Let $A_0$ be a compact arc of a field line with $|\mathbf B|=1$ on $A_0$. Take arclength $s$, a positively oriented parallel (Bishop) frame $(T,e_1,e_2)$, $\zeta=y_1+iy_2$ for $x=\gamma(s)+y_1e_1+y_2e_2$, and $K=\kappa_1+i\kappa_2=\kappa e^{i\Theta}$ with $T'=\kappa_1e_1+\kappa_2e_2$ [...]. The frame is unique up to a constant rotation. Near $A_0$, $\mathbf B=\nabla\chi$ with $\chi=s+\sum_{2\le n\le k+1}q_n+o(|y|^{k+1})$, $q_n$ the part of $\chi(\gamma(s)+y)$ homogeneous of degree $n$ in $\zeta,\bar\zeta$, and $q_n=P_n+\frac12(c_n\bar\zeta^n+\bar c_n\zeta^n)$ with $P_n$ divisible by $\zeta\bar\zeta$; $Q:=c_2$, $g:=K'+2\bar KQ$. For a real field $\bar K,\bar Q,\bar g$ are the complex conjugates of $K,Q,g$.
>
> **A $C^6$ flow box along $A_0$** is the restriction of a $C^6$ field $\mathbf B$ with $\operatorname{curl}\mathbf B=\operatorname{div}\mathbf B=0$ to a neighbourhood $U$ of $A_0$ on which $W\neq0$, $H=h(F,G)$ and $W=w(F,G)$, with $h,w\in C^4$ near $(1,0)$.
>
> **(C2) Level 2** (M126 Theorem 3(a) = M145 (11); ACCEPTED). *$C^6$ statement:* on $A_0$, with $h_F:=\partial_Fh(1,0)$,
> $$K'=g-2\bar KQ,\qquad g'=h_FK-2\bar gQ,\qquad 4\operatorname{Im}(\bar Kg)=w_0:=W|_{A_0},\tag{L2}$$
> and $h(1,0)=0$.

The same result is Theorem 3(a) of M126 and (L1) of the proof nodes, both for a pair along an arc. [M126, result.md §4.1–4.2](../../swarm/M126/lane/result.md) · [The proof nodes, §3](../../statements/N_proof_nodes.md)

The statement below differs from (C2) in two ways, both decided beforehand ([the brief](../../swarm/M171/BRIEF.md)). The field is $C^\infty$ in place of $C^6$, and it is the first field of a $C^\infty$ pair $(\mathbf B,\mathbf u)$, the notion of (N), in place of a bare curl-free and divergence-free field. The curve of the pair need not be closed: the proof nodes state (L1) for a pair along an arc.

**Statement (Level 2, `QS.Level2`).** Let $(\mathbf B,\mathbf u)$ be a $C^\infty$ pair along a curve $\Gamma$. Let $A$ be an arc of $\Gamma$ on which $|\mathbf B|=1$, parametrized by arclength $s$ in the direction of $\mathbf B$, and let $(T,e_1,e_2)$ be a positively oriented parallel frame along $A$. Let $(U,h,w)$ be a profile of $\mathbf B$ with $A\subset U$. Then the complex curvature $K$ and the function $g=K'+2\bar KQ$ are differentiable along $A$, and at every point of $A$

$$K'=g-2\bar KQ,\qquad g'=h_F\,K-2\,\bar g\,Q,\qquad 4\operatorname{Im}(\bar K g)=W,\qquad h(1,0)=0 .$$

Here $Q$ is the quadrupole of $\mathbf B$ along $A$ in the frame, $h_F=\partial_Fh(1,0)$, a bar is the complex conjugate and a prime is the derivative in $s$. All of these are defined in the next section.

## Definitions

$\mathbb R^3$, its inner product and cross product, vector fields, and $C^k$ pairs are as in the text of (N). [The text of (N)](N.md)

**Pairs along a curve.** In the text of (N) a pair is defined along a closed embedded $C^1$ curve. Here a *$C^\infty$ pair along a curve $\Gamma$* is the same notion for any curve $\Gamma=\gamma(\mathbb R)$, $\gamma:\mathbb R\to\mathbb R^3$: an open set $N\supset\Gamma$ and fields $\mathbf B\in C^\infty(N)$, $\mathbf u\in C^1(N)$ with $\operatorname{curl}\mathbf B=0$, $\operatorname{div}\mathbf B=0$, $\operatorname{div}\mathbf u=0$, $[\mathbf u,\mathbf B]=0$, $\mathbf u\cdot\mathbf B=1$ on $N$, and at every point $\gamma(t)$: $\mathbf B\ne0$, $\mathbf B\in\mathbb R\,\gamma'(t)$, and $\mathbf u$ a real multiple of $\mathbf B$. These conditions force $\gamma'(t)\neq0$ for all $t$. The curve may be closed, or an arc.

**The functions $F,G,H,W$.** For a vector field $\mathbf B$ and a function $f$, $\mathbf B(f)=\mathbf B\cdot\nabla f$ is the derivative of $f$ along $\mathbf B$. Put

$$F=|\mathbf B|^2,\qquad G=\mathbf B(F),\qquad H=\mathbf B(G),\qquad W=\det(\nabla F,\nabla G,\mathbf B)=(\nabla F\times\nabla G)\cdot\mathbf B .$$

**Arcs.** An *arc of $\Gamma$ on which $|\mathbf B|=1$, parametrized by arclength in the direction of $\mathbf B$*, is a map $\sigma$ from an open interval $(a,b)$ to $\Gamma$ with

$$\sigma'(s)=\mathbf B(\sigma(s)),\qquad |\mathbf B(\sigma(s))|=1\qquad\text{for all }s\in(a,b).$$

So $\sigma$ is a piece of a field line of $\mathbf B$, and $T:=\sigma'$ is its unit tangent. "At every point of $A$" means at every $s\in(a,b)$, and a function along $A$ is a function of $s$.

**Frames.** A *positively oriented parallel frame* (a Bishop frame) along $A$ is a pair of maps $e_1,e_2:(a,b)\to\mathbb R^3$ such that at every $s$: $T$ is differentiable, $(T,e_1,e_2)$ is an orthonormal basis with $e_2=T\times e_1$, and $e_1$, $e_2$ are differentiable with

$$e_1'=-\langle T',e_1\rangle\,T,\qquad e_2'=-\langle T',e_2\rangle\,T .$$

Such frames exist along every arc of a $C^2$ curve and differ by a constant rotation about $T$; neither fact is part of the statement, which holds for every frame.

**The complex curvature.** $K=\kappa_1+i\kappa_2$ with $\kappa_j=\langle T',e_j\rangle$; so $T'=\kappa_1e_1+\kappa_2e_2$.

**The quadrupole.** Let $M_{jk}(s)=\langle D\mathbf B(\sigma(s))\,e_j(s),\,e_k(s)\rangle$ for $j,k\in\{1,2\}$, where $D\mathbf B(p)\,v$ is the derivative of $\mathbf B$ at $p$ in the direction $v$. Put

$$Q=\tfrac14\,(M_{11}-M_{22})+\tfrac i4\,(M_{12}+M_{21}).$$

Since $\operatorname{curl}\mathbf B=0$, $M_{12}=M_{21}$ and $Q=\tfrac14(M_{11}-M_{22})+\tfrac i2M_{12}$. This is the source's $Q=c_2$: if $\mathbf B=\nabla\chi$ near $\sigma(s)$, the part of degree 2 in $y$ of $\chi(\sigma(s)+y_1e_1+y_2e_2)$ is $\tfrac12\sum_{j,k}M_{jk}y_jy_k=p\,\zeta\bar\zeta+\tfrac12(Q\bar\zeta^2+\bar Q\zeta^2)$ with $\zeta=y_1+iy_2$ and $p=\tfrac14(M_{11}+M_{22})$.

**The function $g$.** $g=K'+2\bar KQ$.

**Profiles.** A *profile* of $\mathbf B$ is a triple $(U,h,w)$ of an open set $U\subset\mathbb R^3$ and two real functions $h,w$ of two real variables such that

- $W\neq0$, $\ H=h(F,G)$ and $W=w(F,G)$ at every point of $U$;
- $h$ and $w$ are $C^\infty$ at the point $(1,0)$ (for every $k$, $C^k$ on some neighbourhood of $(1,0)$, which may depend on $k$), and $w(1,0)\neq0$.

On an arc $A\subset U$ as above $F=1$ and $G=0$, so $(1,0)$ is the value of $(F,G)$ on $A$. The first-order constant of the profile is $h_F=\partial_Fh(1,0)$, the derivative of $h$ in its first variable.

**Remarks.** The equation $K'=g-2\bar KQ$ is the definition of $g$; in the statement it says that $K$ is differentiable. $W$ is constant on $A$, and its value is the source's $w_0$; the statement gives $4\operatorname{Im}(\bar Kg)=W(\sigma(s))$ at each $s$. Since $W\neq0$ on $U$, the third equation shows $K\neq0$ on $A$: the arc has positive curvature.

## Witnesses

- **`QS.Level2_witness`.** There exist a closed embedded $C^1$ curve $\Gamma$, a $C^\infty$ pair along $\Gamma$, an arc of $\Gamma$ over a nonempty interval $(a,b)$ on which $|\mathbf B|=1$, parametrized by arclength in the direction of $\mathbf B$, a positively oriented parallel frame along it, and a profile $(U,h,w)$ of $\mathbf B$ with the arc inside $U$. So the hypotheses of Level 2 can be met, also along a closed curve. Example: the unit circle in the plane $z=0$ and the axisymmetric field $\mathbf B=\nabla\big(\varphi+z\log R\big)$ on $\{R>0\}$ with $\mathbf u=(-y,x,0)$, where $(R,\varphi,z)$ are cylindrical coordinates; on the circle $\mathbf B=(-y,x,0)$, $W=-4$, $K=1$, $Q=-\tfrac i2$ in the frame $e_1=-(x,y,0)$, $e_2=(0,0,1)$, and $h_F=1$. For this field $F$, $G$, $H$, $W$ are functions of $(s,z)=(x^2+y^2,z)$, and the map $(s,z)\mapsto(F,G)$ has an invertible derivative at $(1,0)$; so by the inverse function theorem $H$ and $W$ are $C^\infty$ functions of $(F,G)$ near the circle. The functions $h$, $w$ are not elementary.
- **`QS.Bridge_witness_axis`** (in the text of the bridge) is the same without the profile, with the values $K=1$, $Q=-\tfrac i2$ on the whole circle.

Both are proved in Lean, with the example above; `QS.Level2_witness` is derived from `QS.Bridge_witness`, which has the same example and the same profile. [The text of the bridge](Bridge.md) Level 2 itself on the example is also proved in Lean, for every profile around a point of the circle (`QS.AxisWitness.level2_B1`, a lemma used by no statement); there $g=-i$, $W=-4$ and $h_F=1$. The same values are found in exact arithmetic by a script (its case A0). [The Lean proofs](../QS/Proofs/) · [The script](../../swarm/M171/check/convention_check.py)
