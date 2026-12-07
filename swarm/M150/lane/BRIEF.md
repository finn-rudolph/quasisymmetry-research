# M150: what the literature already has for the steps of a non-existence proof

## What is wanted

This is a **reading and search lane**. The statements below are proved; their proofs are not given and you are
not asked for new ones. Your job is to find what the published literature (journals, books, arXiv) has for them, so
that the proof can later be written shorter, with citations, and be formalized. For each statement, or group of
statements, decide which of these holds and give the evidence:

- **CITE**: a published theorem implies it as stated. Give the theorem and check each of its hypotheses here.
- **PART**: a published theorem implies a part or a special case. Say which part.
- **REPLACE**: a general theorem would replace the existing proof of the statement (or of a group of statements,
  for example a whole case distinction), provided some conditions hold. State those conditions exactly, and say for
  each whether it holds, fails, or what check would decide it.
- **RELATED**: close, but it does not apply. Say why.
- **NONE**: nothing found. Give the search terms and the sources you looked at.

For every reference: authors, title, journal or book, year, arXiv number or DOI, and the theorem or equation number.
Say how you read it: full text, a part of it, or only the abstract or a secondary source. Do not attribute a result
to a paper whose statement you have not seen. Short arguments or small computations that check a hypothesis are
welcome; mark them as yours. If you find that a statement below is false, or contradicts a published result, put
`URGENT:` and one line on it into your status line at once.

**The five groups, in order of priority, with a suggested share of the 3 hours:**

1. **The core as a whole** (Section 5, (T\*), its forms (a), (b) and the form of (R4); about 50 minutes). Criteria
   from differential algebra and from the model theory of differential fields for the absence of invariant
   subvarieties of an algebraic vector field (or of invariant subvarieties inside the zero set of given
   polynomials, or inside the fibres of given rational functions). Does one of them apply to $(U,D)$ with the rows,
   at every value of the constants with $\delta h_F\neq0$ (note: no exceptional set is allowed; a theorem for
   generic constants helps only if its exceptions are explicit)? Could one of them replace a part of the case
   distinction (P1)-(P5), for example by reducing (T\*) to a statement about finitely many prolongations, or to
   low dimensions, or to generic constants?
2. **Painlevé-Kovalevskaya and Yoshida-type arguments** (about 40 minutes). (P4) with its pole types and the
   Kovalevskaya exponents of type (ii); the threefold cases (P2.1)-(P2.3). Theorems that exclude algebraic invariant
   curves or invariant algebraic varieties (not only first integrals) of a polynomial or quasi-homogeneous vector
   field through its balances, Kovalevskaya exponents, resonances and weights (R2); and whether their hypotheses
   can hold here, where the system is weight-homogeneous only with the constants weighted.
3. **Foliations, for the surface case** (P3) (about 30 minutes). Results on invariant divisors of a foliation by
   curves on a surface (or on a variety), and index theorems for invariant curves (Camacho-Sad, Baum-Bott,
   Gómez-Mont-Seade-Verjovsky and their relatives), that could replace the place-by-place analysis over $t=0$ by a
   global count on a compactification of $S$. What local data would such a count need at the boundary over $t=0$
   and over $c,d\in\{0,\infty\}$, $t=\infty$? For (P3.2): regular-singular theory (Briot-Bouquet, Fuchs) for a
   derivation that preserves a valuation ring.
4. **The near-axis literature against Section 3** (about 35 minutes). Compare (L1)-(L4) with the near-axis
   expansions of quasisymmetric vacuum fields in Boozer coordinates (Garren and Boozer 1991, two papers in Phys.
   Fluids B 3; Landreman and Sengupta 2018 and 2019; later papers). Main question: is the level-3 condition
   $\mathcal C_3=0$ (with the sextupole relation) equivalent to a published second-order condition (for instance the
   condition that $B_{20}$ be constant along the axis, with $B_{2c},B_{2s}$ constant, in vacuum)? Give the
   dictionary between the two sets of variables and either an argument or a check of the equivalence, or the exact
   point where they differ, or what a check would need. Already known, do not redo: level 2, (L1), contains the
   first-order relations of that literature, including its $\sigma$ (Riccati) equation. Secondary: does the
   literature write down the next orders in vacuum, or only count equations against unknowns?
