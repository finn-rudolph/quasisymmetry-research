# Continuing a rotation through a purely poloidal regular torus

**CLAIM, internally checked.** This file and its two lemmas in [determinant.md](determinant.md) and [geometry.md](geometry.md) form one proof. The starting angular equations and the result on magnetic-time analyticity are from [S6](../../rounds/R22/strategy/strategy.tex#L55) with [Q5 §5d](../../rounds/R22/strategy/REVIEW.md#L129).

## Statement and strategy

Use the hypotheses of [the brief](BRIEF.md). On a regular torus with $A=B\cdot K=0$, suppose $K$ agrees with a fixed Euclidean rotation generator $R$ of least period $2\pi$ on a shell abutting the torus from one side. Then $K=R$ on a whole collar of the torus. In particular there is no first frontier at such a torus. No condition on the other zeros of $A$ or on the pressure derivative is needed.

In fact it suffices to have **infinite-order agreement along the one torus**, as is automatic with a known side. We prove the result in this form. [one_leaf.md](one_leaf.md) gives a separate reduction from one torus of revolution carrying meridional field lines and, more generally, from a torus and strength invariant under the same rotations.

Here $w\ne0$ in the angular equations. Use the local primitive $\Psi$ with $\nabla\Psi=B\times K$, and write $p=\mathcal P(\Psi)$, $A=A(\Psi)$. The hypotheses give a free $2\pi$ action, and
$$
 K\Psi=0,\quad [K,B]=0,\quad \operatorname{div} K=0,\quad
 (\mathcal L_K g_{\rm Eucl})(B,\cdot)=-h\,d\Psi,\qquad Bh=0.
$$
These suffice for the departure estimates below. We use force balance in jets along the join and magnetic-time analyticity there to control the coefficients.

Write $v=K-R$. Replacing coefficients in the strain equations for $v$ by a rotational reference determined by the solution itself costs **quadratic errors**. The [pilot](brief/pilot.md) controls individual azimuthal modes on a poloidal reference. Here the new points are

* to keep arbitrary toroidal field in the reference, and include $h$ even when the magnetic return changes,
* to derive a polynomial in the azimuthal derivative that annihilates the linearized unknowns, with a leading coefficient of locally finite order at the join,
* to use that finite order in a small displacement estimate, paying a small power of the departure to control **all** high modes at once.

The polynomial can vanish for some large frequencies at some points. The proof will not need uniform invertibility there.

## 1. The rotational reference and the error size

The joining torus is invariant under $R$ by continuity. It avoids the axis of rotation by freeness and is the rotation of a simple closed plane meridian. Indeed its intersection with a meridional half-plane is transverse to the azimuthal direction and parametrizes the connected quotient. Take cylindrical coordinates $(\rho,\phi,Z)$ adapted to $R=\partial_\phi$, and use $D=\partial_\phi$ on scalar components. Let $\psi_0$ be the joining value. On a fixed small rotation-invariant collar define
$$
 \psi(x)=\frac{1}{2\pi}\int_0^{2\pi}\Psi(\operatorname{Rot}_u x)\,du,
 \qquad B_* = \frac{R\times\nabla\psi + A(\psi)R}{\rho^2}.
$$
The collar exists by compactness. Since $D\Psi=-(K-R)\Psi$ is flat on the join, angular integration shows $\psi-\Psi$ is flat there as well. The formula $B=(K\times\nabla\Psi+A(\Psi)K)/|K|^2$ implies the same for $B_*-B$. Shrink so $d\psi\ne0$. We use complete nearby level tori of $\psi$ and take $x_1=\pm(\psi-\psi_0)$ positive on the side under study. The reference is solenoidal. Its force equation with $\mathcal P(\psi)$ holds to all orders at the join, which is all we will need of this equation.

Set $D_\epsilon=\{0\le x_1\le\epsilon\}$ in the collar and $F_\epsilon=\sup_{D_\epsilon}|v|$. Suppose for contradiction $F=F_\epsilon>0$ for arbitrarily small $\epsilon$. We have $F=O(\epsilon^j)$ for every fixed $j$ by flatness. For any fixed number of derivatives $j$ and any $\tau>0$,
$$
 \|v\|_{C^j(D_\epsilon)}\le C_{j,\tau} F^{1-\tau}.                 \tag{1}
$$
Take fixed product charts in $x_1$ and the angles. For a point of $D_\epsilon$, interpolate its Taylor polynomial of degree $m-1$ on a grid of mesh $F^{1/m}$, using bounded derivatives of order $m$. Since $F^{1/m}=o(\epsilon)$ for fixed $m$, one can take the grid in the direction with more available length in the first coordinate, including at either boundary. The remainder at the grid is $O_m(F)$ and a derivative of order $j<m$ is bounded by $C_m F^{1-j/m}$. This proves (1) by taking $m$ sufficiently large.

Below a negligible error $\mathcal E$ denotes a smooth function with
$$
 \|\mathcal E\|_{C^j(D_\epsilon)}\le C_{j,\tau}F^{2-\tau}           \tag{2}
$$
for every fixed $j$ and $\tau>0$. Such errors can be differentiated a fixed number of times. A product of two quantities obeying (1) is negligible. Since $D\Psi=-v\cdot\nabla\Psi$, angular integration bounds $\Psi-\psi$ as in (1), also after any fixed number of derivatives. This follows by commuting the average with cylindrical coordinate derivatives. The exact formula $B=(K\times\nabla\Psi+A(\Psi)K)/|K|^2$ gives the same estimates for $B-B_*$. The strain equation contracted against $\nabla\Psi$ gives (1) for $h$, using $\mathcal L_R g_{\rm Eucl}=0$. Consequently
$$
 \operatorname{div}v=0,\qquad
 (\mathcal L_v g_{\rm Eucl})(B_*,\cdot)=-h\,d\psi+\mathcal E,
 \qquad B_* h=\mathcal E.                                          \tag{3}
$$
There is no need to average an equation for the current.

**Zero mode.** Let $x\in D_\epsilon$ and $x_u$ be its $K$ orbit. For $0\le u\le 2\pi$ the distance of $x_u$ from $\operatorname{Rot}_u x$ is $O(F)$ by comparison of the two flows, using bounded derivatives on a fixed collar and $|v(\operatorname{Rot}_u x)|\le F$. Periodicity gives
$$
 0=\int_0^{2\pi} (\operatorname{Rot}_{-u})_*v(x_u)\,du.
$$
Replacing the argument by $\operatorname{Rot}_u x$ costs $O(F^{2-\tau})$ by Taylor expansion there, (1) for the first derivative and a bounded second derivative on the fixed collar. This avoids assuming $D_\epsilon$ is $K$-invariant. The resulting integral is $2\pi$ times the zero mode in a rotating frame. That mode is $o(F)$ uniformly.

## 2. Meridional equations

Put $E=R/\rho$, $b=|\nabla\psi|/\rho$, $T=R\times\nabla\psi/(b\rho^2)$ and $N=T\times E$. Thus $T$ is the unit plane tangent, $N=\nabla\psi/(b\rho)$, and $b$ denotes the **meridional** speed of the reference. Define
$$
 \ell=\frac1{b\rho},\quad X=\ell N,\quad L=A/b,\quad
 \omega=L/\rho^2,\quad \eta=L\omega,\quad P=T+\omega D,\qquad B_*=bP.
$$
Hereafter $A=A(\psi)$ and $X\psi=1$. Use the signed plane quantities
$$
 \nabla_T T=kN,\quad \nabla_N T=qN,\quad
 t=T\log\rho,\quad z=N\log\rho,\quad g=T\log b=-q-t .
$$
The last equality follows from $\operatorname{div}(bT)=0$. Then
$$
 T\ell=q\ell,\qquad [X,T]=\ell kT,\qquad
 [X,P]=\ell kP+mD,\qquad m=X\omega-\ell k\omega.                   \tag{4}
$$
Both $P,X$ commute with $D$. Write $v=aT+dN+uR$ and introduce
$$
 y=a+L u,\qquad e=P d,\qquad s_0=Xu,\qquad
 I'=\frac1{b\rho^2}.
$$
Here $I'$ means $TI$ on the meridional cover. In equations for the linear system we suppress additive errors (2). With $Q=t a+z d+D u$ the equations are
$$
 Ta=k d+\eta Q,\qquad Tu=-\rho^{-2}D a-2\omega Q,\qquad
 Xd=-\ell(q a+Q+\eta Q),\qquad
 Xa=\ell(-e-k a+q d-\rho h)-L s_0,\qquad Ph=0.                    \tag{5}
$$
Indeed for the half-strain the $TT,RR,NN$ entries are $Ta-kd,\rho^2 Q,Nd+q a$, and twice the $TR,TN,RN$ entries are respectively
$\rho^2 T u+D a,\ T d+k a+N a-q d,\ \rho^2 N u+D d$.
This gives (5) directly from (3).

The useful form is
$$
 \begin{aligned}
 Py&=k d-\eta(t a+z d)+(T L)u,& Pu&=-\rho^{-2}D y-2\omega(t a+z d),\\
 Xy&=\ell(-e-k a+q d-\rho h)+(X L)u,&
 Xd&=-\ell(q a+(1+\eta)Q).
 \end{aligned}                                                       \tag{6}
$$
In particular $Xy$ contains no $s_0$. Commuting on $y,u$ determines $Pe,Ps_0$. We give details of these rows in [the determinant calculation](determinant.md#1-the-closed-system). Here are the facts needed for fixed modes. For $D=i n$ fixed, $(y,d,u,e,h,A s_0)$ satisfies a closed linear $P$ system with smooth bounded coefficients, modulo (2). The $s_0$ contribution in $Pe$ occurs via $\rho(g-\eta t)(h+A s_0)$. In $P s_0$ the coefficient of $s_0$ is $2\eta t$. All other coefficients in $P s_0$ are bounded. At the join, setting $y=d=e=0$ in the system and writing $U=A s_0$ as an independent variable, the limits are
$$
 Pu=Ph=PU=0,\qquad
 Pe=k i n u+\rho g(h+U).                                         \tag{7}
$$
In the **unmultiplied** equation for $T s_0$ rewrite $(2\eta t-i n\omega)s_0=(2\omega t/b-i n I')U$. Its limit with $y=d=e=0$ is
$$
 T s_0=i n I'(h-U-2A'(\psi_0)u).                                  \tag{8}
$$
This last display concerns the right-hand side only. We use its integral without taking a limit of $s_0$.

## 3. Each fixed nonzero mode is small

Take a fixed $n\ne0$, suppress the mode index, and let $M$ be the maximum over $D_\epsilon$ of the sum of the absolute values of $(y,d,u,e,h,U)$. If $M$ is not $o(F)$, take a sequence with $M\ge c_0 F$ for a fixed $c_0>0$. Along $X$, (6) and zero joining data give $\sup(|y|+|d|)\le C_n\epsilon(M+O(F^{3/2}))$. Thus $y/M,d/M$ tend uniformly to zero.

Take a meridian attaining $M$ at each step. Divide the six fields by $M$. In the closed system all errors divided by $M$ tend to zero. Arclength can be rescaled by the smooth meridian length to a common circle. Bounded first derivatives give a uniformly convergent subsequence, and the equations pass to the limit by integration. We keep the same names for the limiting normalized fields. Since $d=0$ and $P d=e$, we have $e=0$. Now (7) gives constant $u,h,U$ and
$$
 k i n u+\rho g(h+U)=0 .
$$
Integrate $T s_0$ on each closed meridian before passing to the limit. Equation (8) and $\oint I'\,d\ell_T>0$ give
$$
 h-U=2 A'(\psi_0)u,                                                \tag{9}
$$
where $d\ell_T$ is meridional arclength.

A second period condition separates the two terms in $h+U$. Integrate $Th+i n\omega h=\mathcal E_n$ with the scalar integrating factor for a full turn starting at any point. The phase shift is $n A\oint I'\,d\ell_T$. For fixed $n\ne0$ the modulus of the corresponding unit complex number minus one is bounded below by $c_n |A|$ near the join. Hence on the unnormalized fields
$$
 |A|\sup |h|\le C_n F^{2-\tau},\qquad
 (\sup |h|)(\sup |U|)\le C_n F^{3-2\tau}
$$
on each meridian, using (1) for $s_0$. This remains true when $A=0$. Taking $\tau<1/2$ gives $hU=0$ in the normalized limit.

Thus $h+U=\pm2A'(\psi_0)u$. At any point with $k\ne0$ the imaginary term $i n k$ cannot cancel a real coefficient of $u$. Such a point exists on a closed regular plane curve. Hence $u=h=U=0$, contradicting normalization. This proves $M=o(F)$ for every fixed nonzero $n$, with no assumption on the magnetic returns of the actual field.

## 4. High modes and finite order

The following is the part of the argument that permits a smooth nonlinear conclusion.

**Angular polynomial lemma.** For the rotational coefficients above there is a polynomial
$$
 \mathcal D(D)=\sum_{j=0}^{21} a_j D^j
$$
with smooth rotation-invariant coefficients on a collar such that
$$
 \mathcal D(D)(y,d,u)=\mathcal E .                                 \tag{10}
$$
At every point of the joining meridian some derivative of finite order in the meridional plane of $a_{21}$ is nonzero.

The construction and degree bound are in [determinant.md](determinant.md), and the check of finite order using the joining jets is in [geometry.md](geometry.md). These are local differential calculations on an entire collar. All coefficients in (10) are smooth even at an inflection. The proof uses division by signed curvature only in computing the leading coefficient on nonzero-curvature arcs.

Here is why this suffices. Use coordinates $(x_1,\theta)$ in the meridional plane given by the transverse flow of $\pm X$ and a local meridional parameter. Around each point of the join choose a fixed inward-pointing direction $\xi$ in these coordinates and $j\ge0$ with $|\partial_\xi^j a_{21}|$ bounded below on a neighborhood. Such a direction exists by the nonzero derivative tensor and openness of the inward half-plane. By a finite cover, the orders have a common upper bound $J_0$ and the lower bounds a positive minimum. With neighborhoods slightly reduced, short segments in the chosen directions stay in the original neighborhoods. For all $|n|\ge n_0$ with one fixed $n_0$, the polynomials
$$
 p_n=(i n)^{-21}\mathcal D(i n)
$$
are uniformly close to $a_{21}$ in $C^{J_0}$, so the same directional derivative of the real part keeps a strict sign and a fixed lower bound in absolute value.

Take $\delta=1/(4(J_0+1))$, $\tau=\delta/2$ and $d_*=F^\delta$. Then $d_*=o(\epsilon)$. Starting at any meridional point of $D_\epsilon$, one can take $j$ steps of length $d_*$ along the chosen direction. If necessary reverse the direction to stay inside the interval $[0,\epsilon]$. The $j$-th forward difference of $\operatorname{Re}p_n$ is the integral of its $j$-th directional derivative over a $j$-cube of side $d_*$. Thus at one of the $j+1$ points,
$$
 |p_n|\ge c_1 d_*^{J_0}.
$$
This includes $j=0$. For $f=y,d,u$ use (10) there, then move back to the starting point using (1). Two angular derivatives of the error and of the first meridional derivatives of $f$ give Fourier decay $|n|^{-2}$. Uniformly,
$$
 |f_n|\le C |n|^{-2}
       \left(F^{2-\tau-\delta J_0}+F^{1-\tau+\delta}\right)
       \quad (|n|\ge n_0).                                         \tag{11}
$$
Both exponents exceed one. This estimate allows frequency-dependent zeros of the polynomial and costs no lower bound on $A$.

Summing (11), the fixed-mode conclusion of §3 and the zero-mode estimate of §1 gives $\sup_{D_\epsilon}|v|=o(F)$ since $a=y-Lu$ and the frame coefficients are bounded. This contradicts $F>0$ and proves the local statement.

## 5. Consequence for Question 1

Combine the local statement with [S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L553), [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122) on intervals with $A\ne0$. At a first regular boundary of equality, continuity gives equality on the boundary. The nonzero-pairing result or the present zero-pairing result then extends the interval. Both work in either direction. Thus equality on **any actual regular open shell** gives the same rotation throughout the connected regular filling. Since $K$ is tangent to the given leaves and commutes with $B$, this preserves both. It extends to the axis by smoothness of the physical field and continuity of the label. The argument does not produce an initial symmetric shell from formal agreement at the magnetic axis.
