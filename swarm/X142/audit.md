# Two QS traces through the toroidal vacuum field

**Evidence.** Written derivation, internally checked (CLAIM, awaiting referee). The confocal, thin disk and sign arguments originate in [S5](../../rounds/R21/strategy/strategy.tex), sections on the linear problem and confocal sections. I obtain the same conclusions. A higher surface derivative argument here replaces any hypotheses on the dependence of spacings. It also handles earlier axisymmetric poloidal terms and vertical segments of the reference curves. The fitting and force arguments adapt [X72 §§9–10](../X72/lane/result.md).

## Scope and statement

Let $D_1\Subset D_2\Subset\{R>0\}$ be smooth meridional Jordan disks and $\Omega_i$ their solids of revolution. Suppose $B_\epsilon,p_\epsilon$ are jointly real analytic on a neighborhood of $\{0\}\times\overline\Omega_2$, with $B_0=\nabla\phi$. Suppose for positive $\epsilon$ tending to zero there are two invariant tori tending in $C^1$ as embeddings to $\partial\Omega_i$, with magnetostatic equilibrium and solenoidality in the outer solid, and Boozer QS on each selected torus. Vacuum is allowed. The tori may have unrelated helicities, changing with $\epsilon$, and include the parallel (resonant) case. We use the angular QS definition in [Question 2.b](../../OPEN_QUESTIONS.md), or the equivalent rank-one condition with the closed coframe of S5. No smooth dependence of angle coordinates, spacings or even of the embeddings on $\epsilon$ is required.

For $n\ge1$, $p=n^2$ (here $p$ without a subscript is a number), put
\[
 \mathcal L_n h=h_{RR}+R^{-1}h_R+h_{zz}-pR^{-2}h,\qquad W=Rh_R+p h .
\]
Consider the simultaneous kernel $\mathcal L_n h=0$ in $D_2$, $W=0$ on both boundaries, with $h$ smooth up to the outer boundary. If that kernel vanishes for every $n\ge2$, then after a parameter-dependent analytic rigid motion **the field and pressure are axisymmetric** on a common neighborhood of $\overline\Omega_2$ for all sufficiently small parameters. In vacuum the field in this frame is a scalar multiple of $\nabla\phi$. A jointly smooth branch with surfaces moving by $O(\epsilon)$ in position instead has these conclusions for all Taylor coefficients on $\overline\Omega_2$ in a smoothly fitted frame. This allows flat dependence. A choice of vacuum flux labels is not part of the asserted field symmetry.

The kernel hypothesis holds whenever $D_1,D_2$ are distinct members of the confocal family below, for every aspect ratio. For arbitrary nested disks the hypothesis can fail, see [nested.md](nested.md). Thus the general reduction to the kernel in this proof is useful even where the unconditional conclusion is unavailable.

## Fitting the line and projecting the equilibrium

For a vacuum branch divide by its toroidal circulation measured in units of $2\pi$ on one fixed interior generator. This nonzero scalar near one is analytic (smooth in the smooth case). Scaling preserves all hypotheses. The generator remains a generator by winding for the nearby domains and for sufficiently small rigid motions. In the pressure problem keep the original scale.

Choose a fixed smaller open solid of revolution with compact closure in $\Omega_2$. Apply a rigid pullback, depending on two transverse translations and two tilts, and impose four zero inner products of $B-B_0$ with the four infinitesimal pullback fields on the fixed solid in physical $L^2$. At zero parameters these fields, up to permutations and signs, are the gradients of
\[
 \cos\phi/R,\quad \sin\phi/R,\quad z\cos\phi/R,\quad z\sin\phi/R .
\]
Indeed a rigid pullback commutes with gradients locally, and differentiating $\phi$ along the translations and rotations gives those potentials. They have independent gradients because no nonzero combination is constant on an open solid. Thus the derivative in the motion parameters is an invertible Gram matrix. The finite dimensional implicit function theorem gives a unique small analytic (respectively smooth) fit in this chart. A common collar still exists after decreasing the allowed parameter range. Transform both surfaces and the pressure at the same time. Each Taylor coefficient of the fitted field residual is orthogonal to the four gradients.

