# Independent checks of the X143 proofs

I use the notation of [one_radius.md](../one_radius.md) and [band4.md](../band4.md). All input statements refer to the actual chosen recursion and to real equilibria, with conjugate columns paired. We can work over the complex numbers when differentiating. Constants below are uniform on a fixed bounded background ball and for a fixed finite set of sectors, with Sobolev orders fixed as in the lane.

## From force balance to the physical test

In magnetic time let $b=X_t\cdot dX$ on the label plane. The two transverse components of $J_{\rm current}\times B=\nabla p$ give
$\partial_t b=d(p+F)$, with $F=|X_t|^2$. This and the axis values give $\langle F\rangle_t=1-p$ and time independence of $db$. The three basis vectors are independent by the determinant equation, which also gives zero divergence. On a pressure leaf the two closed forms are $Fdt+A\,d\alpha$ and a constant multiple of $J\,d\alpha$, the latter by contracting the volume with $B$ after factoring out the level differential. Indeed the polar area is $r r_s\,ds\,d\alpha$. The normalized ratio is unchanged if the **level** is reparametrized.

The two forms have nonzero wedge integral, so their periods give torus coordinates after a constant linear change. In these coordinates both forms are constant, and the direction of $B$ is constant. A direction preserving $F$ has rational slope if $F$ varies, by density of irrational orbits. This proves the equivalence with the angular test including the primitive-integer condition. The parallel possibility would imply $F$ is constant on each line, hence constant on this torus by its mean. A constant transverse direction can be scaled to $(\partial_\alpha+v\partial_t)/J$. Its first form evaluation must be constant. If it preserves $F$, differentiation of $A+vF=CJ$ in $t$ gives $F v_t=0$, so $v$ is a label function. Conversely $S=0$ with the lane's averaged $v$ makes the first form evaluation constant by $A_t=F_\alpha$ and the prescribed mean. This checks both equations without differentiating QS normally to the torus.

The leading field is $e_\phi+(-a_2,-a_1,2a_1)$ in frame components. The second time coefficient is $-z+O(|z|^2)$ in the original labels and has winding one around the axis. The equation for $f_m$ gives winding $-m\langle v\rangle_\alpha$ when nonzero, forcing $\langle v\rangle_\alpha=-1/2$. For the paper's example the square of the first correction and the axisymmetric second correction combine to give $4a_1^2$. The free term adds $-\epsilon(\cos3t+\sin5t)\Re\zeta^2$. Only the latter contains time nine, with coefficient $i\epsilon z^2/4$. Displacing the linear term by the cubic pressure affects only time $\pm2$. These checks agree with [calculation.md](../calculation.md).

## Fixed analytic field

At the first degree $N$ beyond radial symmetry in rotating coordinates, project away sector zero. The highest new derivative of the volume is the planar divergence. The force variation is $-d(\partial_t w_\phi+2w_1)$, and $db$ gives the linear wedge identity also checked below. Consequently the new pressure $P$ fixes the curl up to a label polynomial. The radial quadratic pressure coefficient is $-2$ since the averaged force source is $-3|y|^2$, the preliminary radial component at sector zero has zero time average, and the mean pressure correction to that component is $p_2/4$. In sector zero the degree-one curl has no mean freedom.

If $P$ is nonzero at degree two, the leading amplitude of $f_2$ varies on the limiting ellipse. At larger $N$, the first nonradial change of its modulus on the pressure contour is $s^{N-1}P/4$ with $P$ evaluated on the unit circle. This follows by differentiating the modulus of the lower, equivariant $f_2$ with respect to radius. The derivative tends to one. Direct field terms of order $N$ cannot remove that earlier effect. Thus $P=0$ along the induction.

With $P=0$, rotate the time-independent curl back to label space. Its negative co-gradient Poisson primitive is a divergence-free label displacement whose flow removes this curl. The particular inverse commutes with planar rotations. Time shifts remove the tangential mean. In the two residual Cauchy–Riemann components, the positive sign has tangential coefficient $2i/m$ and no $m=0$ term by averaging the force. At $m=-2$, rotating the divergence-free label vector $(1,i)z^N$ gives precisely this full column, including $-i$ in the tangential component. The conjugate removes its reflected partner.

