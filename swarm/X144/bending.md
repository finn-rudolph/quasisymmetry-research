# An exact virial constraint and the bending harmonic

**CLAIM.** A QH torus bounding a thin, mainly toroidal filled equilibrium must have a quantitative nonuniformity in its Boozer parametrization, shape or strength. The estimate below is a necessary condition at finite aspect ratio. It uses the field throughout the inside but only QS on the boundary. In a regular small-bending expansion it forces an integral of the cylindrical energies to vanish. There is a large-pitch regime where this is possible. [bending-series.md](bending-series.md) uses it to obtain another formal solution with shear.

## 1. Exact estimate

In cylindrical coordinates $(R,\phi,Z)$ let $S$ be a magnetic torus bounding a solid torus $\mathcal V$ in $R>0$, with constant pressure on $S$. Put $P=p+|B|^2/2$. For any fixed $R_0>0$ use the solenoidal test field
\[
 U=\frac{R+R_0}{2R} e_R-\frac{Z}{2R}e_Z .
\]
Indeed $\partial_R(RU_R)/R+\partial_Z U_Z=0$. Integrate the equilibrium equation $\operatorname{div}(P\,{\rm Id}-B\otimes B)=0$ against $U$. For an arbitrary constant $c$ this gives
\[
 \int_S (|B|^2/2-c)\,U\cdot\nu\,dS
     =\int_{\mathcal V}
       \frac{R_0 B_R^2+R B_Z^2-(R+R_0)B_\phi^2-Z B_R B_Z}{2R^2}
                                                        \,d{\rm Vol}
     =:\mathcal I.                                             \tag{1}
\]
The normal $\nu$ is outward. The toroidal term comes from $U_R/R$ in the derivative matrix. No derivative of a flux profile enters (1).

Use any marked Boozer parametrization $X(\vartheta,\varphi)$ on $S$, with $X_\vartheta\times X_\varphi$ outward. Write
\[
 D=U(X)\cdot(X_\vartheta\times X_\varphi),\qquad
 {\cal P}_{MN}D=\frac{1}{2\pi}\int_0^{2\pi}
             D(\vartheta+N t,\varphi+M t)\,dt .
\]
This projection retains precisely the integer multiples of the primitive phase. The integral of $D$ is zero by solenoidality of $U$. For QS with primitive $(M,N)$ choose $c$ midway between the extrema of $|B|^2/2$. The left side of (1) then gives
\[
 |\mathcal I|
 \le\frac{\operatorname{osc}_S(|B|^2)}4
       \|{\cal P}_{MN}D\|_{L^1(d\vartheta\,d\varphi)}
 \le\frac{\operatorname{osc}_S(|B|^2)}4
       \|D-D_0(\vartheta)\|_{L^1(d\vartheta\,d\varphi)}
         \qquad (N\ne0),                                      \tag{2}
\]
for **every** zero-mean $D_0$ independent of $\varphi$. The second inequality uses contraction in $L^1$ and the nonzero winding in $\vartheta$ of the integration path. In particular it is uniform in the helicity, even when $N$ grows.

For example if $|R-R_0|+|Z|\le a\ll R_0$ and the integrated transverse energy $\int(B_R^2+B_Z^2)$ is at most the toroidal energy $\int B_\phi^2$, then $|\mathcal I|\ge (1/4R_0)\int B_\phi^2$ for sufficiently small $a/R_0$, directly from (1). With volume comparable to $R_0 a^2$ the product of the strength oscillation and the $L^1$ discrepancy of $D/(R_0 a)$ from a zero-mean function of $\vartheta$ alone is therefore bounded below by a constant times $a/R_0$ times the mean square toroidal field. This excludes simultaneous little discrepancy and $O(a/R_0)$ relative oscillation. It does not exclude transverse.md. The normal flux spacing there was chosen to vary by order one in the geometric angle, and the Boozer parametrization need not be close to the circular one.

## 2. Cylinder limit

