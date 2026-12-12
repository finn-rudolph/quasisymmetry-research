# Dirichlet estimates used by the boundary inverse

This is part of the [cable construction](construction.md). We give the small-aspect-ratio estimates explicitly because errors of order one in the Dirichlet-to-Neumann map could invalidate the low-mode solve.

## 1. Variables and hypotheses

Work in a chart $\tau=t+p(y,t)$, $p$ periodic, $a=1+p_t$,
\[
 T=a^{-1}\partial_t,\qquad D_i=\partial_i-c_i T,\qquad
 c_i=p_i+\epsilon^2 P b_i,\qquad
 P u=\langle a u\rangle_t,\qquad Q=1-P .
\]
Here $\langle\cdot\rangle_t$ averages over $4\pi$, $T^{-1}$ means the inverse on $Q$ with a $Q$ projection on its input. Thus $T^{-1}u$ is the $P$-centered ordinary time primitive of $a Q u$. In this notation $D,T$ commute with each other in the sense $[D_i,T]=0$ and commute with $P$. We need no commutation between the two $D_i$.

Use angular strips of width $w$ in disk rotations and in $t$, with $W\le w\le 2W$ for some small fixed $W>0$. The $C^k$ strip norm $|\cdot|_{k,w}$ means the supremum of that many ordinary derivatives on the real closed disk times circle after every complex angular shift of size at most $w$ in each imaginary part. Disk tensor components transform by the rotation, so the disk gradient intertwines shifts. Real parts are unrestricted. Analyticity means holomorphic continuation in the shifts, with estimates on the open strip uniform up to the edges. For scalar boundary data write
\[
 \|u\|_w^2=\sum_{j\in\mathbb Z,\ n\in\frac12\mathbb Z}
 e^{2w(|j|+|n|)} |u_{jn}|^2,\qquad
 u=\sum u_{jn} e^{i(js+nt)} .
\]
This is equivalent to the maximum of the four edge $L^2$ norms by Parseval. Finite derivatives on a strip smaller by $\delta$ cost only powers of $\delta^{-1}$ by the Fourier series. The same observation applies to translations of $C^k$-valued functions.

Assume that $p,g-I,M-1,\lambda,Pb$ are $O(\epsilon)$ through 24 derivatives in strip norms, and that the imaginary parts of shifted $c_i/\epsilon$ are sufficiently small. More precisely the zero-order bound on the latter coefficients is some fixed $C_0$, and the allowed imaginary perturbation depends only on $C_0$. This guarantees uniform complex coercivity below. For real coefficients with a bound through one derivative on the strip, taking $W$ small gives this imaginary-part condition. Constants below may depend on the bounds but are uniform as $\epsilon\downarrow0$.

Define
\[
 H=(P+QgQ+\lambda J T^{-1})^{-1},\quad G=g^{-1}.
\]
Operators act on plane vectors, $P$ on each component. The matrix $G$ acts pointwise. The extension of $H$ to the mean by identity is for convenience. Solve
\[
 {\cal L}u=M^{-1}D_i(M (H D u)_i)+\epsilon^2 T^2 u=0,\quad
 u|_{\partial D}=z,\qquad \Lambda z=\nu\cdot H D u|_{\partial D}.      \tag{8}
\]
Here $\nu=y$ on the unit circle. These operators preserve $P,Q$. We claim
\[
 \left\|\Lambda z-\sqrt{\det G}\,|D_s|z\right\|_w
 \le C\epsilon\big(\|U z\|_w+\|J_s U^{-1}z\|_w\big),               \tag{9}
\]
where the root is evaluated on the boundary, $U=1+|n|$, $J_s=1+|j|$ are Fourier weights and $|D_s|$ denotes $|j|$. In particular there is **no** $O(\epsilon)|j|$ error without further decay in time frequency.

## 2. Energy at angular weights

We first work in unweighted $L^2$ for any one of the shifted coefficient sets, including complex ones. Use bilinear pairings with the second test conjugated as appropriate. The weak form of minus (8) with zero trace tests is
\[
 {\cal A}(u,v)=\int aM\left[(H D u)\cdot D v+\epsilon^2 T u\,T v\right]\,dy\,dt. \tag{10}
\]
Indeed $D_i,T$ integrate by parts in density $a$, with the usual disk boundary term for $D_i$, by $a_i=\partial_t c_i$. The boundary pairing is $\int aM(\Lambda z)v$. The local leading form at $H=I$, $a=M=1$ and real $c/\epsilon$ controls
$|\nabla_y u|^2+|\epsilon\partial_t u|^2$ by the triangular change $(\nabla_y u,\epsilon u_t)\mapsto(\nabla_y u-(c/\epsilon)\epsilon u_t,\epsilon u_t)$. Small complex perturbations and $H-I=O(\epsilon)$ in $L^2$ preserve coercivity.

