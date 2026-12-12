# A local shear obstruction for the transverse solution

**CLAIM, internally checked.** For every sufficiently large fixed $m$ of [transverse.md](transverse.md), no sequence of smooth nested scalar-pressure equilibria with an exactly QS torus of nonzero magnetic shear can approach that constructed field and torus in $C^1$. Here the embedded tori converge as parametrized surfaces up to reparametrization, and the ambient vector field and its first spatial derivatives converge along them. No convergence of pressure profiles, flux labels, normal angle derivatives or shear is assumed. The new tori may use any helicity. The neighborhood may depend on $m$. This is an exclusion near this particular solution, **not** a general exclusion of nonzero shear.

Already within the product chart of transverse.md the return map is identity. Thus the transform is constant in any regular flux coordinate. The new point here is stability against leaving the product ansatz while allowing the QS torus to move. It also explains why introducing a small pressure or a slowly varying return angle is not immediate.

## 1. A radial compatibility identity in any equilibrium

Use toroidal flux divided by $2\pi$ as the local coordinate $\psi$. It is regular here since the longitudinal flow has fixed positive orientation on the tori in question. Throughout this note write $B$ for the vector field and $J=\operatorname{curl} B$. On a regular annulus take surface Boozer angles, smoothly in $\psi$. Use
\[
 \alpha=\vartheta_B-m\varphi_B,\quad \phi=\varphi_B,\quad
 \omega=\iota-m,\quad
 B^\flat=K\,d\psi+I\,d\alpha+g\,d\phi,\qquad
 B=\frac{\partial_\phi+\omega\partial_\alpha}{\mathcal J},
 \qquad\mathcal J=\frac{g+\omega I}{|B|^2}.
\]
Thus $I,g$ are functions of $\psi$ and $\mathcal J$ is volume density in $(\psi,\alpha,\phi)$. These coordinates are available by the closed-coframe construction [S5 §1](../../rounds/R21/strategy/strategy.tex). In brief the tangential magnetic covector is closed by force balance, and the other closed form on each leaf is specified by $\iota_B d{\rm Vol}=d\psi\wedge c$ by solenoidality. They are independent. Integrate and normalize their periods on smoothly transported cycles. The nonzero period determinant follows by integrating the wedge product, and the resulting local angle map has degree one. Here $c=d\alpha-\omega d\phi$ on the surface.

Write an overbar for $\phi$ average at fixed $\alpha$ and a subscript $\circ$ for removal of the $\alpha$ mean of such a function. The current's contravariant toroidal component satisfies $\mathcal J J^\phi=I'-K_\alpha$. Force balance with $p=p(\psi)$ gives
\[
 K_\phi+\omega K_\alpha=g'+\omega I'+p'\mathcal J .
\]
Therefore with $L=\overline{\mathcal J J^\phi}$,
\[
             -\omega L_\circ=p'\overline{\mathcal J}_\circ .    \tag{1}
\]
If a torus has the pair $(1,2m)$, then $\mathcal J$ depends just on $\alpha-m\phi$ there, so $\overline{\mathcal J}_\circ=0$. There are two cases.

* If $\omega\ne0$, $L$ is constant.
* If $\omega=0$ and $\omega'\ne0$, differentiate (1) at the torus. This gives
\[
               L_\circ=-\frac{p'}{\omega'} D_\circ,\qquad
                        D=\overline{\partial_\psi\mathcal J}.  \tag{2}
\]
In particular $1,L,D$ are linearly dependent. Only the force-balance equation was differentiated. There is no radial derivative of a QS assumption.

The nonzero derivative condition is invariant under every smooth regular change of the flux parameter.

## 2. Passage to a limiting field and torus

We give details to avoid assuming convergence of the neighboring surfaces. Suppose the limit is the constructed transverse example at fixed $m$. All nearby tori have positive physical azimuthal speed. Use the limiting product chart to identify nearby tori by graphs. The marking persists since the meridian bounds a disk on the bounded side and the longitude is the primitive zero-linking one, with signs fixed by the orientation. In particular sufficiently small graph isotopies preserve the marking. The transform tends to $m$. For instance, lift $(\alpha,\phi)$ of the **limit** to the nearby graphs. Their $\phi$ speed stays positive, and $|d\alpha/d\phi|\to0$ uniformly, bounding the asymptotic slope in that basis. Changes of angles in the same marking have bounded differences on the cover. The pair of any nearby exactly QS torus is also fixed, up to sign. Take a regular intermediate strength value of the limit. Its preimage consists of two circles. By $C^1$ convergence their isotopy classes and regularity persist, using small monotone transverse intervals and compactness off those intervals. For a nonconstant function of a primitive angular phase any regular value has components along the primitive kernel direction. Thus the transported kernel is the same.

