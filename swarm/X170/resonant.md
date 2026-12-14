# Resonant trigonometric loops and the first radial strength derivative

**CLAIM, internal proof.** Use the analytic [brief](BRIEF.md), on its resonant branch, with a nonconstant strength trace and **nonzero shear**. Assume the closed magnetic trajectories on this **one** torus have finite Fourier series in constant-speed time, allowing arbitrary degrees varying by trajectory. Then:

1. **Every trajectory is a circle.** In particular a nonplanar trigonometric trajectory cannot occur in such a family.
2. The current is nowhere zero on this torus and its line multiplier has one strict sign. Thus the hypothesis precludes shear in vacuum, or even with just one zero of the current on this torus.
3. Some nonempty open family of circles has the following property. In any joint smooth Boozer collar, the first radial derivative of the squared strength at fixed angles does **not** extend meromorphically to the punctured complex circle in orbit time. There is a logarithmic obstruction at a specified complex point of a circle. Consequently, requiring only finite temporal Fourier bandwidth of this **one derivative** in addition to the trigonometric loops excludes shear at arbitrary pressure and current. No bandwidth restriction in the line label, or on higher derivatives, is needed.

This concerns just one torus. Compare [X169](../X169/planar.md) assuming planarity of the field lines on a spatial open set. See also [embedding.md, §4](embedding.md) for a weaker sufficiency hypothesis for the vacuum restriction, where just one planar orbit at a strength extremum is enough.

## 1. The last metric entry in resonant time

Use $(s,x,t)$ and the conventions of [return.md, §1](return.md), on the selected leaf $s=0$. Write $g=g(0)>0$. The time $t$ has period $2\pi$ and constant speed
$$
    R(x)=g/|B|,\qquad |X_t|=R,\qquad X_t\cdot X_x=(I/g)R^2 .
$$
An origin change in $t$ or relabeling of $x$ preserves the independence of both these metric entries from $t$.

The chosen surface is analytic even for a smooth filling label. On a small analytic section transverse to a primitive orbit take its analytic return near this primitive period. In a smooth section $t=0$ its derivative minus identity has rank one by shear, and the rank persists under change of section by conjugacy. One component of the fixed-point condition therefore cuts out an analytic curve, which contains and locally equals the smooth fixed arc of the given torus. Flow gives analytic surface patches. The local primitive return period on this arc is analytic, so the fixed-speed parametrization above can use local analytic transverse curves and analytic labels. The normalized time action itself is globally analytic: its generator is $g B/|B|^2$ on the torus. With this action each harmonic coefficient is analytic in the base point by the analytic flow and integration over a compact time interval. If there were infinitely many nontrivial coefficients, some point would avoid all of their zero sets by Baire's theorem. Thus there is a global finite degree.

Suppose some curve is nonplanar. On an open set of nonplanar curves the highest positive harmonic $m$ of the embedding has nonzero coefficient. At each such curve put $T=X_t/R$, $W=X_x$ with an analytic transverse label. We have
$$
         T\cdot W=a(x),\qquad T_t\cdot W=-R'(x)
$$
by differentiating in $t$ and $x$. The top coefficient of $T$ is null by unit speed. Choose Cartesian axes at the given curve so $p=T_1+iT_2$ has degree $m$ as a Laurent polynomial in $e^{it}$, and $z=T_3$ has degree $l<m$. They are fixed axes when taking $t$ derivatives. Nonplanarity ensures $z\not\equiv0$, hence $l\ge0$. With $r=(W_1+iW_2)/p,\ \sigma=z/p,\ \Delta=W_3-rz$, the algebra of [orbits.md, (2)](orbits.md) gives
$$
  W^2=\Delta^2+2ar-r^2,\qquad
  -R'=(p_t/p)(a-r)+p\sigma_t\Delta .
