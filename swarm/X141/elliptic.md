# Angular strip estimates for the solid torus

This is an auxiliary proof for [the moving-boundary construction](proof.md). It treats the interior Neumann problem and the Dirichlet-to-Neumann map $\Lambda_X$ at the **current** surface $X$. Constants may depend on the fixed reference torus. The estimates use the same strip for input and output.

## 1. Strips and solid charts

Use a closed complex strip $|\Im s|,|\Im t|\le w$ about the two-torus of angles of period $2\pi$. Functions are holomorphic inside with the indicated number of continuous derivatives on the closure. Write $|\cdot|_{k,w}$ for the sum of suprema through order $k$, and use the Hilbert norm

$$
 \|u\|_w^2=\sum_{m,n\in\mathbb Z}|u_{mn}|^2 e^{2w(|m|+|n|)}.
$$

The latter is equivalent, with absolute constants, to the maximum of the four $L^2$ norms at shifts $(\Im s,\Im t)=(\pm w,\pm w)$, by Parseval. We can also use the supremum over translations by complex constants in the open strip. This convention permits $L^2$ limits at the edges. Multiplication by a bounded holomorphic function costs at most a constant times its sup norm. For $0<\delta<\min(1,w)$,

$$
 |u|_{k,w-\delta}\le C_k\delta^{-k-1}\|u\|_w
$$

by Cauchy-Schwarz on the Fourier series.

Let $M=\overline{\mathbb D}\times\mathbb T$, with disk polar coordinates $(r,s)$ and last coordinate $t$. We use the analytic reference solid chart $Y_0$ from §1 of proof.md. All that is needed here is that its metric and the chart are smooth in disk Cartesian coordinates, including after small complex angular translations, and $Y_{0,r}=H_0\nu_0$ at $r=1$ with $H_0>0$. Write $X_0=Y_0|_{r=1}$ and $\nu_0$ for its exterior unit normal.

Take $K=20$ throughout. For $X$ close in $|\cdot|_{K,w}$ to $X_0$, use the following extension, with a smooth radial cutoff $\zeta$ equal to one near 1 and zero on $r<1/2$.

$$
 Y_X=Y_0+\zeta(r)\big[X-X_0+(r-1)H_0(\nu_X-\nu_0)\big].
$$

Here $\nu_X$ is obtained by the normalized cross product with the outward sign, using the bilinear Euclidean dot product and the continuing square root for complex data. Thus $Y_{X,r}=H_0\nu_X$ on the boundary. For real small deformations this is an embedding by $C^1$ openness on the compact solid. Quantities shifted by an angular translation $\gamma=(\gamma_1,\gamma_2)$ are obtained by substituting $s+\gamma_1,t+\gamma_2$ in this formula, with the base quantities shifted too. In the core this amounts to a disk rotation and a $t$ translation in the explicit reference formula, continued analytically. All statements in this section hold uniformly for $w$ sufficiently small depending on $X_0$ and $|\Im\gamma_j|\le w$. The real parts of shifts are taken modulo $2\pi$.

Use the pullback metric $g=(DY_X)^T DY_X$ and divergence coefficients $A=\sqrt{\det g}\,g^{-1}$ in disk Cartesian and $t$ coordinates. For shifts use the metric of the shifted chart. At real reference shifts $A$ is real positive definite uniformly. By continuity, upon reducing the strip and the allowed perturbation, its Hermitian part is uniformly positive, and the coefficients are bounded in $C^{K-2}$ on $M$. They depend holomorphically on the shift in the interior of the strip and analytically on the deformation in the indicated norms. In a collar we can use $(r,s,t)$ instead, transforming the coefficient density with its Jacobian. There the same bounds hold.

## 2. Neumann potential and geometry

With period $2\pi$ choose $\chi\circ Y_X=t+u$, $u$ single valued of zero mean for fixed disk area times $dt$. The weak equation is

$$
 \int_M A\nabla u\cdot\overline{\nabla v}
 =-\int_M A\nabla t\cdot\overline{\nabla v}.
$$

The conormal condition is included. This gives a unique solution by coercivity and Poincaré on mean-zero functions. In particular it works for all the complex shifts above. At real shifts, uniqueness identifies the new $u$ with the translated $u$, since rotations preserve the fixed measure. The additive shift of the bare $t$ is discarded. The reference solution has $u=0$.

