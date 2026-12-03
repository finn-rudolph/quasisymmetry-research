# A smooth filled pressure tube escaping the analytic one-component theorem

**Evidence.** CLAIM with an explicit analytic calculation on the punctured tube and a smooth extension proof, internally checked and awaiting referee review. The example has an elliptic axis whose metric and connection match a Euclidean circle, rank two throughout, closed magnetic lines, and a free circle action preserving the area of each flux torus. The ambient curvature satisfies the meridional equation \(\operatorname{Ric}(\nu,U)=0\) from [the analytic criterion](one_component.md). The circle generator has nonzero strain arbitrarily close to the axis. Its strain vanishes to every order on the axis.

## Coordinates and equilibrium data

Let \(R>0\), \(0<\epsilon<R\). Take \(x=r\cos\theta,\ y=r\sin\theta\) on the disk \(r<\epsilon\), let \(I=r^2/2\), and let \(t\) have period \(2\pi\). Use
\[
 l=R+x,\quad F(I)=\sqrt{R^2-2I},\quad
 K=\partial_t,\qquad B=l^{-1}\partial_\theta+F l^{-2}\partial_t,\qquad
 \mu=l\,dt\wedge dI\wedge d\theta=l\,dt\wedge dx\wedge dy.
\]
Here \(\partial_\theta=-y\partial_x+x\partial_y\), so all data extend analytically to the core. The fields commute and preserve \(\mu\), and \(i_K i_B\mu=dI\). Set
\[
 q=r^2d\theta^2+l^2dt^2,\qquad N=1/r,\qquad
 B^\flat=Fdt+(r^2/l)d\theta+e\,dI .
\]
The one-form \((r^2/l)d\theta=(x\,dy-y\,dx)/l\) is regular on the disk. In X76's notation \(\Psi=I,\ \omega=l\,dI\wedge d\theta,\ \alpha=B^\flat,\ v=F/l^2\). The scalar \(e\) is determined by the horizontal equation \(da=-(P'+F'v)\omega\), giving
\[
 \partial_\theta e=\partial_I(r^2/l)+(P'+FF'/l^2)l
                   =R/l^2+P'l.
\]
Indeed \(FF'=-1\) and \(r\cos\theta=l-R\). Choose
\[
 P'(I)=-R/(R^2-2I)^{3/2}.
\]
This gives zero angular mean on the right side, since
\(\langle l^{-2}\rangle_\theta=R/(R^2-r^2)^{3/2}\) and
\(\langle l\rangle_\theta=R\). One can obtain the first integral by differentiating \(\langle(R+r\cos\theta)^{-1}\rangle_\theta=(R^2-r^2)^{-1/2}\) in \(R\). Take the zero-mean angular primitive \(e\). It is analytic in \(x,y\): in a convergent expansion in \(z=x+iy,\bar z=x-iy\) the mean-zero condition removes the terms \(z^m\bar z^m\), and angular integration divides each remaining coefficient by \(i(m-n)\) on \(z^m\bar z^n\). In particular \(e=O(r)\). This proves
\[
   d\alpha=-P' i_K\mu-F'i_B\mu .
\]
Any positive metric with the stated volume and magnetic dual therefore satisfies the full profile equations, with nonzero pressure derivative. In the pressure normalization \(B\times u=\nabla p\) the symmetry field is \(u=P'(I)K\) and \(p=P(I)\). If one uses the normalization \(g(B,u_o)=1\) instead, take \(u_o=K/F\), \(d\psi=dI/F\), with the profiles re-expressed in \(\psi\): the coefficient of \(u_o\) in the current is \(-P'F\), and that of \(B\) is \(-F'\). The disk core is a nondegenerate elliptic pressure axis in either flux coordinate.

## Shift satisfying the meridional curvature constraint

In the coordinate order \((I,\theta,t)\) form the metric
\[
       g=N^2dI^2+q_{ij}(dx^i+A^i dI)(dx^j+A^j dI),
                  \qquad (x^1,x^2)=(\theta,t).
\]
Its volume is \(\mu\); its restriction to the flux tori is \(q\). On \(r>0\) put \(u=r\theta\) for meridional arclength on each fixed torus and \(b=r/l\), so \(B=b\partial_u+(F/l^2)\partial_t\), \(Nlb=1\). Define
\[
 \begin{split}
 A&=(e/F)\partial_t+
        \Re\!\left[e^{it}w(r,\theta)
                 \big(\partial_u-(b/F)\partial_t\big)\right],\\
 w&=\frac{e^{-1/r^2}}{l}
    \exp\!\left(i\left[\frac{2F}{r}\sin\theta
                   -F\int_0^\theta\frac{d\sigma}{R+r\cos\sigma}\right]\right).
 \end{split}                                                        \tag{1}
\]
The nonzero mode of the shift is perpendicular to \(B\), so \(q(B,A)=e\) and the metric dual is exactly the prescribed \(\alpha\). The period integral of \(F/(R+r\cos\theta)\) is \(2\pi\); hence \(w\) is single-valued on each torus. The same integral is the advance of \(t\) in one positive \(\theta\)-circuit of \(B\), so every magnetic line closes.

To verify the curvature use \(U=\partial_u\), \(\nu\) the outward unit normal, and \(L=(\partial_I q-\mathcal L_A q)/(2N)\), computed in the fixed \((\theta,t)\) coordinates before passing to arclength on the given torus. At \(A=0\) the metric is \(dr^2+r^2d\theta^2+l^2dt^2\), the Euclidean tubular metric on a circle of radius \(R\) in its usual polar normal coordinates. Its Codazzi tensor vanishes. The contribution of the mean shift \((e/F)\partial_t\) to \(L\) has only a \(ut\) component in arclength coordinates, independent of \(t\). Thus it preserves the meridional Codazzi equation
\[
          (\nabla^q_uL)_{tt}-(\nabla^q_tL)_{ut}=0.
\]
Indeed, for such a tensor both terms vanish in \(q=du^2+l^2dt^2\). The equation is linear in the shift for fixed \(q,N\).

For the remaining shift use the single-mode calculation in [flux_tori.md](flux_tori.md), eq. (3), with \(k=1,\ J=r,\ c=1\). In its polar form the required equation is
\[
 \partial_\theta w=
 \big(3\partial_\theta\log N-\partial_\theta\log l-iJM\big)w,\quad
 JM=F NJ/l+2F N^2\partial_\theta\!\left(l_\theta/(JN)\right)
    =F/l-2F\cos\theta/r .
\]
Differentiating (1) gives this equation, including the amplitude since \(N\) is constant on the torus. Therefore \(\operatorname{Ric}(\nu,U)=0\) for every \(r>0\), equivalently the smooth contraction \(\operatorname{Ric}(\nabla I,\nabla I\times K)\) is zero throughout the tube. This verification imposes only the meridional Codazzi component; it leaves the component with \(K\) free.

## Smoothness, the matched axis, and sharpness

In Cartesian disk coordinates the part of \(g\) supplied by the mean shift is the Euclidean tubular metric with \(dt\) replaced by \(dt+(e/F)dI\). Since \(dI=x\,dx+y\,dy\) and \(e=O(r)\), the difference is \(O(r^2)\) in its Cartesian coefficients. Hence this part is analytic and has the Euclidean metric and its first derivatives on the core.

The full shift in (1) is smooth on the punctured disk. Derivatives of any fixed order of the phase on angular coordinate patches grow at most polynomially in \(1/r\). This follows directly from \(F>0,\ l\ge R-\epsilon\), the integral formula on bounded \(\theta\)-intervals, and \(\partial_x,\partial_y\) expressed using \(\partial_r,r^{-1}\partial_\theta\). Changing angular patches changes the integrated phase by a multiple of \(2\pi\), so the exponential and all its derivatives agree. The factor \(e^{-1/r^2}\) dominates every negative power of \(r\), including the factors in \(\partial_u=r^{-1}\partial_\theta\), the polar coframe and their derivatives. Consequently all metric coefficients introduced by this harmonic and all their derivatives extend by zero on the Cartesian axis. The extended metric is positive there by its Euclidean value, as well as on \(r>0\) by its positive lapse and positive leaf metric. Its first derivatives on the core give the same Levi-Civita connection as that of the embedded Euclidean circle.

Here \(E=|B|^2=(r^2+F^2)/l^2=R^2/l^2\) and \(B(E)=2R^2 y/l^4\). Their base differentials are independent throughout the disk. The speed \(|K|=l>0\) is invariant and has \(dl=dx\) at the core. The induced area of every torus is invariant. On every regular torus the shift has a nonzero \(t\)-harmonic, so \(\mathcal L_Kg\) is nonzero somewhere there. If the second flux-normal Codazzi equation also held throughout any annular neighborhood, [the smooth two-component theorem](flux_tori.md) would force \(K\) Killing. Thus the ambient curvature is nonzero arbitrarily close to the axis.

The coefficient \(w\) exhibits the singular angular phase and zero Taylor series required by the [one-component theorem](one_component.md). Its size is positive on every regular torus. This distinguishes analytic and smooth bundle metrics even for a matched circular core and an analytic magnetic field, magnetic one-form, and pressure profile in the displayed coordinates. The metric is curved; this is a sharpness example for the curvature subsystem, not a Euclidean equilibrium.