Use Eulerian coefficients $B=B_0+\sum_{j\ge1}\epsilon^j b_j$ with Taylor remainder understood, and bars for averages of cylindrical components in $\phi$. Coefficient equations hold on every compact interior subset, by taking limits along the given sequence, hence up to the boundary by smoothness. Let $k$ be the first order with $b_k-\bar b_k\ne0$ on this solid. Since rotations commute with the differential operations, the nonzero modes of order $k$ in force balance and solenoidality give, for $b=b_k-\bar b_k$,
\[
 (\operatorname{curl}b)\times B_0=\nabla(p_k-\bar p_k),\qquad \operatorname{div} b=0 .
\]
Here $p_k$ is the pressure coefficient. There is no $J_0$ term and lower products are axisymmetric. Taking the scalar product with $B_0$ gives $\partial_\phi(p_k-\bar p_k)=0$, so the pressure difference vanishes. Now $\operatorname{curl}b=\lambda B_0$ and taking divergence makes $\partial_\phi\lambda=0$. The curl has zero angular mean, forcing $\lambda=0$. The period of $b^\flat$ on an interior generating circle is zero by angular averaging. Thus $b=\nabla h$ with a single-valued harmonic potential. Its mean is constant and we choose it zero. In vacuum the same conclusion follows directly.

## Surface test with no spacing limit

Put $F=|B|^2$, $Y=B/F$ as a differential operator, $G=BF$. On a selected torus $Y$ has constant angular components in Boozer coordinates. In the rank-one formulation integrate the closed coframe to get such coordinates, with $Y$ the first dual field. The rank-one condition gives a common constant direction annihilating $F$ and commuting with $Y$. In either formulation
\[
 d_S(Y^iF)\wedge d_S(Y^jF)=0,\qquad i,j\ge0 .                 \tag{1}
\]
Indeed in the angular formulation all these functions depend only on the same angle. Tangency makes the ambient iterates restrict to the intrinsic ones. If $G=0$ then all positive iterates vanish. No division by the helicity, the transform, or $G$ is involved.

At the reference $F_0=R^{-2}$, $Y_0=\partial_\phi$, $G_0=0$ throughout the solid. The nonzero-mode part of $G_k$ is precisely the first differential in $b$,
\[
 K=b\cdot\nabla F_0+B_0(2B_0\cdot b)
   =2R^{-4}(h_{\phi\phi}-Rh_R).
\]
Thus $(YF)_k-\overline{(YF)_k}=R^2 K$. Take $m=k+1$. Through order $k$, the expansions in the fixed solid are
\[
 Y^mF=\epsilon^k T+o(\epsilon^k),\qquad
 Y^{m+1}F=\epsilon^k\partial_\phi T+o(\epsilon^k),\qquad
 T=\partial_\phi^{m-1}(R^2K).                                  \tag{2}
\]
To see this, a product involving only axisymmetric coefficients of $Y,F$ vanishes if any of the $m$ operators is $Y_0$, which differentiates an axisymmetric quantity. The others would cost at least order $m$. One nonaxisymmetric coefficient at order $k$ leaves only $Y_0$ and $F_0$ elsewhere. A perturbed operator must be the rightmost since $Y_0F_0=0$. This gives (2), even with mean poloidal flow before order $k$.

For the stated analytic branch (2) holds with first spatial derivatives on a common collar by analytic continuation of the coefficient identities. For a smooth branch with the stated displacement bound, vanishing coefficients on the solid vanish to all spatial orders on its boundary, and the $O(\epsilon)$ movement gives the same expansions on the moving surfaces. This is where the displacement bound in the smooth version enters.

Pull (1) back to each reference torus in coordinates $(s,\phi)$ with $s$ a regular meridional parameter. Use $(i,j)=(0,m)$ and $(m,m+1)$, dividing by $\epsilon^k$ and $\epsilon^{2k}$ respectively. Only $C^1$ convergence of embeddings is used once (2) holds on them. With functions restricted to the reference torus this gives
\[
 (R^{-2})_s\, T_\phi=0,\qquad
 T_s T_{\phi\phi}-T_\phi T_{s\phi}=0 .
\]
Integrate the second in $\phi$. Integration by parts yields $\partial_s\int_0^{2\pi}T_\phi^2\,d\phi=0$. Since $R$ is nonconstant on a smooth Jordan curve there is a point with $R_s\ne0$. The first equation makes the constant zero. In particular even an open vertical arc of the meridian cannot support surviving modes. By periodicity and zero mean, $K=0$ there and on the whole curve. Each Fourier coefficient $h_n$ for $n\ne0$ thus solves exactly
\[
 \mathcal L_{|n|} h_n=0,\qquad Rh_{n,R}+n^2 h_n=0
\]
on the stipulated interior and boundaries respectively.

