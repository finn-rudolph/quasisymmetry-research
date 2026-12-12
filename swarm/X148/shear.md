# Active pressure and formal shear through the whole tube

**CLAIM, formal in one parameter.** Either the QA example in [pressure.md](pressure.md) or the QH example in [helical.md](helical.md) extends to **all orders** in a parameter $\eta$ with the same QS helicity, the same selected transform $m$, and a nonzero first derivative in $\eta$ of $d\iota/d\psi$ on that torus. Pressure already has nonzero flux derivative at order zero. The coefficients are smooth through the axis and on one common exterior collar. This supplies no exact equilibrium at $\eta\ne0$.

This is a use of the drift formulation of [X144](../X144/formal-shear.md), with a different zero-order equation. Since pressure is active from the start, the mean equation determines the flux label at each order with a constant pivot. There is no need to tune an additional limiting phase.

## 1. Drift equations

Fix $m$ sufficiently large **first**, and keep $u=m^{-2/3}$ fixed. Denote the new unknown label by $S_*$, the distinguished value by $S_b=1/2$, and put
\[
 H(S_*)=1+2u S_*,\qquad R=a(S_*),\qquad
 p'(S_*)=-R R'/H,\qquad \rho(S_*)=S_*-S_b.
\]
The action profile is the same as in the pertinent branch, allowing its parameter $\gamma$ to vary. Primes on profiles refer to $S_*$. In this file $R$ denotes action. On the label disk solve formally for a time-independent vector $w$ by
\[
 \begin{split}
 V&=X_\tau,\qquad W=V+X_y w,\qquad h=W\cdot V,\qquad
 \beta_i=W\cdot X_i/h,\qquad
 \mu=\log(\det(V,X_1,X_2)/(\epsilon^2 h)),\\
 \Omega&=\epsilon^2 R e^{\Pi\mu}\,dy_1\wedge dy_2,\qquad
 \iota_w\Omega=-\eta\rho(S_*)\,d_y S_*,\qquad
 B\circ X=R W/h .
 \end{split}                                                     \tag{1}
\]
This is triangular as a series in $\eta$, since $w=0$ at order zero and the defining equation after division by the positive coefficient of $\Omega$ has an explicit $\eta$. The coefficient equations preserve the joint reflection: $w$ reverses as a velocity under the reflected time, because the disk reflection changes the sign of the area form.

