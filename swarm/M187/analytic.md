# Real analyticity of the transverse single-surface examples through the axis

Lane M187, 13 December 2026. **Evidence: CLAIM (internally checked).** The exact identities of §2 and §5 are
checked by `curl_check.py` (for $|\alpha|\le2$) and `curl_check3.py` (for $|\alpha|=3$). Their outputs,
`curl_check.txt` and `curl_check3.txt`, both read ALL PASS. Lemma 5.1(iii) is also proved at every order (§5). The
linear estimate of §4 is proved in full here. **ORCH, 14 December.** Read this draft with the [referee corrections](REVIEW.md#L56) and [interior proof](review/interior.md). In §§4 and 7.3 the QH branch needs $0.63$ and $\sqrt u$ where the QA branch uses $9/20$ and $u$ for the geometric bounds.

The nonlinear induction of §6 is written out in full:
- the lagged normalization;
- the factor bounds, with their Sobolev and time-derivative losses;
- the product sums (Lemma 6.2).

The scheme is the classical one of Friedman (1958) and Morrey (1958/1966), adapted to values in $\mathfrak B_w$.

## 0. Statements

Write $\mathcal T=X(\overline D\times S^1)$ for the closed solid torus bounded by the selected QS leaf $r=1$, with $D$
the unit label disk. Let $\nu=\sigma+\kappa$ (X144) or $u$ (X148).

**Theorem 1 (X144 first construction, [a808ac75]).** There is $m_0$ such that the following holds for every
$m\ge m_0$ and every admissible cutoff $\zeta$ in `X144/transverse.md` (4). The force-free field $B$ of the
construction is real analytic in Cartesian $x$ on an open neighbourhood of $\mathcal T$. This includes the magnetic
axis. The threshold is X144's threshold, raised so that $\nu\le\nu_1$. The constant $\nu_1$ is fixed by the single
smallness condition (4.2) below.

**Theorem 2 ([987793c5]).** The same holds for the $(4,5m)$ phase construction of `X144/phase.md`.

**Theorem 3 (X148 QA and QH, [d4dd018b]).** For all sufficiently large $m$, both $B$ and $p$ are real analytic on an
open neighbourhood of $\mathcal T$ in the QA $(1,0)$ example and in the QH $(1,2m)$ example. This is less checked than
Theorems 1 and 2 (§7.3).

**Not claimed.**
- **Labels.** X144's own labels $y$ are not claimed analytic, since its gauge contains $\zeta$. Lemma 1.2 replaces them
  with labels $\tilde y=G(y)$, which are analytic functions on space.
- **Other quantities.** The flux label $\psi$ (built with a cutoff flow in X144 §5), the Boozer angles off the leaf and
  the dependence on $m,\sigma,\kappa,u,\gamma,\beta$ are not claimed analytic.
- **Uniformity.** No uniformity in $m$ is claimed. The neighbourhood and the radius of analyticity depend on $m$.
- **Unchanged properties.** The field is the same field. Nesting, the QS trace, field-only asymmetry, $\iota\equiv m$
  and zero shear are therefore unchanged.

**Structure of the proof.**
1. Analyticity of an immersion in some label chart gives analyticity of $B$ (§1).
2. X144's chart is relabeled to the analytic gauge $\Pi[R(-t)\tilde U]=y$, $\Pi\tilde Z=0$, by $X\circ G^{-1}$. No
   time shift is needed (§1).
3. An a-posteriori regularity theorem shows that every smooth solution of the bulk equations near the seed is jointly
   analytic in $(y,t)$ on the open label disk, including the core. The solution must lie in an analytic gauge and be
   holomorphic in $t$ on a uniform strip. Neither QS nor the boundary condition enters (§§2–6).

The structural reason is in §2.1. The connection form satisfies $b_i=A(X_t)\cdot X_i$ with one covector $A$ for both
$i$. So its curvature $\operatorname{curl}_y b=dA\wedge dX$ contains no second label derivative. This makes the bulk
system a first-order **elliptic** system in the labels, with time derivatives only of lower label order or under
$T^{-1}$. The characteristic $n=0$ sector of the brief's symbol check is then exactly the mean sector, and that sector
is fixed algebraically by the gauge.

## 1. Reduction to an analytic immersion in an analytic gauge

Work with the physical immersion $X(y,t)\in\mathbb R^3$, $t=m\tau$. Put $V=X_\tau=mX_t$, $h=|V|^2$ and
$X_i=\partial_{y_i}X$. The field is $B\circ X=V/h$ (X144), or $a(S)V/h$ with $S=\Pi F$ (X148).

**Lemma 1.1.** Let $O\subset\mathbb R^2\times\mathbb R$ be open, and let $X$ be real analytic on $O$ with
$\det(V,X_1,X_2)\ne0$. Then $B$ is real analytic on the open set $X(O)$. In X148, $p$ is real analytic there as well.

*Proof.* Near each point $X$ is an analytic local diffeomorphism, so its local inverse $x\mapsto(y,t)$ is analytic.
The function $V/h$ is analytic in $(y,t)$. In X148, $S(y)=\frac1{2\pi}\int_0^{2\pi}F(J^1X)\,dt$ is analytic in $y$.
The profiles $a$ and $p$ are analytic for $S>-d^2/2$ (`pressure.md` (2),(4)). Compose. ∎

This is the "if" half of the brief's remark. Only this half is used.

**Lemma 1.2 (relabeling X144).** Let $G(y)=y+\zeta(|y|)\,y\,d(\arg y)$ be the gauge function of `transverse.md` (4).
Then:
- $G$ is smooth and equal to the identity on $|y|\le 1/2$, and $G-\mathrm{id}=O(\nu)$ in every fixed $C^K$.
- On the collar of `transverse.md` §4 the radial continuation uses the $r$-derivative of (4) with $\zeta=1$. There
  $\Pi[R(-t)U]=y(1+d(\arg y))=G(y)$ as well, so $G$ is a diffeomorphism of the enlarged disk $D_{\rho_1}$ onto its
  image.

Define $\tilde X(y,t)=X(G^{-1}(y),t)$. Then:

1. $\tilde X$ has the same image and the same field as $X$, and $\tilde X(0,\cdot)=X(0,\cdot)$ is the axis.
2. $\tilde X$ solves the bulk equations $T\tilde\mu=T\tilde b=0$.
3. $\Pi[R(-t)\tilde U]=y$ and $\Pi\tilde Z=0$.
4. $\tilde X$ is holomorphic in $t$ on the same strip $S_W=\{|\operatorname{Im}t|<W\}$, and all its $y$-derivatives
   are bounded there.
5. $\tilde X$ is $O(\nu)$-close to the seed in $C^K$ on that strip.

*Proof.*
- **Bulk.** The chart change $(y,t)\mapsto(G^{-1}y,t)$ does not move $t$. It gives
  $\tilde\mu=\mu\circ G^{-1}+\log\det D(G^{-1})$ and $\tilde b=(G^{-1})^*b$, both independent of time.
- **Gauge.** The frame decomposition $X=e_R(\tau)+\epsilon P(\tau)U+m\epsilon^2e_\phi(\tau)Z$ involves only $\tau$, so
  $\tilde U=U\circ G^{-1}$ and $\tilde Z=Z\circ G^{-1}$. Then $\Pi[R(-t)\tilde U](y)=G(G^{-1}y)=y$, and
  $\Pi\tilde Z=0$ because $\Pi Z=0$.
- **Strip and closeness.** The strip holomorphy, the derivative bounds and the closeness follow from
  `spin-iteration.md` 49–55, which gives all derivatives on the strip of width $W$ and $O(\nu)$ closeness through
  order 180. On a slightly smaller collar they follow from the analytic collar solution.

No time shift is needed. The time gauge $\Pi Z=0$ of X144 is already the analytic one. ∎

The same lemma applies verbatim to the phase construction, whose gauge is (4) with $d=ud_1$. X148 needs no relabeling.
Its gauge `pressure.md` (5) reads $\Pi[R(-t)U]=y+u\,y\,\mathcal Hq(y)=:G(y)$ and $\Pi Z=0$. Here $\mathcal Hq$ is a
harmonic extension of a boundary function that is analytic on a strip, so $G$ is real analytic on a disk of radius
greater than one. The collar of `pressure-collar.md` §3 uses the same target $\partial_r G$.

## 2. Structure of the bulk equations

### 2.1 The connection form and its curvature (exact)

From `transverse.md` (1), $b_i=V\cdot X_i/(m\epsilon^2h)$ with $V=mX_t$. Hence
$$
 b_i=A(X_t)\cdot X_i,\qquad A(X_t)=\frac{X_t}{m^2\epsilon^2|X_t|^2},
 \qquad
 \operatorname{curl}_y b=\partial_1A\cdot X_2-\partial_2A\cdot X_1
   =A'(X_t)[TX_1]\cdot X_2-A'(X_t)[TX_2]\cdot X_1 .                \tag{2.1}
$$
The terms $A\cdot\partial_1X_2-A\cdot\partial_2X_1$ cancel because both components use the same $A$. Geometrically,
$B^\flat$ pulls back to $d\tau+m\epsilon^2b$ and $m\epsilon^2 b=m\epsilon^2A\cdot dX$ on label directions, so the
curvature is $m\epsilon^2\,dA\wedge dX$. Also $\mu=\log(\det(V,X_1,X_2)/(\epsilon^2h))$ depends only on
$\Psi:=(X_t,X_1,X_2)$. `curl_check.txt` checks (2.1) for a generic $X(y_1,y_2,t)$: the orders of derivatives of $X$ in
$\operatorname{curl}_yb$ are $(y,t)\in\{(1,0),(0,1),(1,1)\}$.

### 2.2 Exact linearization at a solution (X144 (6),(7), ACCEPTED verdict 1)

Write a variation as $\delta X=m\epsilon^2vV+W_i\eta_i$, that is $(\eta,v)=M(\Psi)\,\delta X$. The matrix $M$ is
invertible and analytic in $\Psi$ near the seed; its inverse is (6). The identity (7) holds for every $X$. Suppose now
that $X$ solves $T\mu=Tb=0$. Then $D_i=\partial_i-\kappa b_iT$ commutes with $\Pi$ and $Q$. Put $z=Q\eta$, $u=Qv$
and $\hat\lambda=\operatorname{curl}_yb$. Then
$$
 Q\mu'[\delta X]=e^{-\mu}D_i(e^\mu z_i)-\kappa Tu,\qquad
 Qb'[\delta X]=Du+Q[gTz]+\hat\lambda Jz .                            \tag{2.2}
$$
The means $\Pi\eta,\Pi v$ do not enter, because $TΠ=0$ and $\mu,b,\hat\lambda$ are time independent.

### 2.3 Div–curl form (as `spin-inverse.md` (18),(19))

Suppose that (2.2) equals $(f,p)$ with $\Pi f=\Pi p=0$. Use $\operatorname{curl}(Jz)=\operatorname{div}z$ and
$Q[gTz]=TQ[gz]-Q[(Tg)z]$, then apply $T^{-1}$ to the curl of the second row. Since $b,\mu,\hat\lambda$ are time
independent, $T^{-1}(\hat\lambda\kappa b\cdot Tz)=\kappa\hat\lambda b\cdot z$. This gives
$$
\begin{aligned}
 \operatorname{div}z&=f+\kappa Tu+\kappa b\cdot Tz-\nabla\mu\cdot z=:f_*,\\
 \nabla u&=p-Q[gTz]-\hat\lambda Jz+\kappa bTu=:q_*,\\
 \operatorname{curl}(z+\mathcal Kz)&=T^{-1}\operatorname{curl}p-\hat\lambda T^{-1}f
   -\kappa\hat\lambda(u+b\cdot z)+\hat\lambda\nabla\mu\cdot T^{-1}z-\nabla\hat\lambda\wedge JT^{-1}z
   +\kappa(\hat\lambda u+b\wedge q_*)=:p_*,
\end{aligned}                                                            \tag{2.3}
$$
with
$$
 \mathcal Kz:=Q[(g-I)z]-T^{-1}Q[(Tg)z].
$$
Here $a\wedge c=a_1c_2-a_2c_1$. **Count.**
- In $f_*,q_*,p_*$ the unknowns $(z,u)$ appear without label derivatives.
- $T$ falls at most once on $z$ or $u$, with coefficients drawn from $\{\kappa,\ \kappa b,\ g,\ \kappa b\otimes g,\ \kappa^2b\otimes b\}$.
- The data enter only as $f$, $p$ and $T^{-1}\operatorname{curl}p$.

### 2.4 Mean rows

The gauge is linear in $X$, with $t$-dependent analytic frame coefficients. For $|\alpha|\ge1$, differentiation gives
$$
\Pi[R(-t)\partial^\alpha U]=\partial^\alpha G,\qquad \Pi\partial^\alpha Z=\partial^\alpha H .
$$
Insert (6) into these rows. This gives
$\mathfrak M\,(\Pi\eta,\Pi v)+\Pi[\mathfrak c\,(Q\eta,Qv)]=(\partial^\alpha G,\partial^\alpha H)$. The matrix
$\mathfrak M$ is the averaged coefficient block. At the seed it maps $(\Pi\eta,\Pi v)$ to
$(\Pi\eta,\Pi v-Jy\cdot\Pi\eta)$ up to $O(\nu)$ (`spin-inverse.md` §1, REVIEW "Bulk and boundary estimate"), so it has
determinant $1+O(\nu)$. The block $\mathfrak c$ is bounded. Therefore
$$
 (\Pi\eta,\Pi v)=\mathfrak M^{-1}\big[(\partial^\alpha G,\partial^\alpha H)-\Pi[\mathfrak c(Q\eta,Qv)]\big],
 \tag{2.4}
$$
pointwise in $y$. The relation is algebraic in the labels. This is the brief's "gauge block" made quantitative.

## 3. Time spaces

For $w>0$ let $\mathfrak B_w$ be the Hilbert space of $2\pi$-periodic $f=\sum\hat f_ne^{int}$ with norm
$$
\|f\|_w^2=\sum_n(1+n^2)e^{2w|n|}|\hat f_n|^2 .
$$
Its elements are holomorphic on $S_w$.
- **(B1) Algebra.** $\|fg\|_w\le c_*\|f\|_w\|g\|_w$ with $c_*=2(\pi\coth\pi)^{1/2}<3.6$, and
  $\sup_{S_w}|f|\le 1.8\|f\|_w$. *Proof.* Use $(1+(k+l)^2)^{1/2}\le(1+k^2)^{1/2}+(1+l^2)^{1/2}$, the inequality
  $e^{w|k+l|}\le e^{w|k|}e^{w|l|}$, Young's inequality $\ell^2*\ell^1\to\ell^2$ and
  $\sum e^{w|l|}|\hat g_l|\le(\sum(1+l^2)^{-1})^{1/2}\|g\|_w$.
- **(B2) Time operators.** $\|Tf\|_{w'}\le\|f\|_w/(e(w-w'))$ for $w'<w$. The operators $\Pi$, $Q$ and $T^{-1}Q$ have
  norm at most one on every $\mathfrak B_w$. They commute with $\partial_y$ and with multiplication by functions of
  $y$.