**Moving graphs.** For the original smooth-in-parameter setting there is also a direct tangency check. In meridional signed distance $d$ from the reference curve and arclength of the nearest point $s$, write a selected surface as $d=u(s,\phi,\epsilon)$. The identity on the graph is
\[
 B^\phi u_\phi=B_{\rm mer}\cdot(\nabla d-u_s\nabla s),\qquad B^\phi=B\phi .
\]
Here $B_0^\phi=R^{-2}$ and $B_{0,\rm mer}=0$. At each order $j<k$, assuming lower graph coefficients axisymmetric, all terms except $R^{-2}\partial_\phi u_j$ are axisymmetric. The latter has zero mean and so vanishes. At $k$, the nonzero modes give $R^{-2}\partial_\phi u_k=\partial_{\mathbf n}h$ after projection to those modes. The right side has zero mean and determines the nonzero modes uniquely. In the surface test $d_S F\wedge d_S G$ a lower poloidal field affects axisymmetric terms at order $k$, while a nonaxisymmetric graph displacement paired with $G_0$ or its derivatives contributes zero. Equations (1)–(2) avoid even this graph expansion.

This is a necessary reduction at a first nonaxisymmetric coefficient. It does not assert solvability of the mean equations at previous or subsequent orders. For a pure first-order vacuum perturbation the vanishing trace gives $G=0$ to that order on each displaced surface. In this linear sense it realizes the resonant test, with tangency as above.

## Rigid mode, the mean and the branch conclusion

For $n=1$ put $P=Rh$. Substitution gives $P_{RR}-P_R/R+P_{zz}=0$, $W=P_R$. Hence $W/R$ satisfies $\partial_R^2+\partial_R/R+\partial_z^2$ applied to it equal to zero, by differentiating the equation in $R$. The outer Dirichlet condition alone gives $W=0$. Thus $P_{RR}=P_R=P_{zz}=0$ and $P_{Rz}=0$, so $P=A+Bz$ on the connected disk. These are precisely the four real fitted fields upon restoring both angular phases.

Under the kernel hypothesis, higher frequencies vanish, and $b$ is in the span of the four fitted gradients. It is orthogonal to that span since $\bar b_k$ is orthogonal by angular integration and $b_k$ by the fit. This contradicts the definition of $k$. Therefore all magnetic coefficients are axisymmetric. The pressure shares this property by force balance and periodicity. Analyticity then gives actual rotational symmetry on a common smaller neighborhood, choosing a rotationally invariant collar of the reference solid. The same analytic identities continue on any connected analytic extension of the equilibrium. No invariance of arbitrary degenerate flux labels is inferred.

In normalized vacuum the mean also vanishes in every positive order. If $j$ is the first order at which $B-B_0$ has a nonzero coefficient, that coefficient is axisymmetric by the preceding argument, curl free, divergence free and of zero period by circulation normalization. It is the gradient of a single-valued harmonic potential $v$, axisymmetric by periodicity. For any smooth axisymmetric test $w$ on the collar, integrate $B\cdot\nabla w$ over the moving outer solid. The integral vanishes by tangency and divergence, and the $B_0$ term vanishes pointwise on the collar. Divide by $\epsilon^j$ and pass to the limit. This gives $\int_{\Omega_2}\nabla v\cdot\nabla w=0$. For smooth data, as in (2), lower coefficients that vanish up to the boundary contribute negligibly in the $O(\epsilon)$ extra collar. Taking $w$ a smooth axisymmetric extension of $v$ gives $\nabla v=0$. This is Neumann uniqueness without differentiating a moving domain. It proves the claimed vacuum conclusion, restoring the scale if necessary.

## Confocal circles, all frequencies

