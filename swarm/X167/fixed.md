# A fixed outer torus and infinitely many independent interior changes

**CLAIM.** For the fixed-boundary question in [3](../../OPEN_QUESTIONS.md#3-how-large-is-the-space-of-equilibria-without-imposing-quasisymmetry), there is a single smooth nonaxisymmetric equilibrium with nonconstant pressure through which smooth families of exact solutions have arbitrarily many independent parameters, even modulo rigid motions and pressure shifts. The **outer torus, magnetic axis and every geometric flux torus are the same**. Both $B$ and $p$ remain unchanged outside a compact subannulus of an interior rotational region. One may keep the entire sheared QA interval in [2.a](result.md) fixed, with the same field on it, so the conclusion also holds with the constraint in 3.a.

This application only needs one nonrotational example from [filling.md](filling.md), with a fixed outer leaf as boundary. Its open vacuum core has $B=\nabla\phi$, where $\phi$ is azimuth. Use [winding.md](winding.md) if a positive toroidal component throughout is desired. We will change the core once to obtain a base with room for compactly supported variations. Thereafter every member, including that base, has the same nested tori. The choice of foliation in the vacuum was free. The new field variations can be detected by *strength at fixed points*.

The local ingredients are the isodynamic meridians in [M181's review](../M181/review/shells.md#reduction-and-regularity) and the constant in the squared toroidal coefficient in [C8's R3](../C8/NOTES.md#L122). I give the details here to verify the signs, the existence of a sufficiently small closed annulus and the gluing. No isodynamic leaf is needed in the final insert.

## 1. The local profile freedom

We need a meridional annulus in the vacuum disk with analytic nested closed curves $\psi=\mathrm{const}$, $|\nabla\psi|>0$, and profiles $a(\psi)>0$, $P(\psi)>0$ such that
$$
 |\nabla\psi|^2=\rho^2-a(\psi),\qquad
 \Delta^*\psi=-\rho^2 P(\psi)-a'(\psi)/2.                   \tag{1}
$$
Here $\Delta^*=\partial_\rho^2+\partial_z^2-\rho^{-1}\partial_\rho$ in the cylindrical convention of [closed.md](closed.md). Section 2 supplies such an annulus. Write $\psi_o$ for its outer value. Take any real smooth function $w(\psi)$ supported strictly inside the interval and put
$$
 \begin{split}
 I_w&=\sqrt{1+a w^2},\\
 B_w&=\frac{w}{\rho}(-\psi_z\partial_\rho+\psi_\rho\partial_z)
                             + I_w\nabla\phi ,\\
 p_w&=p_{\rm vac}+\int_{\psi_o}^{\psi} P(t)w(t)^2\,dt
                                      -\tfrac12 w(\psi)^2 .
 \end{split}                                                 \tag{2}
$$
The field is divergence free and tangent to the indicated tori. Applying curl directly as in [filling (3)](filling.md#2-a-transition-from-a-vacuum-core) gives
$$
 (\nabla\times B_w)\times B_w
 =-\frac{w^2\Delta^*\psi+w w'|\nabla\psi|^2+ I_w I_w'}{\rho^2}
        \nabla\psi
 =(P w^2-w w')\nabla\psi=\nabla p_w.
$$
This formula involves no division by $w$. In particular the constant **1** under the square root leaves the force unchanged and makes the field equal to $\nabla\phi$ at both ends. The strength satisfies
$$
 |B_w|^2=w^2+\rho^{-2},                                      \tag{3}
$$
so it varies on each rotational torus. The field never vanishes and has positive toroidal component. The pressure equals the original vacuum value near the outer edge and is constant near the inner edge. Fill the smaller disk with the same toroidal vacuum field and that inner constant pressure.

## 2. Existence and placement of the annulus

Here is a verification of the closed-curve argument from [M181's shell calculation](../M181/review/shells.md#a-closed-family-and-its-return-angle). Put $x=\rho^2$ and
$$
 f=\rho(K-Px/2),\qquad c=x-a-f^2 .
$$
An integrable first-order system for (1) is $\psi_\rho=f$, $\psi_z=\pm\sqrt c$ on arcs with $c>0$. The compatibility identity is
$$
 2c f_\psi-f c_\psi-c_\rho=0
$$
where the partial derivatives hold the other variable $\rho$ or $\psi$ fixed. Dividing the left side by $2\rho$ gives
$$
 (x-a)(K'-xP'/2)+(a'/2)(K-xP/2)-1+(K-xP/2)(K-3xP/2).
$$
It vanishes identically in $x$ provided
$$
 P'=3P^2/2,\qquad 2K'+aP'-a'P/2=4KP,\qquad
 a K'-a'K/2=K^2-1 .
 \tag{4}
$$
The last two rows solve for $K',a'$ when $K-aP/2\ne0$. The first-order system then has local analytic solutions at $c>0$ by the commuting vector fields $\partial_\rho+f\partial_\psi$ and $\partial_z\pm\sqrt c\,\partial_\psi$. They satisfy (1) since $\psi_{zz}=c_\psi/2$ and $f_\rho-f/\rho=-xP$.

Choose any point $(\sqrt m,z_c)$ in the open vacuum disk, $m>0$. Fix $0<e<1$ sufficiently small. Set $u=1+e\cos t$, $0\le t\le\pi$, and choose $0<v<2e$ such that
$$
 \int_0^\pi\frac{v+2e\cos t}{\sqrt{u+v}}\,dt=0.
 \tag{5}
$$
At $v=0$ the integral is negative by pairing $t$ with $\pi-t$, and at $2e$ it is strictly positive. Prescribe at $\psi=0$
$$
 L=(e^2+v+v^2/4)^{-1/2},\quad P=2L/m,\quad
 K=L(1-v/2),\quad a=mL^2 v(1-e^2).
$$
Then
$$
 c=m L^2 (x/m+v)\big(e^2-(x/m-1)^2\big)
$$
at this level. Between the two positive roots $x_\pm=m(1\pm e)$, $f$ changes sign once from positive to negative, vanishing at $x_*=2K/P$. Thus $x_*-a=c(x_*)>0$ and $K-aP/2>0$. At both endpoints $f\ne0$. The gradient magnitude $\sqrt{x-a}$ is positive on the whole interval, and (4) has an analytic solution near zero with $a,P>0$.

Form two reflected arcs through the endpoints at height $z_c$ with slopes $dz/d\rho=\mp f/\sqrt c$. Indeed $\int f\,d\rho/\sqrt c$ over the interval is zero by (5), using $x=mu$. Its partial integral from the left is positive in the interior. Thus the arcs give a simple closed curve. At each simple root the integral is a nonzero constant times the square root of distance to the root times an analytic unit, so the reflected arcs meet analytically and regularly. The curve lies arbitrarily close to the chosen point as $e\to0$. Its radial extent is $O(e\sqrt m)$, and after $x=mu$ the absolute variation of height is bounded by
$$
 \frac{\sqrt m}{2}\int_0^\pi
              \frac{|e\cos t+v/2|}{\sqrt{1+e\cos t+v}}\,dt
          =O(e\sqrt m).
$$
Consequently it and its interior fit in a ball strictly inside the vacuum disk.

Use this curve as zero Dirichlet data and choose the signed normal derivative giving $\psi_\rho=f,\ \psi_z=\pm\sqrt c$ on the two arcs, pointing inward. These are analytic Cauchy data since the magnitude is $\sqrt{x-a}$ and the orientation is consistent at the endpoints. Solve the second equation in (1) by analytic Cauchy–Kowalevski in signed normal distance, with coefficient one on the pure second normal derivative. Compactness and analytic uniqueness give an annulus. On an open subarc the commuting first-order system gives the same solution by Cauchy uniqueness. Indeed its initial zero level follows the prescribed graph by uniqueness of the slope equation. The first identity in (1) therefore holds on the entire connected annulus by analyticity. After shrinking, the regular levels are nested simple closed curves. This proves existence of (1).

For the global foliation retain a thin closed annulus of these levels and use $-\psi$ plus a constant as increasing label there. There is a smooth nested filling of the inner disk by the squared-radius construction in [filling §4](filling.md#4-exact-adjustment-and-gluing), giving a circular magnetic axis. Between the annulus and the original outer vacuum edge the planar region bounded by two nested smooth Jordan curves is a smooth annulus, by the classification of compact orientable surfaces with boundary. Choose product coordinates and an increasing affine label on its interval, matching the two boundary values. At either boundary the prescribed neighbouring label extends across it smoothly, with strictly positive derivative in the product interval coordinate. Match that extension by interpolation in the logarithm of distance to the edge as in [filling §4](filling.md#4-exact-adjustment-and-gluing). Explicitly the difference of labels is $O(d)$ in product distance $d$ to the edge, so the derivative error from a cutoff with $|d\chi'(d)|$ small is arbitrarily small. The remaining derivative is a convex combination of positive derivatives. Choose disjoint collars at the two ends. Revolve these curves. The field is $\nabla\phi$ throughout the connecting vacuum regions, and all labels there are rotational. Pressure is a smooth function of this one regular global label off the axis and constant near the axis. The choice of labels is made once, independently of $w$.

## 3. A family supported in a fixed interior interval

Take $w_0$ nonnegative with compact support in the annulus and identically $w_*>0$ on a neighbourhood of a nontrivial closed label interval $K_0$ in its interior. Use as parameters all small real smooth $h$ supported in $K_0$ with
$$
 \int_{K_0} P(t) h(t)\,dt=0 .
$$
This is infinite-dimensional. For instance take $h=g'/P$ with $g$ smooth and supported in the interior. Replace $w_*$ on its constant subband by $\sqrt{w_*^2+h}$ and leave $w_0$ unchanged outside. On the support take $|h|<w_*^2/2$. The two pressure profiles agree off $K_0$ by the zero integral, and so do the fields. The base has active pressure on $K_0$ by $p_{\psi}=P w_*^2$ there. The same is true for small $C^1$ parameters. The outer nonrotational field and the selected QA interval, the vacuum connectors, the axis and the boundary have remained fixed. In particular all these equilibria satisfy the actual field asymmetry requirement of Question 2.

The parameter is recovered by $|B_h|^2-|B_0|^2=h(\psi)$ on the fixed annulus, where $B_0$ here means the field with $w=w_0$. This gives a continuous inverse by restriction to a smooth transverse section, as well as injectivity of the differential. The formulas are smooth in every finite-dimensional parameter family and also give a $C^1$ construction for small $C^1$ parameters with this support and moment constraint.

For clarity the variations are independent modulo rigid motions and pressure shifts. A pressure shift identifying two members must vanish since the outer boundary value is fixed. Take $w_0$ sufficiently small and then $h$ sufficiently small that the pressure throughout the insert and inner disk stays close to $p_{\rm vac}$. Choose a fixed pressure value in the original sheared QA interval separated from that range. It is attained on exactly one torus by strict monotonicity of the entire original active profile. A rigid motion identifying two solutions must map this common rotational torus to itself. Its unique axis of rotation and its area centroid are preserved, as in [closed §3](closed.md#3-from-the-linearization-to-exact-loss-of-symmetry). The nonzero directed toroidal and meridional components there exclude reversal of either marked cycle. Equivalently the nonzero azimuthal speed forces preservation of the sense of $\phi$, and reflection of the meridian about a horizontal line would reverse its directed poloidal flow. Thus the only remaining motions are axial rotations, which leave the insert unchanged. Formula (3) forces equality of $h$. At the infinitesimal level any compensating Killing field must commute with the common exterior field, so it is zero by the rotation test on that exterior. A pressure shift vanishes there too.

This gives independent smooth variations through one fixed nonsymmetric solution at every finite rank and fixes the entire torus foliation as well as the outer torus. It does not assert that the space of all solutions has a manifold structure, or give such a family for an arbitrarily prescribed boundary.