For a unit-length coordinate $t$ along the reference circle take $\phi=t/R_0$ and $\delta=1/R_0$. In the cross section $R=R_0+r\cos\theta$, $Z=-r\sin\theta$. The local metric is
\[
                dr^2+r^2d\theta^2+(1+\delta r\cos\theta)^2 dt^2 .
\]
Use an integer number $R_0$ of identical $2\pi$ cells when discussing actual closed tubes. Suppose the section converges in $C^1$ to a disk of radius $a$, and fields in the local frame converge uniformly to
\[
           B_0=r h(r)e_\theta+f(r)e_t,\qquad f>0 .
\]
Convergence for identical cells suffices. Assume on the selected surface that $D/(R_0 a)$ differs in $L^1$ by $o(1)$ from a zero-mean function of $\vartheta$ and that the strength square oscillation is $O(\delta)$. These assumptions follow, for example, from a smooth bending expansion with concentric leading **flux** labels and cylinder Boozer angles equal to the geometric ones at leading order on a cell. Indeed $X_\vartheta,X_{t_B}$ in the cell metric then converge to the corresponding cylinder tangent vectors, with $t_B=R_0\varphi$, and $D/(R_0 a)\to\cos\vartheta$. A smooth expansion of $|B|^2$ about a constant on the surface gives the oscillation bound.

The right side of (1) tends to $2\pi^2$ times
\[
                  E(a)=\int_0^a (r^3 h^2-2 r f^2)\,dr .         \tag{3}
\]
This follows using volume $r(1+\delta r\cos\theta)\,dr\,d\theta\,dt$ and $2\pi R_0$ total axial length. By (2), **$E(a)=0$ is necessary for QH**. In particular $r|h/f|<\sqrt{2}$ throughout precludes QH under these assumptions, even with nonzero cylindrical shear and arbitrarily adjustable first corrections. The conclusion also allows nonanalytic dependence on $\delta$ when the stated convergence and oscillation assumptions hold. It is not a no-go theorem for thin tubes with unconstrained limiting flux labels.

More precisely suppose there is a first-order bending expansion with concentric leading labels. Let $S_1(\theta,t)$ be the coefficient of $\delta$ in the Lagrangian trace of $|B|^2/2$ at radius $a$, using the geometric angles at zero. Then (1) implies
\[
      2\langle S_1 \cos\theta\rangle_{\theta,t}=\frac{E(a)}a .  \tag{4}
\]
Use $c=|B_0(a)|^2/2$ and $D/(R_0 a)\to\cos\theta$ or simply geometric surface labels. This is also valid for first-order solutions of the equations. The integrated contribution of a uniform $O(\delta^2)$ force error is $O(\delta)$ because the volume grows like $R_0$.

## 3. Direct check of the forced radial equation

