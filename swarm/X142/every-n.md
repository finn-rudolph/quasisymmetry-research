# A simultaneous kernel at every frequency above the rigid one

**Theorem (CLAIM, written proof, internally checked).** For **each** integer $n\ge2$ there are two strictly nested real analytic Jordan curves in $R>0$ with a nonzero simultaneous kernel element $h$ at $n$. The outer curve can be made arbitrarily close in $C^\infty$ to a certain circle depending on $n$. The inner curve is a small regular oval about the hyperbolic center. The field coefficient $h$ is analytic throughout $R>0$. The construction is exact and includes $n=2$. The more quantitative [nested.md](nested.md) gives a different family with explicit constants at large frequency, for which [second.md](second.md) proves an obstruction to continuation.

The main issue is that $W=R h_R+n^2 h$ generally has critical zeros on the outer circle. We preserve the circle as a slightly deformed component by making the perturbations vanish to high order at finitely many points. The center of a specially chosen circle leaves enough freedom to create the second component independently.

## 1. Choose a circle whose kernel vanishes to high order at its center

Use the notation and derivation of Section 1 of [circles.md](circles.md) with hyperbolic center $(1,0)$, $t=(R+i z-1)/(R+i z+1)$, $s=\bar t$. In particular
\[
 f=\sqrt R\,h,\quad (1-ts)^2 f_{ts}=\ell f,\qquad
 \ell=n^2-\tfrac14,\quad\beta=n^2-\tfrac12.
\]
For $m\ge0$ write $y_m(q)$ for the regular radial mode with eigenvalue $\ell$,
\[
 (\sinh q\,y_m')'=(m^2/\sinh q+\ell\sinh q)y_m,\qquad
 y_m(q)=\tanh(q/2)^m H_m(\tanh(q/2)^2).
\]
It is positive on $q>0$. Let $r_m=y_m'(Q)/y_m(Q)$, $S=\sinh Q,\ C=\cosh Q$ and
\[
 d_m(Q)=\tfrac12(Cr_m-\beta S+m/S).
\]
For fixed $Q>0$, $d_m$ is strictly increasing in $m$. Indeed the derivative of
$\sinh q(y_j' y_m-y_j y_m')$ for $j>m$ is $(j^2-m^2)y_j y_m/\sinh q>0$, and the bracket tends to zero at zero.

Fix $M\ge4$, for instance $M=4$. There is a $Q>0$ with $d_M(Q)=0$. The regular behavior at zero gives $d_M(Q)\sim M/Q$ there. For large $q$ the positive logarithmic derivative $r=y_M'/y_M$ satisfies
\[
 r'=\ell+M^2/\sinh^2q-\coth q\,r-r^2.
\]
For any $b$ strictly between $n-1/2$ and $\beta$ its derivative is bounded above by a negative constant for large $q$ whenever $r\ge b$, since $b^2+b>\ell$. Thus $r$ eventually falls below $b$ and stays there. Consequently $d_M$ is eventually negative. One can take the least positive root. This fixes the reference circle $q=Q$, of Euclidean center $(C,0)$ and radius $S$.

Prescribe real boundary Fourier coefficients $c_m=0$ for $0\le m<M$, $c_M=1$, $c_{-m}=c_m$ and continue upward by
\[
 c_{m+1}=-\frac{(\beta C-Sr_m)c_m+(d_{m-1}-(m-1)/S)c_{m-1}}{d_{m+1}},
 \qquad m\ge M.
\]
The denominators are strictly positive. The trace recurrence (3) of circles.md holds at $M-1$ precisely because $d_M=0$, and at all lower indices, including zero, because their inputs vanish. Its conjugate supplies negative indices. The growth bound from the same transfer matrices implies that the regular series (4) there defines a real analytic solution $f_*$ everywhere in the product of right half-planes. In particular its differentiated series converges on $q=Q$, so $h_*=f_*/\sqrt R$ satisfies $W_*=0$ on that circle. It is nonzero since $c_M=1$, and it vanishes to order $M$ at $(1,0)$. Therefore $W_*$ has zero jet through order two there.

Let $D(\alpha)=\partial_q W_*(Q,\alpha)$. This is real analytic and is not identically zero. Otherwise $W_*/\sqrt R$ and its radial derivative vanish on the entire circle. The two-eigenvalue decomposition (3) of audit.md and the strictly positive Wronskian there imply in every angular mode that the two coefficients are zero. That would force $h_*=0$. Thus $D$ has finitely many zeros $\alpha_i$ of finite multiplicities $l_i$.

## 2. Interpolate the needed jets by finite angular sums

At the center we can prescribe arbitrary jets through any finite order subject only to the field equation. For $f$ this means independent value and pure $t$ and $s$ derivatives up to that order, with mixed derivatives determined recursively by $f_{ts}=\ell(1-ts)^{-2}f$. The modes $t^m H_m(ts)$ and $s^m H_m(ts)$ realize exactly these pure derivatives at zero since $H_m(0)=1$, including just one copy of $m=0$. Passing between $h$ in $(R,z)$ and $f$ in these coordinates is an invertible analytic jet change with equivalent PDE.

After prescribing center jets through order three, modes of arbitrarily high index can still prescribe arbitrary compatible jets at the finitely many points $q=Q,\alpha=\alpha_i$. Here are details for this interpolation. Complexify, and use as independent coordinates at each point the value, $\partial_t^j$ and $\partial_s^j$ for $1\le j\le J_i$, with any fixed finite $J_i$. Suppose a linear functional of these coordinates vanishes on all modes with $m\ge4$. Put $t_i=\tau e^{i\alpha_i}$, $s_i=\bar t_i$, $\tau=\tanh(Q/2)$. For every fixed derivative order $j\ge1$, evaluation on $t^m H_m(ts)$ gives
\[
 \begin{aligned}
 f(t_i,s_i)&=t_i^m(1+O(1/m)),\\
 \partial_t^j f(t_i,s_i)&=m^j t_i^{m-j}(1+O(1/m)),\\
 \partial_s^j f(t_i,s_i)&=O(\tau^m/m).
 \end{aligned}
\]
Indeed $H_m-1=O(1/m)$ on compact subdisks by (2) of circles.md and its estimate, hence the same bound for each positive derivative on smaller subdisks. For the largest $j$ with any $\partial_t^j$ term in the functional, divide by $m^j\tau^m$ to obtain $\sum_i a_i e^{im\alpha_i}=o(1)$, where the $a_i$ are its coefficients times $t_i^{-j}$. Cesàro averaging after multiplication by $e^{-im\alpha_k}$ gives $a_k=0$ for every $k$. This eliminates all pure $t$ derivatives by descent, then the same evaluation divided by $\tau^m$ eliminates the values. The modes in $s$ eliminate the other pure derivatives. Thus the image spans the finite-dimensional data space, already using some finite set of modes. Averaging a solution with its real conjugate on the real section gives a real solution for real data. This proves the simultaneous interpolation assertion by linear algebra.

Use it to choose two real analytic solutions $h_a,h_b$ whose jets vanish through order $2l_i+1$ at each of the indicated boundary points. Hence their traces $W_a,W_b$ vanish through order $2l_i$ there in **both** variables. At the center prescribe for $h_a$, writing $p=n^2$,
\[
 h_a=1,\quad h_{a,R}=-p,\quad h_{a,z}=0,\quad h_{a,RR}=p(p+1),\quad
 h_{a,Rz}=h_{a,RRz}=0,\quad
 h_{a,RRR}=p(p-1)-(p+2)p(p+1).
\]
These are free data for the two jets along $z=0$ of $h_a$ and $h_{a,z}$, with all remaining entries through order three fixed by the PDE and its first derivatives. They give
\[
 W_a=0,\quad \nabla W_a=0,\quad W_{a,RR}=p(p-1),\quad W_{a,Rz}=0 .
\]
The commutator in audit.md gives $\Delta W_a=2p(p-1)$ at this point, hence the Hessian is $p(p-1)I$. For $h_b$ prescribe any compatible jet giving $W_b=-1$ there, for example the jet of $-R^n/(n^2+n)$.

## 3. Two exact zero curves

Set $h=h_*+a h_a+b h_b$ with real parameters now denoted $a,b$ and likewise $W=W_*+a W_a+b W_b$. First construct the outer graph $q=Q+\rho(\alpha,a,b)$ for all sufficiently small $a,b$. At angles where $D\ne0$ this is the ordinary analytic implicit function theorem. Near $\alpha_i$ write $\xi=\alpha-\alpha_i$, $l=l_i$. There
\[
 W_*(Q+\rho,\alpha_i+\xi)=\rho\big(\xi^l d(\xi)+\rho E(\rho,\xi)\big),
 \qquad d(0)\ne0 .
\]
Set $\rho=\xi^l u$. Divide the entire equation $W=0$ by $\xi^{2l}$. The quotient of the unperturbed term is $u d(\xi)+u^2 E(\xi^l u,\xi)$. Each perturbation term is analytic after division, since before substitution each monomial $\rho^j\xi^k$ has $j+k\ge2l+1$, so $lj+k\ge2l+1$. At $a=b=\xi=u=0$ the derivative in $u$ is $d(0)\ne0$. This gives an analytic local solution with $u(\xi,0,0)=0$. At the zero angle itself the original equation is satisfied by continuity. Choose disjoint small angular neighborhoods of the finitely many zeros, and cover the remainder by the ordinary implicit graphs. On overlaps bounded away from the zero angles they agree by local uniqueness after a common shrinking in $a,b$, by compactness. The resulting analytic periodic graph tends in $C^\infty$ to the circle and is embedded.

Fix any sufficiently small $a>0$. At $b=0$ there is a strict minimum of $W$ of value zero at the center with Hessian $a p(p-1)I$. On some closed Euclidean ball about the center well inside all the nearby outer graphs, the Hessian stays positive definite and $W$ is strictly positive on the ball boundary. For all sufficiently small $b>0$ these latter two properties persist, while $W$ at the center equals $-b$. Each ray from the center meets $W=0$ in the ball exactly once by strict convexity along the ray, with positive radial derivative there by the secant slope. The analytic implicit function theorem gives the claimed regular inner oval. It shrinks to the center as $b\downarrow0$. Since $W$ changes sign, $h$ is nonzero. Both curves solve the same exact linear test at the selected frequency.

For the fixed $Q$ here and sufficiently small perturbations chosen above, the outer graph must depart from circularity. Indeed, if a sequence of such pairs had circular outer curves, their hyperbolic centers and radii would converge to the reference ones while the inner ovals collapse at the center. This contradicts the uniform central exclusion in [ranges.md](ranges.md). The construction gives a linear test. See [realization.md](realization.md) for its realization through first order and [blocked.md](blocked.md) for a nonlinear obstruction on a subfamily.
