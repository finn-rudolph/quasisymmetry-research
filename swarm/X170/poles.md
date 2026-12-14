# Accumulating rationals at a resonant QS torus

**Stronger bounds.** [triple.md](triple.md) uses the continued simple zeros here to improve the bandwidth inequality from $D_x\ge r$ to $D_x\ge 3r/2$ at nonzero shear. [bandwidth.md](bandwidth.md) gives the final bound $D_x\ge d+r_{\rm res}$ for arbitrary reciprocal powers, where $r_{\rm res}$ counts nonzero central residues, and a separate restriction involving the full range of transform.

**CLAIM, internal proof.** A nonlocal test at fixed nonzero shear. Theorem 1 excludes a family of analytic resonant traces and all nearby finite Fourier continuations of a specified bandwidth. The allowed bandwidth in the field-line angle is **unbounded a priori**. Proposition 2 gives the underlying moving-pole test, also for some infinite spectra. The proof uses the exact conditions at the two sequences of accumulating rational surfaces. Their effect can be exponentially small at any one high denominator.

## 1. Statement

Assume the analytic Cartesian hypotheses of the [brief](BRIEF.md), with **nonconstant pressure on the domain**. Fix a resonant angular QS torus and use a unimodular angular basis $(x,t)$ as in [return.md](return.md), with $x$ the primitive QS angle on that torus. The magnetic direction is
$$
 D=\partial_t+q\partial_x,\qquad q=0\text{ on the selected torus}.
$$
Call $Z=e^{ix}$, $W=e^{it}$ and $P=|B|^2$. The letter $P$ here denotes strength squared. Fourier bounds in $x$ depend on the complementary marking $t$. The result applies when they hold in any one such marking.

**Theorem 1.** Suppose $P$ is a Laurent polynomial in $(Z,W)$ with fixed finite support bound on a collar of the torus. Write $P_0(Z)$ for the nonconstant central trace, with largest exponent $d>0$. Suppose $P_0$ has $r$ distinct **simple** roots in $\mathbb C^*$ (count both inside and outside). If the largest $x$-frequency throughout the collar is $D_x<r$, then the shear vanishes. In particular when the central zeros are simple one may take **any $D_x<2d$**, with arbitrary finite bandwidth in $t$, arbitrary phases and pressure profile, arbitrary position of the torus and arbitrary resonant winding.

More precisely, at nonzero shear there are $r$ distinct analytic functions $\zeta_i(q)$, continuing those simple zeros, such that for each nearby torus
$$
 P(Z,W)=P_{\rm av}(Z)+
       \prod_{i=1}^r(Z-\zeta_i(q))^2\,R(Z,W),                       \tag{1}
$$
where $P_{\rm av}$ denotes the $W$-mean, $P_{\rm av}(\zeta_i(q))=0$ and $R$ is a Laurent polynomial. Thus **every off-line coefficient has a double zero on each of these circles in the complexification**, even the modes that first enter arbitrarily late in the radial expansion. The theorem follows since a nonzero Laurent polynomial with exponents from $-D_x$ to $D_x$ has at most $2D_x$ zeros counting multiplicity. Otherwise an angular QS shell would result, contradicting [da88e81d](../../knowledge/graph/da88e81d.md). Pressure can have any finite order of vanishing of its derivative on the given torus. The [one-torus condition](return.md) already requires a critical pressure there.

## 2. Analyticity and the two-sided rational constraints

Suppose the shear is nonzero, so $q$ can be used as local label. We may use **jointly analytic** centered angles and label. Indeed $p$ is analytic since its gradient is. Write $p-p_0$ in a smooth transverse label $s$ as $s^k h(s)$ with $h(0)\ne0$. The order $k$ is finite, since flatness in $s$ would imply spatial flatness and constant pressure. The signed root $s|h(s)|^{1/k}$ is a regular analytic label. Locally at each point take a constant vector $v$ transverse to the given surface. The analytic function $y=\partial_v^{k-1}p$ (use $p-p_0$ at $k=1$) vanishes on the surface and has nonzero transverse derivative. In the analytic coordinate $y$ the pressure difference equals $y^k$ times an analytic unit by Taylor division, so the signed root is analytic. This also proves analyticity of the regular surface itself.

