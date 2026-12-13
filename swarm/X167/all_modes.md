# Arbitrary small amplitudes and either pressure sign

**CLAIM, alternative nonlinear proof and strengthening.** The [closed-line construction](closed.md) and its [finite-winding version](winding.md) admit a common collar for a whole ball of summable input amplitudes. The core and an open interval of sheared QA pressure tori can be kept exactly fixed. Pressure can be taken **strictly decreasing outward on the whole active region** or strictly increasing there. On each choice of base, the solutions depend analytically in embedding coordinates on the amplitudes. The resulting physical fields have infinitely many independent variations even at a fixed nonsymmetric solution, after removing rigid motions and pressure shifts. The outer boundary is free to move.

The new point is to pay for the toroidal derivative with a shrinking strip in the second angle too. This allows a boundary condition for each sufficiently high harmonic at the outer end. There is then no comparison of the rates of different harmonics. Only the sign of the coefficient of $k^2$ in the squared rate matters.

## 1. Linear estimate in two angular strips

Use (1)–(7) of [closed.md](closed.md) and the notation $T_k,\nu_k,\omega_k$ there. Take the rotational reference, with $\bar\gamma^\alpha=0$, on an analytic collar about $s=0$. Use either the untwisted coordinate lattice or that of [winding §1](winding.md#1-magnetic-time-coordinates-with-a-twist), with harmonics $k$ in the corresponding subgroup $\Lambda=\mathbb Z$ or $m\mathbb Z$. Work in the indicated rotating frame. Assume $P(0)\ne0$ and replace (8) by
$$
 D=s^3 d(s),\qquad d(0)\ne0,\qquad
 \nu_k=O(s^2)\ \text{uniformly},\qquad
 \omega_k(0)=A_0+A_2 k^2,\qquad A_2/d(0)>0 .                \tag{1}
$$
Here $A_0,A_2$ are real. The coefficients in this section are evaluated at the reference.

Recall the forced equations for a fixed $k$,
$$
 y'=L_k y+G h+f,\qquad D h=\ell_k y+e .
 \tag{2}
$$
Set $p=3/2$ (an exponent), $\tau=-2/\sqrt s$, $N_k=1+|k|$. The matrix
$$
 M_k=\begin{pmatrix}0&N_k/d(0)\\ \omega_k(0)/N_k&0\end{pmatrix}
$$
has two real nonzero eigenvalues $\pm\lambda_k$ precisely on the set
$$
 \mathcal H=\{k\in\Lambda:\ (A_0+A_2 k^2)/d(0)>0\},\qquad
 \lambda_k=\sqrt{(A_0+A_2 k^2)/d(0)} .
$$
All but finitely many $k$ belong to $\mathcal H$, and there $\lambda_k\ge c N_k$ for a fixed $c>0$. The projectors $(I\pm M_k/\lambda_k)/2$ are uniformly bounded. On the finite complement $M_k^2$ is a nonpositive scalar times the identity, so $\|\exp(M_k t)\|\le C(1+|t|)$ there, including a possible zero eigenvalue.

Choose $0<\sigma<c/4$, an integer $M>3$, and on $0<s\le b_*$ put
$$
 W(s)=s^M e^{\sigma\tau},\qquad
 \rho(s)=\rho_+-K s\ge\rho_->0,\qquad
 W_k(s)=W(s)e^{-\rho(s)|k|}.
$$
Here $\rho_\pm$ are fixed within the available angular strip, $K$ will be large, and then $b_*$ small. For fixed $k$ use norms
$$
 \|z\|_0=\sum_l\sup_s\frac{e^{\rho(s)|l|}|z_l(s)|}{W_k(s)},\qquad
 \|z\|_1=\sum_l(N_k+|l|)\sup_s\frac{e^{\rho(s)|l|}|z_l(s)|}{W_k(s)} .
$$
The index $l$ is frequency in $t$. A scalar with no $t$ dependence has only $l=0$. Use $\|\cdot\|_*$ for the source version of $\|\cdot\|_0$ with $W W_k$ in the denominator. Coefficients are continuous at positive radii. Eventually sum all norms over $k$.

By [closed_convergence §1](closed_convergence.md#1-analytic-estimates-for-the-surface-maps), including the bounded maps averaging and taking the $t$ primitive of $a\partial_t z$, we have (18) there. In particular $\|L_k y\|_0\le C\|y\|_1$, and the scalar rows $\ell_k,T_k,T_k'+T_k L_k$ on $\|\cdot\|_0$ cost at most $C N_k,C N_k^2,C N_k^3$ respectively. These constants are independent of $K,b_*$ while $\rho_-\le\rho\le\rho_+$. For the second angle the strip weight is simply submultiplicative under convolution. Multiplication by a base coefficient, independent of the second angle in this frame, does not change $k$.

For integration $\mathcal V$ from 0 the simultaneous strip loss gives
$$
 \|\mathcal V z\|_1\le\delta\|z\|_0,\qquad
 \delta=K^{-1}+b_*^p/\sigma .                               \tag{3}
$$
Indeed the weighted kernel for input radius $u\le s$ is bounded by
$\exp[-(K(|k|+|l|)+\sigma/s^p)(s-u)]$. Integrating bounds the part with $|k|+|l|$ by $K^{-1}$ and the constant part by $b_*^p/\sigma$. Taking the supremum before the sum is essential. Thus for $h,f$ given, (2) with the first equation integrated from 0 has a unique solution with
$$
 N_k\|y\|_0\le\|y\|_1\le C\delta(\|h\|_0+\|f\|_0)
 \tag{4}
$$
by contraction when $\delta$ is small enough.

Use exactly (22) of [closed_convergence §2](closed_convergence.md#2-uniform-radial-estimates) for the scalar pair $x$, namely
$$
 \begin{split}
 h&=x_1+e/D,\\
 \dot x_1&=\frac{N_k}{d} x_2+
       \frac{\nu_k h+\ell_k f}{s^p d}-\frac{\dot D}{D}x_1,\\
 \dot x_2&=\frac{\omega_k}{N_k}h+
       \frac{(T_k'+T_k L_k)y+T_k f}{N_k}-p s^{p-1}x_2 ,
 \end{split}                                                 \tag{5}
$$
with dot denoting $s^p\partial_s$ and $y$ from (4). These equations imply $N_k s^p x_2=T_k y$ and then $D x_1=\ell_k y$ because the two differences successively have zero derivative and vanish at 0. Write the last two equations as $\dot x=M_k x+R$. Then
$$
 \|R\|_0\le C N_k\big((b_*^{1/2}+b_*+\delta)\|x\|_0
                                      +\|e\|_*+\|f\|_*\big).
 \tag{6}
$$
The term with $y$ costs $C N_k^2\|y\|_0$, hence at most $C N_k\delta(\|h\|_0+\|f\|_0)$. The changes in $1/d$ and $\omega_k/N_k^2$ cost $O(b_*)$ by smooth base coefficients. Also $\nu_k/s^p,\dot D/D=O(s^{1/2})$ and $W/s^3,W/s^p$ are bounded. These facts prove (6) with a constant independent of $K,b_*$ for small $\delta$.

We invert the principal system at *every* $k$ with gain $C/N_k$. Indeed
$$
 \sigma\le\partial_\tau\log W_k=\sigma+M s^{p-1}+K |k|s^p
                       \le(c/2)N_k
 \tag{7}
$$
after shrinking $b_*$ for fixed $K$. Write $\tau_b=\tau(b_*)$. At $k\in\mathcal H$ integrate the negative projection forward from $-\infty$ and the positive projection backward from $\tau_b$. For example the backward integral of $z_+$ is
$$
 -\int_\tau^{\tau_b} e^{\lambda_k(\tau-v)} z_+(v)\,dv .
$$
Its weighted kernel is bounded by $e^{-\lambda_k(v-\tau)/2}$ by (7). The forward integral has a still smaller bound at the same time separation. For $k\notin\mathcal H$ integrate both components forward, using $C(1+\tau-v)e^{-\sigma(\tau-v)}$ for $v\le\tau$. There are finitely many such $N_k$, giving the asserted bound after increasing the constant.

On $\mathcal H$ prescribe arbitrary endpoint data in the positive eigenspace by adding
$$
 W_k(b_*)\,a_k\,e^{\lambda_k(\tau-\tau_b)}\,v_k^+ ,
$$
where $v_k^+$ is a real unit eigenvector chosen the same for opposite $k$. This term has norm at most $|a_k|$ by (7). Here the input sequence $(a_k)_{k\in\mathcal H}$ is independent of the two constants in (1), which only specify the fixed matrix. Choose $K$ sufficiently large, then $b_*$ sufficiently small for (3)–(7). The principal inverse applied to (6) gives a contraction in $x$, and then
$$
 \|y\|_1+\|h\|_0+\|x\|_0\le C(|a_k|+\|e\|_*+\|f\|_*) ,
 \tag{8}
$$
with zero input on the finite complement. All constants are independent of the set of excited modes. There has been no summation over perturbation degree.

## 2. Nonlinear equation and physical injectivity

Sum (8) in $k$. For $Y=X-X_0$ and $h=H-H_0$ use the sum of $\|Y\|_1+\|h\|_0$ as the solution norm. The nonlinear remainders $f,e$ in (2) are analytic from a neighbourhood of zero in that norm to the summed $\|\cdot\|_*$ source norm and have zero constant and linear terms. Indeed $Y$ and both first angular derivatives, and $h$ undifferentiated, carry the weight $W$. Two factors supply $W^2$ and all additional factors stay bounded. The angular convolutions, means, inverse metric, normal and primitive estimates are exactly those of [closed_convergence §1](closed_convergence.md#1-analytic-estimates-for-the-surface-maps), with the extra strip factor for the other angle. In particular the only differentiated normal occurs under an average or a primitive acting in $t$. The summation and radial supremum define complete spaces, and the multilinear bounds apply with the supremum inside both sums.

Apply the linear solution map to the inputs and these remainders. On a sufficiently small ball this is a contraction for all small $\sum |a_k|$. It is analytic in these inputs by the analytic implicit function theorem, since the derivative of the nonlinear remainder is zero at the origin. Conjugate inputs $a_{-k}=\overline{a_k}$ give real solutions. Equations (2) and (5) give exactly the two original surface equations. The absolute bounds in positive strips yield all angular derivatives in smaller strips. As in [closed_convergence §3](closed_convergence.md#3-nonlinear-summation-and-smooth-matching), $D(X)$ remains bounded away from zero by a positive multiple of $s^3$ at $s>0$. Successively differentiating $H=E/D$ and the evolution equation loses at most fixed powers of $s^{-1}$ at each order in the difference from the reference. Every such difference is flat by $W$, uniformly on a smaller input ball. We thus obtain smooth fields including the join, with analytic input dependence of the embedding in each fixed differentiability norm. The determinant, embedding, force and constraint arguments in [closed §§1,3](closed.md) apply.

We verify that the endpoint data are detectable even on a **germ** of the physical field. First, if two embedding solutions agree on an initial interval, they agree to the endpoint. On compact positive radial intervals substitute $H=E/D$ in the evolution. For two solutions the difference of the right sides has angular Fourier norm at radius $\rho'$ bounded by $C/(\rho-\rho')$ times the difference of the embeddings at radius $\rho$, for $\rho_- /2\le\rho'<\rho\le\rho_-$. This follows from the same analytic maps, one first derivative loss and the lower bound for $D$. The latter is uniform along segments in the chosen small ball on each such compact interval. Iterating the integral equation $j$ times with equal strip losses bounds the difference from zero initial data by $(C' j|\Delta s|)^j/j!$ times its uniform larger-strip bound. This tends to zero on a sufficiently short step. Continuing gives equality, also of $H$ by the quotient. The positive projections in (5) at $\tau_b$ then give identical input sequences. The same uniqueness estimate applies to the linearization at any member of the family.

Second, if the physical fields agree on a neighbourhood of the joining leaf, pressure agrees there by force balance and the common inner solution. Since $P\ne0$, the physical label $s$ is the same. The change between the two embeddings preserves $s$ and $b(s)\partial_t$. On a lift from the identity it has the form
$$
 (s,t,\alpha)\longmapsto (s,t+u(s,\alpha),v(s,\alpha)).
$$
It also transports $\partial_s-\gamma^i\partial_i$, the lift of the common $\nabla s/|\nabla s|^2$, to the corresponding field for the second embedding. Averaging this equality in $t$ gives $u_s=v_s=0$, since the two mean shifts coincide and their $\alpha$ components vanish. This calculation is valid on the twisted lattice because the shift coefficients are $2\pi$-periodic in $t$. The map is the identity at the join, hence throughout the smaller interval. The previous paragraph proves injectivity. For zero physical field variation the same reasoning at first order gives a tangential relabeling independent of $t$, with components of zero $s$ derivative and zero initial data. Thus the differential of the data-to-field map is injective too. Here one can always restrict to a common compact subcollar about the join before comparing the fields.

Rotating the physical solution by an angle $\chi$ around the cylindrical axis and simultaneously shifting the label $\alpha$ by $-\chi$ preserves the reference coordinates and acts on the data by $a_k\mapsto e^{-ik\chi}a_k$. This follows from the equivariance of the surface equations and uniqueness of the small fixed point with the specified projections. A nonzero input in any nonzero harmonic therefore excludes rotational invariance on every initial interval. Other continuous symmetries are excluded by the common rotational pressure interval as in [closed §3](closed.md#3-from-the-linearization-to-exact-loss-of-symmetry).

For an explicit family modulo rigid motions choose $k_*>0$ in $\mathcal H$, use harmonics in $k_*\mathbb Z$ only, and fix $a_{k_*}$ real positive and small. Vary the remaining positive harmonics in a small $\ell^1$ ball, imposing reality as above. The base with only the fixed pair excited is already nonsymmetric. Any infinitesimal rigid motion accounting for a variation must commute with the common inner field and is an axial rotation, hence changes the phase of the fixed pair unless zero. Consequently arbitrarily many independent variations survive at this single nonsymmetric member. Pressure shifts are fixed by the common vacuum value. For finite rigid motions in the filled examples below, the vacuum is exactly the open constant-pressure region, so that value fixes any pressure shift. A common active rotational leaf must map to itself by strict monotonicity. Its unique rotation axis and area centroid are preserved. The vacuum azimuthal field sets the orientation of azimuth, and the nonzero meridional circulation on the active leaf excludes reflection reversing its meridian orientation. Thus only axial rotations remain. Those fixing the prescribed pair fix all its multiples. This proves distinctness too. No manifold topology for the image in the space of all fields is asserted.

## 3. Realization with decreasing pressure and finite winding

For increasing pressure the data of [filling.md](filling.md) already satisfy (1), as do those of [winding.md](winding.md) for small positive rational advance. For decreasing pressure use the same polygonal construction, changing the right side of the rectangle to $\rho=9$ and the notch tips to $\rho=a$ near 6. The limiting moments are
$$
 F_j=\tfrac12(3+9^j-2a^j),\qquad
 F_1(6)=0,\quad F_1'(6)=-1,\quad F_3(6)=150>0 .
$$
Symmetric smoothing and adjustment work exactly as in [filling §1](filling.md#1-target-data-at-the-join). At zero thickness and zero advance $u=1$, so $D_E'=0$ now requires
$$
 P_0=-\oint\rho\kappa^2\,\frac{d\ell}{2\pi}\bigg/F_3<0 .
$$
Use $P_1,P_2$ to give $D_E''=0$, $D_E'''=+1$, possible because their successive coefficients are $4F_3$. Thus $d(0)=b^2/6>0$. Equation (11) of [rates.md](rates.md#3-the-second-scalar-coefficient) gives
$$
 A_2=-\frac{P_0}{b^3}\overline{\rho^{-2}(\xi-\xi_*)^2}>0
$$
by the change of curvature sign. There is no condition on the coefficient at $k=0$.

In the thin layer replace $p_r$ by
$$
 -(1-\chi(v)) f(v)^2+\chi(v)\big(P_0+P_1(r-\epsilon)+P_2(r-\epsilon)^2/2\big).
$$
The only change at zero is the smooth quotient $p_r/f^2=-1$ there. The layer estimates in [filling §§2–4](filling.md#2-a-transition-from-a-vacuum-core) and [winding §3](winding.md#3-filling-the-twisted-reference) are unchanged. The four-parameter implicit function theorem now imposes the first three zero jets and third derivative $+1$ on $\mathcal D=D/b^2$. The signs $d(0)>0,A_2>0$ persist by [winding (5)](winding.md#2-why-the-scalar-coefficients-persist) for small thickness and small positive rational advance. Pressure decreases strictly throughout the active band and departing collar. An additive constant makes it positive on a compact subsolid if desired. The regular flux label, vacuum core, positive toroidal field, nonconstant angular QA strength and nonzero shear on the selected interval are as in [winding §4](winding.md#4-the-actual-branch-and-its-global-winding). Use the regular label increasing outward, with pressure a decreasing profile of it in the active region.

**Local reverse direction.** There is also a local branch losing rotation *inward* across the joining torus. Reverse just the prescribed sign of $\mathcal D'''$ for the chosen pressure sign and integrate in $r=-s>0$, keeping $H$ defined for the original orientation. In (2) the new regular maps are $-L_k,-G$, the row $\ell_k$ stays the same, $\nu_k$ changes sign and $T_k$ changes sign, so $\omega_k$ is unchanged. The cubic coefficient in the new radial variable again has the required sign. This gives a nonsymmetric inner subcollar matched to a rotational outer one. The reverse-direction argument is local, since its nonsymmetric end would still need an inward extension to the axis.