5. **The field step and the classical endgame** ((F1)-(F3), (L6); about 10 minutes). Which of these are in print
   (the quasisymmetry literature in the formulation with a symmetry field $\mathbf u$; classical differential geometry
   of curves; helically symmetric vacuum fields)?

Keep about 15 minutes for writing.

**Pointers** from the person who flagged these statements as possibly known (suspicions with reasons, not checked;
you need not limit yourself to them): Painlevé-Kovalevskaya analysis in the sense of Ablowitz, Ramani and Segur, and
the valuation proofs that Painlevé equations have no classical solutions (Umemura; Nishioka); strong minimality and
the model theory of differential equations (Nagloo and Pillay; Freitag, Jaoui and Moosa on the degree of
nonminimality); Yoshida's theorem for weight-homogeneous systems (falling-factorial residues and irrational
exponents killing algebraic invariants, as in (P2.2); the top-degree scaling used in (P2.3)); Darboux theory of
integrability ((P2.1) uses a rational first integral of the derivation induced on a residue field); Briot-Bouquet
and Fuchs theory for (P3.2) (resonances, logarithmic terms); foliation theory for (P3.1) (saturation, invariant
divisors, leaf discs; Brunella); semicontinuity of Hilbert functions under flat degeneration for (P1);
Burby, Kallinikos and MacKay, "Some mathematics for quasi-symmetry" (2020), for the field step. The shape of the
existing proofs, in one line each: (P2.2) a leading Euler operator on a residue field whose possible eigenvalues include
the three irrational roots of the irreducible cubic $4w^3-45w^2+132w-71$; (P2.3) leading forms under a top-degree scaling,
then eliminations; (P3) and (P4) are local: each place over $t=0$ (and, for curves, each pole of $k$) is analysed by
its leading balance and the next orders, one case at a time.

**What to write.** `result.md`, in this order: (1) a table with one row per statement or group (verdict, the best
reference, the decisive hypothesis and its status); (2) a ranked list of at most five recommendations: which general
theorem could replace which part of (P1)-(P5) or Sections 2-3, at what cost (what must still be checked); (3) one
section per group with the details; (4) searches that found nothing. `RULES.md` asks for proofs: in this lane
`result.md` holds these findings instead, each with its evidence.

## The statements

*Motivation (one sentence, not part of the statements):* Theorem (N) of Section 1 says that no vacuum magnetic field
with an exact hidden symmetry has nested flux tori around a closed magnetic axis, and Sections 2-5 state, without
proofs, the results its known proof is assembled from.

Everything stated below is proved (complete written proofs and exact computations, checked by an independent
referee) unless it is marked *open*. Files named below are attached: `rows/` (the reduced system of Section 4) and
`source_rows/` (the expansion conditions of orders 3 and 4 of Section 3); each has a `README.md`.

### 1. The theorem

Let $\Gamma\subset\mathbb R^3$ be an embedded $C^1$ curve (an arc or a closed loop) and $N$ an open neighbourhood of
$\Gamma$. A *pair along $\Gamma$*
is a pair $(\mathbf B,\mathbf u)$ of real $C^2$ vector fields on $N$ with
$$
\operatorname{curl}\mathbf B=0,\quad\operatorname{div}\mathbf B=0,\quad\operatorname{div}\mathbf u=0,\quad[\mathbf u,\mathbf B]=0,\quad
\mathbf u\cdot\mathbf B=1\ \text{on }N;\qquad \mathbf B\neq0\text{ and tangent to }\Gamma,\quad\mathbf u\parallel\mathbf B\text{ on }\Gamma.
$$
Put $F=|\mathbf B|^2$, $G=\mathbf B(F)=\mathbf B\cdot\nabla F$, $H=\mathbf B(G)$, $W=\det(\nabla F,\nabla G,\mathbf B)$. The 1-form
$(\mathbf B\times\mathbf u)\cdot d\mathbf x$ is closed and vanishes on $\Gamma$; on a tube around $\Gamma$ it is $d\psi$
with $\psi=0$ on $\Gamma$. The curve $\Gamma$ is *elliptic* if at every $p\in\Gamma$ the Hessian of $\psi$ restricted to
the normal plane of $\Gamma$ at $p$ is definite.

