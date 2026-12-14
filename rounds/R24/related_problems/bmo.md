# A pole argument for constant mean curvature of biharmonic hypersurfaces in spheres

**CLAIM. Research draft, 14 December 2026.** The following is my proposed argument. It has had internal checks only. It concerns the constant mean curvature (CMC) assertion called the BMO conjecture by [Fu, Hong and Yang, pp. 2–3](https://arxiv.org/pdf/2610.04165v2#page=2). The stronger classification of all proper biharmonic hypersurfaces as pieces of small spheres or particular products of spheres is a separate problem.

## 1. Statement and reduction

**Geometric claim.** Let $M^n\to S^{n+1}(1)$ be a smooth connected biharmonic isometric immersion. Then its mean curvature is constant, measured with respect to a local unit normal, and its absolute value is globally constant. No completeness, compactness, embeddedness or assumption on the number of principal curvatures is imposed.

Use the standard scalar mean curvature $H=\operatorname{tr} A/n$ and Laplacian $\Delta=-\operatorname{div}\operatorname{grad}$. The equations for the shape operator $A$ are

$$
 \Delta H+ H\operatorname{tr}(A^2)=nH,\qquad
 2A\nabla H+nH\nabla H=0.
$$

For the equations and the following reduction see [Fu–Hong–Yang, Propositions 2.1 and 2.3, (2.3)–(2.4), with $c=1$](https://arxiv.org/pdf/2610.04165v2#page=5). I include the reduction to fix the signs. If $H$ varies, choose a patch where $\nabla H\ne0$ and the number of distinct eigenvalues is locally constant, by maximizing this number on the open set in question. There $e=\nabla H/|\nabla H|$ has principal curvature $k=-nH/2$, which is simple. Indeed for another unit principal field $v\perp e$ with that same eigenvalue, pairing $(\nabla_e A)v=(\nabla_v A)e$ with $v$ gives $e k=0$. Pairing with $e$ for each transverse principal field now gives $\nabla_e e=0$ since $v k=0$.

Write $r=n-1$, and take an orthonormal frame of transverse principal fields $v_i$ with eigenvalues $y_i$ counted with multiplicity. The endomorphism $L(v)=-\nabla_v e$ on the level hypersurfaces of $H$ is symmetric. The transverse part of Codazzi gives $(\nabla_e A)_{\rm tan}=(A-k)L$. Hence $A$ commutes with $L$ there and $L$ is scalar on each transverse eigenspace, with entries $a_i$ satisfying $e y_i=(y_i-k)a_i$. The Riccati equation along $e$ is $\nabla_e L=L^2+R(\,\cdot\,,e)e$, with sectional curvature $1+k y_i$ by the Gauss equation. The scalar normal equation uses $\operatorname{div}e=-\sum a_i$.

Consequently along one unit-speed $e$-curve, with $D$ denoting its arclength derivative, we get

$$
 \begin{aligned}
 k&=-\tfrac13\sum_i y_i,& T&=\sum_i a_i,& S&=k^2+\sum_i y_i^2,\\
 D y_i&=(y_i-k)a_i,& D a_i&=1+a_i^2+k y_i,\\
 D^2 k&=T Dk + k(S-r-1).
 \end{aligned}\tag{1}
$$

Here $Dk\ne0$ on the chosen arc. The first two lines are a polynomial ODE after substitution for $k$, so all these functions are real analytic there. The last line imposes an extra polynomial identity after two differentiations of the trace.

**ODE claim.** Every real solution of (1) on an open interval has constant $k$ for $r\ge3$. This is the only new assertion needed for $n\ge4$. For $n=3$ use [Balmuş–Montaldo–Oniciuc, Theorem 3.3](https://arxiv.org/pdf/0709.2023#page=4). The case $n=2$ follows from the single-direction calculation below, and for $n=1$ the tangential equation gives $H\nabla H=0$.

Assume from here on that $r\ge3$ and $k$ is nonconstant. We will first force the orbit onto an algebraic curve. A separate argument then excludes a pole of $k$ on that curve.

## 2. A three-dimensional state space in arbitrary dimension

Take a real oriented orthonormal frame $(p,q,N)$ in an auxiliary $\mathbb R^3$ evolving by

$$
 Dp=-q,\qquad Dq=p+kN,\qquad DN=-kq. \tag{2}
$$

The matrix is skew, so the frame stays orthonormal. At one initial point choose constant real unit vectors $u_i$ proportional to $p+a_i q+y_i N$. On a smaller open arc put $\rho_i=p\cdot u_i$. The quotients $(q\cdot u_i)/\rho_i$ and $(N\cdot u_i)/\rho_i$ agree with $a_i,y_i$ by the two first-order equations and uniqueness, treating $k$ as given. Thus

$$
 a_i=-D\log\rho_i,\qquad y_i=\frac{N\cdot u_i}{p\cdot u_i}. \tag{3}
$$

Here $D\log$ denotes logarithmic derivative and requires no choice of logarithm. Dot products over $\mathbb C$ below are bilinear. Repeated or parallel directions are allowed. The first integral $(1+a_i^2+y_i^2)\rho_i^2=1$ is the spherical normalization of [Fu–Hong–Yang, Lemma 3.2](https://arxiv.org/pdf/2610.04165v2#page=9).

Let $\mathcal R=D^2 k-TDk-k(S-r-1)$, evaluated as a polynomial in the $a_i,y_i$ by the first two lines of (1). It has only terms of degrees three and one. When all pairs are the same $(a,y)$, one gets $k=-ry/3$, $Dk=(1+r/3)ka$, and

$$
 \mathcal R=k(\alpha a^2+\beta y^2+\gamma),\qquad
 \alpha=2-2r^2/9,\quad \beta=-4r/3-2r^2/9,\quad \gamma=2+4r/3. \tag{4}
$$

If all $u_i$ are parallel, these are the actual data. Differentiating the bracket on an arc where $k\ne0$ and using its vanishing gives $2a(\beta-r\gamma y^2/3)=0$, forcing $a=0$ for real data and hence constant $k$. The same argument works for $r=1$. We may assume at least two nonparallel directions.

Let $F$ be the field over $\mathbb C$ generated by the entries of the frame as analytic germs, with the derivation from (2)–(3). It contains all data of (1). The projection to $p$ is nonconstant. If $\mathbb C(p)$ has transcendence degree one, the vector $q$ lies along the tangent of the algebraic image curve at its generic smooth point. With $q\cdot q=1$ there are at most two choices, and $N=p\times q$. Thus $F$ is finite over $\mathbb C(p)$ in this case.

Otherwise $p$ is generic on $p\cdot p=1$. Again $F$ is finite over $\mathbb C(p)$. Indeed the only remaining coordinate lies on the irreducible conic $q\cdot q=1,\ q\cdot p=0$, and $\mathcal R$ is a nonzero rational function on the generic conic. To verify nonvanishing, take a real unit $p_0\perp u_1$ perpendicular to no nonparallel $u_j$. Let $p$ approach $p_0$ on the great circle spanned by $p_0,u_1$, and choose $q$ fixed perpendicular to this circle, so $N$ tends to $\pm u_1$. For the $m$ directions parallel to $u_1$, $a_i=0$ and $y_i=y$ has a pole. The other pairs stay bounded. The leading cubic in $\mathcal R$ is given by (4) with $r=m$ and $a=0$, since other variables contribute only lower degrees. Its coefficient is nonzero. The frame variety is irreducible, for instance by its open product chart over the smooth quadric with a rational orthonormal tangent basis as displayed below.

## 3. Ruling out the dominant projection

Assume $p$ is generic on the quadric. Use a null parametrization, writing $i=\sqrt{-1}$ in complex formulas and $j$ for the direction index,

$$
 L(t)=\left(\frac{1-t^2}{2},\frac{i(1+t^2)}2,t\right),
 \quad M=L',\quad J=L'',\quad
 p=h^{-1}L(t)-\tfrac h2 J. \tag{5}
$$

Here $h=1/(p_1-i p_2)$ and $t=h p_3$ are independent. The nonzero pairings of this basis are $L\cdot J=-1,\ M\cdot M=1$. A tangent orthonormal pair is $E=i(h^{-1}L+hJ/2), M$. Write

$$
 q=A E+B M,\qquad N=\eta(-B E+A M),\qquad
 A^2+B^2=1,\quad \eta=\pm1.
$$

Set $a=iA,\ b=-i\eta B$. Thus $a^2+b^2=-1$. Work at $h=0$ over **generic $t$**. Since $F$ is finite over $\mathbb C(h,t)$, embed this one field into Puiseux series in $h$ over $K=\overline{\mathbb C(t)}$, with common finite ramification. This uses the characteristic-zero Newton–Puiseux theorem. Write $O(h^c)$ for order at least $c$. By (2) and (5),

$$
 Dh=ah,\qquad Dt=-hB,\qquad D=ah\,\partial_h-hB\,\partial_t . \tag{6}
$$

The last formula is valid on the embedded field since it agrees on the base and derivations extend uniquely through separable algebraic extensions.

Every $\ell_j=L(t)\cdot u_j$ is nonzero in $K$. Therefore $a_j$ and $y_j$ equal $a$ and $b$ respectively up to errors of order at least $1+\min(\operatorname{ord}a,\operatorname{ord}b)$. If either $a$ or $b$ has a pole, both do with the same order. Their common leading substitutions in $\mathcal R$ give (4) in degree three. Since $b^2\sim-a^2$, the coefficient $\alpha-\beta=\gamma\ne0$ contradicts $\mathcal R=0$.

Both are thus bounded and (6) preserves order and induces zero on the residue field. Write $a_0,b_0$ for the residues. Taking the residue of $D a_j$ gives $0=1+a_0^2-r b_0^2/3=-(1+r/3)b_0^2$. Thus $b_0=0,\ a_0^2=-1$. The nonzero field element $k$ has positive order $\lambda$. Comparing the leading term in the last line of (1) gives

$$
 -\lambda^2=-r\lambda-(r+1),\qquad \lambda=r+1. \tag{7}
$$

In fact $Dk/k$ and $D^2 k/k$ have residues $a_0\lambda$ and $-\lambda^2$.

### Freeze the parameter in the coefficient field

We need $DN=O(h^r)$ from (2) to mean that $N$ is constant through all orders below $r$. Formula (6) includes a tangential derivative. Use the [constant lift from X162](../../../swarm/X162/fields.md#a-single-formal-change-for-two-uses). For clarity, if

$$
 D/a=h\partial_h+C\partial_t,\qquad C=-hB/a=\sum_{j>0} C_j h^{j/e},
$$

each $f\in K$ has a unique lift $\sum_{j\ge0} f_jh^{j/e}$ killed by $D$, with $f_0=f$ and $f_j=-(e/j)\sum_{s=1}^j C_s\partial_t f_{j-s}$. Uniqueness makes this a field embedding. By successive subtraction of lifted leading coefficients, Laurent series can be re-expanded over this copy of $K$. In the new expansion $D=ah\partial_h$ by continuity. The letter $t$ below denotes the lifted constant with the original residue. In particular the original formula (5) now gives $p=h^{-1}L(t)+O(1)$ at leading order only.

It follows that $N=N_0+O(h^r)$ with constant unit $N_0$ perpendicular to $L(t)$. Indeed nonzero exponents below $r$, including negative ones, would persist under $D$. Write

$$
 N_0=\epsilon (M+cL),\quad \epsilon=\pm1,\qquad J_c=J+cM+\tfrac12 c^2 L.
$$

Then $J_c$ is null, perpendicular to $N_0$, with $L\cdot J_c=-1$. Write $p=x^{-1}L+dN_0+fJ_c$. We have $x\sim h$, $d=p\cdot N_0=O(x^{r-1})$ by $p\cdot N=0$, and $f=x(d^2-1)/2$ by unit length. With $v_j=\ell_j'/\ell_j$, (3) now reads

$$
 y_j=\epsilon x(v_j+c)
   \left[1+\frac{x^2}{2}
   \left(\frac{\ell_j''}{\ell_j}+c v_j+\frac{c^2}{2}\right)\right]+O(x^4).
$$

The error uses $r\ge3$. The terms involving $d$ and $N-N_0$ first matter at order at least $r+1$. Primes in $\ell_j$ differentiate the polynomial in its argument.

Since $\sum y_j=-3k=O(x^{r+1})$, the coefficients of $x$ and $x^3$ give identities in the lifted field,

$$
 c=-\frac1r\sum_j v_j,\qquad
 \sum_j(v_j+c)\left(\frac{\ell_j''}{\ell_j}+c v_j\right)=0. \tag{8}
$$

These are rational identities in the free variable $t$. Every $\ell_j$ has a simple finite zero. Its quadratic discriminant is $u_j\cdot u_j=1$, or it is linear. Two nonparallel real directions cannot share a zero, since a complex vector perpendicular to both is a multiple of a real nonzero vector and cannot be nonzero null. At a zero of $\ell_1$ shared by exactly $m$ parallel directions, $1\le m<r$, the corresponding $v_j$ have simple poles of residue one. In (8), $\ell_j''/\ell_j$ has at most a simple pole. The coefficient of the third-order pole in the second identity is therefore

$$
 -\frac{m}{r}\,m\left(1-\frac{m}{r}\right)\ne0 .
$$

This contradiction leaves only the curve case.

## 4. Excluding a curvature pole on the curve

Now $F$ has transcendence degree one. A nonconstant $k$ has a pole on the smooth projective model. At that point use a local parameter $z$ and write

$$
 D=v z^{-\delta} z\partial_z,\quad v(0)=v_0\ne0,\qquad
 k\sim v_0 K_* z^{-l},\qquad l>0 .
$$

Here $v$ is a unit and $\delta$ an integer. This description follows by applying $D$ to $z$ and extending by separability. For $h_j=-\operatorname{ord}_z \rho_j\in\mathbb Z$, (3) gives

$$
 a_j=v_0 z^{-\delta}(h_j+O(z)).
$$

If $\delta\le0$ then all $k y_j=D a_j-1-a_j^2$ are bounded, contradicting $\sum k y_j=-3k^2$. For $\delta>0$ the same equations yield $l\le\delta$ and $y_j=O(z^{-(2\delta-l)})$.

### Case $l=\delta$

Write $y_j=v_0 z^{-\delta}(Y_j+O(z))$. Then

$$
 -\delta h_j=h_j^2+K_*Y_j,\qquad
 (h_j+\delta)Y_j=K_*h_j,\qquad
 \sum Y_j=-3K_* . \tag{9}
$$

For $h_j=0$ we have $Y_j=0$. Otherwise $(h_j+\delta)^2=-K_*^2$, and $Y_j^2=-h_j^2$. In particular $\sum h_j(h_j+\delta)=3K_*^2$. The last equation of (1) at leading order gives

$$
 2\delta^2=-\delta\sum h_j+K_*^2+\sum Y_j^2=-2K_*^2.
$$

Hence every nonzero $h_j$ is $-2\delta$, and (9) gives $Y_j=2K_*$ there. Their sum cannot be $-3K_*$.

### Case $0<l<\delta$

First $y_j=O(z^{-\delta})$ for every $j$. Otherwise let its pole order be $b>\delta$. Logarithmic differentiation of $y_j$ in (1) gives $h_j=-b$. The leading coefficient of $D a_j-a_j^2-1$ at order $-2\delta$ is $-v_0^2 b(b-\delta)\ne0$. Thus necessarily $b=2\delta-l$ and every such $y_j$ has the identical nonzero leading coefficient $-v_0 b(b-\delta)/K_*$. They cannot cancel in the trace.

Again write $y_j=v_0 z^{-\delta}(Y_j+O(z))$. Reading the first-order equations gives

$$
 h_j\in\{0,-\delta\},\qquad (h_j+\delta)Y_j=0,\qquad
 \sum Y_j=0.
$$

If $m$ indices have $h_j=-\delta$, the normal equation gives

$$
 l\big(l+(1-m)\delta\big)=\sum Y_j^2 . \tag{10}
$$

For $m=0,1$, all $Y_j$ vanish and the left side is positive. For $m\ge2$ it is strictly negative. Here we must use the **real initial data** to exclude a negative sum of complex squares.

For the $m$ relevant indices set $w_j=Y_j/\delta$. The Gram identity obtained by taking the dot product of two of the real unit directions $u_j,u_s$ in the moving frame, squaring and eliminating $\rho_j,\rho_s$, is

$$
 (1+a_j a_s+y_j y_s)^2=
 (u_j\cdot u_s)^2 (1+a_j^2+y_j^2)(1+a_s^2+y_s^2).
$$

At order $-4\delta$ this implies

$$
 (1+w_j w_s)^2=c_{js}(1+w_j^2)(1+w_s^2),
 \qquad c_{js}=(u_j\cdot u_s)^2\in[0,1].
$$

When $c_{js}=0$, $w_s=-1/w_j$, preserving the sign of the imaginary part. Otherwise

$$
 (w_s-w_j)^2=(c_{js}^{-1}-1)(1+w_j w_s)^2.
$$

For some real $d$ this says $w_s-w_j=d(1+w_j w_s)$, including when both sides vanish. Thus $w_s=(w_j+d)/(1-dw_j)$, with denominator nonzero because the real matrix has determinant $1+d^2$. These transformations preserve the sign of the imaginary part. Since $\sum w_j=0$, every $w_j$ is real. Now (10) is impossible. This finishes the ODE argument and the proposed geometric proof.

## 5. Scope and checks

* The curvature with a pole in §4 is the principal curvature $k=-nH/2$. The first limit in §3 is instead a pole of the auxiliary frame coordinate $p$ over a free parameter. There $k$ has a zero. The second comparison in (8) is in the residue field. No continuation of the physical hypersurface to complex arclength has been assumed.
* The proof uses reality twice, at the distinct roots in (8) and for the Gram matrices in (10). The paired complex directions that could invalidate either step are not permitted by the real geometric problem.
* At constant nonzero $H$ the original equation implies $\operatorname{tr} A^2=n$. Constancy of each principal curvature and classification do not follow from the argument. The reduction near $\nabla H\ne0$ cannot be reused after $H$ is constant.
* The model and the real continuation estimates on which the literature builds are in [Fu–Hong–Yang, 2026 preprint](https://arxiv.org/abs/2610.04165). The finite-extension and constant-lift steps are drawn from the project's [X162 place argument](../../../swarm/X162/fields.md). The frame reduction, the second residue comparison and the pole exclusion above are proposed here. I have not found a prior general proof of this CMC statement in the sources checked. This is not a priority or independent verification claim.
