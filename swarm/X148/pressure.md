# A pressure equilibrium with an exact transverse QA torus

**Theorem (CLAIM, submitted for review).** For every sufficiently large integer $m$ there exists a smooth embedded solid torus in Euclidean space with a smooth nonvanishing field $B$, smooth pressure $p$ and a single magnetic axis. They solve
$\operatorname{div}B=0$, $(\operatorname{curl} B)\times B=\nabla p$.
Pressure has a nondegenerate normal maximum on the axis and decreases strictly through nested pressure tori. The field has no continuous Euclidean symmetry. On one **interior regular pressure torus** the strength is exactly a nonconstant function of the Boozer poloidal angle. In the positively linking meridian and zero-linking longitude,
\[
 (M,N)=(1,0),\qquad \iota=m,\qquad M\iota-N=m .
\]
This answers Question 2 with active pressure if verified. The transform is constant. The theorem gives neither shear nor an interval of QA.

I changed the thin limit from [EPT](https://arxiv.org/pdf/2611.21574). I use the rapid rotation of [X144](../X144/transverse.md), whose geometry and variation formulas are particularly useful here. In a closed-line pressure equilibrium the period fixes the spacing of the surfaces, so a free prescription of the phase density on the leaf would generally fail. Instead use a strong radial variation of magnetic action. It changes the linear spectrum. A simple kernel at a negative meridional frequency breaks axial symmetry, while the positive meridional frequency forced by bending supplies the QA waveform. Both exceptional equations are solved in the nonlinear construction.

Read this file together with [the inverse and convergence proof](pressure-inverse.md) and [the phase and continuation proof](pressure-collar.md). All analytic strip statements refer to the two angles, with Cartesian smoothness on the closed disk.

## 1. Action, period and pressure

Let $y$ range over the unit disk, with polar coordinates $(r,s)$, and let $\tau$ have period $2\pi$. Use $t=m\tau$, $T=\partial_t$ and $2\pi$ periodicity in $t$ for the components below. Denote time average by $\Pi$, $Q=1-\Pi$, and use the centered primitive $T^{-1}$ on the range of $Q$. Let $J$ be positive quarter-turn, $\mathcal R(t)$ positive planar rotation, $E$ the two columns $(e_R,-e_z)$ in the cylindrical frame at $\tau$. Put
\[
 u=m^{-2/3},\qquad \epsilon=u^2,\qquad m^2\epsilon^2=u,\qquad
 X=e_R+\epsilon E U(y,t)+m\epsilon^2 e_\phi Z(y,t),\quad V=X_\tau,\quad h=V\cdot V.
\]
The order $(e_R,-e_z,e_\phi)$ is positive. With subscripts $i$ denoting Cartesian label derivatives, set
\[
 F=\frac{h-1}{2u},\qquad S=\Pi F,\qquad P=T^{-1}QF,\qquad
 b_i=\frac{V\cdot X_i}{m\epsilon^2 h},\qquad
 \mu=\log\frac{\det(V,X_1,X_2)}{\epsilon^2 h}.
\]
Use $b$ for this disk covector. For a positive increasing function $a(S)$ define
\[
 c(S)=\frac{2(\log a)'(S)}{1+2u S},\qquad \widetilde b=b+c(S)P\,d_y S .
\]
Our **bulk equations** are
\[
                     Q\mu=0,\qquad Q\widetilde b=0.                 \tag{1}
\]
In an embedded chart put
\[
 B\circ X=a(S)V/h,\qquad p'(S)=-a(S)a'(S)/(1+2uS).               \tag{2}
\]
Indeed the flux two-form is $\epsilon^2 a e^\mu\,dy_1\wedge dy_2$ and the covector is $B^\flat=a(d\tau+m\epsilon^2 b)$. Its exterior derivative contracted with $B$ is
\[
 \frac{a^2}{h}\left(u T b-d_y\log a\right)
       =-\frac{a^2}{1+2u S}\,d_y\log a=dp .
\]
Thus (1) gives the two field equations exactly, with no resonance divisors. The least time period is $2\pi(1+2u S)/a(S)$. The enclosed flux of a section, divided by $2\pi$, is a regular flux label by the positive density.

Here are regular formulas at $u=0$. Write $L=1+u(u U_1+T Z)$ with $U_1$ the first component and $D=TU-u^2 Z(1,0)^t$. Then
\[
 \begin{split}
 V&=\sqrt u E D+L e_\phi,\qquad
 F=uU_1+T Z+\tfrac u2(uU_1+T Z)^2+\tfrac12 |D|^2,\\
 b_i&=(D\cdot\partial_i U+L\partial_i Z)/h,\qquad
 \mu=\log\left(\det\begin{pmatrix}\partial_y U&D\\u\partial_y Z&L\end{pmatrix}/h\right).
 \end{split}                                                     \tag{3}
\]
Tensor products and norms squared continue bilinearly on angular strips. Fix a sufficiently small positive constant $d$ and use the family
\[
 a(S)=(1+2S/d^2)^{\gamma/4},\qquad 0<\gamma<9/20 .              \tag{4}
\]
All neighborhoods may depend on $d$. In particular $S>-d^2/4$ will hold.

## 2. Boundary equation and gauges

Seek maps
\[
 U=\mathcal R(t)(y+u Y),\qquad Z=u Z_1 .
\]
Use real unknowns with the symmetry
$(y,t)\mapsto(Cy,-t)$, $C=\operatorname{diag}(1,-1)$, acting by $C$ on $Y$ and negation on $Z_1$. This makes the radial Fourier coefficients of $Y$ real, and the tangential ones purely imaginary. Write $\mathcal H$ for ordinary harmonic extension on the disk, and $[f]_{j,n}$ for the coefficient of $\exp(i(js+nt))$ on $r=1$. Impose
\[
 \begin{split}
 \Pi Y=y\mathcal H q,\qquad \Pi Z_1=0,\qquad
 [y\cdot Y]_{1,1}=0,\qquad [y\cdot Y]_{-1,1}=1,                \tag{5}\\
 F|_{r=1}=\tfrac12+u A\cos(t+\chi(s)).                         \tag{6}
 \end{split}
\]
Here $q$ is even and real, $A$ real, and the phase is the odd degree-one lift specified next. The two scalar equations fix respectively translation at leading order and the size of the desired mode. The unknown profile parameter $\gamma$ in (4) is essential.

Equation (6) makes $S=1/2$ on the circle. Write $b_s=b(\partial_s)$, $k=\det(V,X_r,X_s)/(\epsilon^2 h)=r e^\mu$. The radial ratio $\mathcal D=S_r/k$ on the circle has an expression from tangential data alone, proved and defined off solutions in [pressure-collar.md](pressure-collar.md). It is $1+O(u)$ near our ansatz. With angular means denoted by bars, use
\[
 \alpha'=\mathcal D^{-1}/\overline{\mathcal D^{-1}},\qquad
 \chi'=(1-u\overline{\Pi b_s})\alpha'+u\Pi b_s .                \tag{7}
\]
The derivatives are positive, even, and have mean one. The limiting phase is $s$. At a solution $b_s=\Pi b_s$ there. To check the marking, define
\[
 I=m\epsilon^2\overline{b_s},\qquad f'=m\epsilon^2 b_s-I\alpha',\qquad
 \varphi_B=\tau+f(s),\qquad \vartheta_B=\alpha(s)+m\varphi_B,
\]
choosing constants so $\alpha+m f=\chi$. These are globally invertible angles with the field straight. The covector on the torus equals $a[(1-mI)d\varphi_B+I d\vartheta_B]$. The label density from flux on $S=1/2$ is proportional to $k/S_r$ by (2), hence normalizing the enclosed flux $\psi$ gives the flux two-form $d\psi\wedge d\alpha$. The formulas extend on regular tori by normalizing that density on each contour and integrating the tangential covector there. Thus these are Boozer angles with the physical spacing. Now (2),(6) give
\[
              |B|=a(1/2)\,[1+u+2u^2 A\cos\vartheta_B]^{-1/2}.    \tag{8}
\]
The identification of the cycles and the absence of rotations are verified below.

## 3. The limiting problem

Divide (1) and the difference of the sides of (6) by $u$, retaining (5) as written. At zero the quotients are regular. In particular for $U=\mathcal R(t)y$, $Z=0$ we have $F=r^2/2+u e+O(u^3)$ with $e=r\cos(s+t)$, while $Q\mu,Qb=O(u^2)$. Set
\[
 z=QY,\quad v=Q(Z_1+Jy\cdot Y),\quad
 \lambda=2r\partial_r\log a(r^2/2)=\gamma r^2/(d^2+r^2),
 \qquad \Lambda=\lambda y/r^2 .
\]
The limiting equations are $q=0$, the mean equations in (5), and
\[
 \begin{split}
 \operatorname{div}z&=0,\\
 \nabla v+Tz+2Jz+\Lambda T^{-1}(Tv+y\cdot z+e)&=0,\\
 Tv+y\cdot z+e&=A\cos(s+t)\qquad(r=1).                         \tag{9}
 \end{split}
\]
One can verify them by expanding (3). For example the first variation of $F$ at zero is $e+T Z_1+Jy\cdot(JY+T Y)$, and the mean of $Jy\cdot Y$ vanishes under (5). The first variation of $b$ projected by $Q$ is $\nabla v+Tz+2Jz$. The pressure term in (9) uses exactly the oscillating part of that strength variation.

Here is a mode calculation for (9). Take $j,n\ne0$ and put $D_r=r\partial_r$, $C_{jn}=j(j-2n)/n^2$. In this paragraph abbreviate $C_{jn}$ by $C_0$. Write $z_r=H/r$, $z_s=iD_r H/(jr)$ in the radial and unit tangent frame. The tangential equation gives
\[
 v=\frac i j(2 H-(n/j)D_r H),\qquad
 i n v+H=\frac{n^2}{j^2}(D_r+C_0)H .
\]
The radial equation is
\[
 (D_r^2+\lambda D_r-j^2+C_0\lambda)H
              =-\lambda (j^2/n^2)e_{jn}.                         \tag{10}
\]
Here $e_{jn}$ denotes the radial Fourier coefficient. Smooth regular homogeneous solutions have leading power $r^{|j|}$. Equivalently they are the finite energy solutions at the left endpoint in $x=\log r$ (the coefficients are analytic in $r^2$). At $(1,1)$ the homogeneous regular solution is $H=r$ for every profile. Set $H(1)=0$ for the forced equation as in (5). With $W=(D_r-1)H+r/2$ one has
\[
         D_r W+(1+\lambda)W=r .
\]
Thus $A=2W(1)>0$ for all profiles. In particular the bending signal survives.

At $(-1,1)$ we have $C_0=3$. We require $H(1)=1$ and $(D_r+3)H(1)=0$. These hold for a simple choice $\gamma=\gamma_*$, with nonzero derivative of the second equation in $\gamma$ after normalizing the first. [The spectral proof](pressure-inverse.md#1-the-critical-profile) also shows the absence of other kernels apart from the conjugate modes. Thus (9),(5) have the indicated real smooth solution $Y_*,Z_{1*},0,A_*,\gamma_*$, supported in the two pairs and their conjugates in the rotating frame. The radial solution in the negative pair is analytic in $r$ near the closed interval and smooth in Cartesian components at zero. These assertions follow also from the regular power series of (10), with $D_r^2-j^2$ invertible at each higher power. For the forced pair the right side starts at $r^3$. In the vector reconstruction the $r^{|j|}$ term has the single regular circular polarization, and the two higher angular components are smooth because of the extra $r^2$.

[The inverse and iteration](pressure-inverse.md) give, for all sufficiently small positive $u$, exact solutions of (1),(5),(6) differing from these limiting scaled unknowns by $O(u)$ in $C^4$, smooth through the disk and analytic on an angular strip. In particular $A$ stays positive. [The continuation proof](pressure-collar.md) extends (1) and the mean equations through $r=1$, without continuing the QS constraint.

## 4. Geometry and field symmetry

The physical azimuth is $\phi=\tau+\arg(1+\epsilon U_1+i m\epsilon^2 Z)$ with positive $\tau$ derivative. At a fixed lifted $\phi$, $t=m\phi+O(u^2)$ with the same bound on label derivatives, since $Z=uZ_1$. The section map is
\[
 \widehat U=\big((R_{\rm cyl}-1)/\epsilon,-z_{\rm cyl}/\epsilon\big)
 =\mathcal R(m\phi)(y+uY_*(y,m\phi))+O(u^2)
\]
in $C^1$ in the disk labels. Indeed the radial correction from the azimuthal component costs $O(m^2\epsilon^3 Z^2)$. Closeness after rotating back to the identity on a convex disk proves injectivity. The positive Jacobian and compactness preserve the embedding on a short collar. The scalar $S=r^2/2+O(u)$ in $C^2$ is strictly convex on the disk with a unique minimum near zero and outward derivative positive near $r=1$. Its minimum is the closed magnetic axis, with all regular sublevels through $1/2$ disks. Continue to a slightly higher regular sublevel to define the final solid torus. These contours times the action circle give full nesting, smoothness, and by (2),(4) the required pressure. Nonvanishing follows from $h>0$ and $a>0$.

At fixed $\phi$ the difference between a marked line and the core is the rotation by $m\phi$ of the difference of their labels, up to a relative $O(u)$ error. Deform the core section to zero and this difference to its leading part while keeping them disjoint. Since the frame $(e_R,-e_z)$ is zero-linking about the vertical circle and gives positive linking meridians, one turn of the action circle links the axis $m$ times. The preferred longitude is the action cycle minus $m$ meridians. This proves the claimed marking in (7),(8) and $\iota=m$ throughout.

Any infinitesimal Euclidean symmetry of the field preserves $\nabla p$ by force balance, so its derivative of $p$ is constant. That constant is zero at the axis. It therefore preserves the compact selected torus. A nonzero such motion would be a rotation through its area centroid. The discrete rotation by $2\pi/m$ about the vertical axis also preserves the torus and field. For $m>2$ the continuous rotation must be vertical, since two different axes through the centroid would generate all rotations about that point, impossible for a torus. The centroid lies on the vertical axis. But the section at fixed $\phi$ on $r=1$ is a polar graph about $(1,0)$ in $(R_{\rm cyl},-z_{\rm cyl})$ with scaled radius, in physical polar angle $\theta$,
\[
 1+u[y\cdot Y_*](\theta-m\phi,m\phi)+O(u^2)
                =1+2u\cos(2m\phi-\theta)+O(u^2).
\]
This uses exactly the two normalizations in (5) and the mode support in §3. It contradicts vertical rotational invariance. The argument concerns the field itself, independent of a choice of flux labels.

