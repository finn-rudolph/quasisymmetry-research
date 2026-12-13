# From finite circular data to actual rotation

**CLAIM, internally checked.** Here are two finite-regularity modifications of R22. The conclusions use the angular assumptions of [fields](fields.md) and $C^r$ regularity of $B$ and of the regular label off the core. The label may degenerate arbitrarily at the core. All bounds are sufficient, deliberately not optimized.

1. In the definite case $r=9$ suffices for equality to a single Euclidean rotation generator on a neighborhood of the axis and throughout the adjacent connected interval $A=B\cdot K\ne0$. In particular this proves the whole symmetry result for that case when $A$ stays nonzero.
2. From **any open rotational shell** with $K=R$, $r=520$ on regular bands suffices for continuation throughout the regular filling, allowing arbitrary zeros of $A$. One can instead use $r=9$ on the $A\ne0$ part and higher regularity just near the possible $A=0$ joins. In particular the definite case has a full finite route. The large count buys a simple uniform estimate for the angular polynomial of X155.

## 1. A finite start for the circle argument

In the definite case the axis is circular by [the disk argument](disk_regularity.md), $K\in C^7$, $\Psi\in C^8$ and $A\ne0$ locally. Use $R$ for the unit-speed axial rotation agreeing with $K$ on the core. Since $d\Psi\ne0$ off the core nearby, the defect $h=\bar\lambda-\lambda$ satisfies [X154 (80)](../X154/circle.md#setup) by [X162 geometry §1](../X162/geometry.md#1-the-regular-interval), with $h$ at least $C^7$ by integration along the action. Use [X154's induction](../X154/circle.md#first-order-without-assuming-rotational-linear-data) only through $m=5$. The induction takes degree $m$ of the first-derivative strain and divergence equations and degree $m-1$ after one more differentiation in (82). The transport and period identities use at most the same orders. All are available. It gives vanishing of $K-R$ through degree five on the circle, including equality of first derivatives, with $h$ zero through degree four.

Use the exact notation of [X154 continuation (2)–(11)](../X154/continuation.md#1-the-two-variations). Let $D=B\cdot\nabla$ in Cartesian components, $M=\nabla B$, $H=p+F/2$, $c=\nabla H$ and
$$
 U=\frac{B\cdot R}{A}K-R,\qquad V=[R,B],\qquad u=c\cdot U,\qquad Z=(U,V).
$$
Then $Z$ vanishes through degree five since $V=[B,K-R]$ and $B$ is tangent to the core. We will use
$$
 DU=M U+V-(u/A)K,\qquad DV=-M V-\nabla u,\qquad
 B\cdot U=0,\qquad \operatorname{div}U=O(|Z|).
 \tag{1}
$$
The transverse binormal Hessian is nonzero. Therefore [X154 §3, estimate (8)](../X154/continuation.md#3-uniform-estimate-for-the-traces-of-fifth-derivatives) gives, in a uniform tube by compactness,
$$
 |\nabla^3\Delta Z|\le C |j^4 Z| .                                      \tag{2}
$$
For the finite count, the calculation starts with (1), the other equations in X154 (2) and $\Delta u+2\operatorname{tr}(M\nabla V)=0$. It takes up to three magnetic derivatives of this last equation and up to two further derivatives of the resulting third-order row (7) to read its degree-five input. Rows (4)–(6) of X154 need at most three further derivatives for this readout. The highest original total is at most seven, with $u=U H$ using one more derivative of $H$. There is no differentiation of a remainder estimate or use of infinite Taylor data in the bounded linear inversions. $B,p\in C^9,\ K\in C^7$ cover these operations.

The original final Carleman step starts with all-order vanishing. The following replacement derives the required decay from (1)–(2) and the finite start. This is the main extra argument here.

## 2. Uniform improvement of vanishing order on a circle

Write $r_\perp$ for distance to the circle, $\theta=1/2$. Suppose for some integer $d\ge4$ that uniformly
$$
 |\nabla^i Z|\le C_d r_\perp^{d+\theta-i},\qquad 0\le i\le4 .              \tag{3}
$$
This holds initially at $d=4$. We claim (3) with $d+1$.

Fix any circle point $a$. For $f$ any third derivative of $Z$, put $q=d-2\ge2$. Then $f=O(|x-a|^{q-1+\theta})$ and $\Delta f=O(|x-a|^{q-2+\theta})$ by (2). There is an expansion about $a$ with leading homogeneous harmonic polynomial of degree $q$ and error $O(|x-a|^{q+\theta})$, with a derivative estimate of order $q+\theta-1$ for the error. All constants are uniform along the circle for each fixed $d$.

Here are details. Cut off $\Delta f$ in a fixed-radius ball about $a$ and subtract its Newton potential, leaving a uniformly bounded harmonic function in a smaller ball. In the potential expand the three-dimensional kernel about $a$ through degree $q$. The moments exist since the degree $q$ coefficient has local radial integrand bounded by $C t^{-1+\theta}$. Each kernel polynomial is harmonic. For $h=|x-a|$ the inner ball $|y-a|<2h$ contributes $O(h^{q+\theta})$ to the remainder, including the polynomial terms, by scaling and integrability of the kernel. For the gradient the same argument loses one power. On the rest Taylor's estimate gives $C h^{q+1}\int_{2h}^{O(1)} t^{\theta-2}\,dt$, again with one power less for the gradient. The harmonic remainder has the ordinary interior Taylor estimates. The bound on $f$ kills all terms of degree below $q$. This proves the assertion even though no high derivatives of the source are given.

Integrate from $a$ along straight segments, using the zero lower jets. We obtain
$$
 Z(a+\zeta)=P_a(\zeta)+O(|\zeta|^{d+1+\theta}),\qquad
 \deg P_a=d+1 ,
$$
where $P_a$ is homogeneous, possibly zero, with the corresponding error bounds through four derivatives. Indeed integrate the expansions of the third derivatives three times for the value and fewer times for each lower derivative. The resulting homogeneous polynomials are the derivatives of $P_a$ by rescaling and distributional differentiation of the uniform limits. This also identifies the fourth derivative from the gradient estimate above. Since all third derivatives of $P_a$ are harmonic and $\Delta P_a$ is homogeneous of degree $d-1\ge3$, $\Delta P_a=0$. The polynomials vary continuously with $a$ by uniform convergence of the rescalings.

They are independent of the tangent variable. To see this compare the expansion at $a$ with that at the point of the circle an arclength $t h$ away, at $x=a+h\zeta$ for fixed $t,\zeta$. After dividing by $h^{d+1}$ and letting $h\downarrow0$, one gets $P_a(\zeta)=P_a(\zeta-tT)$, with $T$ the unit tangent at $a$.

Write $P_a=(P_U,P_V)$. At degree $d$ in the second equation of (1), tangent independence gives $\nabla(c(a)\cdot P_U)=0$. Thus $P_U$ is perpendicular to $c(a)$ as well as to $B(a)$. In fixed coordinates $(x,y)$ along the circle normal and binormal it has only the binormal component, since $c(a)=F\kappa N_f$. Its divergence vanishes at that order by (1). The component depends only on $x$, so harmonicity and degree at least two force $P_U=0$.

Finally the first equation of (1) gives $P_V=0$ in the weak longitudinal sense, and hence pointwise. Use smooth tubular coordinates $(l,x,y)$, still taking Cartesian components of $U,V$. At $(x,y)=h(\xi,\eta)$ divide by $h^{d+1}$. The transverse parts of $D$ have coefficients $O(h)$, and $\nabla U=O(h^{d+\theta})$ now. The longitudinal term tends to zero against any smooth test function of $l$ by integration by parts, since $U/h^{d+1}=O(h^\theta)$ uniformly and the longitudinal coefficient has bounded first derivatives. Every zero-order term involving $U$ tends to zero, while $V/h^{d+1}$ has a continuous uniform limit. This proves the assertion for each $(\xi,\eta)$. The uniformity along the entire curve is important for this step.

Thus all leading terms vanish and (3) improves. Induction gives arbitrary polynomial decay through derivative four, without asserting arbitrarily high differentiability. For $Y=j^3 Z$, (2) gives $|\Delta Y|\le C(|Y|+|\nabla Y|)$. Apply [X154 §4, (12)](../X154/continuation.md#4-from-traces-to-actual-rotation) at each core point. The decay just proved for $Y,\nabla Y$ removes the inner cutoff for each fixed weight since $r_\perp\le|x-a|$ and (2) bounds $\Delta Y$. The estimate for compactly supported $C^2$ functions away from the point follows by approximation. The absorption, outer cutoff and least-period argument there now give $K=R$ on a neighborhood of the core.

## 3. Regular continuation for $A\ne0$

Use [S6, 553–620](../../rounds/R22/strategy/strategy.tex#L553) with [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122) unchanged for an open known side. At $r=9$ the $C^8$ angular generator on regular bands suffices. The classical identities before localization take the divergence of a twice differentiated variation, the Laplacian weight requires at most $\Delta^2 s$, and the weighted estimates apply through two magnetic derivatives of $j^1 U$. Smooth cutoff and approximation suffice for these finite estimates. The required transported coefficient comes from $\mathcal L_B\mathcal L_K\alpha=0$ on the regular interval, including where the speed vanishes. Nonconstant strength gives a transverse patch and the periods remove the scalar multiple. For $w\ne0$ on a leaf, use [magnetic-time analyticity](disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1) along every trajectory meeting this patch. For an open zero-speed interval, the averaged Cartan identity evaluated at two strengths gives $dp=dA=0$. The closed-line calculation [S6, 648–730](../../rounds/R22/strategy/strategy.tex#L648), [Q5 §3b](../../rounds/R22/strategy/REVIEW.md#L50) uses the Frenet frame, $x=T\log k,\ y=\tau-\lambda/2$, two brackets, the displayed first and second derivative identities for $x,y$ and period integration. Even counting $k,N$ as one derivative of $B$ and $x,y$ as two, all these identities use fewer than nine derivatives. This gives the fixed azimuthal rotation there, identified by the patch. Remaining zero-speed leaves follow by continuity.

## 4. The $A=0$ join using only bounded radial order

Use the hypotheses and notation of [X155 continuation](../X155/continuation.md) for an open known side. In particular in this section $F=\sup_{D_\epsilon}|v|$, $v=K-R$ and $D=\partial_\phi$. This $F$ is **not** magnetic strength squared. Use the same averaged $\psi$, rotational field $B_*$ and reference collar $D_\epsilon$ as X155 §1. The early equations and polynomial calculations have fixed order. The difficulty in getting a uniform bound from X155 as written is that the tangential order of a zero of the analytic leading coefficient on a meridian may depend on the solution. We can skip finitely many meridional points in the polynomial estimate by gaining a fixed positive power on the other arcs, then interpolating in magnetic time.

### Counts for the polynomial

Assume $r\ge520$ on a regular band around the join. The angular generator there is at least $C^{519}$ and $\Psi$ at least $C^{520}$. Since $w_s\ne0$ there, $p,A$ have the available regularity in the local primitive by transverse restriction. On the known side $K=R$ and $\Psi=\psi$ near the join. Thus the reference and actual solutions agree in all available joining jets. $F=O(\epsilon^{513})$. Suppose $F>0$ for arbitrarily small $\epsilon$. Use the interpolation grid of [X155 §1](../X155/continuation.md#1-the-rotational-reference-and-the-error-size) with fixed order $512$, so the mesh $F^{1/512}=o(\epsilon)$ and
$$
 \|v\|_{C^j(D_\epsilon)}\le C F^{1-j/512}\qquad(0\le j\le192).             \tag{4}
$$
Angular integration of $D\Psi=-v\Psi$ gives the same bounds for $\Psi-\psi$. Here $v\Psi$ denotes the directional derivative. The formula for $B-B_*$ there and the strain formula for $h$ give the same bounds with $j+1$ in the exponent for those quantities, $j\le191$. Thus the errors in (3) of X155 through 190 derivatives are $O(F^{5/4})$, since each has at least two small factors, each costing at most 192 slots. In fact the total count per product gives more. The comparison of the two flows for the azimuthal zero mode in X155 gives $O(F^{2-1/512})$ by (4) and a bounded second derivative on the fixed collar.

For clarity, the following conservative count applies to [X155 determinant (12)–(16)](../X155/determinant.md#1-the-closed-system).

* After the first-order equations, (13) commutes once and (14) and (15) use one further commutation or differentiation, with substitutions and the change $s=s_0-cB_0 Dd$. Allow eight derivatives on the original errors up to the closed system and its first constraint, including that change. The matrix polynomial has degree at most two and the constraint degree at most three directly from those displays, including $D^2$ from $Xe$. Coefficients of the initial system, commutators and constraint use fewer than ten derivatives of the reference data.
* In the seven row steps of (16) each new constraint degree grows by at most two, to at most 17. On errors each step takes at most one derivative of an old error and applies a previous polynomial of degree at most 17 to the closed-system errors. Thus $8+7+17$ is an upper bound before the adjugate. The adjugate has degree at most $7\cdot17=119$ and the coefficients commute with $D$. Two additional angular derivatives leave $8+7+17+119+2<190$. All errors required in (10) of X155, including these two derivatives, are therefore $O(F^{5/4})$. The coefficients and ten more radial derivatives require far fewer than 190 slots.
* On the joining meridian the reference force jets, (22) and the deductions in [X155 geometry §§1–4](../X155/geometry.md) are valid to the required finite orders. For the analyticity of any *fixed available* flux coefficient along the join, begin with the analytic magnetic trajectory and its velocity from [the time lemma](disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1). They give analytic tangent, curvature, speed and normal along that meridian. Express each next normal derivative by (22), $q=-T\log b-t$ and $[X,T]=\ell kT$, with constants for the profile jets. This uses only finitely many derivatives, preserving analyticity as a function on the meridian. In particular one needs the coefficients of the determinant through ten flux derivatives. The matrix recursion differentiates at most seven times and the force and commutator substitutions above use at most a further fixed number of derivatives per normal step (even five per step fits). The formal splitting of [X155 determinant §2](../X155/determinant.md#2-leading-terms-in-a-formal-parameter) at a nonzero $\beta$ is also an identity on the finite jets in (16). Equivalently replace the reference data locally by smooth data with those jets when doing that algebra.

It follows by the two factor tests in [X155 geometry §§2–4](../X155/geometry.md#2-first-factor-shear-and-magnetic-pitch) that for some fixed $j\le10$, $X^j a_{21}$ is analytic and not identically zero on the joining meridian. Here $X$ is the meridional flux derivative of X155. Remove the zeros of this function and the zeros of the meridional curvature $k$. This removes **finitely many points** on the meridian, all their rotated copies on the torus. On compact subarcs of what remains we have $\beta\ne0$ in a collar and the degree bound 21 holds there directly. This avoids the use of potentially high orders of a zero of $\beta$ in the last paragraph of X155 determinant §2.

### A power gain on good arcs

Take $\eta_0=1/256$. For each fixed nonzero Fourier mode the maximum $M$ in [X155 §3](../X155/continuation.md#3-each-fixed-nonzero-mode-is-small) is in fact $o(F^{1+\eta_0})$. To check this repeat the contradiction with $M\ge c F^{1+\eta_0}$. Integration of $Xy,Xd$ gives $|y|+|d|\le C_n\epsilon(M+F^{5/4})$. All closed-system errors and the error in the integrated equation for $s_0$ divided by $M$ tend to zero. The same compactness proof gives (7) and (9) of X155. The phase estimate now gives $|A|\sup |h|\le C_n F^{5/4}$. Since $s_0=Xu$ is $O(F^{1-1/512})$ by (4), the product $\sup|h|\sup |A s_0|$ divided by $M^2$ tends to zero. Thus the identical imaginary-part contradiction applies. No estimate deteriorates by a negative power of $\epsilon$.

On a compact good arc choose $|n|\ge n_0$ as in [X155 §4](../X155/continuation.md#4-high-modes-and-finite-order), now using only $X^j$ in coordinates given by the $X$ flow. The real part of $(i n)^{-21}\mathcal D(i n)$ has this derivative bounded away from zero in absolute value. Use step $F^{1/64}=o(\epsilon)$ in the radial variable, reversing the direction if needed. At some point within $j$ steps its modulus is bounded below by $c F^{10/64}$ by the same finite difference. Thus for $f=y,d,u$ the polynomial there and (4) for the first derivative on returning give
$$
 |f_n|\le C |n|^{-2}
       \left(F^{5/4-10/64}+F^{1-3/512+1/64}\right).
$$
The two angular derivatives for summation have been included. Both exponents exceed $1+\eta_0$. Together with the fixed modes and the zero mode this proves on the good subcollar
$$
                      |v|\le C F^{1+\eta_0}.                          \tag{5}
$$
Its constant and the threshold may depend on the chosen compact subarcs. The exponent does not.

### Crossing the omitted meridians

On a fixed compact collar, $v(\Phi_t x)=D_x\Phi_t K(x)-R(\Phi_t x)$ is analytic in magnetic time with uniform derivative bounds $C n! R_0^{-n}$ for $|t|$ sufficiently small, $R_0>0$, by §1 of the disk note. Here $\Phi$ is the flow of the **actual** $B$. The reference flow $\Phi^*$ of $B_*$ preserves $D_\epsilon$. For bounded small times and starts in it,
$$
 |\Phi_t x-\Phi^*_t x|\le C F^{1-1/512}
$$
by the bound for $B-B_*$ on the reference paths and the uniform Lipschitz bound of $B$. Thus if $\Phi^*_t x$ lies over a compact good arc, (5) holds for $v(\Phi_t x)$ as well. Taylor's estimate from the reference point costs $O(F^{2-2/512})$ by (4) and the bounded second derivative in the fixed collar. This comparison matters when the actual path leaves $D_\epsilon$.

Choose $a>0$ arbitrarily small but fixed. For all sufficiently small such $a$, every point close enough to an omitted meridian has its **reference** path over compact good arcs for every $t\in[a,2a]$. Indeed at each excluded point the joining reference flow projects with nonzero meridional speed. Use finiteness, continuity and sufficiently small starting neighborhoods. The complement of those neighborhoods is already covered by (5) at time zero. Shrink the collar after fixing $a$.

For a remaining starting point interpolate each component of $v(\Phi_t x)$ at $N\ge2$ equally spaced nodes in $[a,2a]$ back to zero. The sum of absolute Lagrange weights is at most $(4e)^N$ by the product formula (denominators $(a/(N-1))^{N-1}i!(N-1-i)!$). The derivative bound gives interpolation error at most $C(2a/R_0)^N$. Hence
$$
 |v(x)|\le C_a (4e)^N F^{1+\eta_0}+C(2a/R_0)^N .
$$
Take $N=\lfloor c_0\log(1/F)\rfloor$ with $0<c_0<\eta_0/(2\log(4e))$ and fix $a$ small enough that $c_0\log(R_0/(2a))>2$. This yields $o(F)$ uniformly. Taking the supremum contradicts $F>0$.

This proves the join implication in either direction with the finite count above. Combining §§3–4, an interval of equality with the same rotation cannot have a first interior endpoint. As in [X162 geometry §5](../X162/geometry.md#5-from-one-circle-to-the-whole-solid), tangency of $K$ and commutation with $B$ give the intended result on the field and the given leaves, with the same marking conclusion. This join argument starts with a known open side. It does not assert the result starting with just a value on one torus.
