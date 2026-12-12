# A transverse quasi-helical torus in a smooth filled equilibrium

**Theorem submitted for review (CLAIM).** For every sufficiently large positive integer $m$ there exists a smooth embedded solid torus in Euclidean space with a closed axis, a nonvanishing force-free field, and smooth nested regular flux tori filling the punctured tube. Every field line closes. On a selected **interior** torus the field has nonconstant strength exactly of the Boozer form with
\[
 (M,N)=(1,2m),\qquad \iota=m,\qquad M\iota-N=-m.
\]
The marking uses a positively linking meridian and the longitude of zero linking with the axis. Even before choosing flux surfaces, the field has no continuous rotational symmetry. Pressure is constant. The finite two-term coefficient for toroidal flux divided by $2\pi$ is $-(1+mI)/m$, with $I$ defined in §5.

The proof uses a different thin limit from the [resonant cable](construction.md). Spin the section rapidly enough for the strength gradient arising from that spin to dominate the bending of the tube. In this limit the boundary derivative has just two exceptional Fourier rows. Bending forces the positive first meridional row at positive time frequency one. A **negative** meridional winding can still supply that row if the phase spacing is nonuniform. This allows twice the field-line helicity in the strength phase. The freedom to prescribe the spacing comes from choosing the neighboring tori of a closed-line force-free field.

The auxiliary estimates are [spin-inverse.md](spin-inverse.md) and [spin-iteration.md](spin-iteration.md). The only shared proof devices with the resonant construction are the deformation identity, elementary smoothing and a radial analytic existence argument, each specified below or in the auxiliary files.

## 1. Geometry and equations

Use $y=(y_1,y_2)$ on the closed unit disk with polar coordinates $(r,s)$. The azimuthal frame $(e_R,-e_z,e_\phi)$ is evaluated at $\tau$ of period $2\pi$, with $P$ its first two columns. Let $t=m\tau$, and use functions of $(y,t)$ of period $2\pi$ in $t$. The parameters are
\[
 \sigma=\frac{1}{m^2\epsilon},\qquad
 \kappa=m^2\epsilon^2,\qquad \epsilon=\sigma\kappa .
\]
We use $\sigma,\kappa$ as independent small parameters in the scaled equations and finally take $\sigma=\kappa=m^{-2/3}$, $\epsilon=m^{-4/3}$. Write $R(t)$ for the positive planar rotation, $J=R'(0)$, $T=\partial_t$, and $\Pi,Q=1-\Pi$ for the time mean and its complement.

Seek
\[
 X=e_R+\epsilon P U(y,t)+m\epsilon^2 e_\phi Z(y,t),\qquad
 V=X_\tau,\quad h=V\cdot V,\quad B\circ X=V/h .
\]
Set $D_0=U_t-\epsilon Z(1,0)^t$, $l=1+\epsilon U_1+\kappa Z_t$. Then $V=\sqrt\kappa P D_0+l e_\phi$, and use the following regular expressions, with $X_i=\partial_{y_i} X$:
\[
\begin{split}
 h&=l^2+\kappa D_0\cdot D_0,\qquad F=\frac{\log h}{2\kappa},\\
 b_i&=\frac{V\cdot X_i}{m\epsilon^2 h}
      =\frac{D_0\cdot U_i^{\,\prime}+l Z_i}{h},
      \qquad U_i^{\,\prime}=\partial_{y_i}U,\quad Z_i=\partial_{y_i}Z,\\
 \mu&=\log\frac{\det(V,X_1,X_2)}{\epsilon^2 h}
     =\log\frac{\det\begin{pmatrix}
           \partial_y U & D_0\\
           \kappa\partial_y Z & l
         \end{pmatrix}}{h},\\
 W_i&=X_i-m\epsilon^2 b_i V,\qquad
 g_{ij}=W_i\cdot W_j/(\epsilon^2 h)
      =\frac{U_i^{\,\prime}\cdot U_j^{\,\prime}+\kappa Z_i Z_j}{h}
                         -\kappa b_i b_j .
\end{split}                                                     \tag{1}
\]
Here $U_1$ without the prime in $l$ is the first component of $U$. The value of $F$ at $\kappa=0$ is $\sigma U_1+Z_t+|U_t|^2/2$ by continuation. All expressions are analytic in the parameters and first derivatives near the seed.

