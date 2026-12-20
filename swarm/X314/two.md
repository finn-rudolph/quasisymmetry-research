# The two-frequency case and its rotational solutions

**CLAIM.** This completes Theorem B of [finite.md](finite.md). Keep its hypotheses and notation, in particular equations (1)–(3) there. Frequency counts refer to the Cartesian position vector in magnetic time. The only nonsum-free positive support of size at most two, normalized to primitive period $2\pi$, is $\{1,2\}$. Write
$$
     X=c+a e^{i\theta}+\bar a e^{-i\theta}
          +b e^{2i\theta}+\bar b e^{-2i\theta}.
$$
We will use
$$
       h\, b^2=0,\qquad
       a\cdot db-2b\cdot da=-4(a\cdot b) h,\qquad
       4 b\cdot dc=a^2 h ,\qquad h=d\log\omega.                    \tag{7}
$$
These are exactly rows $4,3,2$ of (2). Also, at $b=0$, row one gives $a\cdot dc=-3\bar a\cdot db$. In particular $a\cdot c_i=0$ in any direction with $b_i=0$ there.

## 1. Resonance

On the selected torus each orbit has constant speed. Thus the four positive harmonics of $F=|X_\theta|^2$ vanish, giving
$$
             b^2=a\cdot b=a^2=\bar a\cdot b=0 .
$$
Here $a\ne0$ by primitivity. Its real and imaginary parts are orthogonal with equal nonzero lengths. Orthogonality to both gives $b$ along a real line, so $b^2=0$ implies $b=0$. The orbits are circles.

Use $y$ as a label on the circle of lines on this torus and $s$ transverse to the torus. Write $X=c+\rho \nu(\theta)$ with $\nu$ the outward radial unit vector in the plane and $n$ its unit normal. The circulation $2\pi\omega\rho^2$ is constant by closedness of the magnetic covector on the torus. Since the speed $\omega\rho$ varies between orbits, there is an arc with $\rho_y\ne0$, hence $h_y\ne0$ (here $h_y=h(\partial_y)$). By (7), $b^2=0$ in a neighborhood. At the trace $b_s^2=0$ follows by two derivatives, and $a\cdot b_s=0$ by the second equation of (7). Two orthogonal null vectors in complex dimension three are dependent. Hence $b_s$ has no component along $n$.

This recovers just the first variation used in [X169, planar §§3–5](../X169/planar.md), without planarity of any adjacent orbit. For clarity write
$$
 v_i=\nu\cdot X_i,\qquad w_i=n\cdot X_i\quad(i=y,s).
$$
Both $w_i$ are constants plus first harmonics. Also $v_y=\rho_y$, since $a\cdot c_y=0$. The action variation on a family of closed lines is $d\oint B^\flat=-T\,dp$, with $T$ the period in magnetic time. This follows by integrating $dB^\flat(\partial_i,B)=-p_i$. Taking another derivative yields $dT\wedge dp=0$. Thus $dp=0$ on this arc, since $T_y\ne0$ and $p_y=0$. It follows that $J=\lambda B$ there with $B\lambda=0$ on each orbit, by taking divergence in $J=\lambda B+B\times\nabla p/|B|^2$.

Let $D=\nu\cdot\nabla_\nu B$, $C=\nu\cdot\nabla_n B$, $A=n\cdot\nabla_\nu B$. The difference $A-C$ is constant along the orbit by the current equation. The normal variational system in magnetic time is
$$
        \dot v_i=D v_i+C w_i,\qquad
        \dot w_i=A v_i-D w_i .
$$
The frame derivative cancels the tangential variation, the time normalization adds only a tangent vector, and divergence gives the negative diagonal since the speed is constant. So $H_0=v_y w_s-v_s w_y$ is constant and nonzero. Then
$$
 A=(\dot w_y w_s-w_y\dot w_s)/H_0
$$
has degree at most one by cancellation of the second harmonic. In
$$
         v_y\dot w_y=A(v_y^2+w_y^2)-(A-C)w_y^2
$$
a nonconstant $w_y$ would force $A$ constant by the third harmonic, $C=0$ by the second, then a contradiction in the first harmonic since $v_y\ne0$. Thus $w_y$ is constant in time.

Consequently $n_y=0$ along the arc, and the centers move normally to fixed parallel planes. The radii vary and $\omega\rho^2$ is fixed, so the trace on this annular patch is $B=c_*\nabla\phi$ for a fixed rotation line. The propagation argument of [X169, planar §5](../X169/planar.md) applies directly. It uses only an azimuthal annular trace at constant pressure to give flatness of the rotation defect, then one-turn return of nearby orbits to kill meridional velocity. Here one turn follows from the smooth family of primitive closed lines about each trace circle. Variation of radius on the patch fixes the azimuthal law. Hence $B=c_*\nabla\phi$ globally, and all supplied tori consist of rotation circles.

## 2. Transverse QS forces congruence

