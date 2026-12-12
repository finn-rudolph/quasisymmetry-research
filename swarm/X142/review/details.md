# Independent derivations for the X142 review

Here $D$ is the filled meridional disk, $p=n^2$ unless pressure is named explicitly, and $W=Rh_R+ph$. Derivatives of amplitudes are meridional. The exact checks in [independent.py](independent.py) use the line calculation, the disk chain rule, the scaled field equation and the coefficients read from [nested.md](../nested.md).

## 1. Leading and doubled traces from the line flow

In a frame fitted by the four inner products, cylindrical modes commute with the linearized divergence, curl and pressure equations. At the first nonzero angular mode order $k$, projection eliminates all products of earlier terms. On a nonzero frequency the parallel force equation reads $\partial_\phi p_k=0$ after projection, so the current there is parallel to $\nabla\phi$. Its divergence kills that frequency of the multiplier. The projected curl-free one-form is exact even by Cartan's formula, since on mode $j\ne0$ it equals $d(\iota_{\partial_\phi} b^\flat)/(ij)$. Divergence gives the harmonic equation. The same proof works for frequency $2n$ at each order through $2k$ if that frequency has vanished at all earlier orders and the first nonaxisymmetric part is supported on $\pm n$. The product of the two order-$k$ parts has zero projected force since the nonaxisymmetric current there is zero.

Use $\phi$ as time, so that $x=(R,z)$ evolves by $x'=B_{\rm mer}/B^\phi$. Hold the initial point at $\phi=0$ fixed. For the first real sine potential $h\sin n\phi$ and the doubled sine potential $g\sin 2n\phi$, put $P=R^2\nabla h$. The cosine amplitudes in the line displacement, at $(k,n)$ and $(2k,2n)$ respectively, are
\[
 X=-P/n,\qquad
 Y=-\frac{R^2\nabla g+(DP\,X-nhP)/2}{2n}.
\]
Indeed the first velocity is $P\sin n\phi$. In the second velocity the spatial derivative acting on the first displacement gives the $DP$ term, and expansion of $1/B^\phi$ gives the $-nhP$ term. Constants of integration have zero frequency. A doubled cosine potential gives the other phase.

For $F=|B|^2$ put $F_0=R^{-2}$, $L=2nh/R^2$ and $Q=4ng/R^2+(n^2h^2/R^2-|\nabla h|^2)/2$, the corresponding **fixed-point** cosine coefficients. Along a line the two relevant coefficients are
\[
 \begin{aligned}
 L+DF_0 X &= 2W/(nR^2),\\
 Q+DL X/2+DF_0 Y+D^2 F_0[X,X]/4
 &=\frac{W_{2n}(g)-T}{nR^2}
   +\frac{W(n^2h+2Rh_R)}{2n^2R^2},\\
 T&=nR^2|\nabla h|^2+\frac{R^2}{2n}\nabla h\cdot\nabla W.
 \end{aligned}
\]
Thus on the zero trace the required cancellation has exactly the sign and normal-motion factor of [second.md](../second.md) (1). This check never differentiates an ambient formula for $G=BF$ in a prescribed graph direction.

Here is why these coefficients vanish under angular QS. This also gives a possible relaxation of the motion assumption for these analytic reference curves. The relaxation is a referee observation awaiting a separate check. The verdict uses the lane's smoothly moving tori in the doubled test.

* Start each line from the intersection curve at $\phi=0$, parametrized by $s$. The data $(x_\epsilon(s),\partial_s x_\epsilon(s))$ tend uniformly to the reference data by $C^1$ convergence and transversality. Flowing those data gives coordinates on the lifted surface for any fixed finite number of turns. Write $\widetilde F,\widetilde G$ for the composed scalars. Then $\widetilde G=\widetilde{B^\phi}\,\partial_\phi\widetilde F$ and
  $\widetilde F_s\widetilde G_\phi-\widetilde F_\phi\widetilde G_s=0$ by angular QS. This uses just tangency and the parallelism of the two surface differentials.
