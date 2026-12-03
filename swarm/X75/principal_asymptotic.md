# A solution approaching the principal balance must have a power-log expansion

**Theorem (internally checked).** No solution through level five, algebraic or transcendental, has the principal Bishop balance as an asymptotic limit along an arclength ray ending at finite complex arclength. More precisely, put \(\sigma=s-s_0\), let \(Y=(K,\bar K,g,\bar g,Q,\bar Q,Q',\bar Q',J)\), and let \(p=(1,1,1,1,1,1,2,2,4)\). For no constants and \(w_0\ne0\) can
\[
 U=\sigma^pY\ \longrightarrow\
 (c,-4/c,cX,-4X/c,-c^2/8,-2/c^2,c^2/8,2/c^2,0),\qquad c\ne0 .
\]
There is no assumed rate of convergence and no assumed asymptotic expansion.

In particular there is no holomorphic level-five solution on a punctured sector with the intrinsic alternative-2 limits \(k\to\infty,\ (Dk)^2/k^3\to-1\) and bounded \(x,\tau\), uniformly on closed subsectors. This excludes the principal sectorial end before a global compactification is chosen.

### Exponential approach in logarithmic time

The [Bishop weight calculation](brief/alt2_kovalevskaya.txt) and the [rescaling proof](arclength.md) give \(\sigma\,dU/d\sigma=f(\sigma,U)\) analytic near each displayed limit. With \(\rho=\log|\sigma|\) along the ray, adjoin \(d\sigma/d\rho=\sigma\). This is an autonomous analytic system. Its equilibria at \(\sigma=0\) include the smooth two-dimensional family parametrized by \(c,X\) in the display. The full linearization is block triangular and has the nine Kovalevskaya eigenvalues \(-1,0,0,1,1,2,2,3,4\) and the additional eigenvalue 1. The two derivatives with respect to \(c,X\) are independent kernel vectors, so the zero generalized eigenspace is exactly the tangent of the equilibrium family.