In (3) the nonconstant $F$ is independent of $y$. Its positive frequencies $4,3,2,1$ determine respectively $b^2,a\cdot b,a^2,\bar a\cdot b$. The mean determines $a\cdot\bar a+4 b\cdot\bar b$. This fixes the entire real Gram matrix of
$$
             \Re a,\ \Im a,\ \Re b,\ \Im b
$$
up to a parameter $x=b\cdot\bar b$. More precisely its derivative in $x$ is diagonal with entries $-2,-2,1/2,1/2$. Its determinant therefore has nonzero quartic coefficient. It must vanish since there are four vectors in three dimensions. Thus $x$ belongs to a finite set and is constant by continuity. The Gram matrix is fixed.

The curves are consequently congruent in time up to Euclidean motion. In particular either all are planar or none are. As in [finite.md, §2](finite.md), there is a smooth periodic choice of proper rotation $O(y)$ transporting the centered reference orbit to each centered orbit. Write
$$
            X=c(y)+O(y)\,r(\theta),\qquad
            v=O^{-1}c_y,\qquad O^{-1}O_y=[\Omega]_\times.
$$
We use $[\Omega]_\times w=\Omega\times w$. Then
$$
             (v+\Omega\times r)\cdot r'=A.                          \tag{8}
$$

## 3. Nonplanar trace

Use $a,b$ for the fixed positive coefficients of $r$ in this paragraph. By the three nonconstant positive frequencies of (8),
$$
       \Omega\cdot(a\times b)=0,\qquad
       v\cdot b=0,\qquad
       v\cdot a+3\Omega\cdot(\bar a\times b)=0 .                      \tag{9}
$$
The space of real $(v,\Omega)$ satisfying (9) has dimension at most one.

If $b$ spans a plane over the reals (real and imaginary parts independent), let $n$ be its normal. Then $a\cdot n\ne0$. If $\Omega\cdot n=0$ the first equation forces $\Omega=0$ because both parts of $b$ are in the plane and independent. Then $v=0$ by nonplanarity. Thus evaluation of $\Omega\cdot n$ is injective. If $b$ spans a line, it is nonzero and the projections of the parts of $a$ perpendicular to that line span its orthogonal plane. The first equation forces $\Omega$ along the line. The other equations give $v=0$, again proving the dimension bound.

Immersion now makes $(v,\Omega)$ a nowhere-zero scalar multiple of a fixed pair. The rigid motion therefore follows one one-parameter subgroup, by integrating its body velocity. Since the scalar has fixed sign and $O,c$ are periodic, this subgroup has a positive period and is a rotation. Its action takes $X(\theta,y)$ to another point of the same $\theta$, preserving $B=\omega X_\theta$. This gives a rotational trace. Its meridional speed is nonzero by immersion, and the angular momentum is a constant by closedness on the torus. It cannot be zero, since an orbit would be meridional. [Lemma 2](finite.md) now gives the same rotation on the field. The global form is determined in §5 below.

## 4. A planar transverse trace with possibly nonplanar neighbors

Use (4) and (5) of [finite.md](finite.md). To avoid conflict with the vector coefficients write the ellipse as $q=(a_0\cos\theta,b_0\sin\theta)$ with $a_0,b_0>0$ distinct, and $a=(a_0,-i b_0,0)/2$ in its moving frame. Thus $b=0$ on the trace. Write
$$
 X_y=\sigma Jq+\lambda n,\qquad
 \lambda=v_3+p_1\cos\theta+p_2\sin\theta,\qquad \sigma\ne0 .
$$
These use the center and frame of §2. The vector $a_y$ differentiated in fixed space and expressed in the moving frame is
$$
                a_y=(i\sigma b_0,\sigma a_0,p_1-i p_2)/2.
$$
In particular $a\cdot a_y=0$ and $a,a_y$ are independent even over $\mathbb C$.

At a label where $b_s=0$, $X_s$ has degree at most one with its constant part perpendicular to the orbit plane, by the observation after (7). Thus the comparison of opposite axis endpoints in (5) of [finite.md](finite.md) gives $p_1=p_2=0$.

Otherwise $a\cdot b_s=0$ by (7). Exterior differentiation of the middle equation of (7) gives $a_y\cdot b_s=0$ since $b=b_y=0$ and $d(a\cdot b)=0$ there. The coefficient of order four in the volume equation is $i\det(a,a_y,b_s)=0$. Thus a nonzero vector in the span of $a,a_y$ is orthogonal to this span. Since $a^2\ne0$ and $a\cdot a_y=0$, this forces
$$
                    \sigma^2(a_0^2-b_0^2)+(p_1-i p_2)^2=0 .        \tag{10}
$$
Consequently $(p_1,p_2)$ belongs to one fixed finite set, including $(0,0)$, and at least one entry is zero. It is constant around the $y$-circle. The body angular vector $\Omega$ is constant as well, since $\Omega_3=\sigma$ and the other components give $p_1=-a_0\Omega_2$, $p_2=b_0\Omega_1$. The physical vector $O\Omega$ is then constant. Immersion requires $\lambda$ nonzero at all four axis endpoints by (5), so $v_3$ never vanishes. But $c_y=v_3 n$ has projection $\sigma v_3$ on $O\Omega$. This contradicts periodicity. The planar transverse possibility is excluded.

