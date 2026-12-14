# Colliding poles at the resonant torus

**Fixed degree extension.** [collisions.md](collisions.md) removes the tangency and smoothness requirements at fixed QS degree for simple central zeros, or algebraic coefficient dependence in direction, for every positive reciprocal power.

**CLAIM, internal proof.** This extends [poles.md](poles.md) to multiple zeros of the central profile, including taking **strength itself** to be Laurent polynomial. It uses both sides of one resonant torus at fixed nonzero shear. The new points are a zero-exponential-type uniqueness argument and algebraic independence of distinct inverse branches of an irrational logarithmic projection. The method gives a necessary condition even for singular algebraic curves, with qualifications in the final exclusion.

## 1. Statement

Use the nonrotational analytic filling with nonconstant pressure and the resonant coordinates of [poles.md, §§1–2](poles.md). Suppose a positive Laurent polynomial $P(q,Z,W)$ on the angular torus with a fixed finite support bound satisfies $L=1/|B|^2=P^{-k}$ on a collar, for a positive integer $k$. This includes $k=1$ for strength squared and $k=2$ for strength. Under the contrary hypothesis of nonzero shear $q$ is an analytic parameter, $P_0=P(0,Z)$ is nonconstant and independent of $W$, and
$$
              [Z^a W^{-b}]\,L(b/a,Z,W)=0                           \tag{1}
$$
for every fixed integer $b\ne0$ and all sufficiently large positive integers $a$. This holds without coprimality. Write $d>0$ for the largest exponent of $P_0$ and $D_x$ for the collar bound in $Z$.

**Theorem 1.** Under nonzero shear, around each exterior zero $\xi$ of $P_0$, of **any multiplicity**, the following identities hold identically for $0<|q|<\epsilon$:
$$
 \frac1{(2\pi i)^2}\oint_{|W|=1}\oint_{\partial D_\xi}
        L(q,Z,W)\,\big(W e^{-\log(Z/\xi)/q}\big)^b\,
                          d\log Z\,d\log W=0,\qquad b\in\mathbb Z\setminus\{0\}.
                                                                    \tag{2}
$$
Take disjoint small fixed disks $D_\xi$ avoiding zero and use the logarithm zero at $\xi$. The radius $\epsilon$ can be chosen independent of $b$ for fixed disks. Reality gives the corresponding interior conditions. The analytic part of this theorem also applies to jointly meromorphic continuations of $L$ with finitely many such clusters between the unit circle and a fixed larger circle, provided $L$ is holomorphic at small $q$ on the integration contours and elsewhere between those contours.

Here are consequences for the algebraic case. Fix sufficiently small real transcendental $q\ne0$ and put
$$
      \alpha=1/q,\quad \mathcal D=Z\partial_Z+\alpha W\partial_W .
$$
Call an irreducible component of $P=0$ in $(\mathbb C^*)^2$ **visible at $\xi$** if some of its roots over $|W|=1$ lie in $D_\xi$. The circles over the boundaries of the disks are root-free, so roots cannot leave a cluster while $W$ travels in a small annulus. A binomial component visible there must be vertical, meaning $Z$ constant. Indeed over a full lifted circle the winding of $Z$ is zero.

At a generic point on a component $Q$ take the residue
$$
 R_Q(Z,W)=\operatorname{Res}_{t=0}
            L(q,Z e^t,W e^{\alpha t})\,dt .                        \tag{3}
$$
This is a rational function on the component even for repeated factors, since only finitely many derivatives enter.

**Theorem 2.** Suppose a nonvertical component $Q$ visible at $\xi$ has no **distinct** visible component there related to it by coordinatewise multiplication by constants in $(\mathbb C^*)^2$. Then $R_Q$ is constant on the component. In particular:

* If the pole of $L$ on $Q$ is simple, such a nonvertical component is impossible.
* For a pole of any order, it is impossible if there is even **one** affine point of $Q$ smooth on the reduced curve, on no other component, with $\mathcal D$ tangent there.
* Such a tangency exists if $Q$ is smooth in the affine torus and has no affine intersections with the other components. More generally disjointness is only needed at one smooth tangency. A reduced curve with transverse intersections passes this last tangency test when the magnetic direction is not tangent to the individual branches at any intersection and the individual components are smooth.