Take
\[
 \frac{R^2+(z-z_c)^2+d^2}{2dR}=\cosh q_i,\qquad
 0<q_1<q_2,\quad d>0 .
\]
Each circle has center $(d\cosh q_i,z_c)$ and radius $d\sinh q_i$. Work with $n\ge2$. Let $L=R^2(\partial_R^2+\partial_z^2)$, the hyperbolic Laplacian for $(dR^2+dz^2)/R^2$. For $f=\sqrt R h$, $\nu=n-1/2$, $\ell=\nu(\nu+1)=n^2-1/4$, one has
\[
 Lf-\ell f=R^{5/2}\mathcal L_n h=0 .
\]
Put $v=f/R$, $w=-f_R$. Differentiating the product $f/R$ and the equation $\Delta f=\ell f/R^2$ gives
\[
 Lv=(\ell+2)v+2w,\qquad Lw=\ell w+2\ell v.
\]
Therefore
\[
 \begin{array}{ll}
 U_+=(\nu+1)v+w, & LU_+=(\nu+1)(\nu+2)U_+=\lambda_+ U_+,\\
 U_-=\nu v-w, & LU_-=(\nu-1)\nu U_-=\lambda_- U_- .
 \end{array}
\]
Here $\lambda_+>\lambda_->0$. Directly
\[
 \frac W{\sqrt R}=(n^2-\tfrac12)v-w
   =\frac{n-1}{2} U_+ +\frac{n+1}{2}U_- ,\qquad U_++U_-=2nv .    \tag{3}
\]

