# Continuing a rotation through an isodynamic torus of finite order

**CLAIM, internally checked.** Setting and notation are those of [the brief](BRIEF.md) and of X155's [continuation](../X155/continuation.md), [determinant](../X155/determinant.md) and [geometry](../X155/geometry.md) (ACCEPTED, [review](../X155/REVIEW.md)). Exact checks: [second_factor.py](second_factor.py), [rows.py](rows.py), [slope.py](slope.py) and [poly_jets.py](poly_jets.py), each with its `.txt` output.

## Statement

Smooth Euclidean MHS, $B\ne0$. Nested compact regular magnetic tori $T_s$, $|s|<\epsilon_0$, with $p$ constant on each. $|B|$ is constant on $T_0$, and each $T_s$ with $s\ne0$ is angular. For $s<0$ the primitive generator is a rotation field $R$ of least period $2\pi$. Let $j\in\{1,2,\dots,\infty\}$ be the transverse order of $T_0$ and $A(0)=B\cdot R|_{T_0}$.

**Theorem 1 (zero pairing).** If $A(0)=0$ then $j=1$. The primitive line for $s>0$ is that of $R$, and $K=R$ on a collar $0\le s<\epsilon_1$.

**Theorem 2 (nonzero pairing, finite order).** If $A(0)\ne0$ and $j<\infty$, the primitive line for $s>0$ is that of $R$, and $K=R$ on a collar $0\le s<\epsilon_1$.

In both cases [22ddbfcd](../../knowledge/graph/22ddbfcd.md) then gives $K=R$ on the whole connected angular interval $s>0$. Together the theorems answer [19da6db2](../../knowledge/graph/19da6db2.md) with yes. Nothing is assumed about resonance of $T_0$, shear, or the pressure gradient.

**What is taken from X155 and what is new.** The rotational reference, the error calculus, the zero mode (continuation §1), the closed system and the degree-21 polynomial (determinant §§1–4, written there for general $A$) and the high-mode estimate (continuation §4) are used as accepted. New here:

* §2: the ratio $F_*$ of X155 is the slope of the level curves of $\mathcal H=p+|B|^2/2$ against the flux surfaces, and its leading flux coefficient at an isodynamic torus is never constant on the meridian;
* §3: the leading coefficient $a_{21}$ has flux order exactly $2j$ at an isodynamic join, for every value of $A(0)$;
* §4: every fixed nonzero azimuthal mode is negligible when $A(0)\ne0$, with no resonance condition.

## 1. Setting