* Expand at **fixed** initial data and tangent vector, substituting the actual data afterwards. The ODE is regular on the common collar on any such fixed time interval for small $\epsilon$, with uniform Taylor remainders including one derivative in initial data and the needed time derivatives. The flow at order zero is stationary. Through order $J$ all coefficients are finite sums of $\phi^a$ times smooth periodic functions, $0\le a\le J$. At order $j$, products add the orders and degrees. Each integration in the flow uses a positive-order velocity and raises degree by at most one, since a periodic function is a mean plus a derivative of a periodic function. This proves the assertion by induction, including the differentiated expressions. Integration retains only the original frequencies and possibly zero. In the analytic case vanishing lower modes persist on the collar by continuation. In the smooth case with $O(\epsilon)$ displacement one may discard the flat exterior tails of vanishing lower modes to any fixed order by Taylor expansion in distance to the boundary.
* To extract the periodic term with $a=0$, at each $\theta\in[0,2\pi]$ interpolate the polynomial in time from the $J+1$ samples at $\theta+2\pi l$, $0\le l\le J$, and evaluate that polynomial at time zero. This gives a bounded linear operation on the finite time interval. Take the ordinary Fourier coefficient of the resulting function of $\theta$. Uniform remainders stay of the same order. Thus a frequency absent at every lower order for all fixed data can be extracted at its first occurrence and evaluated on the **limit** initial curve, irrespective of the speed of convergence of the data.
* For a nonzero frequency at order $k$ the only term in this wedge is $(F_0)_s R^{-2}\partial_\phi^2\widetilde F_k$ in that frequency. On the analytic curves $R_s\ne0$ on a dense set, hence the first oscillation of strength vanishes, giving $W=0$. At $2n$, proceed by induction on $k<j<2k$. Any product of two nonzero frequencies costs at least $2k$. A single earlier $2n$ is absent, so this same wedge test and the homogeneous kernel exclusion at $2n$ remove that mode of the field at $j$. At $2k$ the only new products at $2n$ use the two order-$k$ frequencies. All contributions to $\widetilde F$ of that type have been included above. In the wedge and in $\widetilde G=\widetilde{B^\phi}\partial_\phi\widetilde F$, additional such products vanish on the limit curve since the order-$k$ oscillation of $\widetilde F$ vanishes there, including its $s$ derivative. There is no positive time power in this new frequency at its first occurrence. Only the same linear wedge factor on the new strength coefficient remains. This proves the forced trace. For arbitrary smooth reference curves the first-order argument using two different wedges in [audit.md](../audit.md) also deals with vertical arcs.

## 2. Circle and perturbation calculations

In disk variables $t,s$ of [circles.md](../circles.md) the Cayley map gives
\[
 d\,W/\sqrt R =
 \left(\tfrac12(1-t)^2\partial_t+\tfrac12(1-s)^2\partial_s+
 \beta\frac{(1-t)(1-s)}{1-ts}\right)f,\qquad f=\sqrt R h.
\]
For $t=\tau u,\ s=\tau/u$, $u=e^{i\alpha}$, acting on $t^j H_j(ts)$ and dividing by that mode gives
\[
 \beta C-Sr_j+\tfrac12(Cr_j-\beta S)(u+u^{-1})
        +\frac{j}{2S}(u^{-1}-u).
\]
This recovers the **column** $d_j,a_j,u_j$, including both neighbors of zero. The regular radial equation and its positive-series bound imply $r_j=j/S+O(1/j)$. After scaling by $\tau^{-j}$ the forward and inverse transfers both have limiting spectral radius one. For each $\eta>0$ a rescaled Jordan basis gives a tail bound by $(1+\eta)$ per step in each direction, in possibly different equivalent norms. Thus a nonzero infinite tail gives Taylor radius exactly one at $s=0$. The low block at $d_M=0$ is invertible since the sum of the full column is $(C-S)(\beta+r_j)>0$ and the off-diagonals are negative for $|j|<M$. Removing boundary entries only strengthens dominance. Away from such a resonance, the zero row and positive rows determine the series from $c_1$ since $r_0<n-1/2<\beta$.

