# Returning the closed-line examples to volume coordinates

The active-pressure examples of [pressure.md](pressure.md) and [helical.md](helical.md) do solve a volume immersion system with fixed straight slope, after their profiles have been determined. They use different profiles and a different slope range from the specified small perturbations of [EPT](https://arxiv.org/pdf/2611.21574). Here is the coordinate change through the core. Evidence level **CLAIM**.

Take $\psi$ equal to the enclosed magnetic flux of a section divided by $2\pi$, and choose $\alpha$ on the label disk by normalizing the density of
$\Omega=\epsilon^2 a(S)e^\mu dy_1\wedge dy_2=d\psi\wedge d\alpha$ as in [isolation.md](isolation.md). In the Morse chart there the angular factor is Cartesian smooth at the core after subtracting the polar angle. The flux $\psi$ is smooth with a simple zero as a function of the squared radius there: the average of the positive Cartesian density is a smooth function of squared radius by averaging Taylor expansions to every order.

Put $H=1+2u S$, $\nu=a/H$, and
\[
         T_0=\tau+\frac{2u P}{m H},\qquad
         \rho=\int_0^\psi\frac{1}{\nu(\psi')}\,d\psi'.
\]
Here $P=T^{-1}QF$ in pressure.md. Since $\partial_\tau T_0=h/H>0$, this gives a time circle with $B=\nu\partial_{T_0}$ and
$d{\rm Vol}=d\rho\wedge d\alpha\wedge dT_0$. Set $j=\operatorname{curl}B$. It is tangent to $\rho$ and commutes with $B$ by force balance. On each torus it therefore has the form
\[
                j=\frac{p_\rho}{\nu}\partial_\alpha+
                                  j^{T_0}(\rho,\alpha)\partial_{T_0}.
\]
Indeed contracting the volume form with $j$ and then $B$ gives $dp$. The first coefficient is nonvanishing by the pressure law and the smooth radial coordinate. For the centered angular primitive define
\[
 T_1=T_0+\partial_\alpha^{-1}
       \left[\frac{\nu}{p_\rho}
                  \big(\langle j^{T_0}\rangle_\alpha-j^{T_0}\big)\right].
\]
The subtracted coefficient is Cartesian smooth through the axis, since $j^{T_0}=dT_0(j)$, and the primitive is rotation convolution. Hence this is a smooth shear of the time origin preserving volume and leaving the time derivative of the flow unchanged. Both $B,j$ now have constant components on each level. Finally set
\[
            \Theta=\alpha+m T_1,\quad \zeta=T_1,\qquad
        B=m\nu(\partial_\Theta+m^{-1}\partial_\zeta).
\]
The map from Cartesian disk variables $\sqrt{2\rho}(\cos\Theta,\sin\Theta)$ and $\zeta$ to space is a smooth solid-torus embedding including the axis, by the positive radial ratio, integral spin and smooth phase adjustments. Its volume density is one and its pulled-back current is invariant under both angular actions. This verifies the volume formulation even at exact resonance of many Fourier characters. In the positive meridian and preferred longitude the slope in this representation is $1/m$. We do not deduce an EPT right inverse at that slope. The proofs instead use action, the tunable pressure law and the regular projected inverse in pressure-inverse.md.

