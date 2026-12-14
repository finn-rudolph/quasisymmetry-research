# Uniform estimates when the primitive line can change

This proves estimate 2 of [proof.md §4](proof.md#4-mode-conclusions-and-the-two-versions). We use (1)–(3) there and (4)–(6) in [rotation.md](rotation.md). The point of estimating the source \(\sigma_n\) first is that after this step one may use the same rotation estimate **across** different components. In this file all arguments depending on a choice of slope stay inside its component.

## 1. Components and uniform errors

Use the exact period coordinates of [proof.md §2](proof.md#2-the-rotational-jet-and-the-departure). On the outer collar let \(\mathcal O\) be the open set of levels at which some transverse derivative of \(\sigma_a=Z\log L_B\), including order zero, is nonzero somewhere on the torus. The complement consists of levels where \(\sigma_a\) is flat. On each component of \(\mathcal O\) there is a single rational \(r\) such that
\[
 K_r=\partial_\theta+r Z,\qquad K_r L_B=K_r\sigma_a=0. \tag{12}
\]
Indeed a nonzero transverse Fourier jet of \(\sigma_a\) has frequency \((k,n)\), \(n\ne0\), and that coefficient is nonzero on a punctured neighborhood by Taylor expansion. There the angular assumption on \(L_B\) and hence on \(\log L_B\) forces \(r=-k/n\). This also covers a finite-order zero and gives local constancy. The inner endpoint of each component is a level of flatness, including the join itself. We never cut a component at a finite-order zero.

The other source satisfies \(Yh_a=p'\sigma_a/L_B\). On the component \(K_r h_a=0\), since \(Y\) commutes with \(K_r\), and \(K_r h_a\) is constant with zero mean on the dense irrational leaves. On the complement \(h_a\) too has zero full jet. Indeed in marked modes the multiplier on its coefficients is \(i\tau_0(k+nq_B)\), a unit or a simple zero for \(n\ne0\), by shear. The right side is flat and all \(n=0\) modes vanish by zero \(Z\)-mean. Fourier uniqueness gives the assertion. Consequently if \(nr\notin\mathbb Z\), the modes \(\sigma_n,h_n\) pulled back as in [proof.md §3](proof.md#3-keeping-the-exact-source-supports) vanish on the entire component. Pullback preserves the \(Z\)-frequency exactly.

Put \(b_r=\sqrt{1+r^2}\). Two uniform estimates replace a lower bound on the angle between the two lines.

* On the component \(b_r^j\sigma\) obeys (2) for every fixed \(j\), with constants independent of \(r\) and the length of the component. In the actual marked chart \(\partial_\theta^j\sigma_a=(-r)^jZ^j\sigma_a\). The inverse of \(Z^j\) on zero-mean functions is bounded in every fixed \(C^i\) norm by periodic integration. Derivatives in the level variable commute with both marked derivatives, with \(r\) constant there. The smooth coordinate maps and the map \(G\) from the reference slab to the actual slab have uniformly bounded derivatives and inverses. This proves the estimate also after pullback.
* The \(Z\)-average of \(\log L_B\) is a flux function there by (12). Its remaining part is the zero-mean primitive of \(\sigma_a\) along \(Z\), so obeys (2), including mixed derivatives. After pullback the flux part remains a function of \(\psi\), and \(L_B\circ G-|B_*|^2\) obeys (2). Thus \(H\) and all its fixed derivatives obey (2) on the component. In particular \(Hw\) and \(H(h+A s_0)\) cost only quadratic errors in the respective equations. No such estimate on \(H\) is required off \(\mathcal O\).

Define on this component, with profiles evaluated at \(\psi\),
\[
 C=\frac{|B_*|^2}{b}\tau_0(r-q_B),\qquad
 J_c=X(\omega+C)-\ell k(\omega+C),\qquad
 g_c=c^2\big(\rho^{-2}+(\omega+C)^2\big). \tag{13}
\]
These formulas give smooth coefficients also for any fixed trial \(r\) on the full reference collar. The normalized coefficients \(C/b_r,J_c/b_r,g_c/b_r^2\) and their fixed derivatives are uniformly bounded and continuous in the compact parameters \((1,r)/b_r\), including the two ends.

The exact relation \(K_r=Y/\tau_0+(r-q_B)Z\) gives on pulling back
\[
 P\sigma=-C D\sigma+E_\sigma,\qquad
 C D h=-(p'/b)\sigma+\text{quadratic error}. \tag{14}
\]
Indeed \(G^*Y-B_*/|B_*|^2\) obeys (2), and \(G^*Z=D\) exactly. Multiply the equation for \(\sigma\) by \(|B_*|^2/b\) after normalizing the coefficient of \(Y\) to one. The only error is a small vector acting on \(\sigma\), so \(b_r^j E_\sigma\) is a quadratic error for every fixed \(j\), including derivatives. For \(h\) use (3) as well. This extra decay of \(E_\sigma\) will allow unbounded \(r\) in the differentiated constraints.

## 2. Transport and observations on a varying component

Keep \(n\ne0,\ D=in,\ N=|n|,\ \lambda^2=D,\ \Lambda=\sqrt N\). With \(\mu=b_r D\), define
\[
 U=(y,d/\lambda,u/\lambda,e/\lambda^2,s/\lambda^3,h/\lambda)^t,\qquad
 V=(\sigma,X\sigma/\mu,X^2\sigma/\mu^2)^t
\]
in this mode. We will only use point evaluations of constraints on \(U\), together with the transport of \(V\).

**Equations.** Commuting (4) as in [M186, derivation of rows](../M186/review/modes.md#derivation-and-leading-rows) adds to \(Pe,Xe,Ps\), respectively, the terms
\[
 (Q/c)X\sigma+O_0\sigma,\qquad
 -f(\omega+C/2)D\sigma+O_0\sigma,\qquad
 -\omega X\sigma+O_1\sigma . \tag{15}
\]
Here \(O_i\) is a polynomial of degree at most \(i\) in \(D\) with bounded smooth coefficients independent of \(r\). For example \(cPe=X(Py)-P(\delta h+jY_3)-(Tc)e-\ell kPy-m_sDy\), so (3) contributes only a multiple of \(\sigma\). In \(Xe=P(Xd)+\ell ke+m_s Dd\) the two new derivative terms come from \(fD(Pu)\) and \(fP\sigma/2\). In \(Ps_0=X(Pu)-\ell kPu-m_s Du\) the derivative is \(-\omega X\sigma\). Shifting to \(s\) does not introduce a slope factor.

In (6) discard \(Hw\) before iterating, justified by §1. The added source in the constraint is
\[
 (Q/c)(X^2\sigma+g_c D^2\sigma)+O(X\sigma)+O(N b_r)\sigma . \tag{16}
\]
For the second angular derivative the coefficient is
\(-fB_0 Q-f(\omega+C/2)C=(Q/c)g_c\). The terms left after that have at most one factor of \(C\) or its derivatives, since only \(P\) applied to \(C D\sigma\) could produce two. The \(X\sigma\) terms have bounded coefficients. This proves (16) directly with the indicated uniform orders.

Commuting (14) with \(X\) once and twice, using \([X,P]=\ell kP+m_s D\), gives
\[
 PV=-DCV+
 \begin{pmatrix}
 0\\ -J_c V_0/b_r\\ -2J_c V_1/b_r-(XJ_c-\ell kJ_c)V_0/(D b_r^2)
 \end{pmatrix}
 +\text{errors}. \tag{17}
\]
The errors here are of size \(E_n\) even after multiplication by any fixed power of \(b_r\), by (14). On a meridian cut at a base point, remove the phase by multiplying by \(\exp(in\int(\omega+C)\,dl)\), with the integral starting at the base. The dephased \(V\) equals \(R_n(l)V_{\rm base}+O(E_n)\), where
\[
 \mathcal J=\int J_c/b_r\,dl,\qquad
 R_n=\begin{pmatrix}
 1&0&0\\
 -\mathcal J&1&0\\
 \mathcal J^2-\int (XJ_c-\ell kJ_c)/(D b_r^2)\,dl&-2\mathcal J&1
 \end{pmatrix}. \tag{18}
\]
All these entries are bounded and differ from the matrix with the last integral deleted by \(O(1/|\mu|)\) in every fixed transverse norm. The base and evaluation points are followed by \(X\) and the integrals use the smooth arclength density in that fixed parameter. The unit phase is removed in values before any matrix differentiations.

**Row bounds.** Write the closed transports as \(PU=M U+L_1 V\) and \(PV=(-DC\,\mathrm{Id}+L_2)V\) modulo errors. By (4), (15), (17) and [rotation.md §3](rotation.md#3-meridian-estimates-at-high-frequency),
\[
 M=O(\Lambda),\qquad L_1=O(b_r),\qquad L_2=O(1).
\]
For example \(X\sigma\) feeds the \(e\) equation with size \(|\mu|/\Lambda^2=b_r\) after scaling. Denote (6) and its first six \(P\) derivatives with the transports substituted by
\[
 A_i U+B_i V=O(E_n),\qquad 0\le i\le6.
\]
Thus \(A_{i+1}=TA_i+A_i M,\ B_{i+1}=TB_i+A_i L_1+B_i(-DC\,\mathrm{Id}+L_2)\). All constants in the errors are uniform. The only transport errors multiplied by unbounded powers of \(b_r\) are those in (17), and in forming (16) a multiple of \(C D E_\sigma\) is harmless by (14). Coefficients on the errors in \(U\) involve only \(A_i\). These formulas and bounds hold on open components without extending any equation across their endpoints.

The homogeneous rows are the **reduced** ones of [M186](../M186/review/modes.md#derivation-and-leading-rows), since \(Hw\) was omitted first. They satisfy
\[
 A_i=O(\Lambda^{d_i}),\qquad (d_0,\ldots,d_6)=(5,5,6,7,8,9,10).
\]
Indeed the leading homogeneous row \(Js\) kills \(M_1\) and each subsequent step adds at most one power. The leading matrix of the first six, divided by their respective \(\lambda^{d_i}\), agrees at the join with the full six-column matrix of [rotation.md §3](rotation.md#3-meridian-estimates-at-high-frequency) since \(H\) is flat there. In particular it is invertible at any chosen point off the turns for large \(N\) throughout a sufficiently short collar. The unscaled coefficient on \(s\) in row 0 is \(JD\) plus a real scalar, by the weight 5 row and weight 3 of \(s\).

Equations (16) and the recursion give
\[
 \frac{B_i}{\mu^{i+2}}=
 (-C/b_r)^i(Q/c)(g_c/b_r^2,0,1)+O(1/(\Lambda b_r)),\qquad 0\le i\le6. \tag{19}
\]
In fact the row-zero remainder is \(O(1/|\mu|)\), and \(A_i L_1/\mu^{i+3}=O(\Lambda^{d_i} b_r/|\mu|^{i+3})\) costs at most \(O(1/(\Lambda b_r))\). Differentiations of coefficients and the \(L_2\) term cost \(O(1/|\mu|)\) after the next division. All these bounds hold also in any fixed coefficient derivative norm, by the same finite recursion.

For high \(N\) at fixed points off the turns solve rows 0 through 5 for \(U\). The matrix multiplying \(V\) in this solution is \(O(\Lambda^5 b_r^7)\), since \(\max_{0\le i\le5}|\mu|^{i+2}/\Lambda^{d_i}\le\Lambda^5 b_r^7\). Its fixed transverse derivatives satisfy the same bound by smooth inversion at the chosen points. Substitute in row 6 divided by \(\mu^8\), keeping the entire resulting coefficient. This gives
\[
 B_{*,n}V=O(E_n),\qquad
 B_{*,n}=(-C/b_r)^6(Q/c)(g_c/b_r^2,0,1)+O_{C^{18}}(1/(\Lambda b_r)). \tag{20}
\]
Indeed the eliminated contribution costs \(O(\Lambda^{10}\Lambda^5 b_r^7/|\mu|^8)=O(1/(\Lambda b_r))\). Multiplying the equation at each point by the unit phase in (18) gives an observation \(B_{*,n}R_n V_{\rm base}=O(E_n)\). The matrix entries, including the remainders, are smooth trial coefficients for fixed \(r\) on the full reference collar. No derivative bound on dephased errors is needed.

## 3. Geometry of the observations

Take the base at one radial turn on the join and follow it by \(X\). With \(G_r=g_c/b_r^2\), the limiting row in (20) after (18) is
\[
 (-C/b_r)^6(Q/c)\,(G_r+\mathcal J^2,-2\mathcal J,1). \tag{21}
\]
We need the following joining facts uniformly on the closed semicircle of directions \((1,r)/b_r\).

1. \(\mathcal J=0\) at both turns. The values of \(G_r\) there differ by an amount bounded away from zero.
2. At alignment \(r=q_B(0)\), and at either limiting direction \(r\to\pm\infty\), \(\mathcal J\) is nonzero somewhere between the turns.

Here are the checks, including the limits. On the known side the vector \(K_r\) in (12) extends in the marking for any real trial \(r\). In physical space its direction is \(T+(\omega+C)D\) since \(Z=R\) there. The lifted azimuthal advance on one poloidal circuit is independent of the level. Indeed \(D=\partial_{\beta_B}\) and the marked poloidal angle depends only on the meridian, with degree one in the chosen orientation. The difference between \(\beta_B\) and \(\phi\) on a meridian contributes a fixed integer winding. Differentiating the integral of \(\omega+C\) with \(X\,dl=-\ell k\,dl\) gives \(\oint J_c\,dl=0\) at the join. This passes to the normalized limits.

Use the unit-strength normalization of the joining jets in [M186 shell check](../M186/review/shell.md#what-must-hold-at-the-join). Scaling \(B\) by a positive flux function scales \(d\psi\) by the same factor and \(Y\) inversely. Thus \(\omega+C\) is unchanged, and \(J_c,g_c\) scale by the inverse factor and its square. For the next display only, use unit-strength variables
\[
 x=\rho^2,\qquad G_0^2=x-A^2,\qquad \zeta=\tau_0(r-q_B),\qquad
 U_0=K_0-x P_0/2,\qquad \psi_\rho=\rho U_0 .
\]
The scalar \(K_0\) here is the first integral of that check. There \(A(2K_0-A^2P_0)\ne0\), using the nonzero pairing and the vertical extremum \(2K_0/P_0>A^2\). One has
\[
\begin{split}
 \omega+C&=(A+\zeta x)/(\rho G_0),\\
 g_c&=\zeta^2/G_0^2+(1+A\zeta)^2/G_0^4,\\
 \frac{\rho G_0^5}{x}J_c
 &=(\zeta'-P_0\zeta)(x-A^2)^2+
 (1+A\zeta)\big[A'(x-A^2)+A(A^2P_0-2K_0)\big]. \tag{22}
\end{split}
\]
The last identity follows by applying \(X-\ell k\) to the first, using \(Xx=2xU_0/G_0^2\), \(k/G_0=A^2U_0/G_0^4+xP_0/G_0^2\), as in [M186, phase geometry](../M186/review/modes.md#outer-phase-geometry-and-the-exceptional-locus). Thus \(J_c\) depends only on \(x\) on the two reflected arcs, and each half integral is zero. Also \(G_r\) is strictly decreasing in \(x\) for all directions, including the limits since \(\zeta/b_r\to\pm\tau_0\ne0\). Compactness gives the uniform gap. In the last identity divided by \(b_r\), the constant term in powers of \(x-A^2\) is nonzero both at \(\zeta=0\) and at the two limits since \(A\ne0\). This proves both facts.

In particular the triples in parentheses in (21) at the turns and at a third point with \(\mathcal J\ne0\) form an invertible matrix for each of the directions in fact 2. One may move the first two points slightly off the turns while retaining invertibility on an open set of directions and levels. The scalar factor in (21) is kept separate at alignment.

## 4. High modes on the entire slab

We first bound the values of \(\sigma_n\) for all sufficiently large \(N\), uniformly in the components. Nothing is required on the complement of \(\mathcal O\), where the values vanish.

### Near alignment

Use three points off the turns as in §3 for \(r=q_B(0)\), followed by \(X\). Form the determinant \(p_n(\psi,r)\) of the three **exact** rows \(B_{*,n}R_n\) on \(V_{\rm base}\). By (18)–(20), it converges in \(C^{18}\) in \(\psi\), uniformly on a fixed neighborhood of this direction, to the determinant of the three rows (21). At alignment the latter has a zero of order exactly 18 in \(\psi\) at zero. Each of the three \(C/b_r\) has a simple zero by \(q_B'\ne0\), the power is six in each row, and the remaining determinant is nonzero by construction. Thus on a sufficiently small **fixed** neighborhood of alignment and on the whole short collar,
\[
 |\partial_\psi^{18}\operatorname{Re}p_n|\ge c_1>0
\]
with constant sign for all \(N\) beyond a fixed threshold. The adjugate is uniformly bounded. This is the transverse determinant test suggested in [M186's additional argument](../M186/review/modes.md#a-shorter-check-at-alignment-using-three-points). Equations (17)–(20) justify the differentiated limit including the inverse and the moving points.

Put \(d_F=F^{1/80}\). For a level in this component at distance more than \(18d_F\) from its lower endpoint take a backward difference of order 18 with step \(d_F\), keeping \(r\) fixed. The integral form of the difference shows that some node has \(|p_n|\gtrsim d_F^{18}\). There \(|V_{\rm base}|\lesssim d_F^{-18}E_n\). Moving back to the original level costs \(C_{m,\gamma}N^{-m}d_F F^{1-\gamma}\) by (2), including the \(X\) derivatives in \(V\). If the distance is at most \(18d_F\), move directly from the flat lower endpoint, costing only the latter error. This works even for the component cut by the last torus of the slab. Take \(\gamma=1/160\). By (18) we have, for every fixed \(m\),
\[
 \sup_l |\sigma_n|\lesssim_m N^{-m} F^{1+1/160}. \tag{23}
\]
All finite differences used values on one component. No power lower bound on the length of any component has been assumed.

### Off alignment, including orthogonality and slopes tending to infinity

On the compact set of remaining directions \(|C/b_r|\) is bounded below on a short collar. In this part we need only two observations. Given any small \(\delta_1>0\), take points close enough to the two turns, off them, so that in (21) the coefficients \(\mathcal J\) at both points are uniformly small and the two \(G_r\)'s retain their uniform gap. Use these fixed points followed by \(X\), shrinking the collar and increasing the lower bound on \(N\) as needed. Divide by the scalar factors in (21), which are uniformly separated from zero. The two by two matrix on columns 0 and 2 then has bounded inverse, while the middle column is arbitrarily small, by (18)–(21). We obtain
\[
 |V_0|+|V_2|\le\delta_1 |V_1|+C_{\delta_1} E_n
 \quad\text{at the base on each level}. \tag{24}
\]
Here the leading gap and the scalar factors do not deteriorate when choosing points close to the turns. The threshold on \(N\) may depend on those points because (20) uses inversion off the turns.

Take suprema **only on the base curve** over one component intersected with the slab. On this curve \(X=\partial_\psi\), \(\mu\) is fixed and \(V_1=\partial_\psi V_0/\mu,\ V_2=\partial_\psi^2 V_0/\mu^2\). If the length is at least \(2/|\mu|\), Taylor expansion one step \(1/|\mu|\) toward the longer side gives
\[
 \sup |V_1|\le 2\sup |V_0|+\tfrac12\sup |V_2|.
\]
Use endpoint limits if necessary. On a shorter interval integrate from \(V_1=0\) at the flat lower endpoint to get \(\sup |V_1|\le2\sup |V_2|\). Choose \(\delta_1\) small enough to absorb in (24). All three values at the base, hence \(V\) on every meridian by (18), are \(O(E_n)\). This step works even when \(J_c\) vanishes identically on the joining level. We need no division by a measure of its size.

### Recovering the other source and derivatives

We have (23) on the whole slab for \(N\) above one fixed threshold. For \(h_n\) use (3) and integrate around the meridian starting at any point. With \(\Theta=\oint\omega\,dl\),
\[
 |1-e^{in\Theta}|\sup_l |h_n|
 \lesssim \sup_l|\sigma_n|+E_n .
\]
At any \(\psi\) compare with a point at distance \(F^{1/320}/N\) toward the longer side of the slab, available by flatness of \(F\). At one of the two levels the factor on the left is \(\gtrsim F^{1/320}\) by the simple shear of \(\Theta\). Return to the original level using (2) for \(\partial_\psi h_n\), with \(\gamma=1/640\). This proves a bound \(C_m N^{-m}F^{1+1/640}\) for both sources everywhere. This displacement may cross components because (3) holds on the whole slab.

For any prescribed finite derivative order use interpolation on the whole slab in \((\psi,\text{meridian parameter})\), taking grids of mesh \(F^\delta\) with \(\delta>0\) small enough that the loss at that order is less than \(1/1280\) in the exponent. Take sufficiently many bounded derivatives for the Taylor remainder, retaining arbitrary \(N^{-m}\) by integration by parts. The grids fit by flatness of \(F\), including one-sided grids at the slab ends. This proves the high-mode source hypothesis of [rotation.md](rotation.md), for example with \(\eta_0=1/1280\).

## 5. Fixed nonzero frequencies

Fix \(n\ne0\) below the high-mode threshold. Constants in this section can depend on \(n\). Use
\[
 Y_0(\xi)=\sup_l (|y|+|d|+|e|+|Pe|+|\sigma|),\qquad
 E_\xi=C_{n,\gamma}F_\xi^{2-\gamma},\qquad \xi=\psi>0 ,
\]
in this mode. Take \(0<\gamma<1/2\). We show on every level that
\[
 \sup_l\big(|u|+|Xy|+|Xd|+|Xe|+|X(Pe)|+|X\sigma|\big)
 \le C_n\,\xi^{-1}(Y_0(\xi)+E_\xi). \tag{25}
\]
All the preceding quadratic errors and fixed-mode transports at that level may use \(E_\xi\) by the shorter-slab observation in [proof.md §2](proof.md#2-the-rotational-jet-and-the-departure).

On the complement of \(\mathcal O\), or components where \(nr\notin\mathbb Z\), the two sources in this mode have zero jets. Use the zero of \(H\) and the estimate in [rotation.md §2](rotation.md#2-transverse-estimate) on this single meridian. This proves (25) even without the \(\xi^{-1}\).

On all other components (5), (15) and the small \(H\) of §1 imply
\[
 (inJ+c_u)u+(Q/c)X\sigma=O_n(Y_0+E_\xi) \tag{26}
\]
where \(c_u\) is the real undifferentiated coefficient in (5). By (4), (5), (15) and \(X(Pe)=P(Xe)+\ell kPe+m_s De\), the left side of (25) is at most
\[
 C_n\left(Y_0+E_\xi+\sup_l(|u|+|h|+|X\sigma|+b_r^2|\sigma|)\right). \tag{27}
\]
Indeed \(Pe\) stays a datum, and \(P\) on the extra \(Xe\) source uses (14) once, costing at most \(O_n(b_r^2)\) on \(\sigma\) and a bounded error by the extra decay in (14).

### Large slopes at fixed frequency

It is important here that (20) used large \(N\). We give a separate elimination when \(|r|\) is large with \(n\) fixed. Put \(V_*=\sup_l |V|\) on the current meridian. By (26), the nonzero imaginary part \(nJ\), and (14) with \(|C|\gtrsim b_r\),
\[
 \sup_l(|u|+|h|)\lesssim_n Y_0+b_r V_*+E_\xi .
\]
In **row 0** solve for the unscaled \(s\) using its coefficient \(JD+\text{real}\) from §2. Equation (16) bounds its forcing by \(C_n b_r^2 V_*\). Hence
\[
 \sup_l |U|\lesssim_n Y_0+b_r^2 V_*+E_\xi . \tag{28}
\]
Use **row 6** divided by \(\mu^8\) directly. Its \(U\) coefficient is \(O_n(b_r^{-8})\) and (19) has remainder \(O_n(b_r^{-1})\). Choose the three points of §3 for each limiting direction. After dephasing, the three leading rows (21) have bounded inverse near that end of the direction semicircle on a short collar, since \(C/b_r\) is bounded away from zero there. Equations (18), (19) and (28) give
\[
 V_*\lesssim_n b_r^{-1} V_* + b_r^{-8}(Y_0+b_r^2 V_*+E_\xi)+ E_\xi .
\]
For the required weight on the last error one can keep the extra \(b_r\)-decay explicitly. In (18) the integrated errors are \(O_n(b_r^{-j} E_\xi)\) for any fixed \(j\) because only (17) is integrated. The row-6 error before division is \(O_n(E_\xi)\), uniformly by §2. Thus the last error displayed can be taken as \(b_r^{-8} E_\xi\). Absorption for \(|r|\ge R_n^0\) sufficiently large now gives
\[
 b_r^2 V_*\lesssim_n Y_0+E_\xi .
\]
This controls (27) without the singular factor. In this step the estimates were on one meridian, with no differentiation of \(U\) in the transverse variable to infer smallness of \(s\).

### Bounded slopes at fixed frequency

Only finitely many remain because \(nr\in\mathbb Z\) and \(|r|\le R_n^0\). For each use the following argument of [M186, fixed modes](../M186/review/modes.md#fixed-modes). On a cut meridian with base \(l=0\), (4) and the first differentiated equation in (17) express \(u\) and \(X\sigma\) to error \(O_n(Y_0+E_\xi)\) as constant amplitudes times
\[
 E_0=\exp\int_0^l(p_u-in\omega)\,dl,\qquad
 E_1=\exp\left(-in\int_0^l(\omega+C)\,dl\right),
\]
respectively. All moduli and inverse moduli are bounded. In (26) divide by \((Q/c)E_1\). The coefficient of the first amplitude is, up to errors flat in \(\xi\),
\[
 in\,\frac{2P_0(\xi)}{b(\xi,0)^2}
 \exp\left(in\int_0^l C\,dl\right). \tag{29}
\]
Here realize \(\Phi\) in \(P_0=p'+\Phi'/2\) by the squared strength along a reference transverse curve. For the calculation in the joining jets, \(p_u=2g\), \(J c/Q=2P_0/b^2\) and \(c_u=0\). Indeed [X155 (22)](../X155/geometry.md#1-the-analytic-data-needed-on-a-single-meridian) gives \(j_u=XL+\ell kL=(A'\Phi+A p')/b^3\); in these jets \(\chi=0,\ \alpha=-g,\ (j_*)_u=0\). Commuting on \(y\) in (4) gives \(c\,c_u=(\alpha-p_u)j_u-Tj_u=0\). Integrating \(p_u=2T\log b\) gives (29).

If \(r\ne q_B(0)\), two sufficiently close fixed arc points separate the two amplitudes since \(C\) is nonzero on the join. If \(r=q_B(0)\), \(C\) vanishes there with first derivative of one strict sign by (13) and \(q_B'\ne0\). The separation at two such points is then at least \(c_n\xi\). Also \(|C|\gtrsim_n \xi\) in both cases after shrinking. Thus
\[
 \sup_l (|u|+|X\sigma|+|h|)\lesssim_n \xi^{-1}(Y_0+E_\xi)
\]
using (14) directly on \(h\) with \(|\sigma|\le Y_0\). There is only a single loss of \(\xi^{-1}\). Equation (27) proves (25) uniformly over this finite set. The finitely many low frequencies admit a common collar.

### Integration

The fields in (25) are derivatives of global smooth functions except for \(u\), which is bounded there as well. Integrate the five derivatives from zero along \(X\), then take suprema. The inequality
\[
 Y_0(\xi)\le C_n\int_0^\xi (Y_0(t)+E_t)\,\frac{dt}{t}
\]
holds regardless of how many components occur. Flatness gives \(E_t\le C_{n,M}t^M F_\epsilon^{3/2}\) for each \(M\), by splitting off \(F_t^{3/2}\). Choose \(M>C_n+2\) and take the finite supremum of \(\xi^{-M}Y_0(\xi)\) on the slab, finite by flatness of all departure fields. Absorb \(C_n/M\) times this supremum. We obtain \(Y_0(\xi)\lesssim_{n,M}\xi^M F_\epsilon^{3/2}\), and (25) bounds \(u\) with only one power less. Thus for each of the finitely many modes \(v_n=o(F_\epsilon)\) uniformly. Together with §4 this proves estimate 2 of [proof.md](proof.md).