Here and below one can check the angular operator bounds as follows. Set $K=1+|j|+\epsilon |n|$. Use the representations of rotations on scalars and on vectors, the latter rotating the components back, so that $\nabla_y$ commutes with angular multipliers between the corresponding spaces. This amounts to shifting $j$ by one on the two circular components. Smooth coefficients through 24 derivatives have absolutely summable operator Fourier shifts with any weight through power 10, uniformly in radius. This follows by integration by parts on the two angular variables. In each shift $(j,n)\mapsto(j+l,n+m)$ the ratio of any of $K,J_s,U$ or its inverse is bounded by $1+|l|+|m|$, up to fixed component shifts. Ordinary time averaging and the centered ordinary primitive are diagonal. The spaces with these summable shift bounds are closed under products by convolution. The inverse defining $H$ exists by a Neumann series in such a space since the operator being inverted differs from identity by $O(\epsilon)$. Also
\[
 H-G=O(\epsilon)\ \text{with a gain of one time weight}.           \tag{11}
\]
Indeed $P+QgQ-g$ consists of terms with a factor $g-I$ and at least one $P$. Both $P$ and $T^{-1}$ gain one $U$ by their explicit formulas, in the sense that multiplying their matrices on the right by $U$ still gives bounded shift sums (with, say, six powers to spare). Use the inverse difference formula. This proves (11) also with $K^{\pm1/2}$ weights. All estimates hold with $L^2$ in disk radius, measure $r\,dr$.

