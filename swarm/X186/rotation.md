# Rotation estimate with small scalar sources

This proves estimate 1 of [proof.md §4](proof.md#4-mode-conclusions-and-the-two-versions). It verifies the common-line step through arbitrary isodynamic sets and specifies the stability needed for the surface-by-surface version. The algebraic inputs are [X155 (12)–(19)](../X155/determinant.md), [M186's check of the leading rows](../M186/review/modes.md#derivation-and-leading-rows) and [M186 §5.1](../M186/result.md#51-common-line-the-high-modes-without-a-polynomial), checked in [M186 REVIEW](../M186/REVIEW.md#verdicts). The return argument is from [M181 referee, (R)](../M181/review/return.md). We give the estimates because the hypotheses on the sources and the domains of the estimates matter.

## 1. The rows

Use [proof.md](proof.md) with \(D=in,\ N=|n|>0\). Write \(v=a_T T+dN_\perp+uR\), and set
\[
\begin{gathered}
 y=a_T+Lu,\quad e=Pd,\quad s_0=Xu,\quad s=s_0-cB_0Dd,\quad
 w=Xh+A Xs,\quad r_h=A Xh,\\
 \nabla_T T=kN_\perp,\quad \nabla_{N_\perp} T=qN_\perp,\quad
 t=T\log\rho,\quad z=N_\perp\log\rho,\quad g=T\log b=-q-t,\\
 m_s=X\omega-\ell k\omega,\qquad [X,P]=\ell kP+m_sD,\qquad
 c=-\ell,\quad B_0=-\rho^{-2},\quad \delta=c\rho,\quad I'=\delta B_0,\\
 \eta=L\omega,\quad f=c(1+\eta),\quad Q=-(1+\eta)/2,\quad
 \alpha=-\eta t,\quad \beta=k-\eta z,\quad J=(1+\eta)\beta,\quad p_u=2\eta t,\\
 \chi=(\eta t-g)/b,\quad H=\chi/c=\rho\,T|B_*|^2/(2b^2).
\end{gathered}
\]
Here \(s\) is a derivative variable, \(m_s\) the bracket coefficient, and \(q\) a frame coefficient distinct from the period slope \(q_B\). At the join \(H\) has zero full jet and \(\beta=\rho P_0/b\) by normal force. Thus \(J\) is bounded away from zero after shrinking.

For use also in [sources.md](sources.md), the basic equations modulo quadratic errors, with \(Y_3=(y,d,u)^t\), are
\[
\begin{array}{ll}
 Py=\alpha y+\beta d+A\chi u+Q\sigma,&
 Pu=B_0 D y+pY_3-\omega\sigma,\\
 Xy=c e+\delta h+jY_3,&
 Xd=f D u+j_*Y_3+f\sigma/2,\\
 Pd=e,\qquad Xu=s_0,& Ph=(p'/b)\sigma.
\end{array} \tag{4}
\]
In the row \(pY_3\) the letter \(p\) denotes the coefficient row from [X155 (12)](../X155/determinant.md#1-the-closed-system), while \(p'\) always denotes the pressure derivative. Explicitly
\[
 p=(-2\omega t,-2\omega z,p_u),\quad j=(-\ell k,\ell q,XL+\ell kL),\quad
 j_*=\ell\big(-(q+(1+\eta)t),-(1+\eta)z,(q+(1+\eta)t)L\big).
\]
For example the azimuthal, meridional and trace equations from (1) with \(q_0=t a_T+zd+Du\) give
\[
 Tu=-\rho^{-2}D a_T-2\omega q_0-\omega\sigma,\quad
 T a_T=kd+\eta q_0+(\eta-1)\sigma/2,\quad
 Xd=-\ell(q a_T+(1+\eta)(q_0+\sigma/2)).
\]
The normal contraction gives \(Xa_T=\ell(-e-ka_T+qd-\rho h)-L Xu\), giving (4).

For this file suppose \(\sigma_n,h_n\) are bounded with any needed fixed number of derivatives by \(\mathcal E_n=C_m N^{-m}F^{1+\eta_0}\) for every fixed \(m\) and some \(0<\eta_0<1\). This absorbs quadratic errors and all fixed polynomial losses. Put both sources identically zero in the rows modulo \(\mathcal E_n\), including differentiated rows. Only finitely many differentiations occur. In discussing the matrices we keep the zero slots \(h,r_h\) and use the full homogeneous system with \(Ph=0\).

In particular commuting \(X,P\) on \(y,d\) gives [X155 (13)](../X155/determinant.md#1-the-closed-system)
\[
\begin{split}
 Pe&=JD u+M D y+H(h+A s_0)+\alpha e+[Y_3],\\
 Xe&=f B_0D^2 y+[D Y_3]+\big((j_*)_d+\ell k\big)e+[Y_3].
\end{split} \tag{5}
\]
Brackets here denote smooth real coefficient rows. In particular the undifferentiated \(u\) coefficient in \(Pe\) is real. The third commutation gives \(Ps\), and
\[
 X(Pe)-P(Xe)-\ell kPe-m_sDe=0 \tag{6}
\]
after substitution gives the constraint, with the same error convention.

## 2. Transverse estimate

On each meridian define
\[
 Y_*=\sup_l\big(|y|+N^{-1/2}|d|+N^{-1}|e|+N^{-3/2}|Pe|\big)
\]
for the unscaled modes. At a zero of \(H\), which exists by periodicity of the reference squared strength, (5) gives \(|u|\lesssim\sqrt N\,Y_*+\mathcal E_n\), since the imaginary part of its coefficient is \(nJ\). Over a full meridian \(|(P-p_u)u|\lesssim NY_*+\mathcal E_n\) by (4). The integrating factor and inverse have uniformly bounded moduli. Thus \(\sup|u|\lesssim NY_*+\mathcal E_n\), including when \(H\equiv0\).

Keep \(Pe\) as data. The four transverse rows are \(Xy,Xd,Xe,X(Pe)\), with the last given by (6) before substituting for \(Pe\). On \((y,d,u,e,Pe)\) the maximum degrees in \(D\) are
\[
 (0,0,0,0,-),\quad(0,0,1,-,-),\quad(2,1,1,0,-),\quad(2,2,2,1,0).
\]
Indeed the only degree two term of \(Xe\) is on \(y\), and \(Py\) introduces no \(D\). After the four weights the bound is \(C(NY_*+\sqrt N\sup|u|)+\mathcal E_n\). Integrate each component along \(X\) before taking suprema. Over distance \(d_0\) from a starting level in the slab,
\[
 Y_*\le (Y_{\rm start}+d_0\,\mathcal E_n)\exp(CN^{3/2}d_0). \tag{7}
\]
This proves the estimate from zero data for \(N\le\epsilon^{-2/3}\), hence for each fixed \(n\). It also allows propagation across \(N^{-2}\) for larger modes.

## 3. Meridian estimates at high frequency

Let \(\lambda^2=in,\ \Lambda=|\lambda|=\sqrt N\). Scale \((y,d,u,e,s,w,h,r_h)\) by dividing by \(\lambda\) to powers \((0,1,1,2,3,5,1,3)\). Write \(U\) for the scaled six variables \(y,d,u,e,s,h\) and \(W=\lambda^{-5}w\). With \(r_h=0\) the \(U\) transport is closed with matrix \(O(\Lambda)\), and
\[
 (P-p_u)W=O(|U|)+O(\mathcal E_n). \tag{8}
\]
These facts follow from [X155 (14), (17)](../X155/determinant.md#2-leading-terms-in-a-formal-parameter). In particular \(w\) has no feedback into \(U\).

Use (6) and its first five \(P\) derivatives, substituting transport at each step. Divide rows by powers \(5,5,6,7,8,9\) of \(\lambda\). The matrix on \(U\) differs by \(O(\Lambda^{-1})\) from its leading matrix. We recall how the inverse bound follows. The leading transport on the six variables is \(\lambda M_1\) with
\[
 M_1 U=(\beta d+A\chi u,e,B_0 y,Ju+A\chi B_0 d+AHs,0,0)^t
\]
in scaled variables. The leading constraint is \(Js+HW\). It kills the image of \(M_1\), explaining the repeated first row order. In the leading matrix row 0 on \(U\) determines \(s\), rows 2 through 5 with \(s\) removed are \(L_f M_f^i\), \(1\le i\le4\), on the first four columns, and row 1 has pivot \(JI'\) on \(h\). Here \(M_f\) is the first four by four block and, by [X155 (18)](../X155/determinant.md#3-the-first-factor),
\[
 L_f=-4\{ fB_0\widehat S(\beta d+A\chi u)+m_s(A\chi B_0d+Ju)\},\qquad
 \widehat S=q-t+\eta q/(1+\eta).
\]
The two forms are independent since \(\Delta=\beta J-A^2\chi^2 B_0>0\). Any unit real row on \(d,u\) and its second iterate are uniformly independent by compactness, since \(M_f^2\) on that pair has equal diagonal and off-diagonal product \(\beta J B_0<0\). Multiplication by the invertible \(M_f\) gives the complementary pair. Thus the inverse costs \(C/|\widehat S|\) where this is finite, by the two bounded pivots.

On the join \(\widehat S=-2(1+\eta)t\) has two simple zeros. On nearby meridians let \(d_*\) denote capped arclength distance to the nearer continued zero. Then \(|\widehat S|\gtrsim d_*\). Where \(d_*\ge K_0/\Lambda\) absorb the matrix error for large fixed \(K_0\). The raw \(w\) column in row \(i\) is \((T+p_u)^i H\), since in the homogeneous system only its own transport uses \(w\). Put \(H_i=\sum_{j=0}^i\|T^jH\|_\infty\) on a meridian. There results
\[
 |U|\lesssim d_*^{-1}(H_5|W|+\mathcal E_n). \tag{9}
\]
Across the two omitted arcs of lengths \(O(1/\Lambda)\), removing the unit phase of \(P\) gives bounded propagation for the closed \(U\) system and for the full system by (8). Thus for \(W_*=\sup|W|\),
\[
 \|U\|_\infty\lesssim\Lambda(H_5 W_*+\mathcal E_n),\qquad
 \int |U|\,dl\lesssim \log(2N)(H_5 W_*+\mathcal E_n). \tag{10}
\]
The omitted arcs each cost only a constant in the integral. Also from any one point the pair \((U,W)\) propagates over a turn with at most polynomial loss in \(N\), including errors. On good arcs substitute (9) into (8) and integrate, exponentiating \(O(\log(2N))\), then use (9) for \(U\). The omitted arcs require only bounded propagation and the number of pieces is bounded.

## 4. The last torus

Assume \(N>\epsilon^{-2/3}\). First take \(a_H=H_0(\epsilon)\ge N^{-10}\). The component of the leading six-column inverse times the leading \(W\) column in the \(h\) slot is, up to sign,
\[
 \mathcal G=(T F_*+A m_s F_*^2)/I',\qquad F_*=H/J .
\]
Indeed on the kernel of \(M_1\) substitute \(d=A^2\chi Hs/\Delta,\ u=-A\beta Hs/\Delta,\ y=e=0\). Rows 2 through 5 vanish there at leading order. On \(s,w\) the first two rows are \((J,H)\) and \((TJ+Ja_s+Hb_s,TH+Hp_u)\) with \(a_s-p_u=-(H/J)(b_s+A m_s)\) by [X155 (19)](../X155/determinant.md#4-the-second-factor). Their determinant is \(J^2 I'\mathcal G\), while the \(s,h\) pivots give \(J^2 I'\). This uses the full homogeneous rows. The inverse perturbation costs \(O(\Lambda^{-1}d_*^{-2})\), and the perturbed \(W\) column differs by \(O(\Lambda^{-1}H_5)\). With the zero \(h\) slot we get
\[
 |\mathcal G W|\lesssim\Lambda^{-1}d_*^{-2}H_5|W|+d_*^{-1}\mathcal E_n . \tag{11}
\]
Integrating from a zero of \(F_*\) gives \(a_H\lesssim\|\mathcal G\|_\infty+a_H^2\), so \(\|\mathcal G\|_\infty\gtrsim a_H\) on small slabs. Circle interpolation yields \(H_5+\|T\mathcal G\|_\infty\lesssim a_H^{1-1/160}\). Move from a maximum by \(O(N^{-1/8})\) to \(d_*\ge N^{-1/8}\). Relative to \(a_H\) the change costs \(O(N^{-1/16})\), and the first coefficient on the right of (11) costs \(O(N^{-3/16})\). Thus \(W\) at that point is bounded by a polynomial times \(\mathcal E_n\), as is \(U\) by (9). Propagate around the meridian by §3.

If \(a_H<N^{-10}\), then \(N^{-2}<\epsilon\). The reference advance \(\Theta=\oint\omega\,dl\) has derivative of one strict sign bounded away from zero by [proof.md §2](proof.md#2-the-rotational-jet-and-the-departure). At one of \(\epsilon,\epsilon-N^{-2}\) we have \(\gamma_n=|1-e^{in\Theta}|\gtrsim N^{-1}\), since the difference of unreduced phases is comparable to \(1/N\). On that meridian \(H_5\lesssim N^{-5}+N^{-2}\) by interpolation at the last torus and bounded normal derivatives. In particular \(H_5\log(2N)=o(\gamma_n)\).

The return multiplier for (8) is \(\varrho e^{-in\Theta}\) with \(\varrho=\exp\oint p_u dl\) positive and uniformly bounded above and below. Its distance from one is at least \(\sqrt\varrho\,\gamma_n\). Integrating from a maximum of \(|W|\) and using (10) gives
\[
 \gamma_n W_*\lesssim\log(2N)(H_5 W_*+\mathcal E_n).
\]
Absorption bounds \(W_*\) and then \(U\) by a polynomial times \(\mathcal E_n\). Equation (5) supplies \(Pe\) at polynomial cost, so (7) brings this bound to the last torus. The displacement was chosen separately for each harmonic on the full slab. It requires small sources throughout the slab, with no condition on the set of levels where \(H\) vanishes.

All losses in \(N\) are absorbed by initially increasing \(m\). Undoing the weights proves estimate 1. In particular, with the exact common action of [proof.md §2](proof.md#2-the-rotational-jet-and-the-departure) the only errors are quadratic. The argument never used angular variation on either punctured side once the joining jets and that action were available.
