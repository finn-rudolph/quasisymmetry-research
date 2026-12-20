# Question B: the selection is the weak condition (W) plus a choice of label

M301, 20 Dec. Evidence level: **CLAIM** (complete written argument, internally checked only). The algebra of §3 is
elementary; the label construction in §4 follows X140 [flat.md §1](../X140/flat.md), "Proof of sufficiency", with
the vacuum density replaced by $1/|C|$. This file is the force-free (constant-pressure) analogue of X140 flat.md §1.

**Setting (S)** of the brief: $B$ real-analytic, $B\ne0$, $\operatorname{div}B=0$, $J=\lambda B$ (constant pressure),
every field line near the closed embedded axis $\Gamma$ closed, regular nested label $s$ on the punctured tube, Boozer
QS on leaves $T_i=S_{t_i}$ shrinking to $\Gamma$, strength nonconstant and $T_i$ non-resonant (finitely many
resonant ones dropped). Notation as in M180 [proof.md](../M180/proof.md) §0: $F=b^2$, $\tilde F_k$, $\mathcal D$,
$N=\ker\mathcal D$ where $r=2$, $X=X_{ij}$, $a=B\cdot X$, $\beta=\iota_X\iota_B\Omega=(B\times X)^\flat$, $\alpha=B^\flat$.

## 0. The brief's observations

1. *Planar lemma.* **Correct.** The one-dimensional version is already M180 §9 item 1 (accepted in `90812a34`): on
   every segment issuing from a core point the zeros of the function accumulate at that point. So $r\le2$ holds
   without a label. The identity $\beta\wedge d\beta\equiv0$ is also correct and needs only $r\le2$: on $\{r=2\}$
   the line field $N$ is invariant under the flow of $B$ (M180 Lemma 2.1), so $[B,X]=cX$ and $\langle B,X\rangle$
   is involutive.
2. *Reduction of B.* **Correct in substance.** A sharper form, with a canonical label, is Theorem B below:
   (E) $=-\varphi^2\,dC\wedge dG$.
3. *Rank one with all lines closed.* **Correct.** This is the referee addendum's (D)
   ([REVIEW_addendum.md](../M275/REVIEW_addendum.md)). Details used below: $P$ maps $D\cap D_t$ to itself, so Baire
   applies on that disc and $P^q=\mathrm{id}$. Also $DP\in SL(2)$ because $P$ preserves the flux form. A finite-order
   element of $SL(2,\mathbb R)$ with a real eigenvalue is $\pm I$. Bochner linearization then gives $P=\pm\mathrm{id}$
   in analytic coordinates.

## 1. A canonical analytic label

Let $q$ be the order of the return map $P$ on a small analytic transverse disc $D$ at $x_0\in\Gamma$, and let
$\tau_q$ be the $q$-th return time. Extended along the flow, $\tau_q$ is analytic and $B$-invariant, and
$Y=(\tau_q/2\pi)B$ generates an analytic circle action. It is free off $\Gamma$, and $\Gamma$ has isotropy
$\mathbb Z_q$. Put
$$
G(x)=\int_0^{\tau_q(x)}\big(B\!\cdot\!\nabla F\big)^2(\phi_tx)\,dt ,
$$
where $\phi_t$ is the flow of $B$.

**Lemma 1.** For large $i$:
(i) $G$ is analytic near $\Gamma$ and $B(G)=0$;
(ii) $G=0$ on $\Gamma$ and $G>0$ on $T_i$;
(iii) $G$ is constant on $T_i$;
(iv) $dG(X_{ij})\equiv0$ and $d\tau_q(X_{ij})\equiv0$ for all $i,j$;
(v) on $D$, $0$ is a strict isolated minimum and the only critical point near $0$. Each small level of $G|_D$ is one
circle, its $Y$-saturation is a torus, these tori are nested, and every $T_i$ is one of them.

*Proof.*
- (i) The integrand and $\tau_q$ are analytic.
- (ii) $b=B_0$ is constant on $\Gamma$ (selections.md part 1, accepted by the addendum), so $B\cdot\nabla F=0$ there.
  On a non-resonant QS torus, $F=f(\chi)$ with $\tilde B\chi\ne0$, so no waveform is constant.
- (iii) On $T_i$, in Boozer angles, $\tilde B$ has constant components and $F=f(M\theta-N\varphi)$. So the waveforms
  of the lines in $\tilde B$-time are translates of each other, with one period. Magnetic time is $dt=d\tilde\tau/F$
  along each line, so the waveforms in magnetic time are translates too. $\tau_q$ is their common period. $G$ is a
  translation-invariant functional of them.