Let $E_\sigma$ denote the sum of the $L^2$ norms of
\[
 K^\sigma(u,\nabla_y u,\epsilon\partial_t u).
\]
On zero boundary data the first term is controlled by the second by disk Poincaré. On the full space $E_\sigma$ controls $\|K^{1+\sigma}u\|_2$ by the rotation vector field. The Dirichlet inverse of (10) on zero trace data is bounded for forcing of the form paired with $(v,\nabla_y v,\epsilon v_t)$ with $K^\sigma$-weighted $L^2$ components, into $E_\sigma$, for $\sigma=0,\pm1/2$. For zero weight this is coercivity. For $1/2$ commute $K^{1/2}$ through the form. The commutators with its matrix of coefficients in scaled derivatives are $L^2$ bounded by the shift bound since $|\sqrt{K'}-\sqrt K|\le (|l|+|m|)^{1/2}$. Using the multiplier truncated at a constant gives the same estimate uniformly and then the assertion by a limit. Apply the positive-weight result to the transpose form and use duality for $-1/2$, testing all three components of the solution. The same proofs work with $J_s$ alone and with $\epsilon\partial_t$ omitted for a spatial form.

For boundary data $z$ a lifting is obtained in $1/2<r\le1$ using a fixed cutoff equal to one near 1 and the multiplier $\exp(-(1-r)K)$. Integrating the squared exponential in $r$ shows that its $E_\sigma$ norm is at most $C\|K^{\sigma+1/2}z\|_2$. Solve for the zero-boundary correction. These estimates apply to the transpose harmonic extension as well. In particular, testing (10) against a lifting at weight $-1/2$ gives
\[
 \|\Lambda z\|_2\le C\|K z\|_2 .                                \tag{12}
\]

## 3. Compare with the spatial problem

Use the spatial Dirichlet problem with form
\[
 {\cal A}_s(u,v)=\int aM (G\nabla_y u)\cdot\nabla_y v .
\]
Write its conormal divided by $aM$ as $\Lambda_s$. For data supported in $\epsilon U>2J_s$, (12) and the analogous spatial estimate already give (9), since $K\le C\epsilon U$ on these inputs. For the other inputs write $u_s$ for the spatial solution. We will use
\[
\begin{split}
 \|K^{1/2}\partial_t u_s\|_2+
 \|K^{-1/2}\nabla_y\partial_t u_s\|_2+\|K^{-1/2}\nabla_y u_s\|_2
   &\le C\|U z\|_2,\\
 \|K^{1/2} U^{-1}\nabla_y u_s\|_2
   &\le C\|J_s U^{-1} z\|_2 .                                  \tag{13}
\end{split}
\]
Here is justification for the use of the cutoff only on inputs. For each $t$ the spatial extension operator is bounded from $J_s^{\sigma+1/2}$ boundary norm into the spatial $E_\sigma$ with $J_s$ weights for $\sigma=\pm1/2$. Its first six $t$ derivatives as an operator have the same bounds, by differentiating the form, estimating the resulting coefficient products by the shift bounds, and applying the zero-trace estimates. Hence its time Fourier shifts are summable even with two powers of the shift. This proves the first line with $J_s$ by the negative half estimate, including control of $J_s^{1/2}u_s$. For the additional $\sqrt{\epsilon U}$ in $K^{1/2}$ use that same estimate for the scalar term, moving the extra time weight onto the input where $\epsilon U\le 2J_s$. In the second line the $J_s^{1/2}$ contribution uses the positive half estimate. For the extra $\sqrt{\epsilon U}$ use the zero-weight spatial estimate on the gradient and again $\epsilon U\le2J_s$ on inputs.

Test the difference of the two conormals with arbitrary boundary $g_0$, using the transpose full solution $v$ with trace $g_0$. The pairing with density $aM$ equals
$({\cal A}-{\cal A}_s)(u_s,v)$ since the full and spatial extensions differ by a zero-trace function. Here $E_{-1/2}(v)\le C\|g_0\|_2$. All terms with $\epsilon\partial_t u_s$ are controlled by the first line of (13) and give $C\epsilon\|U z\|_2\|g_0\|_2$. The contribution from $(H-G)\nabla_y u_s$ is controlled by (11) and the second line. The remaining tilt term contains $G\nabla_y u_s$ paired with $c T v$. Integrate by parts in time, using $c,\partial_t c=O(\epsilon)$ and $\|K^{1/2}v\|_2\le C E_{-1/2}(v)$. The first line of (13) again suffices. Division by $aM$ is bounded. This proves the required bound for $\Lambda-\Lambda_s$.

## 4. Spatial principal term

For completeness,
\[
 \|\Lambda_s z-\sqrt{\det G}\,|D_s|z\|_2\le C\epsilon\|z\|_2.      \tag{14}
\]
It suffices to show a uniform order-zero bound for spatial coefficients in a fixed complex neighborhood of the identity in $C^{12}$. The difference is zero at identity by the disk harmonics. Holomorphic dependence along complex coefficient lines and the scalar Cauchy estimate for each pairing then give the extra factor $\epsilon$.

Here are details of that bound, using the lifting argument of [X141](../X141/elliptic.md) with the conormal cross term retained. Work in $(r,s)$ near $r=1$ with coefficient density $A$ for the spatial divergence equation, so $A=aM G$ there in the orthonormal $(\nu,\partial_s y)$ basis at the circle. For mode $j$ lift by a cutoff times
\[
 e^{ijs-(1-r)\gamma_j(s,t)},\qquad
 \gamma_j=(\sqrt{\det A}|j|-i j A_{rs})/A_{rr}
\]
with coefficients at 1. This solves the frozen principal equation and gives boundary conormal $\sqrt{\det A}|j|$. The divergence applied to the lifting, after removing $e^{ijs}$, is bounded with four $s$ derivatives by
$C(1+|j|)e^{-c(1-r)(1+|j|)}$. Indeed the frozen order-two terms cancel, coefficient deviations cost $(1-r)j^2$, and differentiating the decaying factor in $s$ costs powers of $(1-r)|j|$ absorbed by the exponential. Thus the residual maps boundary $L^2$ to $L^2_r H^{-1/2}_s$ on the collar. Fourier shifts decay as $(1+|l|)^{-4}$, moving the spatial weight costs at most $(1+|l|)^{1/2}$, and integrating the squared exponential costs $(1+|j|)^{-1}$. Pair with the spatial transpose solution which is in $L^2_r H^{1/2}_s$ there by §2. Integration by parts gives the asserted order-zero bound. Holomorphic dependence for smooth inputs follows from coercivity and the inverse series for zero Dirichlet data, and the bounded pairing argument passes by density. This proves (14).

Combining these estimates proves (9) on each shift. For real angular shifts solutions transform by uniqueness. For complex shifts the inverse is holomorphic by the same coercivity and local inverse series. Taking Fourier coefficients in the real translations continues the identity to the complex shifts for analytic data. This proves the strip assertion, initially on polynomials and then by limits, with derivatives on smaller strips when needed.
