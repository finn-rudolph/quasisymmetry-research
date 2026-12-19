# Arbitrary pairing zeros occur in full smooth angular fillings

**X312 • CLAIM, internally checked.** A control for [34](../../lean-pressure/statements/ZeroPairingJoin.md) in the [cost map](math_cost_map.md). The familiar poloidal example in [02](../../lean-pressure/statements/RegularAngularAction.md#witness) has a zero of the field at the omitted core. Here one can keep the core nonvanishing, all leaves varying in strength, and even nonzero pressure slope. [Symbolic sign checks](poloidal.py), [output](poloidal.txt).

**Statement.** There is $t_0>0$ such that for any smooth compactly supported $f$ on $\mathbb R$ with $f(0)\ne0$, and all sufficiently small $\epsilon>0$ depending on $f$, a rotating angular filling as in [41](../../lean-pressure/statements/AngularRigidity.md) exists with label $0<s<t_0$ and
$$
      B\cdot K=A(s)=\epsilon f(s),\qquad B\times K=\nabla s,\qquad
      p=p_0-s .
$$
Here $K$ is unit angular speed around the symmetry line. Reversing the orientation if necessary makes the pairing positive at the core. One may prescribe any relatively closed zero set in $(0,t_0)$ bounded away from zero. In particular there can be an interval, an accumulation of infinitely many components or a zero of any finite order. There is no assumption of analyticity in the label.

## 1. Construct the flux

Use cylindrical coordinates $\rho,\phi,z$ about the vertical axis and $K=\rho e_\phi$. Write
$$
 L=\partial_{\rho\rho}-\rho^{-1}\partial_\rho+\partial_{zz},\qquad
 \psi_0=(\rho^2-1)^2/12+\rho^2 z^2/6 .
$$
Then $L\psi_0=\rho^2$ and $\psi_0$ has a strict minimum at $(1,0)$ with Hessian $\operatorname{diag}(2/3,1/3)$. Fix a small closed disk $D$ about this point on which it is strictly convex, away from $\rho=0$. We want
$$
                 L\psi=\rho^2-A(\psi)A'(\psi) .                 \tag{1}
$$
This prescription allows $A$ to change sign or vanish to all orders.

Here is an elementary perturbation construction. In $\mathbb R^4\times\mathbb R$ use $\rho=|y|$, $z$ the last coordinate. For a function $w$ invariant in the first four angular variables one has $L(\rho^2 w)=\rho^2\Delta_5 w$. Take a smooth compact cutoff $\chi(\rho,z)$ equal to one near $D$ and supported away from $\rho=0$. For a continuous bounded invariant $w$ set
$$
 c(w)=\min_D(\psi_0+\rho^2 w),\qquad \psi_w=\psi_0+\rho^2 w-c(w).
$$
The minimum is Lipschitz in the sup norm with constant $\sup_D \rho^2$. Define
$$
 \mathcal T w=\mathcal N*
       \left(-\epsilon^2\chi\,\frac{(ff')(\psi_w)}{\rho^2}\right),
 \qquad
 \mathcal N(X)=-\frac{|X|^{-3}}{3|S^4|}.
$$
The radial derivative has flux one across every sphere, so $\Delta_5\mathcal N=\delta_0$. Convolution of this kernel or its first derivative against a continuous function supported in a fixed compact set has bounded sup norm controlled by the sup norm of that function. Indeed $|X|^{-3}$ and $|X|^{-4}$ are locally integrable in five dimensions and bounded outside the unit ball. The convolutions are continuous by local translation continuity. Thus $\mathcal T$ preserves bounded invariant functions and has Lipschitz constant $C_f\epsilon^2$ there. For small $\epsilon$ its fixed point has norm $O_f(\epsilon^2)$. Gain one derivative at a time by differentiating the kernel once and moving all other derivatives onto the compact source. This yields smoothness and $O_{f,k}(\epsilon^2)$ in every fixed $C^k$ norm. No parameter derivatives of the minimum are needed.

Now $\psi=\psi_w$ solves (1) on $D$, has minimum zero and tends to $\psi_0$ in every fixed $C^k(D)$. In particular the minimum is unique and interior, and the Hessian remains positive definite. The sublevel $\psi<t_0$ within $D$ for a sufficiently small fixed $t_0>0$ is a disk compactly contained up to its boundary in the interior of $D$. It has connected regular level circles about the minimum. Its revolution is an open solid torus, with the minimum giving the core $\Gamma$. The sublevels shrink as required. The choice of $t_0$ can be made using the unperturbed data since the perturbation can be made arbitrarily small for each fixed $f$.

## 2. Field, pressure and strength variation

Put $s=\psi$ off the minimum, $B=(K\times\nabla\psi+A(\psi)K)/\rho^2$. Then $\operatorname{div} B=0$, $B\times K=\nabla\psi$ and
$$
 \operatorname{curl} B=-A' B+\frac{L\psi+A A'}{\rho^2}\,K .
$$
Together with (1) this gives $(\operatorname{curl}B)\times B=-\nabla\psi$. The field is nonzero off the core by regularity of $\psi$, and on it by $f(0)\ne0$. It is tangent to the circular core with constant nonzero speed.

It remains important to check **all** nearby tori, uniformly as $\epsilon\to0$. Take the two straight diameters in the $\rho$ and $z$ directions through the actual minimum. On each use a signed coordinate $y_*=\pm\sqrt\psi$ with the sign of the ray. Dividing by the square of the original displacement gives a smooth positive function by the second derivative integral formula. The coordinate and inverse therefore exist on a fixed small interval and converge with their first two derivatives to those at $\epsilon=0$. On either diameter average the values at $y_*$ and $-y_*$ of
$$
             F=\frac{|\nabla\psi|^2+A(\psi)^2}{\rho^2}.
$$
Subtract the vertical average from the radial average. This difference is even, vanishes at zero and converges in $C^2$ to a function whose quadratic coefficient is $2(2/3-1/3)=2/3$. Indeed at the unperturbed minimum a ray of Hessian eigenvalue $h$ has $\psi=h x^2/2+O(x^3)$ and $F=h^2 x^2+O(x^3)$. Thus the second derivative of the difference stays strictly positive on a fixed interval after shrinking it once. Every torus $0<s<t_0$ has nonconstant strength, also on the zero set of $A$.

## 3. Angles and zero sets

In any oriented meridian parameter $\vartheta$ of period $2\pi$ and physical azimuth $\phi$, the joint coframe of [01](../../lean-pressure/statements/JointBoozerAtlas.md#setting) takes the form
$$
 b=A\,d\phi+\beta(\vartheta)d\vartheta,\qquad
 c=d\phi+\delta(\vartheta)d\vartheta .
$$
Here $c(K)=1$ follows from $B\times K=\nabla s$. Independence gives $\beta-A\delta$ of fixed nonzero sign. Choose the first angle by integrating this function, normalized to increment $2\pi$. Writing $\delta(\vartheta)d\vartheta=\tilde\delta(\theta)d\theta$ in this first angle $\theta$, take the second angle to be $\phi+\int_0^\theta(\tilde\delta-\langle\tilde\delta\rangle)\,d\theta'$. Then both forms have constant coefficients, $K$ is the second translation and the strength depends only on the first angle. Thus these are joint angular fillings, with the genuine oriented primitive generator up to sign.

For a prescribed closed set, take its closure in $\mathbb R$, which still misses zero, and choose a smooth nonnegative function vanishing precisely there on $[0,t_0)$. For instance cover the complement by a countable union of open bounded intervals with closure in that complement and sum positive smooth bumps on them, scaling the $j$th to have $C^j$ norm at most $2^{-j}$. Cut off outside a larger interval. For a single finite-order zero use the corresponding power with a cutoff. In the first construction $f$ can be taken flat on that closed set. In particular the magnetic azimuthal advance per meridional turn is $A$ times a smooth positive meridional integral on any compact regular band, up to orientation. It too may be flat or identically zero near a join.

This example forces any shortcut which simply excludes zeros by nesting, nonzero pressure slope, core nonvanishing, or curvature of the plane meridian to fail. As the entire field already rotates, it implies no necessity of the particular determinant argument in [X155](../X155/continuation.md).

From the repository root run

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/poloidal.py
~~~