Here are details of the regularity and parameter bounds used below. For divergence right hand side specified weakly by $\int f\cdot\overline{\nabla v}$, the solution has an $H^{j+1}$ bound by $C\|f\|_{H^j}$ for $j\le 10$. These are the usual smooth Neumann estimates, also valid with the stated complex coercivity. To see the uniformity directly, in boundary charts flattened to a half-ball take tangential difference quotients of the weak identity and test with the cutoff squared times the differenced solution. Cauchy's inequality absorbs the terms containing its gradient against the positive real part. The remaining terms involve $f$, derivatives of $A$, and lower derivatives of the solution. Iterating gives the $L^2$ bounds on derivatives of order $j+1$ with at most one normal differentiation. For example at tangential multi-index $\alpha$ the differentiated vector on the right is
$\partial^\alpha f-\sum_{0<\eta\le\alpha}{\alpha\choose\eta}(\partial^\eta A)\nabla\partial^{\alpha-\eta}u$,
besides cutoff terms bounded using the preceding estimates on a larger half-ball. The strong equation expresses the two-normal derivative by division by the normal diagonal entry of $A$, bounded away from zero. Differentiate that identity and induct on the number of normal derivatives. Interior differences use all directions directly. A finite cover and the energy bound start and finish this estimate.

Local analytic dependence follows as well. With base coefficient $A$ and perturbation $E$, put $-E\nabla u$ on the right and use the estimate at $j=10$ to sum a Neumann series when $\|E\|_{C^{10}}$ is small. All radii here can be uniform. Consequently, for the boundary traces

$$
 u,\quad B=\nabla\chi,\quad F=B\cdot B,\quad
 G=B\cdot\nabla F,\quad \partial_\nu G
$$

in physical coordinates composed with the surface (with $u$ already pulled back), we have $C^4$ bounds, analytic dependence and bounded first and second variations with respect to the $C^K$ chart. Indeed $H^{11}$ in three dimensions controls the required derivatives by Sobolev embedding, and physical derivatives come by multiplying by the inverse chart differential. Each translated trace is the actual angular translation for real shifts. Its holomorphic dependence on shifts gives the corresponding analytic continuation by uniqueness, equivalently by taking Fourier coefficients with respect to real translations. Thus the same estimates hold in $|\cdot|_{4,w}$ with input norm $|\cdot|_{K,w}$. In particular the Taylor remainder of the pulled-back $G$ under a deformation $V$ is bounded by $C |V|_{K,w}^2$ on that strip. On a fixed smaller core where $Y_X=Y_0$, the physical $B$ depends Lipschitz continuously in $C^1$ on the real $C^K$ chart. The argument at any fixed higher order works as soon as the chart has enough derivatives.

## 3. Leading term of the interior Dirichlet-to-Neumann map

Let $g_S$ denote the two-dimensional metric at the boundary. Define for $\xi=(m,n)$

$$
 P_X f=\sum_\xi p_\xi(s,t) f_\xi e^{i(ms+nt)},\qquad
 p_\xi=\sqrt{g_S^{ij}\xi_i\xi_j},\qquad p_0=0,
$$

where $g_S^{ij}$ denotes the inverse metric. Use the root with positive real part for $\xi\ne0$. We claim that $E_X=\Lambda_X-P_X$ satisfies

$$
 \|E_X f\|_w\le C\|f\|_w,\qquad
 \|(E_X-E_{X_0}) f\|_w\le C |X-X_0|_{K,w}\,\|f\|_w. \tag{E1}
$$

The proof below uses a single approximate extension, so no analytic pseudodifferential calculus is required.

First work in unweighted $L^2$ for any of the shifted charts, allowing complex perturbations. In the collar put $y=1-r$, $x=(s,t)$, and $H=H_0$ with the corresponding shift. At $y=0$ the metric is $H^2dy^2+g_S$, and the exterior derivative giving $\Lambda$ is $-H^{-1}\partial_y$. For a trigonometric polynomial $f$, use

$$
 W_f=\zeta(r)\sum_\xi e^{ix\cdot\xi} e^{-y H(x)p_\xi(x)} f_\xi .
$$

This has boundary value $f$ and exterior derivative $P_X f$. Set $L=\operatorname{div} A\nabla$ in the collar coordinates with the coefficient density in those coordinates. In each summand of $L W_f$, after removing $f_\xi e^{ix\cdot\xi}$ the amplitude and its $x$ derivatives through order four are bounded by

$$
 C\langle\xi\rangle e^{-c y\langle\xi\rangle},\qquad
 \langle\xi\rangle=(1+|\xi|^2)^{1/2}. \tag{E2}
$$

