# Six Euclidean endpoint moments can miss the remaining level-four equation

Use \(T,n,b\) for the Frenet frame, \(w=W_0/4\), and \(r=\Xi_4-h_{FFF}\). Let \({\cal H}_\Gamma\) send the curvature and torsion on a fixed arclength interval \([0,L]\) to the endpoint motion in \(SE(3)\), with fixed starting frame and position.

**Theorem.** There are closed, embedded, real analytic Euclidean axes with \(h_F=-3/4,\ W_0=6,\ \inf|Q|>0\), solving the full quotient flow \(X\), on which a single real \(h_{FFF}\) satisfies
\[
 D{\cal H}_\Gamma[0,r]=0,\qquad h_{FFF}>\Xi_4^{\min}(s)\quad\text{for every }s.
\tag{1}
\]
The first equality has six scalar components. The function \(\Xi_4\) varies along the axis. The same construction works for \(D{\cal H}_\Gamma[\alpha r,\beta r]\) with any specified constants \((\alpha,\beta)\ne(0,0)\). For the two directions \(\alpha=\pm\beta\), the construction first varies the reference curvature slightly. Axes for different tests may differ.

### The six rows

Identifying infinitesimal spatial motions with their angular velocity and translation, at a closed axis the endpoint variation \([u,v]=[\delta\kappa,\delta\tau]\) has components
\[
 \int_0^L U\,ds,\qquad \int_0^L\gamma\times U\,ds,\qquad U=u\,b+v\,T .
\tag{2}
\]
In fact a change of the Frenet generator at \(s\) inserts an infinitesimal rotation about the line through \(\gamma(s)\) with angular velocity \(U(s)\). Equivalently differentiate \(g'=gA\) for the moving Euclidean frame \(g\) and integrate \((\delta g\,g^{-1})'=\operatorname{Ad}_g\delta A\). The two vectors in (2) are its spatial components.

