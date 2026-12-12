# Additional exclusions for a general inner curve

**Evidence.** Written arguments, internally checked (CLAIM). These complement [audit.md](audit.md), [circles.md](circles.md) and the counterexample [nested.md](nested.md).

## A growing thin-disk range

Let the outer disk be circular with minor to major radius ratio $a$. For any $\eta\in(0,1/3)$, all sufficiently large $p=n^2$ and
\[
                         0<a p\le (1/3-\eta)\log p ,
\]
there is no simultaneous kernel element for **any** smooth inner Jordan curve. This reaches beyond any fixed bound on $a n^2$. The conclusion for large $n$ here concerns a family of shrinking disks. It is not a cutoff excluding all sufficiently high modes on a fixed disk.

To prove it, write $A=ap,\ \delta=1/p$, and in the normalized geometry of audit.md set $R=1-aX$, $z=aY$, $Z=X+iY$ in the unit disk. Use a real projection of the putative solution. Then $H(X,Y)=h(R,z)$, $U=W/A^2$ solve
\[
 \begin{aligned}
 \Delta H&=\delta(AH_X/R+A^2H/R^2), & RH_X-AH&=0\quad (|Z|=1),\\
 \Delta U&=2(1-\delta)H/R^2-\delta(AU_X/R+A^2U/R^2), & U&=0\quad (|Z|=1).
 \end{aligned}
\]
Use $C^{j,\alpha}$ norms with $\alpha=1/2$. At $\delta=0$ the inverse of the first operator with the scalar data $H(0)$ and $H_Y(0)$ adjoined has norm bounded by $C(1+A)^L e^{2A}$ from the product of $C^{0,\alpha}$ interior data, $C^{1,\alpha}$ boundary data and two scalars to $C^{2,\alpha}$. Here $L$ may change from line to line but is independent of $A$. Indeed subtract the zero-Dirichlet Poisson solution. For the remaining harmonic part $\Re q(Z)$ solve $q'-Aq=d$, where $\Re d$ is the harmonic extension of the remaining boundary datum and $\Im d(0)$ is fixed by the required $Y$ derivative after taking $q(0)$ real. The conjugate gradient relations bound $d$ in $C^{1,\alpha}$ by a polynomial in $1+A$ times the data. The formula
\[
 q(Z)=e^{AZ}\left(q(0)+\int_0^Z e^{-A\xi} d(\xi)\,d\xi\right)
\]
and the derivative equation give the asserted bound.

The change of the operator has norm $\le C\delta(1+A)^L$ for $\delta A<1/2$. Thus the inverse persists in the indicated range by a Neumann series. If the two scalar data vanish so does $H$. Otherwise normalize $c=H(0)-i H_Y(0)/A$ to have modulus one by scaling $H$. With $H_0=\Re(c e^{AZ})$ the same estimate gives
\[
 \|H-H_0\|_{C^{2,\alpha}}\le C\delta(1+A)^L e^{3A}.
\]
The Dirichlet inverse for the second equation from $C^{1,\alpha}$ to $C^{3,\alpha}$ is uniformly bounded by the small perturbation estimate. Hence the same error bound holds for $U-U_0$ in $C^{3,\alpha}$, where
\[
 U_0=\tfrac12(|Z|^2-1)\Re(c\,q_0(AZ)),\qquad q_0(w)=(e^w-1)/w,\quad q_0(0)=1 .
\]
Indeed the Laplacian gives $2\Re(c(q_0+w q_0'))=2H_0$. Dividing $2U$ by $|Z|^2-1$ costs one derivative by the normal integral formula in audit.md. The resulting function is within $C\delta(1+A)^L e^{3A}$ of $\Re(c q_0(AZ))$ in $C^2$.

The limit has no degenerate critical point. Quantitatively, eliminating $e^w$ and $q_0$ between $q_0+wq_0'=e^w$ and its derivative gives
\[
 1=(2-2w+w^2)q_0'+(w-w^2)q_0'' .
\]
Thus $|q_0'|+|q_0''|\ge1/[2(1+|w|)^2]$. The gradient length of the real part above is $A|q_0'|$, and its Hessian eigenvalues are $\pm A^2|q_0''|$. For $A$ above the fixed small threshold of audit.md, at every point either the gradient or the magnitude of both eigenvalues exceeds $c_0/(1+A)$ for some absolute $c_0>0$. In our range the error times $1+A$ tends to zero. So the exact quotient can have no local maximum or minimum in the disk. A closed zero curve would require such an extremum inside, which is impossible. Smaller $A$ were handled in audit.md.

## Generic inner curves for any fixed outer disk

For each fixed smooth Jordan disk $D_2\Subset\{R>0\}$ and each $n\ge2$, the one-curve space of smooth solutions has finite dimension. In fact on $C^{2,\alpha}$ the system $(\mathcal L_n h,\partial_R h+p h/R|_{\partial D_2})$ is a compact perturbation of $(\Delta h,\partial_R h|_{\partial D_2})$ with target $C^{0,\alpha}\times C^{1,\alpha}(\partial D_2)$ (the trace in both formulas applies to the whole boundary expression). The latter operator is surjective with kernel of dimension two by the same harmonic primitive argument as in audit.md, using simple connectivity and smooth boundary. For the conjugate estimate, its gradient is a rotation of the prescribed harmonic gradient, and a base value plus the bounded intrinsic diameter controls its supremum. Compactness follows by the Hölder embeddings with one derivative to spare. Fredholm stability gives finite kernel. In particular this argument does not need equality of the dimension to two after perturbing.

Write $d_n$ for the dimension of the smooth kernel and take its real basis $h_j$. The real analytic functions $W_j=R h_{j,R}+p h_j$ on $D_2$ are linearly independent: if a combination vanishes throughout then $h=R^{-p}a(z)$ locally, and $R^2 a''+p(p-1)a=0$ on rectangles forces $a=0$. Therefore for some $d_n$ points $x_\ell$ the matrix $(W_j(x_\ell))$ is invertible, by spanning of all point evaluations. Its determinant is analytic on $D_2^{d_n}$ and nonzero on an open dense subset (with the empty determinant convention). The existence of such a tuple **on the inner curve** is equivalent to injectivity of its trace on this kernel. This is an open dense property of smooth embedded inner curves in $D_2$. For density, choose $d_n$ distinct marked points of a given curve. Vary them independently in small planar neighborhoods using fixed smooth bump functions in disjoint parameter intervals. For small displacements this stays embedded and arbitrarily close in any prescribed finite set of smooth seminorms. The determinant cannot vanish on that product of neighborhoods. Trigonometric interpolation at finitely many distinct marks works in place of bumps, so for analytic curves the perturbations can be taken analytic.

Taking the countable intersection over $n\ge2$ gives a residual set of smooth inner embeddings for which both branch rigidity statements of audit.md hold. A simultaneous version retaining analyticity uses the same argument in the Banach space of bounded periodic holomorphic perturbations on a fixed open strip, real on the real axis. Small norm there controls the real $C^1$ norm by Cauchy estimates, and the interpolation directions have finite strip norm. Baire's theorem applies on a small open ball, so this also gives dense choices of analytic perturbations with no simultaneous kernel at any frequency. No exclusion for a prescribed exceptional geometry follows solely from genericity.
