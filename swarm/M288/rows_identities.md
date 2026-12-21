# B4.5 · R: the rows R.1–R.6 as exact identities

Lane M288. Expands the algebra of sub-companion R of [B4.5.md](../M280/proofs/B4.5.md#2-the-sub-companions)
and the table R.1–R.6 of [B4.5_E1b.md §0](../M280/proofs/B4.5_E1b.md#0-inputs). The mathematics is
ACCEPTED (X186). The step lists are mine. Every displayed identity is **exact**, checked by
[rows_check.py](rows_check.py) ([transcript](rows_check.txt), 205 checks; 19 min with `--deep=3`, about 1 min with `--deep`, 10–20 s without), and agrees term by
term with the objects of the referee's [rows.py](../X186/review/rows.py). Evidence level: exact,
internally checked; not refereed, not compiled in Lean (no toolchain was reachable, §9).

**Result in one paragraph.** R.1–R.6 hold for *any* system of the form (4) whose coefficients satisfy
four short relations (K1–K4 below). No large identity is needed: the 351-term constraint, the
224-term $Pw$ and the 306-term slow identity of the first test are consequences of identities in
about 25 coefficient names, the same names as `QS.Meridian.High.Data` in 34's Lean. The inverse of
$A$ is not needed anywhere in the rows. The fast row is
$L_f=-2c^{-1}T(cfB_0)\,(\beta d+A\chi u)-4m_s\,(A\chi B_0d+Ju)$, so
$\widehat S=\tfrac12T\log(cfB_0)=\tfrac12T\log(|B_*|^2\ell^4)=2q+H/(\rho(1+\eta))$, and
$c_s=TJ+p_uJ-5m_sAH$, $c_w=TH+p_uH$. No mismatch with B4.5 was found.

## 0. Notation and layers

* **Layer A (abstract).** A commutative ring, two derivations, and coefficient *names*
  $c,\delta,B,A,H,\kappa,m,\alpha,\beta,f,p_y,p_d,p_u,\bar p,j_y,j_d,j_u,l_y,l_d,l_u$. All rows are
  derived here (§§2–4).
* **Layer K (concrete).** The values of these names in $(\rho,b,A,t,z,k,q)$, and the relations
  K1–K8 between them (§5). Derivatives of the concrete coefficients other than those fixed by the
  rules are free, as in rows.py.
* **Layer F.** (4) itself from the strain equations, by two routes (§6).

Program names: `al be ga de kap` = $\alpha\,\beta\,\gamma\,\delta\,\kappa$; `ph1..ph4, phh` = the forcing
terms $\varphi_1,\dots,\varphi_4,\varphi_h$; `ci` $=c^{-1}$; `bar` $=\bar p$; an atom printed `(X al)` is
$X\alpha$.

## 1. The setting

The hypotheses, as fields of a Lean structure. Column three says where B4.5 supplies each.

| | Hypothesis | Supplied by |
|---|---|---|
| H1 | $R$ a commutative ring; $T,X:R\to R$ additive with $T(ab)=(Ta)b+a\,Tb$, the same for $X$ | $R$ = smooth complex functions of $(\psi,m)$ on the collar; $X=\partial_\psi$, $T=a^{-1}\partial_m$ in the product chart ([B4.5 §1](../M280/proofs/B4.5.md#1-setting-and-objects)) |
| H2 | $D\in R$ with $TD=XD=0$ | $D=in$, the value of $\partial_\phi$ on the $n$-th mode; $\lambda^2=in$ |
| H3 | $P:R\to R$, $Px=Tx+\omega Dx$. Hence $P(ab)=(Ta)b+a\,Pb$: "$P$ acts as $T$ on coefficients" | mode projection: the reference coefficients are rotation-invariant ([expansions §2](../M280/proofs/B4.5_expansions.md#2-rows-r-what-is-and-is-not-routine), step 3); $P=T+\omega D=B_*/b$ |
| H4 | $XTx=TXx+\ell k\,Tx$ for all $x$ | the chart: $X\log a=-\ell k$ ([check §3](../X186/review/check.md#3-independent-metric-calculation)) |
| H5 | $\rho,b$ invertible; $T\rho=t\rho$, $X\rho=z\rho\ell$, $Tb=-(q+t)b$, $TA=0$; with $\ell=1/(b\rho)$, $L=A/b$, $\omega=L/\rho^2$, $\eta=L^2/\rho^2$ | definitions of $t,z$; $T\log\ell=q$ (check §3); $A=A(\psi)$, the flux property of $A$ (B4.1a.3); choice 1 for $\rho,b\ge c>0$ |
| H6 | $y,d,u,h\in R$ and four elements $\varphi_1,\dots,\varphi_4$ with (4a)–(4d) of §2 | sub-companion R, steps 1–3 of expansions §2, from B4.1d.5: $\varphi_1=Q\sigma+\varepsilon_1$, $\varphi_2=-\omega\sigma+\varepsilon_2$, $\varphi_3=\varepsilon_3$, $\varphi_4=f\sigma/2+\varepsilon_4$, $\varepsilon_i\in\mathfrak E^2$; or §6 from the strain system |
| H7 | $Ph=\varphi_h$ | (3): $\varphi_h=(p'/b)\sigma+\varepsilon_h$ (B4.1d.3, G.4) |
| H8 | (sources only) $Tp'=0$; $P\sigma=-\widehat C D\sigma$ | $p=p(\psi)$; S.4 (exact phase) on a component of slope $r$ |

**Consequence of H1–H4 (the bracket on everything).** For all $x\in R$,
$$XPx=PXx+\ell k\,Px+m_s\,Dx,\qquad m_s:=X\omega-\ell k\,\omega. \tag{Br}$$
Proof, one `ring` after Leibniz: $X(Tx+\omega Dx)=TXx+\ell kTx+(X\omega)Dx+\omega D\,Xx$ and
$\ell kTx=\ell k(Px-\omega Dx)$.

**Definitions.** $e:=Pd$, $s:=Xu-cB_0Dd$, $w:=Xh+A\,Xs$, $r_h:=A\,Xh$.

**What is not assumed.** $A$ invertible (J1.3) is not needed for any row: rows.py solves
$Xh=r_h/A$, $Xs=(w-r_h/A)/A$, but $Xh$, $Xs$ enter the constraint only as $H(Xh+AXs)=Hw$ and $Pw$
only as $p_u\,w+(\dots)r_h-p_uXh$ with $p_uXh=\bar p\,r_h$, $\bar p=2At/(b^2\rho^2)$ (K3). No relation
between the derivatives of $k,q,t,z,b,A$ beyond H5 is used; in particular no equilibrium equation
and no commutation of $T$ and $X$ on coefficients. $1+\eta$ invertible is needed only to *write*
$\widehat S$; $2$ invertible only for $Q=-(1+\eta)/2$ and $f\sigma/2$.

**Conventions checked against B4.5** (the brief's risk): $e=Pd$, that is $Td=e-\omega Dd$;
$s=Xu-cB_0Dd$ ([rotation §1](../X186/rotation.md#1-the-rows)); the strain system has the signs of
[proof (1)](../X186/proof.md#2-the-rotational-jet-and-the-departure):
$(\mathcal L_vg)(B,\cdot)=-h_a\,d\Psi-\sigma_a\alpha_B$, $\operatorname{div}v=-\sigma_a$, which in the
frame is route 2 of §6 and gives the same four rows as the chart; rows.py imposes $TA=Tp'=0$
(flux functions), $TD=XD=0$, and nothing else on the coefficients. **No mismatch.**

## 2. Layer A: the rows with forcing

Names and abbreviations (those of `Data` in
[ZeroJoinHighSystem.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighSystem.lean)):
$$\gamma=AHc,\quad J=\beta f/c,\quad M=-(m+j_uB)/c,\quad I=\delta B,\quad U_1=fp_d+m,\quad U_2=Tf+fp_u,$$
$$V_1=Bj_u+p_df-m,\quad C_d=Bj_d-T(cB)+p_ucB,\quad C_Y=-T(fB)-U_2B,\quad C_E=Mc-U_1-m,\quad
\Delta=\beta J-\gamma^2B.$$

**Hypotheses of layer A.** (Br) with $\kappa,m$ in place of $\ell k,m_s$; $TA=0$; $TD=XD=0$; and
$$\text{(inv) } c\,c^{-1}=1,\qquad\text{(jd) } Tc=-j_d,\qquad\text{(defect) } T\delta=\alpha\delta-cH,\qquad
\text{(bar) } p_u=A\,\bar p;$$
$$\begin{aligned}
Py&=\alpha y+\beta d+\gamma u+\varphi_1, & Pu&=BDy+p_yy+p_dd+p_uu+\varphi_2, &&(4a,b)\\
Xy&=ce+\delta h+j_yy+j_dd+j_uu+\varphi_3, & Xd&=fDu+l_yy+l_dd+l_uu+\varphi_4, &&(4c,d)\\
Pd&=e,\qquad Xu=s+cBDd, & Ph&=\varphi_h,\qquad w=Xh+A\,Xs,\quad r=A\,Xh.
\end{aligned}$$

**A1 ($Pe$).**
$$c\,Pe=\beta fDu+\gamma(s+cBDd)-(m+j_uB)Dy+\alpha ce+cHh+\epsilon_yy+\epsilon_dd+\epsilon_uu+S_e,$$
$$\epsilon_y=X\alpha+\beta l_y-Tj_y-j_up_y-\kappa\alpha,\qquad
\epsilon_d=X\beta+\alpha j_d+\beta l_d-j_y\beta-Tj_d-j_up_d-\kappa\beta,$$
$$\epsilon_u=X\gamma+\alpha j_u+\beta l_u-j_y\gamma-Tj_u-j_up_u-\kappa\gamma,\qquad
S_e=X\varphi_1-(j_y+\kappa)\varphi_1-j_u\varphi_2+\alpha\varphi_3-P\varphi_3+\beta\varphi_4-\delta\varphi_h .$$
So $Pe=\sum_xa_xx+S_e/c$ with
$a_y=MD+\epsilon_y/c$, $a_d=\gamma BD+\epsilon_d/c$, $a_u=JD+\epsilon_u/c$, $a_e=\alpha$, $a_s=AH$, $a_h=H$.

Steps. (1) $\mathsf h$: (Br) at $x=y$, with (4a), (4c) inserted and Leibniz applied:
$X\alpha\,y+\alpha Xy+X\beta\,d+\beta Xd+X\gamma\,u+\gamma Xu+X\varphi_1
=(Tc)e+c\,Pe+(T\delta)h+\delta Ph+Tj_y\,y+j_yPy+Tj_d\,d+j_dPd+Tj_u\,u+j_uPu+P\varphi_3+\kappa(\alpha y+\beta d+\gamma u+\varphi_1)+mDy$,
with $Tc$, $T\delta$ replaced by (jd), (defect). (2) The statement is
`linear_combination (-1)*h + α*Xy + β*Xd + γ*Xu - jy*Py - ju*Pu - jd*Pd - δ*Ph`.
(3) $Pe$: `linear_combination ci*cPe + (-(P e) + H*h + α*e + A*H*s + A*(X H)*u + H*(X A)*u - A*H*jy*u - A*H*κ*u + A*B*D*H*c*d)*inv`.

**A2 ($Xe$).**
$$Xe=fBD^2y+D\big((fp_y+l_uB)y+U_1d+U_2u\big)+\nu_yy+\nu_dd+\nu_uu+(l_d+\kappa)e+S_x,$$
$$\nu_y=Tl_y+l_y\alpha+l_up_y,\quad\nu_d=Tl_d+l_y\beta+l_up_d,\quad\nu_u=Tl_u+l_y\gamma+l_up_u,\quad
S_x=fD\varphi_2+l_y\varphi_1+l_u\varphi_2+P\varphi_4 .$$
Write $Xe=\sum_xb_xx+S_x$: $b_y=fBD^2+(fp_y+l_uB)D+\nu_y$, $b_d=U_1D+\nu_d$, $b_u=U_2D+\nu_u$,
$b_e=l_d+\kappa$.
Steps. (1) $\mathsf h$: (Br) at $x=d$ with $Pd=e$ and (4d) inserted, Leibniz:
$Xe=T(fD)u+fD\,Pu+Tl_y\,y+l_yPy+Tl_d\,d+l_dPd+Tl_u\,u+l_uPu+P\varphi_4+\kappa e+mDd$.
(2) `linear_combination h + ly*Py + (lu + D*f)*Pu + ld*Pd`.

**A3 ($Ps$).**
$$Ps=D\big(Y_sy+C_dd+V_1u+Ih\big)+\varsigma_yy+\varsigma_dd+\varsigma_uu+p_yc\,e+p_us+p_y\delta h+S_s,$$
$$Y_s=Bj_y+XB-\kappa B,\qquad \varsigma_x=Xp_x+p_yj_x+p_dl_x-\kappa p_x\ (x=y,d,u),\qquad
S_s=(BD+p_y)\varphi_3+p_d\varphi_4+X\varphi_2-\kappa\varphi_2 .$$
Write $Ps=\sum_xa^s_xx+S_s$: $a^s_y=Y_sD+\varsigma_y$, $a^s_d=C_dD+\varsigma_d$, $a^s_u=V_1D+\varsigma_u$,
$a^s_e=p_yc$, $a^s_s=p_u$, $a^s_h=ID+p_y\delta$. There is no $De$ term: $BD\,ce$ from $X(Pu)$ cancels
$cBD\,e$ from $P(cBDd)$. This is why the $s$ row of $M_1$ is zero.
Steps. (1) $\mathsf h$: (Br) at $x=u$ with (4b) and $Xu=s+cBDd$ inserted, Leibniz (the left side
is $X$ of (4b), the right side contains $Ps+T(cBD)d+cBD\,Pd$).
(2) `linear_combination (-1)*h + (py + B*D)*Xy + pd*Xd + pu*Xu - B*D*c*Pd`.

**A4 (the constraint (6)).**
$$0=X(Pe)-P(Xe)-\kappa Pe-mDe\;=\;Hw+k_yy+k_dd+k_uu+k_ee+k_ss+k_hh+S_0, \tag{6}$$
$$\begin{aligned}
k_y&=Xa_y-Tb_y+a_yj_y+a_dl_y-b_u(BD+p_y)-(b_e+\kappa)a_y,\\
k_d&=Xa_d-Tb_d+a_yj_d+a_dl_d+a_ucBD+\alpha b_d-b_y\beta-b_up_d-(b_e+\kappa)a_d,\\
k_u&=Xa_u-Tb_u+a_yj_u+a_d(fD+l_u)+\alpha b_u-b_y\gamma-b_up_u-(b_e+\kappa)a_u,\\
k_e&=X\alpha-Tb_e+a_yc-b_d-\kappa\alpha-mD,\\
k_s&=Xa_s+a_u-(b_e+\kappa)a_s,\qquad k_h=Xa_h+a_y\delta-(b_e+\kappa)a_h,\\
S_0&=X(S_e/c)-PS_x+a_y\varphi_3+a_d\varphi_4+\alpha S_x-b_y\varphi_1-b_u\varphi_2-(b_e+\kappa)S_e/c .
\end{aligned}$$
($X$, $T$ act on the $D$-polynomials $a_x$, $b_x$ coefficientwise.) There is **no $r$** in (6), and
$Xh$, $Xs$ enter only through $a_hXh+a_sXs=H(Xh+AXs)=Hw$. The coefficient of each power of $D$ in each
$k_x$ is printed in the transcript (`k_y[D^0]`, …); the top ones are in §3.
Steps. (1) $\mathsf h$: (Br) at $x=e$ with A1 (form $Pe=\dots$) and A2 inserted, Leibniz, with
$X(c^{-1})=-c^{-2}Xc$. (2) `linear_combination h + (κ + ld)*Pe - α*Xe + μ₁*Xy + μ₂*Xd + μ₃*Xu + μ₄*Py + μ₅*Pu + μ₆*Pd + H*w_def + Q*inv`
with the explicit multipliers of the transcript (line `constraint`; $\mu_1=-a_y$, $\mu_2=-a_d$,
$\mu_3=-a_u$, $\mu_4=b_y$, $\mu_5=b_u$, $\mu_6=b_d$ up to the placement of $c^{-1}$, and $Q$ a
13-term multiplier of $cc^{-1}=1$).

**A5 ($Pr$, $Pw$).**
$$Pr=-AmDh+A\,(X\varphi_h-\kappa\varphi_h),$$
$$Pw=p_uw+(ID+p_y\delta-\bar p)\,r-mDh+A\sum_{x\in\{y,d,u,e,s,h\}}w_xx+S_w,$$
$$\begin{aligned}
w_y&=Xa^s_y+a^s_yj_y+a^s_dl_y+a^s_eb_y-\kappa a^s_y, &
w_d&=Xa^s_d+a^s_yj_d+a^s_dl_d+a^s_ucBD+a^s_eb_d-\kappa a^s_d,\\
w_u&=Xa^s_u+a^s_yj_u+a^s_d(fD+l_u)+a^s_eb_u-\kappa a^s_u, &
w_e&=Xa^s_e+a^s_yc+a^s_eb_e-\kappa a^s_e,\\
w_s&=Xp_u+a^s_u-\kappa p_u-mD, &
w_h&=Xa^s_h+a^s_y\delta-\kappa a^s_h,
\end{aligned}$$
$$S_w=X\varphi_h-\kappa\varphi_h+A\big(XS_s-\kappa S_s+a^s_y\varphi_3+a^s_d\varphi_4+a^s_eS_x\big).$$
The coefficient of $w$ in $Pw$ is exactly $p_u$; no other transport contains $w$.
Steps. (1) $\mathsf{hPr}$: $Pr=A\,P(Xh)$ and $\mathsf{hPw}$: $Pw=P(Xh)+A\,P(Xs)$ (apply $P$ to the
definitions, $TA=0$). (2) $\mathsf{hh}$: (Br) at $h$ with $Ph=\varphi_h$; $\mathsf{hs}$: (Br) at $s$ with
A3 inserted, Leibniz. (3) $Pr$: `linear_combination hPr - A*hh`. (4) $Pw$:
`linear_combination hPw - hh - A*hs + (A*c*py)*Xe + (A*as_y)*Xy + (A*as_d)*Xd + (A*as_u)*Xu - pu*w_def + (bar - δ*py - B*D*δ)*r_def - (X h)*bar`,
the last hypothesis being (bar): $p_u=A\bar p$.

All five certificates are checked by the program as polynomial identities in the atoms
(`LAYER L`), with $c^{-1}$ an independent symbol.

## 3. Weights: R.1–R.5 exactly

Give $(y,d,u,e,s,h,w,r)$ the weights $(0,1,1,2,3,1,5,3)$ and $D$ the weight $2$. A **row** is
$\mathcal R=\sum_xc_x(D)\,x$ with $c_x=\sum_ic_{x,i}D^i$, $c_{x,i}$ free of $D$. Its **part of weight
$j$** is the linear form $\mathcal R^{[j]}(\hat x)=\sum_{2i+\mathrm{wt}(x)=j}c_{x,i}\,\hat x$. With
$x=\lambda^{\mathrm{wt}(x)}\hat x$, $D=\lambda^2$: $\mathcal R=\sum_j\lambda^j\mathcal R^{[j]}(\hat x)$,
exactly. "Bounded uniformly in $n$" means: the $c_{x,i}$ do not contain $D$. Sources are put to zero
in this section; with sources, add the forcing terms of §2.

**R.1 (exact).** For the scaled $U=(\hat y,\hat d,\hat u,\hat e,\hat s,\hat h)$:
$$PU=\big(\lambda M_1+M_0+\lambda^{-1}M_{-1}+\lambda^{-2}M_{-2}+\lambda^{-3}M_{-3}\big)U,$$
all five matrices free of $D$ and of $w,r$, with rows (linear forms in $U$):

| row | $M_1$ | $M_0$ | $M_{-1}$ | $M_{-2}$ | $M_{-3}$ |
|---|---|---|---|---|---|
| $y$ | $\beta d+\gamma u$ | $\alpha y$ | | | |
| $d$ | $e$ | | | | |
| $u$ | $By$ | $p_dd+p_uu$ | $p_yy$ | | |
| $e$ | $\gamma Bd+Ju+AHs$ | $My+\alpha e$ | $c^{-1}(\epsilon_dd+\epsilon_uu)+Hh$ | $c^{-1}\epsilon_yy$ | |
| $s$ | | $C_dd+V_1u+p_us+Ih$ | $Y_sy+p_yc\,e$ | $\varsigma_dd+\varsigma_uu+p_y\delta h$ | $\varsigma_yy$ |
| $h$ | | | | | |

So E1b's "$\Lambda^{-1}M_-$" is $\lambda^{-1}M_{-1}+\lambda^{-2}M_{-2}+\lambda^{-3}M_{-3}$, and
$\|M_-\|\le\|M_{-1}\|+\Lambda^{-1}\|M_{-2}\|+\Lambda^{-2}\|M_{-3}\|$.

**R.2.** The column $M_1$ above; $\gamma=A\chi$ in B4.5's letters.

**R.3 (exact).** $P\hat w=p_u\hat w+\sum_{j=0}^{5}\lambda^{-j}m_W^{(j)}(U,\hat r)$, no positive power of
$\lambda$, all $m_W^{(j)}$ free of $D$ and of $w$:
$$m_W^{(0)}=I\hat r+A\big(C_df\,\hat u+V_1cB\,\hat d+(V_1-m)\hat s\big),\qquad
m_W^{(1)}=A\big(cY_s\,\hat e+Bcfp_y\,\hat y\big),$$
and in general $m_W^{(j)}=\sum_{2i+\mathrm{wt}(x)=5-j}A\,w_{x,i}\hat x$ plus the $r$ and $h$ terms
$(p_y\delta-\bar p)\hat r-m\hat h$ at $j=2$ (transcript: `(P W) [lam^-j]`, `w_x[D^i]`). Also
$P\hat r=-Am\,\hat h$. The $\lambda^6$ term that rows.py's bound allows is absent for a structural
reason: the $s$ row of $M_1$ is zero.

**R.4 (exact).** $(6)=\lambda^5\big(C_5+\lambda^{-1}C_4+\lambda^{-2}C_3+\lambda^{-3}C_2+\lambda^{-4}C_1+\lambda^{-5}C_0\big)(U,\hat w)$,
all $C_j$ free of $D$ and of $r$,
$$C_5=J\hat s+H\hat w,\qquad C_4=C_Y\,\hat y+C_E\,\hat e,$$
$C_3=k_{d,1}\hat d+k_{u,1}\hat u+k_{s,0}\hat s+k_{h,1}\hat h$, $C_2=k_{y,1}\hat y+k_{e,0}\hat e$,
$C_1=k_{d,0}\hat d+k_{u,0}\hat u+k_{h,0}\hat h$, $C_0=k_{y,0}\hat y$ (transcript). The identities
behind the top weights: $k_{d,2}=JcB-fB\beta=0$ and $k_{u,2}=\gamma Bf-fB\gamma=0$ (weight $5$ on
$d,u$ cancels by $Jc=\beta f$); $k_{y,2}=-T(fB)-U_2B=C_Y$; $k_{e,1}=Mc-U_1-m=C_E$; $k_{s,1}=J$.
E1b's "$\Lambda^{-1}C_-$" is $\sum_{j\ge1}\lambda^{-j}C_{5-j}$.

**R.5.** $C_5\circ M_1=0$, because $M_1$ has zero $s$ row and zero $w$ row.

**Pivots (E1a step 2, E2b lines 34, 145, 212).** The coefficient of $u$ in $Pe$ is $JD+\epsilon_u/c$;
the coefficient of the unscaled $s$ in (6) is $JD+\epsilon_u/c+X(AH)-(l_d+2\kappa)AH$. Both remainders
are free of $D$ ("real").

**Lemma G (grading).** Extend $M_k$ to the eight variables by the rows of $\hat w$ ($p_u\hat w+m_W^{(0)}$ in
$M_0$, $m_W^{(j)}$ in $M_{-j}$) and of $\hat r$ ($-Am\hat h$ in $M_0$). For every row $\mathcal R$,
$$(P\mathcal R)^{[j]}=T\mathcal R^{[j]}+\sum_{k=-5}^{1}\mathcal R^{[j-k]}\circ M_k .$$
Proof: $P(c\,D^ix)=(Tc)D^ix+c\,D^iPx$ and the definition of the $M_k$. $\square$
Consequences, with $\mathsf R_0=(6)$, $\mathsf R_{i+1}=P\mathsf R_i$:
1. $\mathsf R_i$ has weight $\le d_i$, $(d_i)_{i\ge0}=(5,5,6,7,8,9,10,\dots)$: $\mathsf R_1^{[6]}=C_5\circ M_1=0$,
   and each later step raises the weight by at most one.
2. $\mathsf R_{i+1}^{[d_i+1]}=\mathsf R_i^{[d_i]}\circ M_1$ for $i\ge1$ (E1b: $\mathbf m_{i+1}=\mathbf m_iM_1$).
3. The coefficient of the unscaled $w$ in $\mathsf R_i$ is $(T+p_u)^iH$ (only $Pw$ contains $w$, with
   coefficient $p_u$).

**Steps for R.1–R.5 in Lean.** $\lambda$ is a constant ($T\lambda=X\lambda=0$, $\lambda^2=D$) and
$x=\lambda^{\mathrm{wt}(x)}\hat x$. Then $P\hat x$ is $\lambda^{-\mathrm{wt}(x)}$ times the row of §2, and each
line of the table of R.1, of R.3 and of R.4 is the statement
"$\lambda^{\mathrm{wt}}\cdot(\text{table row})=\text{row of §2 after substitution}$": one `ring` per row
(to avoid $\lambda^{-1}$, multiply through by $\lambda^3$, resp. $\lambda^5$; or use 34's $h=\lambda^{-1}$
with `h_cancel`). The cancellations that are not mere bookkeeping are four: no $De$ in $Ps$ (A3);
$k_{d,2}=0$ and $k_{u,2}=0$ in (6) (by $Jc=\beta f$); no $r$ in (6); $p_uXh=\bar p\,r$ in $Pw$.
Lemma G in general is not needed for E1b's use: for row $1$ it is the theorem `first` of 34 —
apply $P$ to (6) written as $C_5+\lambda^{-1}C_4+\lambda^{-2}\mathrm{rem}=0$, rewrite with $Ps$, $Pw$, $Py$,
$Pe$, one `ring`; rows $2$–$6$ repeat this with the class statement "$P$ maps bounded combinations to
$\lambda\,\cdot$ bounded ones" (`stable`).

**Row orders, reconciled.** B4.5.md R lists $d_0,\dots,d_6=(5,5,6,7,8,9,10)$: seven rows, because
sub-companion O solves rows $0$–$5$ and inserts in row $6$. E1b lists the first six, the rows E1
reads. Both are item 1 of Lemma G. (The same answer came from M280's referee during this lane.)

## 4. R.6 and the slow factor, structurally

By Lemma G, the weight-five part of $P(6)$ is
$$L=TC_5+C_5\circ M_0+C_4\circ M_1
=(TJ)\hat s+J\,(C_d\hat d+V_1\hat u+p_u\hat s+I\hat h)+(TH)\hat w+H\,(p_u\hat w+m_W^{(0)})
+C_Y(\beta\hat d+\gamma\hat u)+C_E(\gamma B\hat d+J\hat u+AH\hat s).$$
It has no $\hat y$, $\hat e$ component, because $C_4$ lives on $(\hat y,\hat e)$ only. Collecting:
$$L=L_f(\hat d,\hat u)+c_s\hat s+JI\,\hat h+c_w\hat w+HI\,\hat r,$$
$$\boxed{L_f=S_1\,(\beta\hat d+\gamma\hat u)+(V_1+C_E)\,(\gamma B\hat d+J\hat u)},\qquad
S_1:=fC_d/c+C_Y,$$
$$c_s=TJ+p_uJ+AH(V_1+C_E-m),\qquad c_w=TH+p_uH .$$
(Use $HA\,V_1cB=\gamma BV_1$, $HA\,C_df=\gamma fC_d/c$, $J=\beta f/c$.) Two identities of layer A:

* **(F2)** $V_1+C_E=-4m$. One `ring` from the definitions.
* **(F1)** $S_1=2fBj_d/c-2T(fB)=-2\,c^{-1}T(cfB)$. One `ring` after Leibniz, using (jd).

Hence $L_f=S_1\varphi_1-4m\,\varphi_2$ with E1b's forms $\varphi_1=(\beta,\gamma)$, $\varphi_2=(\gamma B,J)$,
and $c_s=TJ+p_uJ-5mAH$. With (K8) of §5, $S_1=-4fB_0\widehat S$: this is R.6's formula
$L_f=-4\{fB_0\widehat S(\beta d+A\chi u)+m_s(A\chi B_0d+Ju)\}$.

**Slow factor.** The vector $(\hat d,\hat u,\hat s)=(A\gamma H,-A\beta H,\Delta)$, $\hat y=\hat e=0$, is in
$\ker M_1$ (it is $\Delta$ times E1b's $d=A^2\chi Hs/\Delta$, $u=-A\beta Hs/\Delta$). On it
$L_f=AH\big(S_1(\beta\gamma-\gamma\beta)-4m(\gamma^2B-J\beta)\big)=4mAH\Delta$, so
$$L\big|_{\ker M_1,\ \hat h=\hat r=0}=\big(TJ+p_uJ-mAH\big)\hat s+\big(TH+p_uH\big)\hat w ,$$
and with $\hat s=-(H/J)\hat w$ (row $0$):
$$L=\Big(TH-\frac HJTJ+\frac{AmH^2}{J}\Big)\hat w=J\Big(T\frac HJ+Am\frac{H^2}{J^2}\Big)\hat w=JI\,\mathcal G\,\hat w,\qquad
\mathcal G=\big(T(H/J)+Am_s(H/J)^2\big)/I' .$$
This is E1b Step 11 and the last display of
[check §3](../X186/review/check.md#3-independent-metric-calculation). The $306$-term identity of
rows.py ($J\Delta c_w-H\,L(\text{null})=\Delta(J\,TH-H\,TJ+AmH^2)$) is this line. It needs only
$\gamma=AHc$ and $Jc=\beta f$.

In a Lean file, with $J:=c^{-1}\beta f$, $M:=c^{-1}(-m-j_uB)$ and $c^{-1}$ a field, (F2), (F1), the two
coefficients of $L_f$, $c_s$ and the null identity each close by `linear_combination Q*inv` with the
multipliers $Q$ of the transcript (lines `F2`, `F1`, `L_d`, `L_u`, `c_s`, `null`); for example (F2) is
`linear_combination (-m - B*ju)*inv`.

**E1b Steps 2–3.** $\det(\varphi_1,\varphi_2)=\beta J-\gamma^2B=\Delta$. For $\mathbf r=(0,r_d,r_u,0)$ and
$M_f$ the block of $M_1$ on $(y,d,u,e)$: $\mathbf rM_f=(Br_u,0,0,r_d)$,
$\mathbf rM_f^2=(0,\mathbf rN_2,0)$, $N_2=\begin{pmatrix}\gamma B&J\\B\beta&\gamma B\end{pmatrix}$,
$\det N_2=-B\Delta$, $q(\mathbf r):=\det(\mathbf r,\mathbf rN_2)=Jr_d^2-B\beta r_u^2$. With K5:
$=\beta\big((1+\eta)r_d^2+\rho^{-2}r_u^2\big)$. Step 4: the $4\times4$ matrix with rows
$\mathbf rM_f^i$, $1\le i\le4$, has determinant $B\,q(\mathbf r)\,q(\mathbf rN_2)$ (the block on $(y,e)$
is $-B\,q(\mathbf r)$, the block on $(d,u)$ is $q(\mathbf rN_2)$). Each is one `ring`.

## 5. Layer K: the concrete coefficients

With $\ell=1/(b\rho)$, $L=A/b$, $\omega=A/(b\rho^2)$, $\eta=A^2/(b^2\rho^2)$, $g=-q-t$:

| name | value | name | value |
|---|---|---|---|
| $c$ | $-\ell$ | $\delta$ | $-1/b=c\rho$ |
| $B=B_0$ | $-\rho^{-2}$ | $H$ | $\rho(g-\eta t)=-\rho(q+(1+\eta)t)$ |
| $\kappa$ | $\ell k$ | $m=m_s$ | $X\omega-\ell k\omega$ |
| $\alpha$ | $-\eta t$ | $\beta$ | $k-\eta z$ |
| $f$ | $c(1+\eta)$ | $\bar p$ | $2At/(b^2\rho^2)$ |
| $(p_y,p_d,p_u)$ | $(-2\omega t,-2\omega z,2\eta t)$ | $(j_y,j_d,j_u)$ | $(-\ell k,\ \ell q,\ XL+\ell kL)$ |
| $(l_y,l_d,l_u)$ | $\ell\big(-(q+(1+\eta)t),-(1+\eta)z,(q+(1+\eta)t)L\big)$ | $\chi$ | $cH$ |

Forcings: $\varphi_1=Q\sigma$, $Q=-(1+\eta)/2$; $\varphi_2=-\omega\sigma$; $\varphi_3=0$;
$\varphi_4=f\sigma/2$; $\varphi_h=(p'/b)\sigma$ (plus the remainders of H6, H7).

Relations, each one `ring`/`field_simp` after the rules H5 ($Tc$, $T\delta$ are computed from
$T\rho=t\rho$, $Tb=gb$):

| | Relation | Used for |
|---|---|---|
| K1 | $Tc=-j_d$ (that is $T\ell=q\ell$) | $a_e=\alpha$; (F1) |
| K2 | $\alpha\delta-T\delta=cH$ | $a_h=H$ |
| K3 | $p_u=A\bar p$ | $Pw$ without $A^{-1}$ |
| K4 | $TA=0$ | $Pw$, $Pr$ |
| K5 | $\gamma=A\chi$, $J=(1+\eta)\beta$, $I=1/(b\rho^2)=I'$, $\Delta=(1+\eta)\beta^2+A^2\chi^2\rho^{-2}$, $fB_0=(1+\eta)/(b\rho^3)$ | dictionary to E1b §0 |
| K6 | $j_y+\kappa=0$ | $S_e$ has no undifferentiated $\varphi_1$ |
| K7 | $cfB_0=-(1+\eta)/(b^2\rho^4)=-|B_*|^2\ell^4$ | meaning of $\widehat S$ |
| K8 | $(1+\eta)\,T(cfB_0)=2cfB_0\,\big((q-t)(1+\eta)+\eta q\big)$, i.e. $S_1=-4fB_0\widehat S$, $\widehat S=q-t+\dfrac{\eta q}{1+\eta}=\tfrac12T\log(cfB_0)=2q+\dfrac{H}{\rho(1+\eta)}$ | R.6; E1b Step 6 |

By K8, on $S_0$ (where $H=0$) $\widehat S=2q=-2(1+\eta)t$, as in E1b Step 6, without a separate
computation. The concrete values of $J,M,U_1,U_2,V_1,C_d,C_Y,C_E,Y_s$, $\epsilon_x,\nu_x,\varsigma_x$,
$c_s$, $c_w$ as products over the monomial denominator $\rho^ib^j$ are in the transcript
("concrete values of the derived coefficients"). For instance
$M=-2A(k+z)/(b\rho^2)$, $C_d=2\big((1+\eta)t-q\big)/(b\rho^3)$, $Y_s=2(k+z)/(b\rho^3)$,
$C_Y=-2\big(A^4t+3A^2b^2\rho^2q+b^4\rho^4(q-t)\big)/(b^5\rho^7)$.

**Sources (15), (16)** (with K6 and the forcings above; $\widehat C$ any element with
$P\sigma=-\widehat CD\sigma$; printed `C`):
$$\text{in }Pe:\ \tfrac Qc X\sigma+o_e\sigma,\qquad\text{in }Xe:\ -f(\omega+\tfrac{\widehat C}2)D\sigma+o_x\sigma,\qquad
\text{in }Ps:\ -\omega X\sigma+o_s\sigma,$$
with $o_e,o_x,o_s$ free of $D$ and of $\widehat C$ (so "$O_1$" in the $Ps$ term of (15) is in fact
$O_0$):
$$o_e=\tfrac1c\big(XQ+j_u\omega+\tfrac12\beta f-\delta p'/b\big),\qquad
o_x=l_yQ-l_u\omega+\tfrac12Tf,\qquad o_s=\tfrac12p_df-m_s .$$
$$\text{in (6)}:\ \tfrac Qc\big(X^2\sigma+g_cD^2\sigma\big)+o_1X\sigma+(o_{01}D+o_{00})\sigma,\qquad
g_c=c^2\big(\rho^{-2}+(\omega+\widehat C)^2\big),$$
$o_1$ free of $D,\widehat C,T\widehat C,X\widehat C$; $o_{01},o_{00}$ of total degree $\le1$ in
$(\widehat C,T\widehat C,X\widehat C)$; explicit in the transcript. The $D^2\sigma$ coefficient is
$-fB_0Q-f(\omega+\widehat C/2)\widehat C=(Q/c)g_c$. In $Pw$ the source has $X^2\sigma,X\sigma,\sigma$.

## 6. Layer F: (4) from the strain equations

**Route 1 (chart, as rows.py).** Coordinates $(m,\phi,\psi)$, $\partial_m=aT$, $\partial_\phi=D$,
$\partial_\psi=X$, $G_0=\operatorname{diag}(a^2,\rho^2,\ell^2)$, $v^i=((y-Lu)/a,u,d/\ell)$,
$P^i=(1/a,\omega,0)$, $Xa=-\ell ka$, $E=v^j\partial_jG_0+G_0\partial v+(\partial v)^tG_0$.
Let $E_1,E_2,E_3$ be the components of $(E+\sigma G_0)P+(h/b)\,d\psi$ and
$E_4=\tfrac12\operatorname{tr}(G_0^{-1}E)+\sigma$ (printed in the transcript; 8, 7, 8, 11 terms). Then,
with $[\,\cdot\,]$ the right sides of (4) at the values of §5:
$$Ty+\omega Dy-[4a]=\tfrac1{2a}E_1+\tfrac\omega2E_2,\qquad Tu+\omega Du-[4b]=\rho^{-2}E_2,$$
$$Xy-[4c]=E_3,\qquad Xd-[4d]=-\tfrac{\ell}{2a}E_1+\tfrac{\ell\omega}2E_2+\ell E_4 .$$
Four `linear_combination`s. So $E_1=\dots=E_4=0$ gives (4), and $E_i=\varepsilon_i'$ gives (4) with
$\varepsilon=$ these combinations of the $\varepsilon'$.

**Route 2 (frame, independent of the chart).** Orthonormal frame $E_1=T$, $E_2=N_\perp$,
$E_3=R/\rho$, with $\nabla_TT=kN_\perp$, $\nabla_{N_\perp}T=qN_\perp$, $\nabla_{E_3}T=tE_3$,
$\nabla_{E_3}N_\perp=zE_3$; $v=a_TT+dN_\perp+\rho u\,E_3$, $a_T=y-Lu$, $N_\perp=X/\ell$. The four
equations $\operatorname{div}v=-\sigma$, $(\mathcal L_vg)(P,E_j)=-h\rho\,\delta_{j2}-\sigma\langle P,E_j\rangle$,
$P=E_1+\omega\rho E_3$, solved for $(Ty,Tu,Xy,Xd)$, give the same four rows (program, `route 2`).
Inputs: $T\rho=t\rho$, $N_\perp\rho=z\rho$, $Tb=-(q+t)b$, $TA=0$. This route does not use $a$, $G_0$
or $Xa=-\ell ka$.

Not in scope (brief): the analytic passage from B4.1d.5 to these equations with error classes.

## 7. The remaining algebraic inputs

* **(5).** A1 and A2: $Pe=JDu+MDy+H(h+As_0)+\alpha e+[Y_3]$ with $s_0=s+cB_0Dd$ and
  $[Y_3]=c^{-1}(\epsilon_yy+\epsilon_dd+\epsilon_uu)$; $Xe=fB_0D^2y+[DY_3]+((j_*)_d+\ell k)e+[Y_3]$.
* **$D$-degrees of the transverse rows (E1a step 4).** On $(y,d,u,e,Pe)$, with $Pe$ kept as a datum in
  $X(Pe)=P(Xe)+\kappa Pe+mDe$: $Xy$: $(0,0,0,0,-)$; $Xd$: $(0,0,1,-,-)$; $Xe$: $(2,1,1,0,-)$;
  $X(Pe)$: $(2,2,2,1,0)$. Read off (4c), (4d), A2, and $P$ of A2 (program: equal to the stated bounds).
* **$c_u$ at the join (check §8).** $\epsilon_u=X\gamma+\alpha j_u+\beta l_u-j_y\gamma-Tj_u-j_up_u-\kappa\gamma$;
  where $\gamma$ and $l_u$ have zero jet and $\alpha=-g$, $p_u=2g$, this is $-3gj_u-Tj_u$, as stated
  there.
* **E2b Step 3.** $p_u-2T\log b=-2H/\rho$ and $Jc/Q=2\beta/(b\rho)$, identically (program, layer K).
* **The reduced rows of sub-companion O.** Dropping $Hw$ from (6) before iterating leaves rows on the
  six variables $U$ with $A_0=\lambda^5(J\mathbf e_s+\lambda^{-1}C_4+\dots)$. Lemma G with the $6\times6$
  matrices of R.1 gives the orders $(5,5,6,7,8,9,10)$ for $A_0,\dots,A_6$, because $\mathbf e_sM_1=0$.
* **Lemma G, checked by brute force on rows 1–3.** With `--deep=3` the program forms
  $\mathsf R_1=P(6)$ (1,353 terms), $\mathsf R_2=P\mathsf R_1$ (5,447 terms) and
  $\mathsf R_3=P\mathsf R_2$ (24,142 terms) in layer A, in full, and checks: $\mathsf R_2$ has weight
  $\le6$ and $\mathsf R_2^{[6]}=L\circ M_1$; $\mathsf R_3$ has weight $\le7$ and
  $\mathsf R_3^{[7]}=L\circ M_1^2$. Row 4 was not reached in 45 minutes (row 3 takes 13–17 min);
  rows 4–6 rest on the two-line proof of Lemma G.
* **The count $j_1$.** Orders of derivatives of the forcings (number of $T,X,P$ applied; program):
  $Pe$: 1; $Xe$: 1; $Ps$: 1; (6): 2; $Pw$: 2; $Pr$: 1. Each $P$ adds at most one. So $\mathsf R_i$
  contains derivatives of $\sigma_n$ of order $\le2+i$: **order $\le7$ in rows $0$–$5$**
  ($j_1=7$, as B4.5.md E1 and E1b §5 say), and $\le8$ in row $6$, which only sub-companion O reads. With (3) substituted for $Ph$ and A5 for $Pr$, $h_n$ enters only as $h$, $r_h=AXh$ and $w$:
  order $\le1$ (E1b §5 says $\le6$, a safe overcount). The remainders $\varepsilon_i$ of H6 enter with
  the same orders and with coefficients polynomial in $D$ of degree $\le2+i$.

## 8. Dictionary

**To E1b's table.** R.1 = §3 R.1 with $M_0$, $M_-$ explicit. R.2 = column $M_1$. R.3 = §3 R.3
($m_W=\sum_j\lambda^{-j}m_W^{(j)}$; the $r_h$ term is $I'\hat r+\dots$). R.4 = §3 R.4
($C_-=\sum_{j\ge1}\lambda^{1-j}C_{5-j}$ up to the unit $\Lambda/\lambda$). R.5 = §3 R.5. R.6 = §4 with
$c_s=TJ+p_uJ-5m_sAH$, $c_w=TH+p_uH$, and the extra term $HI'\hat r$ (in $\mathcal E$).

**To 34's Lean.** `Data`, `Identities` (`inv`, `jd`, `defect`, `bar`), `Frame.comm`, `Rows`
(`Dy,Dd,Du,Vd,Vy,Vu,DH,w,r,ta`) of
[ZeroJoinHighSystem.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighSystem.lean) are layer A with
$\varphi_i=\varphi_h=0$, in scaled variables ($h=\lambda^{-1}$, `D` $=hP$, `V` $=h^2X$; their `z.H` is
our $h$, their `g.C` our $C_d$). Already proved there, sources off:
`De` (A1), `Ve` (A2), `Ps` (A3) in [ZeroJoinHighCommute.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighCommute.lean);
`Pr`, `Pw` (A5, with `wMain` $=m_W^{(0)}+p_u\hat w$) in [ZeroJoinHighClosure.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighClosure.lean);
`constraint` (A4 with $C_5$, $C_4$ explicit and the rest as `rem`) and `first` (the row $L$) in
[ZeroJoinHighConstraint.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighConstraint.lean); `Data.x`,
`Data.v` are $L_f$'s two coefficients. `Data` carries $A$ as a free field: nothing in these files
uses zero pairing. So M280's "not reusable: `ZeroJoinHigh*`" ([expansions §10](../M280/proofs/B4.5_expansions.md#10-library-gaps-for-b45))
is too strong for these files: **the homogeneous algebra of R.1–R.5 and the formula for $L$ are
already proved there.** Two limits, read from the sources, not from a build:

* The equalities `De_raw`, `De`, `Ve`, `Ps`, `Pr`, `Pw`, `VDe`, `DVe`, `constraint` use only
  `Transport.prod`, `Frame.Xprod`, `Frame.comm`, `Identities` and `Rows`. But `Frame` extends
  `Scale.Transport` and holds `b : g.Bounded a`, so to *use* them B4.5 must instantiate `Scale`
  (a coefficient class `C`, the parameter `h`, a predicate `good`), or the proofs must be copied into
  a structure without the class fields (the proof scripts cite no class field; not built here).
* `first`, `obs`, `bRem`, `bPw`, `stable` are statements in the classes `a.B`, `a.Low` of `Scale`.
  They replace "bounded uniformly in $n$" by membership in `C`. Whether B4.5's estimates (9)–(11)
  fit `Scale` was not examined here.

What these files lack for B4.5: the forcing terms $S_e,S_x,S_s,S_0,S_w$ (§2); (F1), (F2) and K1–K8;
the instance of `Data` at the values of §5.

## 9. Program and evidence

`SW_TIMEOUT=2400 swarm/sw run M288 swarm/M288/rows_check.py --deep=3 --lean swarm/M288/lean/FlatRows.lean`
→ [rows_check.txt](rows_check.txt) (205 checks, 1,131 s, of which 1,106 s are rows 2–3 of Lemma G). Layer A derives
each row by the bracket in a free differential setting and compares with the hand formulas of §2;
the weights of §3 and all of §4 are asserted there. Layer K asserts K1–K8 and the source forms.
Layer F does both routes of §6. Layer C runs rows.py unchanged and checks that the specialization
of layer A equals its `Py, Pu, Xy, Xd, Pe, Xe, Ps, row, Pw, row1, fast, lead, M1, M0,
slow_times_JDelta` exactly (also at random rational points, without polynomial algebra). Layer L
checks the `linear_combination` certificates of §2 with $c^{-1}$ independent.

Independence from rows.py: the derivations of §2 are by hand in abstract coefficients (rows.py
computes with the concrete ones); route 2 of §6 does not use the chart; the comparison is between
the two results. Shared: sympy, and the model "free derivative symbols".

**Lean.** No Lean toolchain was reachable from the lane's sandbox (`swarm/sw lean-pressure M288 lake …`
ends with "failed to run command 'lake'"), so nothing here is compiled and no timing was taken.
[lean/FlatRows.lean](lean/FlatRows.lean) (342 lines) is a generated, **uncompiled** draft: the
structures `Data`, `Frame`, `State`, `Rows` of §§1–2, and the theorems `cPe`, `Pe`, `Xe`, `Ps`,
`constraint`, `Pr`, `Pw` with the certificates as proof scripts. Checked by the generator: the
statements (the printer is tested by evaluating the printed text at a random point against the
checked expression) and every `linear_combination` as a polynomial identity. Not checked: that
`simp only [map_add, …, Xmul, Pmul, Tmul, …]` reaches the atoms as modelled, and the four small
lemmas `X_one`, `T_one`, `Xci`, `Tci`. The statements that are differentiated later (`Pe`, `Xe`,
`Ps`, the rows) are printed without numerals and powers, so that the Leibniz rules suffice.

Sizes of what `ring` must normalize inside each `linear_combination` (transcript, lines
`size for ring`; "products" = the sum of the expanded multiplier × hypothesis terms):

| theorem | goal | products | atoms |
|---|---|---|---|
| `cPe`, `Pe` | 37 | 57, 55 | 49, 43 |
| `Xe` | 23 | 31 | 31 |
| `Ps` | 31 | 44 | 36 |
| `constraint` | 280 | 530 | 102 |
| `Pr` | 4 | 6 | 9 |
| `Pw` | 163 | 259 | 74 |
| F1, F2, $L_d$, $L_u$, $c_s$, null | ≤ 14 | ≤ 14 | ≤ 12 |

`constraint` is the only large one. It is stated with all $k_x$ expanded. If it is slow, split it as
34 does: `VDe` ($X(Pe)$ with a named tail), `DVe` ($P(Xe)$ with a named tail), then the difference
with only $C_5$, $C_4$ explicit ([ZeroJoinHighConstraint.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighConstraint.lean), l. 38–65).
The concrete 351-term identity never has to be stated.
