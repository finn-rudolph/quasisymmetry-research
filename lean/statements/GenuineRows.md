# The genuine rows of the near-axis hierarchy, levels 3 to 5 (`QS.GenuineRows`)

**Exact source.** The graph fact [9229f3d5] and M145's text, Theorems (H) and (H′) with §1 (level $n$), §4 (the rows, (13)) and §5 ((15)). [M145, hierarchy.md](../../swarm/M145/hierarchy.md)

> **[9229f3d5]** Along an arc with $K\bar K\neq0$, given level $n-1$ and $c_n=c_n^*$ (the multipole solved from the pure parts): level 3 holds iff C3 $=0$; level 4 iff $W_{11}=0$ and $H_{03}=0$; level 5 iff $W_{12}=W_{21}=0$ and $H_{22}=0$; each identically along the arc, so level $n$ adds $n-2$ real conditions.
>
> **Theorem (H).** Let $\chi$ be harmonic near an arc $\Gamma$ which is an integral curve of $B=\nabla\chi$ with $|B|=1$ on $\Gamma$, and let $h,w$ be (formal) power series at $(1,0)$ satisfying (D) below with $w(1,0)\ne0$. Assume $K\bar K\ne0$ on the arc [...]. For $n=2,\dots,5$, level $n$ holds along the arc if and only if
> - $h(1,0)=0$ and (L2) holds, with $w(1,0)=w_0:=2i(K\bar g-\bar Kg)$ [...], and
> - for $3\le j\le n$ the multipole $c_j$ equals $c_j^*$, the unique solution of the pure parts of $(W-w(F,G))_{j-2}$, and with them every row of levels $3,\dots,n$ vanishes: C3 (level 3); `L4_W11`, `L4_H03..H30` (level 4); `L5_W12`, `L5_W21`, `L5_H04..H40` (level 5), the polynomials of `swarm/X64/lane/polys/C3.txt` and `swarm/X73/brief/res_L45.json`, read as in §6.
>
> **Theorem (H′), genuine rows.** (H) holds with "every row of levels $3,\dots,n$ vanishes" replaced by "the genuine rows of levels $3,\dots,n$ vanish": C3 (level 3); $W_{11}$, $H_{03}$ (level 4); $W_{12}$, $W_{21}$, $H_{22}$ (level 5).
>
> **Level $n$.** Put $R:=H-h(F,G)$ and $S:=W-w(F,G)$, with $h,w$ expanded at $(1,0)$, and let $f_m$ be the part of $f(\gamma(s)+\xi)$ homogeneous of degree $m$ in $\xi$. Level $n$ is $R_m=0$ for $m\le n-1$ and $S_m=0$ for $m\le n-2$, identically in $s$.

The statement below is the first sentence of [9229f3d5], one step $n-1\to n$ at a time. It differs from the source in four ways. (1) The field $\mathbf B$ is given, $C^\infty$, curl-free and divergence-free on an open set, in place of a harmonic potential $\chi$ with $\mathbf B=\nabla\chi$; near every point the two are the same. (2) "$c_n=c_n^*$" is written as what defines $c_n^*$: the pure part of $(W-w(F,G))_{n-2}$ vanishes. The explicit polynomials $c_3^*$, $c_4^*$ are the subject of `QS.Multipoles`. (3) Bars are complex conjugates and the constants are those of real functions $h,w$; the source also allows independent barred symbols. (4) $h$ and $w$ are functions that are $C^\infty$ at $(1,0)$, and (D) holds to infinite order there; the source has formal power series.

**Statement (genuine rows, `QS.GenuineRows`).** Let $\mathbf B$ be a $C^\infty$ vector field on an open set $N\subset\mathbb R^3$ with $\operatorname{curl}\mathbf B=0$ and $\operatorname{div}\mathbf B=0$ on $N$. Let $A\subset N$ be an arc of a field line of $\mathbf B$ on which $|\mathbf B|=1$, parametrized by arclength $s\in(a,b)$ in the direction of $\mathbf B$, and let $(T,e_1,e_2)$ be a positively oriented parallel frame along $A$. Assume that the complex curvature $K$ vanishes nowhere on $A$. Let $h,w$ be real functions of two real variables that are $C^\infty$ at $(1,0)$, with $w(1,0)\neq0$, and satisfy the profile relation (D) to infinite order at $(1,0)$. Let $n\in\{3,4,5\}$ and assume that level $n-1$ holds on $A$. Then level $n$ holds on $A$ if and only if, at every point of $A$, the coefficient of $\bar\zeta^{\,n-2}$ in $(W-w(F,G))_{n-2}$ is zero and the genuine rows of level $n$ are zero:

| $n$ | genuine rows of level $n$ |
|---|---|
| 3 | C3 |
| 4 | $W_{11}$, $H_{03}$ |
| 5 | $W_{12}$, $W_{21}$, $H_{22}$ |

The levels, the coefficients and the rows are defined in the next section. The rows are fixed polynomials in the axis data $K,\bar K,K^{-1},\bar K^{-1},g,\bar g$, the derivatives of $Q$ and $\bar Q$, and thirteen constants of $(h,w)$; "a row is zero at a point of $A$" means that its value at the axis data of that point is zero.