Fix $a=1/5$ and a smooth increasing lift $\chi$ by
\[
 E(s)=e^{-i\chi(s)}=e^{-is}\frac{1+a e^{2is}}{1+a e^{-2is}},
 \qquad \chi(0)=0.                                            \tag{2}
\]
Indeed $\chi=s-2\arg(1+a e^{2is})$, $\chi'\ge1-4a/(1+a)>0$. The Fourier coefficient of $e^{is}$ in $E$ is exactly $a$. These functions are analytic on a fixed angular strip (for $\chi$ use its periodic part). Seek the three physical conditions
\[
 Q\mu=0,\qquad Qb=0,\qquad
 F|_{r=1}=\tfrac12+\operatorname{Re}(A e^{it}E(s)),             \tag{3}
\]
with one unknown complex constant $A$. Real parts in analytic continuations stand for the continuations from real arguments. To fix the label and time gauges use
\[
 \Pi[R(-t)U]=y+\zeta(r)y\,d(s),\qquad \Pi Z=0.                \tag{4}
\]
Here $\zeta$ is a fixed smooth cutoff equal to one for $r\ge3/4$ and zero for $r\le1/2$. The scalar $d(s)$ is an additional unknown. It lets the mean radial displacement of the boundary adjust to the time-mean equation of (3).

At $\kappa=\sigma=0$ the seed
\[
 U^0=R(t)y,\quad Z^0=0,\quad d^0=0,\quad A^0=0
\]
solves the system. In particular $g=I_2$, $\mu=0$, $b=Jy$, and $F=|y|^2/2$. For small parameters its error in the first two equations of (3) is $O(\kappa)$ and in the trace is
\[
 \sigma\cos(s+t)+O(\kappa).                                  \tag{5}
\]
At the seed $h=(1+\epsilon U^0_1)^2+\kappa r^2$. These estimates hold in every fixed smooth norm with a small angular strip.

## 2. Deformations and existence

Write $D_i=\partial_i-\kappa b_i T$. Vary the embedding by
$\dot X=m\epsilon^2 v V+W_i\eta_i$. In scaled variables this is
\[
 \dot U=(\partial_y U)\eta+\kappa D_0(v-b\cdot\eta),
 \qquad \dot Z=(\partial_y Z)\eta+l(v-b\cdot\eta).            \tag{6}
\]
The resulting variations are
\[
\begin{split}
 \dot\mu &=D_i\eta_i-\kappa T v+
       (D_i\mu+\kappa T b_i)\eta_i+\kappa v T\mu,\\
 \dot b_i &=D_i v+g_{ij}T\eta_j+(D_j b_i-D_i b_j)\eta_j+\kappa v T b_i,\\
 \dot F &=T v+(D_i F-T b_i)\eta_i+\kappa v T F .
\end{split}                                                     \tag{7}
\]
For example, these follow from the variation computation in [construction.md §3](construction.md) by replacing the old $b,v$ by $m b,m v$, $\partial_\tau$ by $m T$ and dividing its log length by $\kappa$ instead of $\epsilon$. Equivalently, for the volume density use the divergence of the material displacement, for $|V|$ use the component of $\partial_\tau\dot X$ along $V$, and for $b_i$ use the horizontal components of the variation of $V^\flat/h$. This calculation is local and independent of the periods.

Form an approximate derivative, writing
\[
 D_i=\partial_i-\kappa (\Pi b_i) T,\quad
 M_0=\exp(\Pi\mu),\quad \lambda=\partial_1\Pi b_2-\partial_2\Pi b_1,
 \quad L=D F|_{r=1}.
\]
The equations for a correction with given right sides are
\[
\begin{split}
 Q[M_0^{-1}D_i(M_0\eta_i)-\kappa T v]&=f,\\
 Q[D v+g T\eta+\lambda J\eta]&=p,\\
 T v+L\cdot\eta+\kappa v T F-\operatorname{Re}(\dot A e^{it}E(s))&=k
                       \quad (r=1),\\
 \Pi[R(-t)\dot U]-\zeta(r)y\dot d(s)&=d_1,\qquad
 \Pi\dot Z=d_2 .
\end{split}                                                     \tag{8}
\]
Here $\Pi f=\Pi p=0$, and the last two right sides are independent of time. Use the actual $g,F$ throughout. The only discrepancies from the derivative of (3),(4) contain $Qb,Q\mu$ or first derivatives thereof multiplied by a correction or its first derivatives. In particular $\kappa v T F$ has been retained. The bulk equations now involve only the zero-mean parts of the unknowns because the modified $D$ commutes with $T,\Pi$.

