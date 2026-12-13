# M181 · Continuing a rotation through one isodynamic torus

Fable 5.2 xhigh in the repository, cores 12–15, 2 GB locally, cluster available, up to 4 h.
Follow [LANE](../../rules/LANE.md) and [COMMON](../../rules/COMMON.md).

## The problem

Smooth Euclidean MHS: $B\ne0$, $\operatorname{div}B=0$, $J\times B=\nabla p$. Let compact regular magnetic tori $T_s$, the level sets of a smooth first integral $s\in(-\epsilon,\epsilon)$, be nested, with $p$ constant on each. Assume $|B|$ is constant on $T_0$, and for $s\ne0$ each $T_s$ is **angular** as in [5a3f3149](../../knowledge/graph/5a3f3149.md). That is, $F=|B|^2$ varies on $T_s$ and in joint Boozer angles depends on one primitive phase. A priori the lines on the two sides may differ. Let $K_\pm$ be the primitive generators and $A=B\cdot K$, $B\times K=w\,\nabla s$. Suppose a Euclidean rotation field $R$ with least period $2\pi$ equals $K_-$ for $s<0$, so $B$ and the $T_s$ are $R$-invariant there. Keep two questions apart.

* **(L) Line.** Is the primitive line for $s>0$ the line of $R$? If not, the rotation cannot continue: $F$ would be invariant under two independent translations of each outer torus.
* **(R) Rotation.** Suppose the line is common, so $K$ is one smooth field across $T_0$ and $K-R$ is flat on $T_0$. Is $K=R$ for small $s>0$?

Measure the **transverse order** $j\in\{1,2,\dots,\infty\}$ as the least vanishing order at $s=0$ of a nonzero-frequency Fourier coefficient of $F$ in smooth period coordinates. These coefficients are smooth across $T_0$, so $j$ is the same from both sides. Treat $A(0)=0$ and $A(0)\ne0$ separately.