**The common field.** The line is common for $j<\infty$: a nonzero-frequency Fourier coefficient of $|B|^2$ in smooth period coordinates has a nonzero Taylor coefficient at $s=0$, hence is nonzero on both punctured sides ([X162 REVIEW l. 171](../X162/REVIEW.md#L171)). Joint Boozer angles exist on every regular torus of the collar, including $T_0$ ([X162 geometry §1](../X162/geometry.md)). So $K=N\partial_{\vartheta_B}+M\partial_{\varphi_B}$, with the sign of $R$, is one smooth field on the collar with $K=R$ for $s\le0$, and $K-R$ is flat on $T_0$. The identities
$$
 K|B|^2=0,\quad [K,B]=0,\quad \operatorname{div}K=0,\quad A=B\cdot K,\quad B\times K=w\,\nabla s,\quad
 (\mathcal L_Kg)(B,\cdot)=-h\,d\Psi,\quad Bh=0
$$
hold for $s\ne0$ by the angular hypothesis and on $T_0$ by continuity. The free action of period $2\pi$ also holds on $T_0$, where $K=R$.

**Regularity of the join.** $T_0$ is $R$-invariant and avoids the axis. If $w(0)=0$ then $B\parallel R$ on $T_0$ and $|B|=|A|/\rho$ is not constant on a torus of revolution. So $w(0)\ne0$, there is a local primitive $\Psi$ with $\nabla\Psi=B\times K$, $d\Psi\ne0$, and $p=\mathcal P(\Psi)$, $A=A(\Psi)$ are smooth. This is the setting of X155 continuation §1 with one change: $A(\psi_0)$ is arbitrary. Take the reference
$$
 \psi=\langle\Psi\rangle_R,\qquad B_*=\frac{R\times\nabla\psi+A(\psi)R}{\rho^2},
$$
the frame $T,N,E$, the functions $b,\ell,L,\omega,\eta,k,q,t,z,g$, the fields $X=\ell N$, $P=T+\omega D$, $D=\partial_\phi$, and $\xi=\pm(\psi-\psi_0)\ge0$ on the side under study, all as in continuation §2. Estimates (1)–(3) and the zero-mode bound of continuation §1 do not use the value of $A$. All jets of the reference at $T_0$ are those of the actual field, and they are the jets of the rotational side.

**Analyticity along the join.** Magnetic lines on $T_0$ are analytic in magnetic time ([6102a54e](../../knowledge/graph/6102a54e.md)). Their projection to the meridional half-plane has velocity of length $b>0$. Hence the meridian of $T_0$, and $T,N,b,k,\rho$ on it, are analytic in arclength. By (22) of X155 geometry §1, valid for all $A$, every flux jet of every coefficient is analytic along the join.

**The order.** Write $\Lambda=|B_*|^2=b^2(1+\eta)$ and $\mathcal H=\mathcal P(\psi)+\Lambda/2$. In the product coordinates $(\xi,\ell)$ given by the flow of $X$ from the join,
$$
 \Lambda=\Phi(\psi)+\xi^j\lambda_j(\ell)+O(\xi^{j+1}),\qquad T\lambda_j\not\equiv0,
$$
and this is the definition of the transverse order $j$. It does not depend on the transverse field, since lower flux derivatives are constant on $T_0$. Put $\Phi_0=\Phi(\psi_0)=|B|^2|_{T_0}$.

**Curvature.** On $T_0$, $\nabla_BB=\nabla\mathcal H$ is normal to $T_0$. It is not identically zero: otherwise every magnetic line on $T_0$ would be straight, impossible on a compact torus.

## 2. The slope of $\mathcal H$

X155 uses $\beta=k-\eta z$, $J=(1+\eta)\beta$, $H=\rho(g-\eta t)$ and $F_*=H/J$.

**Lemma 1.** For every $A$,
$$
 b^2\beta=N\mathcal H,\qquad b^2H=\rho\,T\mathcal H,\qquad
 F_*=\frac{\rho\,T\mathcal H}{(1+\eta)\,N\mathcal H}=\frac{T\mathcal H}{(1+\eta)\,b\,X\mathcal H}.
$$

*Proof.* $T\Lambda=2b^2g-2A^2t/\rho^2=2b^2(g-\eta t)$ and $T\mathcal P(\psi)=0$ give the second identity. For the first use $N\log b=k-\Pi$, $\Pi=(\mathcal P'+AA'/\rho^2)\rho/b$ from (22) of X155 geometry, and $N\psi=b\rho$:
$$
 \tfrac12N\Lambda=b^2(k-\Pi)+\frac{AA'b}{\rho}-\frac{A^2z}{\rho^2}=b^2(k-\eta z)-b\rho\,\mathcal P',
 \qquad N\mathcal P(\psi)=b\rho\,\mathcal P'.
$$
The third follows from $N=b\rho X$. These hold in the joining jets, where the reference satisfies force balance to all orders. $\square$

Thus $\beta/(1+\eta)$ is the normal curvature of the magnetic line, and $F_*$ is, up to the unit $b(1+\eta)$, the slope of the level curves of $\mathcal H$ in the coordinates $(\psi,\ell)$. The binormal of a magnetic line is parallel to $B\times\nabla\mathcal H$. So $F_*$ is exactly the transversality that S6's Carleman estimate needs to be nonzero ([S6, 562](../../rounds/R22/strategy/strategy.tex#L562)). At an isodynamic torus it vanishes to order $j$. The mode method below needs only that this order is finite.

**Lemma 2.** At an isodynamic join of order $j<\infty$, $F_*=\xi^jF_j+O(\xi^{j+1})$ with
$$
 F_j=\frac{b\,T\lambda_j}{\Phi_0\,\varpi},\qquad \varpi=2X\mathcal H|_{T_0},
$$
and $F_j$ is a nonconstant meromorphic function along the join.

*Proof.* $T\mathcal H=\tfrac12\xi^jT\lambda_j+O(\xi^{j+1})$ and $(1+\eta)b=\Lambda/b=\Phi_0/b$ on the join give the formula by Lemma 1. Here $\varpi$ is analytic and not identically zero by the curvature remark, since $T\mathcal H=0$ on $T_0$. By definition of $j$, $F_j\not\equiv0$. Suppose $F_j=C\ne0$.

* $j\ge2$. Then $X\mathcal H|_{T_0}=\mathcal P'(\psi_0)+\Phi'(\psi_0)/2$ is a nonzero constant and $T\lambda_j=C\Phi_0\varpi/b$ has a fixed sign. Its integral over the closed meridian is zero. Contradiction.
* $j=1$. Then $T\varpi=T\lambda_1$, so $T\varpi=(C\Phi_0/b)\varpi$ and $\varpi=\varpi(0)\exp\!\big(C\Phi_0\int_0^\ell d\ell/b\big)$. Periodicity forces $\varpi\equiv0$. Contradiction. $\square$

**Lemma 3 (zero pairing).** If $A(\psi_0)=0$ then $j=1$.

*Proof.* Let $j\ge2$. Then $\nabla\mathcal H=\Pi_0'\nabla\psi$ on $T_0$ with a constant $\Pi_0'\ne0$. The $Z$ component of $\nabla_BB=\nabla\mathcal H$ with $B_Z=-\psi_\rho/\rho$ and $\psi_Z=\rho\,B\cdot\nabla\rho$ gives $B\cdot\nabla(\psi_\rho/\rho+\rho^2\Pi_0'/2)=0$ on $T_0$, so
$$
 \psi_\rho/\rho+\rho^2\Pi_0'/2=\mathcal K\quad\text{on the meridian.}
$$
With $A=0$ on $T_0$, $|\nabla\psi|=\rho\sqrt{\Phi_0}$, so $N\rho=\psi_\rho/|\nabla\psi|=(\mathcal K-\rho^2\Pi_0'/2)/\sqrt{\Phi_0}$. Differentiating along $T$ with $TN\rho=-kT\rho$ gives $k=\rho\,\Pi_0'/\sqrt{\Phi_0}$ where $T\rho\ne0$, hence everywhere by analyticity. A closed plane curve has no curvature proportional to $\rho$: $\oint kN\,d\ell=0$, while the radial component of $\oint\rho N\,d\ell$ is up to sign the enclosed area ([X155 geometry l. 49](../X155/geometry.md#L49)). $\square$

This confirms the brief writer's first claim. Lemma 2 with $j=1$ gives their second claim (nonconstant $F_1$) by a different route, without using $A=0$.

## 3. The angular polynomial at an isodynamic join

X155 determinant §§1–4 construct, for every $A$, a polynomial $\mathcal D(D)=\sum_{i\le21}a_iD^i$ with smooth rotation-invariant coefficients and $\mathcal D(D)(y,d,u)=\mathcal E$. On $\beta\ne0$, $a_{21}$ is up to sign and smooth units the product of two determinants ([check_rows.py](../X155/check_rows.py) keeps $A$ as a free symbol).

**Proposition A.** At an isodynamic join of order $j<\infty$, with any $A(\psi_0)$, $a_{21}$ has flux order exactly $2j$ on a dense open subset of the join. Hence $X^{2j}a_{21}|_{T_0}$ is analytic and not identically zero, and at every point of the join some finite-order derivative of $a_{21}$ is nonzero.

*First factor.* It is nonzero where $\beta\ne0$ and $(m,\widehat S)\ne(0,0)$, $\widehat S=q-t+\eta q/(1+\eta)$ (determinant §3; the cyclicity argument uses only $\beta J>0$, $B_0<0$). On an isodynamic join $g=\eta t$, so $q=-g-t=-(1+\eta)t$ and
$$
 \widehat S=-2t(1+\eta).
$$
This is nonzero where $t=T\log\rho\ne0$. So the first determinant has flux order zero off finitely many points.

*Second factor.* Equation (20) of determinant §4 holds for every $A$: it follows from (19) by substitution. With dot $=T/I'$,
$$
 \mu=\frac{Am}{I'},\quad \pi=\frac{p_u}{I'},\quad \beta_s=\frac{b_s}{I'},\quad
 \mathcal G=\dot F_*+\mu F_*^2 ,
$$
the system is $\dot Z_0=Z_1+\mathcal Gw+(\pi-F_*\mu)Z_0$, $\dot Z_1=\mathcal Gr-F_*\mu Z_1$, $\dot w=r+\beta_sZ_0+(\pi-F_*\beta_s)w$, $\dot r=-\mu Z_1+F_*\mu r$ with output $Z_0$. For $A(\psi_0)\ne0$ the fractions $\mu,\pi,\beta_s$ are no longer $O(\xi)$. What is small is $F_*=O(\xi^j)$ and $\mathcal G=O(\xi^j)$. Expanding the observability determinant in these two (second_factor.py, part A, with $F_*$ and $\mathcal G$ independent) gives
$$
 \det=\xi^{2j}\Big(3\dot G^2-2G\ddot G-(2\dot\pi_0+\pi_0^2)G^2\Big)+O(\xi^{2j+1}),\qquad G=\dot F_j,     \tag{A1}
$$
with $\pi_0=\pi|_{T_0}$. Indeed $\mathcal G=\xi^j\dot F_j+O(\xi^{j+1})$ because $\mu F_*^2=O(\xi^{2j})$ and $2j\ge j+1$. For $A=0$ on the join $\pi_0=0$ and (A1) is X155's (21).

On the isodynamic join $p_u=2\eta t=2g=T\log b^2$, so $\pi_0=(\log b^2)^{\textstyle\cdot}$. With $\gamma=|G|^{-1/2}$ the bracket in (A1) is $\gamma^{-5}\big(4\ddot\gamma-(2\dot\pi_0+\pi_0^2)\gamma\big)$, and the solutions of $4\ddot\gamma=(2\dot\pi_0+\pi_0^2)\gamma$ are
$$
 \gamma=b\,(c_1+c_2\tau),\qquad \tau=\int b^{-2}\,dI
$$
(second_factor.py, part C). Suppose the bracket vanishes on an arc where $G$ is finite and nonzero. Then $G=\pm b^{-2}(c_1+c_2\tau)^{-2}$ there, hence on the real cover of the meridian by meromorphic continuation. $G$ and $b$ are periodic and $\tau$ is strictly increasing and unbounded, so $c_2=0$. Then $G=c/b^2$ with $c\ne0$ has no pole and a fixed sign, and $F_j$ with $\dot F_j=G$ is pole-free and strictly monotone in $I$. It cannot be periodic. So the bracket is not identically zero. Since $G=\dot F_j\not\equiv0$ by Lemma 2, the second determinant has flux order exactly $2j$ on a dense open set.

*Conclusion.* Intersect the dense open sets ($\beta\ne0$, $t\ne0$, $G$ finite and nonzero, bracket nonzero). The last sentence of the proposition is X155 geometry §4 with $2j$ in place of ten. $\square$

**Consequence.** Continuation §4 applies verbatim with $J_0$ the maximal local order: for some $n_0$, $\delta>0$ and all $|n|\ge n_0$,
$$
 |f_n|\le C|n|^{-2}F^{1+\delta/2}\qquad(f=y,d,u)                          \tag{A2}
$$
uniformly on $D_\epsilon$, where $F=F_\epsilon=\sup_{D_\epsilon}|K-R|$.

For $A(\psi_0)=0$ this replaces the one use of strength variation on the join ([geometry l. 62](../X155/geometry.md#L62)).

**Independent check on jets (exact).** [poly_jets.py](poly_jets.py) evaluates the whole determinant $\mathcal D(n)$ of determinant (16) in exact rational arithmetic on power series along a meridian, without the leading-term analysis.

* On a Solov'ev equilibrium with $A\ne0$: $\mathcal D$ has degree exactly 21 (the formal bound is 28), $\mathcal D(0)=\mathcal D(\pm i)=0$, and the rows have rank 6 at $n=1$ and 8 at $n=2,3,7$. The kernel at $n=1$ is the two Killing modes.
* On a test reference whose strength has transverse order exactly $j$ at $\xi=0$ (not an equilibrium, so a test of the algebra of this section only), $a_{21}(\xi)/a_{21}(\xi/2)\to4^j$: 4.07, 4.04, 4.02 for $j=1$ and 15.5, 15.7, 15.9 for $j=2$ at $\xi=1/20,\dots,1/160$. So $a_{21}$ has order $2j$ there.

## 4. Fixed nonzero modes when $A(\psi_0)\ne0$

Fix $n\ne0$, write $D=in$ and suppress the mode index. For the rotational coefficients (rows.py, with $A$ free):
$$
 \begin{aligned}
 Py&=\alpha y+\beta d+A\chi u, & Pd&=e, & Pu&=(inB_0+p_y)y+p_dd+p_uu,\\
 Pe&=(inJ+c_u)u+H(h+As_0)+\alpha e+(inM+c_y)y+c_dd, & Ph&=0,\\
 Ps_0&=(inI'+p_y\delta)h+p_us_0+\{y,d,u,e\}, \\
 Xy&=ce+\delta h+\{y,d,u\}, & Xd&=\{y,d,u\}, & Xu&=s_0,\qquad Xe=\{y,d,u,e\},
 \end{aligned}                                                             \tag{B0}
$$
all modulo errors $\mathcal E$. Braces denote linear combinations with smooth bounded coefficients depending on $n$. The coefficients $c_u,c_y,c_d$, $p_y\delta=2\omega t/b$ and $I'=1/(b\rho^2)>0$ are real. The six fields vanish on the join.

**Proposition B.** Let $A(\psi_0)\ne0$ and $j<\infty$. For every fixed $n\ne0$,
$$
 \sup_{D_\epsilon}\big(|y|+|d|+|u|+|e|+|h|+|s_0|\big)\le C_nF_\epsilon^{3/2}
$$
for all small $\epsilon$.

**Notation.** For a meridian $\xi$ let $Y_\xi=\sup_\ell(|y|+|d|+|e|)$, $U_\xi=\sup_\ell|u|$, $h_\xi=\sup_\ell|h|$, $S_\xi=\sup_\ell|s_0|$, and let $\bar Y,\bar U,\bar h,\bar S$ be their running maxima over $[0,\xi]$. Let $F_\xi=\sup_{D_\xi}|K-R|$. By (1)–(2) of continuation §1 on $D_\xi$, the errors on the meridian $\xi$ and their derivatives are at most $C_\tau F_\xi^{2-\tau}$. By flatness $F_\xi\le C_N\xi^N$ for every $N$, so $\xi^{-c}F_\xi^{2-\tau}\le C F_\xi^{2-\tau'}$ for fixed $c$. Write $\mathrm{err}_\xi$ for any quantity bounded by $CF_\xi^{7/4}$. It is nondecreasing in $\xi$.

**Five inequalities.** Constants depend on $n$ and on $m$ below. $\xi$ is small.

* **(B1)** $\bar U_\xi\le\xi\,\bar S_\xi$. Integrate $Xu=s_0$ from the join. This row is exact.
* **(B2)** $\bar Y_\xi\le C\xi(\bar U_\xi+\bar h_\xi)+\mathrm{err}_\xi$. Integrate the rows $Xy,Xd,Xe$ and absorb $C\xi\bar Y_\xi$.
* **(B3)** $h_\xi\le C(\xi^jS_\xi+Y_\xi+U_\xi)+\mathrm{err}_\xi$. Let $L_\xi$ be the length of the meridian and $E(\ell)=\exp\int_0^\ell(p_u-in\omega)\,d\ell$, so $PE=p_uE$. Then $E(L_\xi)=\varrho_\xi\bar\theta_\xi$ with
 $$\varrho_\xi=\exp\oint p_u\,d\ell,\qquad \theta_\xi=\exp\Big(in\oint\omega\,d\ell\Big).$$
 Since $p_u-2g=-2H/\rho$ and $\oint g\,d\ell=0$, $|\varrho_\xi-1|\le C\xi^j$. Write $s_0=\sigma E$ and $h=h_0\exp(-in\int_0^\ell\omega)+\mathrm{err}$. The row for $Ps_0$ gives
 $$\sigma(L_\xi)-\sigma(0)=h_0\,\Xi_\xi+O(Y_\xi+U_\xi)+\mathrm{err},\qquad \Xi_\xi=\int_0^{L_\xi}e^{-\int p_u}(inI'+p_y\delta)\,d\ell .$$
 $|\operatorname{Im}\Xi_\xi|=|n|\int e^{-\int p_u}I'\,d\ell\ge c>0$. Periodicity of $s_0$ gives $\sigma(L_\xi)-\sigma(0)=\sigma(0)(E(L_\xi)^{-1}-1)$, so
 $$c\,|h_0|\le C\big(\xi^j+|\theta_\xi-1|\big)S_\xi+C(Y_\xi+U_\xi)+\mathrm{err}.$$
 Periodicity of $h$ gives $|h_0||\theta_\xi-1|\le CF_\xi^{2-\tau}$. If $|\theta_\xi-1|\le\xi^j$ the first display is (B3). Otherwise $|h_0|\le C\xi^{-j}F_\xi^{2-\tau}=\mathrm{err}_\xi$. No assumption on $\theta_\xi$, that is on resonance or shear, is made.
* **(B4), (B5)** Let $\kappa=H/(inJ+c_u)$ where $J\ne0$. On the join $J_0=(1+\eta)\beta$ is analytic and not identically zero, $inJ_0+c_u\ne0$ where $J_0\ne0$ because $c_u$ is real, and $\kappa=\xi^j\kappa_j+O(\xi^{j+1})$ with
 $$\kappa_j=\frac{H_j}{inJ_0+c_u|_{T_0}},\qquad \frac{H_j}{J_0}=F_j .$$
 **$\kappa_j$ is not constant.** Let $\kappa_j=C_r+iC_i$. Then $H_j=C_rc_u-C_inJ_0$ and $0=C_rnJ_0+C_ic_u$. $C=0$ gives $H_j\equiv0$. $C_i=0\ne C_r$ gives $J_0\equiv0$. $C_i\ne0$ gives $H_j=-n(C_r^2/C_i+C_i)J_0$, a constant $F_j$. All three contradict Lemma 2.

 Fix $\ell_1,\ell_2$ with $J_0(\ell_i)\ne0$ and $\kappa_j(\ell_1)\ne\kappa_j(\ell_2)$. On the meridian $\xi$ write $u=\upsilon E$, $s_0=\sigma E$ on the arc from $\ell_1$ to $\ell_2$. The rows for $Pu,Ps_0$ give
 $$|\upsilon(\ell_2)-\upsilon(\ell_1)|\le CY_\xi+\mathrm{err},\qquad
 |\sigma(\ell_2)-\sigma(\ell_1)|\le C(Y_\xi+U_\xi+h_\xi)+\mathrm{err},$$
 and the same bounds hold between any two points of the meridian. The row for $Pe$ at $\ell_i$, divided by $inJ+c_u$, reads
 $$u+A\kappa\,s_0=\frac{\mathcal R-Hh}{inJ+c_u},\qquad \mathcal R=Pe-\alpha e-(inM+c_y)y-c_dd .                 \tag{B6}$$
 Evaluating (B6) at $\ell_1$ and transporting $u$ gives, with $Q_\xi=\sup_\ell|Pe|$,
 $$\textbf{(B4)}\qquad U_\xi\le C\big(\xi^jS_\xi+\xi^jh_\xi+Y_\xi+Q_\xi\big)+\mathrm{err}_\xi .$$
 Subtracting (B6) at $\ell_2$ from (B6) at $\ell_1$, after division by $E$,
 $$A\,\sigma(\ell_1)\big(\kappa(\ell_1)-\kappa(\ell_2)\big)=\upsilon(\ell_2)-\upsilon(\ell_1)+A\kappa(\ell_2)\big(\sigma(\ell_2)-\sigma(\ell_1)\big)+O\big(Y_\xi+Q_\xi+\xi^jh_\xi\big).$$
 Since $A(\psi_0)\ne0$ and $|\kappa(\ell_1)-\kappa(\ell_2)|\ge c\,\xi^j$,
 $$\textbf{(B5)}\qquad \xi^jS_\xi\le C\big(Y_\xi+Q_\xi\big)+C\xi^j\big(Y_\xi+U_\xi+h_\xi\big)+\mathrm{err}_\xi .$$
* **(B7)** $Q_\xi\le C\big((Y_\xi+\mathrm{err}_\xi)^{1-1/m}(W_\xi+\mathrm{err}_\xi)^{1/m}+Y_\xi+\mathrm{err}_\xi\big)$ with $W_\xi=Y_\xi+U_\xi+h_\xi+S_\xi$, for any fixed $m$. This is the Landau–Kolmogorov inequality $\|f'\|\le C(\|f\|^{1-1/m}\|f^{(m)}\|^{1/m}+\|f\|)$ for $e$ along arcs of fixed length, after conjugating $P$ to $T$ by $e^{in\int\omega}$. The closed rows (B0) bound $P^me$ by $CW_\xi$ plus errors.

**Proof of Proposition B.** Take $m=2(j+1)$. Suppose $\bar S_\epsilon>F_\epsilon^{3/2}$ for some small $\epsilon$. $S$ is continuous with $S_0=0$, so there is $\xi_*\in(0,\epsilon]$ with $S_{\xi_*}=\bar S_{\xi_*}=\bar S_\epsilon=:\bar S$. Then $F_{\xi_*}^{3/2}\le F_\epsilon^{3/2}<\bar S$, so every error up to $\xi_*$ satisfies
$$
 \mathrm{err}_{\xi}\le CF_{\xi_*}^{7/4}\le CF_{\xi_*}^{1/4}\bar S\le C_N\,\xi_*^N\bar S\qquad(\xi\le\xi_*).
$$
All inequalities are now used at level $\xi_*$ for the running maxima. Their right sides are monotone, so each of (B3), (B4), (B7) holds for the running maxima as well. The errors are below any power of $\xi_*$ times $\bar S$ and are dropped.

From (B1)–(B3): $\bar h\le C(\xi_*^j\bar S+\bar U)$, $\bar Y\le C\xi_*(\bar U+\xi_*^j\bar S)$ and $\bar W\le C\bar S$.

*Bootstrap.* Suppose $\bar U\le C\xi_*^a\bar S$ with $1\le a\le j$; (B1) is the case $a=1$. Then $\bar Y\le C\xi_*^{1+a}\bar S$, and (B7) gives $\bar Q\le C\xi_*^{(1+a)(1-1/m)}\bar S\le C\xi_*^{a+1/2}\bar S$. By (B4), $\bar U\le C\xi_*^{\min(j,\,a+1/2)}\bar S$. After at most $2j$ steps $a=j$:
$$
 \bar U\le C\xi_*^j\bar S,\qquad \bar h\le C\xi_*^j\bar S,\qquad \bar Y\le C\xi_*^{j+1}\bar S,\qquad \bar Q\le C\xi_*^{j+1/2}\bar S .
$$
Now (B5) at $\xi_*$ reads $\xi_*^j\bar S\le C\xi_*^{j+1/2}\bar S$, false for small $\epsilon$. Hence $\bar S_\epsilon\le F_\epsilon^{3/2}$ for all small $\epsilon$, and (B1)–(B3) bound the other five fields by $C\bar S_\epsilon+\mathrm{err}_\epsilon$. $\square$

**Remark (linear uniqueness).** For the exact linear rows the same argument shows that a solution with zero data on the join vanishes near it. Flatness is used only to absorb fixed negative powers of $\xi$ into the quadratic errors. Killing fields solve the rows in the modes $n=0,\pm1$ with nonzero data, so $\mathcal D(\pm i)\equiv0$, and the fixed modes cannot be left to the polynomial.

**Remark (where the hypotheses enter).** $A(\psi_0)\ne0$ is the coefficient of $s_0$ in (B6). Finite $j$ enters as the order of $H$ and through Lemma 2. Closedness of the meridian enters in Lemma 2 and in (B3). At $A(\psi_0)=0$ use X155 continuation §3 instead, see §5.

## 5. Proofs of the theorems

**Theorem 2.** Suppose $F_\epsilon>0$ for arbitrarily small $\epsilon$. Write $v=K-R=aT+dN+uR$, $y=a+Lu$. The zero mode of $v$ is $o(F_\epsilon)$ (continuation §1). The modes $0<|n|<n_0$ of $y,d,u$ are $O(F_\epsilon^{3/2})$ by Proposition B. The modes $|n|\ge n_0$ sum to $O(F_\epsilon^{1+\delta/2})$ by (A2). Hence $\sup_{D_\epsilon}|v|=o(F_\epsilon)$, a contradiction. So $K=R$ for $0\le\xi\le\epsilon_1$. $\square$

**Theorem 1.** $j=1$ by Lemma 3, and the line is common. X155's proof uses nonconstant strength on the join in two places.

* *Geometry §3, l. 62*, to exclude $F_0=F_1=$ const. Here $F_0=0$ and $F_1$ is nonconstant by Lemma 2. So X155's table gives $j_{\rm X155}=1$, $G=\dot F_1$, nonconstant periodic meromorphic, and (21) holds. Equivalently use Proposition A with $\pi_0=0$.
* *Geometry §2* (first factor) does not use it. Directly: $\widehat S=-2t$ on the join.

The fixed modes (continuation §3) simplify: $g=0$ on the join, so (7) gives $k\,in\,u=0$, hence $u=0$; then (9) gives $h=U$ and the phase argument gives $hU=0$. The rest of X155 is unchanged. $\square$

## 6. Remarks

1. **Why the Carleman route stops and this one does not.** S6's estimate transports $L\cdot U$ along the binormal $L\parallel B\times\nabla\mathcal H$ and needs $L$ transverse to the tori. By Lemma 1 that transversality is $F_*$ up to a unit. The mode method reads the same quantity differently: in each azimuthal mode the row (B6) ties $u$ to $s_0=Xu$ with the factor $A\kappa\propto F_*$, and the transport of both along the closed meridian is incompatible with a nonconstant $\kappa_j$. A finite order of vanishing costs only a power of $\xi$, which flatness of $K-R$ pays.
2. **Scope.** Exactly one isodynamic torus between angular tori, $j<\infty$. Accumulating isodynamic tori, isodynamic intervals and $j=\infty$ are not covered; see [infinite.md](infinite.md).
3. **Not checked independently.** Proposition B and (A1) are new. The inputs from X155 are accepted there for general $A$ only through determinant §§1–4; (21) and geometry §§2–3 are replaced here.
