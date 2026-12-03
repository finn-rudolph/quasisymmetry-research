# One flux-normal Codazzi equation on an area-preserving elliptic pressure tube

**Evidence.** CLAIM with an analytic construction, internally checked. This strengthens the first sharpness example of [the two-equation theorem](flux_tori.md) to a filled tube. The non-Killing field has constant speed on each of its own orbits. The induced metric and connection on the core agree with those of an embedded Euclidean unit circle. Stellarator parity and \(P'(0)\ne0,\ F(0)=1\) hold. Here \(\nu\) is the normal to the pressure torus. The equation retained on the regular tori is \(\operatorname{Ric}(\nu,K)=0\).

## A circularly symmetric background with prescribed magnetic return

Write \(I=(x^2+y^2)/2=r^2/2,\ \theta=\arg(x+iy)\), and \(t\bmod2\pi\). Let \(P_0=5/2,\ D_0=-9/2\). Set \(F(I)=\sqrt{1+2D_0 I}\); thus \(FF'=D_0\). Choose a positive analytic \(l=L(x)\) near zero satisfying
\[
 x L'=p(L),\qquad p(v)=v(2+P_0v^4+D_0v^2),\qquad L(0)=L'(0)=1 .
\]
Such a solution exists on a real interval: \(p(1)=0,\ p'(1)=1\), so \(1/p(v)-1/(v-1)\) is analytic there. Invert \(x=(v-1)\exp\int_1^v(1/p(z)-1/(z-1))\,dz\).

Take a positive function \(j(r,\theta)\) such that
\[
 \partial_r j=g_1(r)l^4 j,\qquad j(0,\theta)=1,\qquad
 \langle l j\rangle_\theta=1/F(I).
\]
There is a genuine analytic solution. With \(l=L(r\cos\theta)\), use the explicit right hand side
\[
 g_1(r)=
 \frac{\partial_r(1/F(r^2/2))-\langle (\partial_r l)j\rangle_\theta}
      {\langle l^5 j\rangle_\theta}.
\]
This preserves the prescribed mean by differentiation. It is a regular analytic ODE near the initial value in the Banach algebra of continuous periodic functions of \(\theta\): multiplication and averaging are bounded and the initial denominator is one. The usual Picard proof applies also on a small complex \(r\)-disk, where the right hand side is bounded and locally Lipschitz. Reflection \((r,\theta)\mapsto(-r,\theta+\pi)\) and uniqueness give \(g_1(r)=r G(r^2)\) with \(G\) analytic. Explicitly
\[
 j=\exp\!\left[r^2\int_0^1 zG(z^2r^2)L(zx)^4\,dz\right].
\]
Thus \(j=1+r^2 J(x,r^2)\) with \(J\) analytic; in particular the polar metric below extends analytically in Cartesian coordinates. Define \(P'(I)=P_0-rg_1(r)\). This is an analytic pressure profile with \(P'(0)=5/2\).

Use the background metric, circle field and magnetic field
\[
 g_0=l^2(dr^2+r^2j^2d\theta^2+dt^2),\qquad K=\partial_t,\qquad
 B=(l^3j)^{-1}\partial_\theta+F l^{-2}\partial_t .
\]
The term \((j^2-1)r^2d\theta^2\) is analytic since \(r^2d\theta=x\,dy-y\,dx\) and \(j^2-1\) is divisible by \(r^2\). The oriented volume is \(l^3j\,dt\wedge dI\wedge d\theta\), the contraction \(i_Ki_B\mu=dI\), and the magnetic dual is \(\alpha=a+Fdt\) with \(a=r^2j\,d\theta/l\). To check the pressure equation divide the coefficient of \(dI\wedge d\theta\) in \(da\) by \(j/l\). The result is
\[
 2+r\,\partial_r\log j-r\,\partial_r\log l
     = -P' l^4-FF'l^2.
\]
This uses exactly the ODE for \(L\) and \(\partial_r\log j=g_1l^4\). It is the base equation \(da=-(P'+F'v)\omega\) with \(\omega=l^3j\,dI\wedge d\theta,\ v=F/l^2\). The torus area is invariant. On each circle the meridional arclength is \(du=rlj\,d\theta\), the normal lapse for \(I\) is \(N=l/r\), and \(B^u=r/l^2\). The magnetic advance per \(\theta\)-circuit is \(\int Flj\,d\theta=2\pi\).

## A smooth nonzero mode of the shift

Let \(\xi=\theta+\delta(x,y)\) with \(\partial_\theta\xi=Flj\). The mean of \(Flj\) is one. The mean-zero primitive \(\delta\) of \(Flj-1\) is analytic on the disk, for example by integrating the analytic function at the rotated points \(R_v(x,y)\) against the bounded kernel \((v-\pi)/(2\pi)\), \(0\le v\le 2\pi\). Integration by parts verifies the derivative. Since the integrand \(Flj-1\) is even in \(\theta\), \(\delta\) is odd. On a fixed torus \(\xi'=F/r\) in arclength \(u\).

Set \(m=B^u/F=r/(Fl^2)\). Add the following real vector as tangential shift per unit \(I\):
\[
 A=\Im\{e^{it} w(\partial_u-m\partial_t)\},
 \qquad w=r^2l^2 e^{-i\xi}.
\]
In disk coordinates this is the analytic vector
\[
 A=\Im\{(x-iy)e^{i(t-\delta)}\}
            \left[(l/j)\partial_\theta-(r^2/F)\partial_t\right],
 \qquad \partial_\theta=-y\partial_x+x\partial_y .
\]
It is perpendicular to \(B\). Define \(g(X,Y)=g_0(X+dI(X)A,Y+dI(Y)A)\). Since \(A(I)=0\), this pointwise map has determinant one and fixes \(B\), and \(g_0(A,B)=0\) keeps the magnetic dual unchanged. In particular \(g\) satisfies the same full pressure system, with the same area metric on the tori. The shift varies genuinely in \(t\), so \(K\) is not Killing on any punctured tube.

For the first Codazzi equation in (3) of [flux_tori.md](flux_tori.md), the mode obeys \((mw)'=-i w/l^2\), where the prime on this line means \(u\)-derivative. Thus \(H_{12}=i w/N,\ H_{11}=w'/N\); the claimed first equation holds because \(l/N=r\) is constant on the torus. The mean second fundamental form has zero \(ut\) entry in any \(t\)-independent meridional parametrization, so it also obeys this first equation. This verifies \(\operatorname{Ric}(\nu,K)=0\). The other component cannot hold throughout, by the two-equation theorem and the nonconstant shift.

The strength is \(E=r^2/l^4+F^2/l^2\). It has \(dE=-2\,dx\) on the axis and \(d(BE)=2\,dy\) there, since \(B\) acts by \((l^3j)^{-1}\partial_\theta\) on disk functions. The strength varies on all sufficiently small regular tori. The axis is a definite critical curve of \(I\), and the flux \(\int dI/F\) of the \(u=K/F\) normalization in (S) has the same definite normal Hessian there. The involution \((t,x,y)\mapsto(-t,x,-y)\) is isometric and reverses \(B,K\): the real scalar multiplying the brackets in the disk formula for \(A\) is odd, and the two angular fields both change sign.

Finally \(g-g_0\) and its first derivatives vanish on the core, by the disk formula for \(A\). The metric \(g_0\) there has the same first derivatives as \(L(x)^2(dx^2+dy^2+dt^2)\). Consequently its unit tangent has acceleration \(-\partial_x\) and \(\partial_x,\partial_y\) are normal-parallel along the core. Its Euclidean development is the unit circle of length \(2\pi\), with closed matching frame. The usual normal exponential charts then identify the full metric and Levi-Civita connection on the core. The tube itself is curved. This example concerns the pressure problem; in vacuum, orbitwise constant speed on a matched Euclidean elliptic core is already excluded by X65.
