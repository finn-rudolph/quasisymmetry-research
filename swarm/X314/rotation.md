# A rotational total pressure and an irrational QS torus

**CLAIM, written proof for review.** Write $Q=p+|B|^2/2$ and let $R$ be rotation about a fixed line, with angular speed one. All assumptions on the filling are those of [the brief](BRIEF.md), except that symmetry of the field is allowed.

**Theorem A.** Suppose $R Q=0$ on a nonempty open set. If one regular angular QS torus $S$ has irrational direction then
$[R,B]=0$ on the whole connected analytic domain. The flow of $R$ preserves the given filling, including the axis. This holds for any helicity, shear and pressure profile. In particular a pair in either version of the question is excluded in this class as soon as one direction is irrational.

The scalar symmetry is a weaker hypothesis than symmetry of the field. For instance the elliptically stretched oscillator of [Landreman](../../refs/analytic_3d_equilibrium.tex) has rotational total pressure with a nonrotational field and closed lines. Here no separation in a Cartesian direction, sign of a pressure derivative or regularity of the flux label on the axis is used. We first give a continuation lemma that will also be useful with closed lines.

## 1. Commuting on a rotational torus suffices

Force balance gives $\nabla_B B=\nabla Q$. Both $Q$ and $R Q$ are analytic, so the scalar symmetry holds throughout. Put
$$
                 L=B\cdot R,\qquad D=[R,B].
$$
Then
$$
       B L=0,\qquad \operatorname{div}D=0,\qquad
       \nabla_B D+\nabla_D B=0.                                      \tag{1}
$$
The first follows from the Killing equation. The last follows by differentiating the acceleration equation under rotations, which preserve the Euclidean connection.

**Lemma 1.** If a regular invariant torus of revolution about $R$ carries a rotational trace of $B$ with nonzero meridional and azimuthal speeds everywhere, the rotation commutes with the analytic field throughout. Tangency of $J$ is assumed, as in the brief.

Use cylindrical $(r,\phi,z)$ and meridional arclength $l$ on the torus. It avoids the rotation line and has a closed meridian in $r>0$ (a smooth embedded rotational torus has circle quotient, since a pole would give an endpoint and sphere topology). Write $T$ for the meridian tangent and $n$ for its unit normal in the $(r,z)$ plane, $T_l=k n$, $n_l=-k T$, $n_r=n\cdot e_r$. Then
$$
 B=v(l)T+u(l)e_\phi,\qquad ru=\ell\ne0.
$$
Indeed $B^\flat$ is closed on the torus, so $\ell$ is constant. A rotational defining coordinate $x$ may be taken to be signed normal distance multiplied by $r(l)v(l)$, extended off the torus along its normals. This gives $Bx=O(x^2)$, since in normal distance $d$ the surface volume density is $r$ in $(d,l,\phi)$ and divergence gives $\partial_d B^d=-(rv)'/r$ there.

If $D$ is not flat, take its first nonzero term $x^j D_0$, $j\ge1$. Divergence gives $D_0$ tangent. By (1),
$\nabla_B D_0+\nabla_{D_0}B=0$ along the torus. Write $D_0=a T+c e_\phi$. The two tangential components and the normal component, with dot denoting $B$-time, are
$$
 \dot a+v_l a-2u r_l c/r=0,\qquad
 \dot c+v r_l c/r=0,\qquad
 k v a-u n_r c/r=0 .
$$
Here $\nabla_{e_\phi}T=r_l e_\phi/r$ and $\nabla_{e_\phi}e_\phi=-e_r/r$. Thus $C=rc$ and $I=v a+u c$ are constant on each trajectory and
$$
                 k(I-\ell C/r^2)=\ell C n_r/r^3.
$$
Along this trajectory $n_r^2(I-\ell C/r^2)$ is constant by differentiation using $(n_r)_l=-k r_l$. Every trajectory makes a full meridional turn, hitting $n_r=0$ at a height extremum and $n_r\ne0$ at a radius extremum. Hence the constant is zero and the last equation gives $C=I=0$. This contradicts the choice of $D_0$. Analyticity proves the lemma.

## 2. A comparison in the meridional plane

