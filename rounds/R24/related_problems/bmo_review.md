# Independent referee report on [bmo.md](bmo.md)

14 December 2026. Reviewed SHA-256
`44776465eb76a01ae82093355847fd705722333742eea19466a7db07d8a1de61`.
Line numbers refer to this snapshot. This special survey is outside the numbered lanes.

## Verdicts

| Result in the draft | Grade | Evidence and scope |
|---|---|---|
| Lines 7–30, geometric reduction | ACCEPTED | Local, smooth, real isometric hypersurface immersion into the unit sphere. Repeated transverse eigenvalues allowed. Derived below from the bitension equation. |
| Lines 38–63, direction representation and field dimension | ACCEPTED | All real initial pairs, including repetitions. The frame field is finite over the field of the first vector. |
| Lines 65–139, exclusion of the dominant projection | ACCEPTED | Nonconstant $k$, at least two nonparallel directions, integer $r\ge3$. One extension at a generic parameter suffices. |
| Lines 141–215, exclusion of a curve | ACCEPTED | Nonconstant $k$ in the curve case. Reality of the original directions matters even at a complex pole. |
| Line 32, ODE theorem | ACCEPTED | Every real classical solution of all of (1) on an open interval has constant $k$ for $r\ge3$. The single-direction proof also works at $r=1$. |
| Lines 7, 32, 219–222, geometric conclusion and limitations | ACCEPTED | All positive dimensions, connected, with no global hypotheses beyond those stated. The $n=3$ input is the cited hypersurface theorem. This verdict covers no general stand-alone $r=2$ ODE theorem and no classification or priority claim. |

I found no failure requiring a repair. The evidence is a written independent derivation, including a separate check of the cubic comparison below. No numerical experiment or elimination run is used.

## Geometry and sources