## 5. Rotational form in the two-frequency case

Write $s=r^2$ temporarily in cylindrical coordinates about the rotation found in §3. Since $[R,B]=0$, $R p$ is a constant by force balance and zero by the rotational trace, so $R Q=0$. Thus $B\cdot R$ is a first integral. All nearby orbits still have nonzero meridional and azimuthal speeds and stay near the selected torus over their primitive periods by smooth dependence. Apply the horizontal Wronskian and height argument of [finite.md, §4](finite.md) to each of them. They have a centered horizontal ellipse at frequency one and vertical position at frequency two plus a constant. In particular the vector $b$ is a nonzero complex multiple of the vertical unit vector, and $b^2\ne0$. By (7), $\omega$ is constant and $b\cdot dc=0$, so the vertical center is constant as well. Choose it as height zero and divide $B$ by this positive constant $\omega$, with the corresponding rescaling of $p$. In these units
$$
            Q=Q_0-\tfrac12(r^2+4z^2)
$$
by the trajectory accelerations. All resulting analytic equalities extend on the connected domain.

In meridional coordinates $(s,z)$ the normalized flow preserves $ds\,dz$ by rotational divergence. Its nearby orbits are nondegenerate ellipses
$$
       s=c_0+a_*\cos t+b_*\sin t,\qquad z=d\cos t,\qquad
       \dot t=2,\qquad d>0,\quad b_*\ne0 .
$$
The center and coefficients depend smoothly on a transverse parameter. Indeed choose a local cross section and use the smooth phase of the nonzero second height harmonic. Nondegeneracy follows from nonzero meridional speed. The Jacobian of this parametrization by $t$ and the transverse parameter is independent of $t$. With primes for parameter derivatives it is
$$
       c_0'd\sin t+(d a_*'-a_* d')\sin t\cos t
                      + b_*d'\cos^2t+d b_*'\sin^2t .
$$
It follows that $c_0>0$, $\alpha=a_*/d$ and $\beta=-b_*/d\ne0$ are constant. Consequently, with $v=B_z$ in these units, the actual field satisfies
$$
 \begin{split}
 v&=2(s-c_0-\alpha z)/\beta,\qquad B(s)=\alpha v-2\beta z,\qquad
 E=z^2+v^2/4,\\
 (B\cdot R)^2&=c_0^2-(\alpha^2+\beta^2)E,\qquad
 p=Q_0-c_0-2E .                                                   \tag{11}
 \end{split}
$$
For the squared angular momentum use the determinant of the two axes of the horizontal ellipse. Its square is the product of the minimum and maximum of $s$. For pressure use that horizontal kinetic energy plus $s/2$ is $c_0$. These equalities extend analytically, since they use only $s,z$, Cartesian components and the rotation field.

The domain avoids the rotation line. At $s=0$ the right side for the squared momentum is nonpositive, with equality at only one height, incompatible with an open neighborhood. In $s>0$ this squared momentum cannot vanish either, as its right side at any zero has nonzero gradient. The pressure is nonconstant and the only critical set is $s=c_0,z=0$. Every supplied torus is preserved by $R$ by tangency on the regular pressure levels and continuity. The pressure is critical along the supplied axis by shrinking of the tori (an off-axis transverse arc of equal pressure through a regular point there would force constancy on a tube). Thus the axis is this circle. A primitive trajectory makes one horizontal turn and two meridional turns, so $|\iota|=2$. This proves all assertions of Theorem B.

## 6. All quadratic total pressures

**Corollary.** If the Cartesian total pressure $Q=p+|B|^2/2$ is a polynomial of degree at most two on a nonempty open subset, a single angular QS torus forces the oscillator (11), with the same symmetry conclusions. There is no resonant member.

Continue the quadratic by analyticity and diagonalize its constant Hessian. A scalar Cartesian coordinate of a trajectory satisfies $x''=k x+d$ in magnetic time with constants $k,d$ fixed by this diagonalization. Each trajectory is bounded for all real times. For $k>0$ this would force a fixed coordinate throughout an open volume, impossible. For $k=0$ it forces $d=0$ and the coordinate constant along each orbit. For $k<0$ the coordinate is a sinusoid of fixed frequency $\sqrt{-k}$ about a fixed offset. If at most two distinct positive frequencies occur, apply [finite §1](finite.md) and Theorem B. The azimuthal case has total pressure of the form $\text{constant}+c^2/(2r^2)$ and cannot occur.

If there are three distinct frequencies, write the three centered coordinates as $\Re(a_j e^{i\omega_j t})$. Each coefficient of $|B|^2$ at $2\omega_j$ is $-\omega_j^2 a_j^2/4$. The frequencies need not be commensurable for these coefficients to be uniquely determined, by independence of exponentials. On the angular torus vary the starting point along a fixed phase circle. The entire time waveform of $|B|^2$ is the same since the phase advances at a constant multiple of $|B|^2$, even in resonance. Hence each $a_j^2$ is constant along the circle and so is each $a_j$ by continuity. This would make the starting point fixed, a contradiction.
