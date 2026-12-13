# M186 result · Continuation across one isodynamic torus at infinite order

Review of the three referee CLAIMs of M181: [shells.md](../M181/review/shells.md),
[return.md](../M181/review/return.md), [line.md](../M181/review/line.md). Hypotheses as in
[M181 BRIEF](../M181/BRIEF.md). All my programs and transcripts are in [checks/](checks/).

## Important

1. **Both conclusions hold at an isolated infinite-order join, with none of the growth conditions
   of M181's partial theorem** ((G), (RS), (RFT), bounds on $\mathsf R$ or $\mathsf N$). I found no
   gap in the three files. Every algebraic input of the two proofs is reproduced by programs of
   mine that start from the Euclidean strain equations and import nothing from X155 or M181.
   The analytic estimates were re-derived by hand, including the dependence on the harmonic.
2. **The common-line proof is shorter than written.** Once $h=0$, the first six constraint rows
   give the pointwise relation $\mathcal G\,W=$ small, where $\mathcal G=(TF_*+AmF_*^2)/I'$ is
   **linear** in the strength profile. Case 1 of return.md then needs neither the degree-21
   polynomial, nor the bilinear slow factor, nor Lemma 5 of M181. Details in
   [§5.1](#51-common-line-the-high-modes-without-a-polynomial). CLAIM, internally checked.
3. **The exceptional case of line.md is exactly zero pairing of the outer generator:**
   $J_c\equiv0$ on the join if and only if $B\cdot K_+=0$ on $T_0$. And $W_c$ is the Wronskian of
   $(1,\ \mathcal J,\ g_c+\mathcal J^2)$, $\mathcal J=\int J_c\,dl$. When the outer generator is not
   parallel to $B$ on the join, three points on a meridian replace the degree-37 polynomial
   ([§5.2](#52-different-lines-what-w_c-is-and-a-three-point-variant)). CLAIM, internally checked.
4. **Caution for tests.** On a reference invariant under a translation along the axis the
   eight-column determinant of X155 vanishes identically, and so does the exact slow factor,
   although $H\ne0$ ([eight_indep.txt](checks/eight_indep.txt)). The referee's control
   [nine.py](../M181/review/nine.py) uses such a reference. Its conclusion stands: the same
   degree and coefficient hold on generic references ([generic2d_p0.txt](checks/generic2d_p0.txt)).

## 1. Verdicts

"Correct" means: I re-derived the argument and found it complete, with the inputs listed in §2.
My checks are those of a second reader of the referee's text, not of a third party.

| Item | Verdict | Evidence |
|---|---|---|
| shells.md, reduction and regularity (first integral, cubic, three profile ODEs, closure integral, $I'=0$ off closure) | **Correct** | By hand; exact: [shell_family.txt](checks/shell_family.txt) A1–A5; numerical to 1e-38: [closure_flow.txt](checks/closure_flow.txt) |
| shells.md, closed family (2), existence and uniqueness of $v(e)$, regularity of the curve | **Correct** | By hand (Chebyshev covariance signs); exact A6; numerical B1–B2. Reproduces the brief's numerical meridian ($e\approx0.413$ gives $\mathcal K=1.900$, $P=1.063$) |
| shells.md, return angle (3), $d\Theta/de>0$, $de/d\psi\ne0$ | **Correct** | By hand (all three inequalities); exact A4 ($K^2=-3$); numerical B1, B3, closure_flow ($d\Theta/d\psi\approx-6.3$ at $e=1/2$) |
| shells.md, transfer to the smooth rotational side and to the actual field; $h=0$ for a common line | **Correct** | By hand, §3.1 |
| return.md, (R) for a common line at $j=\infty$ | **Correct** | §3.2; algebra: [generic2d](checks/generic2d_p0.txt), [fixed_mode_degrees.txt](checks/fixed_mode_degrees.txt); joining jets: [iso2d](checks/iso2d_p0.txt) |
| line.md, (L) at $j=\infty$ | **Correct**, with the two precisions of §4 | §3.3; algebra: [rows_direct.txt](checks/rows_direct.txt), [vblock_minor.txt](checks/vblock_minor.txt), [nine_indep.txt](checks/nine_indep.txt), generic2d, iso2d, [jc_geometry.txt](checks/jc_geometry.txt) |
| Closing example (smooth flat perturbation, rotational, angular on every nearby leaf) | **Correct** | By hand: system (4), hypotheses of the Banach-scale theorem, remainder iteration (§3.4). Exact: the leading coefficient by a route that avoids (4), [example_linear.txt](checks/example_linear.txt) |
| Control nine.py (degree 37, coefficient ratio 1) | **Reproduces**; sample is degenerate for another determinant, see Important 4 | [nine_variant.txt](checks/nine_variant.txt), nine_indep, generic2d |

**Strongest unconditional result** (finite order: M181 Theorems 1–2, accepted; infinite order: this
review of the referee's files).

> Smooth Euclidean scalar MHS, $B\ne0$, compact regular nested magnetic tori $T_s$ of a smooth first
> integral, $p$ constant on each. $|B|$ is constant on $T_0$ and both punctured intervals are angular.
> On $s<0$ the primitive generator is a rotation $R$ of least period $2\pi$. Then the primitive line
> for $s>0$ is that of $R$, and the sign-matched generator equals $R$ on a collar $0\le s<\epsilon_1$,
> hence on the connected angular interval by [22ddbfcd](../../knowledge/graph/22ddbfcd.md).
> No condition on the transverse order, the pairing, the shear, $p'$ or the shape of the strength
> profile.

Not covered, as before: accumulating isodynamic tori, isodynamic intervals, existence of an initial
rotation.

## 2. Exact dependencies

**Common to both.** Joint angles and the smooth primitive translation across $T_0$
([X162 geometry §1](../X162/geometry.md)). Rotational reference, error calculus (1)–(3) and zero mode
of [X155 continuation §1](../X155/continuation.md), valid for any pairing. M181 Lemmas 1 and 3:
at $j\ge2$, $A(0)\ne0$ and $\beta=\rho\,X\mathcal H/b$ with $X\mathcal H$ a nonzero constant on the join, so
$J$ is bounded away from zero. shells.md: the join meridian is a closed curve of the cubic family,
with exactly two nondegenerate radial turning points, and the return angle has nonzero flux
derivative.

**(R), fixed line** (a smooth common free action is given; the outer leaves need not all be angular).

* Finite order of the first nonconstant return jet suffices ($k\ge0$ in (1) of return.md). It gives
  $h\equiv0$ and breaks each near resonance.
* Rows (12)–(15) of X155 determinant.md, the weights $(0,1,1,2,3,5,1,3)$, row orders $5,5,6,\dots$,
  the top $6\times6$ block (M181 Lemma 6) and X155 (18) with $\widehat S=-2(1+\eta)t$ on the join.
* M181 Lemma 4(b) and the weighted fixed-mode estimate
  ([continuation.md (1)](../M181/review/continuation.md#fixed-modes)). With $h=0$ only (M1) and (M3) are used.
* As written, Case 1 also uses the degree-21 polynomial, the product formula
  $a_{21}=\pm a^{(6)}_{16}\det(M_f)^2J^2I'^5\mathfrak d$ and M181 Lemma 5. With §5.1 these three are
  not needed.
* Not used: (G), (RS), (RFT), Propositions C and D, Theorem D of M181.

**(L), lines possibly different.** Everything above except the items of Case 1 and 2, and in addition:

* The **first** derivative of the return angle is nonzero, not only some jet. It is used twice: for
  $\mathcal L_{K_+}B^\flat=0$ (density of irrational tori), and for the simple zero of $a$ when the
  outer generator is parallel to $B$ on the join. A zero of order $k+1\ge2$ would give
  $\int dt/t^{k+1}$ in the fixed-mode inequality, which flatness does not absorb.
* Identities (1)–(2) and the estimate (3) of line.md: $H=O_{C^j}(F_\epsilon^{1-\tau})$. This makes
  every product of $H$ with an unknown a quadratic error, so no Case 1 or Case 2 is needed.
* Rows with the sources $Q\sigma,\,-\omega\sigma,\,0,\,f\sigma/2$, the transport (6) of
  $(\sigma,X\sigma,X^2\sigma)$, the constraint part $(Q/c)(X^2\sigma+g_cD^2\sigma)$.
* Join geometry: $g_c$ strictly monotone in $\rho^2$; $J_c$ a function of $\rho^2$ with zero mean.
* High modes: the nine-column polynomial with X155's finite-difference step, or the separate
  estimate when $J_c\equiv0$ on the join. By §5.2 the polynomial is needed only if $a(0)=0$.

## 3. The checks

### 3.1 Shells and return angle

Root sum, pair sum and product of $c(x)=-\tfrac{P^2}4x^3+KPx^2+(1-K^2)x-a$ give (2), and
$\langle u\rangle=1-v/2$ is the closure. $g(v)=v+2e\langle\cos t\rangle$ has $g(0)<0<g(2e)$ and
$g'>1$ because $-1/(2(u+v))$ increases with $\cos t$. Differentiating the constraint in $e$ gives the
displayed identity for $\dot v-v/e$. Its right side is $e\operatorname{Cov}(z,(1-1/(u+v))/e)>0$ and
the left factor exceeds one. With the true anomaly $\theta$,
$\partial_e\log u\le1/(1+e)<1/e<\dot v/v$ at fixed $\theta$, so the integrand $(1+u/v)^{-1/2}$
increases. $K$ and $aP$ are functions of $e$ alone, so $e'=0$ at one flux value forces $K'=(aP)'=0$
there, and the ODEs give $K^2=-3$.

Transfer. The rotational transform is a ratio of periods of the closed form $\iota_B\nu$, smooth in
the label across $T_0$. On the rotational side it is the return angle over $2\pi$, whose first flux
derivative at $T_0$ depends on the 1-jet of the field there. That jet is the one of $\lambda(\psi)B_1$,
and a flux factor does not move lines. So the transform is strictly monotone on a two-sided
neighbourhood. For a common line, $\int_0^{2\pi}\phi_t^*(\mathcal L_KB^\flat)\,dt=0$ and
$\phi_t^*d\Psi=d\Psi$ give zero $K$-mean of $h$; $Bh=0$ makes $h$ constant on irrational tori; so
$h\equiv0$.

### 3.2 return.md: uniformity over harmonics and resonances

* **(2).** In X155's coordinates $Pw=p_uw+DI'r+(\text{six fields})$ with scaled coefficients $O(1)$,
  and the six fields are closed. Verified on generic references:
  "order minus weight" is $1,1,1,1$ for $y,d,u,e$ and $0$ for $s,w,r$ (generic2d, line "transport rows").
* **(3), first-power inverse.** Row 0 at order 5 is $Js+Hw$, row 1 has $h$ entry $JI'$, rows 2–5 have
  zero $h$ entry and fast part $L_fM_f^i$, because the $s,w,h,r$ rows and the $h$ column of $M_1$ vanish.
  $M_f^2$ has no real eigenvalue on the pair $(d,u)$ since $\beta JB_0<0$, so the Krylov matrix of a real
  row is invertible with inverse $\le C/|L_f|$, and $|L_f|\gtrsim|\widehat S|$ because the two forms in
  (18) have determinant $\Delta>0$. The $O(\Lambda^{-1})$ remainder is absorbed for
  $d\ge K_0/\Lambda$. Verified: row orders, the two top entries, $a^{(6)}_{16}=J^2I'\det(L_fM_f^i)_{i=1..4}$,
  and the unsimplified fast row equals (18) (generic2d, nine_indep).
* **(4), (5).** Omitted arcs have length $2K_0/\Lambda$ and the closed six-system has norm $C\Lambda$,
  so they cost a constant. $\int d^{-1}dl\le C\log(2N)$.
* **Case 1.** $b_0\alpha=1/32$ gives relative errors $N^{-1/32}$ and $N^{-31/32}$ against $N^{-1/4}$;
  the scaled determinant is $\lambda^{-45}\mathcal D$, loss $N^{-3/2}$. The product formula for $a_{21}$
  holds exactly on two generic references (generic2d, ratio $+1$ at two primes).
* **Case 2.** Two meridians at distance $N^{-2}$ have phases differing by an amount in
  $[c\epsilon^k/N,\ C/N]$, so one has $\gamma\ge c\epsilon^k/N$. $|1-\varrho e^{-i\theta}|^2=(1-\varrho)^2+\varrho\,|1-e^{i\theta}|^2$.
  $H_5\log(2N)\le CN^{-b_0/2}\log N+C\epsilon^{k+1}N^{-2}\log N=o(\gamma)$ by $\epsilon>N^{-3/2}$ and
  $b_0/2>3k/2+1$. The displacement is chosen per harmonic; only the errors come from the common slab.
* **Last step and sum.** Over distance $N^{-2}$ the factor $\exp(CN^{3/2}d)$ is bounded. I re-derived
  the weighted (M1), (M3) with $h=0$: $|u+A\kappa s_0|\le C\lambda\tilde Y$, oscillations $Cn\tilde Y$ and
  $C(n^2\tilde Y+nU)$, hence $U\le Cn\tilde Y$ and $|X\tilde Y|\le Cn^{3/2}\tilde Y$. The degree table behind
  these is reproduced in fixed_mode_degrees.txt. Modes $N\le\epsilon^{-2/3}$ cost a power of $1/\epsilon$,
  Case 2 is summed to $N\le F^{-\sigma}$, the rest by smoothness.

### 3.3 line.md: sources, repeated block, resonance

* **(1)–(2).** $L_B\mu$ is invariant under translations in Boozer angles, so
  $\operatorname{div}Z=-\sigma$; $[Z,B]=\sigma B$; $\mathcal L_B\mathcal L_Z\alpha_B$ computed both ways gives
  $Bh=p'\sigma$; $\mathcal L_Y\alpha_B=dp/L_B$ gives (2). (3) follows since $Z,K_+$ span the leaves uniformly.
* **Sources.** The four first-level rows with the sources are fixed combinations of the three
  contractions of $(\mathcal L_vg)(B_*,\cdot)=-h\,d\psi-\sigma B_*^\flat$ and of $\operatorname{div}v=-\sigma$:
  exact, generic reference, fitted on 4 samples and tested on 6 (rows_direct.txt). (6) is
  $(X-\ell k)^j$ applied to $P\sigma+CD\sigma$. By hand the $D^2\sigma$ coefficient of the constraint is
  $-fB_0Q-f(\omega+C/2)C=(Q/c)g_c$. As a control, $\ell^{-2}(\zeta_X^2+g_c\zeta_D^2)$ is $|\zeta|^2$ for
  covectors $\zeta$ that annihilate $T+(\omega+C)D$: the top constraint on $\sigma$ is the Laplacian on
  functions invariant under the outer generator.
* **Repeated diagonal block.** With $\mathsf c_{i+1}=T\mathsf c_i+\mathsf c_i(-DC+N_0+D^{-1}N_1)$ and generic
  coefficients, all 84 three-row minors have degree at most $6+(i_1+i_2+i_3-3)$, and rows $6,7,8$ give
  exactly $(-C)^{18}(Q/c)^3\,2W_c$ (vblock_minor.txt, exact). The order count has a unique maximum
  $88$ at $V$-rows $\{6,7,8\}$; the next is $87$.
* **Degree 37.** My own program generates every row from the first-level rows and the bracket
  $[X,P]=\ell kP+mD$. Degree 16 and 37 and coefficient ratio exactly 1 at three references of the
  referee's type (exact rationals), and at two generic references modulo two primes.
* **Simple resonance.** For a fixed mode, (7) divided by $(Q/c)E_1$ has $u$-coefficient
  $in\,2P_0\,b(\xi,0)^{-2}\exp(in\int C\,dl)$ up to flat terms. I checked $c_u=0$ in the joining jets
  ($j_u=(A'\Phi+Ap')/b^3$, $\alpha-p_u=-3g$) and $Jc/Q=2P_0/b^2$ by hand, and then on an exact local
  isodynamic field (§3.5). With $a(0)=0$ the two
  amplitudes separate at cost $\xi^{-1}$, and $\sup_t Y_0(t)/t^M$ absorbs $C_n/M$.
* **Geometry.** $\rho G^5J_c$ is a cubic in $x=\rho^2$ without constant term; the $\zeta=0$ formula of
  line.md is exact; $\partial_xg_c<0$ because $\zeta^2(x+A^2)+4A\zeta+2$ has negative discriminant
  $8(A^2-x)$ (jc_geometry.txt).
* **Exceptional case.** Entries of row $i$ on $(\sigma,X\sigma,X^2\sigma)$ have degrees at most
  $(i+2,i,i)$ with top coefficients $(-C)^i(Q/c)(g_c,\cdot,1)$ (generic2d). So the remainder in the
  $V$ row is $O(N^{-1})$, and $r=8$ already suffices; the referee's $r=10$ and $O(N^{-1/2})$ are safe.
* **Finite-difference step at infinite order.** [X155 §4](../X155/continuation.md#L149) needs a real top
  coefficient with a nonzero derivative of finite order in the meridional plane at each point of the
  join, and $F^\delta=o(\epsilon)$. Both hold: $v$ is flat at the join, and
  $a_{37}=\pm2a^{(6)}_{16}(Q/c)^3C^{18}W_c$ has finite order at every point of the join:
  $|a^{(6)}_{16}|\gtrsim|\widehat S|^4$ with simple zeros, $Q/c$ and $W_c$ are analytic and nontrivial along the
  join, and $C^{18}$ has transverse order $18$ when $a(0)=0$. The loss is a power of $F$, not of $N$, so the modes
  $n_0\le N\lesssim\epsilon^{-18}$, where $C^{18}N$ is small on the whole slab, are covered. The omitted
  $w$ column is a quadratic error by (3) of line.md.

### 3.4 Closing example

**System (4).** For a normal flow $\partial_\psi r=VN$: $\partial_\psi T=(V_\vartheta/h_*)N$,
$\partial_\psi h_*=-Vkh_*$. $\Delta\psi=NG+G\operatorname{div}N=NG-kG$ in the plane, so
$\Delta^*\psi=NG-(k+z)G$. With $W=G^2+\hat a-\rho^2$ and $\Delta^*\psi=-\rho^2p'-\hat a'/2$,
$\partial_\psi W=2G(k+z)-2\rho^2p'-2V\rho^2z$, which is the last equation of (4). The terms $\hat a'$
cancel, so $\delta'$ does not occur.

**Coefficient.** On the unperturbed solution the bracket in (4) vanishes, which is $G^2k=az+\rho^2PG$.
Its derivative in $\hat a$, directly and through $G$, is $V[-2(k+z)+\rho^2P/G]$. With $Gz=K-xP/2$ this is
$-\rho^2(2K-aP)/G^4$, and $|B|^2=1+W/\rho^2$. It is nonconstant on the meridian and nonzero since
$2K/P>a$.

**Existence.** The right side of (4) is affine in first angular derivatives. I read
[Baouendi–Goulaouic §1](https://www.numdam.org/item/JEDP_1977____1_0.pdf): real $t\in[-T,T]$, joint
continuity into $X_{s'}$, Lipschitz constant $C/(s-s')$, $\|F(t,0)\|_s\le M/(1-s)$; a unique $C^1$
solution for $|t|<a(1-s)$. This is what shells.md uses.

**Remainder.** Let $u,u_0$ be the perturbed and unperturbed solutions, bounded on a common strip, and
$e=u-u_0$. Then $e'=L(t)e+\sigma(t)$ with $L(t)=\int_0^1\partial_uF_\delta(t,u_0+\theta e)\,d\theta$
**linear**, $\|L(t)\|_{s\to s'}\le C/(s-s')$, and $\sigma=F_\delta(t,u_0)-F_0(t,u_0)=O(|\delta(t)|)$
on every smaller strip. With $S(t)=\int_0^t\sigma$ and the Volterra operator $\mathsf K$ of $L$,
$e=\sum_{j<J}\mathsf K^jS+\mathsf K^Je$. For each $j$ separately split the loss $d$ into $j$ equal
parts: $\|\mathsf K^jS(t)\|_{s-d}\le (Cj/d)^j(t^j/j!)\,CD(t)\le(eCt/d)^jCD(t)$, and the last term is at
most $(eCt/d)^J\sup\|e\|_s\to0$. So $\|e(t)\|_{s-d}\le2CD(t)$ for $t<d/(2eC)$. Linearity of $L$ is what
allows a different splitting for each term. Write $\mathcal R(u,W,\hat a)$ for the right side of the
last equation of (4). Then $W(t)=\partial_{\hat a}\mathcal R\,|_{\psi=0}\int_0^t\delta+O(tD(t))$: the terms
linear in $e$ and $W$ give $tD(t)$, freezing the coefficient gives $tD(t)$, and
$\int_0^t\delta^2\le\sup_{[0,t]}|\delta|\,D(t)$.

**Separate exact check** ([example_linear.txt](checks/example_linear.txt)). Take $\hat a=a+\varepsilon\psi^m$
and linearize Grad–Shafranov in $\varepsilon$ in fixed coordinates, with the Cauchy data kept on the
join. This does not use (4). In coordinates $(s,Z)$, $s=\psi_0$, the first-order strength is
$$|B|^2-1=-\varepsilon\,\frac{2K_0-a_0P_0}{(m+1)(\rho_J(Z)^2-a_0)^2}\,s^{m+1}+O(s^{m+2}),$$
with no terms $s^j$, $j\le m$. Verified as power series through $Z^3$ ($m=1$), $Z^2$ ($m=2$), $Z^1$
($m=3$) at two base points, exact rationals. This is the display of shells.md with
$\int_0^\psi\delta=\varepsilon\psi^{m+1}/(m+1)$, and it confirms that neither $\delta$ nor $\delta'$ enters.

To make a side angular, $\delta$ must be nonzero on every punctured neighbourhood of $0$ on that side.

### 3.5 The joining jets on an exact local isodynamic field

[iso2d_p0.txt](checks/iso2d_p0.txt), [iso2d_p1.txt](checks/iso2d_p1.txt): unit shell through a rational
base point, flux series from the profile ODEs, rows generated by my program, two primes. Closedness of
the meridian is not used.

* $H=0$, $\chi=0$, $g=\eta t$, $\widehat S=-2(1+\eta)t$, $p_u=2g$, $\beta=\rho P/b$, $Jc/Q=2P/b^2$,
  $j_u=(A'+Ap')/b^3$, $c_u=0$, $k/G=aU_0/G^4+xP/G^2$, $Xx=2xU_0/G^2$: all hold.
* With a nonconstant $\zeta(\psi)$: $\omega+C=(A+\zeta x)/(\rho G)$ and
  $g_c=(1+2A\zeta+\zeta^2x)/G^4$ hold; the nine-column polynomial has degree 37 and
  $a_{37}/[2a^{(6)}_{16}(Q/c)^3C^{18}W_c]=1$; the six-column degree is 16 with the closed form of Lemma 6.
* The eight-column determinant vanishes identically there, because the whole $w$ column
  $(T+p_u)^iH$ does. So on an isodynamic reference the common-line polynomial carries no
  information at any frequency, and near the join it is useful only where $H$ is large against a
  power of $1/N$. This is why return.md needs a second mechanism, the return multiplier.

## 4. Precisions and small corrections

1. line.md, "possible here only if $C$ is separated from zero". Sharper: $J_c\equiv0$ on the join iff
   $\zeta=-\Phi/A$, that is $B\cdot K_+=aA+d_0=0$ on $T_0$. Proof: the three nontrivial coefficients of
   the cubic have the unique common zero $\zeta=-1/A$, $\zeta'=-P/A$ at $\Phi=1$ (jc_geometry.txt,
   Gröbner basis $\{A\zeta+1,\ A\zeta'+P\}$), and $\zeta'$ is fixed by $\zeta$ through the zero mean.
2. line.md, fixed modes with $a(0)=0$: say explicitly that the zero of $a$ must be simple.
   return.md works with any finite $k$; line.md does not. Since $d\Theta/d\psi\ne0$ always, both are fine.
3. return.md: with $h=0$ the step (M2) of Proposition B and the $r$ column are not needed, and the
   last-meridian bound is $O(N^bF^{2-\tau})$. With $k=0$, $b_0=10$.
4. nine.py: state that the sample is translation invariant and add a generic one (Important 4).
5. shells.md, example: state on which side $\delta\ne0$; with $\delta$ nonzero on one side only, the
   other side is an isodynamic interval.

## 5. Simplifications (M186; CLAIM, internally checked)

### 5.1 Common line: the high modes without a polynomial

Setting and notation of return.md, in particular $h=r=0$, $W=\lambda^{-5}w$, $H_i$, $d$ the distance
to the nearest zero of $\widehat S$, and $E_n$.

**Lemma A.** Rows $\mathsf C_0,\dots,\mathsf C_5$ on the six columns $(y,d,u,e,s,w)$ have a determinant of
degree at most 14 in $D$, with
$$a^{sw}_{14}=\pm\,a^{(6)}_{16}\,\mathcal G,\qquad \mathcal G=\frac{TF_*+AmF_*^2}{I'},\quad F_*=\frac HJ .$$
*Proof.* In the split coordinates of X155 §2 the fast block uses rows 2–5, with exponents
$1+2+3+4$, and the slow block on $(s,w)$ uses rows 0 and 1: $(J,H)$ and
$(TJ+Ja_s+Hb_s,\ TH+Hp_u)$. Their determinant is $J\,TH-H\,TJ+JH(p_u-a_s)-H^2b_s=J^2I'\mathcal G$ by
X155 (19). The row orders $5,5,6,7,8,9$ sum to $40$, the column weights $0,1,1,2,3,5$ to $12$, and
$40-12=2\cdot14$. $\square$ Verified on two generic references at two primes: degree 14 and ratio $+1$ (generic2d, line "six columns (y,d,u,e,s,w)").

**Consequence.** Solve the six scaled rows for $(\tilde y,\tilde d,\tilde u,\tilde e,\tilde s,\tilde h)$
as in (3) of return.md. By Cramer's rule and Lemma A the $h$ component of the top inverse applied to
the top $w$ column $(H,TH+p_uH,0,0,0,0)$ is $\pm\mathcal G$. The inverse differs from the top inverse by
$O(\Lambda^{-1}d^{-2})$ and the column from its top part by $O(\Lambda^{-1}H_5)$. Since $\tilde h=0$,
$$|\mathcal G|\,|W|\le C\Lambda^{-1}d^{-2}H_5|W|+Cd^{-1}E_n\qquad(d\ge K_0/\Lambda). \tag{$\star$}$$

**Case 1 again**, $a=H_0(\epsilon)\ge N^{-b_0}$. $H$ has a zero on the meridian since
$\oint T|B_*|^2dl=0$. Integrating $TF_*=I'\mathcal G-AmF_*^2$ from it gives
$\sup|\mathcal G|\ge c_1a$ for small $a$. Let $\alpha=1/(16b_0)$, so $\|T\mathcal G\|_\infty+H_5\le C_\alpha a^{1-\alpha}$
and $a^{-\alpha}\le N^{1/16}$. Move from a maximum point of $|\mathcal G|$ by at most $CN^{-1/8}$ to a point
$l_2$ with $d\ge N^{-1/8}$. There $|\mathcal G|\ge c_1a-CN^{-1/8}a^{1-\alpha}\ge c_1a/2$, and the first term
of $(\star)$ is at most $CN^{-1/2+1/4+1/16}a|W|$. Hence $|W(l_2)|\le CN^{1/8+b_0}E_n$, then
$|U(l_2)|\le CN^{1/8}(H_5|W|+E_n)$ by (3), and (5) of return.md carries both to the whole meridian.
The unscaled modes of $y,d,u$ on the last meridian are $O_m(N^{-m}F^{2-\tau})$.

Case 2, the last transverse step and the summation are as in return.md. What is used of the
determinant theory is only the top $6\times6$ block and Lemma A. The mechanism is: where the strength
profile is visible, $(\star)$ kills the one transported scalar $W$; where it is not, the return
multiplier of $W$ is off resonance on a meridian at distance $N^{-2}$.

### 5.2 Different lines: what $W_c$ is, and a three-point variant

Let $\widetilde V=e^{in\int(\omega+C)dl}V$ and $\mathcal J(l)=\int_{l_0}^lJ_c\,dl$. By (6) of line.md, on one
meridian
$$\widetilde V_0=\sigma_0,\quad \widetilde V_1=v_1-\sigma_0\mathcal J,\quad
\widetilde V_2=v_2-2v_1\mathcal J+\sigma_0\mathcal J^2,$$
up to $O(N^{-1})|\sigma_0|+E_n$, with three constants. The relation of the exceptional case,
$|g_cV_0+V_2|\le CN^{-1}|V|+E_n$ at a point where $a^{(6)}_{16}$ is bounded below, holds whenever
$|C|\ge c$: it uses only row 8, the degrees of §3.3 and $|U|\le CN^{5/2}|V|+E_n$. It reads
$$\sigma_0\,(g_c+\mathcal J^2)-2v_1\,\mathcal J+v_2=O(N^{-1})\,|(\sigma_0,v_1,v_2)|+E_n .$$
The Wronskian of $(1,\mathcal J,g_c+\mathcal J^2)$ is $J_c\,T^2g_c-TJ_c\,Tg_c+2J_c^3=W_c$. So if $W_c\not\equiv0$
on the join, the three analytic functions are independent on every arc, three points off the radial
turning points give an invertible $3\times3$ matrix, and $\sup_l|V|\le CE_n$ for $N\ge n_0$ on every
meridian near the join. Then $\mathcal D_6$ finishes as in line.md. If $J_c\equiv0$ the function $\mathcal J$
drops out, $v_1$ is not seen on a meridian, and line.md's transverse Taylor step supplies it.

Scope. This replaces the degree-37 polynomial when $a(0)\ne0$. When $a(0)=0$, $C=O(\xi)$ and the
relation only helps for $N\gg\xi^{-8}$; the polynomial, whose coefficient $C^{18}W_c$ has finite
order, is then the tool for the remaining modes.

## 6. What this says about the structure (heuristic unless marked)

* An isodynamic axisymmetric shell is rigid: one curve family with parameters $(e,m)$, one flux
  factor, and shear that never vanishes (proved in shells.md, checked here). Infinite-order contact
  with it is what makes $h=0$ and the resonance argument available. The Carleman obstruction
  (tangent binormal) is bypassed by shear, not by transversality.
* For a common line the linear problem at high frequency reduces to **one transported scalar** $W$
  with return multiplier $\varrho e^{-in\Theta}$ and one pointwise relation $\mathcal G W\approx0$.
  M181's open band came from the bilinear determinant, which hides this.
* For different lines the source $\sigma$ is invariant under the outer generator and its top
  constraint is the Euclidean Laplacian on such functions. The obstruction to a line change is the
  independence of $(1,\mathcal J,g_c+\mathcal J^2)$, which can fail only for zero outer pairing.

## 7. Not done, limits, ideas

* The accepted inputs of X155 §1 (error calculus, zero mode), X162 §1 and M181 Lemma 5 were read, not
  re-derived line by line. Lemma 5 is not needed with §5.1. For X155 §4 I checked that its hypotheses
  hold in the use made by line.md (§3.3).
* The degree bounds 14, 16, 21, 37 are proved by the order counts and confirmed on samples (three
  exact, two generic and one isodynamic at two primes). I did not make a symbolic proof over a free differential algebra.
* The base points of iso2d and example_linear lie on local isodynamic shells, not on a closed
  meridian. The statements tested are local, so this loses nothing, but no program of mine runs on a
  member of the closed family (2).
* The flat case of the closing example rests on the hand argument of §3.4. The exact check uses
  $\delta=\varepsilon\psi^m$ and first order in $\varepsilon$.
* §5.1 and §5.2 are mine and unreviewed.
* Ideas not pursued. (a) Does $(\star)$ with the shear give (R) across a *closed set* of isodynamic
  leaves when the line is supplied (M181 open question 2)? The argument above is on single meridians
  plus one short transverse step, so it looks plausible; about a day. (b) For $a(0)=0$, replace the
  polynomial by the three-point relation on the meridians $\xi\ge N^{-1/9}$ plus a transverse step.
  (c) A run on a member of the closed family (2) with a small strength profile added, to see
  $a^{sw}_{14}$ vanish linearly and $a_{21}$ quadratically.

No runs are unfinished. No cluster request was made.

## 8. Files

All in [checks/](checks/), run as `SW_MEM_GB=2 swarm/sw run M186 swarm/M186/checks/<name>.py` from the
root (generic2d and iso2d take the prime index 0 or 1). Each writes `<name>.txt`. Total run time under
three minutes.

| Program | Content | Level |
|---|---|---|
| shell_family, closure_flow | ODEs, family (2), closure, return angle, monotonicity, $e'\ne0$, $I'=0$ | exact (A), numerical 1e-25 to 1e-38 (B) |
| rows_direct | first-level rows with sources from the strain equations; brackets; (6) | exact, generic reference |
| vblock_minor | repeated scalar block, all 84 minors, order count | exact, generic coefficients |
| jc_geometry | $J_c$ cubic, exceptional case, $g_c$ | exact |
| nine_variant | referee's nine.py and a second point | exact, referee's code |
| nine_indep, eight_indep | own derivation, references $\psi=\phi_0\rho^2/2+Z$ | exact |
| generic2d | own derivation, generic cubic $\psi$: degrees 14, 16, 21, 37, all top coefficients, row and transport orders | modulo $2^{31}-1$ and $2147483629$ (CLAIM per prime) |
| fixed_mode_degrees | degree table of the weighted fixed-mode estimate | modulo $2^{31}-1$ |
| iso2d | own derivation on an exact local isodynamic field: joining-jet identities, degrees 16 and 37, vanishing eight-column determinant | modulo the same two primes |
| example_linear | closing example, leading strength variation from linearized Grad–Shafranov | exact rationals, truncated series |

A first version of rows_direct with symbolic functions was stopped by the 900 s limit without output
and replaced; a first version of example_linear ran out of memory (untruncated substitution) and was
rewritten; the line "closure defect" in shell_family.txt is the integrator's default tolerance and
is superseded by closure_flow.txt.