I checked [Fu, Hong and Yang, pp. 2–3, 5–6](https://arxiv.org/pdf/2610.04165v2#page=5). They use exactly this hypersurface CMC formulation of BMO, Laplacian, curvature convention and system, with $c=1$, $\lambda=k$, $\lambda_i=y_i$ and $a_i=\langle\nabla_{v_i}v_i,e\rangle$. Their setting is $n\ge4$. [Balmuş, Montaldo and Oniciuc, Theorem 3.3](https://arxiv.org/pdf/0709.2023#page=4) applies to dimension three in a four-dimensional space form with no compactness assumption. Compactness appears in their separate classification. A local inclusion suffices since every immersion restricts near each point to an embedding.

For a direct sign check, take $\bar\nabla_X\nu=-AX$ and the negative trace rough Laplacian. The tension is $nH\nu$. In the bitension equation, $\sum_i\bar R(e_i,H\nu)e_i=-nH\nu$. At an intrinsic normal frame,
$$
 \bar\Delta(H\nu)=(\Delta H+H|A|^2)\nu+2A\nabla H+H\operatorname{div}A.
$$
This follows by differentiating $X(H)\nu-HAX$, and Codazzi gives $\operatorname{div} A=n\nabla H$. Thus $\bar\Delta(H\nu)=nH\nu$ gives both draft equations without dividing by $H$.

Inside the regular set of $H$, a maximum of the integer count of distinct curvatures persists locally because separated spectral clusters cannot merge nearby. No cluster can split there. Their spectral projectors are smooth by a resolvent contour around each cluster, with constant rank. Dividing the trace of $A$ on each cluster by this rank gives its smooth eigenvalue. The tangential equation identifies $e$ with eigenvalue $k$. For any other unit vector field in its bundle perpendicular to $e$, Codazzi paired with that field gives $Dk=0$, impossible. For any transverse eigenfield $V$ of value $y$, the $e$ pairing gives $(k-y)\langle V,\nabla_e e\rangle=Vk=0$, so $e$ is geodesic.

On $e^\perp$, $L=-\nabla e$ is symmetric by the level-set Hessian. Codazzi gives $(\nabla_e A)V=(A-k)L V$. Symmetry gives $AL=LA$. Projecting the derivative of $AV=yV$ onto the $y$-bundle gives $(y-k)L V=(Dy)V$, proving scalarity on the entire bundle. No choice of parallel principal frame is required. The curvature definition gives $R(V,e)e=(\nabla_e L)V-L^2 V$ and Gauss gives $(1+ky)V$. Differentiating $\langle LV,V\rangle$ adds no frame term since $V$ is unit and $LV=aV$. This gives both first-order equations in (1). Finally $\sum y_j=nH-k=-3k$, $\operatorname{div}e=-T$, and $\Delta k=-D^2k+T Dk$, fixing the normal sign. Polynomial ODE regularity on the arc gives analyticity even for a merely smooth immersion.

## Direction representation, polynomial and finiteness

Take $u_j$ to be the normalization of $p+a_jq+y_jN$ initially. Its coordinates in the rotating frame solve
$$
 D(\rho,Q,W)=(-Q,\rho+kW,-kQ).
$$
The quotients $Q/\rho,W/\rho$ have the required initial values and derivatives. Uniqueness proves (3) after shrinking the arc. The real unit normalization gives $\rho^2(1+a_j^2+y_j^2)=1$. [Fu, Hong and Yang, pp. 8–9, Lemma 3.2](https://arxiv.org/pdf/2610.04165v2#page=9) conserve the same expression but choose a different initial scale, as discussed below.

To check the residual I used
$$
 -3D^2 k=\sum_j\left[(y_j-k)(1+2a_j^2+ky_j)-a_jDk\right],
 \qquad -3Dk=\sum_j(y_j-k)a_j .
$$
For equal pairs put $u=r/3$. Then $Dk=(1+u)ka$ and
$$
 \mathcal R/k=(1+u)[1+(2+u-3u)a^2-u y^2]-(u^2+3u)y^2+3u+1 .
$$
This reproduces (4), including $\alpha-\beta=\gamma$. On a nonzero arc the derivative of the vanishing bracket is $2a(\beta-u\gamma y^2)$. Its second factor is strictly negative even for $r=3$, where $\alpha=0$. This excludes nonconstant $k$ when all directions are parallel, including $r=1$.

Use the fraction field of analytic germs. Equation (2) and the rational formulas for $k,a_j,y_j$ close the derivation in the finitely generated frame field. Since $Dp=-q$ has unit square, $\mathbb C(p)$ has transcendence degree one or two. In the first case differentiate all relations on $p$. The generic tangent line over $\mathbb C(p)$ contains $q$ after scalar extension. It cannot be isotropic since $q^2=1$. Normalizing any generator costs at most a quadratic extension. Orientation gives $N=p\times q$.

In the second case the chart (5) identifies the generic fiber with $A^2+B^2=1$, with Laurent coordinate $A+iB$ and inverse $A-iB$. The denominators $\rho_j$ belong to the base and are nonzero. Thus $\mathcal R$ is a Laurent polynomial on the fiber. To test nonvanishing choose $p_0$ as at line 63 and also avoid the two real poles of the chart. Only finitely many choices are forbidden on a circle. Approach along $p=\cos s\,p_0+\sin s\,u_1$ with $q$ fixed normal to this plane and $N=p\times q$. The $m$ parallel pairs have $a=0$, $y=\pm\cot s$, with the same sign for all. By the residual formula above, every other summand of $-3D^2k$ is at most quadratic in the large variable. The cubic coefficient of $\mathcal R$ is $(-m/3)\beta(m)\ne0$ since the sole explicit dimension term $k(r+1)$ is linear. Clearing Laurent powers gives a nonzero algebraic relation for $A+iB$ on the actual orbit. This proves finiteness without assuming an algebraic parametrization by arclength.

## Dominant projection and the change of coefficient field

The chart has $p_1-i p_2=h^{-1}$, $p_3=t/h$. Direct multiplication gives precisely $L\cdot J=-1$, $M^2=1$ as the nonzero pairings. In $Dp=-q$ the coefficients of $L/h+hJ/2$ and $M$ are $-Dh/h$ and $Dt/h$, respectively. Thus (6) holds. A single primitive element for $F/\mathbb C(h,t)$ suffices for the embedding. Its separable polynomial remains separable over $K((h))$, $K=\overline{\mathbb C(t)}$. [Mannaa and Coquand, Theorem 1.9 and Corollary 1.10](https://arxiv.org/pdf/1304.6770#page=6) give splitting after finite ramification. Choosing a root embeds the whole field. For a minimal polynomial $P$ of any algebraic element $w$, the identity $P'(w)Dw=-(DP)(w)$ with $D$ on the coefficients on the right proves the derivation formula, even though the base need not be stable under $D$.

Write $g_j=\ell_j''/\ell_j$. Before changing coefficients I get exactly
$$
 a_j=\frac{a(1+h^2g_j/2)+hBv_j}{1-h^2g_j/2},\qquad
 y_j=\frac{b(1+h^2g_j/2)+h\eta A v_j}{1-h^2g_j/2}.
$$
Each denominator is a unit. A pole forces both $a,b$ to have equal negative order, with leading squares opposite. Their common substitutions into the homogeneous cubic give $(-r b/3)(\alpha-\beta)a^2$ at leading order, impossible. When bounded, $D$ kills residues, giving $0=1+a_0^2-(r/3)b_0^2=-(1+r/3)b_0^2$. Thus $a_0=\pm i$ and $k$ has positive order $\lambda$. On a term of nonzero order $\lambda$ the leading multiplier of $D$ is $a_0\lambda$. The normal equation yields $(\lambda+1)(\lambda-r-1)=0$, so $\lambda=r+1$.

I checked the [X162 lift](../../../swarm/X162/fields.md#a-single-formal-change-for-two-uses) directly. In $D/a=h\partial_h+C\partial_t$ the multiplier $C=-hB/a$ has order **strictly greater than one**, since $B$ has zero residue. The recursion at line 108 follows by matching degree $j/e$ with nonzero multiplier $j/e$ for $j>0$. The unique lifts respect sums, products and inverses and fix complex scalars. Successive subtraction converges formally in the same complete discretely valued series field. The operator is continuous, so on the new expansion $D/a=h\partial_h$. The lifted $t$ differs from the old one by order greater than one, enough even with fractional powers for $p=h^{-1}L(t)+O(1)$. This does not set the derivative of the original parameter to zero.

Since $q=O(h^{-1})$, $DN=-kq=O(h^r)$. The Euler operator detects every nonconstant exponent below $r$, yielding $N=N_0+O(h^r)$. Unit length and $N_0\cdot L=0$ give $N_0=\epsilon(M+cL)$. Direct multiplication confirms the three pairings asserted for $J_c$. Put $x^{-1}=-p\cdot J_c\sim h^{-1}$. Then $d=p\cdot(N_0-N)=O(x^{r-1})$ and $1=d^2-2f/x$. In particular
$$
 \frac{x\rho_j}{\ell_j}
 =1+xd\epsilon(v_j+c)+\tfrac12 x^2(d^2-1)(g_j+c v_j+c^2/2),
 \qquad
 \frac{xN\cdot u_j}{\ell_j}=x\epsilon(v_j+c)+O(x^{r+1}).
$$
At $r=3$ the term $xd$ has order at least three in the denominator and can affect $y_j$ only from order four. The numerator error starts at four as well. Inversion thus gives the **positive** cubic correction at lines 119–121. Only $x\sim h$ is needed to compare the two orders in succession. The identities in (8) hold in the new coefficient field, and the lift of $t$ is transcendental by reduction.

For an independent check, $2g_j=v_j^2-\ell_j^{-2}$ by the discriminant. The second sum of (8), once $\sum(v_j+c)=0$, equals
$$
 \tfrac12\sum_j (v_j+c)\big((v_j+c)^2-\ell_j^{-2}\big).
$$
A real unit direction gives a quadratic of discriminant one or a linear polynomial of slope $\pm1$. At a finite root the derivative squared is one. Different real lines have no common root since their orthogonal complement is spanned by a real nonisotropic vector. With $p_*=m/r$ the third-order coefficient is
$$
 \tfrac12\left[m(1-p_*)^3-(r-m)p_*^3-m(1-p_*)\right]
 =-m p_*(1-p_*)\ne0 .
$$
This tests an identity in the free rational variable. It requires no simultaneous specialization of $h$ and $t$.

## Curve and all pole orders

The [smooth projective model theorem](https://stacks.math.columbia.edu/tag/0BXX) applies over $\mathbb C$. The nonconstant map to $\mathbb P^1$ defined by $k$ is dominant and proper, hence hits infinity. A uniformizer $z$ in the local ring has $Dz\ne0$ since otherwise separability over $\mathbb C(z)$ would force $D=0$. Thus $D=v z^{-\delta}z\partial_z$ with $v$ a unit. Writing $\rho_j=z^{-h_j}$ times a unit gives $a_j=v z^{-\delta}(h_j+O(z))$. Bounded $a_j,Da_j$ when $\delta\le0$ contradict $\sum ky_j=-3k^2$. When $\delta>0$, $ky_j=Da_j-a_j^2-1$ has pole order at most $2\delta$, hence $l\le\delta$ by the same sum.

If $l=\delta$, divide the two derivative equations at order $-2\delta$ by $v_0^2$. They give $K_*Y_j=-h_j(h_j+\delta)$ and $(h_j+\delta)Y_j=K_*h_j$. This includes $Y_j=0$ when $h_j=0$. Otherwise $(h_j+\delta)^2=-K_*^2$ and $Y_j^2=-h_j^2$. The trace gives $\sum h_j(h_j+\delta)=3K_*^2$. Dividing the normal equation at order $-3\delta$ by $v_0^3K_*$ gives
$$
 2\delta^2=-\delta\sum h_j+K_*^2-\sum h_j^2=-2K_*^2 .
$$
Consequently all nonzero $h_j$ equal $-2\delta$, each contributing $2K_*$ to a sum required to be $-3K_*$.

If $0<l<\delta$, any $y_j$ with pole order $b>\delta$ has $h_j=-b$ by $D\log y_j=(1-k/y_j)a_j$. The coefficient of $ky_j$ at order $-2\delta$ is $-v_0^2 b(b-\delta)$. This forces $b=2\delta-l$ and identical nonzero leading coefficients for all such $y_j$, contradicting the trace. Therefore the $Y_j$ of the draft exist at order $-\delta$. The first-order equations force $h_j=0,-\delta$, and $Y_j=0$ outside the latter set. The trace gives $\sum Y_j=0$. At order $-l-2\delta$, $D^2 k$ contributes $l(l+\delta)$ and $TDk$ contributes $lm\delta$ after division by $v_0^3 K_*$. The $k^3$ and linear terms are of higher order. This verifies (10).

For $m\le1$ the trace forces all $Y_j=0$, contrary to (10). Otherwise recover the unsquared Gram entry as $\rho_j\rho_s(1+a_ja_s+y_jy_s)=u_j\cdot u_s$. Squaring and using the two norm identities gives exactly lines 198–207. The coefficient $c_{js}$ is a real squared inner product of real unit vectors. At zero, $w_s=-1/w_j$ scales the imaginary part by $|w_j|^{-2}$. For $c_{js}>0$, the difference of $(1+w_j^2)(1+w_s^2)$ and $(1+w_jw_s)^2$ is $(w_s-w_j)^2$. Factoring over $\mathbb C$ gives the stated real $d$ and the imaginary part scales by $(1+d^2)/|1-dw_j|^2$. The denominator cannot vanish since that would require simultaneously $w_j=-d$ and $dw_j=1$. This includes $c_{js}=1$ and uses no division by $1+w_jw_s$. Thus the zero sum forces all $w_j$ real. The strictly negative left side of (10) is impossible.

## Scope, editorial points and project relevance

The regular patch is impossible. In dimension one the tangential equation gives $d(H^2)=0$, in dimension two the equal-pair calculation suffices, and in dimension three the cited local theorem applies. Thus the signed scalar is constant on each connected normal chart and $|H|$ is globally constant by connectedness. For nonminimal immersions the original normal equation now forces $\operatorname{tr}A^2=n$. For minimal immersions it gives no such constraint. The proof establishes neither an isoparametric spectrum nor the general classification by small hyperspheres and unequal-dimensional equal-radius products. It treats only codimension one.

* Line 50 gives the correct unit normalization. The initial denominator squared in Fu–Hong–Yang is $2+a_i^2+y_i^2$ at $c=1$. Their conserved value need only be at most one. The rescaling here follows directly from the choice of $u_i$.
* Line 63 could restrict the test explicitly to chart (5), as above. One product chart alone would require a density argument to prove global irreducibility. Alternatively the rotated charts cover the quadric and their preimages are irreducible open products with nonempty mutual overlaps.
* Line 220 lists the two main reality tests. The elementary sign argument at line 59 also uses reality, as does the construction of normalized real directions. No complex-data theorem is certified.
* The reviewed draft was untracked at inspection. The linked X162 file was tracked. I made no changes to the draft or graph.

This is a separate application of the coefficient-field technique, with no direct consequence for MHD or the round's finite-surface question. I found no biharmonic result in the graph requiring revision. No graph entry or further lane is proposed.
