# The rotation axis in the remaining closed force-free case

**CLAIM. Proposition 17.** Work in the all-closed force-free setting of [Proposition 16](terminal.md), without any tangency condition. Thus $R$ preserves strength and there is no commuting rotation. The following claims concern a regular transverse angular selection $S$.

* An orbit on $S$ has $L=B\cdot R=0$ exactly when it meets the rotation axis. Such an orbit is a simple planar curve through the axis, crossing it transversely at least twice. At each crossing $\nabla F=0$, a spatial critical point of strength. If $B\cdot Y=0$ for the primitive angular generator, there is no such orbit.
* In a regular collar, even without the angular condition, the heights of **all** axis crossings on a given zero-momentum orbit translate by precisely the same amount when changing the launch height along the axis. The direction angle of the meridian plane has nonzero derivative with respect to that height.

In particular, at a selection with any axis crossings the moving folds of [Theorem T](paired.md) are impossible. This does not exclude axis crossings at spatial critical points or an axis avoiding the enclosed solid.

## 1. Normal equations on a meridian orbit

By [Proposition 4](zero-current.md) the current factor $\lambda$ has one strict sign. At $L=0$ the orbit lies in a fixed meridian plane by conservation of angular momentum and time analyticity. It cannot run along the axis by closure. Choose signed horizontal distance $x$ in its plane from that axis, with unit direction $e_x$, and $e_z$ pointing along the axis. Let $n=e_z\times e_x$ be constant and $m=(B_x e_z-B_z e_x)/b$, where $b=|B|$. The frame $m,n$ is a parallel normal frame (its orientation is immaterial here). The mechanical normal Jacobi matrix (1) of [Theorem S](coincidence.md) is diagonal in this frame, since $\nabla Q$ lies in the meridian plane and $\nabla^2 Q$ preserves that plane by rotational symmetry. At axis crossings use continuity. Every crossing is transverse, since a velocity along the axis would keep the orbit there by Newton uniqueness.

The traceless first-order matrix $S_0$ in arclength for the normalized magnetic variations $v=\sqrt b\,z$ satisfies $S_0'+S_0^2$ diagonal by Theorem S (2). Thus its two off-diagonal entries are constant. They are nonzero and of opposite signs by nonvanishing of the multiplier and the orthogonal return argument of Theorem S §2. For the second-coordinate scalar Jacobi equation every solution therefore returns with its derivative, since it is the second coordinate of a magnetic variation. One solution is $\sqrt b\, x$ from the Killing variation $R=x n$. It has a zero. Otherwise reduction of order with the integral of its inverse square gives a solution failing to return. All zeros are simple, so there are at least two.

At a transverse angular torus of zero pairing, $B\cdot Y=\nabla Q\cdot Y=0$ would make $Y$ parallel to $n$ on an interval of nonzero curvature of this closed planar orbit. This is inconsistent with the nonzero off-diagonal entries of its magnetic variational equation.

To verify the height translation, vary the launch point on the axis using its height $u$ as parameter, aligning $e_x$ on each orbit with the launch horizontal velocity. All nearby launches give zero-momentum orbits, with a plane angle $\alpha(u)$ smooth locally. Let $Z$ be their ordinary magnetic time variation at fixed time. Then $Z\cdot n=\alpha'(u)x$ throughout each orbit. At another crossing, with height $z_i(u)$, the variation modulo the tangent is the projection of $z_i'(u)e_z$. In particular $Z\cdot m=z_i' B_x/b$ there. Using the second row in arclength at this point, where $Z\cdot n=0$, gives
$$
     \alpha'(u) B_x=b(S_0)_{21}(Z\cdot m)=(S_0)_{21}\,z_i'(u) B_x .
$$
At launch this gives $\alpha'(u)=(S_0)_{21}\ne0$ and at all crossings $z_i'=1$. The argument uses the constancy of this entry along each orbit only.

## 2. Axis crossings are spatial critical points on the selected torus

Suppose $\nabla Q\ne0$ at such a crossing. It is vertical there. In a neighborhood use the phase coordinates $t,y$ of Proposition 16. The angular pairing $A_*$ is nonzero by §1. The derivative $Y$ is horizontal at the point since $\nabla Q\cdot Y=0$. Thus $Y$ and the horizontal component $B_h$ of $B$ have nonzero pairing.

Let $\Delta=\det(B,Y,R)$, with the crossing at $(0,0)$. At the point $D=-e_z\times B\ne0$. At every nearby regular phase time there can be **no** zero of $\Delta$. In fact $D\ne0$ nearby, and a zero with $L\ne0$ would give Theorem T, excluding this axis crossing. A zero with $L=0$ away from the axis is impossible since $R$ would be parallel to $Y$ by $R Q=0$ and regularity, contradicting $A_*\ne0$. Nor are there other nearby axis crossings. The analytic function $L|_S$ is nonconstant by [Theorem N](momentum.md) and [Proposition 16 §1](terminal.md), hence has isolated zeros in the local line parameter, and the crossing on the given line is isolated.

If $B_z\ne0$ at the point, then $\partial_y\Delta=\det(B,Y,e_z\times Y)=B_z|Y|^2\ne0$ there. This gives zeros at nearby regular times, a contradiction. Thus $B$ and $Y$ span the horizontal plane. Use the horizontal projection as a smooth chart on $S$ with the point at the origin and write $z=h(x_1,x_2)$. In this chart, for the planar unit rotation field $R_0$,
$$
             Q_z R_0 h=R_0(Q|_S)=\tfrac12 \dot F(t) R_0 t .
$$
The plane function $t$ has nonzero gradient. The linear part of $R_0 t$ is a nonzero linear form independent of the linear part of $t$. Thus there are zeros of $R_0 t$ with $t$ arbitrarily close to zero and regular. Since $Q_z\ne0$, these are zeros of $R_0 h$, i.e. tangencies of $R$ to $S$, again impossible. This proves $\nabla Q=0$ and hence $\nabla F=0$ at the crossing.
