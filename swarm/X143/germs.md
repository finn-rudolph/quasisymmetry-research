# Rigidity of an accumulating sequence

**CLAIM for review.** Consider an analytic embedded equilibrium in the [coordinates of the calculation](calculation.md), with $X_0,X_1$ as there, unit Jacobian and negative definite quadratic pressure. Allow arbitrary higher coefficients solving the equations. If regular QS pressure levels accumulate at the axis, the field is axisymmetric as a germ. Thus for each fixed nonaxisymmetric analytic field of this type there is a punctured pressure neighborhood containing no QS leaf. The proof needs no Fourier bandwidth or smallness of the higher coefficients.

In a connected analytic continuation with a regular pressure foliation the same conclusion of symmetry follows from an interval of QS levels, or from accumulation at any interior regular level. The last step below explains this continuation. No conclusion about a lone positive level follows from accumulation alone.

## 1. What can survive a change of labels?

Use the frame, $a$ variables and sector convention of [calculation.md](calculation.md). A magnetic-time shift $t\mapsto t+\tau(y)$ and an area-preserving change of $y$ preserve the equations, the field and the pressure surfaces. At any degree $N\ge2$ we can add an arbitrary homogeneous divergence-free polynomial $u(y)$ of degree $N$ to the labels at that order, via its local time-one flow. This adds the transverse vector $R(2t)u$ to $X_N$, where $R$ denotes planar rotation. The change of tangential component is minus the second component of $R(2t)u$. An arbitrary degree-$N$ shift of time also adds its value to the tangential component. Lower coefficients are unaffected.

