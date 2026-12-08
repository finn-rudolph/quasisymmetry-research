# No invariant variety of dimension two or more in the fifth-order locus of a reduced near-axis flow

*Motivation (one sentence, not part of the statement):* the derivation $D$ below is the expansion along a magnetic
axis of a vacuum magnetic field with an exact hidden symmetry, reduced by the rotations of the normal frame (Part B),
its constant solutions belong to the fields with a continuous Euclidean symmetry, and the statement says that the
conditions of the expansion through fifth order admit no $D$-invariant algebraic family of dimension two or more on
which $D$ does not vanish.

Everything is over $\mathbb C$ unless said otherwise. Polynomials too long to print are in the directory `rows/`:
`field.txt`, `rows_chart.txt`, `rows_jet.txt` (Singular syntax; `rows/README.md` explains the names; `rows/laurent.py`
in plain Python and `rows/load.sing` in Singular read them).

## Part A. The statement

**Constants.** Fourteen complex numbers: $\delta$; the seven *lower constants*
$h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$; $h_{FFF}$; and the five *level-5 constants*
$h_{FFFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$ (in the files `dl hF hFF omF omG lFF lFG lGG hFFF hFFFF mFFF mFFG mFGG
mGGG`).

**Chart.** $U=\{(t,c,d,a,u,v,\eta)\in\mathbb C^7:\ tcd\neq0\}$, with coordinate ring
$\mathcal O=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$. (In the files $\eta$ is `e`, and $t^{-1},c^{-1},d^{-1}$
are `ti ci di`.)

**The derivation.** For fixed constants, $D$ is the $\mathbb C$-derivation of $\mathcal O$ with
$$
\begin{aligned}
Dt&=t\,(2(c+d-a)-\delta t), & Dc&=c\,(u+\sigma), & Dd&=d\,(v-\sigma), & \sigma&=\delta t+2(c-d),\\
Da&=h_F-a^2-2\delta tc, & Du&=A+\eta-u^2, & Dv&=A-\eta-v^2, & D\eta&=E,
\end{aligned}
$$
where $A$ (34 terms) and $E$ (142 terms) are the elements of $\mathcal O\otimes\mathbb Q[\text{constants}]$ given in
`rows/field.txt` as `A` and `D_e`, evaluated at the constants. $D$ involves only $\delta$ and the lower constants.

**Jets.** $r_1=u$, $s_1=v$, $r_2=A+\eta$, $s_2=A-\eta$, and $r_{j+1}=Dr_j+u\,r_j$, $s_{j+1}=Ds_j+v\,s_j$ for $j\ge2$.

**The eight rows.** $R_0,\dots,R_7\in\mathcal O$ are the polynomials `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04`, `R4_H13`,
`R5_H22`, `R6_H31`, `R7_H40` of `rows/rows_chart.txt`, evaluated at the constants. Equivalently, they are the
polynomials of the same names in `rows/rows_jet.txt`, which are polynomials in $t^{\pm1},c^{\pm1},d^{\pm1},a,u,v$, the
jets $r_2,\dots,r_6,s_2,\dots,s_6$ and the constants, with the jets replaced by the elements of $\mathcal O$ defined
above. $R_0=\Xi_4-h_{FFF}$, where $\Xi_4$ involves only $\delta$ and the lower constants; $R_1,\dots,R_7$ are affine in
the five level-5 constants. $Z\subset U$ denotes the common zero set of $R_0,\dots,R_7$.

**Invariant subvarieties.** An irreducible closed subvariety $S\subset U$ with prime ideal $I(S)\subset\mathcal O$ is
*$D$-invariant* if $D(I(S))\subseteq I(S)$. Then $D$ induces a derivation of the function field $\mathbb C(S)$.

**Statement (T).** Fix the fourteen constants, with $\delta\neq0$ and all others arbitrary. There is no irreducible
$D$-invariant closed subvariety $S\subset U$ with $\dim S\ge2$ such that

1. $R_0,\dots,R_7\in I(S)$ (that is, $S\subset Z$), and
2. $D$ is nonzero as a derivation of $\mathbb C(S)$.

## Part B. Where $D$ and the rows come from

Part B defines the objects that Part A encodes and states the one fact that connects them. Part A does not depend on
it.

**Pairs.** Let $\Gamma\subset\mathbb R^3$ be an embedded $C^1$ arc and $N$ an open neighbourhood of $\Gamma$. A *pair
along $\Gamma$* is a pair $(\mathbf B,\mathbf u)$ of real $C^2$ vector fields on $N$ with
$$
\operatorname{curl}\mathbf B=0,\quad\operatorname{div}\mathbf B=0,\quad\operatorname{div}\mathbf u=0,\quad[\mathbf u,\mathbf B]=0,\quad
\mathbf u\cdot\mathbf B=1\ \text{on }N;\qquad \mathbf B\neq0\text{ and tangent to }\Gamma,\quad\mathbf u\parallel\mathbf B\text{ on }\Gamma.
$$
($\mathbf u$ is the hidden symmetry: $\mathbf u(|\mathbf B|)=0$.) Put $F=|\mathbf B|^2$, $G=\mathbf B\cdot\nabla F$,
$H=\mathbf B\cdot\nabla G$, $W=\det(\nabla F,\nabla G,\mathbf B)$.

**Profile functions and constants** (known facts, used here only to define the constants). On $\Gamma$, $F$ is
constant and $G=H=0$; $W$ is constant on $\Gamma$. Assume $W=w_0\neq0$ on $\Gamma$ and normalize $|\mathbf B|=1$ on
$\Gamma$ (replace $(\mathbf B,\mathbf u)$ by $(\mathbf B/b,\,b\,\mathbf u)$, $b$ the value of $|\mathbf B|$ on $\Gamma$).
Then near every compact subarc $H=h(F,G)$ and $W=w(F,G)$ with $h,w$ real-analytic near $(1,0)$, $h(1,0)=0$,
$w(1,0)=w_0$, their Taylor coefficients at $(1,0)$ do not depend on the subarc, and $\operatorname{div}\mathbf B=0$
gives $\partial_Gh=h\,\partial_G\log w+G\,\partial_F\log w$. The constants are: $h_F,h_{FF},h_{FFF},h_{FFFF}$, the first
four $F$-derivatives of $h$ at $(1,0)$; $\omega_F,\omega_G$, the first, $\ell_{FF},\ell_{FG},\ell_{GG}$, the second, and
$m_{FFF},m_{FFG},m_{FGG},m_{GGG}$, the third derivatives of $\log w$ at $(1,0)$. (The other derivatives of $h$ follow
from the relation above; for instance $h_G=0$, $h_{GG}=\omega_F$, $h_{FG}=h_F\omega_G$.)

**Expansion along the axis.** Let $s$ be arclength on $\Gamma$ and $(T,e_1,e_2)$ a positively oriented parallel
(Bishop) frame, unique up to a constant rotation; write $\mathbf x=\gamma(s)+y_1e_1+y_2e_2$, $\zeta=y_1+iy_2$, and a
normal vector $v_1e_1+v_2e_2$ as the complex number $v_1+iv_2$. $K=\kappa_1+i\kappa_2$ where
$T'=\kappa_1e_1+\kappa_2e_2$ ($'=d/ds$). Near $\Gamma$, $\mathbf B=\nabla\chi$ with $\chi=s+\sum_{n\ge2}\chi_n$, $\chi_n$
homogeneous of degree $n$ in $(\zeta,\bar\zeta)$ with coefficients depending on $s$,
$\chi_n=P_n+\tfrac12(c_n\bar\zeta^n+\bar c_n\zeta^n)$, where $P_n$ is divisible by $\zeta\bar\zeta$ and is determined
by $\Delta\chi=0$ from $K,c_2,\dots,c_{n-1}$ and their conjugates ($P_2=0$). $Q:=c_2$ (the quadrupole) and
$g:=K'+2\bar KQ$. Bars are complex conjugates; every identity below is a polynomial identity in which the barred
symbols may be treated as independent variables.