For the radius choice one can even check that the positive root is unique for each $j\ge1$. Set $x=\cosh Q,\ D=x^2-1,\ M=S r_j,\ N=xM+j-\beta D=2S d_j$. The radial equation gives $M'=\ell+(j^2-M^2)/D$ in $x$. On $N=0$,
\[
 xN'=j^2+2(p-1)j-p+3/4-p(p-1)D.
\]
$N$ starts positive and ends negative by the Riccati bound in [every-n.md](../every-n.md). A first contact must have nonpositive slope. If equality holds, the first-order equation for $N$ gives $N''=-2p(p-1)<0$ there by differentiating the displayed numerator at zero slope. This contradicts positivity to the left. Every later zero would have negative slope too, which is impossible. Only existence and the least root are needed for the review.

At $d_4=0$ the free $c_4$ gives a leading harmonic quartic of $h$ and a nonzero cubic of $W$. The independent center data for the perturbation can be taken to be the Taylor coefficients of $h(R,0)$ through order three and $h_z(R,0)$ through order two. Substituting [every-n.md](../every-n.md) lines 55–65 gives $h_{zz}=-p(p-1),\ W_{RR}=W_{zz}=p(p-1)$ and $W_{Rz}=0$ at the center. The boundary data for high angular indices are independent of those seven scalars. For a putative finite jet annihilator, its top pure derivative terms on positive modes are a finite exponential sum after division by $m^j\tau^m$. Its limiting mean square is the sum of the squared moduli of the coefficients, while the annihilation forces this to be zero. Descend, eliminate the values, and repeat with negative modes. Mixed derivatives follow recursively from the equation. Thus the finite interpolation respects the PDE. At a zero of multiplicity $l$ of the normal trace derivative, the substitution $\rho=\xi^l u$ gives every perturbing monomial order at least $2l+1$. After division by $\xi^{2l}$ the derivative in $u$ at the origin is the nonzero leading coefficient of the normal derivative. The resulting graph patches away from the zeros. For the inner oval the positive Hessian and the negative center value suffice. At $a=t,\ b=t^5$, the scale $t^2$ balances the constant and quadratic terms, leaving the cubic smaller by a factor $t$.

## 3. Collapse and forced incompatibility

The outer problem has Fredholm index two because the Laplace problem with prescribed horizontal derivative is onto with two integration constants, and all the additional terms are compact on the indicated Hölder spaces. The harmonic extension of the prescribed derivative has a global conjugate on the disk, with its norm controlled by its gradient and a single value. This avoids an assumption of strict obliqueness. The collar pullbacks fix both trace locations locally for $t>0$. Near zero only the outer one must be fixed, leaving the center unchanged. On the complement of the limiting outer kernel a bounded inverse controls differences of inputs by differences of outputs. This gives the compactness of normalized sequences, including all required interior jets by elliptic regularity. Locally analytic elimination of that complement leaves finitely many columns. Linear functionals separating their span suffice to detect injectivity by an ordinary minor. Hence the exceptional $t$ for each competing frequency are discrete once a good interval is known.

For a shrinking oval of radius scale $r=t^2$, zero values force the limiting constant and gradient to vanish by subtraction at three noncollinear rescaled points. With the additional exact constraint $\Delta J_i(O)=0$, restrict the third Taylor polynomial divided by $r^3$ to the rescaled oval. Five equally spaced directions have an invertible limiting evaluation matrix on $1,X,Y,X^2-Y^2,2XY$ by discrete Fourier orthogonality. This bounds all the lower coefficients of the scaled polynomial. Its limit cannot cancel a nonzero third harmonic of the cubic. Thus the dimension at $n$ is at most one by taking a vector in the kernel of that scalar Laplacian constraint if the dimension were larger. For any competing frequency the limiting homogeneous trace cannot have zero value and gradient. In detail the two shifted Dirichlet multipliers have distinct leading radial coefficients by the Wronskian. This forces the boundary coefficients $b_0,b_1$ of $g/\sqrt R$ to vanish. The first two rows then use
\[
 2C d_j+S a_{j-1}=C^2r_j-S^2r_{j-1}+j/S>0,\qquad j=1,2.
\]
The remaining recurrence has no higher zero denominator by the arithmetic separation in [resonances.md](../resonances.md).

