# How late can a fixed equilibrium first break the target symmetry?

**X166 CLAIM, internally checked.** This deduction uses the reviewed finite-order and moment results of R22. It does not assume exact QS on *any* torus. The new issue is passing from a Taylor polynomial of the strength to the hypotheses on the radial covariant component. In particular a rational transform at the axis need not persist on an interval. [Exact identity checks](check.txt) cover the last shear change below, not the whole deduction.

## Statement

Take a smooth nonvanishing solenoidal field in Euclidean space, $(\operatorname{curl}\mathbf B)\times\mathbf B=\nabla p$, in a tube of regular nested compact magnetic tori about an embedded closed magnetic axis, with pressure constant on each torus. Assume a **smooth regular Cartesian Boozer disk** through the axis, as in [X152](../X152/axis.md#L38), with smooth flux profiles. Here $2\pi\psi$ is toroidal flux, $r=\sqrt{2\psi}$ and the disk variables are $(r\cos\vartheta_B,r\sin\vartheta_B,\varphi_B)$. Orient the longitude with the field and use the preferred homology marking. A smooth definite axis label suffices, as explained below. No such disk is presumed for an arbitrary singular filling.

Let $b=|\mathbf B|$, $(1,N)$ be the target and $K=N\partial_{\vartheta_B}+\partial_{\varphi_B}$. Let
$$
 U(r)=\frac{K(1/b)}{\|1/b\|_2},\qquad E(r)=\|U(r)\|_2 ,
$$
using normalized flat Boozer angular measure on each torus. Thus $E$ is the square root of one summand in the undivided Landreman–Paul objective, by [the surface identity](diagnostics.md#1-what-the-two-term-objective-measures). Put $w_0=\iota(0)-N$.

**If $E(r)=o(r^d)$, the axis is circular, $N=0$ and the first-order cross section has constant tilt in the Frenet frame**, with the following choices of $d$.

| Case | Sufficient $d$ |
|---|---:|
| $w_0=0$ | 3 |
| $w_0\ne0$ and $p_\psi(0)=0$, including all force-free fields and vacuum | 4 |
| $m w_0\notin\mathbb Z$ for $m=1,2,3$ | 4 |
| All remaining $w_0\ne0$ | 5 |

Moreover, in [X162's normalized units](../X162/disk.md#1-the-equations-in-one-gauge) with $\mathcal L=2\pi g$, $n=w_0/g$, curvature $k$, tilt $\sigma$ and $I=I_2r^2+O(r^4)$, the conclusion requires
$$
 2 I_2=n\big(k^{-2}+k^2(1+\sigma^2)\big).
 \tag{C}
$$
In particular **any vacuum disk with $w_0\ne0$ must break the symmetry at or before degree four** since $I=0$ by Stokes. The same conclusion holds for a noncircular axis or QH target in the fourth-order cases. For any excluded case there is a *fixed* off-line Fourier coefficient of $b$ with first nonzero degree $j\le d$, and $E(r)=c r^j+O(r^{j+1})$, $c>0$, with the same first degree. Here $j=0$ is possible. Squaring doubles the power. These are upper bounds on orders of vanishing, with no asserted sharpness or common value of $c$.

The conclusions are necessary conditions on low derivatives. Finite agreement gives no spatial symmetry of the field away from the axis. The [example below](#6-an-exact-family-with-arbitrarily-late-breaking) illustrates the exception.

## 1. Disk and leading geometry

The disk may be assumed directly. To obtain it from a smooth definite first integral $s$ of the given tori, apply [Burby, Duignan & Meiss, Thm. 2.2 and (7)](https://arxiv.org/pdf/2103.02888#page=6) with volume $b^2dV$, $Y=\mathbf B/b^2$ and partner $Z=\mathbf B\times\nabla s/b^2$. Both are solenoidal for that volume since $\operatorname{curl}\mathbf B$ is tangent to the leaves. Also $b^2 Z\times Y=\nabla s$, so they commute by Cartan's formula. The elliptic normal form makes the two surface directions constant in the angles at fixed radius, with volume density radial (also from their cross product and the normal form). The magnetic one-form on the torus is dual to them with values $1,0$, giving the joint Boozer convention. The toroidal flux derivative in disk area is nonzero at the axis since $Y$ is nonzero there. A smooth radial rescaling and an integer twist of the disk fix the flux and marking. This use of the Hamada theorem for the rescaled pair, also in [X162's review](../X162/REVIEW.md#L57), works when $p$ itself is constant.

Set $\chi=\vartheta_B-N\varphi_B$, $z=(u,v)=r(\cos\chi,\sin\chi)$, $q=z\cdot z=r^2$. Since $N$ is an integer this is a smooth change of disk. In these coordinates $K$ differentiates the longitude at fixed $z$. Smooth Taylor expansion, uniform on the compact angles, shows that $E=o(r^d)$ is equivalent to longitudinal independence of every homogeneous coefficient of $1/b$ through degree $d$. Inversion gives the same statement for $b$. Conversely a first nonzero coefficient of the derivative has positive angular norm. Fourier uniqueness and the invertible constant leading term when $j>0$ give the spectral assertion. Flux translations of either origin preserve the order.

In particular axial strength is constant. Normalize it to 1. Since $dp=0$ on the axis, force balance gives $\nabla b=k N_f$ there wherever the curvature $k$ is positive and $N_f$ is the Frenet normal. A closed axis bends somewhere. The linear term in disk coordinates, independent of longitude, must therefore be nonzero everywhere. This implies $k>0$ throughout. Rotate and change units as in X162 so that $b=1+u+O(r^2)$. The Boozer longitude is proportional to arclength on the axis by the covariant pairing. Write $l=g\varphi_B$, $D=\partial_l$, $R=\partial_\chi$, $\omega=(\iota-N)/g=n+j_2q+j_4q^2+\cdots$. With $X$ the position map and $S=\det(X_u,X_v,X_l)$, one has
$$
 \mathbf B=(D+\omega R)X/S,\quad
 \mathbf B^\flat=G\,dl+I\,d\chi+\beta\,d\psi,\quad
 S=(G+\omega I)/b^2,\quad G(0)=1,\quad I(0)=0 .
$$
Here $G$ is the helical coefficient per unit $l$. Smoothness of $\beta$ follows by division as in [X162 §1](../X162/disk.md#L17). The first displacement in the normal and binormal directions and the curl pairing are
$$
 X_1=(u/k,\ k(\sigma u+v),\ 0),\qquad
 2\tau+k^2D\sigma+n\big(k^{-2}+k^2(1+\sigma^2)\big)=2I_2 .
 \tag{1}
$$
These use only the leading terms and no division by $n$.

Once $k,\tau,\sigma$ are constant, the constant vector $\tau T_f+k L_f$ pairs with the displacement around the orbit to give $\tau\mathcal L=0$. Here $T_f,L_f$ are tangent and binormal. Hence a circle and (C). At fixed $z\ne0$ the loop in $l$ has linking $N$ with the axis. By (1) for a circle with constant tilt, its first normal displacement is a fixed nonzero vector in the rotating Frenet frame. The loop is homotopic off the core to this displaced circle for small $r$, by the uniform $O(r^2)$ error. Its linking is zero. This argument needs only the first spatial term.

## 2. What finite symmetry does to transport

Suppose first $n\ne0$. Without assuming QS, the exact force equation and its torus mean give
$$
 (D+\omega R)\beta=G_\psi+\omega I_\psi+p_\psi S
                     =p_\psi(S-\overline S),
 \tag{2}
$$
with a flat **two-angle** mean. Center $\beta$ in that mean and set the cubic $v^3$ coefficient of $b$ to zero by the two smooth flux translations of [X162 §1](../X162/disk.md#L27). They preserve longitudinal independence through degree $d$. Let $S_*$ be the longitude average of $S$ at fixed $z$, and put
$$
 H=\beta-\frac{p_\psi}{\omega} R^{-1}(S_*-\overline S),\qquad
 (D+\omega R)H=p_\psi(S-S_*).
 \tag{3}
$$
The centered primitive $R^{-1}$ is smooth on the disk by integration against the circle action. The right side vanishes through $d$, or through $d+2$ if $p_\psi(0)=0$. Denote that order by $b_*$. Through the required degrees the subtracted term is exactly the particular term of the reviewed hierarchy.

For every fixed Fourier mode $e^{i(m\chi+h\varphi_B)}$ of $H$, the multiplier is $i(m\omega+h/g)$. A leading nonzero Taylor term of degree $j\le b_*$ thus needs $m w_0+h=0$. The constant mode is removed and $1\le |m|\le j$ with the parity of $j$. If $j+2\le b_*$ the same coefficient forces $j_2=0$. In particular through $b_*$ only resonant indices can occur and each homogeneous addition has the paired phases of [X162 (2)](../X162/disk.md#L39). This conclusion is only about jets. Inferring a rational interval here would be unjustified.

The equations used from [X162 §3](../X162/disk.md#L47) through shape degree $a$ read $b$ through degree $a$ and $\beta$ through $a-1$. Indeed one solves the radial and longitudinal pairings through $a$ and the determinant through $a-1$. The remaining homogeneous curl has degree $a-1$ in the Cartesian covector and eliminates the next tangent gradient. Equivalently its undifferentiated covector has degree $a$, and the Euler and angular pairings used in this last test have degree $a+1$. No non-QS term of $b$ at degree $a+1$ enters. In particular P5 ($a=4$) sees $j_2$ but not $j_4$, P6 ($a=5$) sees both. P5 can use a constant-transform test whenever $j_2=0$, even when only the tested jets agree with that specialization. All identities are in arclength with one choice of profiles.

## 3. Fourth order and the first cases at fifth order

* For $m w_0\notin\mathbb Z$ at $m=1,2,3$, the first three degrees of $H$ vanish. The particular P5 test retains arbitrary shear. [X151, §§1, 5, 7](../X151/REVIEW.md#L45) says moving curvature would have $k^2=A+\sqrt{A^2-1}\cos(2\nu(l-l_0))$ with $A>1$, $n/\nu=1$ or 2. Periodicity over $2\pi g$ forces $2w_0\in\mathbb Z$, impossible. Constant curvature gives constant tilt and torsion already at P5.
* If $p_\psi(0)=0$, any first addition of degree $j\le3$ forces $j_2=0$ since $b_*\ge6$. Thus the [X164 P5 classification and closure test](../X164/REVIEW.md#L24) applies with or without additions. No moving geometry closes. On the remaining branch the leading data are constant.
* In general with $d=5$, a first addition of degree $1,2,3$ also forces $j_2=0$. [X164](../X164/REVIEW.md#L24) excludes the first case at P5, using [X161](../X161/theorem.md) among its inputs. [X158, verdict 3](../X158/REVIEW.md#L688) excludes the cubic-first case on a closed axis at P5. With no addition through three, [X151, §§1, 6](../X151/REVIEW.md#L13) covers P6 even with arbitrary shear and both quartic harmonics. This leaves only a quadratic first addition.

## 4. Eliminating the last shear coefficient on the matched geometry

With a quadratic first addition and $d=5$, (3) gives $j_2=0$ but need not give $j_4=0$. [X159](../X159/REVIEW.md#L9) tests zero transform derivatives. To bridge the gap, [X164's P5 result](../X164/level5.md#bounded-type-with-a-second-pair) first puts us on the [matched conic](../X164/controls.md#the-two-tests-on-one-conic). Write
$$
 L=k^2,\quad c=L-A,\quad h=L\sigma,\qquad
 h^2=2AL-L^2-1,\quad Dh=-2nc,\quad Dc=2nh,\quad A>1 .
$$
The same identities work for signed $n$. Put $Jz=(-v,u)$ and $Q=h(u^2-v^2)+2cuv$. Then $(D+nR)Q=0$. The metric of $X_1$ and one product with it are
$$
 M_1=X_{1,z}^{\,t}X_{1,z}=\begin{pmatrix}A-c&h\\ h&A+c\end{pmatrix},
 \qquad M_1 Jz=A Jz+\tfrac12\nabla_z Q.
$$

Change $j_4$ by $\delta=-j_4$, change $I_6$ by $A\delta$ (coefficient of $q^3$), add $-2\delta qQ$ to $H_4$ and reset the longitudinal profile by the mean of (2). This is a change of **test data** only. The new quartic is allowed because $2w_0$ is integral and $Q$ has angular index two. The changes to $G$ and $G+\omega I$ begin at degree six. Indeed the change to the coefficient of $q^3$ in $G$ is $-n A\delta-\delta I_2/3$ by the mean equation. The particular $\beta$ through degree four is unchanged since its centered source starts at degree one. The transport of $H$ through four is unchanged as well.

The direct change of $W=(D+\omega R)X$ begins with $\delta q^2 RX_1$ in degree five, perpendicular to the axis. Thus neither the longitudinal test through five nor the Euler test through five nor the determinant through four changes at fixed $X$ through five. In the two degree-five covariant components
$$
 P=X_z^t W-S\{\beta z+(I/q)Jz\}
$$
the complete change is
$$
 \delta q^2 M_1 Jz-A\delta q^2Jz+2\delta qQ z
 =\tfrac{\delta}{2}\nabla_z(q^2Q).
$$
It is an exact gradient, killed by the terminal curl. Equivalently the unused sixth-degree tangent displacement can absorb it. This proves that all ten necessary identities would hold with zero transform jets, the **same active quadratic pair**, and an allowed new fourth-degree pair. This contradicts X159. [Symbolic verification](check.py) checks both components, transport, curl, the Euler projection and the mean change.

## 5. Resonance at the axis

Suppose $n=0$ and $E=o(r^3)$. No division by $\omega$ is needed. Equation (2) at degree one has left side $D\beta_1$ and right side $-2p_\psi(0)u$. Integrating in $l$ forces $p_\psi(0)=0$. Thus $dp=O_3$, where $O_j$ denotes vanishing in transverse degrees below $j$. Also $T\lambda=O_3$ for $T=\mathbf B/b$ and $\lambda=\operatorname{curl}\mathbf B\cdot\mathbf B/b^2$, by taking the divergence of $\operatorname{curl}\mathbf B=\lambda\mathbf B+\mathbf B\times\nabla p/b^2$.

Here $K=g\partial_l$ is smooth and $\nabla\Psi=\mathbf B\times K$ with $\Psi_\psi=\iota-N=O(\psi)$, so $\Psi-\Psi_0=O_4$. Put $f=\log b$, $A=\mathbf B\cdot K$. The identity
$$
 A\,T f=bK f-(T\times\nabla f)\cdot\nabla\Psi
$$
and $K f=O_4$ give $T f=O_3$ and its cubic exactly as in [X156 (7)](../X156/moments.md#L172). The transverse linear magnetic return is identity since $d\chi/dl=O(r^2)$. These are the inputs used in [X156's two moment derivation](../X156/moments.md#geometric-inputs-and-conventions). Specifically the frame and trace through (6) only require $dp,T f,T\lambda=O_3$ and the linear return. The only use there of exact strength invariance in evaluating the moments is to obtain the cubic of $T f$ from the conserved quartic of $\Psi$, which the displayed identity still gives. Both mean corrections are retained. Hence [X156's periodic theorem](../X156/REVIEW.md#L38) gives constant $k$ and $\tau=\lambda/2$ constant on the core. Closure sets $\tau=0$, and the integral of (1) then gives $I_2=0$ and $D\sigma=0$. This finishes the deduction in every case.

## 6. An exact family with arbitrarily late breaking

**X166 CLAIM, internally checked.** This illustrates why the circular, zero-transform QA exception and the distinction between an excluded zero and a positive infimum matter. It specializes the [reversible harmonic construction](../../OPEN_QUESTIONS.md#3-how-large-is-the-space-of-equilibria-without-imposing-quasisymmetry). It is deliberately a poor model of a stellarator with substantial vacuum transform.

Use cylindrical $(R,\phi,Z)$ about the vertical axis and a tube about $R=1,Z=0$. For any integer $k\ge3$ define
$$
 P(R)=((R^2-1)/2)^k,\qquad L=\partial_R^2+(3/R)\partial_R,\qquad
 H=R\sum_{j=0}^k \frac{(-1)^j Z^{2j}}{(2j)!} L^jP,\qquad
 \mathbf B=\nabla(\phi+\epsilon H\sin\phi).
$$
Since $L$ lowers degree in $R^2$, the series terminates. The cylindrical Laplacian on azimuthal order one applied to $R f$ gives $R(L+\partial_Z^2)f$. The field is single-valued, solenoidal and curl free. In $x=R-1,y=Z$ the leading term of $H$ is $\Re(x+iy)^k$, from the top derivative in each term. [Checks for $3\le k\le12$](check.txt) supplement this proof.

Fix a small positive section radius and take $0<|\epsilon|$ sufficiently small. The field has positive angular speed on a fixed larger tube. Reflection $\phi\mapsto-\phi$ reverses the field. The flow from $\pi$ to $2\pi$ undoes that from 0 to $\pi$, since both sections are fixed pointwise by reflection. The return is identity. Advect circles $x^2+y^2=\rho^2$ of the initial section to obtain a smooth nested filling with definite label. The center stays fixed and the preferred $\iota=0$ by continuity from $\epsilon=0$ (the integer winding cannot jump). Strength varies on each small torus by the linear term $-x$ on the section. There is no rotation symmetry of the field. The perturbing potential is a Cartesian polynomial, and the singular line of $\nabla\phi$ must be preserved by any such symmetry by analytic continuation off the two lines. Continuous rotations preserving that line are about it, and the perturbation breaks those. The singular line also rules out transverse translations, and the polynomial's nonconstant $Z$ dependence rules out vertical translations and screws (a full screw turn would translate).

Here $I=0,G_{\rm Boozer}=1$ by circulation, and $\varphi_B=\phi+\epsilon H\sin\phi$ up to a flux origin. Thus $K=\partial_{\varphi_B}=\mathbf B/b^2$ for QA. Differentiate $1/b=R+O_k$ in this direction. Its azimuthal derivative is $O_k$, and the transverse velocity is of order $k-1$. Therefore
$$
 K(1/b)=\epsilon k\sin\phi\,\Re(x+iy)^{k-1}+O_k .
$$
At leading order $\rho=r$ since the section flux density at the center is one. The section angle is uniform to leading order in flux area, and the transverse displacement over a turn is $O(\rho^{k-1})$. Equivalently use the coarea flux average, whose density in the initial polar angle and $\phi$ tends to constant. It follows that
$$
 E(r)=|\epsilon|k\,r^{k-1}/2+O(r^k).
$$
The first degree can be arbitrarily high. Also, at fixed $k$ and fixed small tube size this family has $E\to0$ uniformly as $\epsilon\to0$ because $\mathbf B\cdot\nabla(1/b)/b^2\to0$ uniformly. Each nonzero member breaks rotation. This refutes a common strictly positive QA gap under mere absence of symmetry. It does **not** refute a gap with transform bounded away from zero or a quantitative distance from rotation.

## Reproduction

From the repository root run

~~~sh
SW_THREADS=1 swarm/sw run X166 swarm/X166/check.py
~~~

[Transcript](check.txt). The program uses exact SymPy operations. The proof above, the order transfer from the prior reviews and the example at general $k$ require mathematical review.

