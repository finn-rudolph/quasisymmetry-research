# A shrinking section with time-only strength

Supplement to X169 inner.md lines 24–26. The proof there uses a nonzero section index. Here is my check of the missing zero-section-index case. Use the same chart and smooth convergence, and one angular level of normalized radius $R\to0$ with $F=A(t_B)$, independent of the true section angle. Only smooth convergence of the positive profile is needed. Write $T=\partial_t$ and use the original mean gauge $\Pi Z=0$.

## Motion at the minimum

At $y_c=\arg\min S$, $Tb_c=0$ by pressure (2). In original labels the true time is $t_B=t+\zeta(y)$ with $\nabla\zeta_c=\kappa b_c$ (covectors identified with columns). Indeed in centered Cartesian section coordinates the linear term of the pulled-back angular covector on $Jy$ is the constant covector applied to $Jy$. Its centered primitive is that covector applied to $y$. There is no linear term in the angular average. Pull back to the original labels. Use these choices of angle origins so $\zeta_c=0$.

At fixed true time, Taylor subtraction of the absent first angular harmonic gives
$$
      \nabla F_c-\kappa b_c T F_c=o(R^2)
$$
in every fixed time norm. Apply this to the oscillation $QF$ in true coordinates, where its third spatial derivatives tend to zero, and use $\nabla S_c=0$. No estimate by $R^2$ for $QF_c$ is required.

In the notation $A_{\rm acc}=TD-\sigma L e_1$, $H=TL/\kappa+\sigma D_1$ of inner §2, evaluate all the next expressions at the minimum. From the metric derivative there and $h b=U_y^t D+L\nabla Z$ this last small difference equals
$$
 -(U_y^t-\kappa b D^t)(A_{\rm acc}-\kappa D H/L).
$$
This uses $TF=D\cdot A_{\rm acc}+LH$. To verify the factorization, substitute $L\nabla Z=h b-U_y^t D$ and $h=L^2+\kappa|D|^2$ into $\kappa b\,TF-U_y^t A_{\rm acc}-\kappa H\nabla Z$. The first matrix is uniformly invertible. Divide the second factor by $L$ to get
$$
      T(D/L)=\sigma(e_1+\kappa D D_1/L^2)+o(R^2).
$$
Averaging the first component gives $\sigma=o(R^2)$. Since $\Pi D_c=0$, integration gives $D_c=o(R^2)$, hence $U_c-d=o(R^2)$ for $d=\Pi U_c$. Dividing the formula for $h b$ by $L$ and averaging gives $b_c=o(R^2)$ by $\Pi Z=0$, and then $\nabla Z_c=o(R^2)$.

## A time-dependent offset

Set $y=y_c+Rz$, $U=d+R u$, $Z=Z_c(t)+R^2 w$. Thus $u\to R(t)z,\ w\to0$ smoothly on a disk of radius slightly larger than one, by the centre estimates and Taylor's formula. Set
$$
 K=\kappa R^2,\quad \beta=\sigma/R,\quad
 L_0=1+\kappa(\sigma d_1+TZ_c),\qquad C(t)=(L_0^2-1)/(2\kappa).
$$
Here $C=o(1)$ with every fixed number of derivatives. The scaled fields are
$$
 D_* =D/R=Tu-\beta(Kw+\kappa Z_c)e_1,\quad
 L=L_0+K(\beta u_1+Tw),\quad h=L^2+K|D_*|^2,\quad
 f=(F-C)/R^2=L_0(\beta u_1+Tw)+K(\beta u_1+Tw)^2/2+|D_*|^2/2 .
$$
The expressions for $b_*=b/R$ (components in the dilated chart) and $\mu$ are exactly pressure §1 with $u,w,z,D_*,L,K$. With $S_*=\Pi f$ the new bulk equations are
$$
 Q\mu=0,\qquad Q(b_*+P_*\, dS_*)=0,\quad
 P_*=c(\Pi C+R^2 S_*)[T^{-1}QC+R^2T^{-1}Q f].
$$
In particular $P_*=o(1)$. The given section is a smooth small perturbation of the unit circle by the Hessian normalization. Use pressure (3) on the new disk, including its constant translation anchor for $u$. Only a stationary relabeling and decomposition of $u$ are required, as $\Pi w=0$. The fixed offsets $d,Z_c,L_0$ remain unchanged.