For the forced limit, unbounded norm would give a forbidden homogeneous limit after normalization. If $\Delta J_0(O)\ne0$ for $J_i=W_{2n}(g_i)-T_i$, the combination $J_i\,\Delta W_i(O)/\Delta J_i(O)-W_i$ has exactly zero Laplacian at $O$, vanishes on the oval and tends to $-W_*$. This contradicts the same cubic test. Now $T_0=O(|x-O|^5)$, so the commutator gives $g_0(O)=0$ and the trace plus evenness give both first derivatives zero. These remove modes $0,\pm1$ of $\sqrt Rg_0$, hence the mean of $W_{2n}(g_0)/\sqrt R$.

A direct check of the strict opposite sign on the data uses $H=h_*$, $V=W_*/\sqrt R$, $D_0=\|R^{-1/4}\nabla_{\rm hyp} H\|_2$. Then $D_0\ge p\|R^{-1/4}H\|_2>0$. The boundary value $H/\sqrt R$ has indices $|j|\ge3$. Integrating the radial Wronskian with each regular logarithmic derivative bounded below by $|j|/S$ gives a difference at most $2nS/|j|$. Including the multiplier $n(p-1)/2$ and the two weight losses gives
\[
 \|R^{1/4}V_q\|_2\le (p-1)S e^{Q/2}D_0/3 <2(p-1)D_0.
\]
Indeed $S<5/2$ by evaluating the upper bound on $d_4$ at $n=2$ and using monotonicity in $n$. Consequently the integral of $T_0/\sqrt R$ exceeds $[n-(p-1)/n]D_0^2=D_0^2/n$. The contradiction needs no uniform neighborhood over competing frequencies.

## 4. Continuation and arithmetic checks

