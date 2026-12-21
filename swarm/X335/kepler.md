# A closed formula with non-QS exterior leaves and one surviving rotation

**Partial result. CLAIM with exact identities and numerical checks.** This example satisfies conditions 1, 2, 3, 5 and 6 of the [brief](BRIEF.md). It fails condition 4. The field and a chosen first integral have no common Euclidean symmetry on the exterior, although the field alone remains rotational. Thus even a sizable positive pairwise `killing_defect` would not certify condition 4 here.

## Formula

Let $\rho,\phi,z$ be cylindrical coordinates and $r=(\rho^2+z^2)^{1/2}$. Put
$$
 v=(r-1)^2+z^2,\qquad I=\sqrt{1-2v},\qquad
 B=\tfrac12\nabla v\times\nabla\phi+I\nabla\phi,\qquad p=0 .
$$
Use $v<1/2$, and below restrict further. On $0<v<1/2$ use coordinates $e=\sqrt v,\theta,a$ with
$$
 x+iy=e^{ia}(e+\cos\theta+i I\sin\theta),\qquad z=e\sin\theta.
$$
Write $b=1/16$, $h(s)=b\exp[-b/(s-b)]$ for $s>b$, and $h(s)=0$ otherwise. Our actual first integral is $\psi=s$ given by
$$
                       v=s+h(s)\cos a .
$$
At $v=0$ put $s=0$. Take the solid $U$ up to $s=5/16$.

## Verification

The map from $(\rho,z)$ to $(r-1,z)$ is regular on this region. Indeed $r=1+e\cos\theta>0$ and $\rho^2=(e+\cos\theta)^2+I^2\sin^2\theta>0$. The displayed formulas recover $e,\theta$ uniquely off the axis, then $a$ modulo $2\pi$ from the horizontal phase. Thus the original $v$ gives nested regular tori around $\rho=1,z=0$. Equivalently a line starting at $a$ is an ellipse tilted out of the horizontal plane with one focus at the origin.

The derivative $h'$ has supremum $4\exp(-2)<1$, so for fixed $a$ the map $s\mapsto v$ is strictly increasing with smooth inverse. It leaves $v$ unchanged in the core. Through $s=5/16$ it stays below $3/8$, and every $s>0$ gives a regular embedded torus by the coordinate map. The original circular core with its axis and this smooth product collar form a solid torus. All matching derivatives hold by flatness of $h$. In particular no angle at $e=0$ is needed.

For $\Phi=v/2$, $\Delta^*\Phi=2$ since $\Delta^* f(r)=f''(r)$, and $I I_\Phi=-2$. Direct curl gives $\operatorname{curl} B=-2B/I$, with zero divergence by the flux representation. In the orbit coordinates,
$$
 B=\frac{X_\theta}{r},\qquad F=|B|^2=2/r-1>0,\qquad
 G=B F=2e\sin\theta/r^3 .
$$
This follows either by differentiating the map or using $B^z=(r-1)/r$ and the azimuthal momentum $I$. Hence $s$ is invariant and the travel time of every line is $\int_0^{2\pi}r\,d\theta=2\pi$. On the circular magnetic axis the field is the unit azimuthal field. The toroidal component is positive throughout. The acceleration $-X/r^3$ gives the Kepler interpretation. In the mean equations of [X167, closed §1](../X167/closed.md#1-an-exact-system-with-two-scalar-averages), the simultaneous constancy of pressure and period forces the scalar coefficient $D$ to vanish identically, since the right side is zero and the coordinate determinant is nonzero.

On the core and its bounding torus the physical rotation preserves both leaf forms defining the Boozer angles, so these leaves are QA. On any exterior torus, the surface differential gives
$$
 dF\wedge dG=-\frac{4e}{r^5}\,de\wedge d\theta
              =\frac{2 h(s)\sin a}{r^5}\,da\wedge d\theta .
$$
It is nonzero at $a=\pi/2$, excluding QS for **every** helicity on **every** exterior leaf by [X145 §1](../X145/surface.md#1-the-angular-condition-implies-a-rank-condition).

Any infinitesimal Euclidean symmetry of $B$ preserves $F$, hence $r$, so the translation part is zero. It also preserves $-2/I$ by commuting with curl. Consequently it preserves $v$ and hence $z^2$, making it an axial rotation. Such a rotation shifts $a$ while preserving $v$. It fails to preserve $s$ wherever $h(s)\sin a\ne0$. So the field has exactly one independent Killing symmetry and the pair has none. Rotation here refers to local invariance of the field even if the cutoff boundary is not invariant. No choice of cutoff removes this differential symmetry of $B$.

## Checks

[Script](check_kepler.py) and [output](check_kepler.txt). From the repository root run

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/check_kepler.py

The symbolic part verifies the identities over the reals on the indicated domain. The float64 part differentiates the map and Cartesian formulas separately with `qslib.acceptance`, comparing $B,dB,J,|B|,B\cdot\nabla|B|$. It samples eight leaves including the join. In the recorded run, relative divergence and force were below $3\cdot10^{-15}$ and absolute tangency below $4\cdot10^{-16}$. The pair's Killing defect was $0.01252$ and the field-only defect $1.24\cdot10^{-16}$ with the next relative singular value $0.332$. All checks are internal.