The periods $I,g$ converge by integrating the tangential magnetic covector. To see convergence of the **tangential angle differentials**, let $\Phi^v$ be the flow on each torus of
\[
 Y=(g+\omega I)B/|B|^2=\partial_\phi+\omega\partial_\alpha .
\]
Put $\gamma=\omega-m$ and form the complex function
\[
 Z(x)=\frac{1}{T_0}\int_0^{T_0}|B|^2(\Phi^v x)\,e^{-i\gamma v}\,dv,
                       \qquad T_0=2\pi/|\gamma|.
\]
It is a constant times $e^{i(\alpha-m\phi)}$ by the profile on each torus. The constant is nonzero in the limit. Indeed the limiting profile is an exponential of a nonzero first harmonic plus a constant, whose first Fourier coefficient is nonzero by pairing opposite half-circles in the cosine integral after a phase shift. The functions and their tangential differentials converge by ordinary dependence of flows and their variational equations on compact time intervals. This can be applied in ambient space along the orbits, since the spatial derivatives of the fields converge there. Hence
\[
 d(\alpha-m\phi)=\operatorname{Im}(dZ/Z)
\]
converges. Combine with $I\,d\alpha+g\,d\phi$ to recover both differentials, since $g+m I$ is near the positive limiting value. Fixing origins gives $C^1$ convergence of the angle charts and inverses. In particular $L$ converges, since $J$ is tangent by force balance, and in the force-free limit it equals the time average of the multiplier of $B$ in $J$. That multiplier is constant on each field line.