A displacement $s^Nh_L e^{iL\alpha}$ changes the normalized polar density by $(N+1)s^{N-1}h_L e^{iL\alpha}$ for $L\ne0$. Acting on the leading strength, the displacement gives $-L h_L$ on both second-harmonic rows and the density gives $\pm(N+1)h_L$. The field term is $kc$ since the homogeneous strength change is $-2w_1$. For the remaining $m=2$ column take $L=N-1$. The opposite row has coefficient $-2N h_L$ and no direct field term. Thus it kills the shift and the first row kills the column. Conjugation and the distinct direct frequencies exhaust the inputs. Finite compositions suffice because each higher-order change fixes all previous jets. Pushing forward through any finite order gives zero Taylor series for the Lie derivative of the physical field by axial rotation. Analyticity gives symmetry.

For interior accumulation, use the analytic vector of [germs.md](../germs.md) lines 52–56. A local product chart at the limiting regular torus lets one apply the one-variable identity theorem at every point of a common transverse patch. Near the axis $G=B\cdot\nabla F$ is nonzero somewhere on each small torus. There the quotient $D/G$ is constant locally, so $D-C_*G$ vanishes on the whole connected analytic torus. The closed coframe then gives the transverse condition. This argument allows different helicities on the accumulating tori. It says nothing about attaching a merely smooth continuation.

## Convergence and the analytic loss

At degree $N$, the volume and wedge sources with two positive degrees adding to $N+1$ have both indices at least two when the unknown jet is removed. Scaling $X=X_0+rU$, $p=r\pi$, $y=r u$ thus leaves an unscaled product of **two tails**. The force source and the three-positive-degree part of the determinant each have one extra $r$. The sector estimate follows since a product of factors of positive degrees $j_i$ costs at most $K\sum(j_i-1)$, and all solves preserve sector. Converting the frame to Cartesian adds at most one to $|m|\le 2N+K(N-1)$.

I checked the coefficient norm step by multiplying two monomials and summing the binomial convolution. An inverse Laplacian on degree $l$ changes the norm by $1/[4(l+1)(l+2)]$. A transverse derivative costs at most $2l$. A second time derivative costs at most $(K+3)l$ times the norm of the first. In $NE$ this pays for $X_{j,tt}$ and the other degree factor pays for the radial contraction. In $\partial_t J_*$ the extra derivative hits just one factor. In the wedge source the primitive already pays for the next time derivative. In the pressure correction only the rotating derivative coefficients carry time dependence. With weight $T^{N-1}$ the two-tail product has the exact product weight, the other two products cost $|r|T$, and the input costs at most $C_K N^2 T^{N-1}|d_N|$. This gives the partial-sum inequality of [analytic.md](../analytic.md), including the base $N=2$. Its induction has a strict margin after increasing $A$ and shrinking the ball. A further fixed margin in $T$ controls all the needed derivatives. The formal force argument only uses that the new harmonic has zero divergence and curl. At $r=d=0$ the two-tail term has zero derivative, so $\pi_d=-4\langle H_1\rangle_t/3$ there. Local invertibility is uniform from the common axis jets and derivative bounds. Separate disjoint axis arcs using compactness, then use uniform local injectivity on short arcs.

For a nonaxisymmetric input direction and complex parameter $\tau$, Taylor expansion of $\pi$ about the background gives, after dividing by $r$,
\[
 \|\Delta(p/r^2)\|\le C(|\tau|x_0/r^2+|\tau|x/r+|\tau|^2 x^2/r^3).
\]
The first term uses only time zero and the second uses that the background and $r$ are both $O(r)$ in the scaled variables. Thus $|\tau|Y\le\eta$ suffices for uniform inversion at the actual level. In scaled variables $J$ is the normalization of $-\rho/\partial_\rho(p/r^2)$, so no derivative with respect to the input radius is needed. On slightly smaller fixed strips $F-1,A,S=O(r)$ and $v=O(1)$. The order-two and order-three Taylor remainders are bounded by $C rY^2$ and $C rY^3$ respectively for $Y<\eta/2$. Analytic estimates on the strips give any fixed angular Sobolev order. This verifies (A), including its dependence on the contour.