[The inverse proof](spin-inverse.md) gives a right inverse of (8) with a uniform bound near the seed in angular strip norms and derivative estimates on smaller strips. [The iteration proof](spin-iteration.md) gives a smooth exact solution, analytic in the two angles in an annulus near the chosen circle. Put $\nu=\sigma+\kappa$. In particular its difference from the seed is $O(\nu)$ in $C^4$, and it is the seed plus the first linear correction up to $o(\nu)$ in that norm. These estimates are uniform as both parameters tend to zero through nonnegative values.

## 3. The forced waveform is nonconstant

The $\kappa$ part of the seed error needs care since ultimately we take $\kappa=\sigma$. At the seed with $\sigma=0$ all of $b,\mu,F$ are time independent and $F|_{r=1}=\log(1+\kappa)/(2\kappa)$. Thus the leading bulk error is $O(\kappa\sigma)$ and the leading time-dependent trace error is exactly $\sigma\cos(s+t)$ up to $O(\kappa\sigma+\sigma^2)$.

At the limiting seed the zero-mean bulk system for corrections becomes
\[
 \operatorname{div}\tilde\eta=f,\qquad
 \nabla \tilde v+T\tilde\eta+2J\tilde\eta=p,
 \qquad \tilde\eta=Q\eta,\quad \tilde v=Qv .                     \tag{9}
\]
The trace for $n\ne0$ is $\tilde\eta_r+T\tilde v-\operatorname{Re}(\dot A e^{it}E)$. If $f=p=0$ then $\operatorname{curl}_y\tilde\eta=0$ by taking the curl, so $\tilde\eta=\nabla\phi$ with harmonic $\phi$. At time frequency $n$ and angular frequency $j\ne0$ this gives
\[
 \tilde v=-i(n-2\operatorname{sign} j)\phi,\qquad
 (\tilde\eta_r+T\tilde v)|_{r=1}
       =(|j|+n(n-2\operatorname{sign}j))\phi|_{r=1}.           \tag{10}
\]
In particular the $(j,n)=(1,1)$ coefficient vanishes, regardless of the choice of homogeneous solution. The row is a bounded functional of the bulk forcing in low smooth norms, by the particular solve in spin-inverse.md. Apply this to the solution minus the seed, expressed via (6) at zero parameters. Taylor's formula gives $f,p=O(\nu^2)$ there and a trace error $O(\nu^2)$ in linearizing (3). The mean variables contribute only time frequency zero. Thus
\[
 A a/2=\sigma/2+O(\nu^2),\qquad A=5\sigma+O(\nu^2).            \tag{11}
\]
This proves nonconstancy and also explains why a pure negative meridional harmonic in place of (2) would have failed at this order.

## 4. Equilibrium and continuation

Now take large integer $m$ and the indicated parameters. In physical space $\phi=\tau+\arg(l_0+i m\epsilon^2 Z)$, $l_0=1+\epsilon U_1$. This azimuth has positive $\tau$ derivative close to one. At fixed lifted $\phi$, $t=m\tau$ differs from $m\phi$ by $O(\kappa)$ with its first label derivatives, by implicit differentiation. The scaled section $((R_{\rm cyl}-1)/\epsilon,-z/\epsilon)$ is $R(m\phi)y+O(\nu)$ in $C^1$ since $m^2\epsilon^3=\kappa\epsilon$. Convexity gives injectivity, and the Jacobian in (1) is positive. At $y=0$ the Cartesian chart is regular and gives a single closed field line.