For the subsequence with $\omega=0$ we also have convergence of $D$. Here is an intrinsic reconstruction. Let $P_0=2\pi\overline{\mathcal J}$ be the common magnetic period on a given QS torus, $\mathcal M$ the spatial derivative of the time-$P_0$ flow of $B$ at a point of $\phi=0$, $\nu$ the outward unit normal and $q=|\nabla\psi|$. Then
\[
 \frac{(\mathcal M-\mathrm{Id})\nu}{2\pi q}
  =\omega' X_\alpha-
 B\left(D+\frac{\omega'}{2\pi}\int_0^{2\pi}v\,
                      \mathcal J_\alpha(\alpha,v)\,dv\right).    \tag{3}
\]
Here $X$ is the spatial Boozer chart. In fact $(\mathcal M-\mathrm{Id})$ annihilates the tangent plane because the time-$P_0$ flow is identity on the torus. For a start at neighboring $\psi$ with initial angles fixed, the travel time to final angle $\phi_f$ is
$\int_0^{\phi_f}\mathcal J(\psi,\alpha+\omega(\psi)v,v)dv$.
Differentiate at fixed travel time $P_0$ and $\phi_f=2\pi$ on the reference leaf. The end label changes by $2\pi\omega'$ and $X_\phi=\mathcal J B$ there. The radial derivative of the embedding cancels between initial and final points. Now $X_\psi$ has normal component $1/q$, proving (3).

All quantities on the left are continuous in the stated limit. In particular
$q=|X_\alpha\times X_\phi|/\mathcal J$ by the coordinate Jacobian. The variational matrix uses just $DB$ along the orbit. The independent vectors $X_\alpha$ and $B$ determine $\omega'$ and then $D$ continuously on the right. This includes the limit with $\omega'=0$. Thus linear dependence in (2) passes to the limit, for example by vanishing of the three-point evaluation determinants. For $\omega\ne0$ even constancy of $L$ passes to the limit. It suffices in either case to prove independence of $1,L,D$ for the transverse example.

## 3. The two limiting functions for the high-spin construction

In this section let $u=m^{-2/3}=\sigma=\kappa$ and $\epsilon=u^2$. Use the coordinates and notation of transverse.md, $t=m\tau$. We pull the functions back to the chosen circle $r=1$ parameterized by $s$.

**Magnetic period derivative.** On the product tube the period divided by $2\pi$ is $\Pi h=1+u r^2+O(u^2)$ with first derivatives. At the circle it is constant. Since $\omega=0$ throughout the tube, $D$ is its derivative in flux at fixed line label. The tangential piece of a radial variation of the label makes no contribution by this constancy. From §5 of transverse.md the flux derivative there at fixed $s$ is $\partial_r\psi=\epsilon^2 e^\mu/\alpha'(s)$, with $\alpha'=\chi'+O(u)$, $\mu=O(u)$. Consequently
\[
                 \frac{\epsilon^2}{2u}D=\chi'(s)+O(u).         \tag{4}
\]

**Current multiplier.** Use the first-order solution described in [spin-checks.md](spin-checks.md). Specifically, to order $u$ write $R(-t)U=y+u\,\eta+o(u)$ in $C^2$, where the oscillating derivative matrix is
\[
 (\partial_y\eta)_{\rm osc}=
 \operatorname{Re}\left(e^{it} q''(\xi)
                      \begin{pmatrix}1&-i\\-i&-1\end{pmatrix}\right),
 \qquad \xi=y_1-i y_2.                                        \tag{5}
\]
Here $q$ is the analytic potential of spin-checks.md, unrelated to the normal magnitude in (3). To justify using (5) for an exact solution, the scaled differences divided by $u$ are bounded through $C^4$. Every convergent $C^3$ subsequence solves the first-order equations with the prescribed seed forcing. The difference from the explicit solution solves the homogeneous limiting system. Equation (10) in transverse.md and the nonzero exceptional coefficient of (2) there force the amplitude difference to vanish. The possible homogeneous gradients are precisely the two exceptional modes, spatially constant vectors. The homogeneous time-mean component vanishes by the boundary mean and (4) of transverse.md. Thus every subsequence gives the same first spatial derivative of the oscillatory displacement. This justifies (5) even if $\eta$ denotes the bounded scaled displacement at each $u$ with $o(1)$ error in (5).

For the computation use $w_i=W_i/\epsilon$, and the horizontal curl identity of [checks.md](checks.md) with fast time. It yields
\[
 \frac{L}{m}=\frac{(\partial_t w_1)\cdot w_2-(\partial_t w_2)\cdot w_1}
                        {\det(V,w_1,w_2)}.                     \tag{6}
\]
Here $\partial_t$ on physical vectors differentiates the moving frame as well, with $\partial_t\tau=1/m$. This scalar is independent of time. Write
\[
 w_i=P R(t) A_i+\sqrt u\,c_i e_\phi,\quad
 A=R(-t)(\partial_y U-u D_0 b^t),\quad c_i= Z_i-l b_i .
\]
Then
\[
 A=I_2+u(\partial_y\eta-Jy(Jy)^t)+o(u),\qquad
 c=-Jy+O(u),\qquad \det(V,w_1,w_2)=\det A\, h/l
\]
by orthogonality to $V$. The rotation $R(t)$ contributes $2\det A$ in the numerator of (6). On the design circle the time average of this part after division is
\[
 2\Pi(l/h)=2-2u+u^2+O(u^3).
\]
Indeed $l=1+u^2 U_1+u Z_t$ has average $1+O(u^3)$ and differs from one by $O(u^2)$. The mean of $1/h$ is the mean of $\exp(-u-2u\operatorname{Re}(A_{\rm wave}e^{it}E))$, with $A_{\rm wave}=O(u)$.

The remaining planar numerator is
$(T A_1)\cdot A_2-(T A_2)\cdot A_1$. Its first-order part vanishes by symmetry of (5) after time differentiation. Thus replacing its denominator by one costs $o(u^2)$. The terms pairing a derivative with a constant column average to zero exactly. The two columns of the oscillating first correction are $v,-Jv$ with $Tv=Jv$ and $|v|^2=|q''|^2$. They contribute $-2u^2 |q''|^2+o(u^2)$. The axial pair $u[(Tc_1)c_2-(Tc_2)c_1]$ has average $O(u^3)$ after division since the leading $c$ is time independent. Frame differentiation of $P,e_\phi$ costs $\sqrt u/m=u^2$ and at that order its average vanishes because it pairs $R(t)$ with time-independent columns and $c$. This proves uniformly in $s$
\[
  \frac{L}{m}=2-2u+u^2\left[1-2|q''(e^{-is})|^2\right]+o(u^2).
                                                                    \tag{7}
\]

**Independence.** The function $\chi'$ is a nonconstant rational function of $\xi=e^{-is}$. In contrast $|q''(e^{-is})|^2$ is not rational on the circle. Its analytic continuation is $q''(\xi)q''(1/\xi)$ since $q$ has real coefficients. In
\[
 q(\xi)=\frac{1/a-a}{2a^2}
         \left[\frac a\xi-\xi^{-3}\log(1+a\xi^2)\right]
\]
the second derivative has logarithmic coefficient $-12(1/a-a)\xi^{-5}/(2a^2)$. At $\xi=i/\sqrt a$ the second factor $q''(1/\xi)$ is holomorphic and not identically zero as a germ. Continue from the circle avoiding the finitely many singularities. A loop around that point changes the product by a nonzero germ. This excludes every rational identity. Hence $1,\chi',|q''|^2$ have a nonzero three-point determinant. By (4),(7) the same holds for $1,D,L$ for all sufficiently large $m$. This contradicts both alternatives in §2, proving the stated local obstruction.

This also excludes keeping exactly this boundary geometry and field with identical ambient first derivatives and changing only the interior. A sheared example outside the neighborhood, or one from an unrelated scaling, remains open.