This is graph question [19da6db2](../../knowledge/graph/19da6db2.md). In [X162 REVIEW, open question 2 and the last paragraph](../X162/REVIEW.md#L164) this is a proposed extension. The accepted angular filling theorem assumes nonconstant strength on **every** regular torus.

## What is known

* **Line at finite order.** For $j<\infty$ one coefficient is nonzero on both punctured sides by Taylor's formula, so (L) holds ([X162 REVIEW l. 171](../X162/REVIEW.md#L171); persistence argument in [X162 geometry §1](../X162/geometry.md)).
* **Why the existing continuation stops.** Across a regular torus with $A\ne0$ the step is [S6 App. A, 553–620](../../rounds/R22/strategy/strategy.tex#L553), accepted in [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122). It is a Carleman estimate whose transport bound $t\|a\|\lesssim\|La\|$ needs the field-line binormal $L$ to be transverse to $T_0$. Here $(B\times\nabla_B B)\cdot\nabla s=\tfrac12(B\times\nabla F)\cdot\nabla s$. On an isodynamic torus $L$ is tangent wherever the curvature is nonzero, so the weight cannot be chosen. On $T_s$ the transversality is $O(s^j)$. [X162 geometry §5](../X162/geometry.md#L148) and [X155 one_leaf §4](../X155/one_leaf.md#L89) use $d_SF\ne0$ on the joining torus at exactly this point.
* **Zero pairing.** [X155](../X155/REVIEW.md) (ACCEPTED, graph [776ed0e6](../../knowledge/graph/776ed0e6.md)) continues the rotation from flat agreement at a regular angular torus with $A=0$ and nonconstant strength. It uses a rotational reference, fixed azimuthal modes and a degree-21 angular polynomial whose top coefficient must have finite flux order. The system (12)–(16) of [determinant.md](../X155/determinant.md) holds for general $A$. The low-mode limit (7)–(8) and [geometry.md §§2–3](../X155/geometry.md) use $A=0$ on the join. Its ratio is
  $$F_*=\frac HJ=\frac{\rho\,T\log|B|^2}{2(k-\eta z)},$$
  using $g-\eta t=\tfrac12(1+\eta)T\log|B|^2$. Hence an isodynamic join gives exactly $F_*=O(\xi^j)$. Strength variation on the join is used once: [geometry.md l. 62](../X155/geometry.md#L62), and the same line in the [referee's check, l. 87](../X155/REVIEW.md#L87). By the brief writer's [notes](BRIEF_NOTES.md#first-test), this case is repairable and $j=1$ always when $A(0)=0$. **Check this first.**
* **What the rotational side allows (CLAIM, brief writer).** On an isodynamic torus of the rotational side, $w(0)\ne0$: otherwise $|B|=|A|/\rho$ on a torus of revolution. Write the side by the Grad–Shafranov equation. The first tests suggest high-order isodynamicity with nonzero pairing and a possible family of local axisymmetric isodynamic shells with one free profile. Treat these as candidates. Check any analytic argument you use independently, including the closing integral, regularity and the turning points. Numerical convergence alone cannot establish existence. See [notes, first test](BRIEF_NOTES.md#first-test) and [isodynamic_jets.py](brief/isodynamic_jets.py). The case $j=\infty$ is therefore not excluded formally. Whether a side can be flat isodynamic at $T_0$ while $F$ varies on the tori $s<0$ is not known.
* **Downstream.** Once one outer shell has $K=R$, [22ddbfcd](../../knowledge/graph/22ddbfcd.md) carries it through the next angular interval. Magnetic-time analyticity is [6102a54e](../../knowledge/graph/6102a54e.md).

## What is wanted

1. **(R) at $A(0)=0$.** Verify or refute the repair. Then state (L) and (R) for every isodynamic torus with zero pairing.
2. **(R) at $A(0)\ne0$ and $j<\infty$.** This is the core. Prove continuation, or isolate the exact obstruction. A precise conditional statement is also useful, for example one excluding a named finite set of special meridians. Choose the route. Natural candidates:
   * Extend X155 to $A\ne0$. That means redoing the fixed-mode limit and the finite flux order of both factors of $a_{21}$ when $F_*=O(\xi^j)$.
   * Use a quantitative or degenerate-weight version of the S6 estimate. It would trade the $O(s^j)$ transversality on $T_s$ against flatness of $K-R$; this is X162's suggested test.

   Check early whether a route actually controls the high modes.
3. **(L) and (R) at $j=\infty$.** Say exactly what is open. Is a smooth rotational side with $F$ varying on every $T_{s<0}$ and isodynamic to all orders at $T_0$ possible? If so, which methods fail there and why? Relate the remaining case to the interior-shell question [3899a3d5](../../knowledge/graph/3899a3d5.md). Pursue an explicit counterexample if a promising route emerges.

**If (R) holds for $j<\infty$:** then [19da6db2](../../knowledge/graph/19da6db2.md) is answered. X162's theorem then allows isolated isodynamic tori of finite order. Counterexamples can remain only at $j=\infty$, among accumulating isodynamic tori, or on isodynamic intervals. The first is an interior-shell problem glued flatly to a rotational field: a non-rotational QS shell, with the same line or another one, whose inner boundary has rotational, formally isodynamic jets.

**If it fails:** the lane identifies a concrete local mechanism, a degenerate angular polynomial or a characteristic transport, on specific isodynamic meridians. That mechanism is where a non-symmetric continuation would have to live.

## Reading

[X162 geometry §5](../X162/geometry.md#L144) · [S6 App. A](../../rounds/R22/strategy/strategy.tex#L553) · [X155 continuation](../X155/continuation.md), [determinant](../X155/determinant.md), [geometry](../X155/geometry.md) and the [review](../X155/REVIEW.md) · [brief notes](BRIEF_NOTES.md).

Started 2026-12-13 11:09 workstation time. Finish by 2026-12-13 15:09.