In this chart
\[
 B^\flat=d\tau+m\epsilon^2 b,\qquad
 \iota_B d{\rm Vol}=\epsilon^2 e^\mu dy_1\wedge dy_2 .
\]
Hence (3) gives zero divergence and $\operatorname{curl} B=m e^{-\mu}(\partial_1 b_2-\partial_2 b_1)B$ with $b,\mu$ independent of time. The multiplier is $m(2+O(\nu))$. Pressure may be set to zero. Each line has least action $2\pi$ and magnetic period $\int_0^{2\pi}h\,d\tau$.

The [radial continuation](collar.md) applies with the following precise changes. In its equations (31)–(34) use physical $\tau$ of period $2\pi$ (or one symmetry cell for scalars), its $V=X_\tau$, $W=X_s-(V\cdot X_s/h)V$, and its outward $N=W\times V/(L\sqrt h)$ where here $L=|W|$. Replace its $w=\epsilon u$ by $w=m\epsilon^2 u$. Keep $\rho=\epsilon^2 k\sqrt h/L$. Formula (32) uses $\partial_\tau$ both in the numerator and in the primitive, so it can equally use $T=\partial_t$ in both. Write $Z_c$ for its centered primitive, distinct from the axial displacement $Z$ here. For the three mean equations use the $r$ derivative of (4) in place of (33). The first two rows average $R(-t)P^t X_r/\epsilon$, the third averages $e_\phi\cdot X_r/(m\epsilon^2)$. Near $r=1$ the right sides are analytic in $r,s$ since $d$ is analytic and the cutoff is one.

To check the matrix, $W/\epsilon=P R(t)J y+o(1)$ and $N=P R(t)y+o(1)$ on the circle. With $T$ in (32) the two coefficients $D_*,\epsilon^2 C_*$ tend to constants there, so $Z_c=o(1)$. The first two entries of the $u$ column tend to zero, and the last tends to one. The first two rows of the $l,k$ columns tend to $Jy,y$, respectively. Their last entries are bounded since $W\cdot e_\phi=O(m\epsilon^2)$ and $N\cdot e_\phi=O(\sqrt\kappa)$. Thus the matrix is invertible. The same analytic evolution and agreement argument of collar.md §2 now gives a solution through the circle. It is equivariant under $(\tau,\phi)\mapsto(\tau+2\pi/m,\phi+2\pi/m)$ by uniqueness, or by using the equivariant variables in the evolution. On a sufficiently small exterior collar positivity and embedding persist. We use the resulting larger tube.

## 5. Marking and flux levels

Meridians increase $s$ by the orientation of $P$. Each constant nonzero label links the axis $+m$ times. Indeed the difference of the two section points at fixed $\phi$ is $\epsilon(R(m\phi)y+O(\nu|y|))$. Deform the core section to zero and this difference to its leading term, staying disjoint. The frame $(e_R,-e_z)$ has zero linking on the circular reference and the difference has winding $m$ in it. This physical integer is independent of the chosen foliation of the label disk.

Let $b_s=b(\partial_s)$ on the selected circle, and set
\[
 I=m\epsilon^2\langle b_s\rangle_s,\qquad
 \alpha'(s)=\frac{\chi'(s)+\kappa b_s}{1+mI},\qquad
 f'(s)=m\epsilon^2 b_s-I\alpha'(s).
\]
Thus $\alpha$ has degree one with strictly positive derivative for small $\kappa$, $f$ is periodic and we choose constants for $\alpha-m f=\chi$. On the torus put
\[
 \varphi_B=\tau+f(s),\qquad \vartheta_B=\alpha(s)+m\varphi_B.
\]
The marked longitude is the action circle minus $m$ meridians. These angles have identity periods divided by $2\pi$ on the marked basis. The tangential covector has periods divided by $2\pi$ equal to $(I,1-m I)$, since it equals $d\varphi_B+I\,d\alpha$. The transform is $m$.