- (iv) On $T_i$, $X=gK$ is tangent and $G|_{T_i}$ is constant. So $dG(X)=0$ on $T_i$, hence everywhere by the planar
  lemma. The same argument works for $\tau_q$.
- (v) $T_i$ contains $Y$, which is transverse to $D$. So $c_i=T_i\cap D$ is a compact 1-manifold. It separates $0$
  from $\partial D$, and it lies in the disc of radius $R_i$.
  - The analytic set $\{G=0\}\cap D$ is locally connected at $0$ and misses every $c_i$. So near $0$ it is $\{0\}$.
  - A critical arc of $G|_D$ from $0$ would carry the constant value $G(0)=0$, so there is none.
  - For small $g>0$ the set $\{G\le g\}\cap D_\varepsilon$ is a compact planar surface whose only critical point is
    the minimum. The gradient points outward on its boundary. Poincaré–Hopf gives Euler characteristic one, so it is
    a disc, and $\{G=g\}$ is one circle.
  - $c_i$ is a circle about $0$ inside the circle $\{G=G(T_i)\}$, so the two are equal.
  - For $q=2$ the same holds $P$-equivariantly. The saturation of a $P$-invariant circle about the fixed point is a
    torus. $\square$

So **every selected torus is a level of one analytic function with a finite-order jet**. Its levels form an analytic
foliation $\mathcal G$ by nested tori. It agrees with the given foliation on the $T_i$, not in between.

## 2. The weak condition for $G$

