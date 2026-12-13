# Smooth magnetic trajectories already for $C^1$ fields

**CLAIM, internally checked.** Let $B,p\in C^1$ satisfy $\operatorname{div}B=0$ and $(\nabla\times B)\times B=\nabla p$ in an open Euclidean set. Every interior magnetic trajectory is $C^\infty$ in its time, including any prescribed core orbit. Its time derivatives are locally jointly continuous in time and starting point. On a regular trajectory the arclength parametrization is smooth as well. No angular condition is needed. This gives neither spatial smoothness of $B$ nor pointwise smooth time dependence of the **first variation**. For analytic time dependence of both trajectory and first variation with $C^{1,\alpha}$ input see [the Hölder version](disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1).

## 1. Distributional induction

Use the local $C^1$ flow $\Phi_t$ on compactly contained balls, reducing the time interval or ball at each fixed order if necessary. Write $a_1=B$, $A_j=D_x a_j$. I claim that for every $j\ge1$,
$$
 a_j\in W^{1,q}_{\rm loc}\quad\text{for every }1<q<\infty,\qquad
 a_{j+1}=A_jB/(j+1).
$$
The representatives will be continuous. Two identities suffice, the determinant and one-form identities of [the time lemma](disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1),
$$
 \det D_x\Phi_t=1,\qquad
 (\nabla_x\times)\big((D_x\Phi_t)^\top\dot\Phi_t\big)=\nabla\times B .
$$
Indeed the pullback of $B^\flat$ differs from $B^\flat$ by the differential of the time integral of $(p+|B|^2)\circ\Phi_t$.

Suppose the claim is known through $j=n-1$ and define $a_n=A_{n-1}B/n$ in all finite $L^q_{\rm loc}$. For each $j<n$,
$$
 a_j(\Phi_t x)-a_j(x)=(j+1)\int_0^t a_{j+1}(\Phi_v x)\,dv
$$
as a continuous-in-time $L^q$ identity. Approximate $a_j$ in $W^{1,q}$ by smooth functions. Composition with the flow is bounded in the local norms by volume preservation on the larger domain and continuous in time by density. This proves both the identity and the Taylor expansion of $\dot\Phi_t$ through degree $n-1$ and of $\Phi_t$ through degree $n$ in every finite $L^q$, with coefficients $j a_j$ at degree $j-1$ and $a_j$ at degree $j$ respectively (constant position $x$). Moreover $D_x\Phi_t$ has its expansion through degree $n-1$ in each such norm. For this, take the integral remainder with last derivative $(n-1)!a_{n-1}\circ\Phi_v$ **before** taking a label derivative. Its label derivative $(n-1)! A_{n-1}(\Phi_v)D_x\Phi_v$ is continuous in $L^q$ by the same approximation and the $C^1$ flow. This gives a little-oh remainder at degree $n-1$.

In the determinant the nonlinear terms at degree $n$ involve only positive-degree factors of order $\le n-1$. Products are legitimate by Hölder with larger finite exponents, also for the little-oh estimates. In the linear term take the derivative of the expansion of $\Phi_t$ in distributions. Thus $\operatorname{div}a_n$ is a polynomial in the $A_i$ for $i<n$, belonging to all finite $L^q_{\rm loc}$. The coefficient at $n-1$ of the curl identity is
$$
 \nabla\times\left(n a_n+\sum_{i+j=n,\ i,j>0} j A_i^\top a_j\right)=0 .
$$
In the sum the exterior derivative of $a_j^b\,d a_i^b$ is $d a_j^b\wedge d a_i^b$ by smooth approximation in $W^{1,2q}$. This gives the same integrability for $\nabla\times a_n$. The elementary interior estimate below proves the claim.

With continuous representatives, the displayed integral identity for $a_j$ holds at **every** starting point, since it now has continuous sides and held in $L^q$ for each fixed time. Iteration gives the time derivatives $j!a_j(\Phi_t x)$, jointly continuous, for every $j$. This works along the entire orbit by restarting the argument at each point. If $B\ne0$ the speed along the orbit is a smooth positive function and arclength is a smooth parameter. In particular at a curved core the functions $k,\tau$ are smooth for $C^1$ fields, and so is any classical solution of the axial Riccati equation with those coefficients. Smooth axial data alone contain no transverse P5 rows.

## 2. The local div–curl estimate used here

For completeness here is a proof of the qualitative estimate, without requiring any uniform bound as $q\to\infty$. If $a,\operatorname{div}a,\nabla\times a$ are in all finite local $L^q$, multiply by a smooth cutoff and use the same hypotheses on the compactly supported product. The identity
$$
 \Delta a=\nabla\operatorname{div}a-\nabla\times(\nabla\times a)
$$
reduces its first derivatives to combinations of $\partial_i\partial_j\Delta^{-1}$ on these data. This can first be done for mollifications, then by convergence in the norms. On compactly supported smooth functions the operators have $L^2$ norm at most one by Fourier transformation. Off the diagonal their kernels are derivatives of the three-dimensional Newton kernel, bounded by $C|x|^{-3}$ with first derivatives bounded by $C|x|^{-4}$.

Here are details of the corresponding $L^q$ bound. For bounded compactly supported $f$ and $\lambda>0$, select the disjoint maximal dyadic cubes with average of $|f|$ above $\lambda$. Their total volume is at most $\|f\|_1/\lambda$, their averages are at most $8\lambda$, and outside them $|f|\le\lambda$ almost everywhere by differentiation. Replace $f$ inside by its cube averages to obtain $g$. Then $\|g\|_2^2\le8\lambda\|f\|_1$. Each difference $b_Q$ on a cube $Q$ has integral zero and $\sum_Q\|b_Q\|_1\le2\|f\|_1$. For any of the operators $T$, outside the fivefold cube subtract the kernel at the center of $Q$. The derivative bound yields
$$
 \int_{\mathbb R^3\setminus 5Q}|Tb_Q|
 \le C\|b_Q\|_1\int_{c\,\ell(Q)}^\infty \ell(Q)\,r^{-4}r^2\,dr
 \le C'\|b_Q\|_1 .
$$
The formula off support follows by approximation, and disjointness gives convergence of the input sum in $L^2$. Chebyshev on the good part and this integral bound outside the enlarged cubes give $|\{|Tf|>\lambda\}|\le C\|f\|_1/\lambda$. Now split $f$ at height $\lambda$. Apply this bound to the larger values and the squared $L^2$ bound to the smaller ones at output height $\lambda/2$. Multiplying by $q\lambda^{q-1}$ and integrating in $\lambda$ gives $C_q\int |f|^q$ for $1<q<2$, by integrating first from $0$ to $|f|$ with weight $\lambda^{q-2}$, then from $|f|$ to infinity with weight $\lambda^{q-3}$. The operators are self-adjoint on $L^2$, so duality gives every $2<q<\infty$. Density completes the estimate.

Finally the first derivatives of the Newton kernel are locally in $L^{q/(q-1)}$ for $q>3$. Thus the original cut-off $a$, represented by convolving those kernels with its divergence and curl, has a continuous version by translation continuity on compact sets. The representation follows first for smooth compact support from the fundamental solution identity and then for the product by mollification. This also proves the continuity needed to recover the specific orbit in §1.