**Theorem (N).** No pair along a closed loop has an elliptic axis.

### 2. The field step and the classical endgame

**(F1)** Let $(\mathbf B,\mathbf u)$ be a pair along $\Gamma$. (a) $\mathbf u(F)=\mathbf u(G)=\mathbf u(H)=0$ on $N$; on $\Gamma$,
$\mathbf u=\mathbf B/F$, $F$ is constant and $G=H=0$. (b) $W\mathbf u=\nabla F\times\nabla G$ and $\mathbf u(W)=0$ on $N$, so $W$
is constant on $\Gamma$; if $W\neq0$ on $\Gamma$, then $\mathbf u$ is real-analytic near $\Gamma$, $\nabla F=2F\,T'$ on
$\Gamma$ ($T$ the unit tangent, $'=d/ds$, $s$ arclength) and the curvature of $\Gamma$ is positive. (c) If $\Gamma$ is a
closed loop and elliptic, then $W\neq0$ on $\Gamma$.

**(F2)** Let $W\neq0$ on $\Gamma$ and $|\mathbf B|=1$ on $\Gamma$ (replace $(\mathbf B,\mathbf u)$ by $(\mathbf B/b,b\mathbf u)$,
where $b$ is the constant value of $|\mathbf B|$ on $\Gamma$). Near every compact arc of $\Gamma$, $H=h(F,G)$ and $W=w(F,G)$ with $h,w$ real-analytic near
$(1,0)$, $h(1,0)=0$, $w(1,0)=w_0:=W|_\Gamma$; their Taylor coefficients at $(1,0)$ do not depend on the arc;
$d\psi=(h\,dF-G\,dG)/w$, hence $\partial_Gh=h\,\partial_G\log w+G\,\partial_F\log w$ and $h_G(1,0)=0$; and $\Gamma$ is
elliptic iff $h_F:=\partial_Fh(1,0)<0$.

**(F3)** (a) A closed loop in $\mathbb R^3$ with constant curvature $\kappa>0$ and constant torsion $\tau$ has $\tau=0$
and is a circle. (b) If, in the situation of (F2), the curvature, the torsion and the Frenet quadrupole
$\tilde Q=\tfrac12(n\cdot\nabla_n\mathbf B+i\,n\cdot\nabla_m\mathbf B)$ ($n,m$ the principal normal and binormal) are
constant on an arc of $\Gamma$, then $\mathbf u$ is a Killing field of $\mathbb R^3$ near that arc.

### 3. The expansion along the axis and its levels

**Setting.** $(\mathbf B,\mathbf u)$ is a pair along an arc $\Gamma_0$ with
$W\neq0$ and $|\mathbf B|=1$ on $\Gamma_0$, so that (F2) holds near $\Gamma_0$. Let $s$ be arclength and
$(T,e_1,e_2)$ a positively oriented parallel (Bishop) frame along $\Gamma_0$, unique up to a constant rotation; write
$\mathbf x=\gamma(s)+y_1e_1+y_2e_2$, $\zeta=y_1+iy_2$, and a normal vector $v_1e_1+v_2e_2$ as $v_1+iv_2$. $K=\kappa_1+i\kappa_2$
where $T'=\kappa_1e_1+\kappa_2e_2$ (so $K=\kappa e^{i\Theta}$, $\Theta'=\tau$). $\mathbf B=\nabla\chi$ with
$\chi=s+\sum_{n\ge2}\chi_n$, $\chi_n$ homogeneous of degree $n$ in $(\zeta,\bar\zeta)$ with coefficients functions of $s$,
$\chi_n=P_n+\tfrac12(c_n\bar\zeta^n+\bar c_n\zeta^n)$, where $P_n$ is divisible by $\zeta\bar\zeta$ and is determined by
$\Delta\chi=0$ from $K,c_2,\dots,c_{n-1}$ ($P_2=0$). $Q:=c_2$ (quadrupole), $C:=c_3$ (sextupole), $O:=c_4$ (octupole), and
$g:=K'+2\bar KQ$. Bars are complex conjugates; every identity below is a polynomial identity in which the barred
symbols may be treated as independent variables.