Use $R=d/(\cosh q-\sinh q\cos\alpha)$, $z=z_c+R\sinh q\sin\alpha$. Substitution gives the metric $dq^2+\sinh^2q\,d\alpha^2$, with $q=0$ the common center in this metric. An angular Fourier coefficient with index $m\in\mathbb Z$ at either eigenvalue is a multiple of the unique regular solution of
\[
 (\sinh q\, y')'=(m^2/\sinh q+\lambda\sinh q)y,\qquad
 y(q)\sim q^{|m|}\quad (q\downarrow0).
\]
Indeed the regular singular exponents are $\pm |m|$ and the bounded branch with the stated normalization exists by the power series recursion at the larger exponent. A second solution near zero, $y(q)\int^q (\sinh u\, y(u)^2)^{-1}du$, is singular, logarithmically for $m=0$. Filling the center excludes it. Integration from zero, where $\sinh q\,y'\to0$, gives $y'>0$ as long as $y>0$. Thus $y$ stays positive.

With $y_\pm$ the normalized solutions, subtract their equations after cross multiplication. Then
\[
 [\sinh q\,(y_+'y_- - y_+y_-')]'=(\lambda_+-\lambda_-)\sinh q\,y_+y_->0 .
\]
The bracket vanishes at zero. The ratio $y_+/y_-$ therefore increases strictly. In each angular coefficient of (3), vanishing at $q_1,q_2$ forces both scalar coefficients to vanish by this strict ratio inequality and $n\ge2$. All Fourier coefficients of each $U_\pm$ vanish. The last identity of (3) gives $v=0$, hence $h=0$. Together with the rigid calculation, this proves the kernel assertion for this pair of circles.

## Sign test on arbitrary sections

For $n\ge2$ let $a_+=U_+/[n(n+1)]$ and $a_-=-U_-/[n(n-1)]$. By (3) their difference is $2W/[n(n^2-1)\sqrt R]$. Where $W=0$ they both equal $v=h/\sqrt R$. Take any real projection of the data that is nonnegative on the outer boundary and not identically zero (including after changing sign). The maximum principle gives $a_->0$ in $D_2$. Now
\[
 (L-\lambda_+)(a_+-a_-)=(\lambda_+-\lambda_-)a_->0
\]
with zero boundary data. Hence $a_+-a_-<0$ inside, excluding even one interior zero of that projection. An identically zero boundary trace of $h$ would give $h=0$ for that projection by Dirichlet uniqueness. On a reflection-symmetric disk with an odd solution and one sign of the upper boundary data, the argument applies above the plane since both $U_\pm$ vanish on it. A connected reflection-invariant Jordan disk cut by its symmetry line has connected halves (reflect paths into one closed half and push slightly inward off the line). Odd reflection below leaves only the line itself as possible interior zeros, hence no Jordan curve.

## Thin circular outer disk, arbitrary inner curve

After a translation in $z$ and a common dilation, let the outer disk have center $(1,0)$ and radius $a<1$, and use $X=(R-1)/a,\ Z=z/a,\ r^2=X^2+Z^2$. For a fixed Hölder exponent $0<\alpha<1$ and $j=2,3$, the map on the closed unit disk
\[
 C^{j,\alpha}\longrightarrow
 C^{j-2,\alpha}\times C^{j-1,\alpha}(\partial D)\times\mathbb R^2,\qquad
 h\longmapsto(\Delta h,\ h_X|_{\partial D},\ h(0),\ h_Z(0))
\]
is a bounded isomorphism. Solve first the Poisson equation with zero Dirichlet data and subtract that solution from all remaining data. For the harmonic part, extend the prescribed $X$ derivative harmonically. On a disk its harmonic conjugate exists and is controlled in $C^{j-1,\alpha}$ after fixing its additive constant, by the conjugate gradient relations. Use these as real and imaginary parts of $h_X-i h_Z$, choosing the imaginary constant by the remaining $h_Z(0)$. Take a holomorphic primitive and fix the real constant by $h(0)$. The Dirichlet estimates and these integrations bound the inverse, and zero data give zero solution.

The scaled operators for the first two components become
\[
 \Delta+(a/R)\partial_X-pa^2/R^2,\qquad
 \partial_X+pa/R,\qquad R=1+aX .
\]
For $ap$ below an absolute constant (fix e.g. $\alpha=1/2$), the operator norm changes by $O(ap)$ in both spaces. Invert by a convergent Neumann series. In particular the real one-curve kernel has dimension two. For $(A,B)=(h(0),h_Z(0))$ normalized by $|A|+|B|=1$,
\[
 h=A+BZ+O(ap)\quad\text{in } C^{3,\alpha}.
\]
The higher-space solution agrees with the lower one by uniqueness. This step supplies regularity to take two derivatives of $W$.

The commutator identity, also used in [nested.md](nested.md), is
\[
 (\partial_R^2+\partial_z^2-R^{-1}\partial_R+p/R^2)W
 =(R\partial_R+p)\mathcal L_n h+2p(p-1)h/R^2 .
\]
It follows by the product rule, using $\partial_R^2(R h_R)=R h_{RRR}+2h_{RR}$. For $p>1$ the scaled operator on the left after multiplication by $a^2$ is $\Delta-(a/R)\partial_X+pa^2/R^2$. Its Dirichlet inverse is a small perturbation of the Laplacian inverse, bounded from $C^{0,\alpha}$ to $C^{2,\alpha}$ with zero boundary. Consequently
\[
 \frac{W}{2p(p-1)a^2}=(r^2-1)(A/4+BZ/8)+O(ap)
 \quad\text{in } C^{2,\alpha},
\]
since the polynomial on the right has Laplacian $A+BZ$. Both the left side and the polynomial vanish on the outer circle. Divide the error by $r^2-1$ in the interior. This gives $O(ap)$ in $C^1$ up to the circle by writing a zero-trace error $e$ near it as $(r-1)\int_0^1 e_r(1+t(r-1),\theta)\,dt$. On the rest of the disk the denominator is bounded away from zero.

If $|B|\le1/2$ the affine factor has modulus at least $1/16$. Otherwise its $Z$ derivative has modulus greater than $1/16$. For sufficiently small $ap$ the quotient thus either has no zeros or has at most one zero on each vertical chord. A simple closed curve in the disk has two distinct intersections with any vertical line through an interior point of its Jordan domain. This excludes an inner zero curve in either case. For complex coefficients take any nonzero real projection. The $n=1$ result already holds on every disk.

This proof uses no general kernel dimension theorem. The identification with [Plunk and Helander §3.2](https://arxiv.org/pdf/1801.02990) follows by substituting $P_1=Rh$ in their (31), (34), giving respectively $R^3\mathcal L_n h=0$ and $RW=0$. The frequency restriction in the thin disk argument cannot be discarded by appealing to thinness alone.