Locally in $r>0$, write $q=(r,z)$ and use $Q(q)$ for the local rotational germ. On $S$ the momentum $L$ is constant, say $\ell$, by density. It is nonzero. Otherwise an orbit off the rotation line lies locally in a plane through it and hence globally in that plane by analyticity in time. Its closure cannot be an embedded torus. In particular $S$ avoids the line. In magnetic time, on any projected sheet,
$$
 \dot q=u,\qquad
 \dot u=\nabla V(q),\qquad
 V=Q-\ell^2/(2r^2),\qquad
 |u|^2=2(V-p_S),\qquad
 \dot\phi=\ell/r^2 .                                                 \tag{2}
$$
The form $u\cdot dq=B^\flat-\ell\,d\phi$ is closed on $S$. We need local germs of $Q$ only. All comparisons of two nearby sheets below use the same physical chart or its continuation along a rotation arc contained in the domain.

The following local calculation uses only (2), closedness and constancy of $p_S$ and $L$. It will be used twice. Suppose two sheets over a common open set have velocities with normal and tangential components relative to $Q$-levels
$$
          (v,w),\quad (v,-w)\quad\text{or}\quad (v,w),\quad (-v,w),
          \qquad v w\ne0.
$$
Suppose also that on each sheet $Q$ varies with magnetic time according to a fixed profile locally invertible in time, so that $\dot Q$ is a function of $Q$ there. In the first comparison require equal $\ddot Q$, and in the second require equal $\ddot Q$ as well (automatic if the two $\dot Q$ are opposite functions of $Q$). Subtracting
$$
               \ddot Q=\nabla^2 Q(u,u)+\nabla Q\cdot\nabla V
$$
gives $\nabla^2 Q(N,T)=0$ for the unit normal and tangent of the level. Thus $|\nabla Q|$ depends just on $Q$ locally.

Choose a signed distance $x$ which is a function of $Q$ with $|\nabla x|=1$. The normals are straight as follows by differentiating this last equation. In distance coordinates based on a level parametrized by arclength $s$, write
$$
 r=r_0(s)+b(s)x,\qquad ds_{\rm plane}^2=dx^2+(1-k(s)x)^2 ds^2,
 \qquad b'=-k r_0' .
$$
Here $b=N\cdot e_r$ and $k$ is the signed curvature at $x=0$. The normal velocity is a function of $x$. Closedness of $u\cdot dq$ gives $(1-kx)w=I(s)$. By (2),
$$
             2(Q(x)-p_S)-v(x)^2
      =\frac{\ell^2}{(r_0+b x)^2}+\frac{I(s)^2}{(1-k x)^2}.              \tag{3}
$$
For each $s$ the rational functions of $x$ on the right agree. All finite real poles have strictly positive leading coefficient, even when two poles coincide. On an interval where $b\ne0$ it follows by continuity that $r_0/b$ is constant. If $r_0'$ is nonzero on some such interval, then $k=-b/r_0$ there. Thus the contour is a circular arc centered on the rotation line (its center is $q_0+N/k$), and $Q$ is spherically symmetric locally. If $r_0$ is constant on an interval, $Q$ locally depends only on $r$. If $b=0$ throughout a patch, $Q$ there depends only on $z$.

These local identities are identities on an open set in space. They continue as infinitesimal symmetries of $Q$ throughout by analyticity. In the spherical case all trajectories lie in planes by conservation of the full angular momentum, including the radial case by local planarity and time analyticity. In the other two cases a Cartesian acceleration component is zero, so boundedness confines each trajectory to a plane. Each conclusion is impossible for a dense line on a regular torus.

## 3. Two nonvanishing properties

There is no reflection in a meridian plane taking $S$ onto itself and reversing $B$ on it. Indeed $S$ meets every such plane because $\dot\phi=\ell/r^2$ has one strict sign bounded away from zero. At a fixed point a reversing reflection has $B$ normal to its plane, so the fixed set in $S$ contains a curve by transversality. On the other hand $B$ admits linear time coordinates on $S$ in the transverse QS case, as described immediately below. A reversing map in these coordinates equals $x\mapsto c-x$ by density, with only four fixed points. Equivalently one can use the linear Boozer field $B/|B|^2$, which is also reversed by the isometry.

