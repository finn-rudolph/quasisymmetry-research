# The bridge from a pair to the reduced system (`QS.Bridge`)

**Exact source.** M156's composition: the cited results (C1) and (C3) of §1, and Lemma 10(a) of §4, which combines them. [M156, composition.tex §1, §4](../../swarm/M156/composition.tex)

> **(C3)** (ii) *The chart* [...]. Put
> $$t=\frac1{K\bar K},\quad a=\frac gK,\quad c=\frac{Q\bar K}K,\quad d=\frac{\bar QK}{\bar K},\quad u=\frac{Q'}Q,\quad v=\frac{\bar Q'}{\bar Q},\quad \eta=\frac12\Big(\frac{Q''}Q-\frac{\bar Q''}{\bar Q}\Big),$$
> $M=(\mathbb C^*)^3_{t,c,d}\times\mathbb C^4_{a,u,v,\eta}$ and $\Lambda=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$. There are a vector field $D$ on $M$ with components in $\Lambda$ and $R_1,\dots,R_8\in\Lambda$ [...] (the *eight fixed-profile rows*). Their coefficients are polynomial in $\delta$ and the constants. [...] *$C^k$ statement:* let $K,\bar K,g,\bar g\in C^1$ and $Q,\bar Q\in C^3$ on an interval satisfy (L2) and its barred form, $\delta:=K\bar g-\bar Kg\neq0$ constant, C3 $=W_{11}=0$, and $K\bar KQ\bar Q\neq0$. Then $P=(t,c,d,a,u,v,\eta)$ is $C^1$ and $P'=D(P)$. If moreover $Q\in C^6$ and the eight rows hold, then $R_j(P)=0$.
>
> **Lemma 10** (the orbit, and the bootstrap). In the situation of Proposition 8(d): (a) on every arc $A\subset A_0$ with $Q\neq0$ on $A$, $P\colon A\to M$ is $C^\infty$, $P'=D(P)$ and $R_j(P)=0$ ($j=1,\dots,8$), with $D,R_j$ at the field's own constants (real, $w_0\neq0$). $K,g,Q$ are $C^\infty$ on $A$.

The same statement is (R1) of the proof nodes, and the first item of the list "Axioms first, discharged later" of the round's strategy. [The proof nodes, §4 (R1)](../../statements/N_proof_nodes.md) · [Round 19 strategy, §4.5](../../rounds/R19/strategy/strategy.tex)