Together the rows have rank six on **every** closed curve of positive curvature when \(u,v\) vary independently. A covector annihilating the image would give a Euclidean Killing field \(\xi=P+S\times\gamma\) perpendicular to both \(b\) and \(T\) everywhere. Thus \(\xi=f n\). Taking the \(T\) component of \(\xi'=S\times T\) gives \(-\kappa f=0\). The zero set of a nonzero such field is empty or contained in a line. This proves the rank assertion, also with analytic periodic variations (the component functions themselves are admissible tests). The rank can change after restricting the variations.

### A helical state with a tunable periodic mode

Use the real coordinates and the Frenet equations in [closed_axes.md](closed_axes.md). Fix \(k=\tau=1,\ q=i/4,\ p=J=0,\ q_1=-1/2,\ h_F=-3/4,\ w=3/2\) on a family of helical equilibria. Write \(a=\omega_F,\ \omega_G=1/8,\ \lambda=(\ell_{FG},\ell_{GG})\). Choosing \(h_{FF},\ell_{FF}\) to make the state stationary gives
\[
h_{FF}=3a/4-111/16,\qquad
\ell_{FF}=-9\ell_{GG}/4-a^2+33a/4-5337/256 .
\]
Let \(L\) be the seven-by-seven derivative of \(X\) in the state coordinates with all constants fixed. Put \(\sigma=\sqrt2\), the spatial angular speed of the helix. The two real coefficients of the remainder of \(\det(zI-L)\) on division by \(z^2+2\) are affine in \(\lambda\). Solving them makes \(i\sigma\) an eigenvalue, at
\[
D=768a^2-5408a+9539,\qquad
\lambda_1=-\frac{18432a^3-57600a^2-309848a+1050421}{192D},\qquad
\lambda_2=\frac{1253376a^3-13161216a^2+46626784a-55761031}{576D}.
\]
We use \(a_*\), the simple root in \((69/25,58/21)\) of
\[
\begin{split}
P(a)={}&42807066624a^6-860557934592a^5+7213195984896a^4\\
 &-32274594201600a^3+81314664441216a^2-109384509857728a+61374308169289 .
\end{split}
\tag{3}
\]
At this root the two remainder coefficients have invertible Jacobian in \(\lambda\), the pair \(\pm i\sigma\) is simple, and every other eigenvalue has nonzero real part.

Normalize the real mode to \(\delta k=\cos(\sigma s)\). Write \(B_c,B_s\) for the coefficients of \(k\,\delta\tau-\tau\,\delta k\) in the basis \((\cos(\sigma s),\sin(\sigma s)/\sigma)\); write \(F_c,F_s\) for those of \(\delta\Xi_4\) with constants fixed. Throughout a neighbourhood of \(a_*\) the mode varies analytically. At \(a_*\),
\[
B_c^2+B_s^2/2>0,\quad F_c^2+F_s^2/2>0,\quad
M(a):=B_cF_c+B_sF_s/2 \text{ has a simple zero},\quad
\partial_J\Xi_4=9.
\tag{4}
\]

The exact calculation of these finite data is in [endpoint_witness.py](endpoint_witness.py) and [endpoint_witness.txt](endpoint_witness.txt). For reproducibility, the matrix is differentiated from the accepted rational export in X64. Write \(\delta p=p_c\cos(\sigma s)+p_s\sin(\sigma s)/\sigma\). The two level-two equations give \(\delta\tau_c=-1+p_s/3,\ \delta\tau_s=-2p_c/3\) and \(q=(p-k'/k+i(w/k^2-\tau))/2\). Differentiating \(q_{j+1}=(\partial_s+2i\tau)q_j\) and \(J=\Im(\bar q q_2)\) determines both real state columns \(x_c,x_s\) in terms of \(p_c,p_s\). Two rows determine these last scalars and the checker verifies the full identities \(Lx_c=x_s,\ Lx_s=-2x_c\). The reduced numerator of \(M\) is (3) up to constant. Rational root isolation and gcds verify (4) and all denominators. For the complementary characteristic polynomial \(p(z)=\det(zI-L)/(z^2+2)\), the checker excludes zero via \(p(0)\). It excludes other imaginary roots, including another resonant pair, via the resultant of the even and odd parts of \(p(iy)\) in \(y^2\), after dividing the imaginary part by \(y\). These are internal exact checks.

### Periodic solutions with zero screw pitch

For each \(a\) near \(a_*\) start at a small deviation \(x\) from the helical state. Integrate \(X\) and the Frenet equations for time \(P_0\) near \(P_h=2\pi/\sigma\). Let \(R,D_t\) be the rotational part and the displacement of this cell, with initial point zero. Use the rotation vector \(\boldsymbol\omega=\log R\) near the identity. Impose \(\boldsymbol\omega\cdot D_t=0\). At the helix, for one full turn \(D_t=(P_h\tau/\sigma)e_D\), where \(e_D=(\tau T(0)+k b(0))/\sigma\), and \(\partial_{P_0}\boldsymbol\omega=\sigma e_D\). The derivative of the pitch equation in \(P_0\) is \(P_h\tau\ne0\). Solve it analytically for \(P_0(x,a,\lambda)\). On the equilibrium family this time is \(P_h\).

Now impose periodicity of the seven state variables. Denote by \(G(x,a,\lambda)\) their displacement after this choice of time. At \(x=0\), \(G=0\) and \(D_xG=e^{P_hL}-I\) because the state is stationary. Its kernel is exactly the real resonant plane by the spectral checks. At resonance, split off that plane and its five-dimensional invariant complement. Fix the initial phase by writing \(x=t x_c+y\), with \(y\) in the complement. Project the seven equations onto the complement and solve for \(y(t,a,\lambda)\). The other two equations are divisible by \(t\), since \(y(0,a,\lambda)=0\). At \(t=0\) the derivative of the divided equations in the two components of \(\lambda\) has rank two. Here is the transversality argument. At the simple eigenvalue the two real coefficients of the characteristic remainder give the real and imaginary parts of the characteristic polynomial at \(i\sigma\) by an invertible real change of basis. Implicit differentiation of the simple root multiplies this complex number by a nonzero scalar. On the resonant plane variation of \(e^{P_h L}-I\), projected back to the plane, is multiplication by \(P_h\) times that eigenvalue variation: the change of eigenbasis commutes with the identity there, and the coupling to the complement is removed by the projection. Acting on \(x_c\ne0\) is a real isomorphism from complex multipliers to the plane. This proves the rank claim and justifies solving for \(\lambda(t,a)\). Thus the zero-pitch periodic cells are genuine analytic solutions. Their first-order state mode at fixed \(a\) is \(x_c\cos(\sigma s)+x_s\sin(\sigma s)/\sigma\); changing profile constants can add a constant term to the first variation of \(\Xi_4\).

For these cells \(\boldsymbol\omega(t,a)=t V(a)+O(t^2)\) with \(V\ne0\). As in the Frenet variation in [closed_axes.md](closed_axes.md), in the orthogonal basis \(e_\perp=(kT(0)-\tau b(0))/\sigma,\ n(0)\), the transverse part of \(V\) is
\[
\frac{P_h}{2\sigma}\left(B_c e_\perp+\frac{B_s}{\sigma}n(0)\right).
\]
The pitch equation removes its component along \(e_D\). The direction \(e=(\boldsymbol\omega/t)/|\boldsymbol\omega/t|\) is analytic through \(t=0\). For \(t\ne0\) each cell acts by a pure rotation about an axis parallel to \(e\). Its closest point \(c_t\) to the origin satisfies \((I-R)c_t=D_t,\ c_t\perp e\). With signed angle \(\theta=\boldsymbol\omega\cdot e\),
\[
c_t=\tfrac12\{D_t+\cot(\theta/2)e\times D_t\}.
\]
In particular \(t c_t\) extends analytically through zero.

### Satisfying both moments with the same constant

Fix \(V_1=\alpha b+\beta T\). First take \(k\alpha+\tau\beta\ne0,\ k\beta-\tau\alpha\ne0\). The pure torsion and pure curvature tests both satisfy this at the stated helix. Use an origin on the rotation axis. Define on one cell
\[
m_t=((\gamma-c_t)\times V_1)\cdot e,\qquad
h_{FFF}(t,a)=\frac{\int_0^{P_0}\Xi_4\,t m_t\,ds}{\int_0^{P_0}t m_t\,ds}.
\tag{5}
\]
At \(t=0\), \(t m_t\) tends to a nonzero constant proportional to \(e_D\cdot V_1=(k\alpha+\tau\beta)/\sigma\), by the formula for \(c_t\). Thus (5) is analytic, tends to the helical \(\Xi_4\), and enforces the axial component of the second moment in (2).

Write \(I(t,a)=\int_0^{P_0}(\Xi_4-h_{FFF}) V_1\cdot e\,ds\). It vanishes at \(t=0\). The helical \(V_1\) has perpendicular part \((k\beta-\tau\alpha)(e_\perp\cos(\sigma s)+n(0)\sin(\sigma s))/\sigma\). Its mean along \(e(0,a)\) is zero. Consequently all constant first variations of \(\Xi_4-h_{FFF}\) drop out. Differentiating \(I\) gives \(I_t(0,a)\) equal to a nonvanishing smooth factor times \(M(a)\) from (4). The simple zero lets us solve \(I/t=0\) analytically for \(a(t)\) near \(a_*\). Both axial moments are now zero. Since \(\theta_t(0,a_*)\ne0\), choose the resulting angle to be \(2\pi/N\) for each sufficiently large \(N\). On the \(N\) cells the transverse components of each vector in (2) cancel by rotation. With (5) and \(I=0\) this proves all six equalities. Changing back to the original spatial origin adds a cross product with the already vanishing first moment.

The embedding argument in [closed_axes.md](closed_axes.md) uses only zero pitch, the nonzero limiting displacement, and the strictly positive helical axial velocity. It applies to these cells. The same harmonic Cauchy construction realizes their multipoles. The lower bound in (1) is strict: at the helix the quadratic in \(J\) has strictly positive leading coefficient and nonzero first derivative \(9\) at \(J=0\), so its value strictly exceeds its minimum. Equation (5) tends to that value. Compact one-cell continuity preserves the strict gap everywhere on the closed curve. The nonzero harmonic amplitude of \(\Xi_4\) in (4) persists for the branch with \(a=a(t)\), since the extra first variation of the equilibrium value is constant in \(s\). The pointwise last equality fails.

For a specified \((\alpha,\beta)\) violating one of the two displayed nonvanishing conditions at \(k=\tau=1\), vary the reference \(k\) slightly with \(\tau=1,\ \Im q=1/4,\ \Re q=0\) fixed and use \(w=k^2(1+2\Im q)\). The stationary conditions for \(h_{FF},\ell_{FF}\), the two spectral crossing conditions in \(\lambda\), and the simple zero of \(M\) are nonsingular. They continue analytically in \(k\) by the same implicit-function arguments. All strict inequalities and the nonresonance persist. Now choose \(k\) with \((k\alpha+\tau\beta)(k\beta-\tau\alpha)\ne0\). This produces the same counterexample at finite nonzero \(W_0\). If a prescribed magnitude of \(W_0\) is desired, a spatial dilation by \(d>0\) keeping the speed of the field on the axis equal to one sends \(W_0\) to \(d^{-3}W_0\), \(h_F\) to \(d^{-2}h_F\), and \(r\) to \(d^{-2}r\). Both zero endpoint moments and the strict bound persist. Spatial reflection reverses \(W_0\); for the mixed test the binormal has the opposite parity to the tangent, which is handled by starting with the correspondingly reflected test.

The theorem addresses one six-component endpoint test at a time. The six functionals intrinsically take a **pair** of variations. Choosing several different insertions, or weights depending on the residual itself, can produce additional equations. In particular the pointwise requirement that one \(h_{FFF}\) fit the whole orbit survives.
