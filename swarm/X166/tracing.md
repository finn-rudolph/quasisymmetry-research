# A lower bound from field lines, and a uniform fourth-order obstruction in vacuum

**X166 CLAIM, pending independent review.** The numerical part is separate. Sections 1–2 give a computable lower bound on a familiar objective. Sections 3–5 use the **particular vacuum P5** result reviewed in [X164](../X164/REVIEW.md#L24) to prove a class-dependent lower bound. There is no assumption of an exact QS germ, no convergence of a formal series and no estimate here of the class constant in engineering units.

## 1. Field-line data without a fitted surface

Let $b=|\mathbf B|>0$, $v=1/b$, $\alpha=\mathbf B^\flat$. For any fixed positive constant $c$ let $F_s$ be the flow of $Y=c\,\mathbf B/b^2$. Form the scalar functions
$$
 v_s(x)=v(F_s x),\qquad \ell_s(x)=d v_s(x)=d v(F_s x)\,D F_s(x).
$$
Take any fixed probability measure $\mu$ on a finite time interval on which the flow exists. At each point compute
$$
 D(x)^2=\min_{\alpha_x(a)=c}\int|\ell_s(x)a|^2\,d\mu(s).
 \tag{1}
$$
The direction $a$ is a physical tangent vector at the start. It must be **the same** vector for every time in the fit. One convenient parameterization is $a=Y(x)+u e_1+w e_2$ in any orthonormal frame perpendicular to $\mathbf B(x)$. Compute the two unknowns by QR or SVD. At a rank change the minimum still makes sense but the fitted vector may be ill-conditioned. Do not regularize a least-squares minimum upward and still claim a lower bound. Use a stated measure including weights, and monitor convergence.

To compute (1) directly, trace $x'=Y(x)$ and the two columns $Z_i'=(\nabla Y) Z_i$, $Z_i(0)=e_i$. The response is $Yv(F_s x)$ and the columns are $d v(F_s x)Z_i(s)$. This needs the field and its first spatial derivatives along each line. It can use direct coil fields. No torus, transform or trial helicity appears in (1). Any discrete collection of shifts with positive weights summing to one works for the bound below. With only two times one usually fits the two unknowns exactly.

**Torus bound.** On a regular surface with [joint Boozer data](diagnostics.md#1-what-the-two-term-objective-measures) and $A=MG+NI$,
$$
 E_{M,N}^2\ \ge\ (A/c)^2
 \frac{\int D^2\,d\theta\,d\phi}{\int v^2\,d\theta\,d\phi}.
 \tag{2}
$$
For $A\ne0$ the actual surface vector $a=cK/A$ is admissible. In these angles $Y=c(\iota\partial_\theta+\partial_\phi)/(G+\iota I)$, so its flow preserves flat angular measure and transports $K=N\partial_\theta+M\partial_\phi$ into itself, even at a rational transform. Thus $\ell_s(a)=(c/A)(Kv)(F_s x)$. Average the resulting inequality, change variables and use the [surface identity](diagnostics.md#1-what-the-two-term-objective-measures). At $A=0$ (2) is trivial. This proof uses only properties on the torus and evaluated differentials of the ambient field. It applies whenever the stated angular data are available.

**Volume bound.** In vacuum take $c=G>0$ given by circulation divided by $2\pi$ around the axis. Then $I=0$ and $G$ is constant on a tube. For any $(1,N)$, on a solid $\mathcal V$ filled with regular tori off the axis and any known subset $\mathcal C\subset\mathcal V$,
$$
 \boxed{\quad
 \frac{\int_{\mathcal V} E_{1,N}(\psi)^2\,dV}{|\mathcal V|}
 \ \ge\ \frac{\int_{\mathcal C} b^2 D^2\,dV}{|\mathcal V|}.
 \quad} \tag{3}
$$
Indeed $dV=G v^2\,d\psi\,d\theta\,d\phi$, so the numerator before restricting to $\mathcal C$ follows from (2). The volume or its upper bound and the inclusion are necessary to use the right side as an exclusion. The local number $bD$ alone is not a pointwise lower bound on the two-term residual. The bound does not require knowledge of an angular map on $\mathcal C$. If there is no filling it does not certify that the field possesses one.

These are necessary tests for a low angular residual. The fit allows a radial displacement and a different vector at each starting point. It does not impose tangency to a user-selected torus, periodicity, divergence, a global helicity, or even the existence of magnetic surfaces. A field far from a requested target can have small $D$. The commutation idea is related to the invariance tests of [Burby, Kallinikos & MacKay, *Some mathematics for quasi-symmetry*, Thms. 4.2–4.4](https://arxiv.org/pdf/1912.06468#page=6) and to recovering a vector from strength derivatives as in [X164's vacuum argument](../X164/vacuum.md#does-the-pressure-unrestricted-theorem-imply-n). Here the proposed numerical use is a **lower bound with finite shifts** on the specifically normalized two-term objective. No priority claim is intended.

## 2. What it takes for this relaxation to give a nonzero floor

Fix units once. In the rest of this note $\mathbf B$ is vacuum, $c=G$, $F_s$ advances the vacuum longitude $\phi$ by $s$, $d\phi=\alpha/G$. This circle coordinate exists in a tube by closedness and the period. Take the **continuous uniform** measure on $[0,4\pi]$ for (1). The use of all shifts on this interval is important to the proof. Discretization for estimates still requires checking.

**A. One orbit, no surfaces.** Suppose $\gamma$ is a closed embedded orbit. Assume the trace $\tau$ of the linear transverse magnetic return belongs to $(-2,2)\setminus\{-1\}$. The determinant is one by flux preservation. These assumptions mean an elliptic return without resonances of orders 1, 2 or 3. Then the residual of the fit in (1) has a nonzero transverse Taylor coefficient of degree at most **four**, somewhere on the axis. In particular its RMS in a thin geometric tube of radius $a$ cannot be $o(a^4)$. See §3.

**B. Uniform version, allowing reoptimization.** Consider fields and axes subject to the following fixed bounds, in a common normalization.

* Each axis has length in $[L_-,L_+]$, $L_->0$, and an embedded normal tube of radius $d>0$.
* The fields are curl free and divergence free on that tube, with $0<b_-\le b\le b_+<\infty$ there.
* $\tau$ stays in a compact subset of $(-2,2)\setminus\{-1\}$.

There are constants $a_0,C_0>0$ depending only on these bounds such that for $0<a<a_0$ the RMS of $bD$ over the geometric tube of radius $a$ is at least $C_0 a^4$. Thus (3) gives a floor for filled cores containing such tubes with bounded ratio of volumes. In fact, if $2\pi\psi_c=\pi a^2$ is the enclosed flux, it suffices for the filled core to lie **inside** the radius $C a$ tube for fixed $C$, with a changed constant. See §4.

**C. Just three tori.** Fix distinct $0<t_1<t_2<t_3\le1$ and $C<\infty$. Keep B's field and axis bounds. At each of the three fluxes
$$
 2\pi\psi_i=\pi a^2 t_i
$$
take a regular magnetic torus contained in the geometric tube of radius $C a$. Require each to meet every vacuum longitude section in one simple curve enclosing the axis, with a smooth angular chart $(\theta,\phi)$ on that torus in which $Y=\partial_\phi+\iota_i\partial_\theta$. The enclosed flux is measured on the section. **No foliation between the tori or smooth common disk at the axis is required.** For all sufficiently small $a$ there is a strictly positive class constant $C_1$ such that
$$
 \boxed{\qquad \max_{i=1,2,3} E_{1,N_i}(\psi_i)\ \ge\ C_1 a^4 . \qquad}
 \tag{4}
$$
The $N_i$ may be arbitrary integers, even different on the three tori. The constants can depend on the fixed bounds, $C$ and the three $t_i$. Any strictly positive fixed weights in an RMS give the same exponent after adjusting the constant. Section 5 proves (4). For a disk $a$ is a flux radius, proportional to length when a reference field has been fixed. This excludes super-fourth-order decay in the stated family. It does not show that fourth order is attainable, or that a floor is large enough to matter in a particular device.

The uniformity is consequential. A nonvanishing Taylor coefficient in each field of a sequence by itself would not exclude reoptimization to make the coefficient arbitrarily small. The field bounds involve the **ambient vacuum field** near the orbit. They do not assume uniform bounds on high derivatives of the optimized flux coordinates. No such assumptions are supplied just by specifying a number of Fourier modes on a boundary.


## 3. Proof of A

Write $O_j$ for vanishing in transverse degrees below $j$ along the whole axis. Tangential differentiation preserves the order. Differentiation by any vector field tangent to the core there also preserves it, since its transverse coefficients are $O_1$.

### Recovering a vector field

On the axis the family of covectors $\ell_s$ restricted to $\ker d\phi$ has rank two. To see this, take any initial point of the orbit. There is a curved point reached at some $s_0\in[0,2\pi]$. At that point the transverse gradient of $v$ is nonzero, by $\nabla_\perp b=b\boldsymbol\kappa$ from vacuum acceleration. The restrictions of $\ell_{s_0}$ and $\ell_{s_0+2\pi}$ are independent. They are the pullbacks of this nonzero covector and its product with the linear return at the curved point, which has no real eigenvector. Hence the transverse least-squares matrix is positive definite on the axis and on a neighborhood by continuity. The minimizer $K_*$ is a smooth vector field there. Define
$$
 f(s,x)=K_* v_s(x),\qquad D(x)=\|f(\cdot,x)\|_{L^2(\mu)} .
$$
It is $f$ whose Taylor coefficients are used, not the norm at a zero.

Suppose $f=O_5$ for all $s$. Then
$$
 d\phi(K_*)=d\phi(Y)=1,\qquad
 [Y,K_*]v_s=Y f(s,\cdot)-\partial_s f(s,\cdot)=O_5.
$$
Here $Y v_s=\partial_s v_s$, and smoothness lets one differentiate vanishing coefficients in $s$. The bracket has zero $d\phi$ component. The spanning property gives $[Y,K_*]=O_5$. Put $W=Y-K_*$. Its restriction to the axis is transverse and transported by $Y$, hence fixed by the full return. No eigenvalue one is present, so $W=O_1$ and $K_*$ is tangent to the axis. Since $K_* v=O_5$, axial strength is constant.

The time-$2\pi$ map of $K_*$ on any fixed section is the identity through degree four. Indeed along this flow each $v_s$ changes by $O_5$ over one turn. The flow stays in an $O(r)$ neighborhood for initial transverse distance $r$ by smoothness and tangency. At return, use two $v_s$ as local coordinates on that section by the rank calculation. Since $[K_*,W]=O_5$ and both preserve the axis, the time-$2\pi$ return $P$ of $Y=K_*+W$ on a section agrees through degree four with the autonomous time-$2\pi$ map of $W$ there. To verify the composition, pull back $Y$ by the $K_*$ flow. Its derivative in time is a pullback of $[K_*,Y]$, hence $O_5$. The difference from the autonomous equation for $W$ in the moving frame contributes $O_5$ over bounded time.

### Flux area through the needed order

Let $\Omega=\iota_{\mathbf B}dV$ on a vacuum longitude section. This positive area form is preserved by $P$ since $\iota_Y\Omega=0$ and $d\Omega=0$ in the tube. Choose local Cartesian coordinates on the section making it $du\wedge dv_d$, for example by integrating its positive density in the second coordinate. The symbol $v_d$ is a disk coordinate here. The section linearization of $W$ exponentiates to the elliptic return. It commutes with that return, which can be put in rotation form by a real determinant-one linear transformation. The commutant of a noncentral rotation is the span of the identity and the generator $J(u,v_d)=(-v_d,u)$. The trace of this real logarithm is zero since the return determinant is one. Thus $W_1=\nu Jz$, $z=(u,v_d)$, with $e^{2\pi i m\nu}\ne1$ at $m=1,2,3$.

It is important that the fitted vector is **not assumed** to preserve area. To recover it let $h=\operatorname{div}_\Omega W$ on the section. Since $P$ and the time-$2\pi$ map $W^{2\pi}$ agree through degree four,
$$
 \int_0^{2\pi}h(W^s z)\,ds=
 \log\det D W^{2\pi}(z)=O_4.
$$
If the first nonzero degree of $h$ is $j\le3$, its integral at that degree simply averages $h_j$ along $e^{\nu Js}z$. On angular index $m\ne0$ this operator has multiplier $(e^{2\pi i m\nu}-1)/(i m\nu)$, nonzero for $|m|\le j$. It multiplies the constant index by $2\pi$. This is a contradiction, so $h=O_4$. **This step is the reason for excluding order three resonance** in the field-only estimate.

### A periodic disk through degree four

Now $W$ on the section is Hamiltonian through degree four. The polynomial vector through degree four is divergence free, so integrating its rotated gradient gives a Hamiltonian through degree five. A determinant-one change of coordinates puts it into the form
$$
 W=\omega(q)Jz+O_5,\qquad \omega(q)=\nu+\nu_2 q,\qquad q=|z|^2 .
$$
Indeed at each Hamiltonian degree $j=3,4,5$ remove the nonradial part by a homogeneous generating function of the same degree. Bracketing with $\nu q/2$ acts up to sign as $\nu\partial_{\arg z}$, invertible on that complement, and the generating flow changes no earlier degree. The only radial correction here is quartic in the Hamiltonian. These are local area-preserving changes taken by their actual time-one maps. This finite autonomous step is related to [Duignan & Meiss, *Normal Forms and Near-Axis Expansions for Beltrami Magnetic Fields*](https://arxiv.org/pdf/2108.03337#page=1). It follows here from the fitted vector and area calculation, without assuming nonresonance to infinite order for the magnetic return.

In the resulting section coordinates $X_0(z)$ put
$$
 X(z,\phi)=F_\phi\big(X_0(e^{-\omega(q)\phi J} z)\big).
$$
Since $P$ is the rotation by $2\pi\omega(q)$ through degree four, $X$ is periodic in $\phi$ through that degree, including longitudinal derivatives. Indeed substituting $\phi+2\pi$ gives the same Taylor coefficients as functions of $\phi$. The pullback of the section area is $du\wedge dv_d$ **exactly** since each factor preserves area. Moreover
$$
 (\partial_\phi+\omega R)X=Y(X),\qquad
 \partial_\phi X=K_*(X)+O_5,\qquad R=\partial_{\arg z}.
$$
The second identity uses transport of $W$ by $Y$ through degree four and the normal form on the initial section. Thus the strength in this map is longitude independent through degree four. The ambient magnetic one-form is exactly $G\,d\phi$. The Jacobian is $G/b^2$, obtained by contracting with the field and using the section area.

These are precisely the data needed by the [P5 rows](../X162/disk.md#3-checking-the-level-six-dictionary) with $I=\beta=0$ and constant pressure. The equations at shape degree four pair the field longitudinally and radially through four, use the determinant through three and take a disk curl of the degree-four covector. Any unprescribed fifth displacement enters the latter by a gradient. There is no need for a periodic fifth displacement. The first transverse strength derivative is nonzero by curvature somewhere, hence everywhere by the longitude independence just obtained. Normalize the constant axial strength and the nonzero linear term as in [X162 §1](../X162/disk.md#1-the-equations-in-one-gauge), and use $l=g\phi$ with $2\pi g$ the length. The ordinary cubic phase gauge is available, with $I=0$. The signed speed $n$ in those length units is nonzero since $\nu\ne0$.

Now apply the [accepted particular vacuum P5 exclusion](../X164/vacuum.md#independent-ending-from-the-particular-p5-equations) with the [reviewed P5 hypotheses](../X164/REVIEW.md#L24). It forces constant curvature, torsion and tilt, and the closed curve has torsion zero. Equation (1) of [core.md](core.md#1-disk-and-leading-geometry) then contradicts $I=0$, $n\ne0$. This uses only the vacuum part of the algebra, without X161 or a global rigidity or continuation theorem. We have proved that some transverse coefficient of $f$ through four is nonzero. Its first nonzero homogeneous term has positive squared norm integrated over the unit disk, the full axis and $s$. Rescaling establishes A.


## 4. Proof of B

Here are the compactness details. They avoid any compactness assumption on a sequence of Boozer maps.

1. Translate the start of each orbit to zero and parameterize it by arclength rescaled to $2\pi$. All axis curves are in a common ball since $L_+$ is finite. All derivatives of $\mathbf B$ are uniformly bounded on a concentric smaller tube by interior estimates for harmonic functions, component by component. For example differentiate the Poisson kernel on balls with fixed radius inside the given tube. The arclength ODE $\dot\gamma=g\,\mathbf B/b$ gives bounds on all derivatives of the parametrized axes. Use a smooth periodic orthonormal normal frame with uniform bounds, obtained by normal parallel transport and a compensating twist by an angle of at most $\pi$ over one turn. On a smaller fixed normal tube the coordinate derivatives and inverse Jacobians are uniformly bounded. The curvature bound and shrinking the radius give a positive lower Jacobian.
2. Extract a subsequence converging in every finite derivative on a further smaller tube, in these parameterized frames. The limit is again locally Euclidean vacuum data on a parameterized solid with a closed regular axis. One can use the pulled-back fields and position maps, since the proof of A needs only a periodic immersed axis and a nonsingular local embedding near each point. Uniformly bounded length and strength give $0<\inf G\le\sup G<\infty$. Normalize the vacuum longitude to vanish at the start. The derivative of $\phi$ in the axial parameter is bounded below positively on the axis, hence on a smaller fixed tube. Replace that parameter by $\phi$, retaining the normal coordinates $z$. This change also has uniform bounds. At $z=0$ the $z$ columns remain the orthonormal normals, since $d\phi$ annihilates them. The section flux density at zero is $b_0(\phi)$.
3. For bounded times used here, trajectories from a small enough fixed tube stay inside the available larger one, by the uniform derivative bounds and the invariant axis. The variational equations give convergence of all needed flow derivatives. In particular the return traces converge, so the limit has the trace exclusions of A. The transverse least-squares matrix is positive definite all around its axis by §3. Thus the minimizers are smooth on a fixed smaller tube along this subsequence, with uniform bounds including those for Taylor remainders of $f$. This argument by subsequences suffices also for uniform estimates over the stated family.
4. Write
$$
 f(s,\phi,a\zeta)=
 \sum_{|\beta|\le4}a^{|\beta|}f_\beta(s,\phi)\zeta^\beta+O(a^5)
 \tag{5}
$$
on any fixed bounded $\zeta$ disk. By A and compactness the sum of squared norms of all $f_\beta$ in $(s,\phi)$ has a strictly positive class lower bound. Otherwise a subsequential limit would violate A. A polynomial of degree at most four on a disk has squared norm bounded below by a positive constant times the sum of squares of its coefficients, by positive definiteness of its moment matrix. Apply this for each $(s,\phi)$ and integrate. The polynomial in (5) has norm at least a fixed multiple of $a^4$ for $a\le1$. Its remainder has norm $O(a^5)$. Use the fixed positive lower and upper bounds on volume density and $b$ to conclude the RMS assertion.

For the version with an arbitrary filled core inside the radius $C a$ tube, intersect it with each longitude section. Each such section has enclosed flux $\pi a^2$ by tangency and flux conservation, hence its rescaled area in $\zeta$ is bounded below by a positive constant. Its area is also bounded above by $\pi C^2$. The polynomial norm estimate applies uniformly on any measurable subset of the fixed disk of at least that lower area. Otherwise a normalized sequence of polynomials would converge uniformly on the disk to a nonzero polynomial with arbitrarily small absolute value on sets of that minimum area. Its zero set would have positive area, impossible by slicing or polynomial uniqueness. This argument, (5) and (3) establish B.

## 5. Proof of C

The issue here is sampling on curves, whose angular parameterizations need not have any uniform derivative bound a priori. Suppose a sequence contradicted (4), so $a\to0$ and each $E_i=o(a^4)$. Take the compact subsequence of §4. Parameterize the three section curves by $z_i(\theta,\phi)$ and put $\zeta_i=z_i/a$. They are bounded in modulus by $C$. The uniform limit of the section density at the axis and the prescribed flux imply that each rescaled Jordan interior has area
$$
 \frac{\pi t_i}{b_0(\phi)}+O(a).
 \tag{6}
$$
Here $b_0$ refers to the member of the sequence. The bound follows by integrating the smooth density on the actual interior, which lies in the same disk. The three limiting areas for a common $\phi$ are positive and distinct.

**Control of the angular parameter.** The rotation of the magnetic return on every such curve is separated from integers, uniformly for small $a$. Indeed, on a fixed section make a bounded orientation-preserving linear change conjugating the elliptic derivative to a rotation through angle $\alpha_0$. Its angle stays away from multiples of $2\pi$, and such matrices and inverses can be chosen uniformly along a converging subsequence since the limit is strictly elliptic. The nonlinear map sends each $z\ne0$ near zero to that rotation plus $O(|z|^2)$. Its angular displacement thus has a continuous lift $\alpha_0+O(a)$ all along the curve. The argument of the curve in this linear frame has a lift $\pm\theta+h(\theta)$ with $h$ periodic by simplicity and enclosure. Under one return $\theta$ advances by $2\pi\iota_i$. Average the difference of the lifted arguments over $\theta$. The result is $\pm2\pi\iota_i$, which differs from $\alpha_0+O(a)$ by a fixed multiple of $2\pi$. In particular
$$
 |w_i|=|\iota_i-N_i|\ge c_*>0 .
$$

Let $K_i=N_i\partial_\theta+\partial_\phi$ be the actual tangent vector on torus $i$ in space. For any point on it the least-squares orthogonality identity gives
$$
 \int|\ell_s K_i|^2 d\mu
 =D^2+\int|\ell_s(K_i-K_*)|^2d\mu
 \ge D^2+c_2|K_i-K_*|^2.
 \tag{7}
$$
The constant $c_2>0$ is uniform by the transverse rank in §4. Here $K_i-K_*$ is transverse since both advance $\phi$ at unit speed. The angular average of the left side is $\|v\|_2^2 E_i^2$ by (2)'s proof. Hence outside a set of $\phi$ of measure $o(1)$, simultaneously for the three curves,
$$
 \|K_i-K_*\|_{L^2_\theta}\le a^2.
$$
This follows by Chebyshev's inequality with total squared error $o(a^8)$. Call these longitudes good.

Let $L_\phi$ be the transverse derivative at zero of the $z$ components of $W=Y-K_*$. It is uniformly bounded. On a good section $Y-K_i=w_i\partial_\theta$. Taylor expand $W$ and subtract the $\theta$ mean on each curve. The mean of a derivative vanishes, so even the unknown constant term of $W$ cancels. In coordinates this gives
$$
 w_i\partial_\theta\zeta_i
   = L_\phi(\zeta_i-\bar\zeta_i)+O_{L^2_\theta}(a).
 \tag{8}
$$
The change from physical components to $z$ components is uniformly bounded. This proves a uniform $L^2$ upper bound on $\partial_\theta\zeta_i$. The area formula $\tfrac12|\int\det(\zeta_i,\partial_\theta\zeta_i)d\theta|$ and (6) give a positive lower bound on the same norm. Consequently the $w_i$ are bounded above in modulus on the sequence as well.

**Sampling inequality.** We claim there is $c_3>0$ on the good sections of the sequence for all sufficiently small $a$, such that for every scalar polynomial $p(\zeta)=\sum_{|\beta|\le4} p_\beta\zeta^\beta$,
$$
 \sum_{i=1}^3 \|p(\zeta_i(\theta,\phi))\|_{L^2_\theta}^2
 \ \ge\ c_3\sum |p_\beta|^2 .
 \tag{9}
$$
If not, choose good sections with unit coefficient norm and left side tending to zero. Extract converging coefficients, $L_\phi$, $b_0(\phi)$, $w_i$ and curve means. The uniform bound on derivatives in $L^2$ gives uniform convergence along a subsequence by the one-dimensional Cauchy–Schwarz estimate and compactness. Equation (8) now gives strong convergence of derivatives and the exact limiting ODE
$$
 w_i\zeta_i'=L(\zeta_i-\bar\zeta_i).
$$
Each limit encloses nonzero signed area in magnitude by (6) and derivative convergence. Thus it is a nondegenerate ellipse. Indeed two independent components solve a real two-dimensional linear system, with periodicity and nonzero area forcing a conjugate pair of nonzero imaginary eigenvalues. It is traversed just once. The winding about its center persists under uniform convergence since the limit stays away from that point, and the approximating simple curves have winding at most one in modulus. Hence the three ellipses are distinct by their areas. A polynomial vanishing on a nondegenerate ellipse is divisible by its irreducible quadratic. To see this, reduce affinely to the unit circle and divide by $y^2+x^2-1$ in $y$. The linear remainder vanishes on both square-root branches for $-1<x<1$, hence identically. The three distinct factors would require degree at least six. This contradicts the limiting polynomial of degree at most four and unit coefficient norm, proving (9).

Finally apply (9) to the polynomial in (5) and integrate in $(s,\phi)$ over good longitudes. Removing the bad longitudes changes the sum of **unscaled** coefficient energies by $o(1)$ by uniform boundedness. It remains bounded below positively by §4. Thus the sampled norm of the polynomial is at least a positive multiple of $a^4$, while the remainder in the sampled norm is $O(a^5)$. Equation (7) had required the sampled norm of $f$ to be $o(a^4)$. The contradiction proves C.

**Scope.** The use of three positive radii in C is structural, without requiring the Gauss nodes specifically. The simple sampling argument cannot use just two limiting ellipses, since the product of their equations has degree four. This does not assert the existence of a field attaining that polynomial. The trace exclusions, flux, scale bounds, topology of the sections and distance from the axis are substantive. In particular there is no conclusion here for the resonant vacuum examples in R21. The constants are nonconstructive. An evaluation of (1)–(3) on a particular field can give a number immediately, but claiming a rigorous number requires errors for the field, trajectory, derivatives, least-squares minimum and spatial averaging.


## 6. Five shifts suffice

**Additional CLAIM.** For a finite diagnostic that still obeys A–C (with A understood on a curved arc), take any fixed positive weights on the five times
$$
 S=\{0,T,2T,\delta,\delta+T\},\qquad
 T=2\pi,\quad \delta=\pi\sqrt2 .
 \tag{10}
$$
Any $0<\delta<T$ with $\delta/T$ irrational works. As always, (2)–(3) themselves are valid even for other times. This extension concerns *strict positivity to finite order*, not the size of a computable lower bound.

**Proof.** A vacuum field is real analytic in the interior by harmonicity, and so are its trajectories. The closed axis has curvature nonzero somewhere. The zeros of its squared curvature are isolated, hence finite. At every curved point the pair $\ell_0,\ell_T$ restricted to $\ker d\phi$ spans by the real elliptic argument of §3. Thus the minimizer for these five times is smooth near the open curved set. Write $K_d$ for that minimizer. Suppose that its five residuals vanish through degree four at every curved point.

At any curved start and curved endpoint for $t=T$ or $t=\delta$, the two covectors at the endpoint for times 0 and $T$ give
$$
 D F_t(x) K_d(x)-K_d(F_t x)=O_5 .
$$
Indeed evaluating by either covector at the endpoint uses the corresponding two shifts $t,t+T$ at the start, and both vectors have $d\phi$ pairing 1 by invariance of $d\phi$. This compares transverse Taylor coefficients on the starting and ending sections. In particular the degree-four Taylor data of $K_d$ on a curved section return to themselves by magnetic transport through $T$.

Choose a curved section whose entire orbit under the rotation by $\delta$ modulo $T$ avoids curvature zeros. Only countably many initial phases are excluded. Transport its vector data through degree four by $F_t$ for all $t$. The resulting data are smooth and periodic in the section variable by the time-$T$ identity, and commute with $Y$ through degree four. Finite-time transport of these coefficients is well defined since $F_t$ takes sections to sections and the axis to itself. The time-$\delta$ identity makes the transported data agree with $K_d$ on a dense set of sections. By continuity they agree on every curved arc. In particular they annihilate $v$ through degree four on the whole axis. Transport then shows that they annihilate every $v_s$ through degree four there. For greater detail, realize the transported transverse polynomial in local section coordinates with longitude component exactly 1, periodically in the longitude. At every fixed $s$ its difference under transport is $O_5$, so pulling back its action on $v$ proves the claim for $v_s$. Taylor remainders are uniform on compact time intervals. This would make the **continuous** fit have zero residual through four, contradicting A.

Thus some compact subarc of positive curvature has positive integrated coefficient energy for the five residuals and a uniformly positive transverse least-squares matrix. For B–C take such a subarc of the subsequential limit in §4. Rank, coefficient convergence and uniform remainders on that subarc persist for the subsequence. All integrals used to obtain lower bounds in §§4–5 may be restricted to it. In §5 take the return angle comparison on any one section and choose the good longitudes inside this subarc. No estimate is required near a possible rank loss elsewhere. This proves the extension.

In numerical use an irrational shift is approximated. The bound (2) still holds for the actual chosen shifts. No floating-point test decides an exact irrationality or establishes class constants. A useful robustness check compares the five times against a denser time grid. The five-time minimum and the longer average have different normalizations, so neither is guaranteed to be larger.


## 7. Stronger sampling conclusions

**Further CLAIM.** Three improvements to C hold for either of the measures in §§2 and 6. Keep the same regular section charts, magnetic return assumptions and vacuum field bounds. Only the stated changes are made.

1. In place of the bound $C a$, require only that all three tori lie in a sufficiently small **fixed** geometric tube about the axis, with a class-dependent radius. Thus no bound on elongation as $a\to0$ needs to be assumed.
2. One can instead use the **axis and two distinct positive flux fractions**, with the axis measurement
$$
 E_0=\|Yv\|_{L^2_\phi(\gamma)}/\|v\|_{L^2_\phi(\gamma)} .
$$
In particular, two positive fractions suffice if constant axial strength is enforced. The estimate is for $\max(E_0,E_1,E_2)$ in general. It does not apply to two positive fractions alone under free variation of the axial strength.
3. For a **single fixed field** with the trace condition, **one torus** suffices with a field-dependent constant. More precisely, let $j\le4$ be the first degree with a nonzero coefficient of $f$ in §3, or on the curved set of §6, for the chosen fit. For every sufficiently close torus as in C, with $\rho$ the maximum normal distance from the axis,
$$
 E_{1,N}\ \ge\ c_{\mathbf B}\rho^j .
 \tag{11}
$$
One immediate consequence is that a fixed such field has no sufficiently close exactly QS torus of that target type. Compare the more general results on **exact** accumulation, with their own filling or collar hypotheses, in [X140](../X140/REVIEW.md#L184). The estimates here concern approximate symmetry and can use isolated tori.

**Control of shape.** To justify the first change, if no positive radius and constant work, take a countersequence with maximum distances $\rho_i\to0$ and $\max E_i=o(a^4)$. The prescribed flux and upper bound on the density imply $a=O(\rho_i)$ for each $i$. At any section the largest $|z_i|$ is comparable to $\rho_i$ since the smooth magnetic flow maps that section to each other section in bounded time with uniform bounds for the map and its inverse. A full turn maps each curve onto itself. Use the same good longitudes as in §5, in the chosen arc for a finite fit. For this paragraph rescale each curve by its own $\rho_i$. The mean subtraction of (8) gives
$$
 w_i\zeta_i'=L_\phi(\zeta_i-\bar\zeta_i)+
 O_{L^2}(\rho_i+a^2/\rho_i).
$$
Again $|w_i|$ is bounded below and the curves have bounded derivatives in $L^2$. Their moduli have maxima bounded below. Along any subsequence of good sections, pass to a uniform limit for each curve, with converging section returns and return derivatives. Each limiting image is invariant under the elliptic **linear** return, by rescaling the return map and using uniform convergence of the images. A constant limit would give a nonzero fixed point, impossible. Thus $|w_i|$ cannot diverge, since that would send the derivative to zero. The limiting ODE and derivative convergence now hold exactly as in §5. A nonconstant periodic solution is an ellipse, again traversed once. Its area is positive. Consequently the rescaled magnetic area $\pi a^2t_i/\rho_i^2$ has positive limit on that subsequence. This excludes $\rho_i/a\to\infty$. Returning to the common scaling by $a$ in §5 proves the first change.

**Axis and two fractions.** The limiting ellipses under the common scaling are invariant under the linear magnetic return. Their unique centers are fixed by it, so are zero. A polynomial through degree four vanishing on both distinct ellipses is a constant times the product of their irreducible quadratics. Its value at the origin removes that last freedom. Thus (9) holds with $|p(0)|^2$ replacing a third curve integral. For that term use the admissible vector $Y$ on the axis in (1). Integrating $D^2$ in axis longitude gives at most $\|v\|_{L^2_\phi(\gamma)}^2 E_0^2$ by translation. The rest of the proof is unchanged.

**One fixed field.** If $j=0$, on some compact arc the leading residual has positive integrated squared norm. Any shrinking curves give that limit by uniform continuity. For $j\ge1$, assume $E=o(\rho^j)$ on a countersequence. Then (7) bounds the $L^2_{\theta,\phi}$ norm of the vector error by $o(\rho)$. Outside sets of longitude of measure $o(1)$ the $L^2_\theta$ error is uniformly $o(\rho)$ as well, by a threshold tending to zero sufficiently slowly after division by $\rho$. Use the preceding shape argument with scale $\rho$. One limiting ellipse suffices for a uniform lower bound on the evaluation norm of **homogeneous** polynomials of degree $j$. A homogeneous polynomial vanishing on the centered ellipse vanishes on every ray. Repeat the compactness proof of (9) for this smaller polynomial space. Apply it to the first nonzero term of $f$ on an arc where it has positive integrated squared norm. Lower terms vanish identically and the remainder is $O(\rho^{j+1})$. This contradicts (7) and proves (11).

The last argument breaks under reoptimization because the lower terms can vary with the field, becoming small enough to cancel the leading term at a selected radius. This is the distinction between (4) and (11).


## 8. When does the lower bound track the desired score?

**X166 CLAIM.** A complementary observation concerns long measurements on a torus. This section is independent of P5. Assume a smooth vacuum Boozer chart in a regular neighborhood, $M=1$, $c=G$, $\|v_\theta\|_2>0$ and irrational transform on the torus. For real $\eta$ use the notation
$$
 E_\eta=\frac{\|(\partial_\phi+\eta\partial_\theta)v\|_2}{\|v\|_2},
 \qquad \eta_*=-\frac{\langle v_\theta,v_\phi\rangle}{\|v_\theta\|_2^2},
 \qquad E_* = E_{\eta_*}.
$$
The angles here have full period $2\pi$ and the norms and inner products use flat measure. For $\mu$ uniform on $[0,S]$ and **nonzero shear** $\iota_\psi$, the result at every starting point is
$$
 \lim_{S\to\infty}\frac{D_{[0,S]}(x)}{\|v\|_2}
   =E_*=\min_{\eta\in\mathbb R}E_\eta .
 \tag{12}
$$
Thus one can in principle evaluate the limiting number by tracing just a single orbit, estimating $\|v\|_2$ as well. No convergence rate or finite-trace error bar is supplied. At zero shear the same conclusion holds with stellarator symmetry in consistent angle origins, as explained below. On an exactly rational torus the long trajectory may be unrepresentative.

**Proof.** In the chart $\alpha=G\,d\phi$. Write $x_s=(\psi,\theta+\iota s,\phi+s)$ and use the admissible starting vector $K_N+u\partial_\theta+w\partial_\psi$. Its observation is
$$
 (K_N v)(x_s)+u v_\theta(x_s)+w[v_\psi(x_s)+s\iota_\psi v_\theta(x_s)].
 \tag{13}
$$
Rescale the second free coefficient as $w=w'/(\iota_\psi S)$ at nonzero shear. For any continuous angular function $h$, the averages of $(s/S)^k h(x_s)$ for $k=0,1,2$ tend uniformly in the starting point to $\bar h/(k+1)$. This follows by uniform trigonometric approximation and integration of each nonzero frequency. Hence the limiting least-squares problem is
$$
 \min_{u,w'}\int_0^1\|K_N v+(u+t w')v_\theta\|_2^2dt.
$$
The limiting Gram matrix is positive definite since $1,t$ are independent and $\|v_\theta\|_2>0$. Its inverse therefore converges. The minimum occurs at $u=\eta_*-N$, $w'=0$, giving (12). If shear is zero, the two columns are instead $v_\theta,v_\psi$. Under simultaneous angular reflection symmetry on neighboring surfaces the first column and response are odd and the second column even. The latter has no effect on the limiting minimum, including when it vanishes identically. With zero shear and no such symmetry, minimizing also over the radial derivative can lower the result further.

**How much is lost by freeing the slope?** Completion of the square gives
$$
 E_N^2 = E_*^2+(N-\eta_*)^2\frac{\|v_\theta\|_2^2}{\|v\|_2^2}.
$$
If $\Pi_N$ projects onto $n=mN$, then
$$
 E_N^2 \ \ge\ E_*^2\ \ge\
 E_N^2\frac{\|\Pi_N v_\theta\|_2^2}{\|v_\theta\|_2^2}.
 \tag{14}
$$
Indeed $K_N v$ is orthogonal to the target, so the squared correction is bounded by Cauchy–Schwarz using just the off-target part of $v_\theta$. Thus (12) is a close approximation to $E_N$ if the right helicity dominates the **poloidal derivative**. For a wrong target the lower bound can be very loose. Equations (13)–(14) also provide inexpensive checks for a numerical implementation.

**Extending a trace.** In vacuum $F_t^*\alpha=\alpha$ exactly. For any two measures on time, fit over the combined shifts $s+t$ with product weights. Any common admissible starting vector transports at time $t$ to another admissible vector. Allowing separate fits from each time $t$ can only lower the minimum. Thus
$$
 D_{\mu*\nu}(x)^2\ \ge\ \int D_\mu(F_t x)^2\,d\nu(t).
$$
After averaging over the surface, the new bound is at least as large as that for either factor by symmetry of convolution. For instance one may concatenate equally long windows. A single short window at an arbitrary point need not bound a **surface** RMS without the spatial average in (2). Also, a long-time least-squares solve can become numerically unreliable through shear, rank loss, trajectories leaving a modelled region or integration errors. The purpose of (12) is to identify the quantity being estimated.

