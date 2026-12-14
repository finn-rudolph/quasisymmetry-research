# Intrinsic uniqueness of the resonant trace

**CLAIM, internal proof.** Let an oriented smooth Riemannian two-torus carry two smooth nonvanishing tangent fields $B_1,B_2$. Assume for each that

1. the intrinsic metric dual $\beta_i$ is closed,
2. the orbits form a smooth circle fibration, and
3. $b_i=|B_i|$ is constant along its own orbits.

If the primitive orbits have the same **unoriented** homology class, the fields are constant multiples of each other. No agreement of the covector periods on a transverse cycle is assumed. Constant strength is allowed.

In particular the metric and the line class of a resonant angular QS torus determine its whole tangential trace up to scale, independently of current, pressure and flux spacing. No ambient extension is used in this theorem. It is a stronger version of the parallel-line argument in [revolution.md](revolution.md).

## 1. Coordinates and a common orbit

Reverse a field if necessary so the oriented classes agree. Because $\beta_i$ is closed, its integral $A_i>0$ around the common class is the same on each orbit. Set $T_i=B_i/b_i$. Intrinsically
$$
 \nabla_{T_i}T_i=\nabla\log b_i,
 \qquad \mathrm{length}(\text{orbit through }p)=A_i/b_i(p).          \tag{1}
$$
Indeed closedness gives $\nabla_{B_i}B_i=\nabla (b_i^2/2)$ and the strength is constant along the orbit.

Every orbit of maximum strength for the first field is a shortest loop in the oriented class. In fact $A_i\le(\max b_i)\,\mathrm{length}$ for every such loop and equality holds on a maximum orbit of the corresponding field. The minimum lengths for the two calculations are the same. Equality in the estimate for $i=2$ on a maximum orbit of $B_1$ forces the positive tangent to agree everywhere with $T_2$ there. Thus the two foliations have a common orbit.

Use a circle coordinate $x$ of period $2\pi$ on the base of the first fibration. Lift just this coordinate to $\mathbb R$ to obtain a cylinder. The other angular coordinate $y$ on the cylinder has differential $2\pi\beta_1/A_1$. This defines a circle coordinate by integration, since its period is $2\pi$ on the orbit generator. It increases strictly and has degree one on each fiber. The deck generator for the base shifts $(x,y)$ by $(2\pi,\eta)$ for a constant $\eta$ modulo $2\pi$. The metric takes the form
$$
 E(x,y)^2\,dx^2+D(x)^2\,dy^2,\qquad D(x)=\frac{A_1}{2\pi b_1(x)}.
$$
There is no mixed component since $dy$ is dual up to scale to $B_1$. No condition on $E$ is needed except smooth positivity and the deck law.

## 2. Comparison by extrema

Use label and increasing orbit angles $(a,t)$ for the second fibration, with positive Jacobian relative to $(x,y)$. Their existence follows directly for straight-line flows, or by trivializing the oriented circle fibration. For instance the same construction using $\beta_2$ gives a cylinder with a constant shift in $t$, which can be removed by subtracting a linear function of $a$. Write the images as $x(a,t),y(a,t)$ on the cylinder. The first component is periodic in $t$ and acquires $2\pi$ when $a$ increases by $2\pi$. This follows from the primitive homology assumption and the positive degree. Let
$$
 m(a)=\min_t x(a,t),\qquad M(a)=\max_t x(a,t).
$$
At every realizing extremum $x_t=0$ and $y_t>0$. For the sign, use the auxiliary plane map $e^{x+iy}$ on the cylinder. The orbit maps to a positively oriented simple Jordan loop enclosing the origin. At any point of minimum or maximum radius its inward radial normal points to its inside. Hence its angular derivative is positive at such points, including when the orbit turns back elsewhere. Positive Jacobian gives $x_a>0$ there, with a uniform positive lower bound by compactness.

Both $m,M$ are locally Lipschitz. At any point where one of them is differentiable its derivative equals $x_a$ at every extremum realizing it, by comparison with the smooth function for that fixed $t$. Thus both functions increase strictly and are homeomorphisms of $\mathbb R$ with $m(a+2\pi)=m(a)+2\pi$ and the same law for $M$.