Indeed the two-derivative terms with the metric frozen at $y=0$ and derivatives falling on the phase or on the normal exponential cancel by $H^{-2}(Hp_\xi)^2=g_S^{ij}\xi_i\xi_j$. Coefficient errors in these terms are $O(y|\xi|^2)$. Tangential differentiation of the decaying factor costs a polynomial in $y|\xi|$, and one normal derivative costs $O(|\xi|)$. The real part of $H p_\xi$ is at least $c_0|\xi|$ by closeness to real charts. Reducing $c$ absorbs the polynomials. Differentiating this cancellation in $x$ preserves the estimate. The same bound for the amplitude of $W_f$ itself has no $\langle\xi\rangle$ prefactor.

Write $H^j_x$ for Sobolev space in the two angular variables. The preceding bounds imply

$$
 \|LW_f\|_{L^2_y H^{-1/2}_x}
 +\|W_f\|_{L^2_y H^{1/2}_x}\le C\|f\|_{L^2}. \tag{E3}
$$

In fact the angular Fourier shift by $\ell$ from the amplitude has the extra factor $C\langle\ell\rangle^{-4}$ by integration by parts. For either weight $\pm1/2$ move the Sobolev weight from $\xi+\ell$ to $\xi$ at cost $C\langle\ell\rangle^{1/2}$. For fixed $\ell$ the remaining bound for both terms is the square sum over $\xi$ with factor $\langle\xi\rangle^{1/2} e^{-c y\langle\xi\rangle}$ before taking the $L^2_y$ norm. This costs a constant. Sum the absolutely summable bounds in $\ell$.

For the adjoint equation let $v_g$ be the harmonic extension of an arbitrary polynomial $g$. It satisfies $\|v_g\|_{L^2_y H^{1/2}_x}\le C\|g\|_{L^2}$ on the collar. Use the same lifting with conjugated coefficients. The correction has zero Dirichlet data, and the first bound in (E3) controls its forcing in $H^{-1}(M)$. Coercivity bounds the correction in $H^1(M)$, which suffices. Integration by parts, subtracting the lifting from the harmonic extension of $f$ and testing with $v_g$, now gives

$$
 \int_{\mathbb T^2} J (\Lambda_X-P_X) f\,\overline g\,dx
 =-\int (L W_f)\,\overline{v_g}\,dy\,dx,\qquad J=\sqrt{\det g_S}.
$$

The conormal density is $J$ times the exterior derivative. The sign follows from the convention $L=\operatorname{div} A\nabla$. By (E3) the absolute value is at most $C\|f\|_{L^2}\|g\|_{L^2}$. Since $|J|$ is bounded below this proves the unweighted bound.

The bound holds on a fixed complex neighborhood of each shifted reference chart. The forms for $\Lambda$ depend holomorphically on the coefficients by the weak Dirichlet problem with a fixed lifting, coercivity on zero-trace functions and the inverse series. The conormal pairing uses the same weak form and any test extension of the second datum. Multiplication by $J^{-1}$ preserves holomorphic dependence. For $P$ this is immediate on polynomials. Cauchy's estimate on the complex line of deformations, followed by density, proves the Lipschitz bound in $L^2$ around each shifted reference. For real translations $\Lambda$ and $P$ both intertwine translation of the input and the chart with translation of the output. Continue this identity in the shifts for polynomial input as in §2, then use the strip norm equivalence and density. This proves (E1).

## 4. Orthogonal boundary charts

In the construction, $X_s\cdot X_t=0$, $L_s=|X_s|$ and $L_t=|X_t|$ (subscripts in this paragraph label lengths). For such charts, subtracting $L_s^{-1}|D_s|$ with $|D_s|$ the multiplier $|m|$ gives

$$
 \|(\Lambda_X-L_s^{-1}|D_s|)f\|_w
 \le C\left(\|f\|_w+\left\|\frac{n^2}{|m|+|n|} f_{mn}\right\|_{\ell^2_w}\right). \tag{E4}
$$

Take the multiplier as zero at the origin. Indeed the symbol remaining from $P_X$ equals

$$
 \frac{n^2/L_t^2}{p_\xi+|m|/L_s}.
$$

Its derivatives through order four on the shifted real tori satisfy the same bound by $C n^2/(|m|+|n|)$, by homogeneity and compactness on the unit frequency circle. The Fourier shift estimate used in (E3), now with weight zero and no $y$ integral, applies. The difference of the two remainders in (E4) for $X$ and $X_0$ has the same estimate times $|X-X_0|_{K,w}$ by (E1) and smooth dependence of the displayed expression on the two lengths. In particular for inputs supported on $|n|\le N$ the full map difference $\Lambda_X-\Lambda_{X_0}$ is bounded in strip norm by $C_N|X-X_0|_{K,w}$ times the strip norms of $f$ and $|D_s|f$ together.
