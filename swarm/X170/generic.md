# The filled-disk test on generic sections

**CLAIM, internal proof.** The conclusions of Theorems A, B and C of [vacuum.md](vacuum.md) hold for a **residual set of smooth meridional disks** in the right half-plane, instead of just generic circles. For any prescribed finite set of frequencies the needed conditions hold on an open dense set. Genericity here is in the usual smooth topology of parametrized embedded closed disks, or of their boundaries up to reparametrization. The two-dimensionality of each real kernel and the independence of its moment tests persist simultaneously. A dense set may also be obtained among real analytic disk embeddings.

## 1. The bordered operator

Fix $n\ge2$, write $p=n^2$ and let $o$ be a marked interior point. For a smooth Jordan disk $D\Subset\{R>0\}$ use
$$
     L_n h=\Delta h+R^{-1}h_R-p h/R^2,\qquad
     W_n(h)=R h_R+p h .
$$
Consider the linear map
$$
 h\longmapsto\big(L_n h,\ (W_n(h)/R)|_{\partial D},\ h(o),h_z(o)\big) . \tag{1}
$$
For example take the domain $C^{k+2,\alpha}(\overline D)$ and the target
$C^{k,\alpha}(\overline D)\times C^{k+1,\alpha}(\partial D)\times\mathbb R^2$, with $k\ge2$, $0<\alpha<1$. This map is Fredholm of index zero. In fact the map with $\Delta h,h_R$ in place of the first two entries is an isomorphism. First solve the Poisson equation with zero Dirichlet data. For a harmonic correction prescribe its $R$ derivative by a harmonic Dirichlet extension of the remaining boundary data. A harmonic conjugate with the appropriate sign is its $z$ derivative, with the additive constant fixed at $o$. Integrating this closed gradient and fixing the value at $o$ solves the problem. The harmonic conjugate has the same regularity by the first-order equations, using simple connectedness. Ordinary Dirichlet regularity gives the asserted bounded operator, or one can apply the bounded inverse theorem. The omitted lower derivatives are compact by the Hölder embeddings with a spare derivative. This proof avoids the need for an oblique derivative estimate at the horizontal tangencies. The same reduction bootstraps smoothness for smooth data or kernels.

At a circle with none of the exceptional denominators of [vacuum.md, §4](vacuum.md), take $o$ the hyperbolic center. The two homogeneous solutions there are distinguished by the value and $z$ derivative at $o$, as is clear from the real even and odd modes. Thus (1) is invertible. These conclusions concern the **entire filled disk**, since both the estimate and the angular separation use its interior.

## 2. Analytic variation of a disk

Fix any disk embedding and a circle embedding satisfying all the generic conditions of vacuum.md. They can be connected by a path of embeddings analytic in one scalar parameter, with the center of the parameter disk giving the marked point. At the circle choose its parametrization so this point is the hyperbolic center, and match orientations. For details, a smooth disk embedding $F$ is connected to a small affine ellipse by shrinking it into a small neighbourhood of $F(0)$ and using
$$
             F(0)+\delta\,\frac{F(t\,\cdot)-F(0)}t ,
                    \qquad 0\le t\le\delta ,
$$
with the limiting differential at zero. First use the restrictions $F(t\,\cdot)$ for $1\ge t\ge\delta$. Take $\delta$ sufficiently small for positivity of $R$, and connect the resulting small affine embeddings with matching orientation by a path of small affine embeddings. Reverse the same construction at the other endpoint. Approximate this continuous path uniformly in a sufficiently high spatial $C^k$ norm by a polynomial in the path parameter with the same endpoints, for example by the Bernstein polynomials of the path. Uniform $C^1$ closeness suffices to keep embeddings on the compact path, by openness of embedding for a compact disk. The approximants are spatially smooth and preserve spatial analyticity when both initial embeddings are real analytic.

Pull back (1) to the fixed disk. The family is analytic in operator norm along the real path: derivatives of the embeddings, algebraic operations on the coefficients and inversion with nonzero Jacobian or nonzero $R$ suffice. The evaluation of the physical $z$ derivative at the marked point is also of this form. Local complexification is enough. Invertibility at the circle implies invertibility except at a discrete set on the path, with meromorphic inverse. For completeness, at each real parameter split domain and target by the finite-dimensional kernel and cokernel. The block on fixed complements is invertible locally, leaving a finite square analytic Schur complement. If invertibility occurs arbitrarily close its determinant is not identically zero, giving the isolated-exception statement and meromorphic inverse. Propagate this conclusion along the interval, since at any first endpoint it holds by the same argument.

Thus off discrete sets an analytic basis of the two-dimensional homogeneous kernel is obtained from the two point data in (1), with meromorphic continuation across exceptional parameters. All linear, quadratic and other finite multilinear expressions in the needed derivatives of finitely many such functions depend meromorphically too, using products with complex bilinear extension.

## 3. The moment minors

For a fixed finite frequency list use the test functions of [vacuum.md, (3)](vacuum.md) giving a nonzero minor at the circle. They can be continued on the path by taking their fixed parametrized boundary values and solving $\Delta_* q=0$ by the Dirichlet problem. This depends analytically on the path by the same pullback and invertibility argument, this time with no real exceptional points. The moments, computed by integration on the fixed domain with the Jacobian, are meromorphic on the path. Their determinant is nonzero at one end and thus nonzero except at discrete parameters. Ordinary operator continuity also gives openness, using these same fixed data locally. The assertions about the kernel and linear independence of the functionals are intrinsic to the domain once the point data are forgotten. The property of admitting a marked point giving these finitely many invertibilities is open as well. A small boundary change can be extended to a small change of an embedding by a collar deformation.

This proves open density for each finite list, and taking the countable intersection proves the generic statement. In the smooth topology one uses Baire on the open set of smooth embeddings. Along a single path starting at a circle good for every list the union of all exceptional parameters is countable. In particular starting with an analytic target one can approach it arbitrarily closely by analytic embeddings good for every list. Theorem C of vacuum.md uses only the single overlapped frequency, or, for its alternative data restriction, add any separating functionals supplied by (1). This does not supply a general theorem at arbitrary exceptional shapes.
