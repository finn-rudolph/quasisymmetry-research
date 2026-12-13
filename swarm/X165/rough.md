# A nonsmoothing example with the actual angular hypothesis

**CLAIM, internally checked.** In a filled Euclidean solid torus there are axisymmetric $C^{1,\delta}$ fields, $0<\delta<1$, that are not $C^2$ at the axis. They can be force-free or have nonconstant pressure, with a definite primitive, smooth punctured foliation, smooth primitive rotation, nonconstant strength on **every** regular torus and the joint Boozer property. This disproves an automatic upgrade of the fields to the regularity of the R22 proof. All the examples obey its symmetry conclusion.

## Construction

Use cylindrical coordinates $(R,\phi,Z)$ about a line disjoint from the solid, center the meridian at $(R,Z)=(1,0)$ and write $r^2=(R-1)^2+Z^2$. Let $a=\delta/2$, choose $\mu=0$ or $1$, and set
$$
 L=\partial_{RR}-R^{-1}\partial_R+\partial_{ZZ},\qquad
 \psi_0=(1-\mu/8)(R^2-1)^2+(6-4R^2)Z^2 .
$$
The center is a nondegenerate minimum with value zero. Directly $L\psi_0=12-\mu R^2$. On a fixed small disk take the solution constructed below,
$$
 L\psi=12-\mu R^2+\varepsilon\psi^a,\qquad
 \psi(1,0)=0,\quad d\psi(1,0)=0,\qquad 0<\varepsilon\ll1 ,
$$
with uniformly positive Hessian. Define
$$
 I(t)=\sqrt{C-24t-2\varepsilon t^{1+a}/(1+a)},\qquad
 B=\frac{-\psi_Z e_R+I(\psi)e_\phi+\psi_R e_Z}{R},\qquad p=\mu\psi .
$$
Take $C>0$ fixed and shrink the disk. This $I$ denotes the cylindrical toroidal pairing. It differs from the meridian coefficient of the Boozer disk. Cylindrical divergence and curl give
$$
 \operatorname{div}B=0,\quad
 J=I'(\psi)B+\mu R e_\phi,\quad
 J\times B=\mu\nabla\psi .
$$
Indeed the toroidal curl component is $-L\psi/R$ and $II'=-12-\varepsilon t^a$. The formulas extend continuously to the core. Although $B$ has one Hölder derivative, its curl is not differentiable at the center. On $Z=0$ the toroidal component contains a nonzero multiple of $|R-1|^\delta(1+o(1))$ in addition to smooth terms. Even a second-order Taylor polynomial for $B$ there is impossible. Integrate the toroidal curl over a meridian disk of radius $h$. After the constant term the leading contribution has order $h^{2+\delta}$ with nonzero coefficient by the positive quadratic leading form of $\psi$. A quadratic Taylor polynomial for $B$ gives just the constant curl contribution and an $o(h^3)$ error by boundary circulation and symmetry.

Take the solid bounded by a sufficiently small positive regular level. Small meridian levels are nested simple circles by strict radial growth. The core is a closed circular field line. The foliation is smooth off the axis by the construction below. If desired take a smooth flat relabeling there as in [X162 §1](../X162/geometry.md#1-the-regular-interval). On the core $\partial_R F=-2C\ne0$, so comparing the two intersections on $Z=0$ gives variation on each torus. For $K=\partial_\phi$ one has $KF=0$, $\alpha(K)=I(\psi)$, $B\times K=-\nabla\psi$. Thus the two coframe pairings are leaf constants and $K$ is a primitive translation, proving the angular condition. The primitive $-\psi$ is definite. $u=K/I(\psi)$ even gives the normalized commuting divergence-free witness of [fields §3](fields.md#3-what-the-vacuum-argument-transfers-to-current). Setting $\varepsilon=0$ gives analytic controls using $\psi_0$.

The loss is visible in a profile in the very gauge of the disk method. Let $\chi(t)$ be toroidal flux divided by $2\pi$ through $\{\psi\le t,\ \phi=\mathrm{const}\}$. Its leading term is $c t$, $c>0$, by rescaling the positive quadratic form and the integral of $I(\psi)/R$. For the angular primitive $\Psi=-\psi$, $w=d\Psi/d\chi$. If $w$ were $C^1$ through zero and $A=I(t(\chi))$ were $C^2$, then $t(\chi)$ would be $C^2$ with nonzero derivative there, forcing $I(t)$ to be $C^2$. Its explicit square rules this out. Thus the smooth profile package can really fail. This argument does not require that the Boozer disk itself extend with two derivatives.

## Local existence with the critical point fixed

Here are details to avoid relying on smooth dependence of the location of a minimum in a singular equation. Use a small fixed radius $b$ and scale the meridian disk to a unit disk in $x=((R-1)/b,Z/b)$. In these coordinates $b^2 L=\Delta-b(1+b x_1)^{-1}\partial_1$. This operator has a bounded right inverse from $C^{0,\delta}$ to $C^{2,\delta}$ with output zero in value and first derivative at zero.

Indeed on the unit disk extend a Hölder function by nearest-point projection and a smooth compact cutoff. Convolve with $(2\pi)^{-1}\log|x|$ and subtract the affine jet at zero to get such an inverse $T$ of $\Delta$. For the usual estimate, the second derivative kernel off zero is homogeneous of degree $-2$ with zero circular mean, plus the distributional local term. Subtract the value at the evaluation point in a fixed ball containing the support. The inner contribution out to distance $h$ is bounded by $C[f]_\delta h^\delta$. To compare points distance $h$ apart, remove the ball of radius $3h$ around the first. The two inner integrals after subtraction cost $O([f]_\delta h^\delta)$, including any offset annulus of comparable radii. Outside, the kernel difference costs at most $C[f]_\delta h\int_{2h}^{O(1)} t^{\delta-2}dt$. The term from different subtracted constants has bounded kernel integral by circular cancellation apart from annuli of bounded radius ratio. The outer cutoff costs $O(h)\|f\|_{C^{0,\delta}}$. Lower derivatives are locally integrable directly. This proves the bound, first for smooth approximations and then by uniform convergence and the uniform estimates. Now solve $v=T(f+b(1+b x_1)^{-1}\partial_1 v)$ by contraction for small $b$ and scale back. Call the resulting right inverse of $L$ on the fixed disk $S$.

On a small closed $C^{2,\delta}$ ball about $\psi_0$ with the value and gradient fixed at the center, every member $v$ satisfies $v\asymp r^2$, $|\nabla v|\le C r$. For two members $v,w$ and $M=\|v-w\|_{C^2}$ we have
$$
 |v^a-w^a|\le C M r^\delta,\qquad
 |\nabla(v^a-w^a)|\le C M r^{\delta-1}\quad(r>0).
$$
Use $|v-w|\le C M r^2$ and its first derivative bound in the power rule. For two points separated by at least half the smaller radius use the value estimate, otherwise integrate along the segment. Thus $\|v^a-w^a\|_{C^{0,\delta}}\le C M$. Each power has a uniform bound in that norm by the same argument. Consequently $v\mapsto\psi_0+\varepsilon S(v^a)$ maps the ball into itself and is a contraction for small positive $\varepsilon$. Interior smoothness on $\psi>0$ follows by iterating the same Poisson estimate on compact subdisks with differentiated smooth sources (the remaining harmonic function is smooth). The estimates also show $I'(\psi)\in C^{0,\delta}$, giving the stated field regularity.
