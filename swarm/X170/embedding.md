# Fourier support of the physical embedding in Boozer coordinates

**CLAIM, internal proof.** Unlike [poles.md](poles.md) and [trace.md](trace.md), the finite Fourier assumption here concerns the **position vector** $X$, not the strength. The polynomial degree comparison already rules out several ansätze before a search for a QS leaf. The last results apply to just one torus.

## 1. An active-pressure degree obstruction

Let $s$ be a regular local flux label on a smooth MHD collar. Use signed normalized toroidal flux, with a unimodular change if necessary, and joint Boozer angles $(\theta,\phi)$. Put
$$
 B=H^{-1}D,\quad D=\partial_\phi+\iota\partial_\theta,\quad
 B^\flat=I\,d\theta+G\,d\phi+K\,ds,\quad C=G+\iota I\ne0.
$$
Then
$$
 |DX|^2=C H,\qquad DX\cdot X_\theta=I H,\quad DX\cdot X_\phi=G H,
 \quad DX\cdot X_s=K H,\qquad DK=G'+\iota I'+p'H.              \tag{1}
$$
On a single selected leaf assume $X$ and $X_s$ have finite Fourier spectrum in the angles. Let $\mathcal P$ be the convex hull of the nonzero frequencies present in $X$. It is a centrally symmetric polygon with zero in its interior since $X$ is a real immersion. Use the dot product bilinearly after complexification.

**Theorem 1.** At active pressure and irrational transform, some outward edge normal $n$ of $\mathcal P$ satisfies
$$
                 \deg_n X_s\ \ge\ 3\deg_n X .                    \tag{2}
$$
Here degree is the greatest dot product of a present frequency with $n$. Thus in *any* sheared active-pressure collar a fixed finite double Fourier embedding in joint Boozer angles is impossible. This does not require QS. The same is true for a collar in the analytic filling of the brief with shear somewhere and nonconstant pressure, even if its derivative vanishes at the selected leaf.

*Proof.* Write $A=DX\cdot X_s$. Elimination from (1) yields
$$
             H\,D A-A\,D H=(G'+\iota I')H^2+p'H^3 .             \tag{3}
$$
If $h=\deg_n H>0$ and $p'\ne0$, the right side has degree $3h$, so $2h\le\deg_n X+\deg_n X_s$. The conclusion is automatic when $h=0$ (and when $A=0$, (3) requires constant $H$). In particular if (2) fails on every edge, $\deg_n H<2\deg_n X$ on all of them.

Take a face of $X$ on such an edge and write it as the monomial of index $k$ times a vector polynomial $P(z)$ in the primitive character along the edge with index $e$. Thus $k,e$ are independent, and $L=z\partial_z$. Write $\omega=(\iota,1)$. Discarding a common scalar $i$, the face of $DX$ is
$$
             U=\omega\cdot k\, P+\omega\cdot e\, LP .
$$
The highest terms of both tangential identities in (1) vanish, so $U\cdot P=U\cdot LP=0$. The first gives
$$
       (\omega\cdot k+\tfrac12\omega\cdot e\, L)(P\cdot P)=0 .
$$
Irrationality implies $P\cdot P=0$ and then $LP\cdot LP=0$. Two orthogonal null vectors in $\mathbb C^3$ are dependent. Hence all nonzero coefficients of the face lie on a common complex null line: the projective direction of $P$ has zero derivative. Adjacent faces share a nonzero vertex coefficient, so this is a single line on the entire polygon boundary. Reality would identify this line with its conjugate, impossible since $v\cdot\bar v>0$ for $v\ne0$.

In a fixed finite collar spectrum, take a smaller interval with locally constant actual support (for each of finitely many coefficients remove the boundary of its zero set). There $\deg_n X_s\le\deg_n X$ in all directions. Choose the active irrational leaf there using shear. An analytic nonconstant pressure is active on a punctured neighbourhood by [poles.md, §2](poles.md). This proves the collar claims. $\,\square$

This argument uses only the finite list of nonresonances $\omega\cdot e\ne0$, $\omega\cdot(2k+j e)\ne0$ on the edge ranges. Thus the one-leaf assertion applies also off a finite list of rational directions depending on the support. In (2) it is important to keep $X_s$ on a *single* leaf. Its forbidden high frequencies would be missed by imposing the cutoff only on $X$.

## 2. One finite angular direction, arbitrary complementary dependence

**Theorem 2.** In the nonrotational analytic filling of the brief with nonconstant pressure, a collar carrying shear cannot have an embedding with just the frequencies $0,\pm1$ in *one* fixed primitive angular direction, even with arbitrary analytic dependence on the complementary angle. No QS assumption is needed for this collar conclusion.

In fact on any active irrational leaf of such a collar write $X(x,u)$ in the chosen integral basis with first harmonic in $u$. Use $t=x$ and $Y(t,v)=X(t,v+\omega t)$, where the magnetic direction is a multiple of $\partial_x+\omega\partial_u$ and $\omega$ is irrational. The coefficients are analytic in $t$ by [poles.md, §2](poles.md) applied where pressure is active. The same argument (3) with degree in $u$ alone gives $\deg_u H\le1$, since $\deg_u X_s\le1$. Therefore
$$
       |Y_t|^2 \text{ has degree at most one in }v,\qquad
       Y_t\cdot Y_v=A\,|Y_t|^2                                 \tag{4}
$$
for a real constant $A$ by (1). On writing $Y=Y_0(t)+P(t)e^{iv}+\overline{P(t)}e^{-iv}$, the degree-two terms give $P'\cdot P'=P'\cdot P=0$. Thus $P\cdot P$ is constant, zero by $P(t+2\pi)=e^{2\pi i\omega}P(t)$. As in Theorem 1, $P$ lies on a fixed complex null line. Here $P$ is never zero by immersion.