**Levels.** For a function $f$ near $\Gamma$, $f_m$ is the part of $f(\gamma(s)+y_1e_1+y_2e_2)$ homogeneous of degree
$m$ in $(\zeta,\bar\zeta)$. *Level $n$* ($n\ge2$) is the set of conditions $(H-h(F,G))_m=0$ for $m\le n-1$ and
$(W-w(F,G))_m=0$ for $m\le n-2$, identically in $s$, with $h,w$ replaced by their Taylor series at $(1,0)$. Every pair
as above satisfies every level. Level 2 is equivalent to
$$K'=g-2\bar KQ,\qquad g'=h_FK-2\bar gQ\quad(\text{and the conjugate equations}),\qquad 2i(K\bar g-\bar Kg)=w_0 .$$
For $n\ge3$ the coefficients of $\bar\zeta^{\,n-2}$ and $\zeta^{n-2}$ in $(W-w(F,G))_{n-2}$ determine the multipoles
$c_n$ and $\bar c_n$; the remaining coefficients are conditions on $K,g,Q$, their conjugates and the constants.

**The fact connecting Part A and Part B.** Let $(\mathbf B,\mathbf u)$ be a pair along $\Gamma$ with $W=w_0\neq0$ on
$\Gamma$, normalized as above, and let $\Gamma_1\subset\Gamma$ be a subarc on which $Q\neq0$. Put
$$
t=\frac1{K\bar K},\quad c=\frac{Q\bar K}K,\quad d=\frac{\bar QK}{\bar K},\quad a=\frac gK,\quad u=\frac{Q'}Q,\quad
v=\frac{\bar Q'}{\bar Q},\quad \eta=\frac12\Big(\frac{Q''}Q-\frac{\bar Q''}{\bar Q}\Big),\qquad
\delta=K\bar g-\bar Kg=\frac{w_0}{2i}.
$$
These do not change under constant rotations of the frame. Then $P(s)=(t,c,d,a,u,v,\eta)(s)$ is a real-analytic
curve in $U$ with $P'=D(P)$ and $P(s)\in Z$ for all $s\in\Gamma_1$, with $D$ and the rows taken at the pair's own
constants; along $P$ the jets of Part A take the values $r_j=Q^{(j)}/Q$, $s_j=\bar Q^{(j)}/\bar Q$. In this reduction the first four components of $D$ are level
2; $A$ and $E$ come from solving the level-3 condition and one level-4 condition for $(r_2+s_2)/2$ and $D\eta$; $R_0$
carries the rest of level 4, and $R_1,\dots,R_7$ are level 5: up to units of $\mathcal O$, $R_0$ is the coefficient of
$\bar\zeta^3$ in $(H-h)_3$, $R_1,R_2$ are the coefficients of $\zeta\bar\zeta^2,\zeta^2\bar\zeta$ in $(W-w)_3$, and
$R_3,\dots,R_7$ those of $\bar\zeta^4,\zeta\bar\zeta^3,\zeta^2\bar\zeta^2,\zeta^3\bar\zeta,\zeta^4$ in $(H-h)_4$, after
$c_3,c_4,c_5$ are eliminated and the result is written in the coordinates above. Real data satisfy $t>0$,
$d=\bar c$, $v=\bar u$, $\bar\eta=-\eta$, $\bar a=a+\delta t$, $\delta\in i\mathbb R\setminus\{0\}$, and all constants
real; $1/\sqrt t$ is the curvature of $\Gamma$ and $\tfrac i2\sigma$ its torsion.

**Constant solutions.** If $P$ is constant on a subarc, then the curvature, the torsion and $c$ (the quadrupole in the
Frenet frame) are constant there, and then $\mathbf u$ is a Killing field of $\mathbb R^3$ near that subarc.
