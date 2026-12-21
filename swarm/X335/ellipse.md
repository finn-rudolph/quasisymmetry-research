# Elliptical field lines, with no restriction on speed

**CLAIM. Written proof, internally checked.** See also [the poloidal case](poloidal_ellipse.md), [symbolic checks](check_ellipse.py) and [output](check_ellipse.txt).

**Theorem.** Suppose a nonvanishing smooth Euclidean MHS equilibrium has a regular collar of nested tori, with leafwise pressure. Assume the leaves and field are rotational on $s<0$, and on $s>0$ every magnetic line is a planar ellipse, circles allowed. There is no assumption on parametrization, coplanarity or similarity. Then the rotation continues on a smaller positive collar. In the nonazimuthal case the potential there is a translated inverse-radius potential, all ellipses have the same focus and semimajor axis, and the field is force-free. The leaves in this force-free conclusion need not be uniquely determined by the field.

This encompasses elementary coordinate maps with infinitely many harmonics in magnetic time. It also gives an explicit rotational force-free model with closed lines of winding $(1,1)$ up to orientation. See [the seed](kepler.md).

## 1. Phase, volume and force

Use [finite time §1](finite_time.md#1-coordinates-at-the-join) for the return marking and a smooth pair of line labels. The purely azimuthal joining case follows from [X167, ends Theorem 3](../X167/ends.md#2-a-plateau-of-azimuthal-homology). Otherwise the meridional velocity is nonzero. We use a geometric phase $\theta$, writing
$$
 X=C_*+U c+V d,\qquad c=\cos\theta,\quad d=\sin\theta,\quad
 T=X_\theta,\qquad B\circ X=T/W,\quad W>0.
$$
Here $U,V$ need only be independent. The parametrization is smooth to the join, locally in the labels. Indeed the images of one normalized circuit converge smoothly to an embedded regular closed curve. The bounded ellipses have convergent subsequences of centers and generating vectors, and no limit can be a line segment. The limiting image is an ellipse. For a smooth choice of phase, determine the plane by three noncollinear samples, fit the conic in an orthonormal frame by five distinct samples, then take its center and positive shape square root and choose the initial phase at the section. The fit has full rank since a quadratic restricting to the unit circle with five zeros vanishes identically there. Use the orientation of the traversal. These operations are smooth and equivariant under rotation with the initial frame transported by that rotation. Inverting the phase along the curve is smooth since the angular speed is nonzero. This also transfers the rotational jets at zero to this phase. Equivalently one can use the same fitting and angular projection operations on the inner flow segments near the join, where the residuals of the ellipse representation have zero jets. All formal calculations below are in Taylor series at zero with division by nonzero series. No convergence is assumed.

For labels $i$ and volume determinant $H$ in line coordinates, divergence gives $H/W$ independent of $\theta$, so $W$ has degree at most three. The two force equations are
$$
 p_i W^3=W(T_\theta\cdot X_i-T\cdot T_i)
       - W_\theta T\cdot X_i+|T|^2 W_i .                     \tag{1}
$$
In particular the bracket in parentheses has degree at most one. These identities follow from the physical tension equation, including the derivative of the angular speed. At a purely poloidal join the angular advance has zero jets, so the rotational meridians are formally ellipses. This is impossible by [the poloidal proof](poloidal_ellipse.md).

Hence the azimuthal momentum is nonzero at zero. On the rotational jets $W$ is a flux multiple of $x y_\theta-y x_\theta$ by angular momentum conservation. The horizontal projection winds around the origin. Its two generating vectors are independent, and its interior contains the origin. Thus the horizontal part of the center is $U_{\rm hor}e_1+V_{\rm hor}e_2$ with $0\le e_1^2+e_2^2<1$. Write
$$
 X=K+U(c+e_1)+V(d+e_2),\quad
 W=D/\mu,\quad D=1+e_1 c+e_2 d,\quad K=k e_z.               \tag{2}
$$
The last condition means $K$ lies on the rotation axis and is used only for the rotational jets. At zero $(e_1,e_2)\ne(0,0)$, since otherwise the meridional projection $(\rho^2,z)$ would have zero signed area. Indeed $\rho^2$ would have only modes $0,2$ and $z$ only $0,1$. The winding numbers have absolute values $1,1$ because the horizontal ellipse winds once and the nonconstant height has just two critical points.

For any family of the form (2), allowing general $K$ and label-dependent $\mu$, define
$$
 F=|T|^2,\quad R=|X-K|^2,\quad A=|U|^2,\quad
 \Delta=A-|V|^2,\quad G=U\cdot V,\quad
 \mathcal P_i=p_i/\mu^2,\quad \beta_i=\mu_i/\mu.
$$
The acceleration is $-\mu^2(X-K)/D^3$. Thus (1) is
$$
 2\mathcal P_i D^3+2\beta_i F D+ F_i D-2F D_i+R_i
                   +2(X-K)\cdot K_i=0 .                    \tag{3}
$$
Rotate the phase so $(e_1,e_2)=(e,0)$ with $e>0$. Such changes on each line do not alter the determinant divided by $W$ or force balance. Here $F=A-\Delta c^2-2G cd$. The second and third harmonics of (3) give
$$
 3\mathcal P_i e^2=\beta_i\Delta,\quad \beta_i G=0,\qquad
 \Delta_i=2\Delta(e_i/e-2\beta_i/3),\quad
 G_i=2G(e_i/e-\beta_i).                                    \tag{4}
$$
The subscript on the scalar $e$ now denotes differentiation. For instance after using $d^2=1-c^2$ the cubic and $c^2 d$ coefficients before substitution are
$2\mathcal P_i e^3-2\beta_i e\Delta-e\Delta_i+2\Delta e_i$
and $-4\beta_i e G-2e G_i+4G e_i$ respectively.

## 2. Rotational jets select the Kepler ellipse

Primes denote the single label derivative on the rotational side. First choose a vertical phase so that $z=z_0+h d$ with $h>0$ and set $j=h'/h$. The rotational determinant is up to sign one half of
$$
 \mathcal H=(\rho^2)' z_\theta-(\rho^2)_\theta z'.
$$
It is a nonzero multiple of $D$. Its third harmonics force the frequency-two part of $R$ to scale as $h^2$. Indeed $R=\rho^2+(z-k)^2$ gives the same third harmonics and in $R'z_\theta-R_\theta z'$ the two equations are $(R_2)'=2j R_2$ for the complex coefficient and its conjugate. Thus the traceless part of the Gram matrix of $U,V$ is either zero formally or nonzero already at zero, with fixed eigendirections in the vertical phase.

**Circles.** In the first case $F=A$ and (4) gives $p'=0$. Keep the vertical phase and denote the two entries of the offset by $e_1,e_2$. Here $e_1\ne0$ at zero by the area test. With $R=A(1+|e|^2+2e_1 c+2e_2 d)$, the first harmonics of (3) give $2\beta A+3A'=0$ and $k'=0$. The constant part gives $(A(1-|e|^2))'=0$. Set $U_0=A D$. Then $R=2U_0-\mathrm{const}$ and $z=k+h(d+e_2)$. The second harmonics of the determinant of $(U_0,z)$ imply $A e_1=\alpha h$, $A e_2=\gamma h$ for constants $\alpha\ne0,\gamma$. With $z_*=\gamma h^2/A$ the determinant is
$$
 \alpha h h'+h(A'-\gamma z_*')c+\alpha h z_*' d.
$$
It must be a nonzero multiple of $D$, so $h'\ne0$. If $\gamma\ne0$ the sine coefficient gives $h'/h=A'/A$, hence constant offset and then constant $A$, impossible. If $\gamma=0$, the cosine coefficient gives $A'=\alpha^2 h h'/A$. Constancy of $A-\alpha^2 h^2/A$ then gives $A'(e_1^2-1)=0$, also impossible.

**Noncircles.** Use the phase of (4). The offset direction is fixed in the vertical phase. In fact if $\beta\ne0$ formally then $G=0$ in (4), making that direction an eigenvector. If $\beta=0$ formally then (4) makes the traceless matrix in this phase a constant matrix times $e^2$. Comparison with its vertical-phase version proves the assertion and $e'/e=j$ in this latter case. Write
$$
 z=k+l(c+e)+m d,\qquad l'=j l,\quad m'=j m,\quad
 \Delta'=2j\Delta,\quad G'=2jG.
$$
Here $m$ is a height component. It is nonzero at zero. Otherwise the two parameter points $c=-e$, $d=\pm\sqrt{1-e^2}$ would give the same $R,z$, contrary to a single traversal of a simple meridian.

If $\beta\ne0$ formally, $G=0$ and the odd part in $d$ of (3) gives $k'=0$. Now $R=A(c+e)^2+(A-\Delta)d^2$. The even part of $\mathcal H$ divided by $m$ is
$$
 2j A e+2((A'-jA)e+A e')c^2+
             (A'(1+e^2)+2Ae e')c .
$$
Matching a multiple of $1+e c$ gives first $(Ae)'=j Ae$ then $A'(1-e^2)=0$. Thus $e'=je$, contradicting (4) since $\Delta\ne0$. Consequently $\beta=\mathcal P=0$ formally.

In the remaining case set $l=L e$, $m=M e$, $G=g e^2$ and $\Delta=\delta e^2$ with constants $L,M,g,\delta$ and $M\ne0$. The remaining force coefficients are
$$
 (1-e^2)A'+j(Ae^2-\Delta)=0,\qquad
 3e A'+2k'l=0,\qquad 6jGe+2k'm=0.                          \tag{5}
$$
If $e'(0)=0$ they give $A'(0)=k'(0)=0$ and the volume vanishes. Hence $e$ itself can be used as local label. The first equation integrates to $A=\delta+\lambda\sqrt{1-e^2}$. The last two give $k'= -3g e e'/M$ and $A'=2g L e e'/M$. Thus $\lambda=0$ and $gL=0$.

For the last volume condition put $E=e c$, $Y=e d$ and translate $k$ by a constant. Then
$$
 k=-3g(E^2+Y^2)/(2M),\quad z=k+L(E+E^2+Y^2)+M Y,
 \qquad R=A(1+E)^2+2g(E+E^2+Y^2)Y .
$$
The determinant of $(\rho^2,z)$ in $(E,Y)$ must be a label multiple of $1+E$. If $g\ne0$, $L=0$, its odd part in $Y$ divided by two is
$$
 gY\{M(1-E)-3A(1+E)/M\},
$$
impossible. For $g=0$ the half determinant is $A(1+E)(M+2L Y)$, so $L=0$. Thus, to every order, we have
$$
 A=\mathrm{const}>0,\quad G=0,\quad \Delta=Ae^2,\quad
 \mu=\mathrm{const},\quad k=\mathrm{const},\quad
 z=k+M e d,\quad M\ne0 .                                   \tag{6}
$$
No continuation conclusion follows just from matching jets. We next use the full equations on the smooth exterior.

## 3. Reduction of the actual exterior to Kepler motion

On a small exterior collar $W$ has degree at most one. To prove this let $Z$ be the vector coefficient of $X$ at frequency one and $S=Z\cdot Z$ with the complex bilinear product. By (6), $S\ne0$ near the join. Where the top possible coefficient $W_j$ for $j=3$ is nonzero, (1) first gives $p_i=0$ by degree, then its frequency $j+2$ gives
$$
 -S\,\partial_i W_j+(j/2)W_j\,\partial_i S=0 .
$$
Hence $W_j S^{-j/2}$ is locally constant using any local branch. This relation holds by continuity at the boundary of its nonzero set and trivially on the interior of its zero set. The joining value is zero, so $W_3=0$. Repeat with $j=2$. This works without an active-pressure hypothesis.

Therefore (2) applies with $K$ allowed to move in space, determined by the center and the first harmonic of $W$. Smoothly align the phase as in (4) since $e(0)>0$. Now (4) in both label directions gives $G=0$ and a positive constant
$$
 L_*=\Delta\mu^{4/3}/e^2,\qquad p=p_*+L_* r/2,\qquad r=\mu^{2/3}.
$$
Put
$$
 t=D/r,\qquad Z_*=(A-L_*/r^2)r,\qquad W_*=(1-e^2)/r .
$$
Direct expansion yields
$$
 R=L_* t^2+2Z_* t-Z_* W_*,\qquad
 Q=p+|B|^2/2=p_*+L_*/t+Z_*/(2t^2).
$$
The full force equation $dQ=-t^{-3}(X-K)\cdot dX$ becomes
$$
 2(X-K)\cdot dK=d(Z_* W_*)-3t\, d Z_* .
$$
Comparing the constant and first harmonics gives $2W_*\,d Z_*=Z_*\,dW_*$. By (6), $Z_*=0$ initially, and $W_*>0$, so $Z_*=0$ throughout. This also gives $dK$ perpendicular to the orbit plane.

Write
$$
 X=K+a\big[(c+e)u+w d v\big],\qquad
 a=\sqrt{L_*}/r,\qquad w=\sqrt{1-e^2},\qquad n=u\times v
$$
with $u,v$ orthonormal. The normal $n$ has rank two on the joining family and thus nearby. Indeed by (6) $u$ is horizontal and rotates through the azimuthal angle, while the vertical component of $v$ is $M e/(a w)$ with nonzero derivative in the label. This component is strictly between $-1$ and $1$ by nonzero horizontal projected area, and nonzero. Writing $dK=n\kappa$ for a one-form on the labels, $d^2K=0$ gives $dn\wedge\kappa=0$ after perpendicular projection, hence $\kappa=0$. The focus is fixed.

## 4. Incompressibility fixes the planes

Introduce frame forms by
$$
 du=v\omega+n\eta,\qquad dv=-u\omega+n\zeta
$$
on the two-dimensional label space. The determinant divided by $a^3 D$, up to orientation, is the coefficient of the area form
$$
 \left(w\,d\log a+\frac{c-e}{w}\,de+e d\,\omega\right)
 \wedge\left((c+e)\eta+w d\,\zeta\right).                  \tag{7}
$$
Here the plain scalar $d$ in $e d$ and $w d$ is $\sin\theta$. This follows by taking first the in-plane determinant of a label variation and the phase tangent and then its product with the out-of-plane variation. By divergence (7) is independent of phase. The $c$ coefficient gives $d\log a\wedge\eta=0$. At the join $\eta$ is nonzero on the azimuthal label tangent, because $u$ rotates horizontally and $v$ has nonzero vertical component. Thus the kernel of $\eta$ crosses the join. The semimajor axis $a$ is constant along its integral curves and constant initially, hence constant on a collar.

The other three harmonics of (7) now give
$$
 de\wedge\zeta=0,\qquad \omega\wedge\eta=0,\qquad
 de\wedge\eta=e w^2\omega\wedge\zeta .
$$
The two-form $de\wedge\eta$ is nonzero by the constant term of (7). Thus $u$ has rank one by its differential formula. Use local coordinates $(e,\alpha)$ with $u=u(\alpha)$ a unit-speed spherical curve. Each such arc is already given by the joining torus, since the rank there along the azimuthal label alone is one. Hence it is on the horizontal equator. Take $T_0=u_\alpha$ and $N_0=u\times T_0$, the fixed vertical unit vector up to sign. Write $v=\cos i\,T_0+\sin i\,N_0$. Then $\omega=\cos i\,d\alpha$, $\eta=-\sin i\,d\alpha$ and $\zeta=di$. The equations just obtained give $i_\alpha=0$ and $i_e=\tan i/(e w^2)$, recovering $\sin i=\mathrm{const}\ e/w$ as at the join. Thus both the orbits and their velocities are carried to each other by rotation about the original axis. The equations for $Q,p$ in §3 give constant pressure and $Q=p_*+L_*^{3/2}/|X-K|$. This proves the theorem.

**Scope.** The conclusion uses planarity and the conic shape on a full exterior collar. The speed was arbitrary until the equation imposed (2). The proof does not exclude planar nonconics or general space curves.