## Definitions

$\mathbb R^3$, its inner product and cross product, curl and divergence are as in the text of (N). [The text of (N)](N.md) The functions $F=|\mathbf B|^2$, $G=\mathbf B(F)$, $H=\mathbf B(G)$, $W=\det(\nabla F,\nabla G,\mathbf B)$, arcs parametrized by arclength in the direction of $\mathbf B$, positively oriented parallel frames, the complex curvature $K$, the quadrupole $Q$ and $g=K'+2\bar KQ$ are as in the text of Level 2. [The text of Level 2](Level2.md) There the arc lies on the curve of a pair; here it is any map $\sigma:(a,b)\to N$ with $\sigma'(s)=\mathbf B(\sigma(s))$ and $|\mathbf B(\sigma(s))|=1$ for all $s$. A bar is the complex conjugate, a prime the derivative in $s$, and $Q^{(j)}$ the $j$-th derivative of $Q$ in $s$.

**The tube and fibre coefficients.** For $s\in(a,b)$ and $y=(y_1,y_2)\in\mathbb R^2$ put

$$\Phi(s,y)=\sigma(s)+y_1e_1(s)+y_2e_2(s),\qquad \zeta=y_1+iy_2 .$$

Let $f$ be a real function that is $C^m$ near $\sigma(s)$. The Taylor polynomial of degree $m$ at $y=0$ of $y\mapsto f(\Phi(s,y))$ is written in exactly one way as

$$\sum_{a+b\le m}f_{ab}(s)\,\zeta^a\bar\zeta^{\,b},\qquad f_{ab}(s)\in\mathbb C,\quad f_{ba}=\overline{f_{ab}} .$$

The number $f_{ab}(s)$ is the *fibre coefficient* of $f$ at $s$, and $f_m=\sum_{a+b=m}f_{ab}\,\zeta^a\bar\zeta^{\,b}$ is the *part of degree $m$* of $f$. With $\partial_\zeta=\tfrac12(\partial_{y_1}-i\partial_{y_2})$ and $\partial_{\bar\zeta}=\tfrac12(\partial_{y_1}+i\partial_{y_2})$,

$$f_{ab}(s)=\frac1{a!\,b!}\,\partial_\zeta^a\partial_{\bar\zeta}^{\,b}\big(f\circ\Phi(s,\cdot)\big)(0).$$

The *pure* coefficients of $f_m$ are $f_{0m}$ and $f_{m0}$.

**The profile relation (D).** Let $h,w$ be real functions of $(F,G)\in\mathbb R^2$ that are $C^\infty$ at $(1,0)$ (for every $k$, $C^k$ on some neighbourhood of $(1,0)$), with $w(1,0)\neq0$. Put $L=\log\big(w/w(1,0)\big)$ near $(1,0)$. The relation (D) is

$$\partial_Gh=G\,\partial_FL+h\,\partial_GL .$$

It *holds to infinite order at $(1,0)$* if every partial derivative, of every order, of $\partial_Gh-G\,\partial_FL-h\,\partial_GL$ vanishes at $(1,0)$. (For a profile of a curl-free and divergence-free field, (D) holds near $(1,0)$; it is $\operatorname{div}\mathbf B=0$ in the coordinates $(\chi,F,G)$. M145 §1.)

**The constants of $(h,w)$.** $h_F,h_{FF},h_{FFF},h_{FFFF}$ are the first four derivatives of $h$ in $F$ at $(1,0)$; $\omega_F,\omega_G$ the first, $\ell_{FF},\ell_{FG},\ell_{GG}$ the second and $m_{FFF},m_{FFG},m_{FGG},m_{GGG}$ the third partial derivatives of $L$ at $(1,0)$. These are the constants of the text of the bridge without $\delta$. [The text of the bridge](Bridge.md)

**Levels.** Put $R=H-h(F,G)$ and $S=W-w(F,G)$; on $A$, $(F,G)=(1,0)$, so $R$ and $S$ are defined and $C^m$ near $A$ for every $m$. For $n\ge2$, *level $n$ holds on $A$* if at every $s\in(a,b)$

$$R_{ab}(s)=0\ \text{ for }a+b\le n-1,\qquad S_{ab}(s)=0\ \text{ for }a+b\le n-2 ,$$

that is, $R_m=0$ for $m\le n-1$ and $S_m=0$ for $m\le n-2$ on $A$. The coefficient of $\bar\zeta^{\,n-2}$ in $(W-w(F,G))_{n-2}$ is $S_{0,n-2}$.

**The rows.** Let $\mathcal R$ be the polynomial ring over $\mathbb Q$ in the symbols

$$i,\quad K,\ \bar K,\ K^{-1},\ \bar K^{-1},\quad g,\ \bar g,\quad Q_j,\ \bar Q_j\ (j\ge0),\quad h_F,h_{FF},h_{FFF},h_{FFFF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG},m_{FFF},m_{FFG},m_{FGG},m_{GGG}.$$

