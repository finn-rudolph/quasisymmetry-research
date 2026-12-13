# Checks of continuation at infinite order

I use the hypotheses of [M181 BRIEF](../../M181/BRIEF.md) and the notation of [X155](../../X155/continuation.md#2-meridional-equations). The common-line and different-line arguments below are separate. For the latter I also give a proof using at most six differentiations of the constraint and three points, even at alignment. This checks the conclusion independently of the degree-37 calculation.

## Starting from the field equations

Set $L_B=|B|^2$, $\alpha_B=B^\flat$, $\nu=dS/|\nabla s|$ on an oriented leaf. The closed forms $\alpha_B|_{T_s}$ and $\iota_B\nu$ are a coframe with wedge $L_B\nu$. Closedness follows from tangency of the current and zero divergence, including when $dp=0$ since then the current is parallel to $B$. Normalizing the periods of their primitives gives smooth marked angles (a degree-one covering by the wedge integral). In them $Y=B/L_B$ and any fixed primitive period vector are translations, preserving $L_B$ times volume. The Fourier support of the nonconstant strength fixes the line locally on each angular interval. Extend the inner primitive translation $Z$ smoothly across the join. It equals $R$ on the inner side. Write
$$
 B\times Z=\nabla\Psi,\qquad A=B\cdot Z,\qquad v=Z-R .
$$
Both period pairings are leaf constants, and the first defines a regular flux near the join by [the shell check](shell.md). In particular $A,p$ are smooth in $\Psi$. Put $\sigma=Z\log L_B$. Then
$$
 [Z,B]=\sigma B,\quad \operatorname{div}v=-\sigma,\quad
 \mathcal L_Z\alpha_B=-h\,d\Psi,\quad
 (\mathcal L_v g)(B,\cdot)=-h\,d\Psi-\sigma\alpha_B .
$$
The third identity follows by tangential closedness and constancy of $A$. In fact $\mathcal L_B\alpha_B=dp+dL_B$ by force balance, so
$\mathcal L_B\mathcal L_Z\alpha_B=d(\sigma L_B)-\sigma d(p+L_B)-L_Bd\sigma=-\sigma dp$.
Thus $Bh=p'\sigma$. For a common line $\sigma=0$. The transported coefficient is constant on each irrational torus, and averaging the Lie derivative over the action forces its mean to vanish. The shear proved in [shell.md](shell.md) gives density, hence $h=0$.

If the outer generator is independent, in this marking $K_+=aZ+d_0Y$, $d_0\ne0$ even at the join. The determinant with $Y$ gives $a$, up to a smooth unit. Thus if $a(0)=0$ it has a simple zero by the period slope derivative. For $K_+$ itself the Lie derivative of $\alpha_B$ is normal and transported on the outer side by the same argument as for a common line, using $d\Psi$ as normal covector. Hence it vanishes, without dividing by $a$. Now $K_+\sigma=0$ by commutation and $\mathcal L_Y\alpha_B=dp/L_B$. Consequently
$$
 ah=Aa'+d_0'+d_0p'/L_B,\qquad aZh=-d_0p'\sigma/L_B.
$$

Average $\Psi$ under $R$ to get $\psi$, and take $B_*=(R\times\nabla\psi+A(\psi)R)/\rho^2$. The labels, with joining value zero, have the same differential there. Use $\xi=\pm\psi$ increasing to the outer side. On $D_\epsilon=\{0\le\xi\le\epsilon\}$ set $F=\sup |v|$. For $F>0$, $F^\delta=o(\epsilon)$ for each fixed $\delta>0$. Interpolating on one-sided product grids of spacing $F^{1/m}$ with bounded $m$th derivatives gives $O(F^{1-j/m})$ for order $j<m$. Taking $m$ large gives $O(F^{1-\tau})$ for any fixed derivative and $\tau>0$. From $D\Psi=-v\Psi$, angular integration and the cross product reconstruction, this applies also to $\psi-\Psi,B_*-B,\sigma,h$. For different lines, the actual tangential strength gradient has this size since $Z,K_+$ span the leaves uniformly and $K_+L_B=0$. Project onto the reference tangent planes to get the same estimate for $H=\rho T|B_*|^2/(2b^2)$. For a common line $H$ is flat in $\xi$ but this estimate in $F$ is unavailable.

Products of two such small terms, after any fixed differentiations, cost
$E_n=C_{m,\tau}N^{-m}F^{2-\tau}$ in mode $D=in$, $N=|n|\ge1$, for every fixed $m$, by angular integration by parts. Fixed polynomial losses may always be paid by increasing $m$. Below equations for departures allow these errors, including after a finite number of differentiations before taking modes. The rotating-frame mean of $v$ is $O(F^{2-\tau})$. Indeed integrate the derivative of $\mathrm{Rot}_{-t}\circ\exp(tZ)$ over one period. Its argument in $v$ differs from the rotation orbit by $O(F)$ by flow comparison. Use a first-order Taylor formula at the rotation orbit with the small derivative there and bounded second derivative in a fixed neighborhood. No invariance of the reference slab under $Z$ is needed.

## Derivation and leading rows

Here $T,N_{\rm nor},R$ are the meridional unit tangent, unit normal and azimuthal coordinate field. Write $v=a_T T+dN_{\rm nor}+uR$, $B_*=b(T+\omega R)$, $P=T+\omega D$, $X=\ell N_{\rm nor}$, $\ell=1/(b\rho)$, $L=A/b=\omega\rho^2$. Set $q_0=t a_T+zd+Du$. Differentiating the orthonormal cylindrical frame gives the diagonal half strains $Ta_T-kd, N_{\rm nor}d+qa_T,q_0$ and the mixed full strains on $(T,R),(N_{\rm nor},R),(T,N_{\rm nor})$
$$
 \rho^2Tu+Da_T,\quad \rho^2N_{\rm nor}u+Dd,\quad Td+ka_T+N_{\rm nor}a_T-qd .
$$
Contract first with $B_*$ against $R$, then $T$, and take the trace. This gives
$$
 Tu=-\rho^{-2}Da_T-2\omega q_0-\omega\sigma,\quad
 Ta_T=kd+\eta q_0+(\eta-1)\sigma/2,\quad
 Xd=-\ell(qa_T+(1+\eta)(q_0+\sigma/2)).
$$
The normal contraction gives $Xa_T=\ell(-Pd-ka_T+qd-\rho h)-L Xu$. Thus $y=a_T+Lu$, $e=Pd$, $s_0=Xu$ give precisely [X155 (12)](../../X155/determinant.md#1-the-closed-system) with additions $(Q,-\omega,0,f/2)\sigma$ to $(Py,Pu,Xy,Xd)$, where $c=-\ell$, $f=c(1+\eta)$, $Q=-(1+\eta)/2$. For different lines $Ph=(p'/b)\sigma$, $P\sigma=-CD\sigma$, $aDh=-d_0p'\sigma/|B_*|^2$ with $C=a|B_*|^2/(d_0 b)$, all profiles evaluated at $\psi$ before any division.

Use $[X,P]=\ell kP+mD$, $m=X\omega-\ell k\omega$, following from $T\ell=q\ell$. In $cPe=X(Py)-P(\delta h+jY_3)-(Tc)e-\ell kPy-mDy$, $Y_3=(y,d,u)$, the $Du,h,s_0$ coefficients are respectively $\beta f,\alpha\delta-T\delta,A\chi$. After division these are $J,H,AH$. The extra source is $(Q/c)X\sigma+O_0\sigma$. Here $O_i$ means a coefficient polynomial in $D$ of degree at most $i$. The equation $Xe=P(Xd)+\ell ke+mDd$ adds $-f(\omega+C/2)D\sigma+O_0\sigma$. In $Ps_0=X(Pu)-\ell kPu-mDu$ the addition is $-\omega X\sigma+O_1\sigma$. Shifting to $s=s_0-cB_0Dd$ keeps these orders. The constraint obtained by commuting on $e$ thus adds
$$
 (Q/c)(X^2\sigma+g_cD^2\sigma)+O_0 X\sigma+O_1\sigma,\qquad
 g_c=c^2(\rho^{-2}+(\omega+C)^2).
$$
Indeed the leading angular term is $-fB_0Q-f(\omega+C/2)C=(Q/c)g_c$. The symbol after division by $\ell^2$ is the squared covector norm on the annihilator of $T+(\omega+C)D$. This describes the principal part on the source, without discarding the other fields.

For clarity, here are the highest parts I obtain by this elimination. Use $\lambda^2=D$, $\Lambda=|\lambda|=\sqrt N$, and divide the variables $(y,d,u,e,s,w,h,r)$ by powers of $\lambda$ with weights $(0,1,1,2,3,5,1,3)$, $w=Xh+A Xs$, $r=A Xh$. Suppress tildes in the following algebra. In the homogeneous transport the order-one part in $\lambda$ has only its first four rows
$$
 (\beta d+A\chi u,\ e,\ B_0y,\ Ju+A\chi B_0d+AHs).
$$
In $Ps$ the $De$ cancels and the order-zero part is $C_d d+V_u u+p_us+I'h$. Differentiating that row in $X$ and using the bracket gives the order-zero part in $Pw$ as
$A V_u cB_0d+A C_d f u+A(V_u-m)s+p_uw+I'r$.
The exact unscaled $w$ coefficient is $p_u$. No $w,r$ enter the six transported coordinates. In $X(Pe)-P(Xe)-\ell k Pe-mDe$ the weight-five $D^2 d,D^2u$ terms cancel by $Jc=f\beta$, $Hc=\chi$, leaving $JD s+Hw$ before scaling. At weight four the $D^2 y,De$ coefficients are
$$
 C_Y=-T(fB_0)-(Tf+fp_u)B_0,\qquad C_E=-4m-V_u .
$$
These identities also follow by collecting only those powers in the three commutations above. Thus after row scalings of orders $5,5,6,7,\ldots$, the limits are $C_5=Js+Hw$, $R_1=TC_5+C_5M_0+C_4M_1$, then $R_1M_1^i$, $i\ge1$. Here $M_1,M_0$ denote the two transport parts. On the four fast columns $R_1$ equals
$$
 J(C_d d+V_u u)+HA(V_u cB_0 d+C_d f u)+C_Y(\beta d+A\chi u)+C_E(A\chi B_0d+Ju).
$$
Substitute $C_d=cB_0(p_u-2(q-t))$, $T\eta=2q\eta$ and $TB_0=-2tB_0$ to get [X155 (18)](../../X155/determinant.md#3-the-first-factor), denoted by $L_f$.

**Two six-column matrices.** In the common-line proof take the six columns after differentiating the full constraint. In the different-line proof $Hw$ may be dropped *before* differentiating since it is a quadratic error. In this case the fast row is
$$
 L_{\rm red}=L_f-HA(V_u cB_0d+C_d f u).
$$
For either version, expanding on the $s$ entry $J$ in row zero and $h$ entry $JI'$ in row one gives
$$
 [D^{16}]\mathcal D_6=\pm J^2 I'\det(L M_f^i)_{i=1}^4
$$
with the corresponding row $L$ and fast block $M_f$. Indeed $40-8=32$ and $M_1$ kills the $h$ column. The coefficients agree to all orders at this join since $H$ is flat. They can differ at general points, as [the exact check](translation.txt) demonstrates. Denote the second one by $a_{16}^{\rm red}$.

At the join $\beta=\rho P_0/b$ is bounded away from zero, $P_0=p'+\Phi'/2$, and $\widehat S=-2(1+\eta)t$. This last function has two simple zeros. For $L_f$ the two linear forms in (18) have determinant $\Delta=\beta J-A^2\chi^2 B_0>0$, so $|L_f|\gtrsim|\widehat S|$. The square of the fast matrix on $d,u$ has equal diagonal and off-diagonal product $\beta J B_0<0$. A real unit row and its second iterate are uniformly independent by compactness, and multiplying by $M_f$ gives the complementary pair. Accordingly the four-row inverse costs $C/|L_f|$. With $d_*$ now denoting capped distance to the closest zero of $\widehat S$ on the current meridian, the full six-column inverse costs $C/d_*$ by the two pivots. The perturbation $O(\Lambda^{-1})$ is absorbed on $d_*\ge K_0/\Lambda$. On the join both top determinants have finite tangential order at most four even at a turn. It is $\widehat S$ whose zeros are simple.

## Common line

Here $h=r=\sigma=0$. The input is the common period action with the magnetic, pairing, cross product and strength identities above. Once supplied it does not require variation on each outer leaf. Choose slabs with $F>0$ attained on the last meridian, by cutting at a maximizer if needed.

**A shorter transverse estimate.** On each meridian use the unscaled fields and set
$$
 Y_*=\sup_l\big(|y|+N^{-1/2}|d|+N^{-1}|e|+N^{-3/2}|Pe|\big).
$$
There is at least one zero of $H$ because it is a positive multiple of the tangential derivative of the reference squared strength. At this point the $Pe$ equation with the unshifted $s_0$ gives
$$
 |(inJ+c_u)u|\le C N^{3/2}Y_*+E_n .
$$
Here $c_u$ is real and $|J|\ge c_0$. On the whole circle $|(P-p_u)u|\le C N Y_*+E_n$. Integration over one period from the zero has bounded modulus cost. Thus $\sup|u|\le CN Y_*+CE_n$, including $H\equiv0$. This avoids both the two-point comparison and the $Ps_0$ estimate. The comparison in the submission also works, with imaginary-part separation at opposite extrema at least $c\sup |H|/N$.

The transverse rows are $Xy,Xd,Xe,X(Pe)$ with the last computed as $P(Xe)+\ell kPe+mDe$, retaining $Pe$ as data. From the commutations above their maximal $D$ degrees on $(y,d,u,e,Pe)$ are respectively
$(0,0,0,0,-),(0,0,1,-,-),(2,1,1,0,-),(2,2,2,1,0)$.
In the last row $Xe$ has degree two only on $y$ and $Py$ costs no $D$ on the unknowns. Dividing through by the four weights gives at most $C(NY_*+\sqrt N\sup|u|+E_n)$. Integrate each equation along $\pm X$ before taking suprema. Over distance $d$ from any starting meridian this gives
$$
 Y_*\le (Y_{\rm start}+C d\sqrt N E_n)\exp(CN^{3/2}d).
$$
One can retain arbitrary angular decay throughout. Hence $1\le N\le\epsilon^{-2/3}$ are summably small from zero data, and we may propagate a polynomial times $E_n$ across $N^{-2}$ for larger $N$. This proves the estimates with errors restored.

**Uniform high modes.** Use the six scaled variables $U=(y,d,u,e,s,h)$ and $W=\lambda^{-5}w$. Keep the zero slot $h$. Write $H_i=\sum_{j=0}^i\|T^j H\|_\infty$ on one circle. The unscaled $w$ column is $(T+p_u)^iH$ in row $i$. The inverse bound above gives
$$
 |U|\lesssim d_*^{-1}(H_5 W_*+E_n),\qquad W_*=\sup|W|
$$
off the two arcs of length $2K_0/\Lambda$. On either omitted arc the closed $U$ system after removing the unit phase has norm $O(\Lambda)$, hence bounded propagation. Integration therefore costs $O(\log(2N))$ and the supremum costs $O(\Lambda)$ times the parenthesis. Also $(P-p_u)W=O(|U|)+O(E_n)$. Using the pointwise bound with $|W|$ in place of $W_*$ on good arcs and bounded full propagation on omitted arcs gives at most polynomial loss from any starting point, by exponentiating $O(\log(2N))$. There are only boundedly many pieces.

**Visible variation.** The leading $M_1$ kernel has $d=d_0^* s$, $u=u_0^*s$, $y=e=0$ with $d_0^*=A^2\chi H/\Delta$, $u_0^*=-A\beta H/\Delta$. In this split the leading rows 2 through 5 vanish on the kernel and give the four iterates on the fast space. The leading slow rows 0 and 1 on $s,w$ are $(J,H)$ and $(TJ+Ja_s+Hb_s,TH+Hp_u)$ using the slow coefficients of [X155 (19)](../../X155/determinant.md#4-the-second-factor). Since $a_s-p_u=-(H/J)(b_s+Am)$, their determinant is $J^2 I'\mathcal G$, where
$$
 F_*=H/J,\qquad I'\mathcal G=TF_*+AmF_*^2 .
$$
The sum of weights on these six columns is 12, giving degree at most $(40-12)/2=14$ and coefficient $\pm a^{(6)}_{16}\mathcal G$ with the **full** six-column factor. Equivalently, at an invertible point, the $h$ entry of the leading inverse times the $w$ column is $\pm\mathcal G$. This uses just the two leading slow pivots. The inverse perturbation is $O(\Lambda^{-1}d_*^{-2})$ and the scaled $w$ column perturbation is $O(\Lambda^{-1}H_5)$. As $h=0$,
$$
 |\mathcal G W|\lesssim\Lambda^{-1}d_*^{-2}H_5 |W|+d_*^{-1}E_n .
$$
Put $b_0=4k_0+10$ where $|\Theta'|\gtrsim\xi^{k_0}$ with constant derivative sign ($k_0=0$ here). On the last meridian suppose $a_H=H_0\ge N^{-b_0}$. Integration from a zero of $F_*$ gives $a_H\lesssim\sup|\mathcal G|+a_H^2$. For $\alpha=1/(16 b_0)$, circle interpolation gives $H_5+\|T\mathcal G\|_\infty\lesssim a_H^{1-\alpha}$. From a maximum of $|\mathcal G|$ move $O(N^{-1/8})$ to $d_*\ge N^{-1/8}$. Relative losses against $a_H$ are $O(N^{-1/16})$ for motion and $O(N^{-3/16})$ for the inverse remainder. Thus $W$ there, then $U$, then all fields on this meridian cost at most a fixed polynomial times $E_n$.

I also checked the original [Case 1](../../M181/review/return.md#the-two-cases-at-the-last-meridian). In the accepted product formula the slow determinant has supremum $\gtrsim a_H^2$ by M181 Lemma 5. The sign requirement follows from the crossings of $F_*$ (a zero suffices for weak sign), and the preceding integral bounds $\sup|\mathcal G|$ from below. From the explicit slow factor and the two columns each lower coefficient and the derivative of the factor cost $O(a_H^{2-\alpha})$ with $\alpha=1/(32b_0)$. Motion by $O(N^{-1/16})$ loses $O(N^{-1/32})$ relatively on the slow factor. The fast factor then costs at most $N^{1/4}$ in the inverse and the lower terms are $O(N^{-31/32}a_H^2)$ after division by $D^{21}$. The remaining weight loss is $N^{3/2}$ since the row orders sum to 61 and weights sum to 16. This route works as well.

**Small or zero variation.** For $a_H<N^{-b_0}$ and $N>\epsilon^{-2/3}$, $\epsilon>N^{-3/2}$ and $N^{-2}=o(\epsilon)$. At one of $\epsilon,\epsilon-N^{-2}$ we have $\gamma=|1-e^{in\Theta}|\gtrsim\epsilon^{k_0}/N$, since the phase difference is between $c\epsilon^{k_0}/N$ and $C/N$. On that meridian
$$
 H_5\lesssim N^{-b_0/2}+\epsilon^{k_0}N^{-2},\qquad H_5\log(2N)=o(\gamma)
$$
by tangential interpolation and flat transverse derivatives. The return multiplier of $W$ has modulus $\varrho=\exp\oint p_u dl$ bounded above and below. Its distance from 1 is at least $\sqrt\varrho\,\gamma$ by squaring. Integrating from a maximum of $|W|$ gives
$\gamma W_*\lesssim\log(2N)(H_5 W_*+E_n)$, so absorption costs a polynomial since $\gamma^{-1}\lesssim N^{1+3k_0/2}$. The supremum bound on $U$ and $Pe$ from its equation give the starting data for the short transverse step. This step is per harmonic, always within the same slab.

Thus all modes of $y,d,u$ at the last meridian cost $O_m(N^{-m}F^{2-\tau})$ for arbitrary fixed $m$, increasing the error decay up front. The weaker tail split in the submission is also sufficient. Summation and the zero mode contradict the choice of the maximum for small $F$. This proves (R).

## A proposed different line

Here $A=B\cdot Z$ stays nonzero. The two possible exceptional situations are $a(0)=0$ (alignment) and $a(0)A(0)+d_0(0)=0$ (orthogonality). They are disjoint.

### Fixed modes

For fixed $n\ne0$, let $Y_0$ be the supremum of $|y|+|d|+|e|+|Pe|+|\sigma|$ on one meridian and $E_\xi=C_{n,\tau}F_\xi^{2-\tau}$ on its subslab. The $Pe$ row gives
$$
 (inJ+c_u)u+(Q/c)X\sigma=O_n(Y_0+E_\xi).
$$
Indeed $H(h+A s_0)$ is a quadratic error. The $Pu$ row and $PX\sigma=-D(CX\sigma+J_c\sigma)$ give respectively $u=u_0\exp\int(p_u-in\omega)dl$ and $X\sigma=v_0\exp(-in\int(\omega+C)dl)$ on a cut meridian to that same accuracy. Here $J_c=X(\omega+C)-\ell k(\omega+C)$. These are bounded integrating factors with bounded inverses.

Check the coefficient in the joining jets. From normal force $N_{\rm nor}\log b=k-(p'+AA'/\rho^2)\rho/b$, hence $j_u=XL+\ell kL=(A'\Phi+A p')/b^3$. Also $\chi=0$, $p_u=2g$, $\alpha=-g$ and the undifferentiated $u$ entry in $Xd$ vanishes. Therefore $cc_u=-3g j_u-Tj_u=0$, and $Jc/Q=2P_0/b^2$ where the numerator is the product $J\,c$. On dividing by the $v_0$ coefficient, the $u_0$ multiplier is
$$
 in\,(2P_0/b(\xi,0)^2)\exp(in\int C\,dl)
$$
up to flat errors. If $a(0)\ne0$, two close fixed arc points separate it uniformly for this fixed mode. If $a(0)=0$, $C$ vanishes simply with transverse derivative of one strict sign and the separation is at least $c_n\xi$. Thus $|u|+|X\sigma|\lesssim_n (Y_0+E_\xi)/\xi$. The equation $aDh=-d_0p'\sigma/|B_*|^2$ gives the same bound on $h$ directly, costing only one division overall.

The five transverse derivatives involve only these fields and the five in $Y_0$. In particular $P(Xe)$ differentiates the extra angular source using $P\sigma$, and $Pe$ stays an independent datum. Thus
$$
 Y_0(\xi)\le C_n\int_0^\xi (Y_0(t)+E_t)\,dt/t .
$$
For any fixed $M>C_n+2$, $E_t\le C_M t^M F_\epsilon^{3/2}$ by flatness with $\tau<1/2$. The finite supremum of $t^{-M}Y_0(t)$ absorbs $C_n/M$, giving $Y_0(t)\le C_{M,n}t^M F_\epsilon^{3/2}$. Even after the one loss in $u$ this is $o(F_\epsilon)$ on the slab. Density alone needs less than a simple derivative. Its full strength is used for alignment.

### Outer phase geometry and the exceptional locus

On the inner side the extended outer period vector has a nonzero poloidal component and direction $T+(\omega+C)D$. Its signed advance per poloidal turn is constant by homology. Differentiating with $X\,dl=-\ell k\,dl$ in normal-flow coordinates gives $\oint J_c dl=0$ at the join. Scale to unit strength for this calculation. Under $B\mapsto\lambda B$, $Y\mapsto Y/\lambda$, $d_0\mapsto\lambda d_0$ and $a$ is unchanged. Thus $\omega+C$ is unchanged and $J_c$ scales by $1/\lambda$. The zeros and the zero mean are preserved.

Now write $x=\rho^2$, $G^2=x-A^2$, $\zeta=a/d_0$ in unit normalization and $U_0=K-xP_0/2$ with the scalar $K$ of the first integral. Then $Xx=2xU_0/G^2$, $k/G=A^2 U_0/G^4+xP_0/G^2$ and $\omega+C=(A+\zeta x)/(\rho G)$. Direct differentiation and grouping by $x-A^2$ gives the useful factorization
$$
 \frac{\rho G^5}{x}J_c=
 (\zeta'-P_0\zeta)(x-A^2)^2+
 (1+A\zeta)\big[A'(x-A^2)+A(A^2P_0-2K)\big].
$$
This also checks the formula at $\zeta=0$. The constant coefficient in this basis forces $1+A\zeta=0$ if $J_c\equiv0$, since $A(2K-A^2P_0)\ne0$. Conversely if $1+A\zeta=0$ the mean forces the remaining coefficient $\zeta'-P_0\zeta$ to vanish because its multiplier in $J_c$ is strictly positive. Thus **exactly** $B\cdot K_+=aA+d_0=0$ gives the exceptional case. There is no generic-parameter exclusion. In original units $\zeta=a\Phi/d_0$ and the condition is $\zeta=-\Phi/A$.

The original $g_c$ is the sum $\zeta^2/(\Phi G^2)+(\Phi+A\zeta)^2/(\Phi G^4)$ with $G^2=x\Phi-A^2$. It decreases strictly in $x$. On the join $J_c$ depends only on $x$ and is analytic. Unless identically zero it has a zero in a monotone arc by reflection and its zero mean. At any such zero of order $b_1$ the term $-(TJ_c)Tg_c$ has order $b_1-1$ and the other terms of $W_c$ have order at least $b_1$. This proves nontriviality. Equivalently $W_c$ is the Wronskian of $1,\mathcal J,g_c+\mathcal J^2$ with $\mathcal J=\int J_c dl$. For a direct choice of three points start the integral at a radial turn. Reflection and the zero mean give $\mathcal J=0$ at the other turn. The two values of $g_c$ differ. A third point with $\mathcal J\ne0$ gives an invertible evaluation matrix. Move the first two points a little off the turns to keep invertibility and have both six-column leading coefficients bounded away from zero at all three points.

### The submitted high-mode arguments

Commuting $P\sigma=-CD\sigma$ twice gives [line (6)](../../M181/review/line.md#modified-linear-rows). In particular with $V=(\sigma,D^{-1}X\sigma,D^{-2}X^2\sigma)$ the exact homogeneous part is
$$
 PV=-DC V+(0,-J_cV_0,-2J_cV_1-D^{-1}(XJ_c-\ell kJ_c)V_0).
$$
The scaled six fields $U$ have homogeneous matrix of order $O(\lambda)$, with source matrix $O(1)$ on $V$ by the three commutations. The constraint on $V$ begins with $D^2(Q/c)(g_c,0,1)$ and an $O(D)$ remainder.

For the degree calculation on $C\ne0$, subtract a formal graph $S V$ from $U$. In the graph equation the coefficient of highest order on $S$ is scalar $DC$, so the graph starts at $\lambda^{-2}$ and is determined recursively. Derivatives do not raise orders. This column operation preserves the determinant and leaves the first $V$ row unchanged at order four since $5-2=3$. For the decoupled $V$ observations remove the scalar $-DC$ from the row recursion. Then every scalar-free row has order at most four. The transition from scalar-free row $q$ to row $i$ has degree $\le i-q$ in $D$ with leading term $\binom iq(-C)^{i-q}$ by the product rule. Distinct indices are required in a minor, hence the maximum for rows $i,j,k$ is $12+2(i+j+k-3)$ in $\lambda$. The gains from assigning a row to this minor instead of the six-column minor are strictly increasing in the row index. Thus only $6,7,8$ with $q=0,1,2$ can attain $40+48$. Their binomial minor is one after extracting $(-C)^{18}$. The scalar-free leading rows after triangular removal of the $Q/c$ multipliers are
$$
 (g_c,0,1),\quad (Tg_c,-2J_c,0),\quad(T^2g_c+2J_c^2,-2TJ_c,0).
$$
Their determinant is $2W_c$. Removing column weights $8+6$ gives degree at most 37 with
$$
 a_{37}=\pm 2 a_{16}^{\rm red}(Q/c)^3 C^{18} W_c .
$$
This extends by continuity, since $C$ is nonzero on a sufficiently small punctured side and the original determinant is polynomial with smooth coefficients. For $J_c\not\equiv0$ all factors have finite order at each point on the join, including the transverse factor of order 18 at alignment. This statement concerns Taylor order, without a uniform lower bound on $C$.

For the exceptional case $C$ stays separated from zero. Before graphing, constraint row $i$ on $V$ has leading part $D^{i+2}(-C)^i(Q/c)(g_c,0,1)$ and error $O(N^{i+1})$. Indeed for step $i$ the feed from the preceding $U$ row costs at most $\Lambda^{5}$ for $i=1$ and $\Lambda^{i+3}$ for $i\ge2$. For $i=1$ the $O(\Lambda^5)$ bound improves to $O(\Lambda^4)$ since the scaled $V$ entries are integer powers of $D$. This proves also the raw degree bounds $(i+2,i,i)$. At fixed points away from the turns, solving rows 0 through 5 gives $|U|\le C N^{5/2}|V|+E_n$, by the row orders above. After dividing row $i$ by $D^{i+2}$, the remaining $U$ part costs $O(N^{(5-i)/2})|V|+E_n$ for $i\ge1$. Hence even row 7 gives the $O(N^{-1})$ version of the relation in M186. For $J_c\equiv0$ on the join the dephased $V$ changes by at most $O(\epsilon+1/N)\sup|V|+E_n$ on a turn. Subtract the observations at two distinct radii off the turns to bound both $V_0,V_2$ by this quantity. If $\epsilon\ge 2/N$, Taylor expansion of $\sigma$ in the longer transverse direction over $1/N$ gives $\sup|V_1|\le 2\sup|V_0|+\sup|V_2|/2$. Otherwise integrate from zero to get $\sup|V_1|\le2\sup|V_2|$. Absorb for large $N$ and small $\epsilon$. This leaves the reduced six-column constraints with errors of arbitrary angular decay.

For either polynomial the adjugate is allowed because the coefficients commute with $D$. Divide by its leading power of $in$. On a finite cover of the join the real part has a fixed signed directional derivative of order $j\le J_0$ bounded away from zero for all $N\ge n_0$, by smooth convergence to the top coefficient. Take that direction or its reverse into the longer part of the slab. With $\delta=1/(4(J_0+1))$, $j$ steps of length $F^\delta=o(\epsilon)$ find a node with modulus at least $c F^{\delta J_0}$ by the integral formula for a forward difference. Restoring $y,d,u$ from that node costs at most
$$
 C_m N^{-m}(F^{2-\tau-\delta J_0}+F^{1-\tau+\delta}).
$$
Use the derivative estimate on $v$ for the second term and $\tau=\delta/2$. This checks summability including $N$ for which $C^{18}N$ is small on the entire slab.

### A shorter check at alignment using three points

This is an additional referee argument. The submitted proof above suffices. Assume $J_c\not\equiv0$ at the join, allowing $a(0)=0$. Use the three points chosen above, followed smoothly in $\xi$ by $X$. At each of them **solve** the first six scaled constraint rows exactly for $U$ in terms of $V$ modulo $E_n$. Their leading six-column matrix is uniformly invertible at these points. Thus the resulting coefficient matrix has norm $O(N^{5/2})$ also in any fixed $C^j$ norm in $\xi$. Indeed the scaled six-column matrix and its inverse have uniformly bounded derivatives there, and the other columns are finite sums of fixed powers of $\lambda$ with smooth coefficients.

Substitute this solution into row 6 divided by $D^8$. This gives an exact scalar row on $V$ up to $E_n$, with coefficient
$$
 B_{6,n}=(-C)^6(Q/c)(g_c,0,1)+O_{C^{18}}(N^{-1/2}).
$$
The exponent is $5/2-6/2=-1/2$ for the eliminated contribution. Crucially the remainder is **kept in the matrix**. No division by $C$ is used.

Start the arclength integral at a fixed smooth base point. Multiply out the unit phase $\exp(in\int(\omega+C)dl)$ in the equation for $V$. The exact fundamental matrix $R_n$ after this operation is triangular with diagonal one and entries below the diagonal
$$
 -\mathcal J,\qquad \mathcal J^2-D^{-1}\int(XJ_c-\ell kJ_c)\,dl,\qquad -2\mathcal J
$$
in row order. The source contributes $O(E_n)$ in values. Evaluate on a single cut arc, using a fixed smooth parameter for the family of meridians. All entries converge to the displayed $D^{-1}=0$ limit in $C^{18}$ at rate $O(1/N)$. At each point multiply the scalar observation by the same unit phase there. This leaves rows $B_{6,n}R_n$ on $V_{\rm base}$, with no rapidly oscillating phase in their coefficients. No transverse derivative of a phased error is needed.

Let $p_n(\xi)$ be the determinant of these three rows. In $C^{18}$ it converges to
$$
 \left(\prod_{j=1}^3 C_j^6(Q/c)_j\right)
 \det\big(g_{c,j}+\mathcal J_j^2,\,-2\mathcal J_j,\,1\big)_{j=1}^3 .
$$
The second determinant is nonzero at zero. If $a(0)\ne0$ this proves M186's three-point conclusion directly. At alignment the limit has order exactly 18 in $\xi$. The adjugate is uniformly bounded. Apply the preceding forward difference in the **transverse variable alone** with $J_0=18$ to $\operatorname{Re}p_n$. For $V_{\rm base}$ the same estimate for moving back from the node holds since $\sigma=-\operatorname{div}v$ and all the finitely many derivatives of $v$ obey the interpolation estimates. It follows for some $\eta_0>0$ and every $m$ that
$$
 \sup_{D_\epsilon}|V|\le C_m N^{-m} F^{1+\eta_0}
$$
by the bounded dephased transport. Finally apply the six-column forward difference as above to $U$'s unscaled $y,d,u$. Its adjugate errors now have exponent $1+\eta_0$. Choose a new $\delta'>0$ with $\delta' J_0'<\eta_0$ for the six-column derivative bound $J_0'$ and take $\tau'<\delta'$. The two final exponents $1+\eta_0-\delta'J_0'$ and $1-\tau'+\delta'$ still exceed one. Polynomial losses in $N$ are harmless. This handles **all** sufficiently high modes without a degree-37 expansion or a transverse step of macroscopic size. For the identically zero $J_c$ case retain the two-point and Taylor argument.

Combining with fixed modes and the zero mode gives $F=o(F)$ if $F>0$ on arbitrarily small slabs. Thus $Z=R$ on a collar, which also makes $B$ rotational by reconstruction. The two independent translations would then annihilate the strength, contradicting angularity on the outer side. This proves (L). Applying the common-line result with matched sign completes the join.