$$
The degrees of $r,p_t/p$ are at most zero, and $\deg(p\sigma_t)=l$ **without** an irrationality condition, since here $t$ itself is the spectral variable and $l-m<0$. Hence $\deg\Delta\le-l$, and $W^2$ is independent of $t$ by reality. This proves the Killing equation on a nonempty open set, therefore everywhere by analyticity. [Orbits, §3](orbits.md) applies on the torus and makes the action a physical rotation. One may take the orthogonal geodesic transverse parametrization there as in [meromorphic.md, §1](meromorphic.md). This contradicts the assumed nonplanar trajectory.

Every trajectory is thus planar. A planar trigonometric unit tangent is a single complex exponential in oriented plane coordinates, since a Laurent polynomial of modulus one on the circle is a monomial. Closure and simple primitive traversal make the winding $1$ or $-1$. This proves part 1.

## 2. The circle family

Return to the actual collar coordinates. Locally
$$
 X=c(x)+R(x) E(x,t),\quad E=e_1(x)\cos t+e_2(x)\sin t,\quad
 T=E_t,\quad n=e_1\times e_2
$$
with orthonormal axes of the planes. The mixed entry of the metric forces $c'=q n$, since $E_x\cdot T$ is independent of $t$ and $c'\cdot T$ has only first harmonics. Set
$$
        A=R',\qquad S=q-R n'\cdot E,\qquad D^2=A^2+S^2>0.
$$
The projection of $X_x$ orthogonal to $T$ is $A E+S n$. In the notation of [return.md](return.md),
$$
 N=(A n-S E)/D,\quad e=(A E+S n)/D,\quad
 \ell=R/(gD),\quad a_{\rm nor}= S/(R D),\quad d=A S_t/(R D^2).
$$
The last formula uses $\nabla_T e=R^{-1}\partial_t e$. Pressure is critical and $\lambda=J\cdot B/|B|^2$ is constant on each circle by [return.md, §2](return.md). Its equations (1), (2) give
$$
   m_*=\frac{\lambda R^2}{g^2}\overline{D^{-2}},\qquad
   \partial_t V^x=\frac{R^2}{g}
         \left(\frac{\lambda}{A^2+S^2}
                  +\frac{2A S_t}{R(A^2+S^2)^2}\right)-\omega'(0).
                                                                    \tag{1}
$$
In the first equality the term involving $S_t$ has zero mean, by an ordinary real primitive in $S$ when $A\ne0$, and is zero when $A=0$. Here $m_*=\omega'(0)/g$ is a nonzero constant. This proves part 2. The function $\lambda$ is additionally affine in $R^2$ by [return.md, (4)](return.md).

## 3. A logarithmic obstruction

If all the plane normals were constant, $c'=q n$ would give one common axis, so [revolution.md](revolution.md) would contradict the brief. Take an open interval with $n'\ne0$. Shrink to $A\ne0$ as well, possible by analyticity in a regular analytic label and nonconstancy of $R$. For any such circle the equation $S=i A$ has two simple roots in $\mathbb C^*$ in $\zeta=e^{it}$, since $S$ is a real nonconstant first harmonic plus a real constant. The values of $S_t$ at these roots are nonzero and opposite.

Consider the differential on the right of (1) times $dt=d\zeta/(i\zeta)$. Apart from the common factor $R^2/g$, the residues from its first term at the two roots are $\lambda/(2i A S_t)$, opposite and nonzero. The second term is the pullback of $(2A/R)\,dS/(A^2+S^2)^2$, with equal residues at both roots. Thus at least one total residue is nonzero. There cannot be a single-valued meromorphic primitive $V^x$ there.

Finally write $F=|B|^2$. Normal force balance and tangential transport give
$$
                       F_s=2 F\ell a_{\rm nor}+ V^x F_x .
$$
Here $F_t=p'=0$ on the selected leaf, the first term is rational in $\zeta$, and $F_x=-2g^2 A/R^3$ is nonzero. Thus the forbidden primitive is recoverable from $F_s$, proving part 3. The argument works for the actual angular chart used for the radial derivative. It does not assume that chart itself extends to a complex strip of prescribed width.

The resulting log is compatible with real analyticity near the real circle. A sheared current-carrying analytic filling with tilted circles and nonmeromorphic $F_s$ is not excluded by this calculation.