Here is a decay estimate to handle the zero eigenvalues. Flatten the equilibrium family in local analytic coordinates \((b,n)\), with the proposed limiting equilibrium at \((0,0)\), and choose the complementary normal space invariant under the linearization at that point. Along the solution
\[
 n'=(A+B(\rho))n,\qquad b'=O(|n|),\qquad B(\rho)\to0.
\]
Indeed the vector field vanishes identically for \(n=0\), so each of its components is a matrix-valued analytic function of \((b,n)\) times \(n\). The normal matrix \(A\) has eigenvalues at most \(-1\) or at least \(1\). Split it into \(A_+,A_-\) by positive and negative real part. Write \(\Pi_\pm\) for the projections. The bounded trajectory on \((-\infty,R]\) satisfies
\[
\begin{split}
 n_+(\rho)&=e^{A_+(\rho-R)}n_+(R)
 -\int_\rho^R e^{A_+(\rho-q)}\Pi_+B(q)n(q)\,dq,\\
 n_-(\rho)&=\int_{-\infty}^{\rho}e^{A_-(\rho-q)}\Pi_-B(q)n(q)\,dq .
\end{split}
\]
Fix \(\alpha=3/4\). The two kernels in their respective directions are bounded by \(C e^{-\gamma|\rho-q|}\) for any fixed \(\alpha<\gamma<1\), including all Jordan factors. For \(R\) sufficiently negative the integral terms have combined operator norm less than one in both the bounded sup norm and the norm \(\sup_{\rho\le R}e^{-\alpha(\rho-R)}|n(\rho)|\). This follows by bounding their integrals by constants times \(\sup_{q\le R}|B(q)|/(\gamma-\alpha)\). The inhomogeneous terminal term belongs to both spaces. The Neumann series in the weighted space is bounded and thus equals the given solution by uniqueness in the bounded space. Hence \(n=O(e^{\alpha\rho})\); integrating \(b'=O(n)\) from its limiting value zero gives \(b=O(e^{\alpha\rho})\). The same estimate holds in the original local coordinates.

### Integer rates and polynomial logarithms

Translate the full equilibrium to the origin in the original coordinates and write \(y'=Ly+N(y)\), \(N(y)=O(y^2)\) analytic. A variation-of-constants fact suffices. For a solution of \(y'-Ly=g\), if \(g\) is a finite sum of \(e^{j\rho}\) times polynomials in \(\rho\), up to \(O(e^{q\rho})\) for \(q\notin\operatorname{spec} L\), one can subtract particular solutions of the same form. On a Jordan block of eigenvalue \(\lambda\), polynomial forcing at \(j=\lambda\) is integrated finitely many times, and at \(j\ne\lambda\) a polynomial particular solution is obtained by inverting \(j-\lambda+\partial_\rho\) and the nilpotent block. For the remaining error use variation of constants. When \(\lambda<q\) integrate from \(-\infty\) for a particular solution and retain its homogeneous solution; when \(\lambda>q\) integrate to a fixed finite endpoint. The estimates, including the Jordan factors, give \(O(e^{q\rho})\) in both cases. Any homogeneous term at \(\lambda\le0\) must vanish if the solution and the positive-exponent particular terms tend to zero.

Initially \(N(y)=O(e^{3\rho/2})\), giving \(y=e^\rho P_1(\rho)+O(e^{3\rho/2})\). Inductively suppose \(y=\sum_{j=1}^m e^{j\rho}P_j(\rho)+O(e^{(m+\epsilon)\rho})\) with \(0<\epsilon<1\). Analyticity and \(dN(0)=0\) give an expansion of \(N(y)\) through exponent \(m+1\) with error \(O(e^{(m+1+\epsilon/2)\rho})\). Indeed, the derivative of \(N\) along this approximation is \(O(e^\rho(1+|\rho|)^C)\), and Taylor terms of exponent \(m+2\) or more are also in the error. Apply the linear fact again. The exponent \(m+1+\epsilon/2\) is not an eigenvalue, and all the eigenvalues are integers. Coefficients already found at smaller exponents are unchanged by uniqueness of ordered exponential-polynomial asymptotics. This constructs the full formal integer-power, polynomial-log expansion. No convergence of this formal expansion is needed.

Along the fixed ray \(e^\rho\) is a constant times \(\sigma\) and \(\rho\) differs from the chosen \(\log\sigma\) by a constant. The recursion solves the differential system order by order, so its formal series intertwines \(D\) with formal differentiation. For the actual higher Bishop jets, apply the rational field to the state coordinates first and then substitute their expansions. This avoids differentiating an arbitrary error estimate along a ray. Rational identities on the trajectory hold on the series wherever the rescaled denominators are units; the level-five unreduced rows use only such divisions at this balance. In particular \(t=\sqrt{-4/k}=\sigma(1+o(1))\) has a formal inverse of the same kind. Integer powers with a polynomial in \(\log\sigma\) at each order are closed under this change, since expanding the logarithm of the leading unit's correction has positive order. The resulting formal \(Dt,x,t(\beta/k-2i\tau)\) have leading values \(1,X,0\). For the last limit one can also compute \(i\tau=DK/K-\ell/2\) from the formal series: the terms \(-1/\sigma\) cancel. This is precisely the class ruled out by the [polynomial-log obstruction](principal_logs.md). It is immaterial whether the actual solution has contributions smaller than every power, since the level equations already contradict its formal coefficients.

### From the intrinsic sector to the Bishop limit

On a sufficiently small closed subsector choose the branch of \(t=\sqrt{-4/k}\) with \(Dt\to1\), which follows from \((Dt)^2=-\ell^2/k\to1\). Integration along rays gives \(t/\sigma\to1\). Bounded \(\tau\) makes \(\exp\int i\tau\,d\sigma\) tend to a nonzero constant, so \(K=C\sqrt{k}\exp\int i\tau\,d\sigma\) and \(\bar K=k/K\) have the asserted first two limits. The equation \(Dx=h_F-x^2+\beta(\beta/k-2i\tau)/k\) bounds \(Dx\), so \(x\) has a finite limit \(X\). The slope and quadrupole formulas give the four remaining simple-weight limits. On smaller closed subsectors, if a holomorphic error is \(o(1)\), then its \(m\)-th derivative is \(o(|\sigma|^{-m})\), by Cauchy's estimate on disks of radius a fixed fraction of \(|\sigma|\). Applying this to the quadrupoles after multiplication by \(\sigma\) gives the two first-jet limits and cancellation of the common order-four terms in \(J=(\bar Q Q''-Q\bar Q'')/(2i)\). Thus the first part applies on an interior ray. This argument leaves open irregular approaches for which the rescaled state does not have the principal limit.
