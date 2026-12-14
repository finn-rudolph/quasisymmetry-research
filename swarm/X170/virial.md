# The rotational mean of a constant-factor Beltrami field

**CLAIM, internal proof.** This further restricts (1) in [azimuth.md](azimuth.md), using the whole enclosed solid. An axisymmetric constant-factor Beltrami field with nonzero toroidal component and constant strength on a bounding torus of revolution obeys a **strict interior reversal** and a **logarithmic aspect bound**. In particular, in the transverse $N\ne0$ case of that note with constant nonzero factor, the original field must reverse its physical toroidal component somewhere inside. If the toroidal flux has the sign of its boundary component, then
$$
 \frac{\rho_{\max}}{\rho_{\min}}>\sqrt{\mathrm e},
 \qquad
 \pi |M/N|>\sqrt{\mathrm e-1}-\arccos(1/\sqrt{\mathrm e}).
                                                                  \tag{1}
$$
Here $\rho_{\min},\rho_{\max}$ are the extreme distances to the rotation line on the torus. The flux sign holds in a nested filling with finite transform throughout the enclosed regular levels. There is no restriction on shear in this argument.

## 1. A meridional identity

Let $D$ be the meridian disk of the torus of revolution, use $r=\rho>0,z$ on the disk, and denote the rotational average of the field by $b$. It solves $\operatorname{curl} b=\lambda b$ in the solid. Suppose $\lambda\ne0$, $b$ tangent on the surface, $|b|=b_*>0$ there, and $G=r b_\phi$ has constant nonzero boundary value $G_0$. These conditions follow for the average in [azimuth.md, (1)](azimuth.md), with $G_0$ the mean of $w$ and $b_*=|G_0|\sqrt C$. The average is allowed to vanish at interior points.

In cylindrical components
$$
 b_r=-G_z/(\lambda r),\qquad b_z=G_r/(\lambda r),\qquad
 \partial_r(G_r/r)+\partial_z(G_z/r)+\lambda^2 G/r=0 .
$$
The divergence-free stress $b\otimes b-(|b|^2-b_*^2)\mathrm{Id}/2$ has zero traction on the boundary. Testing with affine vector fields and tracing gives
$$
                \int b\otimes b\,dV=b_*^2\,\mathrm{Vol}\,\mathrm{Id}.
                                                                  \tag{2}
$$
Use unweighted area integrals on $D$ below and write $V=\int_D r$. In particular $\int_D G_r^2/r=\lambda^2 b_*^2 V$. Testing with $f(r)e_r$ gives
$$
 \int_D \frac{(f-r f')(\lambda^2 G^2-G_z^2)
                 +(f+r f')(\lambda^2 b_*^2 r^2-G_r^2)}{r^2}=0.    \tag{3}
$$
Indeed the diagonal entries of the derivative in the cylindrical frame are $f',f/r,0$. No singularity at the rotation axis is involved.

## 2. A negative weighted flux

Take $f=1/r$ in (3), giving $\int_D G_z^2/r^3=\lambda^2\int_D G^2/r^3$. Put $v=G-G_0$, which vanishes on the boundary. Test the scalar equation with $v/r^2$ and integrate by parts twice. This gives
$$
 \int_D |\nabla G|^2/r^3
     =\lambda^2\int_D Gv/r^3 +4\int_D v^2/r^5 .
$$
Subtract and complete the square, using again the zero boundary values of $v$:
$$
 \boxed{\displaystyle
      -\lambda^2 G_0\int_D G/r^3
        =\int_D (G_r^2/r^3-4v^2/r^5)
        =\int_D r\,\big|\partial_r(v/r^2)\big|^2 >0.}              \tag{4}
$$
Equality would make $v$ zero on every horizontal interval of the disk by the boundary condition. A nonzero constant $G$ cannot solve the equation. Thus $G$ is of opposite sign somewhere. For the original field, $r B_\phi$ has the strict sign of $G_0$ everywhere on the boundary by [azimuth.md](azimuth.md), and averaging requires the opposite sign somewhere in the solid.

In particular there is a nodal region. Testing the Dirichlet equation on the opposite-sign part, or using the weak negative part after a sign choice, gives the additional bound
$$
      \lambda^2\ \ge\
      \frac{\pi^2}{(r_{\max}-r_{\min})^2}+\frac{3}{4 r_{\max}^2}.
$$
In fact $G/\sqrt r$ solves $(-\Delta+3/(4r^2))G/\sqrt r=\lambda^2 G/\sqrt r$. Use the one-dimensional Dirichlet inequality on horizontal sections of the zero-boundary negative part.

## 3. Two probability measures

Set $\Phi=\int_D G/r$, the physical toroidal magnetic flux through a meridional disk (averaging is harmless by divergence and tangency). The scalar equation tested with $v$ gives
$$
                \int_D (\lambda^2G^2-|\nabla G|^2)/r
                        =\lambda^2 G_0\Phi .
$$
Use $f=-r\log r$ in (3), so $f-r f'=r$. Substitution of the last equation and the $zz$ identity in (2) yields
$$
 \boxed{\displaystyle
  \int_D \log r\,\frac{r}{V}
    -\int_D \log r\,\frac{G_r^2}{\lambda^2 b_*^2 r V}
      =\frac12\left(1+\frac{G_0\Phi}{b_*^2 V}\right).}           \tag{5}
$$
Both weights are probability densities. Thus the right side is strictly less than $\log(r_{\max}/r_{\min})$. The choice of length unit cancels.

For the flux sign in the stated finite-transform case, fix increasing physical azimuth as the positive longitude of the bounding solid. The closed form $d\phi$ is smooth throughout this solid. The integral of $d\phi(B)$ over volume equals $2\pi\Phi$. On a level the integral against the volume density divided by the label differential is the pairing of $d\phi$ with the closed transverse flux form. It is nonzero whenever the line direction has nonzero longitudinal component in homology. Indeed in straight angles the volume density times $B$ has constant components and the longitudinal degree of $\phi$ is one, the meridional degree zero. The preferred longitudinal class for inner tori is carried to the same generator by the product of regular leaves. Thus the sign cannot change, and at the boundary it is the sign of $G_0$. Integrate over the regular interval, the axis having zero volume. Hence $G_0\Phi>0$. Without that assumption (5) still applies with the signed flux.

This proves the first bound of (1). For the second use $\sigma=\delta'$ in [azimuth.md, (1)–(2)](azimuth.md). It has strict sign, with $C>r_{\min}^{-2}$. Hence
$$
 2\pi |M/N|=\oint_{\partial D}|\sigma|\,ds
     >2\int_{r_{\min}}^{r_{\max}}
                      \sqrt{r_{\min}^{-2}-r^{-2}}\,dr .
$$
The integral is $\sqrt{\kappa^2-1}-\arccos(1/\kappa)$ for $\kappa=r_{\max}/r_{\min}$ and increases strictly. This proves (1).

These are necessary conditions, not an impossibility proof for large aspect range and a reversing field. In particular it is not legitimate to replace the flux in (5) by the weighted integral in (4). Topological conservation fixes the former, whereas the latter probes how the sign is distributed in radius.
