# A local obstruction for conformal motions of magnetic lines

**CLAIM.** On an open set in Euclidean three-space let $B$ be a nonvanishing solenoidal MHD field with scalar pressure. Suppose $K$ is conformal Killing and $[K,B]$ is parallel to $B$. Write
$$
          K=a+M_0 x+k x+2(b\cdot x)x-|x|^2 b,\qquad M_0^T=-M_0 .
$$
If $b\ne0$, then $B\cdot b=0$. No filling, analyticity of the field, or QS assumption enters this lemma. Smooth data suffice. It proves §2 of [lines.md](lines.md).

The displayed form is local. For detail, $\partial_i K_j+\partial_j K_i=2\sigma\delta_{ij}$ gives
$\partial_i\partial_j K_l=\sigma_i\delta_{jl}+\sigma_j\delta_{il}-\sigma_l\delta_{ij}$.
Differentiating and summing in $l$ gives $3\sigma_{ij}=2\sigma_{ij}-\Delta\sigma\,\delta_{ij}$, hence $\sigma=k+2b\cdot x$ on a connected open set. Subtract the stated quadratic and dilation terms to leave an affine Killing field.

## 1. Polynomial parameter ring

For use here and in [affine.md](affine.md), take any fixed finite real matrix $M$. Entries of $\exp(tM)$ and of its inverse are finite sums of polynomials in $t$ times exponentials, by the Jordan normal form. Choose rationally independent complex numbers $\nu_1,\ldots,\nu_m$ so every exponent used is an integer combination of them, by clearing denominators of coordinates in a rational basis. We work in the Laurent polynomial ring
$$
      \mathcal R=\mathbb C[T,Z_1^{\pm1},\ldots,Z_m^{\pm1}],
       \qquad T\longmapsto t,\qquad Z_j\longmapsto e^{\nu_j t}.
$$
Substitution on any real interval is injective by independence of the exponential polynomials. To isolate one exponent, apply sufficiently high powers of $\partial_t-\lambda$ for all other exponents, which annihilates those terms and is invertible on the polynomial coefficient space of the chosen term. Thus identities on a real interval in this ring are polynomial identities. In particular the matrix and its inverse are inverse over the ring, even after any complex specialization with all $Z_j\ne0$.

## 2. Flow and pulling back force balance

Write $\varphi_t$ for the local flow of $K$. With initial data $(1,x,x\cdot x)$ use the linear system
$$
    \dot P=-kP-2 b\cdot Z,\qquad
    \dot Z=a P+M_0 Z-b W,\qquad
    \dot W=2a\cdot Z+k W .
$$
Here the three-vector $Z$ is distinct from the exponential coordinates of §1. The quadratic form $P W-Z\cdot Z$ is preserved. Thus $\varphi_t(x)=Z/P$ near $t=0$ by differentiation, and $\varphi_t^*g=P^{-2}g$ by $\dot P/P=-\sigma(\varphi_t(x))$. Write
$$
        P=A(t)|x|^2+c(t)\cdot x+D(t).
$$
The coefficient row is null for the inverse quadratic form of the linear system, so $c\cdot c=4AD$. In particular
$$
                 \nabla P\cdot\nabla P=4 A P .                    \tag{1}
$$
This is bilinear over $\mathbb C$. The coefficient functions belong to the ring $\mathcal R$ of §1.

Preservation of line directions and divergence give
$$
           \varphi_t^* B=f P^3 B,\qquad Bf=0 .
$$
Indeed the pulled-back volume is $P^{-3}$ times Euclidean volume. Here $f$ is positive for small times. The covector pulls back to $fP\alpha$ with $\alpha=B^\flat$. Put $F=|B|^2$. For the pulled-back pressure $p_t$, the identity $i_B d\alpha=dp$ gives
$$
 f^{-2} dp_t=P^3 S-FP^4 U,\qquad
 S=P\,dp+(BP)\alpha-F\,dP,\qquad U=d\log f .                      \tag{2}
$$
The exterior differentials here and below are spatial. The Lie derivatives along $B$ of $U$ and $f^{-2}dp_t$ vanish. Differentiate (2) to get
$$
       P H U=N,\quad H=4F BP+P BF,\quad
       N=3(BP) S+P\mathcal L_B S .
$$
No division by $BF$ is made. Differentiating once more and eliminating $U$ gives
$$
            P H \mathcal L_B N-(H BP+P BH)N=0 .                   \tag{3}
$$
At each fixed spatial point this is an identity over $\mathcal R$, even though $f$ and $p_t$ were defined only locally and need not be exponential polynomials.

## 3. Simple factors and the null cone

For generic real $x$ in any open set, $P$ specialized at $x$ is squarefree in $\mathcal R$. Here are details. In $\mathcal R[x_1,x_2,x_3]$, the coefficient row of $P$ is primitive, since it is a row of an invertible matrix over $\mathcal R$. The quadratic coefficient $A$ does not vanish identically, since its Taylor term at order two is $|b|^2$. Over the fraction field, a polynomial of this quadratic form in $x$ cannot factor into linear polynomials: its homogeneous quadratic part has rank three. Gauss's lemma thus gives irreducibility over the full ring. Inverting nonzero spatial polynomials leaves it irreducible, since it is not associated to a spatial polynomial. For example $P|_{t=0}=1$ and $\partial_t P|_{t=0}=-k-2 b\cdot x$ is nonconstant in space, ruling out such association.

To specialize, in each active parameter variable write $P$ as a polynomial after removing an invertible Laurent monomial, working over the field of rational functions of the remaining parameters and $x$. For $T$ no such negative power occurs. Irreducibility and characteristic zero give nonzero discriminant in each variable of positive degree. Exclude the finitely many proper algebraic conditions on $x$ where a leading coefficient, a needed lowest Laurent coefficient, or such a discriminant vanishes identically in the remaining variables. A repeated nonunit factor after specialization would have positive degree after normalization in some variable, which these conditions exclude. We may also require that every nonzero parameter monomial coefficient of $P$ remains nonzero at $x$.

Fix such an $x$. Reduce (3) modulo an arbitrary irreducible factor of $P$, using the integral domain quotient. If $BP$ is nonzero there, then $H=4F BP\ne0$ and $N=3(BP)((BP)\alpha-F\,dP)$ modulo that factor. Equation (3) forces $(BP)\alpha=F\,dP$. But (1) makes $dP$ null there, whereas $\alpha\cdot\alpha=F>0$. This is impossible. Thus $P$ divides $BP$ by squarefreeness.

All monomials of $BP$ occur already in $P$ at this $x$. Hence the ratio, if nonzero, is a scalar. Indeed the largest and smallest exponents in each variable add under multiplication, forcing both exponents of the ratio to be zero. At $t=0$ the ratio is zero since $P=1$. Therefore $BP=0$ identically at generic $x$ and by continuity on the open set. Taking the first time derivative at zero gives $B\cdot b=0$.

One can also see circular lines locally. Since $B\sigma=0$ and $[K,B]$ is parallel to $B$, $B(K\sigma)=0$. These two equations give parallel planes and concentric distance cylinders about a fixed line parallel to $b$. Away from that line the magnetic direction is azimuthal. The filling conclusion in [lines.md](lines.md) uses only the first relation.