For later use, one can recover (4) by variation inside the cylinder. Use unit-amplitude real-part convention for the mode $e^{i\theta}$ with zero axial frequency. Write $\xi$ for cylindrical radial displacement, $u$ for Eulerian field variation in orthonormal components and $P_1$ for Eulerian total pressure variation. Put $Q=r^2 h^2+f^2$. The basic pressure derivative is
$p'=-f f'-2rh^2-r^2 h h'$. To first order the curvature of $e_t$ contributes $-f^2\cos\theta$ radially and $f^2\sin\theta$ poloidally to $(B\cdot\nabla)B$, and solenoidality gains $-r h\sin\theta$. Tangency and divergence therefore give
\[
 u_r=i h\xi,\qquad u_\theta=-(r h\xi)'-r^2 h.
\]
The radial and poloidal momentum equations give
\[
 P_1'=-h^2\xi-2h u_\theta-f^2,\qquad
 P_1=r h^2\xi-r^2 h^2\xi'-r Q.
\]
Consequently
\[
 (r^3 h^2\xi')'=2r^2 p'-r^3 h^2,\qquad
 S_{1,\cos\theta}=P_1-r h^2\xi=-r^2 h^2\xi'-r Q .
\]
The integration constant in $r^3h^2\xi'$ is zero by smoothness at the axis. Integrating by parts using $Q'=-2p'-2r h^2$ recovers $S_{1,\cos\theta}=E(r)/r$. A homogeneous translation, corresponding to adding a constant to $\xi$, has no effect on this trace.

## 4. Escaping this obstruction

Use $b=h/f=b_0+\sigma r^2$, $b_0>0$, and $f=(1+r^2 b^2)^{-1}$. This is a smooth cylinder with $p'=r^2 b b'f^2$. At $\sigma=0$ the energy (3) is
\[
 E(a)=\frac{\log(1+b_0^2 a^2)+3/(1+b_0^2 a^2)-3}{2 b_0^2}.
\]
There is a unique positive zero, with $b_0^2 a^2>2$. Indeed the numerator decreases up to $b_0^2 a^2=2$, then increases to infinity. The zero is simple. It persists at a smooth radius $a(\sigma)$ for all sufficiently small $\sigma$ of either sign, with positive fields and a full exterior collar. For $\sigma\ne0$ both shear and pressure gradient are nonzero there. This family leads to the forced and homogeneous solves in [bending-series.md](bending-series.md).


## 5. Cross-check with X148

For the pressure scaling in [X148](../X148/pressure.md) let $a_r=a(r^2/2)$ denote the leading action, with subscript here indexing radius rather than differentiation. The selected torus is at minor radius $\epsilon=u^2$ up to relative $o(1)$ and $R_0=1$. At leading order the magnetic field is $a_r e_\phi$ and $D/\epsilon=\cos\vartheta_B+o(1)$ in the pressure solution. The latter follows from the near-circular **section** and the leading flux density in X148 (7). In detail, in the section at fixed physical azimuth $\phi$ the geometric polar angle is $s+m\phi+O(u)$ with first derivatives in $s$ of the error $O(u)$, and $\vartheta_B=s+m\phi+O(u)$ with the same bound. Also $\partial_\tau\phi=1+O(u^2)$ and $\varphi_B=\tau+f(s)$ with $m f'=O(u)$, so the Jacobian of $(s,\phi)$ with respect to the Boozer angles tends to one. The component of the area vector paired with $U$ sees the meridional derivative and the azimuthal speed, without a contribution from the azimuthal derivative of the section shape. Thus the thin-limit pairings in (1) are
\[
 \mathcal I=-4\pi^2\epsilon^2\int_0^1 r a_r^2\,dr+o(\epsilon^2),
 \qquad
 \int_S (|B|^2/2-c)U\cdot\nu\,dS
   =-2\pi^2\epsilon^2 a_1^2 A+o(\epsilon^2)
\]
using the strength in X148 (8) and its leading constant part for $c$. Consequently the limiting amplitude must be $A=2a_1^{-2}\int_0^1 r a_r^2\,dr$, in agreement with the integrating factor $r a_r^2$ for X148's forced equation for $W$. This is a consistency check, without grading its existence proof. Changing that QA trace to a QH trace of the same size **with the same limiting angular spacing** would contradict (2). A change of pitch regime, limiting spacing or amplitude scaling is needed to get past this particular test. In the closed-line X144 examples the leading spacing changes, and in §4 above the integrated energies balance.


## 6. Independent integral check of the two exceptional rows

For transverse.md and phase.md write $u=m^{-2/3}$, $\epsilon=u^2$, $A_{\rm wave}=u A_1$. The strength square divided by two on the design circle, after subtraction of its constant order-$u$ background $\tfrac12 e^{-u}$, is
\[
        -\epsilon\operatorname{Re}(A_1 e^{it}E(s))+O(u^3)
\]
for bounded $A_1$. Parameterize by $s,\tau$ directly, without any uniform-spacing assumption. In these angles
\[
 U\cdot(X_s\times X_\tau)=\epsilon[\cos(s+t)+o(1)],
 \qquad
 -e_z\cdot(X_s\times X_\tau)=\epsilon[\sin(s+t)+o(1)] .
\]
The volume in (1) is $2\pi^2\epsilon^2(1+o(1))$ with leading axial field of unit magnitude. Thus (1) gives $\operatorname{Re}(A_1\widehat E_1)=1+o(1)$. Using the constant test vector $-e_z$ instead gives identically zero on the right of (1), and therefore $\operatorname{Im}(A_1\widehat E_1)=o(1)$. Together they recover the two leading conditions on the complex forcing without solving the linearized MHD equations. In particular the positive coefficient of a negative-winding angular phase is physically needed in this thin limit. This argument checks the leading row, without providing the right inverse or the existence estimate used in the theorem.

