# M148: invariant threefolds of a polynomial derivation dominate the positions

## The problem

*Motivation (one sentence, not part of the statement):* the derivation below is the reduced near-axis system of a
vacuum magnetic field with an exact hidden symmetry ($t$ is the inverse squared curvature of the magnetic axis), and
the statement says that a non-trivial orbit of it with varying curvature whose algebraic closure is three-dimensional
cannot have closure lying over a surface of positions.

Everything is over $\mathbb C$. The polynomials too long to print are in the directory `rows/`: `field.txt`,
`rows_chart.txt`, `rows_jet.txt` (Singular syntax). `rows/README.md` explains the names and the checks;
`rows/laurent.py` (plain Python, exact) and `rows/load.sing` (Singular) read them.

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
`rows/field.txt` as `A` and `D_e`, evaluated at the constants. (`rows/field.txt` also lists the other six components,
as above.)

**Jets.** $r_1=u$, $s_1=v$, $r_2=A+\eta$, $s_2=A-\eta$, and $r_{j+1}=Dr_j+u\,r_j$, $s_{j+1}=Ds_j+v\,s_j$ for $j\ge2$.

**The eight rows.** $R_0,\dots,R_7\in\mathcal O$ are the polynomials `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04`, `R4_H13`,
`R5_H22`, `R6_H31`, `R7_H40` of `rows/rows_chart.txt`, evaluated at the constants. Equivalently, they are the
polynomials of the same names in `rows/rows_jet.txt`, which are polynomials in $t^{\pm1},c^{\pm1},d^{\pm1},a,u,v$,
the jets $r_2,\dots,r_6,s_2,\dots,s_6$ and the constants, with the jets replaced by the elements of $\mathcal O$
defined above.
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

## What is wanted

The statement is true: a proof by a case analysis with several computed cases exists; it is not given here. Wanted
is a new proof, complete and written down, as short and as geometric as you can make it: ideally a boundary-direction
argument in the spirit of (K4) below, with few or no case distinctions. The proof is meant to be read and later
formalized: prefer hand arguments, and computations that are short and exact over $\mathbb Q$ (an identity, a
resultant, a unit ideal with its cofactors, a rank) to long case trees. Put every script you rely on next to
`result.md`, with the command that checks it.

Say where your argument uses $\delta\neq0$, and which of the eight rows it uses.

If you do not reach a full proof, state exactly what you proved (which $S$ are excluded, under which hypotheses) and
the first case you could not close, with its exact data.

## Known results you may use

All of the following is proved, refereed, and checked by exact computation over $\mathbb Q$. You may cite it; you need
not re-derive it.

**(K1) Where the chart comes from.** Along the axis, in a parallel frame, $K$ is the complex curvature, $Q$ the
complex normal Hessian of the potential, $g$ a complex slope, and bars denote independent partner variables (complex
conjugates for real fields). The chart coordinates are the frame-invariant combinations $t=1/(K\bar K)$,
$c=\bar KQ/K$, $d=K\bar Q/\bar K$, $a=g/K$, $b=\bar g/\bar K=a+\delta t$, $r_j=Q^{(j)}/Q$, $s_j=\bar Q^{(j)}/\bar Q$,
$u=r_1$, $v=s_1$, $\eta=(r_2-s_2)/2$, and $D$ is the derivative along the axis. The first four lines of (1) are the
second-order equations; $A$ and $E$ come from solving the third- and fourth-order conditions for $(r_2+s_2)/2$
and $D\eta$ (the pivots are the units $8cd/t$ and $32cd$). $R_0=\Xi_4-h_{FFF}$, where $\Xi_4$ (free of $h_{FFF}$) is
quadratic in $\eta$ with $\eta^2$-coefficient exactly $-16\,cdt^2$. So on the chart $\eta$ is algebraic over
$(t,c,d,a,u,v)$ wherever $R_0$ vanishes. $\Xi_4$ is not a first integral of $D$. $R_1,\dots,R_7$ are the
fifth-order conditions; each is affine in the five constants $h_{FFFF},m_{\dots}$.

**(K2) The fibre scheme over a position.** Call $(t,c,d)$ the *positions* and $(a,u,v,\eta)$ the *velocities*.
Give $a,u,v$ velocity degree 1 and $\eta$ degree 2, positions and constants degree 0. Take the 24 *generators*: for
$\ell=0$ the functions $R_0,DR_0,D^2R_0$; for $\ell=1,\dots,7$ the *charged derivatives* $f_0=R_\ell$,
$f_{j+1}=Df_j+m_\ell(a-2c)f_j$ ($j=0,1$) with charges $m_\ell=1,-1,4,2,0,-2,-4$. They vanish on every $S$ of the
statement, and they generate the same ideal as $R_\ell,DR_\ell,D^2R_\ell$. Their velocity degrees are at most
$d_\ell+j$, with $d_\ell=4,5,5,6,6,6,6,6$ for $\ell=0,\dots,7$. Pass to the double cover $\eta=2w^2$ and put
$V=(a,u,v,w)$, all of degree 1. For a position $P$ (over any field containing the constants) homogenize each
generator to its nominal degree, $\tilde F(P,V,h)=h^{d_\ell+j}F(P,V/h)$, and let $X_P\subset\mathbb P^4_{(a:u:v:w:h)}$
be the zero scheme of the 24 forms. Its chart $h=1$ is the affine zero scheme of the 24 generators at $P$ (on the
cover), and the projective closure of every affine component of that scheme lies in $X_P$.