## Disk estimates and the first pressure correction

Here $D=2\partial_\beta+ik$ acts by Lie derivative on forms, $T=D+K_0$, $k=-2\lambda<0$. In this section $b=T_bU$ is the background vector. I obtain the following factorization directly from force balance, using skew symmetry of $K_0$ to differentiate scalar products,
\[
 dG=D\big[TV\cdot dU-(b-e_\phi)\cdot dV\big]
     +2\big[(T_b^2U+e_R)\cdot dV-TV\cdot db\big].
\]
Both brackets are bounded by $CrV_q$ in $H^{q-1}$ for $q=p,p+1$. On the disk $D^{-1}D=Q$ and $\Pi D=0$ by averaging the rotation action, also on one-forms. These operators commute with $d$ and are bounded at these orders. Thus $D^{-1}G$ is controlled in $H^q$ since its value is fixed at zero. For the other potential one can avoid integration altogether. The average of $2b\cdot TV$ is $-P$, so integration by parts gives
\[
 \Pi G=-2\Pi((b-e_\phi)\cdot TV)=2\Pi((T_b^2U+e_R)\cdot V).
\]
This also gives the required bound immediately.

The linearized Jacobian multiplied by $r$ has the two leading transverse columns $e_R,e_z-e_\phi$ and middle column $e_\phi$. Replacing the transverse columns gives $j$, and the middle replacement $rTV$ and all other changes cost $CrV_q$ in $H^{q-1}$. For the wedge set $U'=(U-e_R)/r-U_1$, $b'=T_bU'$. The entire remainder after removing the first jet is
\[
 D(dU'\cdot{\wedge}dV)+2dV\cdot{\wedge}db' .
\]
Both undifferentiated products have the same $CrV_q$ bound. Writing $V=(u,v,w)$, the first-jet wedge is
$-u_1+v_2-2w_2+(Du-v)_2+(Dv+u)_1-(Dw)_1$,
where subscripts are coordinate derivatives. This is $-D(w_1-u_2)-4j+\partial_1(G-P)$. The $P$ term cancels in the equation for $c$ since $D\partial_2 P=2\partial_1P$. Contracting the first bracket of $dG$ with a coordinate vector before applying $D$ differs by only a fixed zeroth-order term. The omitted mean of the curl vanishes in the chosen gauge. This verifies (2) without a derivative loss.

The Dirichlet Poisson inverse with the indicated Taylor subtractions is bounded by the disk elliptic estimate and point evaluation, since $p>K+10$. At angular index $n$ the correction from the boundary is a multiple of $\rho^{|n|}e^{in\beta}$, removed for $|n|\le K+4$. A homogeneous monomial particular solution is divisible by $Z\bar Z$ with $Z=x_1+i x_2$. Thus the low inputs in (5) are exact. The pressure inverse is exact on its entire angular index. Applying $\Pi$ to $\partial_2^2\mathcal LP$ retains half the Laplacian, giving the factor $2/3$ in (4). The residual harmonic pair has boundary norms equivalent to its disk norms with the half-order trace shift, by harmonic extension or integration of the powers of $Z$ and $\bar Z$. Substitution gives $\|V-V^{(0)}\|_{H^q}\le CrV_q$ and (6) by absorption.

All the defect operators above act on $V$ alone. Their order-$r$ Taylor terms use just $U_1,U_2$, and the bounds on the remainder are $Cr^2 V_q$ by the same product estimates. Replacing $V$ by $V^{(0)}$ in those terms costs $Cr^2 V_q$. The displayed formula for $\Pi G$ and the formulas for $c,j$ therefore suffice for (7). The operations shift angular indices by only a bounded amount at this order, followed by projection to a fixed index. This proves the finite dependence on $h_n$. An order-$r$ expansion of the strength at a **fixed** output row follows in the same way, either using (3) or $D^{-1}G$ and one tangential derivative. The $H^{p-1/2}$ trace followed by this derivative still bounds every fixed row. No estimate of arbitrarily high Taylor jets by $V_p$ enters here.

## Moving surface and critical coefficient

The contour moves by $q=-P(1)/p_0'(r)$. The variation of the log density is
\[
 q/r+q_r=-P_r/p_0'+P(p_0''-p_0'/r)/(p_0')^2 .
\]
Its scalar amplitude is $a_1/r+O(V_p)$ since $P_r=r^{-1}\partial_\rho P$ and $p_0''-p_0'/r=O(r^2)$. Angular normalization contributes no constant for $k\ne0$. In the mean of $\delta A$ the only unsuppressed fixed-circle term would be $\Pi\partial_\beta V_\phi=0$. The radial terms cost $O(r|q|)$ since both mean background factors vanish at zero. Hence $\delta v=-a_1/(2r)+O(V_p)$ in amplitude. The transport operator multiplies any sector-$k$ term by $\lambda$ after division by $i$. The two contour coefficients are therefore $-\lambda a_0\pm a_1$, with plus on the upper row.

On fixed output indices $\mathcal F=-2V_1-2P+O(rV_p)$ follows from $G$ and $b-e_\phi=O(r)$. The two contour rows give $|a_0|+|a_1|=O(E+V_p)$ first, hence $h_\lambda=O(r(E+V_p))$ from (6). The leading pressure-induced terms in $V_1$ are now also of that size. Ordinary fixed rows control their $h_n$ by $e=E+rV_p$ up to a constant. The lower exceptional input is absent by the fixed leading data or the gauge.

I derived the exceptional coefficient again using both components of the original force and the determinant and wedge, solving directly for the polynomial components in the rotating frame. See [rows.py](rows.py) and [its exact output](rows.txt). Suppress $e^{ikt}$ and set $N=\lambda+1$, $u=h_N$. For $u=1$ the leading perturbation is $(1,i,i)Z^N$. At the next order the force potential, volume source and wedge source divided by $Z^N$ are
\[
 2\bar Z,\quad 4N-3+N(1-8\gamma)\bar Z/Z,\quad -48N\gamma\bar Z/Z.
\]
There is no dependence on the opposite background amplitude. For pressure coefficient $P_1 Z^N\bar Z$, the complex components $L=(V_1-iV_2)/2$, $R'=(V_1+iV_2)/2$ obey $4\partial_{\bar Z}L=\operatorname{div}-i\operatorname{curl}$ and $4\partial_Z R'=\operatorname{div}+i\operatorname{curl}$. At $Z^N\bar Z$ the two coefficients at first order are $2-3N+P_1/8$ and $-1+12\gamma+P_1/8$. Thus the mean-force equation is
\[
 2(1-3N+12\gamma+P_1/4)+P_1=2,\qquad P_1=4N-16\gamma.
\]
The strength at label $N-3$ contributed by this correction is $N(N-1+12\gamma)/2$. Separately, a unit time-zero input of degree $\lambda\ge2$ has leading pressure coefficient $-4/3$ and contributes $-\lambda/3$ to that same strength row. These identities use only polynomial divisions by nonzero integers at the stated degrees. The code checks the complete substituted equations.

Thus the upper $S$ coefficient is $P_1/2-2\lambda=2-8\gamma$, because $\partial_\rho-\lambda$ annihilates the leading pressure and multiplies its first correction by two at the boundary. For small backgrounds it is bounded away from zero. This controls $u$ by $O(e)$, then both $a_i$ and $h_\lambda/r$ by that same bound using (7). For arbitrary bounded backgrounds and $\lambda=1$, the possible pressure is cubic to this order. The lower equation controls $a_1+a_0$ and $a_1=3a_0+O(e)$, again sufficient.

For $\lambda=2$, modulo $O(e)$ the rows give $a_0=-u$, $a_1=\lambda u$, $h_\lambda/r=3(N+1-4\gamma)u$. At label $\lambda-2=0$ the displacement and velocity terms combine into $2r(1-2\gamma)(\lambda a_0+a_1)=O(re)$. The remaining errors are $O(re)$ since the background harmonic starts at $r^2$ and the fixed-label terms at first order apart from $u$ involve finitely many $O(e)$ inputs. The row coefficient of $ru$ is
\[
 \lambda\big[N(N-1+12\gamma)/2-\lambda(N+1-4\gamma)\big]
 =-10+52\gamma .
\]
Adding $13/2$ times the upper coefficient gives $3$ for every complex $\gamma$. Hence $r|u|\le C(E+r^2V_p)$. In particular no small-denominator estimate in $1-4\gamma$ is needed.

For $\lambda=3$ the same computation with the degree-two gauge absent gives $-27+108\gamma$ at label one. This vanishes at $\gamma=1/4$ and is proportional to the upper coefficient. This extra observation concerns only the displayed linear order. At larger $\lambda$ the row $\lambda-2$ itself can have an ordinary input.

## Boundary estimate

There is a useful exact simplification of the differentiated first form. Write $b=2U_\beta+K_0U$, $T=2\partial_\beta+M$. Substitution into $D\mathcal A=\partial_\beta(\mathcal F+P)$ cancels the two terms involving $U_\beta\cdot MV$ and gives
\[
 Q\mathcal F=Q(8U_\beta\cdot\partial_\beta V-2K_0U\cdot M V)
                         +2ikD^{-1}\mathcal F.
\]
The projected pressure has disappeared since $DP=0$. The constant part of $K_0U$ gives $-2(V_1+ikV_\phi)$. On the boundary $D^{-1}$ gains one angular order with constant depending on $k$. Thus
$D^{-1}\mathcal F=2V_\phi+2D^{-1}V_1+O(rV_p)=V_\phi+O(rV_p)$ in $H^{p-1/2}$, using (2) and (4). This cancels the term in $ikV_\phi$. Also $\Pi\mathcal F=-P$, and $h_\lambda=O(r(E+V_p))$ already suffices to discard the low projection at cost $O(r(E+V_p))$.

For the derivative term, the next background coefficient costs $O(r^2 V_{p+1})$. The pressure and defect parts of $V_\perp-H$ in $H^{p+1}$ cost $O(r(V_{p+1}+E))$ by (6) and the low bound on $h_\lambda$. Also (4) bounds $\partial_\beta V_\phi$ on the boundary in $H^{p-1/2}$ by $C(V_p+rV_{p+1})$. Multiplying these derivative errors by $r$ is enough. The surviving part is $8r(-\sin\beta,\cos\beta)\cdot\partial_\beta H$. At label $\sigma l$ this is $-8rl h_{\sigma l}$ at $\sigma(l+1)$ on either sign $\sigma$. This checks (13), including the direction of the shift.

Conjugate by the lane's polynomial weights. For $l>2$ the difference of consecutive shift weights is at least $2r$ by the derivative formula
$4r(1+1/(a+l))^{b_*}(1-b_* l/((a+l)(a+l+1)))$.
At $l=2$ the missing weight is zero. Hence the difference of the squared norms for $I+L$ and $I+L^*$ dominates $c r^2\sum l|x_l|^2$. If there is appreciable cancellation of the identity, the cross term forces $r\sum l|x_l|^2\gtrsim\|x\|^2$. Otherwise the bound is immediate. This proves the $\sqrt r$ estimate. Using $\|Lx\|\le\|(I+L)x\|+\|x\|$ includes the weighted extra derivative. The boundary result and (6) now give (1) after absorbing $CrW_*$. With the exceptional $u$ retained, omit its input and the two contour output rows $1,3$. The only lost shifted output on the remaining inputs is $8r h_2$ in the $I+L_r$ normalization. The removed $u$ costs $12r|u|$ outside those rows. Restoring its fixed norm proves (22). No finite-section lower bound is required.

## Closing the nonlinear estimates

The raw inputs can be extracted even when the disk Poisson inverse has changed the high harmonic coefficients. In the monomial inverse construction the preliminary $L$ component from div and curl defects contains $\partial_Z\Delta^{-1}$ and has no pure $Z^N$. The pressure correction has pure part $P/8$ there, from $\partial_Z\partial_{\bar Z}\Delta^{-1}=1/4$. The other sign is reflected. After deleting the quadratic Taylor polynomial from $(V,P)$, the real disk bound is $CW_*$ by Sobolev embedding and (4),(6), while any fixed large complex polydisk has bound $C_B M r^3$ by analyticity at a common unscaled radius and linear dependence on the direction. The Chebyshev coefficients on the inner square obey both bounds, with the complex one gaining $L^{-i-j}$ on an admissible ellipse in each variable. Their geometric mean is summable on the desired extraction polydisk by choosing $B$ first large enough that $\sqrt L>4A'+2$, then taking $r$ small. Cauchy extraction at $A'>2A$ gives $x_{\ge3}^2\le C M r^3 W$. Constants for the small-ball proof can be fixed on the unit ball and the direction size replaced by $\epsilon_*$. This order of choices avoids circular dependence of the loss $A$ on the interpolation radius.

For small data, bound one factor in $x_0^2/r^3$ by $x_0/r\le C(E+rW)$ and the other by $x_0/r^2\le C\epsilon_*$. The degree-two term is treated the same way with $x_2\le C(E+rW)$ and $x_2/r^2\le C\epsilon_*$. The remaining square gives $C\epsilon_* rW$. Thus $S(1)=0$ gives $E\le C\epsilon_*(E+rW)$, incompatible with $\sqrt r W\le CE$ for small data and radius unless $W=0$.

For bounded data, choose a ray on which $p_2\le-2$ on the unit circle. A uniform derivative bound makes the pressure strictly decreasing on that short ray. Its first hit lies on the inner branch, or is the unique intersection with any surrounding contour contained in the small chart. Transport by a transverse constant Boozer direction commutes with $B$ because it commutes with $B/F$ and preserves $F$. Thus $|f_2|$ is constant along the connected leaf. Its value at the hit is $O(s)$, which precludes crossing the fixed boundary of the chart. The radii agree up to $O(s^2)$ and are comparable to $s$. Comparing $p$ on the two principal directions of $p_2$ gives $c_{2,-4,+}=O(s)$. This argument avoids assuming uniform ellipticity.

Write the radial displacement as $s^2(h_2+h_3)$ as in [band4.md](../band4.md). Differentiation at fixed data gives density coefficients $2h_2+3h_3$ because $h_2$ contains $s^{-1}$. The $(1,-2)$ row of $S/s^2$ is $-4(h_2)_2+O(s)$ by parity. The $(0,-2)$ row similarly bounds $(h_3)_1$, leaving the direct $(2,2)$ input exposed. All other nonresonant quadratic inputs have distinct direct rows up to conjugation. This proves (16) and hence $x_0=O(r^4), x=O(r^3)$.

For the stronger estimate (20) the nonlinearity needs a second pass. From (22) and the ordinary rows, $x_0/r\le C(E+rW+|u|)$ and $x_{2,\mathrm{rest}}\le C(E+rW)$. Combining these with the size bounds just proved and the interpolated tail gives $rY^2\le Cr(E+W)$ since $|u|\le CW$. Thus $E\le CrW$ and $W_o\le C\sqrt r W$. Sector projections are bounded on the angular Sobolev space. Linear sectors are disjoint there, and at quadratic order only pairs from the other sectors can reach $\pm4$. The corresponding remainder is bounded by $CrY_o^2\le Cr(E_o+rW_o+W_o)$. The cubic remainder is $O(rY^3)$ with $Y=O(r^{3/2})$. Therefore $E_4\le Cr^{3/2}W$, and (20),(22) force $|u|+W_4\le C\sqrt r W$, where $W_4$ sums the two exceptional sectors. Absorption gives $W=0$ and extraction kills every nonzero-sector input. Sector zero gives equivariance under rotating the physical frame at fixed $a$, hence symmetry of the field itself.

**Referee corollary for checking.** The same proof works verbatim with $|k|\le5$ if $o$ now includes $\pm5$. These sectors have no pressure resonance, no harmonic gauge, and no direct second-harmonic term. They obey the ordinary linear estimates with $K=5$. The only input time zero still occurs at degree two. A pair involving $\pm4$ would need a second input at $0$ or $\pm8$ to land at $\pm4$ and neither is in the perturbation. The argument includes the published family with the radius threshold uniform down to $\epsilon=0$ (the member at zero is symmetric). This corollary is separate from the lane's stated band.
