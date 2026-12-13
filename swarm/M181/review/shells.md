# Meridian closure, formal jets and smooth profile changes

The conditional shell and jet arguments check [infinite.md §§1–2](../infinite.md). The shape parametrization, return-angle argument and completed perturbation proof are referee additions for independent review. No numerical sign or turning-point approximation is needed.

## Reduction and regularity

Use $a=A^2$, $x=\rho^2$, $\Phi=|B|^2$ as a flux profile and $P=p'+\Phi'/2$. Primes here refer to the rotational flux. For a shell, or in the formal jets at an infinite-order join, the vertical component of the acceleration gives
$$
 B(\psi_\rho/\rho+Px/2)=0.
$$
On axisymmetric scalars $B=bT$ with $b>0$. Hence the expression is a flux function $K$ (here a scalar), also formally by taking coordinates on a product of meridians. Put $f=\rho(K-Px/2)$, $c=x\Phi-a-f^2$. Then $\psi_\rho=f$, $\psi_Z^2=c$. On a monotone-radius arc, commuting the derivatives of $\psi$ gives
$$
 2c f_\psi-f c_\psi-c_\rho=0.
$$
Expansion divided by $2\rho$ gives $-E_2x^2/2+E_1x/2-E_0$ with $E_i$ as in [the brief script](../brief/isodynamic_jets.py). The coefficients vanish since $x$ ranges over an interval. This works in each formal degree using $(\rho,\psi)$ coordinates on the arc. Conversely the resulting first-order system is integrable wherever $c>0$, since the two graph lifts there commute. There $\Delta^*\psi=f_\rho-f/\rho+(x\Phi'-a')/2=-xp'-a'/2$.

On a regular compact joining meridian $G=|\nabla\psi|=\sqrt{x\Phi-a}>0$. Also $P\ne0$ by compactness and the normal acceleration, and $a>0$ by the zero-pairing argument. The vertical coordinate has extrema, so $f=0$ somewhere. Consequently $x_*=2K/P>a/\Phi$ and $2\Phi K-aP\ne0$. Orient flux so $P>0$ when convenient (reverse the rotation convention as needed). The cubic $c$ has exactly three simple real roots since $c(-\infty)>0$, $c(0)<0$, $c(x_*)>0$, $c(+\infty)<0$. At the two positive roots $x_\pm$, $f\ne0$ on the regular meridian. The two arcs are graphs with $dZ/d\rho=\mp f/\sqrt c$. They meet analytically by using the signed square root of distance to the root. Equivalently $\rho_{ZZ}=\tfrac12\partial_\rho(c/f^2)$ at fixed flux. Both radial extrema are nondegenerate. On an existing analytic meridian this follows also from $(T\rho)^2=c/G^2$ by differentiation and continuity. After each traversal between roots the vertical displacement is the same signed half integral, so closure forces
$$
 I=\int_{x_-}^{x_+}(K-Px/2)\,dx/\sqrt{c(x)}=0.
$$
Conversely $I=0$ closes the two reflected arcs without interior intersections since the numerator changes sign exactly once. In particular one gets a simple closed curve. If desired, the brief's proposed $I'=0$ even off closure follows on a simple-root patch by integrating $f/\sqrt c$ along a **fixed** contour enclosing only the two positive $\rho$ roots on a chosen square-root branch along the contour. The integral equals the real integral up to a fixed nonzero factor by deforming onto the cut. The flux derivative of the integrand is $-\partial_\rho(1/\sqrt c)$, which has zero contour integral since the branch returns to itself.