**Constants.** $h_F,h_{FF},h_{FFF},h_{FFFF}$: the first four $F$-derivatives of $h$ at $(1,0)$; $\omega_F,\omega_G$: the
first, $\ell_{FF},\ell_{FG},\ell_{GG}$: the second, $m_{FFF},m_{FFG},m_{FGG},m_{GGG}$: the third derivatives of
$\log w$ at $(1,0)$. The other derivatives of $h$ at $(1,0)$ follow from the identity in (F2) (for instance
$h_{GG}=\omega_F$, $h_{FG}=h_F\omega_G$).

**Levels.** For a function $f$ near $\Gamma_0$, $f_m$ is its part of degree $m$ in $(\zeta,\bar\zeta)$. *Level $n$*
($n\ge2$) is the set of conditions $(H-h(F,G))_m=0$ for $m\le n-1$ and $(W-w(F,G))_m=0$ for $m\le n-2$, with $h,w$
replaced by their Taylor series at $(1,0)$. Every pair satisfies every level (by (F2)).

**(L1) Level 2** $\iff$ $g'=h_FK-2\bar gQ$ (and the conjugate equation) and $2i(K\bar g-\bar Kg)=w_0$; together with
the definition of $g$: $K'=g-2\bar KQ$.

**(L2) Level 3.** Assume level 2. Then $(W-w)_1=0$ is equivalent to the sextupole relation
$$
\begin{aligned}
\bar K^2C={}&-\tfrac16K^3\bar Q+\big(\tfrac{17}{24}-\tfrac{\omega_F}6\big)K^2\bar g+\tfrac13K\bar K^2Q+\big(\tfrac{\omega_F}6-\tfrac34\big)K\bar Kg
-\tfrac{\omega_G}6Kg\bar g+\tfrac43K(Q\bar Q'+Q'\bar Q)\\
&+\tfrac{\omega_G}6\bar Kg^2-\tfrac83\bar KQ^2\bar Q-\tfrac13\bar KQ''-\tfrac23Q\bar Qg+\tfrac13Q'\bar g ,
\end{aligned}
$$
and, given it, $(H-h(F,G))_2=\mathcal C_3\cdot\big(\tfrac{\zeta^2}{2K^2}+\tfrac{\zeta\bar\zeta}{K\bar K}+\tfrac{\bar\zeta^2}{2\bar K^2}\big)$
with the real scalar $\mathcal C_3=Y+\bar Y+Z$,
$$
\begin{aligned}
Y={}&-2K^4\bar Q^2-K^3\bar K\bar Q'+\big(\tfrac{17}2-2\omega_F\big)K^3\bar Q\bar g+\big(2\omega_F-\tfrac{23}2\big)K^2\bar K\bar Qg
-\omega_Gh_FK^2\bar K\bar g-2\omega_GK^2\bar Qg\bar g\\
&+16K^2Q\bar Q\bar Q'+16K^2Q'\bar Q^2+2\omega_GK\bar K\bar Qg^2-8KQ\bar Q^2g+4KQ'\bar Q\bar g,\\
Z={}&(5h_F-h_{FF})K^2\bar K^2+4K^2\bar K^2Q\bar Q-4h_FK\bar KQ\bar Q+(4-\omega_F)K\bar Kg\bar g
+8K\bar K(Q\bar Q''+Q''\bar Q)+16K\bar KQ'\bar Q',
\end{aligned}
$$
where $\bar Y$ is $Y$ with every symbol replaced by its conjugate. So level 3 $\iff$ level 2, the sextupole relation,
and $\mathcal C_3=0$. (Machine-readable: `source_rows/c.txt`, `source_rows/C3.txt`.)