It follows that $u$ never vanishes. At a zero reflect in the meridian plane there and reverse time. This gives the same position and velocity and satisfies the same local Newton equation by the local symmetry of $Q$. Uniqueness, then analytic continuation in time, identifies the reflected reverse orbit with the orbit for all time. Density gives the forbidden reflection. Likewise two points over a common $q$ with opposite $u$ and the same rotational germ of $Q$ would give such a reflection, in the plane bisecting their azimuths. This use of time analyticity does not require the solid itself to be reflection-invariant.

By (1), $D$ either vanishes everywhere on $S$ or nowhere there. In the former case $B(Rs)=-D s=0$ for the supplied label $s$, so $Rs$ is constant on $S$. The flux of the solenoidal $R$ through $S$ is zero, whence this constant is zero. Lemma 1 applies because both speeds are nonzero. In the rest of the proof suppose $D$ is nowhere zero on $S$.

## 4. Folds at a regular phase

Since the direction is irrational, QS is transverse. On the universal cover write $B=\partial_t$, $K=\partial_y$ for the primitive angular generator, with $y$ of period $2\pi$ at fixed $t$. Indeed $K$ commutes with $B$ and they span the tangent bundle in the Boozer coordinates. Translation along $B$ takes each phase circle to a phase circle since $B$ advances the phase at a fixed nonzero constant times the squared strength. Thus
$$
         Q(q(t,y))=P(t),\qquad |B|^2=2(P(t)-p_S),
$$
where $P$ is a nonconstant periodic analytic function by analyticity of one orbit. A full phase return in $t$ can shift $y$ by a constant.

Let $d=\det(u,q_y)$. It is a nowhere-zero smooth multiple of $Rs$ by the scalar triple product of $B,K,R$. It has a zero by zero flux. At every such point $R$ is tangent and
$$
       D^\flat=\mathcal L_R B^\flat=dL+\iota_R d B^\flat
$$
is normal to $S$, since $L|_S$ is constant and $B^\flat|_S$ closed. Thus $B(Rs)=-D s\ne0$ and $d_t\ne0$. In particular $d$ is not identically zero.

Suppose a zero occurs at $P'\ne0$. Then $q_y=0$, since it is parallel to $u$ and annihilated by $dQ$. Locally the zero set is $t=t_*(y)$. It cannot have $t_*$ constant on an interval. Otherwise $q$ would be constant on that arc and $u$ as well, since its magnitude and its component along $\nabla Q$ are fixed. This would give $u_y=0$ and $d_t=0$. So we can choose a zero where $t_*'\ne0$. At this zero $d_y\ne0$, and $q_{yy}$ is nonzero and tangent to the level of $Q$. At fixed $t$, projection onto that level folds simply in $y$. For nearby regular projected points on one side there are two sheets with the same $t$, since $P'\ne0$. Their velocities differ, since $u_y$ at the fold is nonzero by $d_t\ne0$ (one scalar component is locally strictly monotone in $y$). Their normal components agree and their tangential components are opposite and nonzero by (2). Section 2 gives the contradiction.

## 5. Folds at a critical phase, including degenerate extrema

All zeros of $d$ must therefore lie on critical phase circles. Since they are simple in $t$ and the critical times are isolated, a zero extends around the whole circle at that time, say $t=0$. There write
$$
                    q_y=h(y)u.
$$
If $h$ vanishes everywhere, this circle projects to a point. It is the entire rotation circle, and $|u|$ is constant and positive. As $d_t=\det(u,u_y)\ne0$, the map of the circle to the circle of velocity directions covers it. Opposite velocities produce the forbidden reflection of §3, using here the common rotational germ along this entire circle.

We show that $h$ has no zeros at all. On a component with $h\ne0$ the projected arc is regular. It is a simple fold of the surface projection because the kernel direction $\partial_t-h^{-1}\partial_y$ is transverse to $d=0$. Equivalently, using a local coordinate along the arc as second coordinate, the remaining normal coordinate has simple critical derivative in $t$, by $d_t\ne0$. It changes from its value at $t=0$ by order exactly two.