Scaling by a positive flux function gives the pressure law in [infinite.md:7–13](../infinite.md#L7) provided $p=p(\psi)$. It changes flux by $d\widetilde\psi=\lambda\,d\psi$. This normalizes to $\Phi=1$ and commutes with the ODE reduction, including in formal jets. In normalized flux one obtains
$$
 P'=3P^2/2,\qquad 2K'+aP'-a'P/2=4KP,\qquad aK'-a'K/2=K^2-1.
$$
The determinant in $(K',a')$ is $-K+aP/2\ne0$. Thus there is a unique analytic profile germ given the normalized values. Its positive $a$ has analytic square root with prescribed sign. Given a closed meridian, solve Grad–Shafranov with constant Dirichlet datum and the signed normal derivative of magnitude $G$ fixed by $f,\psi_Z$. The normal second derivative enters with coefficient one in orthonormal coordinates. Analytic Cauchy uniqueness glues local solutions into a collar of the compact curve. On an open arc the integrable system gives that same solution. Analyticity gives isodynamicity throughout. The regular nearby levels are nested closed curves. The same noncharacteristic recursion uniquely determines all formal jets. This justifies M181's jet identification up to flux factor, translation and choices of orientation, without any analyticity in the original transverse label.

## A closed family and its return angle

Here is an alternative to a validated numerical root search. Normalize $\Phi=1$. Write the three roots as $-m v,m(1-e),m(1+e)$ with $m>0$, $0<e<1$, $v>0$. Define $u=1+e\cos t$, $0\le t\le\pi$, and use brackets for averages with density $(u+v)^{-1/2}dt$ normalized to mass one. Coefficient comparison and $I=0$ give
$$
 L=(e^2+v+v^2/4)^{-1/2},\quad P=2L/m,\quad
 K=L(1-v/2),\quad a=mL^2 v(1-e^2),\qquad
 v+2e\langle\cos t\rangle=0. \tag{2}
$$
Indeed $L=Pm/2$ and $x_*/m=1-v/2$ by the root sum. Substituting $x=mu$ in the integral gives $\langle u\rangle=1-v/2$. At $v=0$ the left side of the last equation is strictly negative by the decreasing weight, and at $v=2e$ it is positive. Its derivative in $v$ exceeds one since the derivative of the average is the covariance of $\cos t$ with $-1/(2(u+v))$, strictly positive. Thus $v(e)$ is unique and real analytic on $(0,1)$. Conversely these data give a closed meridian for every such $e,m$. The zero $x_*$ of the numerator lies strictly inside, and $x_\pm-a=f(x_\pm)^2>0$ so the whole curve is regular. This proves shell existence by the preceding argument. It does not construct a nonvanishing magnetic axis.

The absolute azimuthal advance in one poloidal circuit is
$$
 |\Theta_{\rm ret}|=\oint\frac{|A|}{b\rho^2}\,dl
 =\sqrt a\int_{x_-}^{x_+}\frac{dx}{x\sqrt{c(x)}}
 =\sqrt{v(1-e^2)}\int_0^\pi\frac{dt}{u\sqrt{u+v}} . \tag{3}
$$
Here $dl=G\,|dx|/(2\rho\sqrt c)$ on each arc. This is analytic, positive and nonconstant as a function of $e$ since $0<v<2e$ implies a limit of zero at $e=0$. Along a normalized shell $e$ is analytic by the simple roots and cannot be constant on any subinterval. Otherwise $K$ and $aP$ would be constant by (2), so $a'=-3aP/2$. The two remaining profile equations then give $aP=16K/9$ and $1+K^2/3=0$, impossible. By the identity theorem (3) is nonconstant on every shell germ. In particular at each regular meridian there is a finite positive order of the first nonconstant return-angle jet. This is weaker than requiring a nonzero first derivative.

**Stronger first-derivative check for the line question.** In fact $de/d\psi$ cannot be zero even at a single point, since the same algebra with $K'=(aP)'=0$ there already contradicts the ODEs. To see that (3) has strictly positive derivative with respect to $e$, let $z=\cos t$, $\dot v=dv/de$. Differentiating the normalized average in (2) gives
$$
 (\dot v-v/e)\big(1-e\,{\rm Cov}(z,1/(u+v))\big)
 =e\,{\rm Cov}(z,(z+v/e)/(u+v))>0.
$$
The factor on the left exceeds one by monotonicity, and the right covariance is positive since the second argument is $(1-1/(u+v))/e$. Change variable to $d\theta=\sqrt{1-e^2}\,dt/u$ with $\theta(0)=0$, so $\theta(\pi)=\pi$ and $u=(1-e^2)/(1-e\cos\theta)$. Equation (3) becomes the integral of $(1+u/v)^{-1/2}$ over this fixed interval. At fixed $\theta$, $\partial_e\log u\le 1/(1+e)<1/e<\dot v/v$. Thus the integrand has strictly positive derivative throughout.

The same return jets apply to the smooth rotational reference at $j=\infty$. Scaling preserves line geometry, and regular flux changes preserve the first order of variation. The return integral depends smoothly on the meridian and fields, hence has the same jets as the model by the first section. In particular $|\Theta_{\rm ret}'(\xi)|\ge c\xi^k$ on a sufficiently small positive collar with constant sign of the derivative, for some integer $k\ge0$ by the weaker proof and with $k=0$ by the stronger one. This holds also for the **actual** field-line slope in a marking using poloidal turns as independent variable. Indeed the slope is determined by periods of the closed form $\iota_B\nu$ annihilating the field, $\nu$ the leaf area divided by the label gradient. These periods have the same jets as on the inner side by smoothness, and there the slope is the signed advance divided by $2\pi$. One may use the actual flux $\Psi$ for a common line or any regular label otherwise. This excludes open rational plateaus near the join. For a common line, $Bh=0$ and the zero action mean of $h$ therefore give $h=0$ by density of irrational tori. The zero mean follows by averaging $\mathcal L_K B^\flat=-h\,d\Psi$ along the action. This conclusion concerns the actual field, without needing that the reference is an equilibrium off the join.

## Smooth flat perturbations

Here are details completing the proposed construction for one-sided monotone perturbations. To distinguish it from the angle, denote the lane's defect $\Theta$ by $W$. Start with an analytic unit shell. Keep $p$ and change $a$ to $\hat a=a+\delta(\psi)$ near $\psi=0$, with $\delta$ smooth and flat, for example $e^{-1/\psi^2}$ on the chosen side and zero on the other. Choose the side or sign of the flux according to which interval should be angular. The same argument works on both sides.

Use a periodic variable $\vartheta$, plane position $r=(\rho,Z)$, unit tangent $T$, its positively rotated normal $N=(-T_Z,T_\rho)$, and speed $h_*=|r_\vartheta|$. Set
$$
 G=(\rho^2-\hat a+W)^{1/2},\quad V=1/G,\quad
 k=T_\vartheta\cdot N/h_*,\quad z=N_\rho/\rho .
$$
Solve with the original joining data and $W=0$ initially,
$$
 \partial_\psi r=VN,\qquad
 \partial_\psi T=(V_\vartheta/h_*)N,\qquad
 \partial_\psi h_*=-Vkh_*,\qquad
 \partial_\psi W=2V[(k+z)W+\rho^2 k-\hat a(k+z)-\rho^2 P G] . \tag{4}
$$
The first three equations preserve $|T|=1$ and $r_\vartheta=h_*T$ by differentiation. Thus $\nabla\psi=GN$ in the resulting collar. The last equation is equivalent to Grad–Shafranov. Indeed $\Delta^*\psi=NG-(k+z)G$ and $W=G^2+\hat a-\rho^2$. This derivation also gives M181's general defect identity with $\rho^2\Phi$ in place of $\rho^2$ and $P=p'+\Phi'/2$. It explains the absence of $\delta'$.

Use the real subspaces of bounded holomorphic periodic vector functions on $|\Im\vartheta|<s r_0$ with sup norm, $0<s\le1$. The initial data are analytic on a larger strip. Subtract the initial functions, and shrink $r_0$, the real time interval and a uniform ball about zero so that the denominators stay away from zero and the branch of the square root stays in its domain. The right side is affine in the first angular derivatives with uniformly bounded analytic coefficients on a larger ball of values. The Cauchy estimate gives a Lipschitz bound $C/(s-s')$ from the ball in $s$ to $s'<s$, including the coefficient differences multiplying the derivatives. The value at zero is uniformly bounded. The time dependence is continuous. These are (1)–(2) of [Baouendi and Goulaouic, §1, statement of Nishida's theorem](https://www.numdam.org/item/JEDP_1977____1_0.pdf#page=3). Its solution on a smaller strip for small real times is smooth in time on still smaller strips by differentiating (4) successively, using finitely many intermediate strips per order. The maps remain embedded and regular by compactness and $C^1$ closeness to the unperturbed collar. Every transverse jet is unchanged by the flat forcing.

For the remainder let $t=|\psi|$ and $D(t)=\int_0^t|\delta(\pm v)|\,dv$, using the chosen side. Compare the two solutions on a common fixed strip, with both bounded. Their difference in any smaller fixed strip is $O(D(t))$. In detail the integral inequality for the difference has source $\le C D(t)$ (evaluate the changed coefficients on the unperturbed solution with bounded derivatives), and Volterra term with Lipschitz constant $C/(s-s')$. For its $j$th iterate split a fixed strip loss $d$ into $j$ equal parts. The factor is at most $(Cj/d)^j t^j/j!$. The series converges for $t<d/(2eC)$, and the same bound on the remaining iterate times the uniform bound tends to zero. Another fixed strip loss controls all needed angular derivatives. Thus displacement contributions to the final integrated $W$ are $O(tD(t))$.

At the unperturbed data the coefficient of $\delta$ in the last equation divided by $\rho^2$ is
$$
 \frac{-2(k+z)+\rho^2P/G}{G\rho^2}
 =-\frac{2K-aP}{(\rho^2-a)^2}.
$$
Use $G^2 k=az+\rho^2PG$ and $Gz=K-xP/2$ for the equality. Coefficients may be frozen at the join with integrated error $O(tD(t))$. Quadratic forcing gives the same error by flatness, and changing the final denominator $\rho^2$ to its initial value also costs this much. Consequently on each leaf in normal-flow coordinates
$$
 |B|^2=1-\frac{2K_0-a_0P_0}{(\rho_0(\vartheta)^2-a_0)^2}
 \int_0^\psi\delta(u)\,du+O_{C^j}(tD(t))
$$
for every fixed $j$. For one-sign forcing nonzero throughout the punctured side the integral has modulus $D(t)>0$. Its coefficient is nonconstant by regularity and closure. Two fixed angles now prove variation on **every** sufficiently close leaf on that side. Rotation acts by translations in joint angles, so this is angular strength. The resulting example is rotational. The argument even permits sign-preserving nonmonotone forcing.

## Source scope

The [Bishop–Taylor abstract](https://www.microsoft.com/en-us/research/publication/degenerate-toroidal-magnetohydrodynamic-equilibria-minimum-b/?lang=ko-kr) describes the multiplicity statement and [Schief's abstract](https://doi.org/10.1017/S0022377803002472) discusses pressure freedom and recovery of Palumbo's configuration. [Peralta-Salas and Slobodeanu, introduction and Appendix A](https://arxiv.org/pdf/2606.13462) discuss gaps in the older axisymmetry argument and work in the analytic setting. None is used as a uniqueness or existence premise here. The only specialized existence input for (4) is the real-time Banach-scale theorem linked above.