The statement below differs from Lemma 10(a) in three ways, decided beforehand ([the brief](../../swarm/M171/BRIEF.md)). The pair is $C^\infty$ in place of $C^6$, so no bootstrap is needed and only the differentiability of $P$ is stated. Of the eight rows only the first four are stated, $R_0,\dots,R_3$ in the numbering of the frozen data (the source's $R_1,\dots,R_4$); they are the rows of $(T^*_4)$. The curve of the pair need not be closed, and a profile near the arc is a hypothesis in place of the flow box of Proposition 8(d).

**Statement (the bridge, `QS.Bridge`).** Let $(\mathbf B,\mathbf u)$ be a $C^\infty$ pair along a curve $\Gamma$. Let $A$ be an arc of $\Gamma$ on which $|\mathbf B|=1$, parametrized by arclength $s\in(a,b)$ in the direction of $\mathbf B$, let $(T,e_1,e_2)$ be a positively oriented parallel frame along $A$, and let $(U,h,w)$ be a profile of $\mathbf B$ with $A\subset U$. Assume $Q(s)\neq0$ for all $s\in(a,b)$. Let $\kappa$ be the tuple of the fourteen constants of the profile, and let $D$ and $R_0,R_1,R_2,R_3$ be the derivation and the rows of the chart at $\kappa$. Then for every $s\in(a,b)$ at which the frame quotient $P(s)$ is a point of the chart:

$$P_\xi'(s)=(D\xi)(P(s))\quad\text{for each of the seven coordinates }\xi,\qquad R_j(P(s))=0\quad(j=0,1,2,3).$$

In particular each coordinate $P_\xi$ of $P$ is differentiable at $s$. Since $Q(s)\neq0$, the frame quotient is a point of the chart at $s$ if and only if $K(s)\neq0$; by Level 2 this holds at every $s$.

## Definitions

Pairs along a curve, the functions $F,G,H,W$, arcs, frames, the complex curvature $K$, the quadrupole $Q$, the function $g$ and profiles are defined in the text of Level 2. [The text of Level 2](Level2.md)

The chart $U_{\rm ch}=\{(t,c,d,a,u,v,\eta)\in\mathbb C^7: tcd\neq0\}$, its coordinate ring $\mathcal O=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$, the tuple $\kappa\in\mathbb C^{14}$ of constants, the derivation $D$ of $\mathcal O$ at $\kappa$ and the rows $R_0,\dots,R_3\in\mathcal O$ at $\kappa$ are defined in the text of $(T^*_4)$. (The source writes $M$ and $\Lambda$ for $U_{\rm ch}$ and $\mathcal O$.) [The text of $(T^*_4)$](TStar4.md)

**The frame quotient.** Along an arc with a frame, with $K,Q,g$ as in the text of Level 2 and bars the complex conjugates,

$$P=(t,c,d,a,u,v,\eta)=\Big(\frac1{K\bar K},\ \frac{Q\bar K}K,\ \frac{\bar QK}{\bar K},\ \frac gK,\ \frac{Q'}Q,\ \frac{\bar Q'}{\bar Q},\ \frac12\Big(\frac{Q''}Q-\frac{\bar Q''}{\bar Q}\Big)\Big).$$

It is defined, and a point of $U_{\rm ch}$, at every $s$ with $K(s)\neq0$ and $Q(s)\neq0$ at which $Q$ is twice differentiable. A rotation of the frame by a constant angle does not change $P$. For $f\in\mathcal O$ and a point $p\in U_{\rm ch}$, $f(p)\in\mathbb C$ is the value of the Laurent polynomial $f$ at $p$.

**The constants of a profile.** For a profile $(U,h,w)$ put $w_0=w(1,0)$ and $L=\log(w/w_0)$, a $C^\infty$ function near $(1,0)$. The tuple $\kappa=\kappa(h,w)$ is

$$\delta=-\tfrac i2\,w_0,\qquad h_F,h_{FF},h_{FFF},h_{FFFF}=\partial_F^{\,j}h(1,0)\ \ (j=1,2,3,4),$$
$$\omega_F,\omega_G=\partial_FL,\ \partial_GL;\qquad \ell_{FF},\ell_{FG},\ell_{GG}=\partial_F^2L,\ \partial_F\partial_GL,\ \partial_G^2L;\qquad m_{FFF},m_{FFG},m_{FGG},m_{GGG}=\partial_F^3L,\ \partial_F^2\partial_GL,\ \partial_F\partial_G^2L,\ \partial_G^3L,$$

all derivatives taken at $(1,0)$, where $F$ and $G$ denote the first and the second variable of $h$ and $w$. All constants but $\delta$ are real. By Level 2, $\delta=K\bar g-\bar Kg$ on the arc.

**Remarks.** The constants do not depend on the choice of the profile near the arc (M156 Prop. 8(a)); this is not part of the statement, which holds for every profile. The components $t,c,d,a$ of $P'=D(P)$ follow from Level 2 alone; the components $u,v,\eta$ and the rows are levels 3 to 5 of the expansion along the axis.

## Witnesses

- **`QS.Bridge_witness`.** The hypotheses of the bridge can be met along a closed curve, with $P$ a point of the chart: there exist a closed embedded $C^1$ curve, a $C^\infty$ pair along it, an arc over a nonempty interval, a frame and a profile as in the statement, such that at every point of the arc $Q\neq0$ and the frame quotient is a point of the chart. Example: the field $\mathbf B=\nabla(\varphi+z\log R)$ of the witness of Level 2, where $K=1$, $Q=-\tfrac i2$, $g=-i$ and $P=(1,-\tfrac i2,\tfrac i2,-i,0,0,0)$ on the whole circle, and $\kappa$ begins with $\delta=2i$, $h_F=1$.
- **`QS.Bridge_witness_axis`.** The same without the profile: there exist a closed embedded $C^1$ curve, a $C^\infty$ pair along it, an arclength parametrization of the curve in the direction of $\mathbf B$ with $|\mathbf B|=1$ on it, and a frame along it, such that at every $s$: $Q(s)\neq0$ and the frame quotient $P(s)$ is the point $(1,-\tfrac i2,\tfrac i2,-i,0,0,0)$ of the chart.
- **`QS.isChartPoint_exists`, `QS.IsChartPoint.unique`, `QS.IsChartPoint.ne_zero`** (three lemmas on the definitions, in the proof file `QS/Proofs/AxisData_lemmas.lean`). For $p\in\mathbb C^7$ with $p_tp_cp_d\neq0$ there is exactly one $\mathbb C$-algebra map $\mathcal O\to\mathbb C$ that sends each coordinate $\xi$ to $p_\xi$; for $p_tp_cp_d=0$ there is none. So "for every evaluation map at $P(s)$" in the Lean statement means "if $P(s)$ is a point of the chart, then at $P(s)$".

The two witnesses and the three lemmas are proved in Lean; the profile of the example comes from the inverse function theorem, as described in the text of Level 2. [The text of Level 2](Level2.md) For the example Lean also proves the components $t,c,d,a$ of $P'=D(P)$, for every profile around a point of the circle: $P$ is constant, $\delta=2i$, $h_F=1$, and the frozen $D_t,D_c,D_d,D_a$ vanish at $P$ (`QS.AxisWitness.bridge_tcda_B1`, a lemma used by no statement). The components $u,v,\eta$ and the rows contain the other twelve constants and are tested by computation only: on the example, and on three more axisymmetric and two helical fields, a script computes $P$ and the fourteen constants from the definitions and finds $D(P)=0=P'$ and $R_0=\dots=R_3=0$, with $D$ and the rows read from the frozen data file. No field with a non-constant $P$ is known, so the bridge is tested at stationary points only; off them the script checks the components $t,c,d,a$ of $P'=D(P)$ symbolically from Level 2. [The Lean proofs](../QS/Proofs/) · [The script](../../swarm/M171/check/convention_check.py) · [Its output](../../swarm/M171/check/convention_check.txt)