For completeness we realize the chosen angular density as the magnetic flux spacing of nested tori on *both* sides. Let $q=r^2/2$. Choose a smooth increasing change along each ray of the disk, from $q$ to $q_*$, fixing $1/2$, with
\[
 \partial_q q_*|_{q=1/2}=e^\mu/\alpha'(s).
\]
One explicit choice is the unit-time flow on $q$ of the vector field $(q-1/2)\log(e^\mu/\alpha')\,\partial_q$ times a cutoff supported in a narrow annulus contained in the enlarged disk and equal to one near $1/2$. The logarithm here uses only values at the design circle. The change is identity near zero. On $q_*=$ constant let $\psi$ be the enclosed magnetic flux divided by $2\pi$. In coordinates $q_*,s$ write $\epsilon^2 e^\mu dy_1\wedge dy_2=j\,dq_*\wedge ds$ with $j>0$. Then $\psi'=\langle j\rangle_s$. Choose the normalized angle on each circle with derivative $j/\langle j\rangle_s$, agreeing with $\alpha$ on the selected circle since there $j=\epsilon^2\alpha'$. This extends $\alpha$ as a line label off the core and gives $B=\nabla\psi\times\nabla\alpha$. The flux is smooth at the core by circular averaging as in construction.md §4, with a nondegenerate minimum. All other levels are regular embedded tori. The time angle construction also extends on the regular tori by integrating the exact part of $m\epsilon^2 b$ with respect to their normalized angles.

These are therefore actual surface Boozer angles. On the selected torus
\[
 \vartheta_B-2m\varphi_B=\chi(s)-t,\qquad
 |B|=\exp\left[-\kappa\left(\tfrac12+
     \operatorname{Re}\big(A e^{-i(\vartheta_B-2m\varphi_B)}\big)\right)\right].
\]
By (11) the variation is nonzero. The symmetry generator
$u=\partial_{\varphi_B}+2m\partial_{\vartheta_B}$ satisfies $B\times u=-m\nabla\psi$ and $B\cdot u=1+mI$. Dividing by $-m$ gives the finite coefficient stated above.

## 6. Field-only symmetry

The magnetic period on the label disk has nonzero radial derivative on $r=1$. In fact $h=e^{2\kappa F}$ with $F=r^2/2+O(\nu)$ in $C^1$, so the derivative is $4\pi\kappa(1+O(\nu))$. The period is constant on the selected torus by (3). A Euclidean Killing field preserving $B$ must preserve least magnetic period, since its small-time flow near any one closed orbit conjugates the time-parametrized magnetic flows. Thus it must be tangent to this compact torus. The flow restricted to the torus is complete and acts by rigid motions.

If there is any such nonzero Killing field, its motions together with the given $m$-fold discrete rotation preserve the torus and its area centroid. They are rotations about lines through this centroid. Two nonparallel infinitesimal rotation axes would generate all rotations about that point by brackets, impossible for an embedded torus since every noncentral orbit is a sphere of full surface dimension. Conjugating by the discrete rotation, of order $m>2$, shows that the continuous axis must be vertical. The centroid lies on the original vertical axis, hence the generator is proportional to $\partial_\phi$.

On $r=1$ the restriction of $\partial_\phi$ would annihilate $F$, hence $t-\chi(s)$ wherever the profile derivative is nonzero and then everywhere by continuity. Its direction in $(s,t)$ must be $\partial_s+\chi'(s)\partial_t$. The *physical* section coordinates
\[
 \widehat U=\big((R_{\rm cyl}-1)/\epsilon,-z/\epsilon\big)
\]
are invariant under this rotation. It follows that $\widehat U(s,t)=H(t-\chi(s))$ for a periodic planar $H$. Consequently $\Pi[R(-t)\widehat U]$ on the circle must be $R(-\chi(s))h_0$ for a fixed vector $h_0$. Yet $\widehat U=U+O(\kappa\epsilon)$ and (4) gives
\[
 \Pi[R(-t)\widehat U]=(1+d(s))(\cos s,\sin s)+O(\kappa\epsilon).
\]
This vector is nonzero and winds once positively, whereas $R(-\chi(s))h_0$ winds once negatively if nonzero. This contradiction excludes symmetry of the field itself. The use of period at the beginning of this argument avoids assuming the field symmetry preserves a chosen foliation.

The [reproduction notes](spin-checks.md) include an explicit first-order solution of the entire angular trace and the exact check commands. The theorem concerns one torus. Its field-line phase is non-resonant despite rational constant transform. The tube has zero magnetic shear.