On the section $t_B=t+K\chi$ with $\chi$ given by the pressure primitive of $\Pi b_{*,s}-\overline{\Pi b_{*,s}}\alpha'$. Reset the origin of the target $A$ accordingly. The boundary equation becomes
$$
 f=A_*(t+K\chi)+\kappa\chi\int_0^1 C'(t+vK\chi)\,dv,\qquad
 A_*=(A-C)/R^2 .
$$
With this origin $A_*$ tends to $1/2$ with all fixed derivatives. This follows by inverting the shift at any one section angle in this equation since $f\to1/2$ on the boundary and $\chi$ is bounded. In particular a large $Z_c/R^2$ never enters a target derivative.

## Applicability of the estimate

Here are details of the uniformity required to apply estimate.md to this residual. Hold the offsets fixed. The physical variation has transverse and axial factors $\epsilon R,m(\epsilon R)^2$. Thus X148/pressure-inverse (7)–(8) hold verbatim with $K$ for $u$ there and $\delta f$ for $\delta F$. The only appearances of $\log h/(2K)$ are via $\nabla h/(2Kh)=\nabla f/h$ and $Th/(2h)$, the latter tending to zero. Material identities also hold in the unbent reference obtained by putting $\beta=0$ in the displayed formulas with the offsets frozen. For instance realize these formulas for variable $\beta$ by a cylindrical base radius $L_0-\kappa TZ_c$ fixed at its original constant value, planar deviation $u$, axial offset $Z_c/R^2$ added to $w$, frame rate $\beta\sqrt K$, thickness $\beta K$. Only local differentiation is used, so comparison needs no integer period. Pass to zero by continuity of the scaled expressions.

The replacement for estimate (4) is
$$
 \delta(P_*dS_*)=d(P_*\,\delta S_*)+
 c(\Pi C+R^2 S_*)R^2[(T^{-1}Q\delta f)dS_*-\delta S_*\,d(T^{-1}Q f)].
$$
The same mean solve and integration by parts therefore have small error and limiting $\Lambda=0$. Both time tilts carry $K$. In the tangential quotient X148/pressure-collar (1)–(5), $a_v=Th/2$, and the possibly large axial coefficient of $TV/\sqrt K$ is $(TL+K\beta D_{*,1})/\sqrt K$. It pairs only with axial entries carrying $\sqrt K$ in $w$ of that file and in $N$. Use $P_*$ in place of $cP$, $(P_*)_s-K b_{*,s} T P_*$ in the tangential formula on a constant section (extend the coefficient $c$ there at the fixed boundary value). These formulas still follow from (2)–(4) there since the removed part of $F$ is independent of the labels and $\Pi(Th)=0$. They are regular off solutions, with the same limiting denominator and at most one tangential derivative before taking the primitive. Thus $\delta\chi$ has the same boundary estimate as in estimate §2. Its multiplier in the boundary equation tends to zero. These are all changes in the proof of the a priori estimate. In particular polynomial weights, spatial recovery and the quadratic Taylor bounds still apply, with just the translation anchor required since the limit profile is constant.

At $\beta=0$ all fixed offsets are scalars under section rotations, the target depends only on time and the residual commutes with section rotations. Project the triple to section index zero and denote its complement by $E$. The translation anchor of $E$ is zero. The differential at the unbent projected background preserves the complement even if the background depends on time, as the projection is by section rotations alone. As in pressure (5) the estimate on the projected background gives
$$
 \|E\|_{C^{10}}\le C_1(\beta+\|E\|_{C^{33}}^2)=O(\beta)
$$
by smooth interpolation. Divide the projected equations by $\beta$ and take a convergent subsequence. All the added coefficients vanish in the limiting linearization. The extra explicit bending term $-\kappa Z_c e_1$ in $\partial_\beta D_*$ tends to zero too. Thus the strength coefficient at $(1,1)$ has zero boundary value and solves $(r\partial_r+1) W_b=r$ by pressure §2. Its only regular solution is $r/2$. This contradiction excludes the missing case.