**(K3) The velocity boundary $X_P\cap\{h=0\}$, at every position and every value of the constants.** Let $D_v$ be
the part of $D$ that raises the velocity degree by one. With $s=u+v$ and $G=(\omega_F-4)/(16\,tcd)$:
$$
\begin{aligned}
&D_vt=-2at,\quad D_vc=cu,\quad D_vd=dv,\quad D_va=-a^2,\\
&D_vu=Ga^2-\tfrac14as+\eta-us,\quad D_vv=Ga^2-\tfrac14as-\eta-vs,\\
&D_v\eta=\tfrac54a^2(v-u)+\tfrac52a\eta-\eta s,\qquad D_vG=(2a-s)G .
\end{aligned}\tag{2}
$$
The top-degree part of each row is a single position monomial $t^{\nu}cd$ ($\nu=2,1,0,3,2,1,0,-1$ for
$\ell=0,\dots,7$) times a polynomial $f\in\mathbb Q[a,u,v,\eta,G]$, and the top part of its charged derivative is the
same monomial times $D_vf+(s-2\nu a+m_\ell a)f$. From this:
- *The plane $a=0$.* There the top part of $R_0$, divided by $t^2cd$, is $16(us-\eta)(\eta+vs)$. The ideals
  $(a,\eta-us)$ and $(a,\eta+vs)$ are preserved by (2) and contain the top parts of all 24 generators. So
  $X_P\cap\{h=0,a=0\}$ is the pair of conics $2w^2=u(u+v)$, $2w^2=-v(u+v)$ (smooth, generically reduced).
- *The chart $a\neq0$.* Put $a=1$, $U_1=u/a$, $V_1=v/a$, $E_1=\eta/a^2$. In $\mathbb Q[U_1,V_1,E_1,G]$ ($G$ a variable)
  the top parts of the eight rows generate exactly
  $$\bigl(3(U_1+V_1)-4G,\ \ 2E_1-(U_1-V_1),\ \ U_1V_1\bigr),\tag{3}$$
  and this ideal is preserved by every prolongation; it stays the same after any specialization of $G$. So at
  $a\neq0$ the boundary consists of the two directions
  $$(U_1,V_1,E_1)=(Y,0,Y/2)\quad\text{and}\quad(0,Y,-Y/2),\qquad Y=\tfrac43G=\frac{\omega_F-4}{12\,tcd},$$
  four points on the $w$-cover if $Y\neq0$, one point of length 4 if $Y=0$.
- Nothing else: the two conics and these directions are the whole reduced boundary, at every position.
  (The boundary's Hilbert polynomial is $4n+26$ for $\omega_F\neq4$ and $4n+30$ for $\omega_F=4$.)

**(K4) A boundary-direction argument: no invariant fourfold over a position surface.** This is the model argument.
Let $S$ be irreducible and $D$-invariant with $R_0,\dots,R_7\in I(S)$ and $t$ not constant on $S$. Let $B$ be the
closure of the image of $S$ in the positions, $K_B=\mathbb C(B)$, $b_0=\dim B$.
- Differentiating every relation among positions on $S$ shows that the velocity vector $(Dt,Dc,Dd)$ lies in the
  tangent space $T_B$ at the generic point (after extending scalars to $\mathbb C(S)$). By (1), $(a,u,v)$ and
  $(Dt/t,Dc,Dd)$ are related by an invertible affine map over $K_B$; and $\eta$ is algebraic over them (K1). Hence
  $\operatorname{trdeg}_{K_B}\mathbb C(S)\le b_0$ and $\dim S\le2b_0$.
- Suppose $b_0=2$ and $\dim S=4$. Then the affine velocity image of the generic fibre of $S\to B$ is dense in the
  affine plane that corresponds to $T_B$. Over an algebraic closure of $K_B$, take the projective closure of the
  covered generic fibre; it lies in $X_P$ (K2) and maps properly to $\mathbb P^3_{(a:u:v:h)}$ (the only possible
  centre $a=u=v=h=0$ is excluded by the conics with $w\neq0$). Its image is closed and contains the closure of the
  plane, so every point of the plane's line at infinity is the image of a boundary point ($h=0$). Since $t$ varies,
  $dt\neq0$ on $B$, and by (1) the linear part of $a$ on $T_B$ is $-dt/(2t)$; so infinitely many points of that line
  have $a\neq0$. By (3) the boundary has at most two directions with $a\neq0$. Contradiction.

## An angle you may start from

By (K4), a threefold as in the statement that does not dominate the positions lies over a position surface $B$, and
the affine velocity image of the generic fibre of $S\to B$ is a curve in the affine plane that corresponds to $T_B$.
Its points at infinity are images of boundary points of $X_P$ (K3): the one point of the plane's line at infinity with
$a=0$, or a direction $(U_1,V_1)=(Y,0)$ or $(0,Y)$ of (K3) if it lies on that line. Does $D$-invariance then force a
contradiction, by an argument like (K4)? You may choose another route entirely; the statement is the target.

## Tools

On this machine: `python3` with the standard library, `numpy` and `scipy` (no `sympy`, no `python-flint`), `Singular`
4.4, `msolve`, `julia`. `python3 rows/laurent.py rows` and, from `rows/`, `Singular` with `< "load.sing";` check the
loaders (seconds each).

## Setup

Independent lane; Claude Fable, effort xhigh. Time limit 3 hours from the start time below. 4 cores, 1.5 GB of memory
for all your processes together.

## Setup at the start

- Started: 2026-12-06 22:36 (workstation time; the command date shows it). Time limit: 3 hours, until 2026-12-07 01:36.
- Cores: 4 (10-13). Memory: 1536 MB for all your processes together.