The six genuine rows are the following elements of $\mathcal R$, given by files (file symbols: `I`, `K0`, `Kb0`, `u0` $=K^{-1}$, `ub0` $=\bar K^{-1}$, `g0`, `gb0`, `Qj`, `Qbj`, and the constants `hF … mGGG`):

| row | file, entry | terms |
|---|---|---|
| C3 | `swarm/M126/review/lanepolys/C3.txt` (the same file as `swarm/X64/lane/polys/C3.txt`) | 35 |
| $W_{11}$ | `swarm/X73/brief/res_L45.json`, `L4_W11` | 126 |
| $H_{03}$ | the same, `L4_H03` | 363 |
| $W_{12}$ | the same, `L5_W12` | 990 |
| $W_{21}$ | the same, `L5_W21` | 990 |
| $H_{22}$ | the same, `L5_H22` | 2281 |

The *value of a row at $s\in(a,b)$* is the complex number obtained by the substitution

$$i\mapsto i,\quad K\mapsto K(s),\quad \bar K\mapsto\overline{K(s)},\quad K^{-1}\mapsto K(s)^{-1},\quad \bar K^{-1}\mapsto\overline{K(s)}^{\,-1},\quad g\mapsto g(s),\quad \bar g\mapsto\overline{g(s)},\quad Q_j\mapsto Q^{(j)}(s),\quad \bar Q_j\mapsto\overline{Q^{(j)}(s)},$$

and each constant by the constant of $(h,w)$ of the same name. A row *is zero on $A$* if its value is zero at every $s\in(a,b)$.

**Where the rows come from** (not part of the statement). In the source, the potential is $\chi=s+\sum_{n\ge2}q_n$ with $q_n=P_n+\tfrac12(c_n\bar\zeta^n+\bar c_n\zeta^n)$, $P_n$ divisible by $\zeta\bar\zeta$; $c_n$ is the multipole of order $n$ and $c_2=Q$. Given level $n-1$, the pure coefficient $S_{0,n-2}$ is $-2in(n-1)\bar K^2(c_n-c_n^*)$ for a polynomial $c_n^*\in\mathcal R$, so its vanishing is the source's "$c_n=c_n^*$". With $c_j=c_j^*$ for $j\le n$ on $A$, the remaining coefficients of $S_{n-2}$ and those of $R_{n-1}$ are the values of the rows: $W_{ab}$ is the coefficient of $\zeta^a\bar\zeta^{\,b}$ in $S_{a+b}$, $H_{ab}$ that in $R_{a+b}$, and C3 is $K\bar K$ times the coefficient of $\zeta\bar\zeta$ in $R_2$ (M145 (13)). Level $n$ has more rows than the genuine ones ($H_{12},H_{21},H_{30}$ at level 4; $H_{04},H_{13},H_{31},H_{40}$ at level 5); the theorem says that they follow. `QS.Hierarchy` is the same statement with all rows (M145's Theorem (H)).

**Remarks.** For real data C3, $W_{11}$ and $H_{22}$ are real, $W_{21}=\overline{W_{12}}$, and $H_{03}$ is one real condition once $W_{11}=0$; this is the count $n-2$ of the source, which the statement does not contain. Level 2 with $w(1,0)\neq0$ implies $K\neq0$ on $A$ (`QS.LevelTwo`), so the assumption on $K$ costs nothing.

## Witnesses

- **`QS.GenuineRows_witness`.** There exist an open set $N$, a $C^\infty$ curl-free and divergence-free field $\mathbf B$ on $N$, an arc $A\subset N$ of a field line over a nonempty interval $(a,b)$ on which $|\mathbf B|=1$, a positively oriented parallel frame along it with $K\neq0$, and functions $h,w$, $C^\infty$ at $(1,0)$ with $w(1,0)\neq0$ and satisfying (D) to infinite order at $(1,0)$, such that level 5 holds on $A$. So all hypotheses of the statement can be met together, for $n=3,4,5$, and both sides of each equivalence hold. Example: the field $\mathbf B=\nabla(\varphi+z\log R)$ and the profile of the witness of Level 2, along the unit circle. Proved from `QS.ProfileRelation` (`QS/Proofs/GenuineRows_witness.lean`): the relation (D) for this profile is that statement, which is not yet proved. [The text of Level 2](Level2.md)
- **`QS.GenuineRows_witness_levels`.** The same without the relation (D): there exist $N$, $\mathbf B$, $A$ over a nonempty interval, a frame with $K\neq0$, and $h,w$, $C^\infty$ at $(1,0)$ with $w(1,0)\neq0$, such that level $n$ holds on $A$ for every $n$ (the conditions of level $n$ are stated for every $n\ge0$; those of levels 0 and 1 are part of level 2). Proved (`QS/Proofs/GenuineRows_witness_levels.lean`): the same field, arc, frame and profile as in the first witness; on the open set of the profile $H=h(F,G)$ and $W=w(F,G)$, so $R$ and $S$ vanish near the arc.