The translation exception can be narrowed: in the coordinates of the cluster the two points have to match under
$$
        W_2/W_1=\exp\big((\log(Z_2/\xi)-\log(Z_1/\xi))/q\big) .       \tag{4}
$$
Here the logarithms in (4) are **continued from the two initial cluster germs**, as in §§3 and 5, with possible integral turns along those paths. In particular the translation exception is absent when the underlying central root of $P_0$ is simple, irrespective of $k$.

**Corollary 3.** If $D_x=d$, nonzero shear is impossible whenever for arbitrarily close real transcendental $q$ each visible nonvertical component satisfies the nontranslation test above and either of the pole-order tests of Theorem 2. It suffices to test exterior clusters by reality. This includes arbitrary finite $W$ bandwidth and arbitrary central multiplicities for a square-free neighbouring squared strength with no distinct translated nonvertical components at the same cluster. It includes finite strength with simple or multiple central zeros under the stated tangency and nontranslation conditions. The hypotheses concern the spectra, not the location of singularities of the actual field in Cartesian space. No corresponding assertion is made for arbitrary smooth or analytic spectra.

## 2. Separating the clusters

For a fixed $b\ne0$, with the exponent $b/q$ in (2), denote its left side by $F_\xi(b/q)$ as a function of $t=b/q$. For $|t|$ sufficiently large it is holomorphic, and
$$
                   |F_\xi(t)|\le C_\delta e^{\delta |t|}
                       \quad\text{for every }\delta>0.              \tag{5}
$$
Indeed the disk contour can be shrunk as much as desired for all sufficiently small $|q|$, so that $|\log(Z/\xi)|<\delta$. On that fixed contour $L$ is uniformly bounded for $|W|=1$. This avoids all choices of branches of roots that split at $q=0$.

Move the $Z$ contour of (1) to radius $R$ beyond the exterior centers. Exactly as in [poles.md](poles.md),
$$
             \sum_\xi \xi^{-a} F_\xi(a)=O_b(R^{-a}).               \tag{6}
$$
Thus the sum of the generating series $\sum_{a\ge a_0}F_\xi(a)(y/\xi)^a$ is holomorphic for $|y|<R$. We give the precise uniqueness fact needed to separate them.

**Lemma 4.** Let $F(t)$ be holomorphic near infinity except possibly at infinity, satisfying (5). Then the series $G(w)=\sum_{a\ge a_0} F(a)w^a$ for sufficiently large $a_0$ can be continued along every path avoiding 0 and 1 from a small nonzero initial point. If the original germ extends holomorphically across 1 from the radial segment inside the disk, then $F=0$.

*Proof.* Split the Laurent series at infinity into an entire function $E(t)=\sum_{j\ge0} e_j t^j$ and $\sum_{j\ge1} c_j t^{-j}$ with $|c_j|\le C A^j$. The function $E$ satisfies (5) as well, so $\limsup (j!|e_j|)^{1/j}=0$ by the Cauchy estimate on the circle of radius $j/\delta$ and then $\delta\downarrow0$. Consequently
$$
                \sum_{j\ge0} e_j(w\partial_w)^j\frac{w^{a_0}}{1-w}
