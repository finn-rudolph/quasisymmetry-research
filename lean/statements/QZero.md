# Arcs without quadrupole (`QS.QZero`)

**Exact source.** M156's composition, §1, the cited result (C6), which restates the graph fact [8af2d63b] for an arc. [M156, composition.tex §1](../../swarm/M156/composition.tex) · [Graph entry 8af2d63b](../../knowledge/graph/8af2d63b.md) · [X73, zero_quadrupole.md](../../swarm/X73/zero_quadrupole.md)

> **(C6) Quadrupole-free axes** [8af2d63b] (exact | ACCEPTED, X73 REVIEW v6). *$C^k$ statement (the source's statement, with "on the arc"; internally checked):* let real $C^\infty$ data on an arc $A$ satisfy (L2) with $Q\equiv0$, $w_0\neq0$, and the rows of levels $\le4$ (any $h_F$). Then $k=K\bar K$ is constant on all of $A$, and so are $t$ and $a=g/K$.

It is used once, in §5 (Proposition 11, the case $Q\equiv0$ on $\Gamma$), on each arc $A_0$ with a flow box, where the data of the pair satisfy the levels $\le4$. The proof nodes state it as (L6). [The proof nodes, §3 (L6)](../../statements/N_proof_nodes.md)

The statement below is (C6) for the data of a pair ([the brief](../../swarm/M171/BRIEF.md)): the hypotheses "(L2) and the rows of levels $\le4$" are replaced by their cause, a $C^\infty$ pair with a profile near the arc. For such data they hold (M156 Lemma 10(b)). The curve of the pair need not be closed.

**Statement (arcs without quadrupole, `QS.QZero`).** Let $(\mathbf B,\mathbf u)$ be a $C^\infty$ pair along a curve $\Gamma$. Let $A$ be an arc of $\Gamma$ on which $|\mathbf B|=1$, parametrized by arclength $s\in(a,b)$ in the direction of $\mathbf B$, let $(T,e_1,e_2)$ be a positively oriented parallel frame along $A$, and let $(U,h,w)$ be a profile of $\mathbf B$ with $A\subset U$. Assume $Q(s)=0$ for all $s\in(a,b)$. Then

$$t=\frac1{K\bar K}\qquad\text{and}\qquad a=\frac gK$$

are constant on $(a,b)$.

## Definitions

Pairs along a curve, arcs, frames, the complex curvature $K$, the quadrupole $Q$, the function $g=K'+2\bar KQ$ and profiles are defined in the text of Level 2. The functions $t$ and $a$ are the first and the fourth coordinate of the frame quotient, defined in the text of the bridge. [The text of Level 2](Level2.md) · [The text of the bridge](Bridge.md)

**Remarks.** On an arc as in the statement $K\neq0$, by Level 2 ($4\operatorname{Im}(\bar Kg)=W\neq0$), so $t$ and $a$ are defined. With $Q\equiv0$, $g=K'$, the curvature of the arc is $\kappa=|K|=t^{-1/2}$, and $\operatorname{Im}a$ is its torsion: the statement says that the arc is a piece of a circular helix, or of a circle. The profile enters only through its existence; the hypothesis $W\neq0$ on $U$ is the source's $w_0\neq0$.

## Witnesses

- **`QS.QZero_witness`.** The hypotheses can be met: there exist a $C^\infty$ pair along a curve, an arc over a nonempty interval, a frame and a profile as in the statement, with $Q(s)=0$ at every point of the arc. Examples are helically symmetric vacuum fields whose axis is a circular helix with torsion $\tau_0\neq0$ and vanishing quadrupole; they exist by M126 Lemma 6.1(iii), with $W=4\kappa_0^2\tau_0$ and $h_F=-\tau_0^2$ on the axis. The curve cannot be closed here if the theory is right: on such an arc the conclusion and the Riccati identity (M156 Lemma 9) give $h_F=-\tau^2<0$ with $\tau=W/(4\kappa^2)$ the torsion, and along a closed curve M156's Theorem 1 gives $h_F>0$.
- **`QS.QZero_witness_axis`.** The hypotheses other than the profile can be met along a closed curve: there exist a closed embedded $C^1$ curve, a $C^\infty$ pair along it, an arclength parametrization of the curve in the direction of $\mathbf B$ with $|\mathbf B|=1$ on it, and a frame along it, such that $Q(s)=0$ and $K(s)=1$ for all $s$. Example: the unit circle and the toroidal field $\mathbf B=\nabla\varphi=(-y,x,0)/(x^2+y^2)$ with $\mathbf u=(-y,x,0)$, the pair of `QS.N_witness_pair`. For this field $W=0$ everywhere, so it has no profile.

`QS.QZero_witness_axis` is proved in Lean. `QS.QZero_witness` is not proved: the helical fields are given by Bessel functions or by the Cauchy–Kovalevskaya theorem, and the profile needs M156 Prop. 7(a). [The Lean proofs](../QS/Proofs/) · [M126, result.md §6.1](../../swarm/M126/lane/result.md)
