# Checks of the local models and preliminary tests

## Direct calculation with a vertical field

Use physical components, strip $e^{in\phi}$, write $\kappa=-i\partial_y$, $\mu=n+\rho^2 Z\kappa$, $\nu=2\mu-n$, $W=(a,b,c)$. The background is $B=(0,1/\rho,Z(\rho))$, $p=-Z^2/2$, $K=\partial_\phi$. Its current is $-Z'e_\phi$ and $B\times K=-\rho Z e_\rho$. From the angular connection and the radial derivative of $B$ I obtain
$$
 V=[B,W]=\rho^{-2}(i\mu a,i\mu b+2a,i\mu c-\rho^2 Z'a),\quad
 u=-a/\rho^3,\qquad D_0=(\rho a)'+in b+i\rho\kappa c .
$$
For $L=DV+(\nabla B)V+\nabla u$ the resulting two vector rows are
$$
\begin{split}
 \rho^2(\mathcal L_Wg)(B,\cdot)&=
 (\rho b'-b+i\mu a+\rho^2 Z c',\
  2a+i(n+\mu)b+in\rho Zc,\ i(\rho\kappa b+\nu c)),\\
 \rho^4 L+D_0 e_\rho&=
 (-\mu^2 a-i\nu b+i\rho\kappa c,\ -\mu^2 b+i\nu a,\ -\mu^2c-i\rho\kappa a).
\end{split}
$$
In particular the $Z'$ terms in the last component cancel and $D_0$ removes the radial derivative from the first. These formulas check the three different uses of the dispersion.

**Cylinder.** For separated $\kappa\ne0$ and $\mu\ne0$ the last two strain entries give $(a,b)=(i\mu^2,-\nu)c/(\kappa\rho)$. Substitution in the first gives (C1), and $\kappa\rho D_0/ic=\mathcal P=\rho^2\kappa^2+\nu^2-\mu^4$ then has no pitch derivative. Thus the force residual vanishes too on the root. For $\kappa=n^2$ the limiting positive root $w=\sqrt{\rho}$ has derivative of the defining polynomial in $w$ equal to $4\rho^{3/2}$, uniformly nonzero on a small fixed closed annulus. At one, $w-1\sim1/(4n^2)$, $w'\to1/2$. This gives the sizes in [cylinder.md](../cylinder.md), including $J=-Z'/(\rho F)$ with derivative $O(1/n)$. The field variation induced by $-\mathcal L_{W/(in)}$ is $V/(in)$ and the action variation is $W$. Volume and the covector relation are preserved to first order by the two defining equations, so Lie differentiation preserves the equilibrium equations in exterior form, the current relation and period. There is no zero or unit angular mode for $|n|>1$.

**Angular supports.** I checked the local existence used in [turning §1](../turning.md). The Cauchy curve is analytic, regular and embedded by monotonicity on the two halves and the opposite signs of the height. The pressure germ is defined because $Z_*(1)\ne0$. Straighten in analytic normal coordinates. The second normal coefficient in (T2) is one and the lower terms are analytic, so the analytic solution exists uniquely by the [Cauchy–Kovalevskaya theorem, Theorem 4.1](https://www2.math.upenn.edu/~qze/notes/pde2.pdf#page=14). Local uniqueness along the compact curve gives a collar, possibly shrinking with $n,N$. In the difference with the radial germ the first nonzero term below $2N$ would be harmonic with both Cauchy data zero on a line. Thus the potential agrees through $2N-1$, the field through $2N-2$. The sign of the equation follows from $\operatorname{curl}B=(\Delta^*\Psi)e_\phi/\rho$ and $e_\phi\times B=-\nabla\Psi/\rho$. On the central leaf $F=(1+Z_*(1)^2)/\rho^2$ and only the outer support attains the minimum in a meridian. On nearby leaves $\omega$ in the meridional parameter is nonzero and $F=\rho^{-2}+\omega\chi$ makes both normalized contravariant coefficients in the proposed period angles constant. The covariant change is periodic by its mean subtraction. This verifies the angular hypothesis on the collar.

For $f=0$ the arbitrary finite order follows by choosing $N$ first for the list of derivatives wanted. For $f=\epsilon(\rho-1)^2/2$, $\epsilon=n^{-1/2}$, the width is asymptotic to $n^{-1/3}$, $j\sim 1/(2n)$ and $J_\rho=-\epsilon+O(1/n)$. Thus $s+j/r=O(n^{-2/3})$, $d\lesssim rj$ and $J_1=O(1/n)$. This checks the single-leaf tests, without a record over smaller leaves.

Subtracting the two force rows above gives (T3). At $\rho=1$ the Hessian of the error has just the radial-radial vector $a_*=\partial_\rho^2L$, with first component $-2i\epsilon(m^3-2m+n)$. Because $D_0=0$, $e=\operatorname{div}L$ and $\nabla e=(a_*)_\rho e_\rho$. Commuting $D$ gives $e_5=D e-2T_L$. For (6) the two corrections are $\Delta(C\cdot L)$ and $-C\cdot\nabla e$, of opposite values since $C=-e_\rho$. In (7) the $G$ term vanishes, the Hessian contraction on $C\cdot L$ uses $M_{\rho\rho}=0$ and the remaining terms give $-2(a_*)_\phi+2(a_*)_\phi$. This explains why changing the **reduction** by a differentiated trace would matter here. In [radial (B8)](../radial.md) $\delta$ has order two with nonzero second derivative. Inserting the corrected triple above yields $L_\rho=0$, $D_0=0$ and $\rho^4L_\phi=\mu^2\rho Z\delta$. Now $e'=0$ but $e_5'=2\mu^2 Z\delta''\ne0$ at one. The same two cancellations still apply. None of these pressure tests requires a derivative of the centered current identity.

**Finite test.** For general axial dependence use the operator rows above. The change of variables in (B3) divides only by $n$, and $D=i\mu/\rho^2$ on scalars. Divergence gives $e=\operatorname{div}L-D^2\operatorname{div}W$. Counting loss of the supplied 14 axial derivatives, I get the following checks.

1. The last two strain components give $v,v'$ at cost zero and $p_*,p_*'$ at cost one. Divergence and transported radial strain give $\mathcal P t$ and $E=b_0t'-h_0t$ at cost three. Then $e,e'$ give $L_\rho',L_\rho''$ at cost three and $e_5'$ gives $L_\phi''$ at cost four. Only one axial derivative of $L_\rho'$ is needed for the last step.
2. The two residual equations on second derivatives give $p_*''=i\mu Z v''$, $n\mu Z v''=0$ through cost four. Here $nZ\ne0$. The result controls $\mu v''$ without inverting $\mu$. It gives $E'$ at cost four and $\mu(\mathcal P t)''$ at cost seven. Expanding the differentiated products using $E,E'$ as in [radial §2](../radial.md#2-elimination-on-one-finite-jet) gives $\mathcal P,b_0\mathcal P',b_0^2\mathcal P''$ on $t$ at costs $3,7,11$. For the last one, the mixed term costs at most $4+7$, and the term with $H_2$ at most $8+3$.
3. $\mathcal P$ has degree four and at $\mu=0$ equals $n^2(1+Z^{-2})$ at one. If there is no common complex root, work modulo the quartic and reduce each of the last two multipliers to degree at most three. The remaining multiple of $\mathcal P$ has multiplier of degree at most seven, including for the targets $1,\kappa,\kappa^2$. This proves all three annihilations within 14, hence the value assertion. Conversely a common root gives a separated mode by (C1) with divergence of order at least three. Solving $(\rho\delta a)'=-D_0$ with zero initial value changes $a$ only in order four. The force row then vanishes to order at least three and $e,e_5$ through order one.
4. $\kappa=0$ cannot be a root for $|n|\ge2$. With $R=\rho^2 Z$ I get $\kappa=2(\mu^3-2\mu+n)R'$ and $R''/R'=1-2(3\mu^2-2)(R')^2$. These hold for complex roots. The quartic gives $|\kappa|\lesssim |\mu|^2+|\mu|$, so bounded $\mu$ would force bounded integers and $\kappa\to0$, impossible on a fixed-integer subsequence. Thus $\kappa^2/\mu^4\to1$ and $\mu^2(R')^2\to1/4$. Since $Z=o(|Z'|)$, $\mu/n\to1$ and $|\kappa|\sim n^2$. Finally $R''/R'\to-1/2$ gives $Z''/Z'\to-9/2$, contradicting (B1). This proves uniform exclusion along the stated sequence. It gives no estimate of a smallest singular value.

## The two brief tests

For arbitrary Euclidean fields the component product rule gives $[B,W]=S_W(B,\cdot)^\sharp-\nabla(B\cdot W)-(\operatorname{curl}B)\times W$. Contract the strain with $B$ twice and use $DB=\nabla H$ to get the second identity in the angular application. The three polynomial samples alone would not establish these identities.

For $B_0=(A/\rho)e_\phi$ with $A\ne0$ and $n\ne0$, write $E=a+in b$, $F_1=b_y+in c/\rho$, $R_1=in a/\rho+b'-b/\rho$ and $D_1=\operatorname{div} W$. The two eliminated rows of [strain_test.py](../brief/strain_test.py) satisfy
$$
 P=-in R_1+E'-E/\rho,\qquad
 Q=D_1-E/\rho-\rho\partial_yF_1/(in)-\rho\partial_y^2E/n^2.
$$
In the combination there with $T=n^2(Q-P)/\rho$, $\partial_\rho T+\partial_y^2 P$ cancels the apparent third derivative on $E$. The full result is $-2n^2(1-n^2)a/\rho^3$. As equations on a neighborhood these give the asserted kernel. For $|n|=1$, $a_\rho=a_{yy}=0$ gives the two rigid motions per complex sign by substitution. At zero mode $a=0$, $b/\rho$ constant, $c_y=0$. The toroidal strain test is a neighborhood calculation. One should not infer vanishing of every component from the single displayed scalar at a point.

For the radial vacuum perturbation, the [output](../brief/strain_test.txt) is for $\beta=1,\gamma=0$ only. It gives the imaginary part of the numerator, with denominator $\varepsilon^7 k^2\rho^5$. At $n=0$ the numerator is
$$
 k^2(1+\varepsilon^2)\rho^2
 \big(1-4\varepsilon^2+3\varepsilon^4-\varepsilon^4 k^2\rho^2\big).
$$
It has a positive root in $\rho$ for small nonzero real $\varepsilon$ and nonzero real $k$. Such a root is no evidence of a solution on a radial interval. The $k=0$ stream works directly because $(\varepsilon\rho\partial_\rho+\partial_\phi)$ kills its coefficient and its only component is vertical. A nonzero angular mode is required for the infinitesimal conjugation by $-W/(in)$.

For the constant vertical field perturbation put $\delta=\varepsilon\gamma$, $|n|\ge2$. The real polynomial has opposite signs at $k=0$ and $\mu=0$ if $\delta\ne0$, and for $\delta=0$ use the explicit toroidal relation. For $k=i\kappa$ with real $\kappa$ and $\delta\ne0$, $\tau=\delta\kappa\rho^2$ gives
$$
 \operatorname{Im}\mathcal P=4n\tau(1-n^2+\tau^2),\qquad
 \operatorname{Re}\mathcal P=n^2-n^4+
       (6n^2-4-1/(\delta\rho)^2)\tau^2-\tau^4 .
$$
Hence the only imaginary-axis zeros there have $\tau^2=n^2-1$, $|\delta|\rho=(4n^2-3)^{-1/2}$. The quotient called $q$ in [vertical_test.txt](../brief/vertical_test.txt) has denominator $\rho\mu^2$, so the printed imaginary-part check concerns its numerator. These are polynomial root tests. The heuristic inference about all possible expensive angular frequencies in [the brief notes](../BRIEF_NOTES.md#L36) is unnecessary for the rotation proof.