$$
is normally convergent on compact subsets off $0,1$, by local Cauchy estimates in $\log w$. It represents the entire part contribution, as one sees by taking coefficients on a small circle. The negative part is $\sum_{j\ge1} c_j Q_j(w)$ with $Q_j=\sum_{a\ge a_0} w^a a^{-j}$. Take $a_0>A$. The equations $w\partial_w Q_j=Q_{j-1}$, $Q_0=w^{a_0}/(1-w)$ give the desired continuations with normal convergence. More explicitly, for $A<A'<a_0$, $\sup_j (A')^j |Q_j|$ is initially finite, and on a compact path away from $0,1$ the integral recursion bounds it by a constant times $\exp(A'\int|dw/w|)$.

In the coordinate $z=\log w$ near $1$, $Q_0$ has residue $-1$ at zero. The monodromy increments of $Q_j$ around $1$ are
$$
                             -2\pi i\, z^{j-1}/(j-1)! .
$$
This follows by integrating the local Laurent series $j$ times, since regular terms and constants of integration give no increment. Thus extension across 1 forces every $c_j=0$ by normal convergence and uniqueness of the power series of the increment.

Finally the principal part at $z=0$ of the entire contribution is
$$
                      -\sum_{j\ge0}(-1)^j j! e_j\, z^{-j-1} .
$$
Indeed the regular part of $Q_0$ stays regular under the normally convergent differentiated series on a smaller disk. Holomorphic extension forces every $e_j=0$. This proves the lemma.

For each chosen $\xi$ take a path inside $|y|<|\xi|$ until its endpoint at $\xi$, avoiding zero and all other centers. By Lemma 4 those other series continue through the endpoint, while the sum is holomorphic there by (6). The chosen series therefore extends through $y=\xi$ on its original interior branch, giving $F_\xi=0$. Return to (2) and use the identity theorem on the punctured disk of the original fixed contours, common to all $b$. This proves Theorem 1.

## 3. Residues along irrational logarithmic fibers

Fix the real transcendental $q$ of Theorem 2. Write
$$
                 x=\log(Z/\xi),\quad f=W e^{-\alpha x}.
$$
Perturb the $W$ circle inside a narrow annulus if needed to avoid the finitely many exceptional values for the algebraic projections, intersections, and tangencies to $\mathcal D$. The logarithmic differential $d\log W-\alpha d\log Z$ on a nonconstant algebraic component is not identically zero, by irrationality and the integer orders at zeros and poles on its compact normalization. Thus there are only finitely many tangencies. A component with $W$ constant cannot be visible, by the root-free boundary of the disks. Over the chosen $W$ circle the cluster lifts to a finite union of oriented smooth analytic loops $\Gamma$ on the various components. Each winds positively in $W$, with winding zero in $Z$, hence winds positively under $f$.

The two-dimensional residue integral (2) can be evaluated in coordinates $x,f$, since $d\log Z\wedge d\log W=dx\wedge d\log f$. It gives
$$
                 \sum_\Gamma \oint_\Gamma f^b R_Q\,d\log f=0
                              \qquad (b\ne0).                      \tag{7}
$$
For precision, cut the original $Z$ contour down to the boundaries of very small tubes around the separate lifted loops over the $W$ circle. Instead of a small circle in $x$ at fixed $W$, take one in $x$ at fixed $f$ over each point of the lifted loop. Both are positively oriented transverse complex circles since the chosen projections are unramified there. They are homologous as tubes: in local normal coordinates their normal components to first order are nonvanishing complex multiples of the radius times $e^{i\theta}$. The base displacement and higher terms retract for small radius without hitting the curve, and a variable phase or radius of the normal circle only reparametrizes or deforms the tube. The integrand is a closed holomorphic two-form off the poles, so this replacement is valid also at **higher** pole order. Now the inner residue is exactly (3).

The direct and inverse moment expansions in $b$ in (7) show that
$$
          \frac{1}{2\pi i}\sum_\Gamma
               \oint_\Gamma\frac{y}{y-f}\,R_Q\, d\log f
$$
is constant for large $|y|$ and zero for small $|y|$. Take a generic radial segment joining these two regions, crossing the images transversely. The Cauchy jumps give a germ identity near the small end
$$
                             C=\sum_j \epsilon_j R_{Q_j}(P_j(y)),
                   \qquad \epsilon_j=\pm1,                         \tag{8}
$$
where $P_j$ are local inverse points on the components. Indeed each regular crossing deforms the contour past simple poles of the Cauchy kernel, producing the value at the inverse, with signs of crossing. Sum coincident traversals. The signs can be chosen so their sum for each component is its **positive total winding**, by starting at infinity and moving to zero. The germ identity follows by continuing the previous jumps at each step until the small end. The next paragraph explains why the required continuations can all be made.

Only finitely many crossings occur on a generic ray, since the argument functions on the compact loops have nonzero degrees and are real analytic. In continuing the inverse points use the logarithmic coordinate equation
$$
                  (d\log W-\alpha d\log Z)(dP_j)=d\log y.
$$
Avoid on the ray every argument modulo $2\pi$ of a critical value or a pole of $R_Q$ under **any** sheet of the logarithms, a countable set. On the compact normalization the differential on the left has simple poles at every puncture (integer orders and irrationality). Along a radial segment of finite log length the inverse cannot run to a puncture since the dual vector field vanishes there. At an ordinary point analytic continuation is automatic. If continuation stops at finite length, any accumulation at an ordinary point would permit continuation by uniform local existence. Hence the cluster set would be a connected subset of the finite exceptional set, a single point. At an affine critical point a local logarithmic primitive is single-valued, so the limiting point would have the forbidden argument. This proves the continuation claim.

## 4. Independence of the inverse germs

Here is the algebraic point needed to interpret (8). The individual inverse germs need not be algebraic functions of $y$.

**Lemma 5.** Suppose finitely many nonconstant point germs $P_j(y)=(Z_j,W_j)$ on irreducible algebraic curves in $(\mathbb C^*)^2$ satisfy
$$
                  d\log W_j-\alpha d\log Z_j=d\log y
$$
along the germs, with $\alpha$ real transcendental. Suppose every curve which is a translate of a one-dimensional subtorus is vertical. Then the nonvertical point germs are algebraically independent as curve parameters except for groups related by constant coordinatewise translations. A relation between a sum of rational functions of the individual points and a constant therefore separates into constant sums on those groups, independently of the vertical points.

*Proof.* Let $K$ be the field over $\mathbb C$ generated by all the coordinate germs. It is stable under $D=y\partial_y$: the equation of each curve and the logarithmic equation determine the two derivatives rationally at a generic point. Its constants are precisely $\mathbb C$ by the germ realization. In the vector space of algebraic differentials $\Omega_{K/\mathbb C}$ write
$$
                    \eta_j=d\log W_j-\alpha d\log Z_j .
$$
Here these are **abstract field differentials**, not the pullbacks on a one-dimensional analytic germ. They span the space, since each pair generates a field of transcendence degree one and $\eta_j(D)=1$. Choose a basis from them, indexed by $i=1,\ldots,d$ where $d=\operatorname{trdeg} K$. All coefficients in $\eta_j=\sum_i c_{ji}\eta_i$ are complex constants: the Lie derivative of each $\eta_j$ along $D$ is zero by closedness and evaluation 1, so applying it differentiates only the coefficients. The basis point parameters are algebraically independent, and $K$ is finite over their product field. This follows also by taking a nonconstant coordinate from each basis point, whose differential is a nonzero multiple of $\eta_i$, and using characteristic zero.

Fix $i$, treat the other basis parameters as constants, and pass to an algebraic closure of that constant field. We are on a one-variable algebraic function field finite over the curve of $P_i$, and the differential relation reduces to $\eta_j=c_{ji}\eta_i$. At every point of the compact curve of this field take residues:
$$
       \operatorname{ord} W_j-\alpha\operatorname{ord} Z_j
          =c_{ji}\big(\operatorname{ord} W_i-\alpha\operatorname{ord} Z_i\big).
                                                                    \tag{9}
$$
When $P_i$ is nonvertical, its two coordinate divisors are linearly independent over $\mathbb Q$. Otherwise a nontrivial monomial would be constant, contrary to the non-binomial hypothesis. This independence persists under finite pullback. Use two points with independent order pairs. Equation (9) says a rational two-by-two matrix has the row eigenvector $(1,-\alpha)$ with eigenvalue $c_{ji}$. Transcendence forces that matrix scalar, hence $c_{ji}$ rational. Applying (9) at all points now gives separate equality of the two orders with this same multiplier. A function with zero divisor on a complete curve is constant. Clearing denominators therefore gives, on this one-variable field,
$$
                    d\log Z_j=c_{ji}d\log Z_i,\qquad
                    d\log W_j=c_{ji}d\log W_i .                  \tag{10}
$$
If $P_i$ is vertical and $c_{ji}\ne0$, (9) instead shows that both divisors for $P_j$ are rational multiples of the divisor of $W_i$, by using one point where its order is nonzero and then irrationality at all the others. There is a monomial relation on this fiber, which cannot hold on a nonconstant image in the fixed non-binomial curve of a nonvertical $P_j$. Indeed that curve remains irreducible and non-binomial over the extended constant field. Thus a nonvertical $P_j$ has zero coefficients at vertical basis indices, with both differentials zero in those directions.

The one-variable relations (10) for all $i$ determine the full differentials in $\Omega_{K/\mathbb C}$ by testing in each independent coordinate direction. Thus for a nonvertical $j$ each of $d\log Z_j,d\log W_j$ is the corresponding sum over $i$ with the same multipliers $c_{ji}$. Their wedge is zero. If two multipliers were nonzero, two independent nonvertical basis points would have equal ratios $d\log W_i/d\log Z_i$. By algebraic independence that ratio would be constant, hence rational by the order formula and giving a binomial relation, impossible. There is just one nonzero multiplier and it equals one by evaluation on $D$. Hence both coordinate ratios to that basis point are constants. Vertical points themselves contribute only functions of the single parameter $y$ via $W_j=\mathrm{const}\cdot y$, included in the independent basis when present. This proves the independence statement, and the sum assertion follows by differentiation along any independent nonvertical parameter. $\square$

## 5. From independence to the obstruction

No nonvertical component here is invariant under a nontrivial translation occurring in Lemma 5 for inverse branches on the **same** component. In fact its translation stabilizer is finite: differences of exponents in an irreducible defining polynomial span rank two, and comparing coefficients after translation gives the two character conditions. The two translation constants are then roots of unity. The inverse germs have the same $f$ value with continued logarithms, so (4) and irrationality force both constants one, even allowing a full logarithmic turn in the continuation. For two distinct components a relation of the germs implies an actual translation of the curves by density. Moreover (4) holds with the corresponding continued logarithms. For the nontranslation hypothesis in Theorem 2 no choice of logarithm is needed.

Thus for a component as in Theorem 2, distinct inverse points in (8) are independent curve parameters except for exact repetitions. The sum of signs on that component is positive by §3. Some point after collecting repetitions has nonzero coefficient, so Lemma 5 forces $R_Q$ constant.

For a simple pole $k=1$ with simple factor, $R_Q=1/(\mathcal D P)$ on the component. Constancy makes $\mathcal D P$ a nonzero constant there. The argument of [poles.md, §7](poles.md) makes the component a subtorus translate, hence vertical. For completeness the compact normalization has at least two punctures, and the logarithmic differential of §3 has poles exactly there and cannot have a zero at a smooth affine point where $\mathcal D$ is transverse. If the curve is affine smooth and never tangent, the differential degree formula forces exactly two punctures and genus zero. Both coordinates are then monomials in the same rational parameter. This also proves the existence of a tangency for every smooth affine non-binomial curve.

For pole order $m\ge1$, take a point of smooth isolated tangency as specified in Theorem 2. In local coordinates $x=\log Z$, $y=\log W-\alpha\log Z$ centered there, write the reduced branch as $y=h(x)$ with $h(x)$ of order $l\ge2$. Then the integrand of (3) along a line is
$$
                      \frac{A(x,y)}{(y-h(x))^m}\,dx
$$
with $A$ an analytic unit. At a generic nearby point the residue is a nonzero constant multiple of the $(m-1)$-st derivative in $s=h(x)$ at $s=y$ of $A(x(s),y)x'(s)$, holding $y$ fixed. Its leading power is $y^{1/l-m}$, with coefficient proportional to $A(0,0)\prod_{j=0}^{m-1}(1/l-j)\ne0$. Hence the residue has a pole and cannot be constant. This proves Theorem 2. The use of $m$ here is the actual multiplicity of the reciprocal pole, including powers of a factor of $P$.

Finally, under the hypotheses of Corollary 3, all components over the central clusters must be vertical. If $D_x=d$, these exhaust the roots for any $W$ near the unit circle by the fixed degree and continuity of the extreme coefficients. It follows at the indicated parameters that $P=A(Z)B_1(W)$ by comparing the polynomial in $Z$ with its root factorization. Such product form holds on the collar by analyticity of the two-by-two minors of the coefficient matrix and accumulation at zero. If both factors are nonconstant this contradicts the high-rational edge collision test in [trace.md, §3](trace.md), since distinct univariate factors in different variables do not collide on a common edge and distinct factors in one variable have different roots. That argument works verbatim for every $k\ge1$. If only the $Z$ factor varies in angle, we have an excluded angular shell. This proves the corollary.

The argument does not forbid escaping components at unbounded $Z$ when the collar degree increases. In the multiple-pole case tangencies hidden at singular points and cancellations between translated components require further analysis. The entire-function separation in Theorem 1 does not require the algebraic assumptions of Lemma 5.