$dG$ annihilates $B$ and every $X_{ij}$. So $\beta_{ij}=\varphi_{ij}\,dG$ with
$\varphi_{ij}=\langle\beta_{ij},dG\rangle/|dG|^2$, which is analytic off $\Gamma$; there $dG\ne0$ by Lemma 1(v). Let
$Z'$ be the analytic set where all $\varphi_{ij}$ vanish, that is, where every $X_{ij}$ is parallel to $B$. On
$U\setminus(\Gamma\cup Z')$ we have $r=2$. Define
$$
u=X_{ij}/\varphi_{ij}\qquad\text{(independent of the pair), the section of $N$ with }\iota_u\iota_B\Omega=dG .
$$

**Lemma 2.** On $U\setminus(\Gamma\cup Z')$:
$$
B\times u=\nabla G,\qquad u(F)=0,\qquad [u,B]=0,\qquad \operatorname{div}u=0 .
$$
For $C:=B\cdot u$, force-freeness gives $u(F)=B(C)$, so $B(C)=0$. Also $a=\varphi C$.

*Proof.*
- $[u,B]=0$. We have $[B,X]=cX$ and so $L_B\beta=c\beta$. Since $L_BdG=0$, this gives $B\varphi=c\varphi$, and then
  $[B,X/\varphi]=0$.
- $\operatorname{div}u=0$. By $\nabla\times(B\times u)=B\,\operatorname{div}u+[u,B]$ we get $0=B\operatorname{div}u$.
- $u(F)=B(C)$. We have $L_u\alpha=\iota_u\iota_J\Omega+dC=\lambda\,dG+dC$ and $L_u\alpha=(L_ug)(B,\cdot)$, because
  $L_uB=0$. Evaluating at $B$ gives $u(F)=(L_ug)(B,B)=B(C)$. $\square$

So near the axis **$B$ is weakly quasisymmetric (W) for the label $G$**, in the symmetry-field form of
`PROBLEM_STATEMENT.md`. At constant pressure, (W) for $G$ means just that $C$ is constant along lines.

## 3. Theorem B: what the selection says, and what (E) is

On a non-resonant $T_i$, $K_i\nparallel B$ and $K_i$ spans $N$ wherever $r=2$. So $T_i\cap Z'\subset Z_1$, and
$Z_1\cap T_i$ is nowhere dense in $T_i$ except for finitely many $i$ (an analytic set containing an open piece of the
analytic surface $T_i$ contains $T_i$; M180 Lemma 3.3). Statements on $T_i$ below are on $T_i\setminus Z_1$, then by
continuity.

**Theorem B.** In (S), on $U\setminus(\Gamma\cup Z')$:

(a) $\displaystyle (\mathrm E)=a\,d\beta-da\wedge\beta=-\varphi^2\,dC\wedge dG$.

So (E) holds iff $C$ is a function of $G$, that is, iff (W) is two-term for $G$. Equivalently,
$\operatorname{div}(X/a)=\operatorname{div}(u/C)=-u(C)/C^2=0$, or every $\mathcal G$-level is Boozer QS for the label
$G$.

(b) On each $T_i$, $C$ has constant sign and
$$ ds=\epsilon_i\,\frac{A_i}{w_i}\,\frac{dG}{C}\qquad(\epsilon_i=\pm1), $$
with $A_i=\alpha(K_i)\ne0$ and $w_i=\gamma_s(K_i)$ the Boozer pairings of the QS generator.

(c) Conversely, let $T$ be a $\mathcal G$-level with $T\cap Z'=\emptyset$, $C\ne0$ and $F$ nonconstant on $T$, and
let $s$ be any label with $T$ as a level. Then $T$ is Boozer QS for $s$ iff $ds\propto dG/C$ on $T$ with a constant
factor.

*Proof.*
- (a) $a=\varphi C$, $\beta=\varphi\,dG$, $d\beta=d\varphi\wedge dG$, so
  $a\,d\beta-da\wedge\beta=\varphi C\,d\varphi\wedge dG-(C\,d\varphi+\varphi\,dC)\wedge\varphi\,dG=-\varphi^2dC\wedge dG$.
  $C$ is $B$-invariant and $\langle B,u\rangle$ spans the level. So $dC\wedge dG=0$ iff $u(C)=0$, and
  $\operatorname{div}(u/C)=u(1/C)$.
- (b) Both $K_i$ and $u$ are nonvanishing tangent sections of $N$, so $K_i=hu$ with $h\neq0$ of fixed sign. Then
  $\alpha(K_i)=hC=A_i$ and $\gamma_s(u)=\pm(\iota_u\iota_B\Omega)(\nabla s)/|\nabla s|^2=\pm\,dG/ds$. Hence
  $w_i=\pm h\,dG/ds$. $A_i\ne0$ by selections.md part 1.
- (c) Put $K=u/C$, so $\alpha(K)=1$ and $\gamma_s(K)=\pm(dG/ds)/C$. If the latter is constant, $K$ has constant
  components in the Boozer angles of $(\alpha|_T,\gamma_s)$. These exist since both forms are closed and
  $\alpha\wedge\gamma_s=F\nu_s\ne0$. Then $K(F)=0$, and since $F$ is nonconstant, $K$ is rational. The converse is (b).
  $\square$

**Reading.** The selection fixes the **given label's spacing** on each $T_i$, namely $ds\propto dG/C$. It says nothing
about the **field quantity** $u(C)$, the oscillation of $C=B\cdot u$ along the $\mathcal G$-levels. (E) is exactly
$u(C)=0$. A condition on the $T_i$ equivalent to (E) is:

> on infinitely many $T_i$ the given spacing is proportional to the canonical one, $ds\propto dG$; equivalently, the
> $T_i$ are also Boozer QS for the canonical label $G$.

This follows from (a), (b) and the planar lemma: $C$ constant on $T_i$ gives $dC\wedge dG=0$ on $T_i$. The brief's
observation 2 is the same statement in its notation, with $f\propto C$.

## 4. Converse: every two-term defect is realized by some selection

**Proposition 4.** Let $B$ be real-analytic, nonvanishing, divergence-free and force-free near an embedded closed
field line $\Gamma$, with all lines closed near $\Gamma$. Let $G$ be analytic with $B(G)=0$ and a strict isolated
minimum $0$ on $\Gamma$, and let $u$ be analytic off $\Gamma\cup Z'$ with $B\times u=\nabla G$,
$\operatorname{div}u=0$, $u(F)=0$. Let $g_i\downarrow0$ be values whose levels $T_i$ miss $Z'$ and carry $C\ne0$ and
nonconstant $F$. Then there is a smooth label $s$ on the punctured tube with the following properties:
- $B(s)=0$, $ds\ne0$, and the levels are nested tori shrinking to $\Gamma$;
- every $T_i$ is a level of $s$ and is Boozer QS for $s$, non-resonant, with nonconstant strength.

If $C$ is not a function of $G$, then (E) fails, $B$ has no rotation symmetry, and every defining label of the
foliation of $s$ that is $C^\infty$ through $\Gamma$ is flat there.

*Proof.*
- **Construction.** Use the analytic chart $(G,\theta)$ on the punctured orbit disc, with $\theta$ an angle along the
  levels. Take disjoint bands $|G-g_i|<\varepsilon_i$ and $d_i(\theta)=|C(g_i,\theta)|^{-1}/(2\max|C|^{-1})$. Set
  $$
  S=G+\sum_i(d_i(\theta)-1)(G-g_i)\,\chi_*\big((G-g_i)/\varepsilon_i\big)
  $$
  with the bump $\chi_*$ of X140 flat.md l. 136–143. Then $\partial_GS\ge d_i>0$ on the bands, $S=G$ elsewhere, and
  $dS=d_i\,dG\propto dG/C$ on $T_i$. The levels of $S$ are graphs over the level circles, and their $Y$-saturations
  are nested tori.
- **QS on $T_i$.** Theorem B(c) applies. Non-resonance holds because $u\nparallel B$ off $Z'$. A smooth increasing
  relabeling $\Lambda(S)$ keeps all this.
- **(E) fails.** If $C\neq C(G)$, then (E) fails by Theorem B(a). The algebra of (a) uses only the data of the
  proposition.
- **No continuous Euclidean symmetry.** A Euclidean Killing field $V$ (rotation, translation or screw) with
  $[V,B]=0$ annihilates all $\tilde F_k$, so $V=\mu u$ on the rank-two set. Also $\alpha(V)$ is $V$-invariant, since
  $L_V\alpha=0$. So $u/C=V/\alpha(V)$ is divergence-free, which is (E).
- **Flatness.** Let a label be $C^\infty$ through $\Gamma$ and define this foliation. It has the $T_i$ as levels with
  the spacing of (b). If its jet were nonzero at a core point, the jet argument of
  [M180 analytic.md, Accumulation](../M180/review/analytic.md#accumulation) would give (E). $\square$

## 5. Consequence for `d26e56f8`

At constant pressure with all lines closed, `d26e56f8` is **equivalent** to the following question about weak
quasisymmetry. The hypothesis that every smooth label is flat is no restriction: it follows from the failure of (E).

> **(W\*)** Let $B$ be real-analytic, force-free, with all lines closed near an embedded closed field line, weakly
> quasisymmetric for an analytic label $G$ with a strict minimum on the line ($B\times u=\nabla G$,
> $\operatorname{div}u=0$, $u\cdot\nabla|B|=0$), with $|B|$ nonconstant and $B\cdot u\ne0$ on a sequence of levels.
> Must $B\cdot u$ be a function of $G$?

- **"Yes"** gives (E), then QS on the $\mathcal G$-levels, then rotation by `9f1389bc` and `9bf982ee`.
- **"No"** gives an analytic non-symmetric equilibrium with infinitely many Boozer-QS tori accumulating at its axis.
- **The label is not the issue.** No argument from the selection alone can give (E). A proof of `d26e56f8` here must
  be a rigidity theorem for closed-line force-free (W) fields near an axis. This is the "(W) on closed-line surfaces"
  side question in the graph, `7a162f01` and `d062b43e`, but in the branch $u\ne0$ with $|B|$ constant on the axis
  (case (i) of `d062b43e`, here at constant pressure).
- **Vacuum.** The vacuum analogue is X140 flat.md §1 and `18a60bf8`. There the same equivalence appears with the
  divergence identity (5) in place of (E).

**Waveform-chart form of (E) (CLAIM).**

*The chart.* For $P=I$, let $z$ be the analytic waveform mode of rank_one.md: a diffeomorphism near $0$ in rank two,
a homeomorphism in rank one. Then $b=\Phi(e^{i\nu t}z)$, where $t$ is the circle time and $\Phi$ is analytic
(X140 flat.md l. 98–125, transferred). By rank_one.md 2(b) and its rank-two analogue, $G=\Psi(|z|^2)$ with
$\Psi'>0$. Write the flux form on the orbit disc as $\bar\Omega=\iota_B\Omega=\sigma(z)\,dx\wedge dy$ with $z=x+iy$.

*Formula for $u$.* By the computation $u^t=-\bar u(\varphi)$ with phase $\varphi=\arg z/\nu$
([check_model.py](check_model.py) (a) checks it in a model),
$$
u=\frac{2\Psi'(|z|^2)}{\sigma(z)}\,R,\qquad R=\frac1\nu\,\partial_t-\partial_{\arg z}.
$$
$R$ generates a circle action that commutes with $B$ and preserves $|B|$, so $R$ is a constant multiple of $K'$
below. Hence $\alpha(R)=A(|z|)$ and $C=2\Psi'A/\sigma$.

> **(E) holds iff the magnetic flux density $\sigma$ in the waveform chart $z$ is radial,**

that is, iff the rotation of the chart preserves the flux form. The selection prescribes only the given label's
spacing $ds\propto\sigma\,dG$ on the $T_i$. It leaves the angular part of $\sigma$ free. This matches X140's vacuum
remark that the label construction works "irrespective of whether the density $D$ is invariant under continuous
rotation" (flat.md l. 164–167).

**(W\*) as an explicit PDE system (rank two, $P=I$; CLAIM).**

*The system.* Use the circle time $t$ and the waveform chart $\xi=z$ as coordinates. Let $X(t,\xi)$ be the Euclidean
embedding, with $B=c(|\xi|)\,\partial_t$ and $b=\Phi(e^{i\nu t}\xi)$. The data are $\Phi$, the radial function $c$,
$\nu$ and the density $\rho(\xi)$. Then (S)-rank-two is equivalent to
$$
\text{(I)}\ \ |X_t|^2=\frac{\Phi^2}{c^2},\qquad
\text{(II)}\ \ X_{tt}\cdot X_j=\frac{\partial_j(\Phi^2)}{2c^2}\ \ (j=x,y),\qquad
\text{(III)}\ \ \det(X_t,X_x,X_y)=\rho(\xi),
$$
with (E) $\iff$ $\rho$ radial. The three equations come from:
- (I) is $|B|=\Phi$;
- (II) is $\nabla(F/2)=D_BB$, the $dt\wedge dx^j$ components of $d\alpha=\lambda\iota_B\Omega$. The remaining component
  defines $\lambda$, which is then automatically $B$-invariant;
- (III) is $\operatorname{div}B=0$.

The weak generator is $u=(2\Psi'/c\rho)R$ (by direct check: it satisfies $B\times u=\nabla G$, $\operatorname{div}u=0$
and $u(F)=0$).

*Counting.* In a formal expansion in $\xi$ with $t$-periodic coefficients, degree $k$ has $3(k+1)$ unknown real
functions of $t$ and $4k+1$ equations: $k+1$ from (I), $2k$ from (II), $k$ from (III). So the system is
underdetermined at degree 1, square at degree 2, and overdetermined by $k-2$ functions from degree 3 on, as in
Garren–Boozer. The constant data per degree are $\Phi$'s $k+1$ coefficients, $c$, and the integration constants of
$\rho$.

*Through second order (E) is not forced.* The binormal components $f_B,h_B$ of the second-order term enter none of
(I) through degree 2, (II) through degree 1, or (III) at degree 0. They enter the linear coefficient $\delta$ of the
flux density with coefficients $-2\bar e_N$ and $e_N$. At first order $\bar e_N=e^{-i\nu t}/\kappa\ne0$. So for any
solution of the remaining equations of order $\le2$, $\delta\equiv\delta_0$ can be imposed with any constant
$\delta_0$. (E) needs $\delta_0=0$, since a radial function has no linear part. The bookkeeping is checked exactly by
[order2.py](order2.py) ([order2.txt](order2.txt), ALL OK).

*First order, by hand (not machine-checked).* Write the first-order binormal coefficient as
$e_B=e^{i\nu t}(s-i\rho_0\kappa/4)$. The $\bar\xi$-coefficient of (II) at degree 1 requires $\operatorname{Im}(\bar e_t\cdot e)$
to be constant. That is a Riccati equation for $s$, the analogue of the Garren–Boozer $\sigma$-equation, with the
constant playing the role of $\iota$.

*Consequence.* A proof of (E) along these lines must come from the third or a higher order, where the system first
becomes overdetermined.

**Rank-two form (remark, CLAIM in outline).** Suppose the core history has rank two; by rank_one.md this holds iff
$\kappa>0$.
- Then $K_\alpha:=u/C=X/a$ is analytic through $\Gamma$, equal to $B/B_0^2$ there: it is the field $V$ of
  selections.md part 4.
- $K_\alpha$ has closed orbits on every level with nonconstant $F$, by the commuting-lattice argument. Normalized by
  its analytic period, $K'=(2\pi/T_\alpha(G))K_\alpha$ generates an analytic circle action commuting with $B$. It
  preserves $|B|$ and has $\alpha(K')=2\pi/T_\alpha(G)$, a flux function.
- With $Y$ it gives a $T^2$-action whose orbits are the $\mathcal G$-levels and which preserves $B$.
- In the $T^2$ coordinates $(G,\theta_1,\theta_2)$ the Euclidean volume density is $\rho(G,\theta_2)$. (E) holds iff
  $\partial_{\theta_2}\rho=0$, that is, iff $K'$ preserves volume.
- Force-freeness gives only $\lambda\rho=h(G)+\partial_{\theta_2}g_{1G}$. So whatever forces $\partial_{\theta_2}\rho=0$
  must come from the flatness of the Euclidean metric, as in the Garren–Boozer overdetermination.