- **(B3) Embedding of bounded holomorphic functions.** A function holomorphic and bounded on $S_{w_1}$ satisfies
  $\|f\|_w\le C(w_1-w)^{-3/2}\sup_{S_{w_1}}|f|$ for $w<w_1$.
- **(B4) Div–curl identity.** For $\mathfrak B_w$-valued vector fields $F\in H^1_c(\mathbb R^2)$,
  $\|\nabla F\|_{L^2}^2=\|\operatorname{div}F\|^2+\|\operatorname{curl}F\|^2$. This is Plancherel in $y$ together
  with $|\xi_1a+\xi_2b|^2+|\xi_1b-\xi_2a|^2=|\xi|^2(|a|^2+|b|^2)$ in any complex Hilbert space.

Write $\|F\|_{\Omega,w}$ for the norm of $L^2(\Omega;\mathfrak B_w)$.

## 4. The linear interior estimate

**Lemma 4.1.** Let $D'\Subset D''$ be disks and $w\le w_0$. Assume
$$
 k_0:=\sup_{y\in D''}\|\mathcal K(y)\|_{\mathfrak B_w\to\mathfrak B_w}\le\tfrac12,\qquad
 k_1:=\sup_{y\in D''}\|\nabla_y\mathcal K(y)\|<\infty .                \tag{4.1}
