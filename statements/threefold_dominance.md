# Invariant threefolds of a polynomial derivation with eight side conditions dominate the positions

*Motivation (one sentence, not part of the statement):* the derivation below is the reduced near-axis system of a
vacuum magnetic field with an exact hidden symmetry ($t$ is the inverse squared curvature of the magnetic axis), and
the statement says that a non-trivial orbit of it with varying curvature whose algebraic closure is three-dimensional
cannot have closure lying over a surface of positions.

Everything is over $\mathbb C$. The polynomials too long to print are in the files `field.txt` and
`rows_chart.txt` (Singular syntax; a loader `laurent.py` in plain Python, and `load.sing`, read them; `README.md`
explains the names).

**Constants.** Fourteen complex numbers: $\delta$ (`dl`) and
$h_F,h_{FF},h_{FFF},h_{FFFF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$
(`hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG`).

**Chart.** $U=\{(t,c,d,a,u,v,\eta)\in\mathbb C^7:\ tcd\neq0\}$, with coordinate ring
$\mathcal O=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$. (In the files $\eta$ is `e`, and $t^{-1},c^{-1},d^{-1}$
are `ti ci di`.) The *positions* are $(t,c,d)$; $\pi:U\to(\mathbb C^*)^3$, $(t,c,d,a,u,v,\eta)\mapsto(t,c,d)$.

**The derivation.** For fixed constants, $D$ is the $\mathbb C$-derivation of $\mathcal O$ with
$$
\begin{aligned}
Dt&=t\,(2(c+d-a)-\delta t), & Dc&=c\,(u+\sigma), & Dd&=d\,(v-\sigma), & \sigma&=\delta t+2(c-d),\\
Da&=h_F-a^2-2\delta tc, & Du&=A+\eta-u^2, & Dv&=A-\eta-v^2, & D\eta&=E,
\end{aligned}
$$
where $A$ (34 terms) and $E$ (142 terms) are the elements of $\mathcal O\otimes\mathbb Q[\text{constants}]$ given in
`field.txt` as `A` and `D_e`, evaluated at the constants. (`field.txt` also lists the other six components, as above.)

**Jets.** $r_1=u$, $s_1=v$, $r_2=A+\eta$, $s_2=A-\eta$, and $r_{j+1}=Dr_j+u\,r_j$, $s_{j+1}=Ds_j+v\,s_j$ for $j\ge2$.

**The eight rows.** $R_0,\dots,R_7\in\mathcal O$ are the polynomials `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04`, `R4_H13`,
`R5_H22`, `R6_H31`, `R7_H40` of `rows_chart.txt`, evaluated at the constants. Equivalently, they are the polynomials
of the same names in `rows_jet.txt`, which are polynomials in $t^{\pm1},c^{\pm1},d^{\pm1},a,u,v$, the jets
$r_2,\dots,r_6,s_2,\dots,s_6$ and the constants, with the jets replaced by the elements of $\mathcal O$ defined above.
$R_0$ contains $h_{FFF}$ only in its term $-h_{FFF}$; the five constants $h_{FFFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$
occur only in $R_1,\dots,R_7$.

**Invariant subvarieties.** An irreducible closed subvariety $S\subset U$ with prime ideal $I(S)\subset\mathcal O$ is
*$D$-invariant* if $D(I(S))\subseteq I(S)$. Then $D$ induces a derivation of the function field $\mathbb C(S)$. The
*position image* of $S$ is the Zariski closure $B$ of $\pi(S)$ in $(\mathbb C^*)^3$.

**Statement.** Fix constants with $\delta\neq0$ (all other constants arbitrary). Let $S\subset U$ be an irreducible
$D$-invariant subvariety with $\dim S=3$ such that

1. $R_0,\dots,R_7\in I(S)$;
2. $t$ is not constant on $S$.

Then $\pi|_S$ is dominant: the position image of $S$ is all of $(\mathbb C^*)^3$.