For the separation of resonances I checked the reduction with $D=x^2-1$. The degree step on the pair of data $(y,y')$ has rows $((\mu+1)x,D)$ and $((\mu+1)^2,(\mu+1)x)$, hence determinant $(\mu+1)^2$. The order step is injective since differentiation to zero would require a polynomial at half-integral degree. After taking out $D^{j/2}$ all rows are rational. With $X=x-1$, normalize the independent singular solution by the leading term $X^{-j/2}$. For $j\ge2$ the next coefficient is $j/4-\ell/[2(j-1)]$, even when a logarithm occurs later. The boundary operator cancels the leading term and leaves coefficient $-j-\ell/(j-1)-2\beta$ one power later. Its regular-to-singular ratio has order $j-1$, separating rows with distinct $j$. The Wronskian comparison at fixed $j$ gives strict decrease of $d_{n,j}$ in $n$. Thus a coincidence requires a zero of a nonzero rational determinant.

At algebraic $x>1$, putting $m=(1-x)/2$ gives the regular base solution $2K(m)/\pi$. On the cycle over $[0,1]$ of $Y^2=X(1-X)(1-mX)$ the change $U=mX/4-(1+m)/12,\ V=mY/4$ gives a nonsingular Weierstrass cubic over the algebraic numbers and $dU/V=dX/Y$. The periods of $dX/Y$ and $(1-mX)dX/Y$ are $4K$ and $4E$, with $4E=(2-m)4K/3+4\eta$. I checked the precise independence of $1,\omega,\eta$ over algebraic numbers in [Waldschmidt, §4, p. 162](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf#page=20). Thus $E/K$, and by differentiating $K$ also the logarithmic derivative in $x$, are transcendental. This excludes either sign of the boundary row at algebraic $x$. Only the distinct-row comparison required $j\ge2$.

For the circle continuation, restricting to any bounded convex second-variable domain strictly inside the half-plane makes evaluation of derivatives at the moving interior center bounded by Cauchy estimates. Integrating the mixed PDE in that variable and using the first Schwarz identity therefore continues across every finite imaginary point of $w$. At infinity write $r=1/w$. For a singular term $F=r^\lambda(1+r f_1+r^2f_2+\cdots)$ the mixed equation gives $f_1'=-\ell/(1+\lambda)$, $f_2''=\ell(2+\ell/(1+\lambda))/(2+\lambda)$. The leading zero trace gives
\[
 2\beta-\lambda-\ell/(1+\lambda)=0 .
\]
The two roots differ by $2p-1$. The regular-singular system in [circles.md](../circles.md) is justified by the bounded evaluations above. The image of its residue has dimension two, and its restriction there is invertible with the two distinct indicated roots. The complement is the residue kernel, with uniformly convergent normalized solutions by the $O(1/j)$ recursion bound. After division by the corresponding leading powers the three solution operators together differ from the identity by $o(1)$ in norm, so no other asymptotics are lost.

One detail about differentiating a boundary equation is useful for [schwarz.md](../schwarz.md) lines 86–108. System (7) implies that $\mathcal W$ along the first Schwarz graph is **constant**. Each individual fractional solution actually has constant zero, since $F_v=O(r^{\lambda+1})$ and $\mathcal W=O(r^{\lambda+1})$ at the graph, with higher-order logs harmless and $\lambda+1>0$. The zero-exponent family needs no such claim for the divided difference. The leading divided difference on either fractional family has coefficient
\[
 f_2''+2\beta f_1'+\ell-2\beta
 =-4p(p-1)/(\lambda+2).
\]
Its independence of the second variable is what permits the two Schwarz limits to agree at the single point at infinity. Analytic terms cannot cancel the fractional powers. For two circles this makes the radius at $s=0$ exceed one for **both** centers. At different centers, freeze $v=\bar P_1$. The finite expansion at center 1 gives a nonzero rational function. At $w=-\bar P_1$ the second argument product $t_2 s_2$ hits one simply, so the other finite expansion has only half-integer powers with possible logs. Even cancellations among finitely many modes leave either this form or zero. This proves the contradiction without Schneider.

For single-circle nontermination I checked the backward relation by multiplying the two factors from order raising and lowering. After imposing $u_M=0$, the downward recursion at $x=1$ is regular and gives $R_j=j$ there. For $j<M$ its first correction to $jx$ is $D(\ell-j(j+1))/(2(j+1))$. This gives the off-diagonal product $(2j-1)(2j-4p+1)$ after scaling by 4. The determinant recursion factors into a first difference after division by $L_k$ of [schwarz.md](../schwarz.md). Telescoping gives the two formulas there. The possible roots $P_k=1,-(p-1)/p$ are excluded by the sign and magnitude test and odd numerator/denominator parity, respectively. Thus neither rational determinant can vanish at a transcendental argument.

An odd ramification order preserves separation from the half-integers. For arbitrary finite ramification the log argument needs both factors. In shifted coordinates the obstruction at $L=2p-1$ has linear term in $\rho^2$ equal to $-8p(p-1)(2c)^{L-2}/3$. Indeed the recursion at $y=0$ uses only the new constant, with zero multiplier at $L$, while the first variation of the evaluation point sees only $g_1'(0)$. Substituting $\rho^2=c^2-1$ leaves a nonzero polynomial. The other factor, the lower singular amplitude, is meromorphic in the radius for each parity by the locally uniform rescaled transfers and analytic Frobenius projections. At $Q=0$ the Euler equation on $v=1$ gives powers $1/2,3/2-2p$ of $w+1$. Neither pair of initial data in the proof fits the latter power alone. The two amplitudes are real and purely imaginary on the real parameter line, so they cannot cancel for a real solution away from the exceptional radii. Hence a nonzero logarithm in the divided difference cannot be canceled by any convergent Puiseux series. The geometric step uses that each component of the inverse image of the half-plane under a rational map maps properly onto it. Removing the closed parameter disk still leaves the surrounding component connected by the positive collar. Inverting near an accessible pole and reflecting the interior map gives a finite second-variable limit in the half-plane. Agreement as germs would give a rational identity contradicting strict nesting. This argument gives no such access for general analytic curves.

## 5. Estimates for the explicit polynomial example

I independently expanded $e^{aF}$ by the multinomial formula through degree six and projected the mixed monomials of $\bar F e^{aF}$ by their exponent differences. This tests the coefficient signs directly from the printed polynomial. With $a=1$ the mixed term $10^4|t|^2$ overcomes the negative constant inside the specified annulus. At its inner and outer ends its values are $2.5\cdot10^{-37}$ and $4\cdot10^{-36}$. The cubic tail bound is at most $8\cdot10^{-46}$ and its radial derivative at most $1.2\cdot10^{-25}$. The coefficient norm at radius 2 controls multiplication. The monomial Dirichlet inverse before harmonic subtraction has star-norm ratio at most 2, and projection cannot increase this. The harmonic ODE bound uses $e^{520}$ times a factor below $10^6$ plus the lower exponential, within $10^{240}$. Thus the field correction norm has contraction factor at most $10^{246}\delta$, and solving again for $W$ by its Dirichlet equation avoids losing $1/\delta$. At radius $3/2$ the same inverse bound holds since the unprojected ratio is $(r^2+r(i+j+2))/(4(i+1)(j+1))$ at radius $r$. This verifies the uniqueness step. The bounds $10^{363}\delta,10^{371}\delta$ for field and trace errors suffice with wide margins.

For [second.md](../second.md) lines 69–74, from $Rv_x=av-\delta A$ and $\Delta v=\delta(v_x/R+av/R^2)$,
\[
 Rv_{xx}=(a+\delta)v_x-\delta A_x,\quad
 v_{yy}=\frac{-a(a-\delta)v+\delta a A}{R^2}+\frac{\delta A_x}{R},\quad
 U_y=\frac{ia}R U-i\delta\left(\frac{v+A}{R}+\frac{A_x}{a}\right).
\]
The printed $v_{yy}$ is short by $\delta v_x/R$. The $U_x$ equation is unchanged. For $a=1,4$, $|1/R-1|<114\delta$, $1/R<2$, $|v|\le X$, $|v_y|/a\le 2X$, each of the two errors in $dU-aU\,dZ$ is at most $\delta(458X+3Y)$. Their sum is bounded by $2000\delta(X+Y)$. With path length at most 127 and exponential factor $e^{508}$ the printed $10^{227}\delta$ estimate follows. The Green gradient bound integrates $1/(\pi |t-s|)$ over a radius-two disk. The boundary estimate follows from the radius-2 norms and the unit-radius exponential bound, so (4) holds. Substitution gives the stated uniform comparison error $10^{-50}(\sigma+|u|)$ independently of the size of the homogeneous component.

The odd imaginary-axis tests dominate this error already with $300\cdot5\cdot10^{-21}$ before the factor $a/2$. The even doubled homogeneous test has $Q_4>6\cdot10^6$. For the forced test, using the lower bounds for $E,Q_4'$ and upper bounds for $|E'|,Q_4$ gives
\[
 (E/Q_4)' \le P_0\,(4\cdot9\cdot10^6-0.9\cdot4\cdot10^8)/(9\cdot10^6)^2
 <-10^{-6}P_0.
\]
Thus the value separation on the two real intersections is at least $10^{-26}P_0$, far above the two error allowances. This proves the stated obstruction with the derivative correction.
