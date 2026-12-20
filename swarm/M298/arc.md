# M298 · Six rows at zero pairing: where R.3 fails, a witness, and an arc estimate uniform in $nA$

**Status.** CLAIM, internally checked. The algebraic inputs are exact checks
([rows_r.py](rows_r.py) → [rows_r.txt](rows_r.txt), [check2.py](check2.py) → [check2.txt](check2.txt)).
The analytic steps (Lemmas O, 1–3) are written here by hand and have not been refereed.

Notation as in [E1b](../M280/proofs/B4.5_E1b.md) §0 and [X186 rotation.md](../X186/rotation.md) §1:
mode $n$, $D=in$, $N=|n|$, $\lambda^2=in$, $\Lambda=\sqrt N$, $P=T+in\omega$ on mode coefficients,
$\omega=AI'$, $I'=1/(b\rho^2)$. The states are $y,d,u,e,s,h$ and
$$w=Xh+A\,Xs,\qquad r=A\,Xh,$$
scaled as $U=(y,d/\lambda,u/\lambda,e/\lambda^2,s/\lambda^3,h/\lambda)$, $W=w/\lambda^5$ and $R=r/\lambda^3$.
Further notation: $F_*=H/J$, $\mathcal G=(TF_*+AmF_*^2)/I'$; $\xi\ge0$ is the flux distance from the
join; $\mathcal E$ is the error class of [X155 continuation](../X155/continuation.md) (2), with
fixed polynomial losses in $N$ allowed. The **clock** on a meridian is $d\tau=I'\,dl$ (so
$\dot{}=T/I'$), and the **phase** is $\vartheta$ with $T\vartheta=\omega$. For every state $Z$,
$\tilde Z=e^{in\vartheta}Z$, so $PZ=e^{-in\vartheta}T\tilde Z$.

Three kinds of join are treated:

* **(Z)** 34: $A(t_0)=0$, $H$ arbitrary on the join ($F_0=F_*|_{\rm join}$ nonconstant: $j=0$ in
  [X155 geometry §3](../X155/geometry.md#3-second-factor-a-periodic-ratio-and-inflections)).
* **(I$_1$)** B4.4b: $A(t_0)=0$ and an isodynamic join, $H=\xi H_1+O(\xi^2)$. The order is one by
  M181 Lemma 3.
* **(I$_j$)** B4.4c: $A(t_0)\ne0$ and an isodynamic join of order $j\ge1$, $H=\xi^jH_j+O(\xi^{j+1})$.

## 1. Exact facts (algebra)

| | Fact | Check |
|---|---|---|
| F1 | With $w,r$ as variables the constraint (6), $Pw$ and $Pr$ are polynomial in $A$: $A$ is never inverted | rows_r C1 |
| F2 | **R.3 at zero pairing:** the $r$ column of $Pw$ is exactly $I'D$, so $(P-p_u)W=I'R+m_WU+\Lambda^{-1}m_W^-U+\mathcal E$. Here $m_W$ has no $h$ entry, and its $U$ entries vanish at $A=0$ | rows_r C2, check2 D1 |
| F3 | $PU$ has no $w,r$ at any order (R.1), and $PR=-Am\,h_{\rm sc}$ exactly ($h_{\rm sc}=h/\lambda$) | rows_r C3 |
| F4 | The constraint has $w$ column $H$ and $r$ column $0$ at all orders in $D$ | rows_r C4 |
| F5 | **R.6 at zero pairing:** row 1 has $r$ coefficient $HI'$, and on the leading kernel ($y=e=0$, $d=d_*s$, $u=u_*s$, $s=-F_*W$) it equals $JI'(h+F_*R+\mathcal GW)$. The $A=0$ limit exists, with $\mathcal G=T(H/J)/I'$ there | rows_r C5, C6 |
| F6 | The leading $6\times6$ matrix of rows $C_0,\dots,C_5$ on $(y,d,u,e,s,w)$, with $h,R$ taken as sources, has determinant $\pm\det\mathcal F\cdot J^2I'\mathcal G$, where $\det\mathcal F=\pm B_0\,q(L_f)\,q(L_fN_2)$. On $(y,d,u,e,s,h)$ it is $\pm\det\mathcal F\cdot J^2I'$ | check2 D2, D3 (identity of rational functions at 6 random rational points, 3 with $A=0$; exact arithmetic) |

**F7 (the $H$-ideal lemma).** For every $i$, the $w$ and $r$ entries of the row $C_i$ are linear
differential expressions in $H$ along $T$, with smooth coefficients:
$$c_w^{(i)}=(T+p_u)^iH,\qquad c_r^{(0)}=0,\quad c_r^{(i+1)}=T c_r^{(i)}+I'D\,c_w^{(i)} .$$
*Proof.* $C_{i+1}=TC_i+C_i\mathsf M$, with $\mathsf M$ the matrix of the transports. By F3 the
block of $\mathsf M$ that sends $(w,r)$ into the $U$ equations is zero. So the $(w,r)$ columns of
$C_{i+1}$ are $T$ of those of $C_i$ plus those of $C_i$ times the $(w,r)$ block
$\begin{pmatrix}p_u&I'D\\0&0\end{pmatrix}$ (F2, F3). Start from F4. $\square$

*Consequence.* At an isodynamic join of order $j$, $H=\xi^jH_j+O(\xi^{j+1})$ with all
$T$-derivatives. So every $(W,R)$ entry of every scaled row is $\xi^j$ times a bounded function,
which converges as $N\to\infty$ and $\xi\to0$, **uniformly in $N$**. The factor $\xi^j$ can be
scaled out exactly. This is why the isodynamic cases have no moderate-mode problem below.

## 2. Where the six-row estimate fails, and a witness

**The failure point.** E1b's R.3 ("the $r_h$ term is in $\mathcal E$") and its R.6 rest on Src:
$|h|+|r_h|\le\mathcal E$, which at nonzero pairing comes from shear (dense irrational surfaces kill
the transported $h$). At zero pairing $h$ is a free transported defect. By F2 the $W$ equation
contains $I'R$ at weight zero. $R$ is a state of the meridian system that is independent of
$(U,W)$: the identity $r=Aw-A^2Xs$ gives $R=i\kappa W-A^2X(s/\lambda^3)$ with $\kappa=nA$, and $Xs$
is not a meridian state. For $\kappa$ of order one, nothing makes $R$ small, so "six rows with
$W$ as in R.3" is not a consequence of the equations. Dropping $R$ is worse than incomplete: the
reduced system ($\dot{\tilde W}\approx0$, $\tilde h+\mathcal G\tilde W\approx0$, $\tilde h$
constant) forces zero whenever $\mathcal G$ is nonconstant. It would "prove" the estimate from a
false input.

**Witness (approximate modes of the six rows that the eight states exclude).** Take any reference
of type (Z) or (I$_1$), any arc $\Gamma$ of the meridian with $|J|,|L_f|\ge c$ and $F_*\ne0$, any
$n$, and any $\kappa=nA$ (zero pairing, $|A|\le a$ on the slab). In phase-removed variables put
$$
\tilde h=h_0,\qquad \tilde W=\frac{c_0-h_0\tau}{F_*},\qquad \tilde R=\dot{\tilde W},\qquad
s=-F_*\tilde W,\quad (y,d,u,e)=(0,d_*s,u_*s,0).
$$
These satisfy the following, to relative order $a+\Lambda^{-1}$:
* rows $C_0,\dots,C_5$: rows $2$–$5$ vanish on the kernel of $M_1$; row $0$ is $Js+HW=0$; row 1 is
  $JI'(h_0+(F_*\tilde W)^{\cdot})=JI'(h_0-h_0)=0$ by F5, using $\mathcal G=\dot F_*+O(a)$;
* the transport of $U$ (R.1), and $Ph=0$;
* the corrected R.3 ($\dot{\tilde W}=\tilde R+O(a)$, F2).

They violate only the transport of the eighth state, $\dot{\tilde R}=-(Am/I')\tilde h=O(a)$. That
equation forces $\ddot{\tilde W}\approx0$, i.e. $F_*$ is a Möbius function of $\tau$ on $\Gamma$,
which periodicity and analyticity exclude (Lemma M). This gives a two-parameter family $(h_0,c_0)$
for every pairing profile near zero: flat zeros, intervals and accumulations of zeros of $A$, every
$\kappa$. In case (I$_1$) replace $F_*,\mathcal G$ by $\xi F_1,\xi G_1$ and take $h_0=\xi h_1$.
**Conclusion:** the six rows see the transported defect only through $h+F_*R+\mathcal GW$. The
states $w$ and $r$, with the transport of $r$, are indispensable. This is the brief's "if it fails"
branch, restricted to "six rows with $W$ alone" (§3 gives a route with $(W,R)$).

## 3. The arc estimate (HM1)

**Lemma O (observability on an arc).** Let $\Gamma=[\tau_1,\tau_2]$, $\hat B\in C(\Gamma;\mathbb C^{2\times2})$
and $\sigma\in C(\Gamma;\mathbb C^{1\times2})$. Let $\Psi$ solve $\Psi'=\hat B\Psi$ with
$\Psi(\tau_1)=1$, put $\phi=\sigma\Psi$, and
$c_{\rm obs}(\sigma,\hat B)=\inf_{|(a,x)|=1}\sup_\Gamma|\phi(\tau)x-a|$.
(i) If $c_{\rm obs}(\sigma_*,\hat B_*)=c_*>0$, then $c_{\rm obs}\ge c_*/2$ whenever
$\|\sigma-\sigma_*\|_\infty+\|\hat B-\hat B_*\|_\infty\le\delta_0$, with $\delta_0$ depending on
$c_*$, $|\Gamma|$ and $\|\sigma_*\|,\|\hat B_*\|$.
(ii) If $x'=\hat Bx+e_1$, $|\sigma x-a(\tau)|\le e_2$ and $|a(\tau)-a(\tau_1)|\le e_3$ on $\Gamma$,
then $|x(\tau_1)|+|a(\tau_1)|\le C(e_1+e_2+e_3)/c_{\rm obs}$.
*Proof.* (i) $\phi$ depends continuously on $(\sigma,\hat B)$ in sup norm (Grönwall). (ii) Use
Duhamel, $x(\tau)=\Psi(\tau)\big(x(\tau_1)+\int_{\tau_1}^\tau\Psi^{-1}e_1\big)$, and the definition of
$c_{\rm obs}$. $\square$

**Lemma M (not Möbius in the clock).** Let $F=H_j/J$ on the join, with $H_j,J$ analytic and
periodic in arclength, $J\not\equiv0$ and $F$ nonconstant. Let $K$ be analytic and strictly
increasing, with $K(l+L)=K(l)+K_L$ and $K_L>0$. Then on no arc where $J\ne0$ is
$F=(c_3-c_4K)/(c_1+c_2K)$ with $(c_1,\dots,c_4)\ne0$.
*Proof.* Such an identity gives $H_j(c_1+c_2K)=J(c_3-c_4K)$ on the arc, hence on $\mathbb R$ by
analyticity. Compare $l$ with $l+L$: $c_2H_j=-c_4J$, and then $c_1H_j=c_3J$. Either $F$ is constant
or all $c_i$ vanish. $\square$

The inputs of Lemma M are as follows. Analyticity along the join is 31 (`MagneticTimeAnalytic`), as
used by X155 geometry §1 and M181. Nonconstancy of $F$ is X155 geometry §3 for (Z) with
$F_0$ nonconstant, and M181 Lemma 2 for (I$_j$).

**Lemma 1 (HM1).** Fix an arc $\Gamma_0$ of the joining meridian on which $|\beta|\ge2c$ and the
row $L_f$ has norm $\ge2c$. In cases (I$_j$) this exists, since $\widehat S=-2(1+\eta)t$ on the
join and $t,\beta\not\equiv0$. In case (Z) it exists unless $A'(t_0)=0$ and $b\rho^2$ is constant
on the join (§6). There are $\epsilon_0,N_0,C,a_0$ such that for every level
$\xi\in(0,\epsilon_0]$, every mode with $N\ge N_0$, and the arc $\Gamma(\xi)$ over $\Gamma_0$,
$$
\sup_{\Gamma(\xi)}|h_{\rm sc}|\le CN^{a_0}\mathcal E,\qquad
\sup_{\Gamma(\xi)}\big(|W|+|R|\big)\le CN^{a_0}\xi^{-j}\mathcal E\qquad(j=0\text{ in case (Z)}).
$$
*Proof.*
1. *Slaving.* On $\Gamma(\xi)$ E1b Steps 2–5 hold for every $A$ (they use only R.2 and
   $\Delta\ge(1+\eta)\beta^2$). So $\|\mathcal M_0^{-1}\|\le C_\Gamma$, and for $N\ge N_0$,
   $\|\mathcal M^{-1}\|\le2C_\Gamma$. The six rows give
   $U=-\mathcal M^{-1}(\kappa W+\varrho R)+\mathcal M^{-1}\mathcal E$, where $\kappa,\varrho$ are
   the $W,R$ columns. In particular
   $h_{\rm sc}=\sigma_WW+\sigma_RR+\mathcal E$ with $(\sigma_W,\sigma_R)=(-\mathcal G,-F_*)+O(\Lambda^{-1})$
   (E1b Steps 11–12 with F5).
2. *Slow system.* Insert $U$ into F2 and F3. After phase removal this is a linear system
   $\tfrac{d}{d\tau}(\tilde W,\tilde R)=\hat B(\tilde W,\tilde R)+\mathcal E$. The phase
   $e^{in\vartheta}$ is common to all states and the scaled coefficients contain $A$ but never
   $nA$ (the scaling absorbs $D$), so **$\kappa=nA$ does not occur**. The defect obeys
   $Ph_{\rm sc}=\mathcal E$, so $\tilde h$ is constant up to $\mathcal E$, and
   $\sigma\cdot(\tilde W,\tilde R)=\tilde h+\mathcal E$ on $\Gamma(\xi)$.
3. *Leading models.* In case (Z), by F2 and D1 ($m_W=O(A)$, no $h$ entry) and $PR=O(A)$:
   $\hat B=\begin{pmatrix}0&1\\0&0\end{pmatrix}+O(\sup_{\rm slab}|A|+\Lambda^{-1})$ and
   $\sigma=(-G_0,-F_0)+O(\xi+\Lambda^{-1})$. Then $\phi_*=(-G_0,-(\tau-\tau_1)G_0-F_0)$, and
   $c_*>0$ iff $1,\dot F_0,(\tau-\tau_1)\dot F_0+F_0$ are independent on $\Gamma_0$, iff $F_0$ is
   not Möbius in $\tau$: true by Lemma M with $K=\tau$.
   In cases (I$_j$), by F7 $\sigma=\xi^j\hat\sigma$ with $\hat\sigma=(-G_j,-F_j)+O(\xi+\Lambda^{-1})$,
   and the $U$-feedback into $\hat B$ is $O(\xi^j)$. So
   $\hat B=\begin{pmatrix}e&1\\0&0\end{pmatrix}+O(\xi^j+\Lambda^{-1})$ with $e=p_u/I'$ on the join
   (and $e=O(A^2)$ at zero pairing). Divide the relation by $\xi^j$ and take
   $(\tilde h/\xi^j,\tilde W,\tilde R)$ as unknowns. With $E=\int e\,d\tau$ and
   $K=\int e^{-E}d\tau$: $\tilde W=e^E(W_1+R_1K)$, and
   $\hat\phi_*x=-G_je^E(W_1+R_1K)-F_jR_1$. Since $G_j=\dot F_j$, $G_je^E=dF_j/dK$. The three
   functions are $1,\ F_j',\ (KF_j)'$ in $K$, and they are independent iff $F_j$ is not Möbius in
   $K$: true by Lemma M. On an isodynamic join $p_u=2\eta t=T\log b^2$, so
   $K\propto\int b^{-2}d\tau$, which is M287's clock
   ([inbox_test §1](../M287/inbox_test.md)). At zero pairing $K=\tau$.
4. *Conclusion.* Apply Lemma O (i) with $\delta=O(\epsilon_0+\sup_{\rm slab}|A|+N_0^{-1/2})$, and
   Lemma O (ii) at the scaled level. The constants do not depend on $\xi,n,\kappa$. Scaled
   errors cost a fixed power of $N$. $\square$

**What Lemma 1 does not use:** $A(t_0)\ne0$, shear or a return multiplier, periodicity in $m$,
$|J|\ge c$ off $\Gamma_0$, the turns, or any pointwise finite order of the second factor. The
second factor of X155 (21), M181 (A1) and M287 (the Schwarzian of $F_j$ in $K$) is exactly the
Wronskian at one point of the three functions in step 3. Lemma 1 needs it nonzero at one point of
one arc.

**Numerical evidence for Lemma 1** ([arc_numeric.py](arc_numeric.py), float64). Model meridians
carry arbitrary smooth periodic values of the free coefficients (valid instances of the
free-algebra rows). The script builds the exact scaled generator and rows, slaves $U$, and
integrates the slow pair. The constant $c_{\rm obs}$ is stable in $N$ from $N\approx10^3$ and
uniform in $\xi$ after division by $\xi$, in (Z), (I$_1$) and (I$_j$). It does not move as
$nA\oint I'/2\pi$ crosses integers. It equals the leading model to 3 digits. On an arc where
$F_1$ is made Möbius in $\tau$ it collapses by a factor of more than 100 (negative control).

## 4. Transport around the meridian (HM2)

**Lemma 2.** At every level $\xi\le\epsilon_0$ and $N\ge N_0$, the bounds of Lemma 1 hold on the
whole meridian.
*Proof.* $T\tilde h_{\rm sc}=\mathcal E$ and $T\tilde R=-Am\,\tilde h_{\rm sc}+\mathcal E$ (F3)
hold on the whole meridian, with no inverse and no fast state. Integrate from a point of
$\Gamma(\xi)$. $\square$

This is where zeros of $J$, inflections and turns are passed: only the two transported scalars
cross them, never the fast block. That avoids M287's gap
$\Lambda^{-2/3}\ll d\ll\Lambda^{-1/2}$ ([inbox_test §2](../M287/inbox_test.md)).

## 5. The pointwise step (HM3)

**Lemma 3.** Treat $h,R$ as sources bounded by Lemma 2. Rows $C_0,\dots,C_5$ form, at each
point, six exact linear equations for $(y,d,u,e,s,w)$. After scaling, their determinant $p_n$ is
$\det\mathcal M'_0+O(\Lambda^{-1})$ in $C^{J_0}$, uniformly for $N\ge n_0$, and
$\det\mathcal M'_0=\pm\det\mathcal F\cdot J^2I'\mathcal G$ (F6). The $R$ column is $O(\xi^j)$ (F7),
so $|\varrho R|\le CN^{a_0}\mathcal E$ in every case.

*Finite order.* $\det\mathcal F\propto\beta^2(\dots)$ is a product of $q$-forms in $L_f$. $\beta$
is analytic along the join and not identically zero. $L_f$ has finite order at every join point by
the first-factor geometry (X155 geometry §2 for (Z); $\widehat S=-2(1+\eta)t$ for (I$_j$)).
$\mathcal G=\xi^jG_j+O(\xi^{j+1})$ with $G_j=\dot F_j$, and $J^2G_j=J\dot H_j-H_j\dot J$ is
analytic and not identically zero (Lemma M's hypotheses). The lowest homogeneous Taylor part of a
product is the product of the lowest parts, so $\det\mathcal M'_0$ has a nonzero mixed derivative
of finite order at every point of the join. Then X155 continuation §4 (the node lemma) applies
verbatim with $a_{21}$ replaced by $\det\mathcal M'_0$, and so does
[expansions §6](../M280/proofs/B4.5_expansions.md#6-observations-at-chosen-points-with-moving-bases-o-e2a).
Steps of $d_*=F^\delta$ give nodes where $|p_n|\ge cF^{\delta J_0}$. At a node, $(Y,s,W)$ are
bounded by $F^{-\delta J_0}$ times the sources and $\mathcal E$. The a priori bounds (1) bring
this back to every point. Zeros of $J$ and $\mathcal G$, inflections and turns are only
zeros of finite order here.

*Levels near the join.* Lemma 1 loses $\xi^{-j}$. Apply Lemmas 1–2 only at levels
$\xi\ge F^\delta$. For a node at a level $\xi'<F^\delta$, compare $h,R$ there with their values at
$\xi'+F^\delta$, using the a priori bounds on $Xh$ and $X(AXh)$; this costs $F^{1-\tau+\delta}$.

## 6. Assembly and scope

**Theorem (high modes, CLAIM).** In cases (I$_1$) (B4.4b) and (I$_j$), $j\ge1$ (B4.4c), and in
case (Z) under the two conditions below, there are $n_0,\delta,J'$ such that for $|n|\ge n_0$ and
$x\in D_\epsilon$
$$|v_n(x)|\le C|n|^{-2}\big(F^{2-\tau-\delta J'}+F^{1-\tau+\delta}\big),$$
which is X155 continuation (11). With the zero mode and the fixed modes (X155 §§1, 3; M181
Proposition B) this gives the high-mode step of 34, of B4.4b and of B4.4c.

*Proof.* Lemma 1 (with $j$ from the case) at the levels $\xi\ge F^\delta$, then Lemma 2, then
Lemma 3. Undo the weights. $\square$

**Exact scope.**
* (I$_1$) and (I$_j$): no further condition. This covers $j=1$ with zeros of $J$, any zero set of
  $A$ near $t_0$ at zero pairing, and every $\kappa$.
* (Z), first gap: **$A'(t_0)=0$ and $b\rho^2$ constant on the joining meridian.** Then
  $L_f\equiv0$ on the join and $\|\mathcal M_0^{-1}\|\sim\xi^{-C}$ on every arc. The slaving of
  Lemma 1 then needs $N\gtrsim\xi^{-2C}$, and moderate modes are not covered. X155 handles this
  case pointwise. I did not decide whether the case occurs. X155 geometry §2 shows only that
  $\widehat S$ then has flux order $\le2$.
* (Z), second gap: **$F_0\equiv C_0\ne0$** (X155's $j=1$ branch, 34 only). $\sigma_R=-F_*+O(\Lambda^{-1})$
  is not in an ideal of $\xi$, so its $O(\Lambda^{-1})$ correction competes with the $O(\xi)$
  observation when $N\lesssim\xi^{-2}$. Not closed. B4.4b has $F_0=0$, which F7 covers.

**Remark (E1b verbatim at $j\ge2$; by hand, CLAIM).** In case (I$_j$) with $j\ge2$, $|J|\ge c$ holds
on the whole collar ($\beta=\rho P_0/b$, M181 Lemma 1) and the two radial turns are simple. Lemmas 1–2
supply E1b's hypothesis Src at the levels $\xi\ge F^\delta$: $|h|\le CN^{a_0}\mathcal E$ and
$|r_h|\le CN^{a_0}F^{-j\delta}\mathcal E$. Then E1b Steps 1–12 apply **verbatim**, with Step 10's
propagation around the meridian replacing Lemma 3. X186's second case ($a_H<N^{-10}$, which needs
shear) does not arise. In (11) the ratio of $\Lambda^{-1}d_*^{-2}H_5$ to $\|\mathcal G\|_\infty$ is
$O(\Lambda^{-1}d_*^{-2})$, because $H_5$ and $\mathcal G$ both scale like $\xi^j$; at a point where
$|G_j|$ is maximal take $d_*\ge N^{-1/8}$. So B4.4c at $j\ge2$ = Lemma 1 + Lemma 2 + E1b, which
shares all of E1b with B4.5. At $j=1$, and for B4.4b, $J$ (respectively the meridian curvature)
may vanish, and Lemma 3 is needed instead.

**What the route needs** (the brief's question for B4.4c):

| Input | Needed? |
|---|---|
| $A(t_0)\ne0$ | no; $A$ enters only through smooth coefficients and a common phase |
| $\lvert J\rvert\ge c$ on the join | no; only on one arc (Lemma 1); zeros of $J$ are finite-order zeros in Lemma 3 |
| shear $\Theta'(0)\ne0$, return multipliers | no |
| two simple radial turns | no; the arc avoids them; finite order in Lemma 3 |
| analyticity along the join (31) | yes (Lemma M; finite orders in Lemma 3) |
| $F_j$ nonconstant (M181 Lemma 2; X155 geometry §3) | yes |
| first-factor finite order (X155 geometry §2; $\widehat S=-2(1+\eta)t$) | yes, at every point (Lemma 3) |
| second-factor finite order at every point (X155 (21), M181 (A1), 34's `ZeroJoinHighSecond`) | **no**: replaced by Lemma M on one arc, plus finite order of $G_j=\dot F_j$ |
| the eight states | **yes**: $w,r$ and the transport of $r$ are indispensable (§2) |