It follows that $P(t)-P(0)$ has order $2m$ and the plane function $Q-Q_0$ has order $m$ normal to this arc with nonzero leading coefficient at every such point. For details, in smooth coordinates straightening the arc, evaluate at fixed arc coordinate and substitute the order-two displacement into the one-variable Taylor expansion of $Q-Q_0$. The order of $P-P(0)$ is finite and independent of that coordinate. All lower normal derivatives vanish along the arc. By Taylor division and taking the root of a unit, we have a local smooth plane function $Z$ with nonzero gradient on the arc such that
$$
           Z(q(t,y))=\psi(t),\qquad \psi(0)=\psi'(0)=0,\quad \psi''(0)\ne0 .
$$
Here $\psi(t)$ is the signed $m$-th root of $\pm(P(t)-P(0))$ chosen positive on both sides. The displacement has the same sign on both sides of the fold. The same choice works all around any component.

Set $\gamma=|\nabla Z|$ on the arc. Write $H(q,u)=\nabla^2 Z(u,u)+\nabla Z\cdot\nabla V$. At $t=0$ we have $H=\psi''(0)$ and $H_y=0$. Subtract $h^{-1}\partial_y$ from the time derivative of $H$, using $q_y=h u$. Similarly differentiate $\nabla Z\cdot u$ to obtain
$$
 \psi'''(0)=2\nabla^2 Z(u,\dot u-u_y/h),\qquad
 \psi''(0)=\nabla Z\cdot(\dot u-u_y/h).
$$
The vector in parentheses is normal to $u$, by differentiating $|u|^2=2(V-p_S)$ in the same combination. Since $u$ is tangent to the arc, these identities imply
$$
      \partial_y\log\gamma=h\,\frac{\psi'''(0)}{2\psi''(0)},\qquad
      \gamma=\frac{|\psi''(0)|\,|h|\,|u|}{|d_t|}.                    \tag{4}
$$
For the second use $d_t=\det(u,u_y-h\dot u)$. The logarithmic derivative is bounded, so $\gamma$ cannot go to zero at a finite endpoint. The second formula would force it to do so at a zero of $h$. This proves the assertion.

We now have a regular immersed closed meridional curve at the fold. The two nearby times on either side with the same $\psi>0$ project to the same perturbed curve with its multiplicity. Indeed use small normal graphs over the parametrized immersed curve at zero, reparametrizing by the foot along its local normal strips. The foot maps are close to identity in $C^1$ and are circle diffeomorphisms. On each strip $Z=\psi$ fixes the graph uniquely by its nonzero normal derivative. This argument compares local lifts even at a possible self-intersection. The functions $Z$ on overlapping strips agree as germs along the parametrization by the common sign convention.

The two circulations $\oint u\cdot dq$ agree by closedness on $S$. On the perturbed curve the tangential components of $u$ have a common strict sign for both times, by $h\ne0$ at zero. Up to that sign the circulations are therefore
$$
             \oint\sqrt{2(V-p_S)-\psi'(t)^2/|\nabla Z|^2}\,dl .
$$
Strict monotonicity in $|\psi'(t)|$ gives equal absolute derivatives, hence opposite derivatives, throughout this band. Consequently the velocities have equal tangential and opposite normal components, and $\dot Q$ has opposite values as a function of $Q$ on the two sheets. Section 2 again contradicts density. This finishes the exclusion of $D\ne0$ on $S$.

## 6. The domain

Lemma 1 gives one ambient rotation commuting with $B$ on the whole connected set. In an analytic filling with one irrational torus, irrational tori are dense by [M180, Lemma 3.2](../M180/proof.md). On each, $B(Rs)=0$ and the zero-flux argument makes $R$ tangent. Continuity gives tangency on all regular tori, hence invariance by their compactness. Their enclosed solids and the limiting axis are preserved. In particular $R$ is a global rotation of this domain. On $S$ the symmetry is QA in the linking marking because the strength is rotational and nonconstant, with $\ell\ne0$ and both speeds nonzero (or use [X170, §3](../X170/transverse.md) together with the linear irrational flow).