**(L3) Level 4** $\iff$ level 3, the octupole relation (`source_rows/O.txt`, from the $\bar\zeta^2$ coefficient of
$(W-w)_2$) and four further scalar conditions `w11`, `e03`, `e12` (with conjugates) in `source_rows/`; new constants
$h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG}$.

**(L4) Level 5** adds seven scalar conditions (after the quintupole $c_5$ is eliminated), from the parts of degree 3 of
$W-w$ and of degree 4 of $H-h$; new constants $h_{FFFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$. They are given in the
reduced coordinates of Section 4 (rows $R_1,\dots,R_7$).

**(L5) Levels $\le4$ as a flow.** Where $W\neq0$ and $Q\bar Q\neq0$, the solutions of levels $\le4$ are exactly the
integral curves of an explicit vector field on the 9-dimensional space of $(K,\bar K,g,\bar g,Q,\bar Q,Q',\bar Q',J)$,
$J=(\bar QQ''-Q\bar Q'')/(2i)$, depending on $h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$, along which an
explicit function $\Xi_4$ is constant (equal to $h_{FFF}$).

**(L6) Quadrupole-free arcs.** A real solution of levels $\le4$ on an arc with $w_0\neq0$ and $Q\equiv0$ has constant
curvature, and $g/K$ is constant (every $h_F$).

### 4. The reduced system

**Constants.** Fourteen complex numbers: $\delta$ and
$h_F,h_{FF},h_{FFF},h_{FFFF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$
(in the files: `dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG`). The first seven after $\delta$ are the
*lower* constants, the last five the *level-5* constants.

**Chart.** $U=\{(t,c,d,a,u,v,\eta)\in\mathbb C^7:\ tcd\neq0\}$, coordinate ring
$\mathcal O=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$ (in the files $\eta$ is `e`; $t^{-1},c^{-1},d^{-1}$ are
`ti ci di`). *Positions* $(t,c,d)$, *velocities* $(a,u,v,\eta)$.

**The derivation.** For fixed constants, $D$ is the $\mathbb C$-derivation of $\mathcal O$ with
$$
\begin{aligned}
Dt&=t\,(2(c+d-a)-\delta t), & Dc&=c\,(u+\sigma), & Dd&=d\,(v-\sigma), & \sigma&=\delta t+2(c-d),\\
Da&=h_F-a^2-2\delta tc, & Du&=A+\eta-u^2, & Dv&=A-\eta-v^2, & D\eta&=E,
\end{aligned}
$$
where $A$ (34 terms) and $E$ (142 terms) are the elements of $\mathcal O\otimes\mathbb Q[\text{constants}]$ given in
`rows/field.txt` as `A` and `D_e`; they contain only $\delta$ and the lower constants.

**Jets.** $r_1=u$, $s_1=v$, $r_2=A+\eta$, $s_2=A-\eta$, $r_{j+1}=Dr_j+u\,r_j$, $s_{j+1}=Ds_j+v\,s_j$ ($j\ge2$).

**The eight rows.** $R_0,\dots,R_7\in\mathcal O$ are the polynomials `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04`, `R4_H13`,
`R5_H22`, `R6_H31`, `R7_H40` of `rows/rows_chart.txt`, evaluated at the constants (equivalently, the polynomials of the
same names in `rows/rows_jet.txt` in $t^{\pm1},c^{\pm1},d^{\pm1},a,u,v$, the jets $r_2,\dots,r_6,s_2,\dots,s_6$ and the
constants, with the jets substituted). $Z\subset U$ denotes their common zero set.

**(R1) Where it comes from.** For a pair as in Section 3 and an arc on which $Q\neq0$, put $t=1/(K\bar K)$,
$c=Q\bar K/K$, $d=\bar QK/\bar K$, $a=g/K$, $u=Q'/Q$, $v=\bar Q'/\bar Q$, $\eta=\tfrac12(Q''/Q-\bar Q''/\bar Q)$ and
$\delta=K\bar g-\bar Kg=w_0/(2i)$. These are invariant under constant frame rotations. Then $P(s)=(t,c,d,a,u,v,\eta)(s)$
is a real-analytic curve in $U$ with $P'=D(P)$ and $P\subset Z$, at the pair's own constants. $C$ is eliminated by
(L2), $\mathcal C_3=0$ is solved for $(r_2+s_2)/2$ (giving $A$), one level-4 condition for $D\eta$ (giving $E$);
$R_0=\Xi_4-h_{FFF}$ carries the rest of level 4, and $R_1,\dots,R_7$ are level 5. Real data satisfy $t>0$,
$d=\bar c$, $v=\bar u$, $\bar\eta=-\eta$, $\bar a=a+\delta t$, $\delta\in i\mathbb R\setminus\{0\}$, and real lower and
level-5 constants; the torsion is $\tau=\tfrac i2\sigma$. Reality and closedness of the axis are used only in
Sections 1-2; Section 5 is complex algebra at fixed complex constants.

**(R2) Weights.** With weights $t:-2$; $c,d,a,u,v:1$; $\eta:2$; $\delta:3$; $h_F,h_{FF},h_{FFF},h_{FFFF}:2$;
$\omega_F,\ell_{FF},m_{FFF}:0$; $\omega_G,\ell_{FG},m_{FFG}:-1$; $\ell_{GG},m_{FGG}:-2$; $m_{GGG}:-3$ (powers of inverse
length), every component $D\xi$ is homogeneous of weight $\operatorname{wt}\xi+1$, and $R_0,\dots,R_7$ are homogeneous
of weights $2,5,7,2,4,6,8,10$. At fixed constants the system is not weight-homogeneous.

**(R3) The row $R_0$.** $R_0=\Xi_4-h_{FFF}$ with $\Xi_4$ free of $h_{FFF}$, quadratic in $\eta$ with
$\eta^2$-coefficient exactly $-16\,cdt^2$. $\Xi_4$ is not a first integral of $D$ ($DR_0\neq0$ in $\mathcal O$).

**(R4) Level 5 as constancy of rational functions.** $R_1,\dots,R_7$ are affine in the five level-5 constants; the
$7\times5$ coefficient matrix has rank $3+[Da\neq0]+[Db\neq0]$, $b:=a+\delta t$. Where $R_0=0$ and $Da\cdot Db\neq0$ the
seven rows are consistent, so there they hold iff the level-5 constants equal $\Phi(P)$ for a rational map
$\Phi:U\dashrightarrow\mathbb C^5$ (depending on $\delta$ and the lower constants). Thus the orbits of $D$ in $Z$ off
$\{Da\cdot Db=0\}$ are the orbits along which the six rational functions $\Xi_4,\Phi$ are constant.

**(R5) Velocity grading.** Give $a,u,v$ velocity degree 1, $\eta$ degree 2, positions and constants degree 0, and put
$s=u+v$, $\Gamma_\omega=(\omega_F-4)/(16\,tcd)$. The part of $D$ that raises the velocity degree by one is
$D_vt=-2at$, $D_vc=cu$, $D_vd=dv$, $D_va=-a^2$, $D_vu=\Gamma_\omega a^2-\tfrac14as+\eta-us$,
$D_vv=\Gamma_\omega a^2-\tfrac14as-\eta-vs$, $D_v\eta=\tfrac54a^2(v-u)+\tfrac52a\eta-\eta s$. At every position and all
constants, the common zero set at velocity infinity of the top-degree parts of the rows and of their first two
derivatives (on the double cover $\eta=2w^2$, in $\mathbb P^4_{(a:u:v:w:h)}$, $h=0$) is the union of the two smooth
conics $a=0,\ \eta=u(u+v)$ and $a=0,\ \eta=-v(u+v)$ and the directions $(u/a,v/a,\eta/a^2)=(Y,0,Y/2)$, $(0,Y,-Y/2)$,
$Y=\tfrac43\Gamma_\omega$.

### 5. The algebraic core and its parts

**Invariant subvarieties.** An irreducible closed $S\subset U$ with prime ideal $I(S)\subset\mathcal O$ is
*$D$-invariant* if $D(I(S))\subseteq I(S)$; then $D$ induces a derivation of the function field $\mathbb C(S)$.
"$D\neq0$ on $S$" means that this derivation is not zero. A *place of $S$ over $t=0$* is a discrete valuation $v$ of
$\mathbb C(S)$, trivial on $\mathbb C$, with $v(t)>0$, whose residue field has transcendence degree $\dim S-1$ over
$\mathbb C$ (for a curve: a point of its smooth projective model where $t=0$). It is *$D$-regular* if $D$ maps its
valuation ring $\mathcal O_v$ into itself and its maximal ideal $\mathfrak m_v$ into itself. Below, $k=1/t$,
$x=a+\tfrac12\delta t$ (the mean of $a$ and $b$) and $\ell=Dk/k=-Dt/t$.

**(T\*) The core.** Fix complex constants with $\delta h_F\neq0$. Every irreducible $D$-invariant $S\subset Z$ consists of
zeros of the vector field $D$ ("is stationary"). Equivalent forms, for the same constants:
(a) every complex-analytic solution $P(s)$ of $P'=D(P)$ with values in $Z$ is constant;
(b) with $J$ the ideal of $\mathcal O$ generated by all $D^kR_j$ ($k\ge0$, $0\le j\le7$): $Dt,Dc,\dots,D\eta\in\sqrt J$.
(T\*), (R1) and (L6), with (F1)-(F3) and a short argument on the arc, give Theorem (N). At $h_F=0$, (T\*) is *open*.

(T\*) is the conjunction of (P1)-(P5) below, for an irreducible $D$-invariant $S\subset Z$ with $D\neq0$ on $S$.

**(P1) Dimension and degree** (all complex constants with $\delta\neq0$). If $t$ is not constant on $S$, then
$\dim S\le3$, and $\dim S\le2\dim B$ where $B$ is the closure of the projection of $S$ to the positions. If $\dim S=3$,
then $S$ dominates the positions and $[\mathbb C(S):\mathbb C(t,c,d)]\le23$.

**(P2) No threefold** (all complex constants with $\delta\neq0$). $\dim S\neq3$. Stated through the places of $S$ over
the generic point of $\{t=0\}$, that is, the extensions $v$ of the $t$-adic valuation of $\mathbb C(t,c,d)$ to
$\mathbb C(S)$, normalized $v(t)=1$: with $m=-v(x)$ and $p=\max(0,m,-v(D(c+d)),-v(D(c-d)))$,
- (P2.0) $p\ge1$; if $m=p>0$ then $m=p=1$, $\omega_F=4$ and $\ell_{FG}=-2\omega_G$;
- (P2.1) $p=1$ with $m\le0$ does not occur;
- (P2.2) $m=p=1$ does not occur;
- (P2.3) $p=1$ with $0<m<1$ does not occur;
- (P2.4) $p>1$ does not occur.

**(P3) No surface** (complex constants with $\delta h_F\neq0$). $\dim S\neq2$. Parts:
- (P3.1) *Transverse places are invariant* (all constants, any $\dim S\ge2$, $t$ not constant): on a smooth projective
  model of $S$ on which $t$ is a morphism, every prime divisor over $t=0$ is invariant for the saturated foliation
  defined by $D$.
- (P3.2) *No $D$-regular place* ($h_F\neq0$): $S$ has no $D$-regular place over $t=0$, for every ramification index
  and residue dimension. This is the only use of $h_F\neq0$ in (T\*). At a $D$-regular place over $t=0$: if
  $h_F\neq0$, then $x$ and $\ell$ are bounded, $c+d$ is bounded, $c-d$ has a pole of order exactly $v(k)/2$ (so
  $c,d$ have poles of that order with opposite leading coefficients), and the residue of $x$ is not constant; if $c,d\in\mathcal O_v$, the residue of $x$ is constant (all constants).

**(P4) No curve with varying curvature** (all complex constants with $\delta\neq0$). If $\dim S=1$, then $t$ is
constant on $S$. Input: on the smooth projective model $\tilde S$ of a $D$-invariant curve $S\subset Z$ with $t$ not
constant, $k$ has a zero and a pole, and at every pole of $k$ one of the following holds:
(i) $x,\ell$ bounded: $(\lim x)^2=h_F$, and if $h_F\neq0$, $\lim\ell/x\in\{1,\tfrac43,2\}$;
(ii) $x$ bounded, $\ell$ unbounded: $\ell^2/k\to-1$, and $\sigma$ (the torsion, up to the factor $i/2$) is bounded;
(iii) $x$ unbounded: $Dx/x^2\to-1$, $\ell/x\to-2$,
$(\lim k/x^2,\ \omega_F)\in\{(-9,\tfrac{40}9),(\tfrac{583}5,-\tfrac{200}{583}),(-\tfrac{57904}{3711},-\tfrac{145}8)\}$,
$2\ell_{FG}+\omega_F\omega_G=0$ and $m_{FGG}=-\ell_{GG}\omega_F$.
At a pole of type (ii), complex arclength $\sigma_0$ (with $D=d/d\sigma_0$) is a local coordinate, $k=-4\sigma_0^{-2}+O(\sigma_0^{-1})$,
and in the variables of (L5) the state has a Laurent balance with pole orders $(1,1,1,1,1,1,2,2,4)$ whose Kovalevskaya
matrix has eigenvalues $-1,0,0,1,1,2,2,3,4$ (all lower constants). None of (i), (ii), (iii) occurs at level 5.

**(P5) Constant curvature** (all complex constants with $\delta\neq0$). If $t$ is constant on $S$, then $D=0$ on $S$.

## Attached

- `rows/`: the reduced system of Section 4 (`field.txt`, `rows_chart.txt`, `rows_jet.txt`; `README.md`; loaders
  `laurent.py` in plain Python, `python3 rows/laurent.py rows` checks it in seconds, and `load.sing` for Singular).
- `source_rows/`: the conditions of orders 3 and 4 of Section 3 (`README.md`; `load.sing` for Singular, with the
  derivative along the axis).
- `refs/`: Garren and Boozer, "Existence of quasihelically symmetric stellarators", Phys. Fluids B 3 (1991) 2822
  (PDF); Landreman and Sengupta, "Constructing stellarators with quasisymmetry to high order", J. Plasma Phys. 85
  (2019) (LaTeX source of the arXiv version); Burby, Kallinikos and MacKay, "Some mathematics for quasi-symmetry",
  J. Math. Phys. 61 (2020) (LaTeX source of the arXiv version).

## Tools

Web search and web fetch. On this machine: `python3` with the standard library, `numpy` and `scipy` (no `sympy`),
`Singular` 4.4, `msolve`, `julia`, `pdftotext`. Computations only to check hypotheses: seconds to minutes each.

## Setup

Independent lane; Claude Fable, effort xhigh. Time limit 3 hours from the start time below. 2 cores (shared with
other agents), 1 GB of memory for all your processes together.

## Setup at the start

- Started: 2026-12-06 22:45 (workstation time; the command date shows it). Time limit: 3 hours, until 2026-12-07 01:45.
- Cores: 2 (14-15). Memory: 1024 MB for all your processes together.