After a fixed orthogonal change of Cartesian axes write horizontal coordinate as a complex number and vertical coordinate as real:
$$
                     Y=(Z(t)+r(t)e^{iv},\,h(t)),\quad r\ne0 .
$$
The first harmonic in (4) implies $\overline{Z'}(i r-2A r')=0$. If $Z'\ne0$ anywhere, then $A\ne0$ and $|r|$ is constant on an interval, hence everywhere by analyticity. This contradicts immersion at a height extremum of the periodic $h$: there one can choose $v$ making the center velocity parallel to the circle tangent. Thus $Z$ is constant. In particular $|Y_t|^2$ is independent of $v$, and $|B|$ is a function of $x$ alone. This uses just (3) and the leading two harmonics of the metric. By density and continuity the same holds throughout a smaller collar. If there is a given nonconstant QS trace in the collar with shear there, shrinking keeps nonconstancy and [da88e81d](../../knowledge/graph/da88e81d.md) gives rotation.

For clarity, even if no nonconstant trace is specified, (4) and the fixed center show that on every such irrational leaf a physical rotation field $R$ restricts to $\partial_u$, possibly after reversing its sign. It preserves $B$ there. The scalar $|\nabla s|$ is also invariant by the contravariant form. Each of these leaves is an embedded torus of revolution, so the physical rotation orbit is the preferred longitude up to sign, and the magnetic pairing with that direction is nonzero for finite transform. A nonconstant trace on any such active leaf in a sheared interval would give the excluded angular shell. If instead strength is constant on each leaf of this smaller interval, continue the identity $d |B|^2\wedge dp=0$ analytically throughout the filling. At the core $|B|^2$ is then constant with zero differential there, impossible since its gradient there equals twice the nonzero-speed curvature vector times speed squared at each point, and a closed axis cannot be straight. More explicitly, on each regular torus the identity implies constant strength where pressure is active, hence on all regular tori by density. The zero differential for a flux function at the axis follows by the transverse-arc argument in [vertical.md, §2](vertical.md), also for $p$. This proves Theorem 2 in the stated scope.

## 3. One transverse QS torus with elliptical generator orbits

**Theorem 3.** On a *single* smooth transverse angular QS torus suppose the embedding in an integral angular basis $(x,u)$, with $x$ the QS phase and $\partial_u$ its primitive angular generator, has just harmonics $0,\pm1$ in $u$. Equivalently the generator orbits have the indicated affine ellipse parametrizations in Euclidean space. Then these ellipses are circles with one fixed axis, $B$ is rotational there, and the helicity is QA. There is no arithmetic or pressure restriction in this surface result. For the analytic problem one can now use [indicial.md](indicial.md).

In the notation of Theorem 2, the magnetic direction has $x$ component nonzero and $(4)$ holds with $|Y_t|^2$ independent of $v$, including at rational or integral $\omega$. We again have $P'^2=P'\cdot P=0$ (squares use the bilinear dot product). If $P^2=0$ the fixed-null-line argument and the constant mixed coefficient immediately give $Z'=0$ since $|Y_t|^2$ has no first harmonic. This proves the assertion in that case.

Suppose $P^2$ is a nonzero constant. If $P$ is constant then $Y_t=Y_0'$ must be perpendicular to the affine ellipse plane, since $Y_t\cdot Y_v$ has no first harmonic. The center would move with nonzero speed on a fixed straight line and could not close. If $P'$ is nonzero somewhere, on that interval $P''$ is perpendicular both to $P$ and to $P'$, so $P''$ is a multiple of the null vector $P'$. Thus locally $P$ runs on a fixed affine null line perpendicular to its constant offset. After a real orthogonal change of axes the null vector is a multiple of $(1,i,0)$ or $(1,-i,0)$, and the orthogonality of the offset allows its component along the null vector to be absorbed into the varying coefficient. Hence locally, up to signs of axes,
$$
                Y=(Z(t)+r(t)e^{iv},\,h(t)+\operatorname{Re}(d e^{iv})),
                \qquad d\ne0,\quad r'\ne0
$$
with constant $d$. Constancy of $|Y_t|^2$ in $v$ gives $Z'=0$, then the first harmonic of $Y_t\cdot Y_v$ forces $h'=0$. A closed ellipse in this expression has some points at which the vertical derivative in $v$ is zero. To finish without assuming an analytic continuation of the line, consider a maximal interval with $P'\ne0$. On it $|Y_t|=|r'|$, bounded away from zero by the magnetic field and compactness, so no endpoint is possible. Hence the representation and $Z'=h'=0$ persist on the cover. At a point with $(|r|)'=0$ (use periodicity of $|P|$), $Y_t$ is parallel to the horizontal circle tangent. Choosing $v$ with zero vertical derivative gives rank loss. This rules out nonzero $P^2$.

## 4. A resonant circle observation

At resonance the corresponding single-orbit Fourier ansatz directly gives circles because $|X_u|$ is constant along each orbit. One does not need all the circles to obtain a shear consequence. **If even one critical-strength orbit on a resonant torus is planar and has $J=0$ along it, shear vanishes.** Indeed the orbit is an intrinsic geodesic by [intrinsic.md](intrinsic.md), so at every point of nonzero curvature the surface normal is in its plane and the mixed second fundamental form vanishes there. For a general smooth planar orbit with straight subarcs, one needs to assume the points of nonzero curvature are dense, or vanishing of the mixed form also on the straight arcs. For analytic $B$ this density is automatic by analytic trajectories and closure of the line. Thus [return.md, (1)](return.md) gives zero shear. In particular the single-harmonic embedding in the resonant direction suffices in vacuum, with no axis symmetry hypothesis.