$$
Let $(z,u)$ be smooth and $Q$-valued on $D''$, and satisfy (2.2)$=(f,p)$. Let $\chi\in C_c^\infty(D'')$ with
$0\le\chi\le1$ and $\chi=1$ on $D'$. Then, with all norms in $L^2(\,\cdot\,;\mathfrak B_w)$,
$$
 \|\nabla z\|_{D'}\le\frac{\|\chi f_*\|+\|\chi p_*\|+(2+k_0)\|\nabla\chi\|_\infty\|z\|_{D''}+k_1\|z\|_{D''}}
 {1-\sqrt2\,k_0},\qquad \|\nabla u\|_{D'}=\|q_*\|_{D'} .
$$

*Proof.* Put $F=\chi z$, which has compact support. Then $\operatorname{div}F=\chi f_*+\nabla\chi\cdot z$.

The operator $\mathcal K$ acts pointwise in $y$, so $\chi\mathcal Kz=\mathcal KF$. From the third row of (2.3),
$$
\operatorname{curl}F=\chi p_*-\operatorname{curl}(\mathcal KF)+\nabla\chi\wedge(z+\mathcal Kz).
$$
In $\operatorname{curl}(\mathcal KF)$ the principal part is $(\mathcal K\partial_1F)_2-(\mathcal K\partial_2F)_1$,
whose norm is at most $k_0(\|\partial_1F\|+\|\partial_2F\|)\le\sqrt2k_0\|\nabla F\|$. The rest is bounded by
$k_1\|F\|$.

By (B4), $\|\nabla F\|\le\|\operatorname{div}F\|+\|\operatorname{curl}F\|$. Absorb the term $\sqrt2k_0\|\nabla F\|$.
The second identity is the second row of (2.3). ∎

**Smallness condition for X144.** By (B1), $k_0\le c_*\sup_y(\|g-I\|_w+\|Tg\|_w)$. By (B3) and X144's $C^{180}$
closeness, this is $O(\nu)$ on any strip $w<W$. The single condition fixing $\nu_1$ is
$$
 c_*\sup_y(\|g-I\|_{w}+\|Tg\|_{w})\le 1/2 ,                                \tag{4.2}
$$
and it holds for $m\ge m_0$. The relabeling changes $g$ to $(DG^{-1})^tg(DG^{-1})$, which is still $I+O(\nu)$.

**X148 version.** In X148 the operator is $\mathcal K=\Lambda\otimes y\,T^{-2}+T^{-1}Q(g-I)T+T^{-1}Q\mathcal B_{2,z}$
(`pressure-inverse.md` (13), ACCEPTED verdict 4), and its norm on $L^2_t$ is at most $9/20+C\rho$. Its non-small part
$\Lambda\otimes yT^{-2}$ is a time-independent matrix times a Fourier multiplier, so it commutes with the weights of
$\mathfrak B_w$. The remaining parts have norm $O(\rho)$ by (B1). Hence $\sqrt2k_0\le 0.64+C\rho<1$, and the same
proof applies. It is exactly X148's interior absorption, now in $\mathfrak B_w$.

## 5. The differentiated equations

**Hypotheses (H).** Let $\Omega\subset\mathbb R^2$ be open. Assume:
1. $X$ is smooth on $\Omega\times\mathbb R/2\pi\mathbb Z$ and holomorphic in $t$ on $S_{w_0}$, with
   $\sup|\partial_y^\gamma T^jX|<\infty$ there for all $\gamma,j$.
2. $X$ solves $Q\mu=Qb=0$.
3. The gauge is $\Pi[R(-t)U]=G$, $\Pi Z=H$, with $G,H$ real analytic on a neighbourhood of $\overline\Omega$.
4. (4.1) holds with $k_0\le1/2$.

For a multi-index $\alpha$ with $|\alpha|=k\ge2$ put $\Xi^\alpha=\partial^\alpha X$, $(\eta^\alpha,v^\alpha)=M(\Psi)\Xi^\alpha$,
$z^\alpha=Q\eta^\alpha$ and $u^\alpha=Qv^\alpha$.

**Lemma 5.1.** (i) The pair $(z^\alpha,u^\alpha)$ solves (2.2) with $f^\alpha=-Q\mathfrak m_\alpha$ and
$p^\alpha=-Q\mathfrak r_\alpha$, where
$$
\mathfrak m_\alpha=\partial^\alpha[\mu(\Psi)]-\mu'(\Psi)\partial^\alpha\Psi,\qquad
\mathfrak r_\alpha=\partial^\alpha[b(\Psi)]-b'(\Psi)\partial^\alpha\Psi .
$$

**Conventions.** Count orders on $\Psi=(X_t,X_1,X_2)$. The *$\Psi$-order* of $\partial^\delta\Psi$ is $|\delta|$.
Write $\alpha$ as a list of $k$ single differentiations $\partial_{i_1}\cdots\partial_{i_k}$. A *product term* is
$c(\Psi)[\partial^{\delta_1}\Psi,\dots,\partial^{\delta_q}\Psi]$, where:
- the $\delta_i$ are the blocks of a set partition of $\{1,\dots,k\}$ (blocks of size $0$ allowed, see (iii));
- $c$ is a $q$-th derivative of a fixed analytic function of $\Psi$;
- the coefficient is one.

A product term is *raised* if exactly one factor carries an additional $T$, i.e. is $T\partial^{\delta_i}\Psi$.

(ii) **Factors of the remainders.** $\mathfrak m_\alpha$ and $\mathfrak r_\alpha$ are sums, over the set partitions of
$\{1,\dots,k\}$ with $q\ge2$ blocks, of unraised product terms. Each block has size $1\le|\delta_i|\le k-1$.

(iii) **The curl remainder: lower-side rule.** With the identity
$$
T^{-1}Q[c\,Tw]=Q[cw]-T^{-1}Q[(Tc)w]                                    \tag{5.1}
$$
applied to the terms specified in the proof, $T^{-1}Q\operatorname{curl}\mathfrak r_\alpha$ is a sum of terms
$\mathcal O[\,\cdot\,]$ with $\mathcal O\in\{Q,T^{-1}Q\}$ applied to product terms. These satisfy:
1. $\sum_i|\delta_i|=k$, every $|\delta_i|\le k-1$, and $q\ge2$;
2. at most one factor carries an additional $T$;
3. that raised factor has $|\delta_i|\le k/2$ (the **lower side**).

The number of terms per set partition of $\{1,\dots,k\}$ (with one marked block) is at most $4(q+1)$. In particular
no factor has label order above $k$, and no factor of $\Psi$-order above $k/2$ carries a second time derivative.

(iv) $\Pi(\eta^\alpha,v^\alpha)$ is given by (2.4).

*Proof.* (i) Neither $\mu$ nor $b$ depends explicitly on $y$, so the chain rule gives
$\partial^\alpha(\mu,b)=(\mu,b)'\,\partial^\alpha\Psi+(\mathfrak m_\alpha,\mathfrak r_\alpha)$ exactly. Apply $Q$,
which commutes with $\partial^\alpha$ and annihilates $\partial^\alpha(\mu,b)$. By §2.2 the term
$Q(\mu,b)'\partial^\alpha\Psi=Q(\mu,b)'[\Xi^\alpha]$ is (2.2) applied to $(z^\alpha,u^\alpha)$.

(ii) This is Faà di Bruno: the one-block term is the linear part, and $\partial^{\beta}X_t=T\partial^\beta X$.

(iii) This holds at every order.

*Step 1: curl b is linear in $\nabla X_t$.* Put $\Psi_l:=X_l=\partial_lX$, so that $\nabla X_t=(T\Psi_1,T\Psi_2)$.
By (2.1),
$$
\operatorname{curl}_yb=\Phi:=\sum_{l=1,2}a_l(\Psi)\cdot T\Psi_l,\qquad
a_1=A'(X_t)^{\!\top}X_2,\quad a_2=-A'(X_t)^{\!\top}X_1 .
$$
These are analytic functions of $\Psi$ near the seed, with no explicit $y$.

*Step 2: the remainder.* The curl has constant coefficients, so it commutes with $\partial^\alpha$ and with
linearization in $X$, and $\Psi$ is linear in $X$. Hence
$$
\operatorname{curl}\big(b'(\Psi)[\partial^\alpha\Psi]\big)=\tfrac{d}{ds}\Phi\big|_{X+s\partial^\alpha X,\ s=0}
=\sum_l a_l'(\Psi)[\partial^\alpha\Psi]\cdot T\Psi_l+a_l(\Psi)\cdot T\partial^\alpha\Psi_l ,
$$
so $\operatorname{curl}\mathfrak r_\alpha=\partial^\alpha\Phi$ minus these two terms. Expand $\partial^\alpha\Phi$:
- by Leibniz, over the subsets $S\subset\{1,\dots,k\}$ of differentiations that fall on $T\Psi_l$;
- by Faà di Bruno, over the set partitions $\pi$ of the complement, for $a_l(\Psi)$.

Each pair $(S,\pi)$ gives one product term $a_l^{(|\pi|)}(\Psi)[\partial^{\pi}\Psi]\cdot T\partial^S\Psi_l$. The
two subtracted terms are exactly $(S=\emptyset,|\pi|=1)$ and $(S=\{1,\dots,k\})$. Every remaining pair has $|S|\le k-1$
and blocks of $\pi$ of size at most $k-1$. Thus $\operatorname{curl}\mathfrak r_\alpha$ is the Faà di Bruno remainder
of $\Phi\circ\Theta$ with $\Theta=(X_t,\nabla X,\nabla X_t)$. The commutation of curl with linearization used here is
check (c) of `curl_check3.py`.

*Step 3: the lower-side rule.*
- **If $|S|\le k/2$,** leave the term as it is. Its raised factor $T\partial^S\Psi_l$ is on the lower side.
- **If $|S|>k/2$,** apply (5.1) with $w=\partial^S\Psi_l$ and $c=a_l^{(|\pi|)}(\Psi)[\partial^\pi\Psi]$. The piece
  $Q[cw]$ is unraised. In $T^{-1}Q[(Tc)w]$, Leibniz puts $T$ either on a block factor $\partial^B\Psi$ with
  $|B|\le k-|S|<k/2$, or on the coefficient. The latter gives $a_l^{(|\pi|+1)}(\Psi)[T\Psi,\partial^\pi\Psi]$, whose
  raised factor $T\Psi$ has $\Psi$-order $0$.

Each pair $(S,\pi)$ produces at most $|\pi|+2=q+1$ terms, and there are two values of $l$. This is within the count in
(iii).

The same Faà di Bruno expansion of $\mu(\Psi)$ and $b(\Psi)$, without the raised factor, gives (ii).

**Why the lower-side rule is needed.** Count a $T$ as one order, which by (B2) costs about as much as a label
derivative. Then $\partial^\alpha\Phi$ is balanced for a first-order expression in which one factor has one extra order.
Consider two-factor terms with blocks of sizes $k-m$ and $m$, $m\ge1$ fixed. There are $\binom km\sim k^m/m!$ of them.
- **Extra $T$ on the small factor.** The big factor has $\Psi$-order $k-m$. The factorial gap to the target order $k$
  is $(k-m+1)\cdots k\sim k^m$, which matches the weight. The $T$ costs only $O(m)$, which the lag of §6 absorbs.
- **Extra $T$ on the big factor.** The effective order is $k-m+1$, and the gap is only $\sim k^{m-1}$. The ratio grows
  like $k$, and the induction of §6 would not close.

The linear rows (2.3) put $T$ on the order-$k$ unknown, but with coefficients independent of $k$, so they are harmless.

**Machine checks.** The identity "curl commutes with linearization" is check (c) in `curl_check3.txt`. The order
statements are checked exactly for a generic $X$ in `curl_check.txt` ($|\alpha|\le2$) and `curl_check3.txt`
($|\alpha|=3$, all four multi-indices).
- For $|\alpha|=1$ the remainder vanishes (chain rule).
- For $|\alpha|=2$ the orders in $\mathfrak r_\alpha$ are at most $(2,0)$, and in $\operatorname{curl}\mathfrak r_\alpha$
  at most $(2,1)$, never $(3,\cdot)$.
- For $|\alpha|=3$ the orders present at label order three are $(3,0)$ in $\mathfrak r_\alpha$, and $(3,0),(3,1)$ in
  $\operatorname{curl}\mathfrak r_\alpha$. No order-4 derivative occurs. Both are of degree one in the order-3
  derivatives.

The order-3 check substitutes random rational values for the lower jet, at two independent points, and expands
exactly.

(iv) This is §2.4. ∎

## 6. The nested-domain induction

**Proposition 6.1.** Under (H), $X$ is real analytic on $\Omega\times\mathbb R/2\pi\mathbb Z$, jointly in $(y,t)$.

*Proof.*

**Setup.** Fix $y_0\in\Omega$ and $0<R\le1$ with $\overline{D(y_0,R)}\subset\Omega$, and shrink $w_0$ slightly. For
$R/2\le\rho<R$ put:
- $d=R-\rho\in(0,R/2]$;
- $w(\rho)=w_0\rho/R$;
- $D(\rho)=D(y_0,\rho)$ and $\|F\|_\rho=\|F\|_{D(\rho),w(\rho)}$.

Disk and strip shrink together, and $\|\cdot\|_\rho$ increases with $\rho$. Orders are counted on $\Psi$ (§5). Put
$$
a_j(\rho)=\max_{|\delta|=j}\|\partial^\delta\Psi\|_\rho\qquad(j\ge0),
$$
taken over all three components of $\Psi$. By (H)1 and (B3) it is finite. Fix the **lag** $s:=5$ and the base order
$k_*:=4s$.

**Constants.**
- $C_0\ge1$ bounds $\sup_{D(R)}\|\partial^\gamma T^iX\|_{w_0}$ for $|\gamma|\le k_*+3$ and $i\le3$. This covers every
  factor of $\Psi$-order at most $k_*$, with or without one extra $T$, in $L^\infty_y$ and in $L^2_y$.
- $C_c,R_c$ come from Cauchy estimates: $\|c(\Psi)\|_{w}\le C_cq!R_c^{-q}$ for every $q$-th derivative $c$ of
  $\mu,b,a_l$ (and their X148 analogues), pointwise in $y$. These come from the holomorphic functional calculus in the
  commutative Banach algebra $\mathfrak B_w$ of (B1). Its Gelfand space is the closed strip, and $\Psi$ takes values
  near the seed jet there.
- $C_S$ is the constant of the scaled 2D Sobolev inequality
  $\|f\|_{L^\infty(D)}\le C_S\sum_{i\le2}r^{i-1}\|\nabla^if\|_{L^2(D^r)}$, where $D^r$ is the $r$-neighbourhood of
  $D$. This holds for Hilbert-valued $f$.
- $C_T:=4(s+1)R/w_0$.
- $L\ge1$ is the induction constant, fixed at the end.

All constants other than $L$ are independent of $k$ and of $L$.

**Claim.** For all $j\ge0$ and $\rho\in[R/2,R)$,
$$
a_j(\rho)\le\mathcal T_j(d):=C_0\,L^{(j-s)^+}\,\big((j-s)^+\big)!\;d^{-(j-s)^+}.
$$
For $j\le k_*$ this holds by the choice of $C_0$, since $L\ge1$ and $d\le1$. Two identities are used repeatedly. For
$j\ge s$,
$$
\frac{j+1}{d}\,\mathcal T_j(d)=\frac{j+1}{L(j+1-s)}\,\mathcal T_{j+1}(d)\le\frac{s+1}{L}\,\mathcal T_{j+1}(d),
\qquad
\mathcal T_j\big(d(1-\tfrac{x}{j+1})\big)\le e^{2x}\,\mathcal T_j(d)\quad(0\le x\le\tfrac34). \tag{6.1}
$$

Assume the claim for all orders at most $k-1$, for some $k>k_*$. Fix $\rho$ and put $\rho'=\rho+d/(4k)$.

**Factor bounds.** Let $|\delta|=j\le k-1$. Norms are taken on $D(\rho')$ in $\mathfrak B_{w(\rho)}$.
- **(F1) $L^2$.** $\|\partial^\delta\Psi\|\le a_j(\rho')\le2\,\mathcal T_j(d)$.
- **(F2) $L^2$ with one extra $T$.** For $j\le k_*$ this is at most $C_0$. For $j>k_*$, apply (B2) between $w(\rho)$
  and $w(\rho'+d/(2(j+1)))$. The distance from $R$ shrinks by at most $3d/(4(j+1))$, so (6.1) with $x=3/4$ gives
  $\|T\partial^\delta\Psi\|\le\frac{2R(j+1)}{e\,w_0d}\,e^{3/2}\mathcal T_j(d)\le\frac{C_T}{L}\mathcal T_{j+1}(d)$.
- **(F3) $L^\infty_y$.** For $j\le k_*$ this is at most $C_0$, with or without one extra $T$. For $k_*<j\le k-3$, use
  Sobolev with $r=d/(4(j+1))$, together with the claim at orders $j,j+1,j+2\le k-1$. Each of the three Sobolev terms
  carries a factor at most $4e$ from (6.1), applied to $\mathcal T_{j+i}$ with $i\le2$. The terms are then at most
  $\tfrac{4(s+1)}{L}\mathcal T_{j+1}$, $\mathcal T_{j+1}$ and $\tfrac L4\mathcal T_{j+1}$. Hence the bound is
  $C_S'L\,\mathcal T_{j+1}(d)$ with $C_S':=2eC_S$, for $L\ge4(s+1)$. With one extra $T$, combining with (F2) gives at
  most $C_S'C_T\,\mathcal T_{j+2}(d)$.

**Lemma 6.2 (product terms).** Let $k>k_*$, assume the claim up to order $k-1$, and let $L\ge L_1$. Consider all
product terms of Lemma 5.1(ii),(iii), with their operators $\mathcal O$. The sum of their norms in
$L^2(D(\rho');\mathfrak B_{w(\rho)})$ is at most $(C_N/L)\,\mathcal T_k(d)$. Here $C_N$ and $L_1$ do not depend on $k$.

*Proof.* Put $\tau:=L/d\ge L$. Then $\mathcal T_j(d)=C_0\tau^{(j-s)^+}((j-s)^+)!$ and $L\le\tau$.

1. **Terms.**
   - By Lemma 5.1, a set partition of $\{1,\dots,k\}$ into $q$ blocks carries at most $4(q+2)$ terms. Besides the $q$
     block factors, a term may contain one factor $T\Psi$ of $\Psi$-order $0$, bounded by $C_0$.
   - In every term $q\ge2$. This is clear for (ii). In (iii), the terms with $S=\emptyset$ have $|\pi|\ge2$, and the
     others have the block $S$ besides $\pi\ne\emptyset$.
   - The coefficient tensor has norm at most $C_c(q+1)!R_c^{-q-1}\le C_c'\,q!\,(2/R_c)^q$.
   - For bounds $F$ that are symmetric in the blocks,
     $\sum_\pi F=\frac1{q!}\sum_{(j_1,\dots,j_q)}\frac{k!}{\prod j_i!}F$, summing over ordered sizes with
     $\sum j_i=k$. The $q!$ cancels against the coefficient bound.
2. **Placement.** The largest block factor goes in $L^2$ and all other factors in $L^\infty_y$. Their orders are at most
   $k/2\le k-3$, and a raised one is at most $k/2$ by (iii). Fixing the largest in the first position costs a factor
   $q$. Products cost $c_*$ (B1), and $\mathcal O$ has norm at most one (B2).
3. **All blocks low, $j_1\le k_*$.** Every factor is at most $C_0$. Then
   $$
   \sum_qS(k,q)\,4(q+2)\,C_c'q!\,(2c_*C_0/R_c)^q\le C_A^{k+1}k!,
   $$
   with $C_A$ depending only on $c_*C_0/R_c$ (a Fubini-number bound). Also $k-s\ge3k/4$, so the ratio to
   $\mathcal T_k$ is at most $C_A^{k+1}k^s\tau^{-3k/4}\le L^{-1}$ for $L\ge L_0$, uniformly in $k>4s$.
4. **Normalized weights, $j_1>k_*$.** Divide by $\mathcal T_k$, splitting $\tau^{k-s}=\tau^{j_1-s}\prod_{i\ge2}\tau^{j_i}$.
   By (F1)–(F3) and $L\le\tau$, the ratio of one ordered term to $\mathcal T_k$ is at most
   $$
   C_c'(2c_*/R_c)^q\;\Lambda\;\prod_{i\ge2}w(j_i)\;(1+C_0).
   $$
   - The unraised $L^2$ weight is $\Lambda:=2\,\frac{k!}{(k-s)!}\,\frac{(j_1-s)!}{j_1!}$.
   - For $1\le j\le k_*$, $w(j):=C_0\tau^{-j}/j!$, raised or not.
   - For $j>k_*$, $w(j):=C_S'C_0(1+C_T)\,\tau^{2-s}\,(j+2-s)!/j!$.

   For example, an unraised high factor is at most $C_S'L\mathcal T_{j+1}\le C_S'C_0\tau^{j+2-s}(j+1-s)!$, and a
   raised one at most $C_S'C_TC_0\tau^{j+2-s}(j+2-s)!$.
5. **Estimates.**
   - $j_1$ is the largest of $q$ blocks, so $j_1\ge k/q$. Also $j_1-s+1\ge j_1/2$. Hence $\Lambda\le2(2k/j_1)^s\le2(2q)^s$.
   - Since $(j+2-s)!/j!\le(j+3-s)^{-(s-2)}=(j-2)^{-3}$, and $\tau^{J-1}\ge J^2$ for $\tau\ge4$,
     $$
     \sum_{j\ge J}w(j)\le C_w\,\tau^{-1}J^{-2}\qquad(J\ge1),
     $$
     with $C_w$ independent of $k$ and $L$.
6. **Unraised $L^2$ factor.** Sum freely over $j_2,\dots,j_q\ge1$; this overcounts, since $j_1$ is then determined. The
   $q-1\ge1$ other block factors give at most $(C_w/L)^{q-1}$. Hence these terms contribute at most
   $$
   \sum_{q\ge2}C_c'(2c_*/R_c)^q\,4(q+2)\,q\,2(2q)^s(1+C_0)\,(C_w/L)^{q-1}\;\le\;\frac{C_N'}{L}
   $$
   for $L\ge8c_*C_w/R_c$.
7. **Raised $L^2$ factor.** Here $j_1\le k/2$. By (F2), $\Lambda$ gains the factor
   $\tfrac{C_T}2(j_1+1-s)\tau/L\le C_Tk\tau/L$. The other blocks have total order at least $k/2$, so one of them has
   order at least $k/(2q)$.
   - Summing that block with $J=k/(2q)$ gives $C_w\tau^{-1}(2q/k)^2$.
   - The remaining blocks give $(C_w/\tau)^{q-2}$.

   The product with the extra factor is at most $4C_TC_wq^2k^{-1}L^{-1}(C_w/L)^{q-2}$, and the sum over $q$ is at
   most $C_N''/L$.

Collecting items 3, 6 and 7 gives $C_N:=1+C_N'+C_N''$. ∎

**Where the lower-side rule enters.** It enters in items 2 and 7: the raised factor is never the big $L^2$ factor
unless $j_1\le k/2$, and then the others carry order at least $k/2$. Suppose the rule failed. A two-factor term with
blocks $k-m$ (raised, in $L^2$) and $m$ fixed would carry the extra factor $C_T(k-m)\tau/L$, which item 7 cannot
offset. With $m$ fixed its ratio to $\mathcal T_k$ grows like $k/L^m$, and the lemma fails.

**Induction step.** Let $|\alpha|=k$ and take $\chi=1$ on $D(\rho)$, supported in $D(\rho')$, with
$|\nabla\chi|\le8k/d$. The $\Psi$-order-$k$ derivatives are of two kinds:
- $\partial^\alpha X_t=T\partial^\alpha X$. Here $\partial^\alpha X$ has $\Psi$-order $k-1$, so (F2) bounds it by
  $(C_T/L)\mathcal T_k(d)$.
- $\partial^\alpha\partial_lX$. Apply Lemma 4.1 with $D'=D(\rho)$, $D''=D(\rho')$ at strip $w(\rho)$, to
  $(z^\alpha,u^\alpha)$. Then $1/(1-\sqrt2k_0)\le4$, and the right side consists of five kinds of terms:
  1. **Cutoff and zero-order terms.** $\|z^\alpha\|_{D(\rho')}\le C_M\,2\mathcal T_{k-1}(d)$. So
     $(8k/d)\|z^\alpha\|\le16C_M\frac{k}{L(k-s)}\mathcal T_k\le(32C_M/L)\mathcal T_k$.
  2. **Linear $T$-terms.** $T$ falls at most once on $z^\alpha$ or $u^\alpha$, with coefficients from §2.3 that do not
     depend on $k$. By (F2) at order $k-1$ these are at most $C(C_T/L)\mathcal T_k$.
  3. **Data.** $f^\alpha$, $p^\alpha$, $T^{-1}Q\operatorname{curl}p^\alpha$, and the occurrences of $p^\alpha$ inside
     $q_*$ and $p_*$: at most $C(C_N/L)\mathcal T_k$ by Lemma 6.2.
  4. **Mean sector.** $\nabla\Pi(\eta^\alpha,v^\alpha)$ comes from differentiating (2.4). It is bounded by the
     previous items and the gauge term $\|\partial^\alpha\nabla(G,H)\|\le C_GH_G^{k+1}(k+1)!$. This is at most
     $L^{-1}\mathcal T_k(d)$ once $L\ge L_G(C_G,H_G,C_0,s)$, because $(k+1)!/(k-s)!\le(k+1)^{s+1}$. In Theorem 1,
     $G=y$ and $H=0$, so this term vanishes for $k\ge1$.
  5. **Conversion.** $\partial^\alpha\nabla X=M^{-1}\nabla(\eta^\alpha,v^\alpha)+(\nabla M^{-1})(\eta^\alpha,v^\alpha)$.
     Its coefficients are fixed low-order norms.

**Closing.** Collecting terms, $a_k(\rho)\le C_\sharp L^{-1}\mathcal T_k(d)$. The constant $C_\sharp$ depends on $C_M$,
$C_T$, $C_N$, the coefficient norms and $k_0$, but not on $k$ or $L$. Choose
$L\ge\max(L_1,L_G,4(s+1),C_\sharp)$. This proves the claim at order $k$.

**Conclusion.** Take the claim at $\rho=R/2$, so $d=R/2$, and apply Sobolev as in (F3) and the sup bound of (B1).
This gives $\sup_{D(y_0,R/4)\times S_{w_0/4}}|\partial^\alpha X|\le C H_1^{|\alpha|}|\alpha|!$ with $H_1=8L/R$. So
the Taylor series in $y$ converges on a complex polydisc of radius $1/(2H_1)$ uniformly in $t\in S_{w_0/4}$. Its
coefficients are holomorphic in $t$, so $X$ extends holomorphically to a complex neighbourhood of
$D(y_0,R/4)\times\mathbb R$, and is real analytic there. ∎

**What is non-classical, and where it is handled.**
1. **The values lie in a scale.** The values lie in $\mathfrak B_{w}$, and the strip shrinks with the disk. A time
   derivative costs $(e\,\Delta w)^{-1}$ by (B2), exactly as a label derivative costs $\Delta\rho^{-1}$ through the
   cutoff.
2. **Ellipticity is only in the labels.** Ellipticity holds only after the curl row is divided by $T$. Two things make
   this division harmless at every order:
   - the cancellation (2.1), so that no label order $k+1$ appears;
   - the lower-side rule of Lemma 5.1(iii), so that the second time derivative created by the curl never sits on a
     factor of more than half the order.

   The rule rests on $\operatorname{curl}b$ being *linear* in $\nabla X_t$. Without the rule a $T$ on a high factor
   with binomial weight breaks factorial growth (Lemma 6.2, last paragraph).
3. **The mean sector.** The mean sector, which carries the characteristic set $n=0$, is algebraic (2.4).
4. **The lag.** The normalization $\mathcal T_j$ lags the order by $s=5$. This absorbs the Sobolev loss of the
   $L^\infty_y$ factors and the cost $O(m)$ of a $T$ on the lower side.

## 7. Proofs of the theorems

### 7.1 Theorem 1

Apply Lemma 1.2 on the enlarged disk $D_{\rho_1}$, made of the unit disk and the collar, giving $\tilde X$ on
$\tilde\Omega=G(D_{\rho_1})$. Hypotheses (H) hold with $G=y$ and $H=0$. Condition (4.2) holds for $m\ge m_0$.

By Proposition 6.1, $\tilde X$ is analytic on $\tilde\Omega\times S^1$. This set contains
$\overline{D}_{1+\delta}\times S^1$ for small $\nu$, since $G=\mathrm{id}+O(\nu)$ and $\rho_1>1$. Its Jacobian is
positive: `transverse.md` §4 gives a regular chart at $y=0$ and a positive Jacobian. By Lemma 1.1, $B$ is analytic on
$X(D_{\rho_1}\times S^1)$, an open set containing $\mathcal T$ and the axis. ∎

### 7.2 Theorem 2

The phase construction has the same bulk equations and a gauge of the same form. It has the same strip analyticity
and closeness (`phase-inverse.md`, ACCEPTED verdict 7). Hence the same proof applies. ∎

### 7.3 Theorem 3

Here the bulk equations are $Q\mu=0$ and $Q\tilde b=0$, with $\tilde b=b+c(S)P\,d_yS$, $S=\Pi F$, $P=T^{-1}QF$, and
$F=F(X_t)$. The gauge is analytic (§1). Strip holomorphy and $O(u)$ closeness come from `pressure-inverse.md`
(verdict 4) and the collar from `pressure-collar.md` §3 (verdict 2).

1. **Curl structure.** By check (3) in `curl_check.txt`,
   $\operatorname{curl}\tilde b=\operatorname{curl}b+c(S)\nabla P\wedge\nabla S$. Here
   $\nabla P=Q[F_{X_t}\cdot\nabla X]-T^{-1}Q[(TF_{X_t})\cdot\nabla X]$ and
   $\nabla S=-\Pi[(TF_{X_t})\cdot\nabla X]$, after integrating by parts in $t$. So $\operatorname{curl}\tilde b$
   contains no second label derivative. Every $T$ sits inside $\Pi$, $Q$ or $T^{-1}Q$ and can be moved onto
   lower-order factors. Lemma 5.1 holds with the time operators inserted, since they commute with $\partial_y$.
   The all-order argument of Lemma 5.1(iii) applies to $\operatorname{curl}\tilde b$. The added term
   $c(S)\nabla P\wedge\nabla S$ is again linear in $\nabla X_t$ inside each time bracket:
   $\nabla P=T^{-1}Q[F'(X_t)\,T\nabla X]$ and $\nabla S=\Pi[F'(X_t)\,T\nabla X]$. The linear time operators $\Pi$,
   $Q$ and $T^{-1}Q$ commute with $\partial_y$ and have norm at most one, so Leibniz and Faà di Bruno apply inside the
   brackets. The lower-side rule is applied bracket by bracket. When the factor carrying $T$ has order above half
   that of its bracket, the $T$ is moved by $\Pi[aTw]=-\Pi[(Ta)w]$ or by (5.1).
2. **Linear rows: the count of $T$.** This is derived here from the structure of the rows. The coefficient sizes are
   taken from `pressure-inverse.md` §4.
   - **Rows of (7).** The variation identity `transverse.md` (7) holds for every embedding: it is a local computation.
     In each of its rows $T$ falls at most once on $(\eta,v)$, with coefficients $\kappa b$, $g$ and $\kappa$. All
     other terms are of order zero.
   - **Time-dependent $b$.** In X148, $b=\tilde b-cP\nabla S$ depends on time, so $D_i$ no longer commutes with $\Pi$.
     But $Q[\partial_iv]=\partial_iu$ and $Q[\kappa b_iTv]=\kappa Q[b_iTu]$. So the means
     $(\Pi\eta,\Pi v)$ enter the $Q$-rows only without label derivatives, through the coefficients
     $Q[D_jb_i-D_ib_j]$ and $Q[\kappa Tb]$. These are $O(u)$. First, $Q\operatorname{curl}b=-c\,Q[\nabla P]\wedge\nabla S$, and the
     $P,\nabla P$ terms are $O(u)$ ("the terms with $P,\nabla P$ on $\delta S$ cost $O(u)$"). Second, $Tb_i=0$ at the
     seed ("$Tb_i=0$ there").
   - **Pressure variations.** $\delta S=-\Pi[(TF')\delta X]$ and $\delta P=Q[F'\delta X]-T^{-1}Q[(TF')\delta X]$, as
     after `pressure-inverse.md` (10). These have no $T$ on the unknown.
   - **The exact gradient.** The term $c(S)P\nabla\delta S$ is absorbed by $\tilde u=u+cP\,\delta S$, which is $Q$-valued
     (`pressure-inverse.md` (10)). What remains, $-\nabla(cP)\delta S$, has no label derivative. The mean solve of
     `pressure-inverse.md` §4 gives $(\Pi\eta^\alpha,\Pi v^\alpha,\delta S^\alpha)$ algebraically from
     $(z^\alpha,\tilde u^\alpha)$ and the gauge data, replacing (2.4).
   - **Curl row.** It is $T^{-1}Q\operatorname{curl}$ of the second row. A $T$ on an unknown there is either cancelled
     by $T^{-1}Q[cTw]=Q[cw]-T^{-1}Q[(Tc)w]$, or ends on $\nabla\tilde u$, which is replaced by the second row (one
     $T$). So $T$ falls at most once on order-$k$ unknowns, with coefficients independent of $k$.
   - **Label derivatives of means.** These enter only the curl row, through $\operatorname{curl}(Q[c]\,\Pi\eta)$ and
     $c\nabla P\wedge\nabla\delta S$, with $O(u)$ coefficients. Through the mean solve they become
     $O(u)\,\Pi[\mathfrak c\nabla(z,\tilde u)]$. In Lemma 4.1 this adds $Cu\|\nabla F\|$ to the absorbed term, and
     $\sqrt2k_0+Cu<1$ for small $u$. This is the mean coupling of the brief's item 3: first order, with an $O(u)$
     coefficient.
3. **Interior absorption.** This holds by §4 (X148 version) with the $Cu$ addition just described.
4. **Pressure.** $p=p(S)$ is analytic by Lemma 1.1.

**Caveat.** I did not recompute X148's rows (8),(9) term by term. The count of $T$ and the label-derivative structure
above follow from (7) and the pressure-variation formulas. The $O(u)$ sizes of the mean-gradient coefficients rest on
the two statements quoted from `pressure-inverse.md` §4. ∎

## 8. Brief item 2: analyticity at the leaf, confirmed by reading

**X144.**
- **Radial evolution.** `collar.md` §2 with `transverse.md` §4 solves $X_r=\mathcal G(r,V,X_s)$ by a convergent power
  series in $r-1$. Its coefficients lie in a Banach algebra of functions holomorphic on $(s,t)$ strips.
- **Explicit $r$-dependence.** The only explicit $r$-dependence is the $r$-derivative of (4). It is analytic for
  $r\ge3/4$, where $\zeta=1$ and $d$ is analytic on a strip.
- **Agreement.** Agreement with the disk solution holds on an inner collar. The disk solution lies in the required
  class: it is holomorphic under complex shifts of $(s,t)$ jointly (`spin-inverse.md` 3,
  `spin-iteration.md` 53).
- **Conclusion.** $X$ is jointly analytic in $(r,s,t)$ on $|r-1|<\delta$. With positive Jacobian, Lemma 1.1 makes $B$
  analytic on a two-sided physical neighbourhood of the selected leaf. **Confirmed.**

**X148.** The same holds by `pressure-collar.md` §3. Its targets $\partial_r[y+uy\mathcal Hq]$ are analytic, the
collar data lie in strip spaces with one time derivative, and agreement holds by the Lipschitz iteration. **Confirmed.**

**Independent cross-check of the off-axis interior.** The same radial Cauchy–Kovalevskaya argument applies at every
$r_0$ with an analytic gauge and an invertible mean matrix. For X144's own gauge these are $r_0\in(0,1/2)$ and
$r_0\in(3/4,1]$. Normalizing the $l,k$ columns by $r$, the $3\times3$ mean matrix is $[e_3,J\hat y,\hat y]+O(\nu)$.
This gives analyticity on those annuli without §6.

It **cannot** reach the axis. A function analytic on uniform log-polar strips and smooth at $0$ need not be analytic
at $0$: $\exp(-1/(y_1^2+y_2^2))$ is bounded and holomorphic on the corresponding cone domain
$\{|\arg\zeta+\arg\zeta^*|<\pi/2\}$. So the core requires the label ellipticity of §§4–6. This is why the proof goes
through Proposition 6.1, not through the collar argument alone.

## 9. Structure, limits and failure points

**Structure.** The closed-line constraint removes the free function in force-free equilibria. For force-free fields
with nested surfaces and shear, $\lambda=\lambda(\psi)$ is an arbitrary smooth function. Axisymmetric Grad–Shafranov
solutions with smooth non-analytic $FF'$ are non-analytic.

In the closed-line class, with all lines of $V=B/|B|^2$ of period $2\pi$ (here $\iota\equiv m$), the moduli are only:
- boundary data;
- three functions on the orbit disk, which are pure gauge: relabeling and time origin.

Equation (2.1) is the mechanism: the curvature of the action connection is first order in the labels. So
$\lambda=me^{-\mu}\operatorname{curl}_yb$ is determined by an elliptic system and inherits analyticity. **Heuristic
corollary (not proved here):**
- every smooth closed-line force-free field near the rapidly rotating seed is analytic in the interior;
- this needs strip analyticity in time, which [6102a54e] supplies for interior trajectories, though the uniformity in
  the labels must be checked.

**Exact scope of the proof.**
- It is a-posteriori. It uses neither QS nor the boundary rows. It needs only:
  - smoothness;
  - uniform strip holomorphy in $t$ with bounded label derivatives;
  - the bulk equations;
  - an analytic gauge;
  - smallness (4.2) or, for X148, $\sqrt2\|\mathcal K\|<1$.
- It gives no lower bound on the radius of analyticity in terms of $m$.

**Inputs taken from the constructions.**
- (H)1 for X144: "convergence with all derivatives on the fixed strip of width $W$" (`spin-iteration.md` 53).
- (H)1 for X148: "convergence at all orders on the fixed remaining strip of width $W$" (`pressure-inverse.md` 259).
- The gauge functions, the collar solutions, and the bounds $g=I+O(\nu)$ and $\|\mathcal K\|\le9/20+C\rho$ are taken
  as accepted.

**Possible failure points, for a referee.**
1. **Product combinatorics (Lemma 6.2).** These are now written out in full, including the multi-factor sums. The
   proof uses only standard facts:
   - the Fubini-number bound $\sum_qS(k,q)q!x^q\le C(x)^{k+1}k!$;
   - the scaled 2D Sobolev inequality for Hilbert-valued functions;
   - Cauchy estimates through the holomorphic functional calculus in $\mathfrak B_w$.

   The constants are tracked symbolically, not numerically. This is the longest hand computation in the file and the
   most likely place for a slip.
2. **Lemma 5.1(iii) (lower-side rule).**
   - **Proof.** It is proved at every order by the jet argument (curl commutes with linearization) and the linearity
     of $\operatorname{curl}b$ in $\nabla X_t$.
   - **Checks.** The order statements are checked exactly for $|\alpha|\le3$.
   - **History.** An earlier draft moved $T$ only off order-$k$ factors. That does not suffice: a two-factor term with
     binomial weight $\binom k2$ and $T$ on the order-$(k-1)$ factor already breaks factorial growth. The rule in
     its present form fixes this.
3. **X148.**
   - The count of $T$ and the mean-gradient structure are derived in §7.3 from (7), not by recomputing (8),(9) term by
     term.
   - The $O(u)$ size of the mean-gradient coefficients rests on two statements quoted from `pressure-inverse.md` §4.

## References

- A. Friedman, On the regularity of the solutions of non-linear elliptic and parabolic systems of partial differential
  equations, J. Math. Mech. 7 (1958) 43–59.
- C. B. Morrey, On the analyticity of the solutions of analytic non-linear elliptic systems of partial differential
  equations I, II, Amer. J. Math. 80 (1958) 198–218, 219–237.
- C. B. Morrey, Multiple Integrals in the Calculus of Variations, Springer 1966, §6.7.