Transport angular cycles by the analytic gradient flow of the label divided by the squared gradient norm. The two closed tangential forms $B^\flat$ and the contraction of $B$ with the tangential volume density after factoring out the label differential have analytic periods. Closedness follows respectively from tangency of $J$ and solenoidality. Their wedge has strict sign, so the period matrix is invertible. Normalizing the periods to the marked basis and integrating from an analytic section gives joint analytic Boozer angles. The degree-one local angular diffeomorphisms are global by compactness. The direction $q$ is analytic by the same periods, with nonzero derivative by assumption. Translations of angles depending on label do not affect the hypotheses of Theorem 1.

On each nearby torus with $q=b/a$, $a>0$, $b$ a nonzero integer, solvability of force balance gives
$$
 [Z^a W^{-b}]\,P(q,Z,W)^{-1}=0 .                               \tag{2}
$$
Indeed in a flux coordinate the radial covector component $K$ obeys $D K=\mathrm{const}+p' H$ with $H=\mathrm{const}/P$ and $p'\ne0$ off the central level after shrinking the collar. See [return.md, §2](return.md). Here and below the bracket is a Laurent coefficient on the real angular torus. **No coprimality restriction** is needed in (2). We will use all large integers $a$ for every fixed positive and negative $b$.

## 3. Analytic separation of nearby poles

Put $L=1/P$. For this section it suffices that $L$ extend meromorphically in $Z$ from a neighbourhood of $|Z|=1$ through $1\le |Z|\le R$ for some $R>1$, jointly for complex $q$ near zero and $W$ in an annulus about its unit circle. Suppose the only singularities in that range are simple poles $Z=\zeta_i(q,W)$, analytic continuations of distinct constants $1<|\zeta_i^0|<R$. Denote the residues of $L\,dZ/Z$ by $A_i(q,W)$ and assume $A_i(0,W)$ are nonzero constants. All these hypotheses hold for Theorem 1 if all central roots out to $R$ are simple. We treat intervening multiple roots in §6.

Put
$$
 u_i(q,W)=-\frac{1}{q}\log\frac{\zeta_i(q,W)}{\zeta_i^0},\qquad
 f_i(q,W)=W\exp u_i(q,W).
$$
The logarithm takes value zero at $q=0$, so this is analytic through zero. For fixed $b\ne0$ and $q=b/a$ move just the $Z$ integration in (2) to radius $R$. The resulting estimate is
$$
 \sum_i (\zeta_i^0)^{-a} M_{i,b}(b/a)=O_b(R^{-a}),\qquad
 M_{i,b}(q)=\frac1{2\pi i}\oint A_i(q,W) f_i(q,W)^b\,\frac{dW}{W}. \tag{3}
$$
All $M_{i,b}$ are analytic on the same disk about zero, independently of $b$. It follows they are identically zero there. To see this take the least modulus $\rho$ still present, and the least Taylor order $l$ with some nonzero coefficient at that modulus. Multiply (3) by $a^l\rho^a$. A sum of the distinct unit phases $(\rho/\zeta_i^0)^a$ times constant coefficients tends to zero as $a$ runs through all sufficiently large integers. The Cesàro mean square tends to the sum of squared coefficient moduli, impossible. Repeat with the next modulus. The factor $b^l$ never vanishes.

Fourier modes of successive Taylor expansions on the central torus alone do not give (3). The changing integration frequency, the exact zeros for all sufficiently high denominators and real analyticity in the direction parameter all enter here.

## 4. A moment lemma

**Lemma.** Let $u$ be a Laurent polynomial on $\mathbb C^*$, $f(w)=w\exp u(w)$. If
$$
 \oint_{|w|=1} f(w)^b\,dw/w=0\qquad (b\in\mathbb Z\setminus\{0\}),
$$
then $u$ is constant.

*Proof.* Consider the Cauchy integral
$$
 C(y)=\frac1{2\pi i}\oint_{|w|=1}\frac{y}{y-f(w)}\,\frac{dw}{w}.