Suppose inductively that $X_{<N}$ has sector zero only. Its pressure through degree $N-1$ is radial by the force equations. Let $(w_1,w_\phi,w_2)$ and $P$ be the nonzero sectors at degree $N$ of $X$ and $p$ respectively. With $w=(w_1,w_2)$, the determinant, force and $t$-independence of $W$ give
\[
 \operatorname{div}_a w=0,\qquad
 \partial_t w_\phi+2w_1=-P,\qquad
 \partial_t\operatorname{curl}_a w=-\partial_{a_1}P .
\]
Here $\partial_t$ holds $y$ fixed. To see the last identity, the linear terms of $W$ are
$-\partial_t\operatorname{curl}_a w-4\operatorname{div}_a w+
\partial_{a_1}(\partial_t w_\phi+2w_1)$ by expansion against $X_1$ (also [de Lacy–Sato (3.2)](https://arxiv.org/pdf/2611.16688)). The derivative of $P(y)$ in $a_1$ has zero time mean, so this whole expression, being independent of time, must vanish.

First $P=0$ is necessary. For $N=2$, on $p=-2s^2$ a nonradial negative definite $p_2$ gives $r=s\sqrt{-2/p_2(\cos\alpha,\sin\alpha)}+O(s^2)$ and hence a nonconstant leading amplitude of $f_2=-r e^{i\alpha}+O(r^2)$. For $N>2$, $p_2=-2r^2$ follows from the radial case of the averaged quadratic equations (or the recursion after removing the degree-two gauges, as detailed below). A nonradial $P$ gives a displacement $s^{N-1}P(\cos\alpha,\sin\alpha)/4$ up to higher orders from a radial comparison contour. The sector-zero part of $f_2$ is $e^{i\alpha}(-r+O(r^2))$. Its modulus has radial derivative $1+O(r)$. At fixed $r$ the nonzero sectors can change it only at degree $N$ or later. Translated profiles require constant $|f_2|$ on the contours, which excludes the displacement along an accumulating sequence. In the quadratic radial case, the force source from $X_1$ is $-3r^2$ after radial contraction, so averaging gives $p_2=-3r^2-2\langle X_{2,R}\rangle_t$. The sector-zero determinant equation is $\operatorname{div}_a X_{2,\perp}=-a_1$. The $W$ equation fixes its curl as $-a_2-\partial_{a_2}p_2/2$ up to a time mean (zero in sector zero at degree one). Equivalently the particular radial component before pressure correction is $-(a_1^2-a_2^2)/4$, of zero mean, and the pressure correction has mean $p_2/4$. Harmonic additions at sector zero have zero time mean. This gives $p_2=-2r^2$.

With $P=0$ the curl is a time-independent polynomial in $y$. Remove it by the label change with $u=-\nabla_y^\perp\Delta^{-1}\operatorname{curl}_a w$, using the rotationally invariant monomial inverse of the paper. This can be restricted to the nonzero sectors. The remaining transverse polynomial has zero divergence and curl. It decomposes into the two harmonic signs in the calculation. Remove the tangential time mean by a time shift. In a positive-sign column with time frequency $m=k+2N$, $m=0$ is absent by the mean of $\partial_t w_\phi=-2w_1$ (the two signs have different label frequencies). For $m\ne0$ the full column has vector $(1,2i/m,i)$ times its scalar amplitude. In particular **$m=-2$ is a label change**: $R(2t)(1,i)=e^{-2it}(1,i)$, so the label vector $(1,i)c z^N$ and its conjugate are divergence free and give exactly this column, tangential component included. Remove it too, along with the reflected negative-sign column. This harmonic gauge remains possible even after setting the extra curl gauge of Remark 3.2 to zero. Eliminating one jet by a flow will in general change later data.

## 2. The two second-harmonic rows

After these changes all lower jets are still in sector zero. The strength change at fixed $r$ is
\[
 [F_N]_{k\ne0}=2(\partial_t w_\phi+w_1)=-2w_1 .
\]
At order $s^N$ the displacement of a pressure contour from its radial part is $s^N h(\alpha)$, where $h$ is the nonradial part of $p_{N+1}$ on the unit circle divided by four. In particular no hypothesis is needed on what generated this coefficient. With $J$ normalized as in the calculation,
\[
 J=1+(N+1)s^{N-1}h+O(s^N),\qquad
 v=-1/2-(N+1)s^{N-1}h/2+O(s^N).
\]
Indeed the averaged $A$ can acquire no nonconstant term before order $N$, and $C=-1/2+O(s^2)$. The contour contribution to $F$ at order $N$ is $-h(e^{i(\alpha+2t)}+e^{-i(\alpha+2t)})$.

Take $S$ as in the calculation. Each remaining harmonic of sign $\sigma$ contributes $kc$ at $(n,m)=(\sigma N,2\sigma N+k)$. A coefficient $h_L$ of $e^{iL\alpha}$ contributes only to
\[
\begin{array}{c|c}
 (n,m) & [s^N]S\\ \hline
 (L+1,2)&(N+1-L)h_L\\
 (L-1,-2)&-(N+1+L)h_L .
\end{array}
\]
The signs follow by including $v\,\partial_t F$ on the displaced contour. All direct rows with $|m|\ne2$ therefore vanish only if their nonzero-sector coefficients vanish. For the positive sign at $m=2$ one has $L=N-1$. The negative-time row at this $L$ has no direct contribution since $N-2\ne\pm N$ for $N\ge2$. It forces $h_L=0$, then the positive-time row forces $c=0$. The reflected argument covers the negative sign. These are all possibilities after removing the harmonic gauge. A nonzero leading coefficient in any one of these rows would exclude the accumulating sequence.

Thus $X_N$ too has only sector zero in suitably changed coordinates. This completes induction from $N=2$. It is enough to perform finitely many changes for any specified order. No infinite composition is asserted. The pushforward field through any prescribed jet order agrees with a rotation-equivariant one, since the map has nonsingular linearization and the field is $X_t$. Equivalently its Lie derivative by the axial rotation generator vanishes to arbitrarily high transverse order along the circle. Real analyticity makes it vanish identically in the connected germ. A change of rigid placement of the circle merely conjugates this symmetry. This conclusion is about the field itself.

## 3. Interior accumulation and shells

Let $G=B\cdot\nabla F$, $D=(B\times\nabla p)\cdot\nabla F$. On a regular transverse QS leaf $D=C_* G$ with a leaf constant, by the two closed forms in S5 §1. On a parallel QS leaf $G$ vanishes there. Thus in either case the analytic vector
\[
 \nabla p\times (G\nabla D-D\nabla G)
\]
vanishes there. Accumulation at a regular interior pressure value makes it vanish on an open patch by analytic coordinates with $p$ as one variable. Analyticity extends the zero throughout the connected region. On each sufficiently small near-axis leaf $G$ is nonzero somewhere by the leading second harmonic. The identity makes $D/G$ constant locally there and hence $D=C_*G$ on the entire connected analytic leaf by continuation, including any zeros. The transverse test follows directly: in field-line coordinates the tangent field $B\times\nabla p$ has label component a nonzero flux factor times $F$ in the normalized label, and is orthogonal to $B$. Equivalently use the dual closed coframe of S5. This gives QS on all these inner leaves and the preceding proof applies.