At either extremum (1) for $i=2$, paired with $\partial_x$, reads
$$
 \frac{E^2 x_{tt}}{|X_t|^2}-\frac{D'}{D}
        =\frac{1}{x_a}\frac{d\log b_2}{da}.
$$
Here $|X_t|$ is the speed in the intrinsic metric and $\partial_x a=1/x_a$ at the extremum. The first term is the coordinate acceleration there, and the connection term uses $\Gamma^x_{yy}=-D D'/E^2$. Multiplying by $x_a$ and using the signs of $x_{tt}$ gives almost everywhere
$$
 \frac{d}{da}\log D(M(a))\ \le\ -\frac{d}{da}\log b_2(a)
 \le\ \frac{d}{da}\log D(m(a)).                                  \tag{2}
$$
The difference of the two outer primitives is periodic and absolutely continuous. It is constant, and zero by the common orbit of §1.

Therefore $P=M\circ m^{-1}$ is an increasing homeomorphism with $P\ge\mathrm{id}$, $P(x+2\pi)=P(x)+2\pi$, $D\circ P=D$ and a fixed point. Every component of $\{P>\mathrm{id}\}$ is a bounded interval with fixed endpoints. Iteration toward the right endpoint shows $D$ is constant there. If $m(a)<M(a)$, the whole closed interval $[m(a),M(a)]$ lies in one such component by strict monotonicity and the fixed endpoints. At the two extreme points $D'=0$, so the two signs in the meridian equation force $d\log b_2/da=0$ at this label, even at an envelope corner. By (1) the entire orbit is geodesic. In this constant-$D$ band all first-fibration parallels are geodesics as well. The orbit tangent to one at an extremum must coincide with it by geodesic uniqueness. This is a contradiction. The argument does not require $E$ to be independent of $y$.

Thus every orbit is a common one. Their lengths in (1) give $B_2=(A_2/A_1)B_1$, with the appropriate sign if a field was reversed.

## 3. Consequences for a single equilibrium leaf

The assumptions are automatic for a resonant angular torus of a regular filling. Indeed $J$ is tangent by force balance with leafwise pressure, giving $d\beta=0$, and the rational straight direction gives the fibration. An isometry $P$ of this intrinsic metric preserving the primitive line up to sign therefore satisfies $P_*B=\pm B$ there. The absolute scale is 1 by the maximum norm. In particular **every connected intrinsic isometry group preserves the trace**. This also shortens §1 of [revolution.md](revolution.md), since rotations act trivially on homology. For the latter specialization, rotational invariance gives a meridional component depending only on the meridian parameter. If it is nonzero everywhere, every line traverses all meridians and strength is constant. If it has a zero it must vanish identically, since motion between zeros of an autonomous scalar ODE cannot close. Closedness now gives $B=G\rho^{-2}\partial_\phi$.

Suppose a Euclidean reflection takes the torus to itself, acts on homology by fixing the meridian and reversing the preferred longitude, and the resonant class is longitudinal. Then the field is reversed on the torus and the meridional circulation is zero. This needs **no symmetry of nearby tori**. For the last conclusion integrate $P^*\beta=-\beta$ around the fixed meridian class. For vacuum the reflection identity extends to the enclosed solid by Neumann uniqueness, using the longitudinal circulation. It also follows by Cauchy uniqueness from the boundary trace and harmonic continuation. In this case the shear vanishes on the selected torus as shown below.

### A mirror, vacuum and shear

Let the reflecting plane meet the torus. For the above symmetry such an intersection is automatic by connectedness. In a neighbourhood of a fixed point of the mirror the vacuum is reversed by reflection on both sides, by analyticity. The field there is normal to the mirror plane. A small disk in that plane is a local transversal, fixed pointwise by the reverser. The selected orbit through its center closes by resonance. In a neighbourhood of that entire orbit the field has the reversal identity by the same continuation from the enclosed solid. The germ of the return map $P_0$ on the disk for one primitive circuit equals its inverse. Indeed reflection conjugates positive-time return to negative-time return and is the identity on the section. The map fixes a curve through the center (the selected torus intersects the plane transversely and all its lines close in one circuit). Its derivative preserves orientation and the return flux area by solenoidality, so both eigenvalues are $1$. Since its square is identity, the derivative is identity. The germ itself is identity by the local diffeomorphism $(\mathrm{id}+P_0)/2$, which conjugates this involution to the identity. In particular the transverse linear return has zero twist. In straight-line coordinates the primitive return of a sheared rational torus has a nontrivial off-diagonal entry, so the magnetic shear is zero. In fact an open set of closed lines also gives finite return throughout the vacuum filling by analyticity of the global potential map.

### A mirror and nonzero current

For any field with these trace hypotheses Stokes' theorem gives zero net current through a meridian disk of the enclosed solid. If $J=\lambda B$ with a **constant** $\lambda$, this gives $\lambda=0$ provided the toroidal magnetic flux through such a disk is nonzero. This last property holds if the transform stays in the finite chart throughout the enclosed regular levels.

Indeed take a smooth longitudinal angle on the solid using any product diffeomorphism with $D^2\times S^1$, and write $\eta$ for its differential divided by $2\pi$. For any solenoidal tangent field $T$ the integral of $\eta(T)$ against volume is its signed meridional disk flux, by integrating the equal fluxes across the product slices. On each regular torus the volume density in straight flux coordinates times the angular components of $B$ is a constant vector. Equivalently the closed transverse flux form has meridian period nonzero in the finite chart. The leaf integral of $\eta(B)$ against volume divided by the level differential therefore has fixed strict sign, since $\eta$ has longitude period 1 and meridian period 0. Integrate over regular levels, the core having zero volume. This argument also handles $J=\lambda(s)B$ with a continuous profile of one weak sign, forcing $\lambda\equiv0$ throughout the enclosed solid. No regularity of a limiting family of meridian disks at the core is needed. No sign condition on the net interior current is available in the unrestricted problem.
