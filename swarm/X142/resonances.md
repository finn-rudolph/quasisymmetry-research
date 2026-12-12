# A circular resonance separates integer frequencies

**Lemma (CLAIM, written proof, internally checked).** For integer toroidal frequency $n\ge2$, write $d_{n,j}(Q)$ for $d_j(Q)$ in [every-n.md](every-n.md), with angular frequency $j$. For $Q>0$, **at most one** ordered pair $(n,j)$ with $n,j\ge2$ has $d_{n,j}(Q)=0$. The argument uses the classical Schneider theorem on a period and its corresponding quasiperiod.

## Dependence on the two indices

Set $x=\cosh Q$, $S=\sinh Q$, $\ell=n^2-1/4$, $\beta=n^2-1/2$. The regular radial solution $y$ in the variable $x$ satisfies
\[
 (x^2-1)y''+2x y'-\left(\ell+\frac{j^2}{x^2-1}\right)y=0 .                \tag{1}
\]
The condition $d_{n,j}=0$ is
\[
 \mathcal D_{n,j} y=x(x^2-1)y'+\big[j-\beta(x^2-1)\big]y=0 .               \tag{2}
\]
Indeed this is $2S y d_{n,j}$. For fixed $n,Q$ the $d_{n,j}$ increase strictly in $j$, as proved in every-n.md. For fixed $j,Q$ they decrease strictly with $n$. In fact for $\ell_2>\ell_1$ the difference of logarithmic derivatives in the original radius $q$ is
\[
 \frac{\ell_2-\ell_1}{S}
 \int_0^Q \sinh q\ \frac{y_1(q)y_2(q)}{y_1(Q)y_2(Q)}\,dq
 \le(\ell_2-\ell_1)(x-1)/S .
\]
This is the Wronskian formula in audit.md and uses positivity and increase of both regular solutions. In twice the difference of the $d$'s the upper bound becomes $(\ell_2-\ell_1)(x(x-1)/S-S)<0$. So a double resonance would require distinct $j$.

All (1) are obtained by invertible rational differential operations, up to an overall algebraic factor, on the two-dimensional solution space for degree $-1/2$, order zero. More precisely start with
\[
 (x^2-1)u''+2x u'+u/4=0 .                                                 \tag{3}
\]
Raise the degree $\mu=-1/2,\ldots,n-3/2$ one at a time on the order-zero equation by
\[
 y\longmapsto (x^2-1)y'+(\mu+1)x y.
\]
For the input equation with eigenvalue $\mu(\mu+1)$ the derivative of the output equals $(\mu+1)^2 y+(\mu+1)x y'$. Substitution then gives the output equation at eigenvalue $(\mu+1)(\mu+2)$, with determinant $(\mu+1)^2$ for the value and derivative map. Then take $(x^2-1)^{j/2}$ times the ordinary $j$-th derivative. Differentiating the order-zero equation $j$ times gives for $v=y^{(j)}$
\[
 (x^2-1)v''+2(j+1)xv'+(j(j+1)-\ell)v=0 .
\]
Multiplication by the indicated factor gives (1). This operation is injective on the solution space because no nonzero polynomial solves the order-zero equation at the nonintegral degree $n-1/2$, by its top coefficient. Thus both operations together identify solution spaces and their value and derivative data at every $x>1$. Write $T_{n,j}$ for the composite. The regular nonzero solution of (3) at $x=1$ maps to a nonzero regular solution of (1), by analyticity before the final factor and invertibility.

Reducing derivatives with (3),
\[
 (x^2-1)^{-j/2}\mathcal D_{n,j}T_{n,j}u=A_{n,j}(x)u+B_{n,j}(x)u'           \tag{4}
\]
with rational functions over $\mathbb Q$ regular at every $x>1$. Their row is never zero there, since (2) is nonzero on the two-dimensional data space.

## Distinct angular orders give distinct rows over the function field

Apply (4) to the regular solution and to an independent solution of (3), and take the ratio. For $X=x-1\downarrow0$ the regular image in (1) is of order $X^{j/2}$ with nonzero leading coefficient, and the independent image is a nonzero multiple of
\[
 X^{-j/2}\big(1+cX+o(X)\big),\qquad
 c=j/4-\ell/(2(j-1)) .
\]
Indeed the exponents are $\pm j/2$, the possible logarithm starts at relative order $j\ge2$, and substitution gives $2(1-j)c+j(j-1)/2-\ell=0$. These expansions with differentiated remainders also follow by integrating $1/((x^2-1)y_{\rm reg}^2)$ for the second solution. In (2) the regular leading coefficient is multiplied by $2j$. The independent branch cancels at leading order, with next coefficient (relative to its original leading one)
\[
 -3j/2+2c-2\beta=-j-\ell/(j-1)-2\beta\ne0.
\]
The ratio of the two row evaluations therefore has order $X^{j-1}$. Distinct $j$ give distinct orders. Consequently the two rows for distinct $j$ have determinant a **nonzero rational function** over $\mathbb Q$.

## Why a resonance cannot be at algebraic $x$

For (3) the regular solution normalized by $u(1)=1$ is
\[
 u(x)=\frac{2}{\pi}K(m),\quad m=(1-x)/2,\quad
 K(m)=\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-m\sin^2\theta}},\qquad
 E(m)=\int_0^{\pi/2}\sqrt{1-m\sin^2\theta}\,d\theta .
\]
For example, near $m=0$ binomial expansion and the even sine integrals give normalized coefficients $((1/2)_k/k!)^2$ of $m^k$, satisfying (3), and the equality continues for $m<0$. Differentiation gives $K_m=E/(2m(1-m))-K/(2m)$ by integrating the derivative of $\sin\theta\cos\theta/\sqrt{1-m\sin^2\theta}$.

We use the consequence of Schneider's theorem stated in [Waldschmidt, *Elliptic Functions and Transcendence*, opening of §4, p. 162](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf#page=20). For an elliptic function in Weierstrass form with algebraic invariants, a nonzero period $\omega$ and the corresponding quasiperiod $\eta$ of the Weierstrass zeta function are linearly independent over the algebraic numbers.

Here is the reduction checking its hypotheses. For algebraic $x>1$, $m<0$ is algebraic. On $Y^2=X(1-X)(1-mX)$ the cycle from 0 to 1 and back on the opposite sheet gives periods $4K$ and $4E$ for $dX/Y$ and $(1-mX)dX/Y$. Use $U=mX/4-(1+m)/12$, $V=mY/4$ to obtain $V^2=4U^3-g_2 U-g_3$ with algebraic invariants and distinct roots. Then $dU/V=dX/Y$ and $1-mX=(2-m)/3-4U$. Uniformize $U=\wp(z)$, $V=\wp'(z)$. The cycle has nonzero period $\omega=4K$ and $4E=(2-m)\omega/3+4\eta$, since $\zeta'=-\wp$. Thus $E/K$ is transcendental. It follows from the derivative formula that $u'/u$ is transcendental at this algebraic $x$. Since $u(x)>0$, (4) cannot vanish there.

Finally a double resonance would annihilate the same nonzero vector $(u,u')$ with two rows having nonzero rational-function determinant, forcing its argument $x$ to be algebraic. This contradicts the preceding paragraph and proves the lemma.