$$
It equals 1 near infinity and 0 near zero by the two moment expansions. Its jump across an oriented regular image arc is, up to orientation, the sum of
$$
 R(w(y))=\frac{1}{1+w(y)u'(w(y))}
$$
for the local inverse branches on that arc. This follows by deforming the integration contour across the simple poles $f(w)=y$. If the arc is traversed more than once, include all contributions with signs.

Take a radial segment from large to small modulus with generic argument, crossing the image transversely, avoiding the finitely many nonzero critical values. Such a segment exists since the argument on the circle is real analytic of degree one, its critical points are finite, and each regular ray has finitely many preimages. All inverse germs encountered continue along the remaining segment. In fact they satisfy $d\log w/d\log y=R(w)$, bounded at both $0$ and $\infty$, and away from these ends continuation can fail only at a critical value. Thus the analytic continuations of the jumps give an identity
$$
 1=\sum_{j=1}^h \epsilon_j R(w_j(y)),\qquad \epsilon_j\in\{1,-1\},      \tag{4}
$$
near the small end. It extends along the ray towards either zero or infinity, since no critical value lies on the ray.

If $u$ has a negative power, take $y\to0$. Every inverse branch leaves every compact subannulus, and at $w\to0$ one has $R(w)\to0$. At $w\to\infty$ the same limit holds if there is a positive power. Otherwise $f$ tends to infinity there and that end cannot occur. Thus every term in (4) tends to zero, impossible. If $u$ has positive powers only apart from a constant, use $y\to\infty$ instead. This proves the lemma. $\square$

## 5. The moving-pole condition

**Proposition 2.** Under the assumptions of §3 and (2), for each pole such that $u_i(0,W)$ is a Laurent polynomial, its first log velocity $u_i(0,W)$ is constant. Moreover, for all sufficiently small $q$,
$$
 A_i(q,W)=C_i(q)\left(1-\frac{W\partial_W\log\zeta_i(q,W)}q\right),
 \qquad C_i(q)\ne0.                                             \tag{5}
$$
The same equation (5) holds without the Laurent assumption if $W\mapsto f_i(0,W)$ is univalent on some annulus containing the unit circle.

*Proof.* In the Laurent case, the lemma applies at $q=0$ by (3) and the constant nonzero residue. Hence $f_i(0,W)$ is a constant times $W$. In either case $f_i(q,W)$ remains univalent on a slightly smaller closed annulus about the unit circle for all small $q$, by compactness, nonvanishing derivative and the local inverse theorem. Its image of the circle winds once around zero. The form
$$
 A_i(q,W)d\log W-C_i(q)d\log f_i(q,W),\qquad
 C_i(q)=\frac1{2\pi i}\oint A_i(q,W)d\log W ,
$$
has all Laurent moments in $f_i$ zero, including degree zero by construction. In the image variable it is holomorphic near a simple closed curve surrounding zero. Its Cauchy integral vanishes on both complementary components by the expansions at zero and infinity, hence its jump is zero and the form vanishes. This gives (5). $\square$

For $L=1/P$ and a simple zero the velocity $u_i(0,W)$ in Theorem 1 is a Laurent polynomial by implicit differentiation. Equivalently (5) states
$$
 \left.(q Z\partial_Z+W\partial_W)P\right|_{Z=\zeta_i(q,W)}
       =q/C_i(q).                                                \tag{6}
$$
Thus the derivative in the **actual** magnetic direction is constant on the entire complex zero branch. This extends the usual no-resonant-mode test to a constraint on complex singularities. A simple pole of $L$ oblique to this direction can be locally integrated with only a constant logarithmic coefficient. Proposition 2 also works with infinite Fourier spectra satisfying its explicit continuation or univalence hypotheses.

## 6. Simple poles beyond a multiple one

In Theorem 1 the separation in §3 works for **every simple root** irrespective of the multiplicities of the others. Here is a justification avoiding any choice of Puiseux sheets for the latter.

Use disjoint small fixed disks about all exterior roots, bounded away from $|Z|=1$, inside a large fixed radius $R$. For small $|q|$, $|W|=1$, all exterior zeros up to this radius stay in these disks. With $b\ne0$ fixed and $a\ge a_0$ large, the sum of the integrals over their boundaries
$$
 c_{i,a}=\frac1{(2\pi i)^2}\oint_{|W|=1}\oint_{\partial D_i}
 L(b/a,Z,W)Z^{-a}W^b\,\frac{dZ}{Z}\frac{dW}{W}
$$
is $O_b(R^{-a})$. Thus the sum of the generating functions $\sum_{a\ge a_0} c_{i,a} y^a$ is holomorphic for $|y|<R$.

Fix a simple center $\xi$. The generating functions of **all other disks** continue along a path from a nonzero small $y$ up to $y=\xi$ lying inside $|y|<|\xi|$ except for the endpoint and staying clear of all the other closed disks. To see this, expand $L(q,Z,W)=\sum_{j\ge0} L_j(Z,W)q^j$ on their contours with $|b^j L_j|\le C A^j$, taking $a_0>A$. The kernels to continue in the integrals are
$$
 Q_j(y/Z)=\sum_{a\ge a_0}(y/Z)^a a^{-j}.
$$
Here $Q_0(w)=w^{a_0}/(1-w)$, and $y\partial_y Q_j=Q_{j-1}$ for $j\ge1$. Continue by integration along the path. In the weighted norm $\sup_j A^j |Q_j|$ the initial sequence is bounded uniformly on the contours. On the path $Q_0$ stays bounded and the integral recursions give a bound by a constant times $\exp(A\int|dy/y|)$, by iteration. One may enlarge $A$ slightly with $A<a_0$ for normal convergence, and append short paths at the endpoint for holomorphic extension there. These arguments apply uniformly to the compact contours (the bounded $W^b$ factor is harmless).

It follows that the simple center's generating series continues holomorphically through its radial boundary point $y=\xi$. But its coefficients are $\xi^{-a} M_{i,b}(b/a)$ by the simple residue. If $M_{i,b}$ had finite vanishing order $l$ at zero, applying $(y\partial_y)^l$ and multiplying by $1-y/\xi$ on the radius $y=r\xi$, $r\uparrow1$, would give a nonzero limit by the elementary Abel limit for a convergent sequence. This is impossible for a holomorphic extension. Thus (3) again gives vanishing of the individual moments. The disks and the path can be chosen anew for each simple center.

## 7. From the moving-pole condition to (1)

Fix a sufficiently small real irrational $q$. Let $Q$ be an irreducible Laurent factor of $P(q,\cdot,\cdot)$ containing the simple branch. By (6), $Q$ divides
$$
 (q Z\partial_Z+W\partial_W)P-q/C_i(q),
$$
since the common zero set contains an analytic arc. Consequently on $Q=0$ in $(\mathbb C^*)^2$ the curve is smooth, other factors do not vanish, and the logarithmic direction $(q,1)$ is nowhere tangent.

Here is a useful elementary algebraic curve argument. On the smooth compact model of $Q=0$, the meromorphic differential
$$
 \eta=d\log Z-q\,d\log W
$$
has no zeros on the affine part by nontangency. At every missing point at least one of $Z,W$ has nonzero order, since the affine part is smooth. Hence $\eta$ has a simple pole there with nonzero residue by irrationality. There are at least two missing points since a nonconstant coordinate has a zero and a pole. The degree formula for a meromorphic differential, $2g-2$, now forces genus zero and exactly two missing points. With a parameter $v$ putting them at zero and infinity both coordinates are constants times integer powers of $v$. Thus $Q=0$ is a translate of a one-dimensional subtorus. On the branch parametrized by $W$ around the circle, $Z=\zeta_i(q,W)$ has winding zero and $W$ winding one, so $Z$ is constant. In particular the whole component is vertical.

Irrational values are dense, so the continued roots $\zeta_i$ are functions of $q$ alone. On these circles (6) says $Z\partial_Z P$ is constant in $W$. Every nonzero $W$ coefficient therefore vanishes at each such root with multiplicity at least two. The same holds at the reflected interior roots since $P$ is real on the angular torus. This proves (1) and Theorem 1. $\square$

## 8. Scope

* If only one simple pair is accessible and no degree bound is used, (1) still imposes two double zeros on **every** off-line coefficient. For simple central zeros, the first off-line radial Taylor coefficient is divisible, over the Laurent ring, by $P_0^2$.
* Example of an excluded spectrum at arbitrary resonant winding. Start with any strictly positive nonconstant first harmonic $P_0=a+b\cos x$, $a>|b|>0$. Permit changes in all three coefficients $P_{-1}(q,W),P_0(q,W),P_1(q,W)$ of $Z^{-1},1,Z$, with finite arbitrary Fourier expansions in $W$. Active neighbouring pressure and nonzero shear are impossible in the nonrotational analytic filling. This includes many perturbations for which the first off-line term appears at very high radial order.
* The two-sided hypothesis is substantive in the moment lemma. The proof uses full analyticity in the radial variable and exact solvability at arbitrarily close rationals. A fixed finite set of such solvability conditions would not yield (3). At locally constant pressure (2) is unavailable. The estimate says nothing without further work about moving multiple zeros, additional factors escaping to infinity, or a general analytic reciprocal with no suitable meromorphic continuation.