Require $Q\mu=0$. Then the flux two-form $\Omega-d\tau\wedge\iota_w\Omega$ is closed, and $B^\flat=R(d\tau+\beta)$. The force equation is equivalent to
\[
 \partial_\tau (R\beta)-d_y R+\iota_w d_y(R\beta)
                                =-(R'/H)h\,d_y S_* .              \tag{2}
\]
The $\tau$ component follows by contracting with the flow direction, since $w S_*=0$. Write $\lambda=d_y\Pi(R\beta)/\Omega$ for the ratio of the disk two-forms. Use the mean and oscillating equations
\[
 \Pi h=H+\eta\,\rho\,H\lambda/R',\qquad
 Q\beta=-\frac1R\partial_\tau^{-1}Q
     \left[(R'/H)h\,d_y S_*+\iota_w d_y(R\beta)\right].           \tag{3}
\]
Indeed the first condition implies the mean of (2) everywhere including at the critical point. All primitives are centered in time, and the flux density and $R'$ are nonzero. At $\eta=0$ the mean equation gives $S_*=(\Pi|V|^2-1)/(2u)=S$. Since $\beta=m\epsilon^2 b$ there, the second equation is exactly the covector equation of pressure.md. At order $n$ the new coefficient of $S_*$ is the coefficient of $S$ from the current geometry plus known lower-order terms divided by $2u$. The difference $S_*-S$ through this order is already known before finding the new geometry. Similarly all dependence of (1),(3) on $w$ uses only previous orders. This proves formal elimination of the label and drift in Cartesian variables throughout the disk.

## 2. Selection and phase

For formal inversion use $(|V|^2-1)/(2u)$ in the boundary strength equation, with its mean still required to be $1/2$. Use (7) of pressure.md or (4) of helical.md but **evaluate**
\[
             \mathcal D_{\rm actual}
                  =\partial_r S_* /(r e^{\Pi\mu})\qquad(r=1) .    \tag{4}
\]
Use $b_s=V\cdot X_s/(m\epsilon^2 |V|^2)$ there. In the QH problem keep the projection omitting $\cos(s+t)$ and the scalar stress equation, using (1) for the volume field.

The boundary is indeed $S_*=S_b$. Induct on order. The mean of $|V|^2$ is $1+u$ there; $w$ through order $n$ vanishes there if $S_*-S_b$ vanishes through order $n-1$, by (1). Thus the mean of $h$ there is $1+u$ through order $n$ as well. By (3) this gives $S_*=S_b$ through order $n$. Now (2) along the circle says the tangential covector is independent of time. The density of $\Omega$ in the $(S_*,s)$ coordinates is $\epsilon^2 a_b/\mathcal D_{\rm actual}$ there. Hence (4) yields exactly the required spacing of the angles. The QH stress identity follows coefficientwise by the product rule and integration by parts as in helical.md, so the omitted row follows as well. The coefficient of the missing scalar error in that elimination is nonzero at the fixed base.

For use with the disk inverse, the normal derivatives in (4) need care. At $\eta=0$ the limiting expression in arbitrary geometry is $\widehat{\mathcal D}=S_r/(r e^{\Pi\mu})$. For a variation with zero derivative of the **two closed bulk residuals and the mean boundary residual**, the derivatives of $\widehat{\mathcal D}$ and (5) of [pressure-collar.md](pressure-collar.md) agree. Indeed their equality was derived using only these equations and their differential consequences. Those same substitutions hold over the dual numbers, including $S_s=0$, $T b_s=0$ and $Q\mu=0$ to first order. In particular the projected stress replacement and both choices of waveform need no differentiation of the desired profile across the surface.

Consequently the inverse in [pressure-inverse.md](pressure-inverse.md) or §5 of helical.md also solves the system with the actual normal formula, at a possible extra loss of derivatives. To see this, first lift the prescribed closed bulk and mean boundary data by that inverse with arbitrary other data (say zero). Evaluate the difference of the actual and tangential linearizations on this lift, including in the stress row if present. Subtract this difference from the original right side and solve by the same inverse. The subtracted rows have no bulk or mean trace component: phase variation is multiplied by a time derivative of a periodic waveform, with zero mean. The new solution differs from the lift by a homogeneous variation in those rows, so its difference of phase evaluations is exactly the one already subtracted. This proves the assertion for unrestricted smooth data with the imposed reflection. The inverse can spend an arbitrarily small angular width for each solve.

## 3. All orders and a common exterior collar

At order $n>0$ use the elimination in §1, evaluate the inhomogeneity of each equation on previous coefficients, and solve with §2. All terms involving drift or the label difference are known, even after spatial differentiation. The operator on the new geometric and scalar coefficients is the same closed derivative at the exact base, with (4). The equations have smooth coefficients and each step needs only finitely many derivatives from the preceding steps. Choose summable positive strip decrements leaving a common positive width. Analyticity of (4) of pressure.md on the relevant range ensures that evaluation of the action profile at a nonradial label causes no difficulty. The nondegenerate minimum of $S_*$ and its position persist as formal series by the ordinary implicit equation for the critical point.

Here are details on extending the coefficients past the initial circle. For a general geometry put $h^X=|V|^2$ and let $\mu^X,\widetilde b^X$ be the two closed expressions of pressure.md. At each order the equations of §1 give $Q\mu^X$ and $Q\widetilde b^X$ as known sources involving only lower orders, since all corrections to the closed operator have an explicit drift factor after label elimination. The profile parameter at the new order may be treated as a known scalar from the disk solve. In the radial system (1)–(4) of pressure-collar.md, call the sources $e,f_r,f_s$ for $Q\mu^X,Q\widetilde b^X_r,Q\widetilde b^X_s$. Use $k=k_0\exp(e)$ with $k_0$ independent of time, $b_r=b_0+f_r-cP S_r$, and prescribe the projected right side of its (4) to equal $\partial_r f_s-\partial_s f_r$. These substitutions ensure that all three projected equations hold if the tangential one holds initially. Use the original mean gauges, extended by the solved $q$. Linearization in the new order gives the same invertible radial system at every step, with inhomogeneities from already determined orders. The coefficient of the radial evolution for $(V,X_s)$ has the width bound $C/(b'-b)$ for $b<b'$ by the primitive argument of pressure-collar.md. The constant depends only on the base.

One can keep a common radial interval as follows. Choose decreasing angular intercepts $b_n$ below the initial widths with positive limit $b_\infty$, allowing a positive margin at each finite step. Require all coefficients through order $n$ on each strip narrower than $b_n-K(r-1)$, $1\le r\le1+b_\infty/(2K)$, with $K$ sufficiently large fixed. Use the integral series for the linear evolution, allocating $K(r_2-r_1)$ of width between $r_1$ and $r_2$. The $j$-fold ordered integral of the homogeneous derivative operator has bound $(Cj/K)^j/j!$ by equal width subdivisions. It is summable for $K>e C$, with $e$ Euler's number. For the integrated inhomogeneity begin that bound at its integration radius, using the additional previous-order margin for the finitely many derivatives on known data. This gives smooth solutions on the indicated intervals, reducing the common interval for the base once if necessary. Radial derivatives on each smaller strip follow by the equation, and the radial jets from both sides agree by differentiation of the same evolution at the boundary. The algebraic reconstruction of $w,S_*$ works on this collar as well.

## 4. Shear and limitation

Define $\psi$ as enclosed section flux divided by $2\pi$. In the angle $\alpha$ normalized by $\Omega=d\psi\wedge d\alpha$, (1) gives
\[
 \iota=m+\frac{\eta\rho(S_*)}{\psi'(S_*)},\qquad
 \left.\frac{d\iota}{d\psi}\right|_{S_b}
                         =\frac{\eta}{\psi'(S_b)^2}.             \tag{5}
\]
The orientation follows from $\iota_{\partial_\alpha}\Omega=-d\psi$. The coefficient of $\eta$ is nonzero. The pressure derivative on the selected torus is nonzero already at order zero. No shear is present in the exact examples of pressure.md and helical.md.

A gap to exact shear is the term $\iota_w d_y(R\beta)$ in (3), which costs a meridional derivative in the coefficient recursion. In normalized angles the transport on the annulus has frequency $nm+j\eta\rho/\psi'$ on mode $(j,n)$, so there are crossings on both sides of the design leaf accumulating at it for fixed $n\ne0$ as $|j|\to\infty$. No finite-order recursion at $\eta=0$ decides the range conditions there. See also [X144, resonances.md](../X144/resonances.md) for the corresponding scalar test and a cylindrical example. The finite-regularity result of [EPT §8](https://arxiv.org/pdf/2611.21574) does not provide a smooth inverse for this large-spin, strong-action profile or the added trace. I do not claim convergence of these series.

